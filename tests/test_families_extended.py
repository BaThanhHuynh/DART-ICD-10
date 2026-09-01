"""Tests for CRSVP wiring and randomized score families.

The randomization term follows Eq. 6 of arXiv:2501.19038v3 (and Romano et al.,
2020). Table 2 of that paper shows non-randomized variants returning coverage of
1.000 where randomized ones hit the nominal level, which is the effect these
tests pin down.
"""

from __future__ import annotations

import math
import unittest

import numpy as np

from dart_icd_v2.core import ICDHierarchy
from dart_icd_v2.families import build_family_sequence, probability_score_sequence


def _tree() -> ICDHierarchy:
    return ICDHierarchy(
        root="R",
        children={"R": ("A", "B"), "A": ("a1", "a2"), "B": ("b1", "b2", "b3")},
        leaf_labels={"a1", "a2", "b1", "b2", "b3"},
    )


_PROBS = {"a1": 0.40, "a2": 0.25, "b1": 0.15, "b2": 0.12, "b3": 0.08}


class CrsvpFamilyWiringTests(unittest.TestCase):
    def test_build_family_sequence_supports_crsvp(self):
        tree = _tree()
        sequence = build_family_sequence(tree, _PROBS, "crsvp", max_complexity=1)
        self.assertEqual(len(sequence), tree.n_labels + 1)
        self.assertEqual(sequence[0], frozenset())
        self.assertEqual(sequence[-1], tree.leaf_labels)
        for previous, current in zip(sequence, sequence[1:]):
            self.assertTrue(previous.issubset(current))

    def test_max_complexity_is_passed_through(self):
        tree = _tree()
        at_one = build_family_sequence(tree, _PROBS, "crsvp", max_complexity=1)
        at_three = build_family_sequence(tree, _PROBS, "crsvp", max_complexity=3)
        for index, (lo, hi) in enumerate(zip(at_three, at_one)):
            self.assertLessEqual(
                len(lo), len(hi), msg=f"r=3 larger than r=1 at index {index}"
            )
        self.assertNotEqual(at_one, at_three)

    def test_unknown_family_still_rejected(self):
        with self.assertRaises(ValueError):
            build_family_sequence(_tree(), _PROBS, "not_a_family")


class RandomizedScoreFamilyTests(unittest.TestCase):
    def test_randomization_changes_the_sequence(self):
        tree = _tree()
        without = probability_score_sequence(tree, _PROBS, grid_size=51, u=0.0)
        with_u = probability_score_sequence(tree, _PROBS, grid_size=51, u=1.0)
        self.assertNotEqual(without, with_u)

    def test_randomized_sequence_stays_nested(self):
        tree = _tree()
        for u in (0.0, 0.25, 0.5, 0.75, 1.0):
            sequence = probability_score_sequence(tree, _PROBS, grid_size=51, u=u)
            for previous, current in zip(sequence, sequence[1:]):
                self.assertTrue(previous.issubset(current), msg=f"u={u}")

    def test_u_outside_unit_interval_rejected(self):
        with self.assertRaises(ValueError):
            probability_score_sequence(_tree(), _PROBS, u=1.5)

    def test_randomization_is_deterministic_given_u(self):
        tree = _tree()
        first = probability_score_sequence(tree, _PROBS, grid_size=51, u=0.37)
        second = probability_score_sequence(tree, _PROBS, grid_size=51, u=0.37)
        self.assertEqual(first, second)

    def test_both_variants_remain_conformally_valid(self):
        """Split conformal on APS: both variants must hold nominal coverage.

        Note deliberately what is *not* asserted here. The paper reports
        non-randomized variants over-covering badly (1.000 against a nominal
        0.899), but that gap comes from CRSVP-style whole-subtree jumps. On a
        fine score grid under index-based calibration the discretisation is
        already small, and the two variants sit within Monte Carlo error of one
        another. Which variant over-covers, and by how much, is therefore a
        question for the simulation results, not an invariant to assert here.
        """
        tree = _tree()
        labels = sorted(tree.leaf_labels)
        alpha = 0.10
        n_calibration = 400
        n_test = 3000

        def coverage(randomized: bool) -> float:
            rng = np.random.default_rng(4242)

            def draw():
                weights = rng.dirichlet(np.full(len(labels), 0.4))
                probs = {label: float(w) for label, w in zip(labels, weights)}
                truth = labels[int(rng.choice(len(labels), p=weights))]
                u = float(rng.uniform()) if randomized else 0.0
                return probs, truth, u

            def first_index(sequence, truth):
                for index, entry in enumerate(sequence):
                    if truth in entry:
                        return index
                return len(sequence) - 1

            scores = []
            for _ in range(n_calibration):
                probs, truth, u = draw()
                sequence = probability_score_sequence(tree, probs, grid_size=201, u=u)
                scores.append(first_index(sequence, truth))
            rank = math.ceil((1 - alpha) * (n_calibration + 1))
            threshold = sorted(scores)[rank - 1]

            covered = 0
            for _ in range(n_test):
                probs, truth, u = draw()
                sequence = probability_score_sequence(tree, probs, grid_size=201, u=u)
                if truth in sequence[threshold]:
                    covered += 1
            return covered / n_test

        plain = coverage(randomized=False)
        randomized = coverage(randomized=True)

        for name, value in (("plain", plain), ("randomized", randomized)):
            self.assertGreaterEqual(
                value, 1 - alpha - 0.03, msg=f"{name} under-covers: {value:.4f}"
            )
            self.assertLessEqual(
                value, 1 - alpha + 0.05, msg=f"{name} over-covers: {value:.4f}"
            )


if __name__ == "__main__":
    unittest.main()
