from __future__ import annotations

import unittest
import numpy as np

from dart_icd_v2.families import probability_score_sequence
from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.simulation import MethodSpec, Scenario, generate_cases, run_method_on_cases


class HierarchyV2Tests(unittest.TestCase):
    def test_requested_hierarchy_sizes(self):
        for n in (12, 30, 40):
            for shape in ("balanced", "unbalanced"):
                spec = build_synthetic_hierarchy(n, shape)
                self.assertEqual(spec.hierarchy.n_labels, n)
                self.assertEqual(len(spec.chapter_of), n)
                self.assertEqual(len(spec.block_of), n)

    def test_probability_family_nested(self):
        spec = build_synthetic_hierarchy(12, "balanced")
        p = {label: i + 1 for i, label in enumerate(sorted(spec.hierarchy.leaf_labels))}
        for lam in (0.0, 0.03):
            seq = probability_score_sequence(spec.hierarchy, p, grid_size=31, raps_lambda=lam, k_reg=3)
            self.assertEqual(seq[0], frozenset())
            self.assertEqual(seq[-1], spec.hierarchy.leaf_labels)
            for a, b in zip(seq, seq[1:]):
                self.assertTrue(a.issubset(b))


class GeneratorV2Tests(unittest.TestCase):
    def test_support_sizes_include_three(self):
        spec = build_synthetic_hierarchy(30, "unbalanced")
        scenario = Scenario(
            name="three",
            support_size_probs=(0.0, 0.0, 1.0),
            annotator_omission=0.0,
            annotator_addition=0.0,
        )
        cases = generate_cases(spec, 50, scenario, np.random.default_rng(9), split="calibration")
        self.assertTrue(all(len(case.latent_supported) == 3 for case in cases))
        self.assertTrue(all(abs(sum(case.plausibility.values()) - 1.0) < 1e-8 for case in cases))

    def test_ood_mode_changes_rank_behavior(self):
        spec = build_synthetic_hierarchy(12, "balanced")
        scenario = Scenario(name="ood", model_mode_cal="aligned", model_mode_test="ood_cross_chapter")
        rng = np.random.default_rng(3)
        cal = generate_cases(spec, 80, scenario, rng, split="calibration")
        test = generate_cases(spec, 80, scenario, rng, split="test")
        cal_top_correct = np.mean([max(c.probabilities, key=c.probabilities.get) in c.supported for c in cal])
        test_top_correct = np.mean([max(c.probabilities, key=c.probabilities.get) in c.supported for c in test])
        self.assertGreater(cal_top_correct, test_top_correct)

    def test_all_families_run(self):
        spec = build_synthetic_hierarchy(12, "balanced")
        scenario = Scenario(name="basic", support_size_probs=(0.4, 0.4, 0.2), model_strength=2.5)
        rng = np.random.default_rng(11)
        cal = generate_cases(spec, 120, scenario, rng, split="calibration")
        test = generate_cases(spec, 120, scenario, rng, split="test")
        methods = [
            MethodSpec("flat_dual", "flat"),
            MethodSpec("hncs_dual", "hncs", gamma=2.0),
            MethodSpec("aps_dual", "aps", grid_size=51),
            MethodSpec("raps_dual", "raps", grid_size=51, raps_lambda=0.02, k_reg=3),
        ]
        for method in methods:
            result = run_method_on_cases(spec, cal, test, method, alpha=0.1, delta=0.2, dataset_seed=0)
            self.assertGreaterEqual(result["intersection_coverage"], 0.0)
            self.assertLessEqual(result["intersection_coverage"], 1.0)
            self.assertGreaterEqual(result["average_set_size"], 1.0)


if __name__ == "__main__":
    unittest.main()
