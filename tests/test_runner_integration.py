"""End-to-end checks that CRSVP and randomized variants run through the runner."""

from __future__ import annotations

import unittest
from dataclasses import asdict, replace
from unittest.mock import patch

import numpy as np

from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.simulation import MethodSpec, Scenario, generate_cases, run_method_on_cases
from experiments import run_v2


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
            result = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2, dataset_seed=0)
            self.assertGreaterEqual(result["intersection_coverage"], 0.0)
            self.assertLessEqual(result["intersection_coverage"], 1.0)
            self.assertGreaterEqual(result["average_set_size"], 1.0)
            self.assertGreaterEqual(result["average_tree_complexity"], 1.0)

    def test_randomized_variants_run_and_differ_from_plain(self):
        spec, cal, test = self._cases()
        plain = run_method_on_cases(
            spec, cal, test, MethodSpec("aps_dual", "aps", grid_size=51),
            alpha=0.1, delta=0.2, dataset_seed=0,
        )
        randomized = run_method_on_cases(
            spec, cal, test,
            MethodSpec("aps_rand_dual", "aps", grid_size=51, randomize=True, seed=3),
            alpha=0.1, delta=0.2, dataset_seed=0,
        )
        self.assertGreaterEqual(randomized["intersection_coverage"], 0.0)
        self.assertLessEqual(randomized["intersection_coverage"], 1.0)
        self.assertNotEqual(
            plain["average_set_size"], randomized["average_set_size"]
        )

    def test_randomized_run_is_reproducible_from_its_seed(self):
        spec, cal, test = self._cases()
        method = MethodSpec("aps_rand", "aps", grid_size=51, randomize=True, seed=7)
        first = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2, dataset_seed=0)
        second = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2, dataset_seed=0)
        self.assertEqual(first["average_set_size"], second["average_set_size"])
        self.assertEqual(
            first["intersection_coverage"], second["intersection_coverage"]
        )

    def test_crsvp_runs_on_the_forty_label_unbalanced_tree(self):
        spec, cal, test = self._cases(n_labels=40, shape="unbalanced")
        method = MethodSpec("crsvp_r3_dual", "crsvp", max_complexity=3)
        result = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2, dataset_seed=0)
        self.assertGreaterEqual(result["average_set_size"], 1.0)

    def test_target_methods_share_data_and_are_order_independent(self):
        methods = [MethodSpec("flat_dual", "flat"),
                   MethodSpec("lac_dual", "lac", grid_size=21),
                   MethodSpec("min", "lac", "set_min_cp", grid_size=21),
                   MethodSpec("max", "lac", "partial_max_cp", grid_size=21),
                   MethodSpec("mc1", "lac", "mc_cp", grid_size=21, seed=7),
                   MethodSpec("mc10", "lac", "mc_cp", grid_size=21, seed=7, mc_samples=10)]
        scenario = asdict(Scenario(name="basic"))
        scenario.pop("name")
        task = dict(n_labels=12, shape="balanced", scenario="basic", scenario_values=scenario,
                    methods=[asdict(m) for m in methods], seed=11, n_calibration=30,
                    n_test=20, alpha=.1, delta=.2)
        with patch.object(run_v2, "generate_cases", wraps=generate_cases) as generate:
            forward = run_v2._task_worker(task)
        self.assertEqual(generate.call_count, 2)  # once per split, not once per method
        reverse = run_v2._task_worker({**task, "methods": list(reversed(task["methods"]))})
        by_method = lambda data: {r["method"]: (r["calibrated_index"], r["average_set_size"],
                                               r["intersection_coverage"], r["missed_expert_mass"])
                                  for r in data}
        self.assertEqual(by_method(forward), by_method(reverse))
        spec = build_synthetic_hierarchy(12, "balanced")
        rng = np.random.default_rng(11)
        cal = generate_cases(spec, 30, Scenario(name="basic"), rng, "calibration")
        test = generate_cases(spec, 20, Scenario(name="basic"), rng, "test")
        local = [run_method_on_cases(spec, cal, test, m, .1, .2, dataset_seed=11) for m in methods]
        self.assertEqual(by_method(forward), by_method(local))

    def test_test_targets_never_influence_calibration_or_set_size(self):
        spec, cal, test = self._cases()
        changed_targets = [replace(case, supported=frozenset({case.primary}),
                                   plausibility={case.primary: 1.0}) for case in test]
        for mode in ("set_min_cp", "partial_max_cp", "mc_cp"):
            method = MethodSpec(mode, "lac", mode, mc_samples=10)
            before = run_method_on_cases(spec, cal, test, method, .1, .2, dataset_seed=0)
            after = run_method_on_cases(spec, cal, changed_targets, method, .1, .2, dataset_seed=0)
            self.assertEqual(before["calibrated_index"], after["calibrated_index"])
            self.assertEqual(before["average_set_size"], after["average_set_size"])

    def test_risk_ablations_select_their_own_thresholds(self):
        spec, cal, test = self._cases()
        results = {mode: run_method_on_cases(spec, cal, test, MethodSpec(mode, "flat", mode),
                                           alpha=.3, delta=.1, dataset_seed=0)
                   for mode in ("dual", "intersection", "mass")}
        self.assertNotEqual(results["intersection"]["calibrated_index"],
                            results["mass"]["calibrated_index"])
        self.assertEqual(results["dual"]["calibrated_index"],
                         max(results[mode]["calibrated_index"] for mode in ("intersection", "mass")))


if __name__ == "__main__":
    unittest.main()
