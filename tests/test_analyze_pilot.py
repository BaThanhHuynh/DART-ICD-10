"""Tests for the WP8 pilot analysis helpers.

These decide whether the pilot data can be read against the locked go/no-go
thresholds, so a silent bug here would corrupt a decision rather than crash.
The emphasis is deliberately on the cases that return a number when they should
return nothing: an empty denominator, a single annotator, unanimous agreement,
two identical rounds. The project has already paid once for a classification
function that mishandled an exact zero (DEV-005, trap B3).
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


ap = _load("analyze_pilot")


def _plaus(case, annotator, rnd, pairs, klass="supported"):
    return [
        {"case_id": case, "annotator_id": annotator, "round": str(rnd),
         "code": code, "class": klass, "points": str(points)}
        for code, points in pairs
    ]


class WilsonTests(unittest.TestCase):
    def test_matches_the_half_width_quoted_in_the_go_no_go_rules(self):
        """Section 1 claims ~8 pp half-width at p = 0.20, n = 100."""
        lo, hi = ap.wilson(20, 100)
        self.assertAlmostEqual((hi - lo) / 2, 0.078, places=3)

    def test_zero_successes_gives_a_lower_bound_of_zero(self):
        lo, hi = ap.wilson(0, 20)
        self.assertAlmostEqual(lo, 0.0, places=9)
        self.assertGreater(hi, 0.0)

    def test_empty_denominator_is_not_a_number(self):
        lo, hi = ap.wilson(0, 0)
        self.assertTrue(math.isnan(lo) and math.isnan(hi))


class VerdictTests(unittest.TestCase):
    def test_clearly_above_threshold_passes(self):
        self.assertEqual(ap.verdict(30, 100, 0.20), "dat")

    def test_clearly_below_threshold_is_a_clear_miss(self):
        self.assertEqual(ap.verdict(5, 100, 0.20), "khong_dat_ro")

    def test_sitting_on_the_threshold_is_grey_or_pass_but_never_a_clear_miss(self):
        self.assertNotEqual(ap.verdict(20, 100, 0.20), "khong_dat_ro")

    def test_empty_denominator_is_not_a_verdict(self):
        """N_bd can legitimately be 0: no case disagreed. That is not 'fail'."""
        self.assertEqual(ap.verdict(0, 0, 0.50), "khong_xac_dinh")

    def test_the_eight_point_margin_binds_at_small_n_but_not_at_n_100(self):
        """Same written rule, opposite behaviour by sample size. Report KQ-7."""
        # n = 100, threshold 0.20: no k satisfies the point estimate but fails
        # the margin, so the margin is inert.
        inert = [k for k in range(100 + 1)
                 if k / 100 >= 0.20 and ap.wilson(k, 100)[0] < 0.20 - ap.MARGIN]
        self.assertEqual(inert, [])
        # n = 20, threshold 0.50: it bites, pushing the effective bar to 13/20.
        self.assertEqual(ap.verdict(10, 20, 0.50), "vung_xam")
        self.assertEqual(ap.verdict(13, 20, 0.50), "dat")


class JsDivergenceTests(unittest.TestCase):
    def test_identical_rounds_give_exactly_zero_not_nan(self):
        p = {"J10": 0.6, "J11": 0.4}
        self.assertEqual(ap.js_divergence(p, dict(p)), 0.0)

    def test_disjoint_support_gives_the_maximum_of_one(self):
        """log base 2 is what puts the maximum at 1.0 and on the locked scale."""
        self.assertAlmostEqual(ap.js_divergence({"J10": 1.0}, {"K20": 1.0}), 1.0)

    def test_the_scale_is_log2_not_natural_log(self):
        """With ln the maximum would be ln 2 = 0.693 and every locked threshold
        would be read on the wrong scale, silently."""
        self.assertGreater(ap.js_divergence({"A": 1.0}, {"B": 1.0}), math.log(2) + 0.1)

    def test_empty_support_is_not_a_number(self):
        self.assertTrue(math.isnan(ap.js_divergence({}, {})))

    def test_never_returns_a_small_negative_from_rounding(self):
        p = {"A": 1 / 3, "B": 1 / 3, "C": 1 / 3}
        self.assertGreaterEqual(ap.js_divergence(p, dict(p)), 0.0)


class SpearmanTests(unittest.TestCase):
    def test_perfectly_monotone_is_one(self):
        self.assertAlmostEqual(ap.spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)

    def test_fewer_than_three_pairs_is_undefined(self):
        """The single-code case: a union vector of length 1 or 2."""
        self.assertTrue(math.isnan(ap.spearman([1.0], [1.0])))
        self.assertTrue(math.isnan(ap.spearman([1.0, 2.0], [1.0, 2.0])))

    def test_a_constant_variable_is_undefined_not_zero(self):
        """Reading q_sup over a mostly-zero codebook hits this constantly."""
        self.assertTrue(math.isnan(ap.spearman([0.0, 0.0, 0.0, 0.0], [1, 2, 3, 4])))

    def test_ties_use_average_ranks(self):
        self.assertAlmostEqual(ap.spearman([1, 1, 2, 3], [1, 1, 2, 3]), 1.0)


class KappaTests(unittest.TestCase):
    def test_perfect_agreement_across_two_categories_is_one(self):
        self.assertAlmostEqual(ap.fleiss_kappa([["A", "A"], ["B", "B"]]), 1.0)

    def test_systematic_disagreement_is_negative(self):
        self.assertAlmostEqual(ap.fleiss_kappa([["A", "B"], ["A", "B"]]), -1.0)

    def test_unanimity_on_a_single_category_is_undefined_not_one(self):
        """Everyone said 'A' for every case. There is no chance-agreement
        baseline to correct against, so kappa is undefined. Returning 1.0 here
        would report perfect reliability from a degenerate sample."""
        self.assertTrue(math.isnan(ap.fleiss_kappa([["A", "A"], ["A", "A"]])))

    def test_a_single_annotator_yields_no_agreement_information(self):
        self.assertTrue(math.isnan(ap.fleiss_kappa([["A"], ["B"], ["A"]])))

    def test_empty_input_is_undefined(self):
        self.assertTrue(math.isnan(ap.fleiss_kappa([])))

    def test_krippendorff_agrees_with_fleiss_on_perfect_agreement(self):
        self.assertAlmostEqual(ap.krippendorff_alpha([["A", "A"], ["B", "B"]]), 1.0)

    def test_krippendorff_handles_unequal_rater_counts(self):
        """This is the whole reason it is the branch for a rotating panel."""
        value = ap.krippendorff_alpha([["A", "A", "A"], ["B", "B"], ["A", "A"]])
        self.assertFalse(math.isnan(value))


class M10UnitTests(unittest.TestCase):
    """The single most consequential definition in the SAP (section 5.10)."""

    def test_completely_changed_mind_scores_zero_not_a_pass(self):
        rows = _plaus("C1", "D01", 1, [("J10", 100)]) + _plaus("C1", "D01", 2, [("K20", 100)])
        agree, total = ap.m10_class_label_retest(rows)
        self.assertEqual((agree, total), (0, 2))

    def test_the_whole_codebook_unit_would_have_passed_the_same_case(self):
        """Documents the trap rather than implementing it.

        With a 15-code codebook the same complete reversal scores 13/15 = 0.867,
        above the 0.80 threshold, because the 13 codes nobody used 'agree' on
        being absent. Measured in 20260909_WP8_unit_choice_v0.1.py.
        """
        codebook_size, touched = 15, 2
        self.assertGreaterEqual((codebook_size - touched) / codebook_size, 0.80)

    def test_identical_rounds_score_perfectly(self):
        rows = _plaus("C1", "D01", 1, [("J10", 60), ("J11", 40)]) + \
            _plaus("C1", "D01", 2, [("J10", 60), ("J11", 40)])
        self.assertEqual(ap.m10_class_label_retest(rows), (2, 2))

    def test_a_code_present_in_only_one_round_counts_as_a_mismatch(self):
        """Dropping it would hide exactly the instability G1 is looking for."""
        rows = _plaus("C1", "D01", 1, [("J10", 50), ("J11", 50)]) + \
            _plaus("C1", "D01", 2, [("J10", 100)])
        agree, total = ap.m10_class_label_retest(rows)
        self.assertEqual((agree, total), (1, 2))

    def test_no_retest_rounds_gives_an_empty_denominator(self):
        rows = _plaus("C1", "D01", 1, [("J10", 100)])
        self.assertEqual(ap.m10_class_label_retest(rows), (0, 0))


class DenominatorTests(unittest.TestCase):
    """M01 and M09 share a cause classification but have different denominators."""

    def test_no_disagreement_gives_an_empty_denominator_not_a_zero_rate(self):
        annotations = [
            {"case_id": "C1", "annotator_id": a, "round": "1",
             "primary_code": "J10", "insufficient": "false"}
            for a in ("D01", "D02", "D03")
        ]
        self.assertEqual(ap.disagreement_cases(annotations), set())
        hits, n = ap.m01_guideline_taxonomy([], set())
        self.assertEqual((hits, n), (0, 0))
        self.assertEqual(ap.verdict(hits, n, 0.50), "khong_xac_dinh")

    def test_retest_rounds_are_not_counted_as_a_second_opinion(self):
        """Round 2 is the same annotator changing their mind, not disagreement."""
        annotations = [
            {"case_id": "C1", "annotator_id": "D01", "round": "1",
             "primary_code": "J10", "insufficient": "false"},
            {"case_id": "C1", "annotator_id": "D01", "round": "2",
             "primary_code": "K20", "insufficient": "false"},
        ]
        self.assertEqual(ap.disagreement_cases(annotations), set())

    def test_m09_divides_by_all_cases_while_m01_divides_by_disagreements(self):
        a_sup = {"C1": {"J10", "J11"}, "C2": {"J10"}, "C3": {"K20", "K21"}}
        debrief = [
            {"case_id": "C1", "cause": "genuine_clinical"},
            {"case_id": "C3", "cause": "guideline_error"},
        ]
        self.assertEqual(ap.m09_substantive(a_sup, debrief), (1, 3))
        self.assertEqual(ap.m01_guideline_taxonomy(debrief, {"C1", "C3"}), (1, 2))


class M03Tests(unittest.TestCase):
    def test_prefers_the_adjudicated_status(self):
        adjudication = [
            {"case_id": "C1", "insufficient_final": "true"},
            {"case_id": "C2", "insufficient_final": "false"},
        ]
        self.assertEqual(ap.m03_insufficient(adjudication, []), (1, 2))

    def test_falls_back_to_a_majority_when_there_is_no_adjudication_step(self):
        annotations = [
            {"case_id": "C1", "annotator_id": "D01", "round": "1", "insufficient": "true"},
            {"case_id": "C1", "annotator_id": "D02", "round": "1", "insufficient": "true"},
            {"case_id": "C1", "annotator_id": "D03", "round": "1", "insufficient": "false"},
            {"case_id": "C2", "annotator_id": "D01", "round": "1", "insufficient": "true"},
            {"case_id": "C2", "annotator_id": "D02", "round": "1", "insufficient": "false"},
            {"case_id": "C2", "annotator_id": "D03", "round": "1", "insufficient": "false"},
        ]
        self.assertEqual(ap.m03_insufficient([], annotations), (1, 2))


class RetestSampleTests(unittest.TestCase):
    def test_an_insufficient_case_contributes_nothing_to_the_js_sample(self):
        """Found on the synthetic data: N_tr falls below 20 by exactly the number
        of test-retest cases that are INSUFFICIENT or carry no supported code.
        The stability sample is smaller than the locked list of 20 suggests, and
        the power analysis already showed 20 is not enough."""
        rows = (
            _plaus("C1", "D01", 1, [("J10", 100)])
            + _plaus("C1", "D01", 2, [("J10", 100)])
            + _plaus("C2", "D01", 1, [("J11", 0)], klass="conditional")
            + _plaus("C2", "D01", 2, [("J11", 0)], klass="conditional")
        )
        self.assertEqual(len(ap.m06_js_values(rows)), 1)

    def test_the_quantile_criteria_reduce_to_a_proportion(self):
        values = [0.0, 0.05, 0.30, 0.40]
        self.assertEqual(ap.m06_m11_tail(values, 0.25), (2, 4))
        self.assertEqual(ap.m06_m11_tail([], 0.25), (0, 0))


class RetestSelectionTests(unittest.TestCase):
    """M13, locked 2026-09-10 (Q2): the rule is fixed before round 1, the list
    is generated after it. That ordering is the whole point -- it is what makes
    N_tr actually 20 (KQ-8) without letting anyone pick convenient cases."""

    def _fixture(self):
        annotations, plausibility = [], []
        for i in range(1, 31):
            case = f"C{i:03d}"
            # C001 and C002 are unusable: insufficient, and no supported code.
            insufficient = case == "C001"
            annotations.append({
                "case_id": case, "annotator_id": "D01", "round": "1",
                "primary_code": "" if insufficient else "YY1.1",
                "insufficient": str(insufficient).lower(),
            })
            if insufficient or case == "C002":
                continue
            plausibility.append({
                "case_id": case, "annotator_id": "D01", "round": "1",
                "code": "YY1.1", "class": "supported", "points": "100",
            })
        return annotations, plausibility

    def test_returns_exactly_n_cases(self):
        annotations, plausibility = self._fixture()
        picked = ap.select_retest_cases(annotations, plausibility, "D01", 20, 20260909)
        self.assertEqual(len(picked), 20)

    def test_never_picks_an_unusable_case(self):
        """These are exactly the cases that contribute nothing to the JS sample."""
        annotations, plausibility = self._fixture()
        picked = ap.select_retest_cases(annotations, plausibility, "D01", 20, 20260909)
        self.assertNotIn("C001", picked)  # insufficient
        self.assertNotIn("C002", picked)  # no supported code

    def test_is_reproducible_from_the_seed(self):
        annotations, plausibility = self._fixture()
        first = ap.select_retest_cases(annotations, plausibility, "D01", 20, 20260909)
        second = ap.select_retest_cases(annotations, plausibility, "D01", 20, 20260909)
        self.assertEqual(first, second)

    def test_a_different_seed_gives_a_different_list(self):
        """Otherwise 'chosen by seed' would be decoration, not a commitment."""
        annotations, plausibility = self._fixture()
        locked = ap.select_retest_cases(annotations, plausibility, "D01", 20, 20260909)
        other = ap.select_retest_cases(annotations, plausibility, "D01", 20, 1)
        self.assertNotEqual(locked, other)

    def test_returns_what_it_can_when_too_few_are_usable(self):
        """Fewer than n usable cases is a finding to report, not a crash."""
        annotations, plausibility = self._fixture()
        picked = ap.select_retest_cases(annotations, plausibility, "D01", 50, 20260909)
        self.assertEqual(len(picked), 28)


if __name__ == "__main__":
    unittest.main()
