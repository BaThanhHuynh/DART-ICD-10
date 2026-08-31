from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

import numpy as np


class HierarchyError(ValueError):
    """Raised when an ICD hierarchy is malformed."""


@dataclass(frozen=True)
class ClosureResult:
    leaves: frozenset[str]
    antichain: tuple[str, ...]
    cost: float


@dataclass(frozen=True)
class CalibrationResult:
    t_intersection: int
    t_mass: int
    t_final: int
    corrected_intersection_risk: tuple[float, ...]
    corrected_mass_risk: tuple[float, ...]
    empirical_intersection_risk: tuple[float, ...]
    empirical_mass_risk: tuple[float, ...]
    alpha: float
    delta: float
    n_calibration: int


class ICDHierarchy:
    """Strict rooted tree used by the HNCS prototype.

    Parameters
    ----------
    root:
        Identifier of the root node.
    children:
        Mapping from each internal node to its direct children. Leaves may be
        omitted or mapped to an empty sequence.
    leaf_labels:
        Set of nodes that correspond to the output ICD categories.

    Notes
    -----
    Cross-references, exclusions, and other non-parent-child ICD relations must
    not be inserted into this tree. Store them as separate metadata.
    """

    def __init__(
        self,
        root: str,
        children: Mapping[str, Sequence[str]],
        leaf_labels: Iterable[str],
    ) -> None:
        self.root = root
        self.children: Dict[str, tuple[str, ...]] = {
            str(node): tuple(str(child) for child in child_list)
            for node, child_list in children.items()
        }
        self.leaf_labels: frozenset[str] = frozenset(str(x) for x in leaf_labels)
        self._nodes = self._collect_nodes()
        self._validate()
        self._descendants: Dict[str, frozenset[str]] = {}
        self._compute_descendants(self.root)

    @property
    def nodes(self) -> frozenset[str]:
        return self._nodes

    @property
    def n_labels(self) -> int:
        return len(self.leaf_labels)

    def direct_children(self, node: str) -> tuple[str, ...]:
        return self.children.get(node, ())

    def descendants(self, node: str) -> frozenset[str]:
        try:
            return self._descendants[node]
        except KeyError as exc:
            raise HierarchyError(f"Unknown hierarchy node: {node}") from exc

    def _collect_nodes(self) -> frozenset[str]:
        nodes: Set[str] = {self.root}
        for parent, child_list in self.children.items():
            nodes.add(parent)
            nodes.update(child_list)
        nodes.update(self.leaf_labels)
        return frozenset(nodes)

    def _validate(self) -> None:
        if self.root not in self._nodes:
            raise HierarchyError("Root is missing from the node set.")
        if not self.leaf_labels:
            raise HierarchyError("At least one output label is required.")

        parents: Dict[str, str] = {}
        for parent, child_list in self.children.items():
            if len(child_list) != len(set(child_list)):
                raise HierarchyError(f"Duplicate child under node {parent}.")
            for child in child_list:
                if child == self.root:
                    raise HierarchyError("The root cannot have a parent.")
                if child in parents:
                    raise HierarchyError(
                        f"Node {child} has multiple parents: {parents[child]} and {parent}."
                    )
                parents[child] = parent

        reachable: Set[str] = set()
        active: Set[str] = set()

        def dfs(node: str) -> None:
            if node in active:
                raise HierarchyError("Cycle detected in hierarchy.")
            if node in reachable:
                return
            active.add(node)
            for child in self.direct_children(node):
                dfs(child)
            active.remove(node)
            reachable.add(node)

        dfs(self.root)
        unreachable = self._nodes - reachable
        if unreachable:
            raise HierarchyError(f"Unreachable hierarchy nodes: {sorted(unreachable)}")

        for leaf in self.leaf_labels:
            if self.direct_children(leaf):
                raise HierarchyError(f"Output label {leaf} is not a leaf node.")

        structural_leaves = {node for node in self._nodes if not self.direct_children(node)}
        non_output_leaves = structural_leaves - set(self.leaf_labels)
        if non_output_leaves:
            raise HierarchyError(
                "Every structural leaf must be an output label. Non-output leaves: "
                f"{sorted(non_output_leaves)}"
            )

    def _compute_descendants(self, node: str) -> frozenset[str]:
        if node in self._descendants:
            return self._descendants[node]
        child_list = self.direct_children(node)
        if not child_list:
            result = frozenset({node})
        else:
            leaves: Set[str] = set()
            for child in child_list:
                leaves.update(self._compute_descendants(child))
            result = frozenset(leaves)
        self._descendants[node] = result
        return result

    def close_required_set(self, required: Iterable[str], gamma: float) -> ClosureResult:
        """Solve the HNCS tree-closure problem by dynamic programming.

        The objective is

            |D(V) \\ S| / K + gamma * |V| / K,

        subject to S being covered by the antichain V.
        """
        if gamma < 0:
            raise ValueError("gamma must be non-negative.")
        required_set = frozenset(str(x) for x in required)
        unknown = required_set - self.leaf_labels
        if unknown:
            raise HierarchyError(f"Required labels are not leaves: {sorted(unknown)}")
        if not required_set:
            return ClosureResult(frozenset(), tuple(), 0.0)

        k = float(self.n_labels)

        def solve(node: str) -> tuple[float, tuple[str, ...], frozenset[str]]:
            required_here = required_set.intersection(self.descendants(node))
            if not required_here:
                return 0.0, tuple(), frozenset()

            covered_if_closed = self.descendants(node)
            close_cost = (
                len(covered_if_closed - required_here) / k + gamma / k
            )
            close_representation = (node,)

            child_list = self.direct_children(node)
            if not child_list:
                return close_cost, close_representation, covered_if_closed

            split_cost = 0.0
            split_nodes: List[str] = []
            split_leaves: Set[str] = set()
            for child in child_list:
                child_cost, child_nodes, child_leaves = solve(child)
                split_cost += child_cost
                split_nodes.extend(child_nodes)
                split_leaves.update(child_leaves)

            # Fixed tie-break: prefer split for reproducibility and finer output.
            if split_cost <= close_cost + 1e-12:
                return split_cost, tuple(split_nodes), frozenset(split_leaves)
            return close_cost, close_representation, covered_if_closed

        cost, antichain, leaves = solve(self.root)
        if not required_set.issubset(leaves):
            raise RuntimeError("Internal error: closure does not cover required labels.")
        return ClosureResult(leaves=leaves, antichain=antichain, cost=float(cost))

    def exact_antichain(self, labels: Iterable[str]) -> tuple[str, ...]:
        """Return a minimum-node exact representation of a leaf set.

        The function compresses a full subtree into its internal node only when
        every descendant leaf is present. Otherwise it descends recursively.
        """
        label_set = frozenset(str(x) for x in labels)
        unknown = label_set - self.leaf_labels
        if unknown:
            raise HierarchyError(f"Unknown output labels: {sorted(unknown)}")

        def compress(node: str) -> tuple[str, ...]:
            desc = self.descendants(node)
            selected = label_set.intersection(desc)
            if not selected:
                return tuple()
            if selected == desc:
                return (node,)
            output: List[str] = []
            for child in self.direct_children(node):
                output.extend(compress(child))
            return tuple(output)

        return compress(self.root)

    def representation_complexity(self, labels: Iterable[str]) -> int:
        return len(self.exact_antichain(labels))


