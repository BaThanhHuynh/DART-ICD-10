"""Tests for the WP8 pilot analysis helpers.

These decide whether the pilot data can be read against the locked go/no-go
thresholds, so a silent bug here would corrupt a decision rather than crash.
The emphasis is deliberately on the cases that return a number when they should
return nothing: an empty denominator, a single annotator, unanimous agreement,
two identical rounds. The project has already paid once for a classification
function that mishandled an exact zero (DEV-005, trap B3).
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import io
import json
import math
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "experiments" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ap = _load("analyze_pilot")
fake = _load("make_fake_pilot")
sr = _load("select_retest")

# The locked thresholds, read exactly the way the script reads them (DEV-015).
# No test carries a threshold of its own: a test with its own copy would pass
# while the script read something else, which is the failure DEV-015 ends.
T = ap.load_thresholds()
MARGIN = T["margin"]
CONFIG = json.loads((ROOT / "configs" / "pilot_analysis.json").read_text(encoding="utf-8"))
# DEV-042: with the shipped out_of_codebook_flag on, validate() wants the column on
# every annotation row. Hand-built rows follow the config, not a copy of the flag.
OOC_COLUMN = {"out_of_codebook": "false"} if CONFIG["out_of_codebook_flag"] else {}


def _config(**overrides):
    """The official config with a small bootstrap, so the suite stays fast."""
    return dict(CONFIG, bootstrap_resamples=200, **overrides)


def _plaus(case, annotator, rnd, pairs, klass="supported"):
    return [
        {"case_id": case, "annotator_id": annotator, "round": str(rnd),
         "code": code, "class": klass, "points": str(points)}
        for code, points in pairs
    ]


def _ann(case, annotator, rnd, day, insufficient=False, **extra):
    # Primary code empty by default: under VH-6 (a) that is legal on any ballot,
    # so these fixtures test the rule they name and nothing else. Tests of the
    # primary-code rule itself pass primary_code explicitly.
    return dict({"case_id": case, "annotator_id": annotator, "round": str(rnd),
                 "annotated_at": (date(2026, 10, 1) + timedelta(days=day)).isoformat(),
                 "primary_code": "",
                 "insufficient": str(insufficient).lower(), **OOC_COLUMN}, **extra)


def _tables(annotations, plausibility, adjudication=()):
    return {"annotations": list(annotations), "plausibility": list(plausibility),
            "adjudication": list(adjudication), "debrief": []}


def _fake_tables(seed=20260909):
    """make_fake_pilot output as it reads back from CSV: every value a string."""
    built = fake.build(100, 3, 20, seed, CONFIG["out_of_codebook_flag"])
    tables = {name: [{k: str(v) for k, v in row.items()} for row in rows]
              for name, rows in built.items()}
    # Generated data, marked as such: the flag load_pilot sets from the marker file
    # (QD4, DEV-023). Unmarked, its round 2 without an M13 list stops analyse().
    tables["du_lieu_gia"] = True
    return tables


def _write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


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
        self.assertEqual(ap.verdict(30, 100, 0.20, MARGIN), "dat")

    def test_clearly_below_threshold_is_a_clear_miss(self):
        self.assertEqual(ap.verdict(5, 100, 0.20, MARGIN), "khong_dat_ro")

    def test_sitting_on_the_threshold_is_grey_or_pass_but_never_a_clear_miss(self):
        self.assertNotEqual(ap.verdict(20, 100, 0.20, MARGIN), "khong_dat_ro")

    def test_empty_denominator_is_not_a_verdict(self):
        """N_bd can legitimately be 0: no case disagreed. That is not 'fail'."""
        self.assertEqual(ap.verdict(0, 0, 0.50, MARGIN), "khong_xac_dinh")

    def test_the_eight_point_margin_binds_at_small_n_but_not_at_n_100(self):
        """Same written rule, opposite behaviour by sample size. Report KQ-7."""
        # n = 100, threshold 0.20: no k satisfies the point estimate but fails
        # the margin, so the margin is inert.
        inert = [k for k in range(100 + 1)
                 if k / 100 >= 0.20 and ap.wilson(k, 100)[0] < 0.20 - MARGIN]
        self.assertEqual(inert, [])
        # n = 20, threshold 0.50: it bites, pushing the effective bar to 13/20.
        self.assertEqual(ap.verdict(10, 20, 0.50, MARGIN), "vung_xam")
        self.assertEqual(ap.verdict(13, 20, 0.50, MARGIN), "dat")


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
        self.assertEqual(ap.verdict(hits, n, 0.50, MARGIN), "khong_xac_dinh")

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
            {"case_id": "C1", "cause": "substantive_clinical_disagreement"},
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


class SchemaValidationTests(unittest.TestCase):
    """Asked for on 2026-09-11: data that breaks the schema stops the analysis.

    Before this, a duplicate row overwrote a q_sup value, a mistyped class fell
    out of A_sup, and a 10-day retest counted as valid -- all without a word.
    """

    def _valid(self):
        return (
            [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 14)],
            _plaus("C1", "D01", 1, [("K29", 60), ("K30", 40)])
            + _plaus("C1", "D01", 1, [("K80", 0)], klass="conditional")
            + _plaus("C1", "D01", 2, [("K29", 100)]),
        )

    def test_the_minimal_valid_fixture_passes(self):
        self.assertEqual(ap.validate(_tables(*self._valid()), _config()), [])

    def test_the_fake_generator_output_passes(self):
        """The synthetic data must obey the schema it exists to exercise."""
        self.assertEqual(ap.validate(_fake_tables(), _config()), [])

    def test_a_retest_sooner_than_14_days_is_rejected(self):
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 13)]
        problems = ap.validate(_tables(annotations, []), _config())
        self.assertEqual(len(problems), 1)
        self.assertIn("13 ngay < 14", problems[0])

    def test_a_retest_at_exactly_14_days_is_accepted(self):
        """'at least two weeks' -- the boundary is inclusive."""
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 14)]
        self.assertEqual(ap.validate(_tables(annotations, []), _config()), [])

    def test_the_interval_comes_from_the_config_not_the_code(self):
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 10)]
        self.assertEqual(ap.validate(_tables(annotations, []), _config(retest_min_days=7)), [])

    def test_a_retest_without_a_first_round_is_rejected(self):
        problems = ap.validate(_tables([_ann("C1", "D01", 2, 14)], []), _config())
        self.assertIn("khong co vong 1", problems[0])

    def test_a_date_that_is_not_iso_is_rejected(self):
        annotations = [_ann("C1", "D01", 1, 0)]
        annotations[0]["annotated_at"] = "01/10/2026"
        self.assertIn("khong phai ngay ISO", ap.validate(_tables(annotations, []), _config())[0])

    def test_a_conditional_code_carrying_points_is_rejected(self):
        plausibility = (_plaus("C1", "D01", 1, [("K29", 100)])
                        + _plaus("C1", "D01", 1, [("K80", 10)], klass="conditional"))
        problems = ap.validate(_tables([_ann("C1", "D01", 1, 0)], plausibility), _config())
        self.assertEqual(len(problems), 1)
        self.assertIn("conditional co 10 diem", problems[0])

    def test_a_contradicted_code_carrying_points_is_rejected(self):
        plausibility = (_plaus("C1", "D01", 1, [("K29", 100)])
                        + _plaus("C1", "D01", 1, [("K80", 5)], klass="contradicted"))
        problems = ap.validate(_tables([_ann("C1", "D01", 1, 0)], plausibility), _config())
        self.assertIn("contradicted co 5 diem", problems[0])

    def test_supported_points_that_do_not_sum_to_100_are_rejected(self):
        plausibility = _plaus("C1", "D01", 1, [("K29", 60), ("K30", 30)])
        problems = ap.validate(_tables([_ann("C1", "D01", 1, 0)], plausibility), _config())
        self.assertIn("tong diem supported = 90", problems[0])

    def test_an_insufficient_annotation_with_a_supported_code_is_rejected(self):
        plausibility = _plaus("C1", "D01", 1, [("K29", 100)])
        annotations = [_ann("C1", "D01", 1, 0, insufficient=True)]
        self.assertIn("INSUFFICIENT nhung co ma supported",
                      ap.validate(_tables(annotations, plausibility), _config())[0])

    def test_a_case_with_only_conditional_codes_is_legal(self):
        """A_sup can be empty without the case being INSUFFICIENT (WP4 assumption 1);
        the primary code is then left empty (VH-6 a)."""
        plausibility = _plaus("C1", "D01", 1, [("K80", 0)], klass="conditional")
        self.assertEqual(ap.validate(_tables([_ann("C1", "D01", 1, 0)], plausibility), _config()), [])

    def test_duplicate_keys_are_rejected_in_both_tables(self):
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 1, 0)]
        plausibility = _plaus("C1", "D01", 1, [("K29", 100), ("K29", 100)])
        problems = ap.validate(_tables(annotations, plausibility), _config())
        self.assertEqual(sum("trung khoa" in p for p in problems), 2)

    def test_a_mistyped_class_or_fractional_points_are_rejected(self):
        """'Supported' with a capital S would otherwise drop out of A_sup silently."""
        plausibility = (_plaus("C1", "D01", 1, [("K29", 100)], klass="Supported")
                        + _plaus("C2", "D01", 1, [("K29", "33.5")]))
        annotations = [_ann("C1", "D01", 1, 0), _ann("C2", "D01", 1, 0)]
        problems = ap.validate(_tables(annotations, plausibility), _config())
        self.assertTrue(any("class = 'Supported'" in p for p in problems))
        self.assertTrue(any("khong phai so nguyen" in p for p in problems))

    def test_every_violation_is_listed_not_only_the_first(self):
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 3)]
        plausibility = _plaus("C1", "D01", 1, [("K29", 50)])
        self.assertEqual(len(ap.validate(_tables(annotations, plausibility), _config())), 2)

    def test_analyse_stops_instead_of_skipping(self):
        annotations = [_ann("C1", "D01", 1, 0), _ann("C1", "D01", 2, 3)]
        # A synthetic fixture, marked as one (QD4): the single problem under test
        # is the 3-day retest, not the missing M13 list.
        tables = dict(_tables(annotations, []), du_lieu_gia=True)
        with self.assertRaises(ap.SchemaError) as caught:
            ap.analyse(tables, _config())
        self.assertEqual(len(caught.exception.problems), 1)

    def test_a_missing_adjudication_file_stops_the_load(self):
        """Schema v0.2 section 4: mandatory. v1.0 fell back to the majority rule."""
        tables = _fake_tables()
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("annotations", "plausibility", "debrief"):
                _write_csv(Path(tmp) / f"{name}.csv", tables[name])
            with self.assertRaises(ap.SchemaError):
                ap.load_pilot(Path(tmp), adjudication_present=True)

    def test_a_config_without_the_retest_interval_is_refused(self):
        config = {k: v for k, v in _config().items() if k != "retest_min_days"}
        self.assertIn("retest_min_days", ap.validate(_tables([], []), config)[0])

    def test_p90_cannot_be_switched_back_into_g1(self):
        """DEV-010 removed it from G1; the config may no longer say otherwise."""
        problems = ap.validate(_tables([], []), _config(js_p90_role="decision"))
        self.assertIn("DEV-010", problems[0])


class OutOfCodebookTests(unittest.TestCase):
    """VH-5: both branches installed; switching is a config change, not a code change."""

    ADJ = [
        {"case_id": "C1", "insufficient_final": "true", "out_of_codebook_final": "false"},
        {"case_id": "C2", "insufficient_final": "true", "out_of_codebook_final": "true"},
        {"case_id": "C3", "insufficient_final": "false", "out_of_codebook_final": "true"},
        {"case_id": "C4", "insufficient_final": "false", "out_of_codebook_final": "false"},
    ]

    def test_flag_off_keeps_the_rule_of_sap_v1(self):
        self.assertEqual(ap.m03_insufficient(self.ADJ, [], _config(out_of_codebook_flag=False)),
                         (2, 4))

    def test_an_out_of_codebook_case_never_counts_as_insufficient(self):
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator="all_cases")
        self.assertEqual(ap.m03_insufficient(self.ADJ, [], config), (1, 4))

    def test_the_in_codebook_denominator_drops_those_cases(self):
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator="in_codebook")
        self.assertEqual(ap.m03_insufficient(self.ADJ, [], config), (1, 2))

    def test_the_flag_without_a_decided_denominator_is_refused(self):
        """It moves G6, G4 and G1, so it must be a decision, not a default."""
        # The denominator is set explicitly rather than borrowed from the shipped
        # config, which has held a decided value since DEV-013 (2026-09-16).
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator=None)
        with self.assertRaises(ValueError):
            ap.m03_insufficient(self.ADJ, [], config)
        self.assertTrue(any("chua chot" in p for p in ap.validate(_tables([], []), config)))

    def test_the_majority_branch_reads_the_annotators_flags(self):
        annotations = [
            {"case_id": "C1", "round": "1", "insufficient": "true", "out_of_codebook": "true"},
            {"case_id": "C1", "round": "1", "insufficient": "true", "out_of_codebook": "true"},
            {"case_id": "C1", "round": "1", "insufficient": "true", "out_of_codebook": "false"},
            {"case_id": "C2", "round": "1", "insufficient": "true", "out_of_codebook": "false"},
            {"case_id": "C2", "round": "1", "insufficient": "true", "out_of_codebook": "false"},
            {"case_id": "C2", "round": "1", "insufficient": "false", "out_of_codebook": "false"},
        ]
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator="all_cases")
        self.assertEqual(ap.m03_insufficient([], annotations, config), (1, 2))

    def test_kappa_treats_an_out_of_codebook_vote_as_its_own_category(self):
        annotations = [
            {"case_id": "C1", "annotator_id": "D01", "round": "1", "primary_code": "",
             "insufficient": "true", "out_of_codebook": "true"},
            {"case_id": "C1", "annotator_id": "D02", "round": "1", "primary_code": "",
             "insufficient": "true", "out_of_codebook": "false"},
        ]
        on = _config(out_of_codebook_flag=True, out_of_codebook_denominator="all_cases")
        self.assertEqual(ap.kappa_units(annotations, "three_char", on),
                         [["OUT_OF_CODEBOOK", "INSUFFICIENT_INFORMATION"]])
        excluded = dict(on, insufficient_in_kappa="excluded")
        self.assertEqual(ap.kappa_units(annotations, "three_char", excluded), [])

    def test_a_column_present_while_the_flag_is_off_is_refused(self):
        annotations = [_ann("C1", "D01", 1, 0, out_of_codebook="false")]
        problems = ap.validate(_tables(annotations, []), _config(out_of_codebook_flag=False))
        self.assertIn("bo qua lang le", problems[0])

    def test_the_fake_pilot_has_out_of_codebook_cases_only_under_the_flag(self):
        """DEV-042: on, the in_codebook branch has cases to drop; off, no column at all."""
        built = fake.build(100, 3, 20, 20260909, True)
        tables = {name: [{k: str(v) for k, v in row.items()} for row in rows]
                  for name, rows in built.items()}
        tables["du_lieu_gia"] = True
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator="in_codebook")
        res = ap.analyse(tables, config)
        self.assertEqual((res["N_ooc"], res["M03"][1]), (2, 98))
        off = fake.build(100, 3, 20, 20260909)
        self.assertNotIn("out_of_codebook", off["annotations"][0])
        self.assertNotIn("out_of_codebook_final", off["adjudication"][0])

    def test_in_codebook_moves_every_n_ca_denominator_together(self):
        """M03, M05 and M09 must describe the same population."""
        tables = _fake_tables()
        for row in tables["annotations"]:
            row["out_of_codebook"] = "false"
        for i, row in enumerate(tables["adjudication"]):
            row["out_of_codebook_final"] = "true" if 10 <= i < 15 else "false"
        results = {}
        for denominator in ap.OOC_DENOMINATORS:
            config = _config(out_of_codebook_flag=True, out_of_codebook_denominator=denominator)
            res = ap.analyse(tables, config)
            results[denominator] = (res["M03"][1], res["M05"][1], res["M09"][1])
        self.assertEqual(results["all_cases"], (100, 100, 100))
        self.assertEqual(results["in_codebook"], (95, 95, 95))

    def test_the_reports_print_m09_on_both_denominators(self):
        """Q-D (go/no-go v1.1, DEV-056 e): G1a keeps the DEV-013 denominator, N_ca minus
        the out-of-codebook cases; both reports also print M09 on the whole N_ca."""
        config = _config(out_of_codebook_flag=True, out_of_codebook_denominator="in_codebook")
        res = ap.analyse(_fake_tables(), config)
        self.assertTrue("M09_all_cases" in res, "analyse() chua tinh M09 tren toan bo N_ca (Q-D)")
        (k, n), (k_all, n_all) = res["M09"], res["M09_all_cases"]
        self.assertEqual((n, n_all), (res["N_ca"] - res["N_ooc"], res["N_ca"]))
        self.assertNotEqual(n, n_all)
        g2 = ap.read_g2(thresholds=T)
        rows = ap.go_nogo(res, g2, T)
        out = io.StringIO()
        with mock.patch("sys.stdout", out):
            ap.report(res, config, rows)
        for text in (out.getvalue(), ap.report_md(res, config, rows, Path("du_lieu"), {}, g2)):
            m09 = [line for line in text.splitlines() if "M09" in line]
            self.assertTrue(any(f"{k}/{n}" in line for line in m09), m09)
            self.assertTrue(any(f"{k_all}/{n_all}" in line for line in m09), m09)


class NoPrimaryCodeTests(unittest.TestCase):
    def test_a_vote_with_no_primary_code_is_counted_not_hidden(self):
        """Such a vote cannot enter kappa. VH-6 (a) makes it legal; the report still
        says how many there were, because kappa then rests on a narrower sample.
        The fake data carries three: case C005 has no supported code (edge
        'no_supported'), so each of its three ballots leaves the primary empty."""
        tables = _fake_tables()
        base = ap.analyse(_fake_tables(), _config())["N_no_primary"]
        self.assertEqual(base, 3)
        # A case already in disagreement, so it already has its debrief row: blanking
        # a primary code elsewhere creates a disagreement with no debrief (DEV-056 a).
        disagreed = ap.disagreement_cases(tables["annotations"])
        row = next(r for r in tables["annotations"]
                   if r["round"] == "1" and r["insufficient"] == "false" and r["primary_code"]
                   and r["case_id"] in disagreed)
        row["primary_code"] = ""
        self.assertEqual(ap.analyse(tables, _config())["N_no_primary"], base + 1)


class FinalSetsTests(unittest.TestCase):
    def test_the_union_branch_keeps_cases_without_a_supported_code(self):
        """Found 2026-09-11: v1.0 built A_sup from supported rows only, so in the
        no-adjudication branch a case nobody supported vanished from N_ca, and M05
        and M09 read high."""
        annotations = [_ann("C1", "D01", 1, 0), _ann("C2", "D01", 1, 0, insufficient=True)]
        plausibility = _plaus("C1", "D01", 1, [("YY1.1", 60), ("YY1.2", 40)])
        a_sup = ap._final_sets([], plausibility, annotations)
        self.assertEqual(a_sup, {"C1": {"YY1.1", "YY1.2"}, "C2": set()})
        self.assertEqual(ap.m05_multi_support(a_sup), (1, 2))


class BootstrapTests(unittest.TestCase):
    def test_quantile_interpolates_between_order_statistics(self):
        self.assertAlmostEqual(ap.quantile([1, 2, 3, 4], 0.5), 2.5)
        self.assertAlmostEqual(ap.quantile([0, 10], 0.9), 9.0)
        self.assertTrue(math.isnan(ap.quantile([], 0.5)))

    def test_the_interval_is_reproducible_from_the_seed(self):
        units = [(1, 2), (2, 2), (0, 3), (3, 3), (1, 1)]
        first = ap.bootstrap_ci(units, ap._pooled_rate, 300, 20260909)
        self.assertEqual(first, ap.bootstrap_ci(units, ap._pooled_rate, 300, 20260909))

    def test_the_interval_brackets_the_estimate(self):
        units = [(1, 2), (2, 2), (0, 3), (3, 3), (1, 1), (2, 3)]
        lo, hi, _ = ap.bootstrap_ci(units, ap._pooled_rate, 500, 20260909)
        self.assertLessEqual(lo, ap._pooled_rate(units))
        self.assertGreaterEqual(hi, ap._pooled_rate(units))

    def test_undefined_resamples_are_counted_not_hidden(self):
        """Two cases, one category each: some resamples hold one category only."""
        _lo, _hi, undefined = ap.bootstrap_ci([["A", "A"], ["B", "B"]], ap.fleiss_kappa, 200, 7)
        self.assertGreater(undefined, 0)


def _row(name, *readings, combine="any"):
    return {"row": name, "combine": combine, "clauses": [{"reading": r} for r in readings]}


def _rows(**status):
    """Six rows in reading order, each with the single reading given (default: no match)."""
    return [_row(name, status.get(name, "khong_khop"), combine="all" if name == "G1" else "any")
            for name in ap.DECISION_ORDER]


class DecisionPathTests(unittest.TestCase):
    """SAP section 6: sequential, first match decides, G6 and G5 add up."""

    def test_the_first_matching_row_decides_and_later_rows_are_still_read(self):
        path = ap.decision_path(_rows(G3="khop", G1="khop"))
        self.assertEqual(path["roles"]["G3"], "decides")
        self.assertEqual([path["roles"][n] for n in ("G6", "G4", "G5", "G2", "G1")], ["after"] * 5)

    def test_g6_is_recorded_and_does_not_block_g1(self):
        path = ap.decision_path(_rows(G6="khop", G1="khop"))
        self.assertEqual((path["roles"]["G6"], path["roles"]["G1"]), ("recorded", "decides"))
        self.assertIn("THEM TANG defer", ap._summary(path))

    def test_a_grey_row_stops_the_automatic_reading(self):
        path = ap.decision_path(_rows(G4="vung_xam", G1="khop"))
        self.assertEqual(path["stop"], "G4")
        self.assertEqual(path["roles"]["G1"], "after")

    def test_g2_applies_only_to_data_that_pass_g1(self):
        self.assertEqual(ap.decision_path(_rows(G2="khop"))["status"]["G2"], "khong_khop")
        self.assertEqual(ap.decision_path(_rows(G2="khop", G1="khop"))["roles"]["G2"], "decides")

    def test_no_matching_row_is_said_out_loud(self):
        path = ap.decision_path(_rows())
        self.assertIsNone(path["stop"])
        self.assertIn("KHONG DONG NAO KHOP", ap._summary(path))

    def test_g1_needs_every_clause_and_ignores_the_descriptive_one(self):
        rows = _rows()
        rows[-1] = _row("G1", "khop", "khop", "khop", "mo_ta", combine="all")
        self.assertEqual(ap.decision_path(rows)["status"]["G1"], "khop")
        rows[-1] = _row("G1", "khop", "vung_xam", "khop", "mo_ta", combine="all")
        self.assertEqual(ap.decision_path(rows)["status"]["G1"], "chua_xac_dinh")


class GoNoGoReportTests(unittest.TestCase):
    """Asked for on 2026-09-11: the pilot report prints all six rows with a CI."""

    @classmethod
    def setUpClass(cls):
        cls.config = _config()
        cls.res = ap.analyse(_fake_tables(), cls.config)
        cls.g2 = ap.read_g2()
        cls.rows = ap.go_nogo(cls.res, cls.g2)

    def test_all_six_rows_in_reading_order(self):
        self.assertEqual([r["row"] for r in self.rows], ["G3", "G6", "G4", "G5", "G2", "G1"])

    def test_every_clause_carries_an_interval_or_says_why_not(self):
        for row in self.rows:
            for c in row["clauses"]:
                self.assertTrue(c["ci"].startswith("[") or c["ci"] in
                                ("khong ap dung", "khong co can tren huu han"), c)
                self.assertTrue(c["method"], c)

    def test_g1b_is_read_on_the_case_bootstrap_interval_dev055(self):
        """Codes within a case are not independent (Minh Hien, M10-c, 12/11/2026).

        Clustered example: 15 cases agree on all 5 codes, 3 on none -> 75/90.
        Wilson treats the 90 codes as independent and matches; the case bootstrap
        puts the lower bound under 0.72, so the clause is grey.
        """
        self.assertEqual(ap._m12(75, 90, 0.80, 0.08), "khop")
        res = dict(self.res, M10=(75, 90), M10_bootstrap_ci=(0.667, 0.944, 0))
        g1b = ap.go_nogo(res, self.g2)[-1]["clauses"][1]
        self.assertEqual(g1b["id"], "G1b")
        self.assertTrue(g1b["method"].startswith("bootstrap theo ca"), g1b["method"])
        self.assertEqual(g1b["ci"], "[0.667, 0.944]")
        self.assertEqual(g1b["reading"], "vung_xam")

    def test_p90_is_printed_but_descriptive_after_dev010(self):
        g1d = self.rows[-1]["clauses"][-1]
        self.assertEqual((g1d["id"], g1d["reading"]), ("G1d", "mo_ta"))
        self.assertNotEqual(g1d["estimate"], "n/a")

    def test_g2_is_read_from_the_confirmatory_table(self):
        """go/no-go section 3: 2/12 cells, both q_mismatch -- G2 does not match."""
        self.assertEqual((self.g2["beneficial"], self.g2["cells"]), (2, 12))
        self.assertFalse(self.g2["observation"])

    def test_the_four_non_proportion_clauses_are_read_by_ci_only(self):
        """DEV-014: no clause is read on the point estimate any more."""
        ci_only = {c["id"] for r in self.rows for c in r["clauses"] if c["rule"] == ap.CI_ONLY}
        self.assertEqual(ci_only, set(ap.CI_ONLY_CLAUSES))
        self.assertEqual(ci_only, {"G3b", "G5a", "G5b", "G1c"})

    def test_the_markdown_skeleton_has_the_six_items_of_section_10_3(self):
        md = ap.report_md(self.res, self.config, self.rows, Path("du_lieu"), {}, self.g2)
        for heading in ("## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6."):
            self.assertIn(heading, md)
        for row in self.rows:
            for c in row["clauses"]:
                self.assertIn(f"| {row['row']} | {c['id']} |", md)


_HASHSEED_PROBE = """
import hashlib, json, sys
sys.path.insert(0, sys.argv[1])
from experiments import analyze_pilot as ap, make_fake_pilot as fk
config = json.load(open(sys.argv[2], encoding="utf-8"))
built = fk.build(100, 3, 20, 20260909, config["out_of_codebook_flag"])
tables = {n: [{k: str(v) for k, v in r.items()} for r in rows] for n, rows in built.items()}
tables["du_lieu_gia"] = True
config["bootstrap_resamples"] = 50
res = ap.analyse(tables, config)
print(hashlib.sha256(repr(sorted((k, repr(v)) for k, v in res.items())).encode()).hexdigest())
"""


class HashSeedInvarianceTests(unittest.TestCase):
    """DEV-012 (Tri Tam, 2026-09-12): the same NumPy seed gave different data under
    another PYTHONHASHSEED. The pilot analysis must not share that property. It
    did, in the last bits: js_divergence summed floats while iterating a set. The
    printed report hid it because it rounds to four decimals (fixed 2026-09-15)."""

    def test_every_analysed_number_is_identical_under_any_hash_seed(self):
        digests = set()
        for seed in ("0", "1", "7"):
            run = subprocess.run(
                [sys.executable, "-c", _HASHSEED_PROBE, str(ROOT),
                 str(ROOT / "configs" / "pilot_analysis.json")],
                env=dict(os.environ, PYTHONHASHSEED=seed), capture_output=True, text=True,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            digests.add(run.stdout.strip())
        self.assertEqual(len(digests), 1)


class SelectRetestCommandTests(unittest.TestCase):
    """Asked for on 2026-09-11: a command, not a function only tests call."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        tables = _fake_tables()
        round1 = [r for r in tables["annotations"] if r["round"] == "1"]
        _write_csv(self.dir / "annotations.csv", round1)
        _write_csv(self.dir / "plausibility.csv",
                   [r for r in tables["plausibility"] if r["round"] == "1"])
        self.config = _config(retest_primary_annotator="D01")

    def tearDown(self):
        self._tmp.cleanup()

    def test_refuses_while_the_primary_annotator_is_not_configured(self):
        # The null is set explicitly rather than borrowed from the shipped config,
        # which has held "D01" since 2026-09-21 (Van Hoang, workbook v1.2 role table).
        with self.assertRaises(ValueError):
            sr.build_record(self.dir, _config(retest_primary_annotator=None))

    def test_the_record_holds_the_rule_output_and_its_hashes(self):
        record = sr.build_record(self.dir, self.config)
        expected = ap.select_retest_cases(ap._read(self.dir / "annotations.csv"),
                                          ap._read(self.dir / "plausibility.csv"), "D01", 20, 20260909)
        self.assertEqual(record["cases"], expected)
        self.assertEqual(record["n_selected"], 20)
        self.assertIsNone(record["finding"])
        self.assertEqual(record["cases_sha256"],
                         hashlib.sha256("\n".join(expected).encode("utf-8")).hexdigest())
        self.assertEqual(record["inputs_sha256"]["annotations.csv"],
                         hashlib.sha256((self.dir / "annotations.csv").read_bytes()).hexdigest())

    def test_the_same_round_one_files_give_the_same_list(self):
        first = sr.build_record(self.dir, self.config)["cases_sha256"]
        self.assertEqual(first, sr.build_record(self.dir, self.config)["cases_sha256"])

    def test_invalid_round_one_data_stops_the_selection(self):
        rows = ap._read(self.dir / "plausibility.csv")
        rows[0]["points"] = "99"
        _write_csv(self.dir / "plausibility.csv", rows)
        with self.assertRaises(sr.SchemaError):
            sr.build_record(self.dir, self.config)

    def test_an_existing_list_is_never_overwritten(self):
        output = self.dir / "list.json"
        output.write_text("{}", encoding="utf-8")
        argv = ["select_retest.py", "--data", str(self.dir), "--output", str(output)]
        with mock.patch.object(sys, "argv", argv), self.assertRaises(SystemExit):
            sr.main()
        self.assertEqual(output.read_text(encoding="utf-8"), "{}")


