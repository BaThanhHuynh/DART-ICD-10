import unittest
from experiments.compare_baselines import compare
from test_decision_input import rows


class BaselineComparisonTests(unittest.TestCase):
    def test_cp_comparators_are_kept_but_do_not_get_dual_verdicts(self):
        data = rows()
        data += [{**row, "method": "mc_cp_m10", "family": "lac", "calibration_mode": "mc_cp"}
                 for row in data if row["family"] == "flat"]
        output = compare(data, expected_repetitions=2)
        mc = [r for r in output if r["method"] == "mc_cp_m10"]
        self.assertEqual(len(mc), 7)
        self.assertTrue(all(r["n_paired"] == 2 and r["analysis_status"] == "exploratory" for r in mc))
        self.assertTrue(all(r["mean_difference"] == 0 and r["mcse"] == 0 for r in mc))
        self.assertNotIn("verdict", mc[0])

    def test_incomplete_pairing_fails_instead_of_using_seed_intersection(self):
        with self.assertRaises(ValueError):
            compare(rows()[:-1], expected_repetitions=2)