def normalize_probabilities(
    probabilities: Mapping[str, float], labels: Iterable[str]
) -> Dict[str, float]:
    labels_tuple = tuple(labels)
    missing = [label for label in labels_tuple if label not in probabilities]
    extra = set(probabilities) - set(labels_tuple)
    if missing:
        raise ValueError(f"Missing probabilities for labels: {missing}")
    if extra:
        raise ValueError(f"Probabilities contain unknown labels: {sorted(extra)}")
    values = np.asarray([probabilities[label] for label in labels_tuple], dtype=float)
    if not np.all(np.isfinite(values)) or np.any(values < 0):
        raise ValueError("Probabilities must be finite and non-negative.")
    total = float(values.sum())
    if total <= 0:
        raise ValueError("Probability mass must be positive.")
    values /= total
    return {label: float(value) for label, value in zip(labels_tuple, values)}


def hierarchy_nested_closure_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    gamma: float,
) -> tuple[frozenset[str], ...]:
    """Build the HNCS nested family C_0,...,C_K.

    The output always has K+1 entries. Once the full label space is reached,
    the remaining positions are padded with the full set.
    """
    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    all_labels = hierarchy.leaf_labels
    sequence: List[frozenset[str]] = [frozenset()]
    current = frozenset()

    for _ in range(hierarchy.n_labels):
        if current == all_labels:
            sequence.append(all_labels)
            continue
        uncovered = all_labels - current
        next_label = min(uncovered, key=lambda c: (-probs[c], c))
        required = set(current)
        required.add(next_label)
        closure = hierarchy.close_required_set(required, gamma=gamma)
        new_set = closure.leaves
        if not current.issubset(new_set):
            raise RuntimeError("HNCS nestedness invariant was violated.")
        if new_set == current:
            raise RuntimeError("HNCS failed to add a new label.")
        current = new_set
        sequence.append(current)

    if sequence[-1] != all_labels:
        raise RuntimeError("HNCS did not terminate at the full label space.")
    return tuple(sequence)