_FIXTURE: dict = {}


def _fixture():
    """The fake-data analysis, computed once and shared by the tests below."""
    if not _FIXTURE:
        _FIXTURE["res"] = ap.analyse(_fake_tables(), _config())
        _FIXTURE["g2"] = ap.read_g2()
    return _FIXTURE["res"], _FIXTURE["g2"]


class ThresholdsFileTests(unittest.TestCase):
    """DEV-015: governance/WP8_THRESHOLDS.json is the only source of a threshold.

    The point of these tests is the stopping, not the reading. A run that quietly
    falls back to a built-in number is exactly the failure DEV-010 already cost
    the project once: the G1 line changed in the document and the code went on
    comparing against the old rule without a word.
    """

    def _write(self, data) -> Path:
        path = Path(self.tmp.name) / "WP8_THRESHOLDS.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raw = json.loads(ap.THRESHOLDS_FILE.read_text(encoding="utf-8"))

    def test_the_file_the_script_points_at_is_the_governed_one(self):
        self.assertEqual(ap.THRESHOLDS_FILE, ROOT / "governance" / "WP8_THRESHOLDS.json")
        self.assertTrue(ap.THRESHOLDS_FILE.exists())

    def test_a_missing_file_stops_the_run(self):
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(Path(self.tmp.name) / "khong_co.json")
        self.assertIn("DUNG", str(caught.exception))

    def test_a_malformed_file_stops_the_run(self):
        path = Path(self.tmp.name) / "WP8_THRESHOLDS.json"
        path.write_text("{ nay khong phai JSON", encoding="utf-8")
        with self.assertRaises(ap.ThresholdsError):
            ap.load_thresholds(path)

    def test_a_missing_threshold_stops_the_run_and_is_named(self):
        raw = json.loads(json.dumps(self.raw))
        del raw["rows"]["G1"]["clauses"]["G1a"]["value"]
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(self._write(raw))
        self.assertIn("G1a", str(caught.exception))

    def test_a_threshold_that_is_not_a_number_stops_the_run(self):
        raw = json.loads(json.dumps(self.raw))
        raw["rows"]["G3"]["clauses"]["G3b"]["value"] = "0,35"
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(self._write(raw))
        self.assertIn("khong phai so", str(caught.exception))

    def test_a_changed_reading_order_stops_the_run(self):
        """The order is part of the rule (go/no-go section 2), not presentation."""
        raw = json.loads(json.dumps(self.raw))
        raw["reading_order"] = ["G1", "G2", "G3", "G4", "G5", "G6"]
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(self._write(raw))
        self.assertIn("reading_order", str(caught.exception))

    def test_putting_the_eight_point_margin_back_on_the_four_clauses_stops_the_run(self):
        """DEV-014 forbids it; a file that reinstates it is not a file to read."""
        raw = json.loads(json.dumps(self.raw))
        raw["reading_rule"]["ci_only_rule"]["grey_margin"] = 0.08
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(self._write(raw))
        self.assertIn("grey_margin", str(caught.exception))

    def test_a_file_that_drops_the_g1b_case_bootstrap_stops_the_run(self):
        """DEV-055: the file, not the script, says G1b is read on the case bootstrap."""
        raw = json.loads(json.dumps(self.raw))
        raw["reading_rule"]["proportion_rule"]["ci_by_clause"] = {}
        with self.assertRaises(ap.ThresholdsError) as caught:
            ap.load_thresholds(self._write(raw))
        self.assertIn("G1b", str(caught.exception))

    def test_the_script_carries_no_threshold_of_its_own(self):
        source = (ROOT / "experiments" / "analyze_pilot.py").read_text(encoding="utf-8")
        self.assertNotIn("THRESHOLDS = {", source)
        self.assertNotIn("MARGIN = 0.08", source)

    def test_the_numbers_actually_come_from_the_file(self):
        """Doctor one threshold; the reading must follow it, not a hidden copy."""
        doctored = dict(T, G3_kappa_3char=0.99)
        res, g2 = _fixture()
        rows = ap.go_nogo(res, g2, doctored)
        g3b = [c for r in rows for c in r["clauses"] if c["id"] == "G3b"][0]
        self.assertIn("0.99", g3b["threshold"])
        self.assertEqual(g3b["reading"], "khop")  # every plausible kappa CI is below 0.99

    def test_the_tail_cuts_of_m06_and_m11_come_from_the_file(self):
        doctored = dict(T, G1_js_median=0.0, js_p90_cut=1.0)
        res = ap.analyse(_fake_tables(), _config(), doctored)
        n_values = len(res["M06_values"])
        # cut 0.0: every strictly positive value is in the tail; cut 1.0: none is.
        self.assertEqual(res["M06_tail_g1"][1], n_values)
        self.assertEqual(res["M11_tail"], (0, n_values))


