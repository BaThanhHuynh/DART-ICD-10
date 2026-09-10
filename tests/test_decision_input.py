"""F-02 regressions: never silently overwrite or intersect mixed runs."""
import tempfile
import unittest
from pathlib import Path

from experiments.decision_report import load_runs, validate_runs


def rows():
    return [dict(hierarchy="unbalanced_30", scenario="id_moderate",
                 method=family + "_dual", family=family, calibration_mode="dual",
                 randomize="False", max_complexity="3", gamma="0.0",
                 n_labels="30", tree_shape="unbalanced", n_calibration="150",
                 n_test="300", alpha="0.1", delta="0.2", is_ood="0", seed=str(seed),
                 **{metric: "0.5" for metric in (
                     "average_set_size", "average_tree_complexity", "extraneous_burden",
                     "set_precision", "intersection_coverage", "missed_expert_mass",
                     "whole_label_rate")})
            for family in ("flat", "hncs", "crsvp") for seed in range(2)]


class DecisionInputTests(unittest.TestCase):
    def test_complete_paired_cell(self):
        validate_runs(rows(), expected_repetitions=2)

    def test_ten_seed_file_does_not_pass_confirmatory_default(self):
        with self.assertRaisesRegex(ValueError, "seed"):
            validate_runs(rows())

    def test_all_runs_is_rejected_before_parsing(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "all_runs.csv"
            path.write_text("invalid", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "F-02"):
                load_runs(path)

    def test_duplicates_cannot_silently_overwrite(self):
        data = rows()
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            validate_runs(data + [data[0]], expected_repetitions=2)

    def test_mixed_risk_or_sample_size_is_rejected(self):
        for field, value in (("alpha", "0.05"), ("n_test", "50"),
                             ("n_calibration", "50"), ("delta", "0.3")):
            data = rows()
            data[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_runs(data, expected_repetitions=2)

    def test_missing_method_seed_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "seed"):
            validate_runs(rows()[:-1], expected_repetitions=2)

    def test_changed_gamma_across_seeds_is_rejected(self):
        data = rows()
        data[3]["gamma"] = "4.0"
        with self.assertRaisesRegex(ValueError, "settings"):
            validate_runs(data, expected_repetitions=2)

    def test_two_methods_mapping_to_one_role_are_rejected(self):
        data = rows()
        more = [{**row, "method": "another_flat"} for row in data if row["family"] == "flat"]
        with self.assertRaisesRegex(ValueError, "role"):
            validate_runs(data + more, expected_repetitions=2)

    def test_nonfinite_metric_is_rejected(self):
        data = rows()
        data[0]["average_set_size"] = "nan"
        with self.assertRaisesRegex(ValueError, "finite"):
            validate_runs(data, expected_repetitions=2)

    def test_no_hncs_cannot_be_reported_as_neutral(self):
        with self.assertRaisesRegex(ValueError, "roles"):
            validate_runs([row for row in rows() if row["family"] != "hncs"],
                          expected_repetitions=2)
