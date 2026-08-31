"""Tests for the paired-difference and decision helpers.

These decide whether HNCS is kept, so a silent bug here would corrupt the
conclusion rather than crash. Note the ordering deviation recorded as DEV-004:
unlike dart_icd_v2/crsvp.py, these helpers were written before their tests.
"""

from __future__ import annotations

import importlib.util
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "experiments" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


decision_report = _load("decision_report")


class PairedDifferenceTests(unittest.TestCase):
    def test_uses_only_shared_seeds(self):
        left = {0: 5.0, 1: 6.0, 2: 7.0}
        right = {1: 4.0, 2: 4.0, 3: 99.0}
        mean, mcse, n = decision_report._paired_difference(left, right)
        self.assertEqual(n, 2)
        self.assertAlmostEqual(mean, ((6.0 - 4.0) + (7.0 - 4.0)) / 2)
        self.assertTrue(math.isfinite(mcse))

    def test_pairing_is_not_a_difference_of_means(self):
        """Same marginal means, but the pairing is perfectly anti-correlated."""
        left = {0: 10.0, 1: 0.0}
        right = {0: 0.0, 1: 10.0}
        mean, mcse, n = decision_report._paired_difference(left, right)
        self.assertEqual(n, 2)
        self.assertAlmostEqual(mean, 0.0)
        # A difference of means would report zero uncertainty; the paired MCSE
        # must reflect the spread of the per-seed differences.
        self.assertGreater(mcse, 1.0)

    def test_no_shared_seeds_reports_nothing(self):
        mean, mcse, n = decision_report._paired_difference({0: 1.0}, {1: 2.0})
        self.assertEqual(n, 0)
        self.assertTrue(math.isnan(mean))


class VerdictTests(unittest.TestCase):
    def test_small_relative_to_noise_is_indistinguishable(self):
        verdict = decision_report._verdict(
            mean=0.10, mcse=0.20, baseline=1.0, direction="lower"
        )
        self.assertEqual(verdict, "indistinguishable")

    def test_statistically_clear_but_tiny_is_negligible(self):
        verdict = decision_report._verdict(
            mean=-0.001, mcse=0.00001, baseline=5.0, direction="lower"
        )
        self.assertEqual(verdict, "negligible")

    def test_clear_reduction_is_better_when_lower_is_better(self):
        verdict = decision_report._verdict(
            mean=-1.0, mcse=0.05, baseline=5.0, direction="lower"
        )
        self.assertEqual(verdict, "better")

    def test_exactly_zero_difference_is_never_a_regression(self):
        """Regression: an identical-on-every-seed metric was reported worse.

        When both methods score exactly 0 on every seed -- whole_label_rate is
        the real case -- mean, mcse and baseline are all 0. The mcse guard was
        skipped because mcse was not > 0, the relative guard because baseline
        was not > 0, and the fallback read `0.0 < 0` as "not improved" and
        returned "worse". That single verdict flipped an entire cell to
        "harmful" and would have corrupted the WP3 conclusion.
        """
        for direction in ("lower", "higher"):
            self.assertEqual(
                decision_report._verdict(
                    mean=0.0, mcse=0.0, baseline=0.0, direction=direction
                ),
                "indistinguishable",
                msg=f"direction={direction}",
            )

    def test_zero_difference_against_a_nonzero_baseline_is_not_a_regression(self):
        self.assertEqual(
            decision_report._verdict(
                mean=0.0, mcse=0.0, baseline=4.0, direction="lower"
            ),
            "indistinguishable",
        )

    def test_unanimous_nonzero_difference_from_a_zero_baseline_still_counts(self):
        """A metric that goes from never happening to sometimes happening."""
        verdict = decision_report._verdict(
            mean=0.02, mcse=0.0, baseline=0.0, direction="lower"
        )
        self.assertEqual(verdict, "worse")

    def test_clear_reduction_is_worse_when_higher_is_better(self):
        verdict = decision_report._verdict(
            mean=-1.0, mcse=0.05, baseline=5.0, direction="higher"
        )
        self.assertEqual(verdict, "worse")


class CellDecisionTests(unittest.TestCase):
    def test_multi_objective_gain_is_beneficial(self):
        verdicts = {
            "average_set_size": "better",
            "average_tree_complexity": "better",
            "extraneous_burden": "better",
            "set_precision": "better",
        }
        self.assertEqual(decision_report._cell_decision(verdicts), "beneficial")

    def test_complexity_gain_paid_for_by_bigger_sets_is_not_beneficial(self):
        """The high_ambiguity pattern the report insists must not be hidden."""
        verdicts = {
            "average_set_size": "worse",
            "average_tree_complexity": "better",
            "extraneous_burden": "worse",
            "set_precision": "worse",
        }
        self.assertEqual(decision_report._cell_decision(verdicts), "complexity_only")

    def test_pure_regression_is_harmful(self):
        verdicts = {
            "average_set_size": "worse",
            "average_tree_complexity": "indistinguishable",
            "extraneous_burden": "worse",
            "set_precision": "worse",
        }
        self.assertEqual(decision_report._cell_decision(verdicts), "harmful")

    def test_no_resolvable_difference_is_neutral(self):
        verdicts = {
            "average_set_size": "indistinguishable",
            "average_tree_complexity": "indistinguishable",
            "extraneous_burden": "indistinguishable",
            "set_precision": "indistinguishable",
        }
        self.assertEqual(decision_report._cell_decision(verdicts), "neutral")

    def test_smaller_sets_do_not_excuse_a_precision_collapse(self):
        verdicts = {
            "average_set_size": "better",
            "average_tree_complexity": "better",
            "extraneous_burden": "indistinguishable",
            "set_precision": "worse",
        }
        self.assertNotEqual(decision_report._cell_decision(verdicts), "beneficial")