class CiOnlyReadingTests(unittest.TestCase):
    """DEV-014 (2026-09-16), go/no-go section 1.1: G3b, G5a, G5b, G1c.

    Match only when the whole 95% interval is on the matching side; clear fail
    only when it is wholly on the other side; grey in between. Reading these on
    the point estimate hid the uncertainty, and grey is resolved by section 4 --
    more cases, or the more conservative call -- never by moving a threshold.
    """

    def test_below_threshold_reads_match_fail_and_grey(self):
        self.assertEqual(ap.read_ci_only(0.10, 0.30, "below", 0.35), "khop")
        self.assertEqual(ap.read_ci_only(0.40, 0.60, "below", 0.35), "khong_khop")
        self.assertEqual(ap.read_ci_only(0.31, 0.47, "below", 0.35), "vung_xam")

    def test_above_threshold_reads_match_fail_and_grey(self):
        self.assertEqual(ap.read_ci_only(0.55, 0.80, "above", 0.50), "khop")
        self.assertEqual(ap.read_ci_only(0.20, 0.50, "above", 0.50), "khong_khop")
        self.assertEqual(ap.read_ci_only(0.45, 0.70, "above", 0.50), "vung_xam")

    def test_at_most_includes_its_own_boundary(self):
        self.assertEqual(ap.read_ci_only(0.20, 0.50, "at_most", 0.50), "khop")
        self.assertEqual(ap.read_ci_only(0.51, 0.70, "at_most", 0.50), "khong_khop")
        self.assertEqual(ap.read_ci_only(0.40, 0.60, "at_most", 0.50), "vung_xam")

    def test_an_interval_that_straddles_the_threshold_is_always_grey(self):
        """Whatever the direction, an interval containing the threshold decides nothing."""
        for op, threshold in (("below", 0.35), ("at_most", 0.50), ("above", 0.50)):
            with self.subTest(op=op):
                reading = ap.read_ci_only(threshold - 0.05, threshold + 0.05, op, threshold)
                self.assertEqual(reading, "vung_xam")

    def test_an_undefined_interval_is_not_a_reading(self):
        nan = float("nan")
        self.assertEqual(ap.read_ci_only(nan, nan, "below", 0.35), "khong_xac_dinh")

    def test_the_two_intervals_quoted_in_dev014_are_grey_not_decisions(self):
        """The intervals of the deviation entry, read the old way and the new way.

        Point estimates: kappa 0.41 would have read 'khong_khop' at G3b, and a
        Spearman of 0.44 would have fired G5 -- 'ha q_sup' -- on an interval that
        covers almost the whole range of the coefficient.
        """
        self.assertEqual(ap.read_ci_only(0.310, 0.468, "below", 0.35), "vung_xam")
        self.assertEqual(ap.read_ci_only(0.242, 0.908, "below", 0.50), "vung_xam")

    def test_the_eight_point_margin_is_not_applied_to_these_four(self):
        """A share of 12/20 at G5a: the margin would pass it, the CI rule does not."""
        k, n, threshold = 13, 20, 0.50
        self.assertEqual(ap.verdict(k, n, threshold, MARGIN), "dat")
        lo, hi = ap.wilson(k, n)
        self.assertEqual(ap.read_ci_only(lo, hi, "above", threshold), "vung_xam")

    def test_a_grey_clause_leaves_the_row_unread_rather_than_guessing(self):
        row = {"row": "G5", "combine": "any", "clauses": [
            {"id": "G5a", "reading": "vung_xam"}, {"id": "G5b", "reading": "khong_khop"}]}
        self.assertEqual(ap._row_status(row), "chua_xac_dinh")

    def test_the_grey_zone_is_named_in_both_reports(self):
        res, g2 = _fixture()
        rows = ap.go_nogo(res, g2, T)
        grey = [c["id"] for r in rows for c in r["clauses"] if c["reading"] == "vung_xam"]
        md = ap.report_md(res, _config(), rows, Path("du_lieu"), {}, g2)
        if grey:
            self.assertIn("Vùng xám", md)
            for cid in grey:
                self.assertIn(cid, md.split("Vùng xám")[1])
        self.assertIn("chỉ theo CI 95 %", md)


