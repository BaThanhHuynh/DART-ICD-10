"""Tests for the CRSVP hierarchical conformal baseline.

Reference: Mortier, Javanmardi, Sale, Hullermeier, Waegeman.
"Conformal Prediction in Hierarchical Classification with Constrained
Representation Complexity". AISTATS 2026, arXiv:2501.19038v3.

Equation numbers below refer to that paper.
"""

from __future__ import annotations

import itertools
import math
import unittest

import numpy as np

from dart_icd_v2.core import ICDHierarchy
from dart_icd_v2.crsvp import crsvp_nested_sequence, lowest_common_ancestor_set


def _small_tree() -> ICDHierarchy:
    """Five leaves under two internal nodes of unequal width."""
    return ICDHierarchy(
        root="R",
        children={"R": ("A", "B"), "A": ("a1", "a2"), "B": ("b1", "b2", "b3")},
        leaf_labels={"a1", "a2", "b1", "b2", "b3"},
    )


def _objective(candidate: frozenset[str], probs: dict[str, float]) -> float:
    """The Eq. 8 objective |Y| - P(Y|x)."""
    return len(candidate) - sum(probs[c] for c in candidate)


def _brute_force_optimum(
    tree: ICDHierarchy,
    required: frozenset[str],
    probs: dict[str, float],
    max_complexity: int,
) -> float:
    """Exhaustive optimal value of Eq. 8 over every leaf subset.

    Eq. 8 is an argmin and distinct sets can attain the same value, so the
    optimal *value* is the well-defined quantity to compare against. Any
    optimal set is an equally valid answer.
    """
    labels = sorted(tree.leaf_labels)
    best = math.inf
    for size in range(1, len(labels) + 1):
        for subset in itertools.combinations(labels, size):
            candidate = frozenset(subset)
            if not required.issubset(candidate):
                continue
            if tree.representation_complexity(candidate) > max_complexity:
                continue
            best = min(best, _objective(candidate, probs))
    return best