class BeatsBaselineTests(unittest.TestCase):
    """This gates a publication claim, so it is tested explicitly.

    Table 10: "Khong vuot baseline hierarchical gan nhat -> Khong tuyen bo
    dong gop thuat toan HNCS". The bar must therefore be a Pareto improvement:
    better somewhere, worse nowhere.
    """

    def test_better_somewhere_and_worse_nowhere_is_a_win(self):
        verdicts = {
            "average_set_size": "better",
            "average_tree_complexity": "indistinguishable",
            "extraneous_burden": "negligible",
            "set_precision": "indistinguishable",
        }
        self.assertEqual(decision_report._beats_baseline(verdicts), "yes")

    def test_one_regression_denies_the_win(self):
        verdicts = {
            "average_set_size": "better",
            "average_tree_complexity": "better",
            "extraneous_burden": "worse",
            "set_precision": "better",
        }
        self.assertEqual(decision_report._beats_baseline(verdicts), "no")

    def test_a_precision_regression_also_denies_the_win(self):
        """Precision must count: tree complexity alone must not carry a claim."""
        verdicts = {
            "average_set_size": "better",
            "average_tree_complexity": "better",
            "extraneous_burden": "indistinguishable",
            "set_precision": "worse",
        }
        self.assertEqual(decision_report._beats_baseline(verdicts), "no")

    def test_no_resolvable_difference_is_not_a_win(self):
        verdicts = {
            "average_set_size": "indistinguishable",
            "average_tree_complexity": "indistinguishable",
            "extraneous_burden": "indistinguishable",
            "set_precision": "indistinguishable",
        }
        self.assertEqual(decision_report._beats_baseline(verdicts), "indistinguishable")

    def test_verdict_order_does_not_change_the_answer(self):
        better_first = {"average_set_size": "better", "extraneous_burden": "worse"}
        worse_first = {"extraneous_burden": "worse", "average_set_size": "better"}
        self.assertEqual(
            decision_report._beats_baseline(better_first),
            decision_report._beats_baseline(worse_first),
        )


class OverallVerdictTests(unittest.TestCase):
    """Maps the per-cell tally onto the four rows of Table 10."""

    def test_beneficial_everywhere_keeps_hncs_primary(self):
        self.assertEqual(
            decision_report._overall_verdict(beneficial=12, harmful=0, total=12),
            "keep_primary",
        )

    def test_beneficial_somewhere_and_harmful_nowhere_is_conditional(self):
        """Regression: this fell through to 'no resolvable difference'.

        With 2 beneficial cells and 0 harmful ones the tally matched none of
        the first three branches, so the summary announced that nothing could
        be distinguished -- the opposite of what the data showed.
        """
        self.assertEqual(
            decision_report._overall_verdict(beneficial=2, harmful=0, total=12),
            "conditional",
        )

    def test_mixed_benefit_and_harm_is_conditional(self):
        self.assertEqual(
            decision_report._overall_verdict(beneficial=3, harmful=2, total=12),
            "conditional",
        )

    def test_harm_without_benefit_demotes_hncs(self):
        self.assertEqual(
            decision_report._overall_verdict(beneficial=0, harmful=5, total=12),
            "flat_primary",
        )

    def test_harm_outweighing_benefit_demotes_hncs(self):
        self.assertEqual(
            decision_report._overall_verdict(beneficial=1, harmful=8, total=12),
            "flat_primary",
        )

    def test_nothing_resolvable_prefers_the_simpler_method(self):
        self.assertEqual(
            decision_report._overall_verdict(beneficial=0, harmful=0, total=12),
            "no_difference",
        )


class MethodRoleTests(unittest.TestCase):
    def test_ablation_modes_are_excluded_from_pairings(self):
        row = {
            "calibration_mode": "intersection", "family": "flat",
            "max_complexity": "1", "randomize": "False",
        }
        self.assertIsNone(decision_report._method_role(row))

    def test_randomized_and_plain_score_families_are_distinct_roles(self):
        base = {"calibration_mode": "dual", "family": "aps", "max_complexity": "1"}
        plain = decision_report._method_role({**base, "randomize": "False"})
        randomized = decision_report._method_role({**base, "randomize": "True"})
        self.assertEqual(plain, "aps")
        self.assertEqual(randomized, "aps_rand")

    def test_crsvp_role_carries_its_complexity_bound(self):
        row = {
            "calibration_mode": "dual", "family": "crsvp",
            "max_complexity": "3.0", "randomize": "False",
        }
        self.assertEqual(decision_report._method_role(row), "crsvp_r3")


if __name__ == "__main__":
    unittest.main()