class ThresholdsMatchTheLockedDocumentTests(unittest.TestCase):
    """The JSON is a transcription of WP8_GO_NOGO_RULES_v1.0.md section 2.

    Two files hold the same numbers because one has to be machine-readable; the
    rule of DEV-015 is that they change in the same commit. This test is what
    makes that rule enforceable instead of a promise.
    """

    @classmethod
    def setUpClass(cls):
        doc = ROOT / "BaoCao" / "BaThanh" / "file_nop" / "wp_ky_thuat" / "WP8_GO_NOGO_RULES_v1.0.md"
        cls.text = doc.read_text(encoding="utf-8")
        cls.rows = {}
        for line in cls.text.splitlines():
            for name in ("G1", "G2", "G3", "G4", "G5", "G6"):
                if line.startswith(f"| **{name}** |"):
                    cls.rows[name] = line

    @staticmethod
    def _pct(value: float) -> str:
        return f"{value * 100:g}%"

    @staticmethod
    def _dec(value: float) -> str:
        return f"{value:.2f}".replace(".", ",")

    def test_section_two_still_has_all_six_rows(self):
        self.assertEqual(len(self.rows), 6)

    def test_every_proportion_threshold_appears_in_its_row(self):
        expected = {
            "G3": [self._pct(T["G3_guideline_taxonomy"]), self._dec(T["G3_kappa_3char"])],
            "G6": [self._pct(T["G6_insufficient"]), self._dec(T["G6_insufficient_ci"])],
            "G4": [self._pct(T["G4_multi_support"]), self._dec(T["G4_multi_support_ci"])],
            "G5": [self._dec(T["G5_js_median"]), self._dec(T["G5_spearman"])],
            "G2": [f"{T['G2_min_beneficial']}/{T['G2_cells']}"],
            "G1": [self._pct(T["G1_substantive_disagreement"]),
                   self._dec(T["G1_class_label_retest"]), self._dec(T["G1_js_median"])],
        }
        for name, tokens in expected.items():
            for token in tokens:
                with self.subTest(row=name, token=token):
                    self.assertIn(token, self.rows[name])

    def test_the_reading_order_of_the_file_is_the_order_of_the_document(self):
        order = [name for line in self.text.splitlines() for name in ("G1", "G2", "G3", "G4", "G5", "G6")
                 if line.startswith(f"| **{name}** |")]
        self.assertEqual(order, list(ap.DECISION_ORDER))

    def test_the_eight_point_margin_of_section_one_is_the_one_in_the_file(self):
        self.assertIn(f"{T['margin'] * 100:g} điểm phần trăm", self.text)

    def test_section_one_one_names_exactly_the_four_ci_only_clauses(self):
        section = self.text.split("### 1.1.")[1].split(chr(10) + "## ")[0]
        for clause in ap.CI_ONLY_CLAUSES:
            self.assertIn(f"**{clause}**", section)
        self.assertIn("Không** áp biên", section)

    def test_the_mismatch_group_of_g2_is_the_one_wp3_pre_specified(self):
        decision = (ROOT / "docs" / "DECISION_WP3.md").read_text(encoding="utf-8")
        for scenario in T["G2_mismatch_group"]:
            self.assertIn(scenario, decision)

    def test_the_retest_protocol_numbers_agree_with_the_config(self):
        config = _config()
        raw = json.loads(ap.THRESHOLDS_FILE.read_text(encoding="utf-8"))
        self.assertEqual(raw["protocol"]["retest_min_days"], config["retest_min_days"])
        self.assertEqual(raw["protocol"]["retest_n"], config["retest_n"])
        self.assertIn(f"**{raw['protocol']['retest_min_days']} ngày**", self.text)