def validate_supported_set_and_distribution(
    supported: Iterable[str],
    plausibility: Mapping[str, float],
    labels: Iterable[str],
    tolerance: float = 1e-8,
) -> tuple[frozenset[str], Dict[str, float]]:
    label_set = frozenset(labels)
    supported_set = frozenset(str(x) for x in supported)
    if not supported_set:
        raise ValueError("A_supported must be non-empty for the main DART-ICD task.")
    if not supported_set.issubset(label_set):
        raise ValueError("A_supported contains labels outside the output space.")

    unknown = set(plausibility) - set(label_set)
    if unknown:
        raise ValueError(f"Plausibility contains unknown labels: {sorted(unknown)}")
    q = {label: float(plausibility.get(label, 0.0)) for label in label_set}
    values = np.asarray(list(q.values()), dtype=float)
    if not np.all(np.isfinite(values)) or np.any(values < 0):
        raise ValueError("Plausibility values must be finite and non-negative.")
    total = float(values.sum())
    if abs(total - 1.0) > tolerance:
        raise ValueError(f"Plausibility distribution must sum to 1; got {total:.8f}.")
    outside_mass = sum(q[label] for label in label_set - supported_set)
    if outside_mass > tolerance:
        raise ValueError(
            "q_supported must allocate mass only to A_supported. "
            f"Outside mass: {outside_mass:.8f}."
        )
    return supported_set, q


def _first_index_meeting(condition: Sequence[bool]) -> Optional[int]:
    for index, value in enumerate(condition):
        if value:
            return index
    return None


