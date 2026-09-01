"""End-to-end checks that CRSVP and randomized variants run through the runner."""

from __future__ import annotations

import unittest

import numpy as np

from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.simulation import MethodSpec, Scenario, generate_cases, run_method_on_cases


class RunnerIntegrationTests(unittest.TestCase):
    def _cases(self, n_labels: int = 12, shape: str = "balanced"):
        spec = build_synthetic_hierarchy(n_labels, shape)
        scenario = Scenario(
            name="basic", support_size_probs=(0.4, 0.4, 0.2), model_strength=2.5
        )
        rng = np.random.default_rng(11)
        cal = generate_cases(spec, 120, scenario, rng, split="calibration")
        test = generate_cases(spec, 120, scenario, rng, split="test")
        return spec, cal, test

    def test_crsvp_methods_run_through_the_runner(self):
        spec, cal, test = self._cases()
        for max_complexity in (1, 3):
            method = MethodSpec(
                f"crsvp_r{max_complexity}_dual", "crsvp", max_complexity=max_complexity
            )
            result = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2)
            self.assertGreaterEqual(result["intersection_coverage"], 0.0)
            self.assertLessEqual(result["intersection_coverage"], 1.0)
            self.assertGreaterEqual(result["average_set_size"], 1.0)
            self.assertGreaterEqual(result["average_tree_complexity"], 1.0)

    def test_randomized_variants_run_and_differ_from_plain(self):
        spec, cal, test = self._cases()
        plain = run_method_on_cases(
            spec, cal, test, MethodSpec("aps_dual", "aps", grid_size=51),
            alpha=0.1, delta=0.2,
        )
        randomized = run_method_on_cases(
            spec, cal, test,
            MethodSpec("aps_rand_dual", "aps", grid_size=51, randomize=True, seed=3),
            alpha=0.1, delta=0.2,
        )
        self.assertGreaterEqual(randomized["intersection_coverage"], 0.0)
        self.assertLessEqual(randomized["intersection_coverage"], 1.0)
        self.assertNotEqual(
            plain["average_set_size"], randomized["average_set_size"]
        )

    def test_randomized_run_is_reproducible_from_its_seed(self):
        spec, cal, test = self._cases()
        method = MethodSpec("aps_rand", "aps", grid_size=51, randomize=True, seed=7)
        first = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2)
        second = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2)
        self.assertEqual(first["average_set_size"], second["average_set_size"])
        self.assertEqual(
            first["intersection_coverage"], second["intersection_coverage"]
        )

    def test_crsvp_runs_on_the_forty_label_unbalanced_tree(self):
        spec, cal, test = self._cases(n_labels=40, shape="unbalanced")
        method = MethodSpec("crsvp_r3_dual", "crsvp", max_complexity=3)
        result = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2)
        self.assertGreaterEqual(result["average_set_size"], 1.0)


if __name__ == "__main__":
    unittest.main()