class DescriptiveSap7Tests(unittest.TestCase):
    """SAP section 7 metrics that the script listed as 'not installed' until 26/09.

    Descriptive only: none of them is read against a threshold. The tests pin the
    cases where a descriptive number is easiest to get quietly wrong -- a flag
    that must count as a label, a pair with nothing to compare, and the one
    identity that ties raw agreement to kappa.
    """

    def _row(self, case, ann, rnd, code, insufficient="false"):
        return {"case_id": case, "annotator_id": ann, "round": str(rnd),
                "primary_code": code, "insufficient": insufficient, **OOC_COLUMN}

    def test_raw_agreement_on_the_three_textbook_units(self):
        self.assertEqual(ap.raw_agreement([["A", "A", "A"]]), 1.0)
        self.assertEqual(ap.raw_agreement([["A", "B", "C"]]), 0.0)
        self.assertAlmostEqual(ap.raw_agreement([["A", "A", "B"]]), 1 / 3)

    def test_raw_agreement_is_the_observed_agreement_inside_kappa(self):
        units = [["A", "A", "B"], ["A", "A", "A"], ["B", "C", "B"], ["C", "C", "C"]]
        p_o = ap.raw_agreement(units)
        ratings = [c for u in units for c in u]
        p_e = sum((ratings.count(c) / len(ratings)) ** 2 for c in set(ratings))
        self.assertAlmostEqual(ap.fleiss_kappa(units), (p_o - p_e) / (1 - p_e))

    def test_raw_agreement_skips_single_votes_and_is_nan_when_empty(self):
        self.assertEqual(ap.raw_agreement([["A"], ["A", "A"]]), 1.0)
        self.assertTrue(math.isnan(ap.raw_agreement([["A"]])))

    def test_retest_primary_code_depends_on_the_level(self):
        rows = [self._row("C1", "D01", 1, "YY1.1"), self._row("C1", "D01", 2, "YY1.2")]
        config = _config()
        self.assertEqual(ap.retest_primary_code(rows, "three_char", config), (1, 1))
        self.assertEqual(ap.retest_primary_code(rows, "full", config), (0, 1))

    def test_insufficient_is_a_label_in_the_retest_of_the_primary_code(self):
        config = _config()
        both = [self._row("C1", "D01", 1, "", "true"), self._row("C1", "D01", 2, "", "true")]
        one = [self._row("C1", "D01", 1, "YY1.1"), self._row("C1", "D01", 2, "", "true")]
        self.assertEqual(ap.retest_primary_code(both, "full", config), (1, 1))
        self.assertEqual(ap.retest_primary_code(one, "full", config), (0, 1))

    def test_a_round_without_its_partner_is_not_a_pair(self):
        rows = [self._row("C1", "D01", 1, "YY1.1"), self._row("C2", "D01", 2, "YY1.1")]
        self.assertEqual(ap.retest_primary_code(rows, "full", _config()), (0, 0))

    def _plaus(self, case, rnd, supported):
        return [{"case_id": case, "annotator_id": "D01", "round": str(rnd), "code": c,
                 "class": "supported", "points": "50"} for c in supported]

    def test_jaccard_identical_disjoint_and_partial(self):
        same = self._plaus("C1", 1, ["A", "B"]) + self._plaus("C1", 2, ["A", "B"])
        apart = self._plaus("C1", 1, ["A"]) + self._plaus("C1", 2, ["B"])
        half = self._plaus("C1", 1, ["A", "B"]) + self._plaus("C1", 2, ["A", "C"])
        self.assertEqual(ap.retest_jaccard(same), (1.0, 1, 0))
        self.assertEqual(ap.retest_jaccard(apart), (0.0, 1, 0))
        self.assertEqual(ap.retest_jaccard(half), (1 / 3, 1, 0))

    def test_jaccard_of_two_empty_rounds_is_undefined_not_zero_or_one(self):
        rows = [{"case_id": "C1", "annotator_id": "D01", "round": str(r), "code": "A",
                 "class": "conditional", "points": "0"} for r in (1, 2)]
        mean, used, undefined = ap.retest_jaccard(rows)
        self.assertTrue(math.isnan(mean))
        self.assertEqual((used, undefined), (0, 1))

    def test_the_fake_pilot_prints_every_sap7_metric_and_nothing_is_left_pending(self):
        res, g2 = _fixture()
        for level in ("chapter", "three_char", "full"):
            self.assertTrue(0.0 <= res["raw_agreement"][level] <= 1.0)
            k, n = res["retest_primary"][level]
            self.assertTrue(0 < n and 0 <= k <= n)
        # coarser level can only agree more often
        ra = res["raw_agreement"]
        self.assertGreaterEqual(ra["chapter"], ra["three_char"])
        self.assertGreaterEqual(ra["three_char"], ra["full"])
        md = ap.report_md(res, _config(), ap.go_nogo(res, g2, T), Path("du_lieu"), {}, g2)
        self.assertIn("Raw agreement mã chính", md)
        self.assertIn("Jaccard tập mã supported", md)
        self.assertNotIn("Chưa cài (SAP §7", md)

