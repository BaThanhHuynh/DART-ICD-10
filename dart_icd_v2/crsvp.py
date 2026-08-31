"""CRSVP: conformal set-valued prediction with constrained representation complexity.

Baseline reproduction of Mortier, Javanmardi, Sale, Hullermeier and Waegeman,
"Conformal Prediction in Hierarchical Classification with Constrained
Representation Complexity", AISTATS 2026 (arXiv:2501.19038v3).

The paper's Eq. 8 defines, for the top-k label set S_k,

    A_r(S_k; x) = argmin  |Y| - P(Y | x)
                  over Y with R_T(Y) <= r and A_r(S_{k-1}; x) u {y_k} subset Y

and Eq. 9 turns the resulting nested sequence into a set-valued predictor. Since
the sequence A_r(S_1; x) subset ... subset A_r(S_K; x) is nested by construction,
it is exposed here as a nested family with the same K+1 index space used by the
flat, HNCS, APS and RAPS families. DART's dual-risk calibration then applies to
it unchanged, which is what makes the comparison against HNCS paired.

Deviation from the paper, recorded deliberately: the paper calibrates a single
marginal miscoverage risk, whereas DART calibrates two risks. CRSVP is used here
as a *set family*, not as a calibrator.
"""

from __future__ import annotations

import math
from typing import Dict, Iterable, List, Mapping, Tuple

from .core import ICDHierarchy, normalize_probabilities

_INFEASIBLE = math.inf


class _Solver:
    """Reusable Eq. 8 solver for one instance's probability vector.

    Everything that depends only on the probabilities -- the cost of taking each
    whole subtree, and a post-order traversal -- is computed once here. Only the
    parts that depend on ``required`` are recomputed per call, which matters
    because the nested sequence solves Eq. 8 K times for the same instance.
    """

    __slots__ = ("hierarchy", "probs", "subtree_cost", "post_order", "children")

    def __init__(self, hierarchy: ICDHierarchy, probs: Dict[str, float]) -> None:
        self.hierarchy = hierarchy
        self.probs = probs
        self.subtree_cost: Dict[str, float] = {}
        for node in hierarchy.nodes:
            self.subtree_cost[node] = sum(
                1.0 - probs[leaf] for leaf in hierarchy.descendants(node)
            )
        self.children: Dict[str, tuple[str, ...]] = {
            node: hierarchy.direct_children(node) for node in hierarchy.nodes
        }
        order: List[str] = []
        stack = [(hierarchy.root, False)]
        while stack:
            node, expanded = stack.pop()
            if expanded:
                order.append(node)
                continue
            stack.append((node, True))
            for child in self.children[node]:
                stack.append((child, False))
        self.post_order = order

    def solve(self, required: frozenset[str], budget: int) -> frozenset[str]:
        subtree_cost = self.subtree_cost
        children_of = self.children
        descendants = self.hierarchy.descendants

        # table[node][j] = (cost, antichain) using at most j nodes.
        table: Dict[str, List[Tuple[float, Tuple[str, ...]]]] = {}
        for node in self.post_order:
            children = children_of[node]
            take = (subtree_cost[node], (node,))
            needed = bool(descendants(node) & required)

            if not children:
                skip = (0.0, ()) if not needed else (_INFEASIBLE, ())
                best_leaf = take if take[0] <= skip[0] else skip
                table[node] = [skip] + [best_leaf] * budget
                continue

            if not needed:
                # Nothing to cover here: skipping is free and always optimal,
                # since every leaf cost is non-negative.
                table[node] = [(0.0, ())] * (budget + 1)
                continue

            running: List[Tuple[float, Tuple[str, ...]]] = [(0.0, ())] * (budget + 1)
            for child in children:
                child_entries = table[child]
                merged: List[Tuple[float, Tuple[str, ...]]] = [
                    (_INFEASIBLE, ())
                ] * (budget + 1)
                for used in range(budget + 1):
                    base_cost, base_nodes = running[used]
                    if base_cost == _INFEASIBLE:
                        continue
                    for extra in range(budget - used + 1):
                        child_cost, child_nodes = child_entries[extra]
                        if child_cost == _INFEASIBLE:
                            continue
                        total = base_cost + child_cost
                        slot = used + extra
                        if total < merged[slot][0]:
                            merged[slot] = (total, base_nodes + child_nodes)
                running = merged

            entries = [running[0]]
            for j in range(1, budget + 1):
                best = running[j]
                entries.append(take if take[0] < best[0] else best)
            table[node] = entries

        cost, antichain = table[self.hierarchy.root][budget]
        if cost == _INFEASIBLE:
            raise RuntimeError("No feasible set exists under the complexity bound.")
        covered: set[str] = set()
        for node in antichain:
            covered |= descendants(node)
        return frozenset(covered)


def lowest_common_ancestor_set(
    hierarchy: ICDHierarchy,
    required: Iterable[str],
    probabilities: Mapping[str, float],
    max_complexity: int,
) -> frozenset[str]:
    """Solve Eq. 8: the cheapest superset of ``required`` with R_T <= r.

    The objective decomposes over leaves. Because

        |Y| - P(Y | x) = sum_{c in Y} (1 - p_c),

    every leaf carries an independent non-negative cost ``1 - p_c``, and the
    problem becomes a tree knapsack: choose an antichain of at most
    ``max_complexity`` nodes whose descendant leaves cover ``required``, while
    minimising the summed leaf cost. This is exact and avoids enumerating the
    integer compositions of Algorithm 5, which treats the objective as opaque.

    Note that a set with more leaves can never cost less, so minimising the
    summed cost already prefers smaller cardinality, with probability mass
    acting as the tie-break -- the lexicographic ordering the paper describes.
    """
    if max_complexity < 1:
        raise ValueError("max_complexity must be at least 1")

    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    required_set = frozenset(str(label) for label in required)
    unknown = required_set - hierarchy.leaf_labels
    if unknown:
        raise ValueError(f"Unknown output labels: {sorted(unknown)}")

    budget = min(max_complexity, hierarchy.n_labels)
    return _Solver(hierarchy, probs).solve(required_set, budget)


def crsvp_nested_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    max_complexity: int = 1,
) -> tuple[frozenset[str], ...]:
    """Build the CRSVP-r nested family C_0,...,C_K of Eq. 9.

    Entry ``k`` is ``A_r(S_k; x)``, where ``S_k`` holds the top-k labels. The
    nesting constraint of Eq. 8 is applied by requiring each step to contain the
    previous set together with the next ranked label.
    """
    if max_complexity < 1:
        raise ValueError("max_complexity must be at least 1")

    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    ordered = sorted(hierarchy.leaf_labels, key=lambda c: (-probs[c], c))
    budget = min(max_complexity, hierarchy.n_labels)
    solver = _Solver(hierarchy, probs)

    sequence: List[frozenset[str]] = [frozenset()]
    current: frozenset[str] = frozenset()
    for label in ordered:
        if current == hierarchy.leaf_labels:
            sequence.append(current)
            continue
        required = current | {label}
        current = solver.solve(required, budget)
        if not required.issubset(current):
            raise RuntimeError("CRSVP step dropped a required label.")
        sequence.append(current)

    if sequence[-1] != hierarchy.leaf_labels:
        raise RuntimeError("CRSVP did not terminate at the full label space.")
    return tuple(sequence)