def calibrate_dual_risk(
    sequences: Sequence[Sequence[frozenset[str]]],
    supported_sets: Sequence[Iterable[str]],
    plausibility_distributions: Sequence[Mapping[str, float]],
    labels: Iterable[str],
    alpha: float,
    delta: float,
) -> CalibrationResult:
    """Calibrate intersection and missed-mass risks using CRC.

    All nested sequences must share the same length. Model training, hierarchy,
    gamma, and sequence construction must be fixed before these calibration
    cases are used.
    """
    if not 0 < alpha < 1:
        raise ValueError("alpha must lie in (0, 1).")
    if not 0 < delta < 1:
        raise ValueError("delta must lie in (0, 1).")
    n = len(sequences)
    if n == 0:
        raise ValueError("At least one calibration case is required.")
    if not (len(supported_sets) == n == len(plausibility_distributions)):
        raise ValueError("Calibration inputs must have equal length.")

    sequence_length = len(sequences[0])
    if sequence_length == 0:
        raise ValueError("Nested sequences cannot be empty.")
    if any(len(sequence) != sequence_length for sequence in sequences):
        raise ValueError("All nested sequences must share the same length.")

    label_set = frozenset(labels)
    intersection_losses = np.zeros((n, sequence_length), dtype=float)
    mass_losses = np.zeros((n, sequence_length), dtype=float)

    for i, (sequence, supported, plausibility) in enumerate(
        zip(sequences, supported_sets, plausibility_distributions)
    ):
        supported_set, q = validate_supported_set_and_distribution(
            supported, plausibility, label_set
        )
        previous: frozenset[str] = frozenset()
        for t, prediction_set in enumerate(sequence):
            current = frozenset(prediction_set)
            if not current.issubset(label_set):
                raise ValueError("Prediction sequence contains unknown labels.")
            if t > 0 and not previous.issubset(current):
                raise ValueError("Prediction sequence is not nested.")
            previous = current
            intersection_losses[i, t] = float(current.isdisjoint(supported_set))
            mass_losses[i, t] = 1.0 - sum(q[label] for label in current)

        if sequence[-1] != label_set:
            raise ValueError("Every nested sequence must end at the full label space.")

    empirical_intersection = intersection_losses.mean(axis=0)
    empirical_mass = mass_losses.mean(axis=0)
    corrected_intersection = n / (n + 1) * empirical_intersection + 1.0 / (n + 1)
    corrected_mass = n / (n + 1) * empirical_mass + 1.0 / (n + 1)

    t_intersection = _first_index_meeting(corrected_intersection <= alpha)
    t_mass = _first_index_meeting(corrected_mass <= delta)
    # Full label space gives zero empirical loss, but the finite-sample correction
    # is 1/(n+1). If alpha or delta is smaller than that, CRC has no feasible
    # threshold under this bounded-loss correction.
    if t_intersection is None:
        raise ValueError(
            "No feasible intersection-risk threshold. Increase alpha or the "
            "calibration sample size."
        )
    if t_mass is None:
        raise ValueError(
            "No feasible missed-mass threshold. Increase delta or the "
            "calibration sample size."
        )

    return CalibrationResult(
        t_intersection=t_intersection,
        t_mass=t_mass,
        t_final=max(t_intersection, t_mass),
        corrected_intersection_risk=tuple(float(x) for x in corrected_intersection),
        corrected_mass_risk=tuple(float(x) for x in corrected_mass),
        empirical_intersection_risk=tuple(float(x) for x in empirical_intersection),
        empirical_mass_risk=tuple(float(x) for x in empirical_mass),
        alpha=alpha,
        delta=delta,
        n_calibration=n,
    )


def select_prediction_set(
    sequence: Sequence[frozenset[str]], calibration: CalibrationResult
) -> frozenset[str]:
    if calibration.t_final >= len(sequence):
        raise ValueError("Calibrated index exceeds the prediction sequence.")
    return frozenset(sequence[calibration.t_final])


def evaluate_predictions(
    prediction_sets: Sequence[Iterable[str]],
    supported_sets: Sequence[Iterable[str]],
    plausibility_distributions: Sequence[Mapping[str, float]],
    hierarchy: ICDHierarchy,
) -> Dict[str, float]:
    if not (
        len(prediction_sets)
        == len(supported_sets)
        == len(plausibility_distributions)
    ):
        raise ValueError("Evaluation inputs must have equal length.")
    n = len(prediction_sets)
    if n == 0:
        raise ValueError("At least one test case is required.")

    covered = []
    mass_loss = []
    sizes = []
    complexities = []
    acceptable_recall = []
    set_precision = []
    extraneous = []
    whole = []

    for prediction, supported, q_raw in zip(
        prediction_sets, supported_sets, plausibility_distributions
    ):
        pred = frozenset(prediction)
        sup, q = validate_supported_set_and_distribution(
            supported, q_raw, hierarchy.leaf_labels
        )
        intersection = pred.intersection(sup)
        covered.append(float(bool(intersection)))
        mass_loss.append(1.0 - sum(q[label] for label in pred))
        sizes.append(float(len(pred)))
        complexities.append(float(hierarchy.representation_complexity(pred)))
        acceptable_recall.append(len(intersection) / len(sup))
        set_precision.append(len(intersection) / len(pred) if pred else 0.0)
        extraneous.append(float(len(pred - sup)))
        whole.append(float(pred == hierarchy.leaf_labels))

    return {
        "intersection_coverage": float(np.mean(covered)),
        "missed_expert_mass": float(np.mean(mass_loss)),
        "average_set_size": float(np.mean(sizes)),
        "average_tree_complexity": float(np.mean(complexities)),
        "acceptable_recall": float(np.mean(acceptable_recall)),
        "set_precision": float(np.mean(set_precision)),
        "extraneous_burden": float(np.mean(extraneous)),
        "whole_label_rate": float(np.mean(whole)),
    }