class RetestListCrossCheckTests(unittest.TestCase):
    """M13, closing step (26/09): round 2 must hold exactly the generated list.

    Possible only since the primary annotator was fixed to D01 (Van Hoang,
    2026-09-21). The list protects nothing unless someone checks afterwards that
    the cases re-annotated are the cases the rule chose.
    """

    def setUp(self):
        self.tables = _fake_tables()
        self.config = _config(retest_primary_annotator="D01")
        done = sorted({r["case_id"] for r in self.tables["annotations"]
                       if r["round"] == "2" and r["annotator_id"] == "D01"})
        self.record = self._record(done)

    @staticmethod
    def _record(cases, primary="D01"):
        return {"cases": list(cases), "primary_annotator": primary,
                "cases_sha256": hashlib.sha256("\n".join(cases).encode("utf-8")).hexdigest()}

    def test_a_list_that_matches_round_two_passes_and_is_reported(self):
        self.assertEqual(ap.check_retest_list(self.tables["annotations"], self.record, self.config), [])
        tables = dict(self.tables, retest_list=self.record)
        res = ap.analyse(tables, self.config)
        self.assertEqual(res["retest_list_sha256"], self.record["cases_sha256"])
        md = ap.report_md(res, self.config, ap.go_nogo(res, ap.read_g2(thresholds=T), T),
                          Path("du_lieu"), {}, ap.read_g2(thresholds=T))
        self.assertIn("đã đối chiếu với vòng 2, khớp", md)

    def test_extra_and_missing_cases_are_both_named(self):
        cases = self.record["cases"][1:] + ["C999"]
        problems = ap.check_retest_list(self.tables["annotations"], self._record(cases), self.config)
        text = " ".join(problems)
        self.assertIn("NGOAI danh sach", text)
        self.assertIn(self.record["cases"][0], text)
        self.assertIn("CHUA gan lai: C999", text)

    def test_a_list_edited_after_it_was_written_is_caught_by_its_own_hash(self):
        record = dict(self.record, cases=list(reversed(self.record["cases"])))
        problems = ap.check_retest_list(self.tables["annotations"], record, self.config)
        self.assertTrue(any("cases_sha256" in p for p in problems))

    def test_a_list_for_another_annotator_is_refused(self):
        record = self._record(self.record["cases"], primary="D02")
        problems = ap.check_retest_list(self.tables["annotations"], record, self.config)
        self.assertTrue(any("'D02'" in p for p in problems))

    def test_round_two_by_someone_other_than_the_primary_is_refused(self):
        annotations = [dict(r) for r in self.tables["annotations"]]
        for row in annotations:
            if row["round"] == "2":
                row["annotator_id"] = "D02"
                break
        problems = ap.check_retest_list(annotations, self.record, self.config)
        self.assertTrue(any("khong phai bac si chinh: D02" in p for p in problems))

    def test_a_mismatch_stops_the_analysis(self):
        tables = dict(self.tables, retest_list=self._record(["C999"]))
        with self.assertRaises(ap.SchemaError):
            ap.analyse(tables, self.config)

    def test_without_a_list_the_report_says_it_was_not_checked(self):
        res, g2 = _fixture()
        self.assertIsNone(res["retest_list_sha256"])
        md = ap.report_md(res, _config(), ap.go_nogo(res, g2, T), Path("du_lieu"), {}, g2)
        self.assertIn("chưa đối chiếu", md)

    def test_the_fake_generator_does_not_follow_m13_by_design(self):
        """make_fake_pilot retests the first 20 cases so the edge cases (an
        INSUFFICIENT case, a case with no supported code) land in round 2 and
        exercise KQ-8. The rule would never pick them. The cross-check must say so."""
        demo = json.loads((ROOT / "BaoCao" / "MinhHien" / "du_lieu" / "pilot_gia_v0.2"
                           / "danh_sach_retest_demo.json").read_text(encoding="utf-8"))
        problems = ap.check_retest_list(self.tables["annotations"], demo, self.config)
        self.assertEqual(len(problems), 2)