class LowestCommonAncestorTests(unittest.TestCase):
    def test_dp_attains_bruteforce_optimum_across_all_required_sets(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        labels = sorted(tree.leaf_labels)
        for max_complexity in (1, 2, 3):
            for size in range(1, len(labels) + 1):
                for subset in itertools.combinations(labels, size):
                    required = frozenset(subset)
                    expected = _brute_force_optimum(tree, required, probs, max_complexity)
                    actual = lowest_common_ancestor_set(
                        tree, required, probs, max_complexity=max_complexity
                    )
                    context = f"r={max_complexity} required={sorted(required)}"
                    # Feasible: contains the required labels and respects the bound.
                    self.assertTrue(required.issubset(actual), msg=context)
                    self.assertLessEqual(
                        tree.representation_complexity(actual), max_complexity, msg=context
                    )
                    # Optimal: attains the exhaustive minimum.
                    self.assertAlmostEqual(
                        _objective(actual, probs), expected, places=10, msg=context
                    )

    def test_dp_attains_optimum_on_a_deeper_tree(self):
        tree = ICDHierarchy(
            root="R",
            children={
                "R": ("C1", "C2"),
                "C1": ("B1", "B2"),
                "C2": ("B3",),
                "B1": ("x1", "x2"),
                "B2": ("x3", "x4", "x5"),
                "B3": ("x6", "x7"),
            },
            leaf_labels={"x1", "x2", "x3", "x4", "x5", "x6", "x7"},
        )
        rng = np.random.default_rng(7)
        weights = rng.dirichlet(np.full(7, 1.0))
        probs = {f"x{i + 1}": float(w) for i, w in enumerate(weights)}
        labels = sorted(tree.leaf_labels)
        for max_complexity in (1, 2, 3, 4):
            for size in (1, 2, 3):
                for subset in itertools.combinations(labels, size):
                    required = frozenset(subset)
                    expected = _brute_force_optimum(tree, required, probs, max_complexity)
                    actual = lowest_common_ancestor_set(
                        tree, required, probs, max_complexity=max_complexity
                    )
                    context = f"r={max_complexity} required={sorted(required)}"
                    self.assertTrue(required.issubset(actual), msg=context)
                    self.assertLessEqual(
                        tree.representation_complexity(actual), max_complexity, msg=context
                    )
                    self.assertAlmostEqual(
                        _objective(actual, probs), expected, places=10, msg=context
                    )

    def test_complexity_one_returns_lowest_containing_node(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        # a1 and a2 are exactly the descendants of A.
        self.assertEqual(
            lowest_common_ancestor_set(tree, frozenset({"a1"}), probs, max_complexity=1),
            frozenset({"a1"}),
        )
        self.assertEqual(
            lowest_common_ancestor_set(tree, frozenset({"a1", "a2"}), probs, max_complexity=1),
            frozenset({"a1", "a2"}),
        )
        # Spanning both branches under r=1 forces the root.
        self.assertEqual(
            lowest_common_ancestor_set(tree, frozenset({"a1", "b1"}), probs, max_complexity=1),
            tree.leaf_labels,
        )

    def test_raising_complexity_never_enlarges_the_set(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        required = frozenset({"a1", "b1"})
        at_one = lowest_common_ancestor_set(tree, required, probs, max_complexity=1)
        at_two = lowest_common_ancestor_set(tree, required, probs, max_complexity=2)
        self.assertLess(len(at_two), len(at_one))
        self.assertEqual(at_two, frozenset({"a1", "b1"}))

    def test_rejects_non_positive_complexity(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        with self.assertRaises(ValueError):
            lowest_common_ancestor_set(tree, frozenset({"a1"}), probs, max_complexity=0)


class CrsvpNestedSequenceTests(unittest.TestCase):
    def test_sequence_is_nested(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        for max_complexity in (1, 2, 3):
            sequence = crsvp_nested_sequence(tree, probs, max_complexity=max_complexity)
            for previous, current in zip(sequence, sequence[1:]):
                self.assertTrue(
                    previous.issubset(current),
                    msg=f"not nested at r={max_complexity}",
                )

    def test_sequence_spans_the_standard_index_space(self):
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        sequence = crsvp_nested_sequence(tree, probs, max_complexity=1)
        self.assertEqual(len(sequence), tree.n_labels + 1)
        self.assertEqual(sequence[0], frozenset())
        self.assertEqual(sequence[-1], tree.leaf_labels)

    def test_complexity_one_walks_from_mode_to_root(self):
        tree = _small_tree()
        # b1 is the mode; the path is b1 -> B -> R.
        probs = {"a1": 0.10, "a2": 0.05, "b1": 0.50, "b2": 0.20, "b3": 0.15}
        sequence = crsvp_nested_sequence(tree, probs, max_complexity=1)
        distinct = []
        for entry in sequence[1:]:
            if not distinct or entry != distinct[-1]:
                distinct.append(entry)
        self.assertEqual(
            distinct,
            [
                frozenset({"b1"}),
                frozenset({"b1", "b2", "b3"}),
                tree.leaf_labels,
            ],
        )

    def test_each_step_contains_the_next_ranked_label(self):
        """Eq. 8 constrains A_r(S_k) to contain the top-k labels."""
        tree = _small_tree()
        probs = {"a1": 0.30, "a2": 0.25, "b1": 0.20, "b2": 0.15, "b3": 0.10}
        ordered = sorted(tree.leaf_labels, key=lambda c: (-probs[c], c))
        sequence = crsvp_nested_sequence(tree, probs, max_complexity=2)
        for k in range(1, tree.n_labels + 1):
            top_k = frozenset(ordered[:k])
            self.assertTrue(
                top_k.issubset(sequence[k]),
                msg=f"S_{k} not contained in entry {k}",
            )

    def test_representation_complexity_respects_the_bound(self):
        tree = _small_tree()
        probs = {"a1": 0.22, "a2": 0.21, "b1": 0.20, "b2": 0.19, "b3": 0.18}
        for max_complexity in (1, 2, 3):
            sequence = crsvp_nested_sequence(tree, probs, max_complexity=max_complexity)
            for entry in sequence[1:]:
                self.assertLessEqual(
                    tree.representation_complexity(entry),
                    max_complexity,
                )


class CrsvpConformalValidityTests(unittest.TestCase):
    """Faithfulness check: the family must yield nominal split-conformal coverage.

    This exercises CRSVP through the plain nested-family split conformal
    procedure of Eq. 4-5, independently of DART's dual-risk calibration.
    """

    def test_split_conformal_reaches_nominal_coverage(self):
        tree = _small_tree()
        rng = np.random.default_rng(20260901)
        alpha = 0.10
        n_calibration = 500
        n_test = 2000
        labels = sorted(tree.leaf_labels)

        def draw():
            weights = rng.dirichlet(np.full(len(labels), 0.6))
            probs = {label: float(w) for label, w in zip(labels, weights)}
            truth = labels[int(rng.choice(len(labels), p=weights))]
            return probs, truth

        def first_covering_index(sequence, truth):
            for index, entry in enumerate(sequence):
                if truth in entry:
                    return index
            return len(sequence) - 1

        for max_complexity in (1, 3):
            calibration_scores = []
            for _ in range(n_calibration):
                probs, truth = draw()
                sequence = crsvp_nested_sequence(tree, probs, max_complexity=max_complexity)
                calibration_scores.append(first_covering_index(sequence, truth))

            rank = math.ceil((1 - alpha) * (n_calibration + 1))
            threshold = sorted(calibration_scores)[rank - 1]

            covered = 0
            for _ in range(n_test):
                probs, truth = draw()
                sequence = crsvp_nested_sequence(tree, probs, max_complexity=max_complexity)
                if truth in sequence[threshold]:
                    covered += 1
            coverage = covered / n_test

            self.assertGreaterEqual(
                coverage,
                1 - alpha - 0.03,
                msg=f"under-coverage at r={max_complexity}: {coverage:.4f}",
            )


if __name__ == "__main__":
    unittest.main()
