from __future__ import annotations

import itertools
import unittest
import numpy as np

from dart_icd_v2.core import ICDHierarchy, calibrate_dual_risk, hierarchy_nested_closure_sequence
from dart_icd_v2.baselines import flat_nested_sequence
from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.simulation import Scenario, generate_cases


class CoreRegressionTests(unittest.TestCase):
    def test_dp_matches_bruteforce(self):
        tree = ICDHierarchy(
            root="R",
            children={"R": ("A", "B"), "A": ("A1", "A2"), "B": ("B1", "B2")},
            leaf_labels={"A1", "A2", "B1", "B2"},
        )
        required = {"A1", "A2"}
        gamma = 1.5
        result = tree.close_required_set(required, gamma)
        candidates = ["R", "A", "B", "A1", "A2", "B1", "B2"]
        best = float("inf")
        for size in range(len(candidates) + 1):
            for subset in itertools.combinations(candidates, size):
                valid = True
                for x, y in itertools.combinations(subset, 2):
                    if tree.descendants(x).issuperset(tree.descendants(y)) or tree.descendants(y).issuperset(tree.descendants(x)):
                        valid = False
                        break
                if not valid:
                    continue
                covered = frozenset().union(*(tree.descendants(v) for v in subset)) if subset else frozenset()
                if required.issubset(covered):
                    cost = len(covered - required) / tree.n_labels + gamma * len(subset) / tree.n_labels
                    best = min(best, cost)
        self.assertAlmostEqual(result.cost, best, places=10)

    def test_sequences_and_dual_calibration(self):
        spec = build_synthetic_hierarchy(12, "balanced")
        scenario = Scenario(name="regression")
        cases = generate_cases(spec, 150, scenario, np.random.default_rng(5), split="calibration")
        for family in ("flat", "hncs"):
            if family == "flat":
                sequences = [flat_nested_sequence(spec.hierarchy, c.probabilities) for c in cases]
            else:
                sequences = [hierarchy_nested_closure_sequence(spec.hierarchy, c.probabilities, 2.0) for c in cases]
            calibration = calibrate_dual_risk(
                sequences,
                [c.supported for c in cases],
                [c.plausibility for c in cases],
                spec.hierarchy.leaf_labels,
                alpha=0.1,
                delta=0.2,
            )
            self.assertGreaterEqual(calibration.t_final, calibration.t_intersection)
            self.assertGreaterEqual(calibration.t_final, calibration.t_mass)


if __name__ == "__main__":
    unittest.main()