class PrimaryCodeAndDebriefSchemaTests(unittest.TestCase):
    """26/09: two rules the workbook v1.2 enforces at data entry and the analysis
    did not -- VH-6 (a) on the primary code, and the debrief cause vocabulary.

    The cause one mattered: the workbook writes 'substantive_clinical_disagreement'
    where M09 counted 'genuine_clinical', and nothing checked the column. Real
    data would have produced M09 = 0 -- the input of G1a -- without a word.
    """

    def test_a_primary_code_outside_its_own_ballot_is_rejected(self):
        plausibility = _plaus("C1", "D01", 1, [("K29", 100)])
        ok = [_ann("C1", "D01", 1, 0, primary_code="K29")]
        bad = [_ann("C1", "D01", 1, 0, primary_code="K35")]
        self.assertEqual(ap.validate(_tables(ok, plausibility), _config()), [])
        problems = ap.validate(_tables(bad, plausibility), _config())
        self.assertEqual(len(problems), 1)
        self.assertIn("VH-6", problems[0])

    def test_the_ballot_is_the_annotators_own_not_the_cases(self):
        """D02 supporting K35 does not license D01 to name it."""
        plausibility = (_plaus("C1", "D01", 1, [("K29", 100)])
                        + _plaus("C1", "D02", 1, [("K35", 100)]))
        annotations = [_ann("C1", "D01", 1, 0, primary_code="K35")]
        self.assertEqual(len(ap.validate(_tables(annotations, plausibility), _config())), 1)

    def test_a_primary_code_on_a_conditional_only_ballot_is_rejected(self):
        plausibility = _plaus("C1", "D01", 1, [("K80", 0)], klass="conditional")
        annotations = [_ann("C1", "D01", 1, 0, primary_code="K80")]
        self.assertEqual(len(ap.validate(_tables(annotations, plausibility), _config())), 1)

    def _debrief(self, *rows):
        tables = _tables([], [])
        tables["debrief"] = [dict({"case_id": c, "cause": cause}, **extra) for c, cause, extra in rows]
        return tables

    def test_the_old_schema_label_is_now_a_violation_not_a_silent_zero(self):
        problems = ap.validate(self._debrief(("C1", "genuine_clinical", {})), _config())
        self.assertEqual(len(problems), 1)
        self.assertIn("genuine_clinical", problems[0])

    def test_every_workbook_cause_is_accepted(self):
        rows = [(f"C{i}", cause, {}) for i, cause in enumerate(ap.DEBRIEF_CAUSES)]
        self.assertEqual(ap.validate(self._debrief(*rows), _config()), [])

    def test_a_second_debrief_row_for_one_case_is_rejected(self):
        problems = ap.validate(self._debrief(("C1", "guideline_error", {}),
                                             ("C1", "taxonomy_error", {})), _config())
        self.assertEqual(len(problems), 1)

    def test_cause_secondary_may_be_empty_but_not_foreign(self):
        ok = self._debrief(("C1", "guideline_error", {"cause_secondary": ""}))
        bad = self._debrief(("C1", "guideline_error", {"cause_secondary": "khac"}))
        self.assertEqual(ap.validate(ok, _config()), [])
        self.assertEqual(len(ap.validate(bad, _config())), 1)

    def test_m09_reads_the_workbook_label(self):
        a_sup = {"C1": {"A", "B"}}
        debrief = [{"case_id": "C1", "cause": "substantive_clinical_disagreement"}]
        self.assertEqual(ap.m09_substantive(a_sup, debrief), (1, 1))

    def test_the_generator_speaks_the_workbook_vocabulary(self):
        self.assertEqual(tuple(fake.CAUSES), ap.DEBRIEF_CAUSES)

    def test_the_fake_pilot_has_substantive_disagreement_to_count(self):
        """Guard against the silent zero coming back through a relabel."""
        res, _ = _fixture()
        self.assertGreater(res["M09"][0], 0)


class QVoteTests(unittest.TestCase):
    """QD8 (decision minutes v1.5, 2026-09-29): q_vote and its entropy, descriptive
    only under SAP section 7.

    The tests pin what the definition settles in words and code could quietly
    get wrong: a flag is a label, an empty primary code is not a ballot, a case
    with no ballot is not a zero, and a retest is not a fourth vote.
    """

    def _row(self, case, ann, rnd, code, insufficient="false", **extra):
        return dict({"case_id": case, "annotator_id": ann, "round": str(rnd),
                     "primary_code": code, "insufficient": insufficient, **OOC_COLUMN}, **extra)

    def _case(self, *codes, case="C1"):
        """One round-1 ballot per code; 'INSUFF' stands for the flag, '' for VH-6."""
        return [self._row(case, f"D0{i}", 1, "" if c == "INSUFF" else c,
                          "true" if c == "INSUFF" else "false")
                for i, c in enumerate(codes, start=1)]

    @staticmethod
    def _h(*shares):
        return -sum(p * math.log2(p) for p in shares)

    def test_three_identical_votes_have_zero_entropy(self):
        rows = self._case("YY1.1", "YY1.1", "YY1.1")
        self.assertEqual(ap.q_vote_entropy(rows, _config()), ([0.0], 0))

    def test_three_codes_differing_only_at_full_level_give_log2_of_3(self):
        """Same three characters, so a three_char reading would say 0."""
        ent, no_ballot = ap.q_vote_entropy(self._case("YY1.1", "YY1.2", "YY1.3"), _config())
        self.assertEqual((len(ent), no_ballot), (1, 0))
        self.assertAlmostEqual(ent[0], math.log2(3))

    def test_two_against_one(self):
        ent, _ = ap.q_vote_entropy(self._case("YY1.1", "YY1.1", "YY2.1"), _config())
        self.assertAlmostEqual(ent[0], self._h(2 / 3, 1 / 3))

    def test_insufficient_is_a_label_whatever_the_kappa_variant(self):
        rows = self._case("INSUFF", "INSUFF", "YY1.1")
        for variant in ("own_category", "excluded"):
            ent, _ = ap.q_vote_entropy(rows, _config(insufficient_in_kappa=variant))
            self.assertAlmostEqual(ent[0], self._h(2 / 3, 1 / 3), msg=variant)

    def test_out_of_codebook_is_a_label_only_while_the_flag_is_on(self):
        rows = [self._row("C1", "D01", 1, "", out_of_codebook="true"),
                self._row("C1", "D02", 1, "", out_of_codebook="true"),
                self._row("C1", "D03", 1, "YY1.1", out_of_codebook="false")]
        ent, _ = ap.q_vote_entropy(rows, _config(out_of_codebook_flag=True))
        self.assertAlmostEqual(ent[0], self._h(2 / 3, 1 / 3))
        self.assertEqual(ap.q_vote_entropy(rows, _config(out_of_codebook_flag=False)), ([0.0], 0))

    def test_a_ballot_without_a_primary_code_leaves_r_i(self):
        self.assertEqual(ap.q_vote_entropy(self._case("YY1.1", "YY1.1", ""), _config()), ([0.0], 0))
        # R_i = 2, so (1/2, 1/2) -> exactly 1 bit; R_i = 3 would give (1/3, 1/3)
        self.assertEqual(ap.q_vote_entropy(self._case("YY1.1", "YY2.1", ""), _config()), ([1.0], 0))

    def test_a_case_with_no_labelled_ballot_is_counted_apart_not_scored_zero(self):
        rows = self._case("YY1.1", "YY1.1", "YY1.1") + self._case("", "", "", case="C2")
        self.assertEqual(ap.q_vote_entropy(rows, _config()), ([0.0], 1))

    def test_round_two_is_not_a_vote(self):
        rows = self._case("YY1.1", "YY1.1", "YY1.1") + [self._row("C1", "D01", 2, "YY2.1")]
        self.assertEqual(ap.q_vote_entropy(rows, _config()), ([0.0], 0))

    def test_the_fake_pilot_accounts_for_every_case_and_reports_the_entropy(self):
        res, g2 = _fixture()
        ent, no_ballot = res["q_vote_entropy"], res["q_vote_no_ballot"]
        self.assertEqual(len(ent) + no_ballot, res["N_ca"])
        for value in ent:
            self.assertTrue(0.0 <= value <= math.log2(3) + 1e-12, value)
        md = ap.report_md(res, _config(), ap.go_nogo(res, g2, T), Path("du_lieu"), {}, g2)
        self.assertNotIn("Entropy `q_vote` chưa cài", md)
        self.assertIn("Entropy (log₂) của `q_vote`", md)


class RetestListMandatoryTests(unittest.TestCase):
    """QD4 (decision minutes v1.5, 2026-09-29), DEV-023: on real data with a round 2
    the M13 cross-check can no longer be skipped.

    A folder is synthetic only when it carries the marker make_fake_pilot.py
    writes, so the stop is the default: a forgotten marker costs a stop on fake
    data, never a skipped check on real data.
    """

    def setUp(self):
        self.real = {k: v for k, v in _fake_tables().items() if k != "du_lieu_gia"}
        self.config = _config(retest_primary_annotator="D01")
        done = sorted({r["case_id"] for r in self.real["annotations"]
                       if r["round"] == "2" and r["annotator_id"] == "D01"})
        self.record = {"cases": done, "primary_annotator": "D01",
                       "cases_sha256": hashlib.sha256("\n".join(done).encode("utf-8")).hexdigest()}

    def test_real_data_with_a_round_two_and_no_list_stops(self):
        for tables in (self.real, dict(self.real, du_lieu_gia=False)):
            with self.assertRaises(ap.SchemaError) as caught:
                ap.analyse(tables, self.config)
            self.assertEqual(len(caught.exception.problems), 1)
            self.assertIn("QD4", caught.exception.problems[0])
            self.assertIn("--retest-list", caught.exception.problems[0])

    def test_real_data_with_the_matching_list_runs_and_is_reported_as_real(self):
        res = ap.analyse(dict(self.real, retest_list=self.record), self.config)
        self.assertEqual(res["retest_list_sha256"], self.record["cases_sha256"])
        self.assertIs(res["du_lieu_gia"], False)
        g2 = ap.read_g2(thresholds=T)
        md = ap.report_md(res, self.config, ap.go_nogo(res, g2, T), Path("du_lieu"), {}, g2)
        self.assertIn("| Loại dữ liệu | thật |", md)

    def test_real_data_with_round_one_only_needs_no_list(self):
        """The list is generated after round 1, so it cannot be asked for before."""
        tables = dict(self.real,
                      annotations=[r for r in self.real["annotations"] if r["round"] == "1"],
                      plausibility=[r for r in self.real["plausibility"] if r["round"] == "1"])
        self.assertEqual(ap.analyse(tables, self.config)["N_retest_rows"], 0)

    def test_fake_data_without_a_list_runs_and_both_reports_say_so(self):
        res, g2 = _fixture()
        self.assertIs(res["du_lieu_gia"], True)
        self.assertIsNone(res["retest_list_sha256"])
        rows = ap.go_nogo(res, g2, T)
        md = ap.report_md(res, _config(), rows, Path("du_lieu"), {}, g2)
        self.assertIn("| Loại dữ liệu | giả (có tệp `DU_LIEU_GIA.txt`) |", md)
        self.assertIn("chưa đối chiếu", md)
        with mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            ap.report(res, _config(), rows)
        self.assertIn("Du lieu GIA (thu muc co tep DU_LIEU_GIA.txt)", out.getvalue())
        self.assertIn("CHUA DOI CHIEU", out.getvalue())

    def test_load_pilot_reads_the_marker_and_a_folder_without_it_is_real(self):
        tables = _fake_tables()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ("annotations", "plausibility", "adjudication", "debrief"):
                _write_csv(folder / f"{name}.csv", tables[name])
            loaded = ap.load_pilot(folder)
            self.assertIs(loaded["du_lieu_gia"], False)
            with self.assertRaises(ap.SchemaError):
                ap.analyse(loaded, self.config)
            (folder / ap.FAKE_MARKER).write_bytes(fake.MARKER_TEXT.encode("utf-8"))
            loaded = ap.load_pilot(folder)
            self.assertIs(loaded["du_lieu_gia"], True)
            self.assertIs(ap.analyse(loaded, self.config)["du_lieu_gia"], True)

    def test_the_generator_writes_the_marker_and_the_analysis_reads_it_as_fake(self):
        self.assertEqual(fake.MARKER, ap.FAKE_MARKER)
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, str(ROOT / "experiments" / "make_fake_pilot.py"),
                                  "--output", tmp], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn(fake.DISCLAIMER, run.stdout)
            self.assertEqual((Path(tmp) / ap.FAKE_MARKER).read_bytes(),
                             fake.MARKER_TEXT.encode("utf-8"))
            tables = ap.load_pilot(Path(tmp))
            self.assertIs(tables["du_lieu_gia"], True)
            self.assertIs(ap.analyse(tables, _config())["du_lieu_gia"], True)

    def test_pilot_gia_v03_carries_the_generators_marker(self):
        folder = ROOT / "BaoCao" / "MinhHien" / "du_lieu" / "pilot_gia_v0.3"
        self.assertEqual((folder / ap.FAKE_MARKER).read_bytes(), fake.MARKER_TEXT.encode("utf-8"))
        self.assertIs(ap.load_pilot(folder)["du_lieu_gia"], True)


class GreyG5bPreAgreedHandlingTests(unittest.TestCase):
    """QD5 of the decision minutes v1.5 (2026-09-29), KQ-11 path (b): G5b is accepted
    in advance to fall grey on N_tr = 20, and the handling -- q_sup stays a
    secondary analysis -- is fixed before any data. The skeleton must carry that
    handling, so nobody chooses it after seeing the Spearman."""

    def _md(self, g5b_reading):
        res, g2 = _fixture()
        rows = ap.go_nogo(res, g2, T)
        for r in rows:
            for c in r["clauses"]:
                if c["id"] == "G5b":
                    c["reading"] = g5b_reading
        return ap.report_md(res, _config(), rows, Path("du_lieu"), {}, g2)

    def test_the_pre_agreed_handling_is_always_in_the_skeleton(self):
        for reading in ("vung_xam", "khong_khop", "khop"):
            with self.subTest(reading=reading):
                md = self._md(reading)
                self.assertIn("biên bản v1.5 QĐ5", md)
                self.assertIn("phân tích phụ", md)

    def test_a_grey_g5b_says_the_handling_applies_to_this_run(self):
        self.assertIn("Lượt này G5b ở vùng xám", self._md("vung_xam"))
        self.assertNotIn("Lượt này G5b ở vùng xám", self._md("khong_khop"))

    def test_the_handling_comes_before_the_team_leads_signature_block(self):
        md = self._md("vung_xam")
        self.assertLess(md.index("biên bản v1.5 QĐ5"), md.index("Quyết định của trưởng nhóm"))

if __name__ == "__main__":
    unittest.main()
