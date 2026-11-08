"""Tests for 20261108_WP2_kappa_v1.0.py on FAKE forms (WP2-T01..T12), plus the 2026-10-19 replay.

Run from the repo root with the system Python (openpyxl, numpy):
  python BaoCao/MinhHien/du_lieu/20261108_WP2_kappa_test_v1.0.py -v
"""
import csv
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from fractions import Fraction
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location("wp2_kappa", HERE / "20261108_WP2_kappa_v1.0.py")
kp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kp)
rf = kp.rf

# Ten main-scope records with a hand-checked answer (rows A, columns B):
#   include  [2, 1, 0]   po = 7/10, pe = (3*3 + 5*5 + 2*2)/100 = 38/100
#   exclude  [0, 4, 1]   kappa = (70/100 - 38/100) / (62/100) = 16/31
#   uncertain[1, 0, 1]
MAIN = {"WP2-T01": ("include", "include"), "WP2-T02": ("include", "include"),
        "WP2-T03": ("exclude", "exclude"), "WP2-T04": ("exclude", "exclude"),
        "WP2-T05": ("exclude", "exclude"), "WP2-T06": ("uncertain", "uncertain"),
        "WP2-T07": ("include", "exclude"), "WP2-T08": ("exclude", "uncertain"),
        "WP2-T09": ("uncertain", "include"), "WP2-T10": ("exclude", "exclude")}
TRAIN = {"WP2-T11": ("include", "exclude"), "WP2-T12": ("exclude", "exclude")}
FAST = 2000


def _fields(decision):
    out = {"decision": decision, "read_date": "2026-11-20", "fulltext_needed": "false",
           "prior_exposure": "false", "exclusion_reason": "", "uncertainty_reason": "",
           "unresolved_question": ""}
    if decision == "exclude":
        out["exclusion_reason"] = "E01"
    if decision == "uncertain":
        out.update(uncertainty_reason="U02", unresolved_question="can toan van?")
    return out


class KappaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.d = Path(self.tmp.name)
        self.registry = d / "registry.csv"
        self.write_registry(list(MAIN) + list(TRAIN))
        self.codes = d / "ma.csv"
        with self.codes.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["code", "meaning", "source"])
            w.writerows([("E01", "fake", "test")] + [(f"U0{i}", "fake", "test") for i in range(1, 5)])
        self.training = d / "tap_huan.txt"
        self.training.write_text("\n".join(TRAIN) + "\n", encoding="utf-8")
        self.log = d / "lock_log.csv"
        self.form_a = self.make_form("A.xlsx", "TriTam", 0)
        self.form_b = self.make_form("B.xlsx", "MinhHien", 1)

    def tearDown(self):
        self.tmp.cleanup()

    def write_registry(self, ids, path=None):
        with (path or self.registry).open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["record_id", "title", "abstract_original", "screening_eligible"])
            w.writerows([(r, "t", "a", "true") for r in ids])

    def make_form(self, name, reader, side, lock=True):
        form = self.d / name
        with redirect_stdout(io.StringIO()):
            rf.main(["tao", "--output", str(form), "--reader", reader, "--registry", str(self.registry),
                     "--ma", str(self.codes)])
        wb = load_workbook(form)
        ws = wb[rf.SHEET]
        header = [c.value for c in ws[1]]
        for r in range(2, ws.max_row + 1):
            rid = ws.cell(row=r, column=1).value
            if not rid:
                continue
            for field, value in _fields({**MAIN, **TRAIN}[rid][side]).items():
                ws.cell(row=r, column=header.index(field) + 1, value=value)
        wb.save(form)
        if lock:
            with redirect_stdout(io.StringIO()):
                code = rf.main(["khoa", str(form), "--registry", str(self.registry), "--log", str(self.log),
                                "--ma", str(self.codes)])
            self.assertEqual(code, 0)
        return form

    def run_kappa(self, scope="chinh", registry=None, a=None, b=None):
        return kp.run_kappa(a or self.form_a, b or self.form_b, registry or self.registry, self.log,
                            scope, self.training, FAST, kp.SEED)

    # --- arithmetic and scope -----------------------------------------------------

    def test_main_scope_matches_hand_computation(self):
        r = self.run_kappa()
        self.assertEqual(r["denominator_n"], 10)
        self.assertEqual(r["confusion_matrix"], [[2, 1, 0], [0, 4, 1], [1, 0, 1]])
        self.assertEqual(r["observed_agreement_exact"], "7/10")
        self.assertEqual(Fraction(r["kappa_exact"]), Fraction(16, 31))
        self.assertEqual((r["row_reader"], r["column_reader"]), ("TriTam", "MinhHien"))
        lo, hi = r["ci95"]["kappa_ci95"]
        self.assertLess(lo, r["kappa"])
        self.assertLess(r["kappa"], hi)

    def test_training_set_is_out_of_the_main_number_and_reported_on_its_own(self):
        main, train = self.run_kappa("chinh"), self.run_kappa("tap-huan")
        self.assertEqual((main["denominator_n"], main["training_ids_excluded"]), (10, 2))
        self.assertEqual(train["denominator_n"], 2)
        self.assertEqual(train["confusion_matrix"], [[0, 1, 0], [0, 1, 0], [0, 0, 0]])

    def test_uncertain_stays_a_third_label(self):
        r = self.run_kappa()
        self.assertEqual(r["confusion_matrix"][2][2], 1)
        self.assertEqual(r["column_totals"][2], 2)

    def test_kappa_undefined_when_chance_agreement_is_one_never_zero(self):
        r = kp.summarise([("include", "include")] * 8, FAST, kp.SEED)
        self.assertIsNone(r["kappa"])
        self.assertEqual(r["kappa_undefined_reason"], "p_e = 1")
        self.assertEqual(r["ci95"]["undefined_kappa_replicates"], FAST)
        self.assertIsNone(r["ci95"]["kappa_ci95"])

    # --- refusals -----------------------------------------------------------------

    def test_unlocked_form_is_refused(self):
        loose = self.make_form("B_khong_khoa.xlsx", "MinhHien", 1, lock=False)
        with self.assertRaisesRegex(kp.KappaError, "nhat ky khoa"):
            self.run_kappa(b=loose)

    def test_form_edited_after_lock_is_refused(self):
        wb = load_workbook(self.form_b)
        wb[rf.SHEET]["K2"] = "sua sau khi khoa"
        wb.save(self.form_b)
        with self.assertRaisesRegex(kp.KappaError, "nhat ky khoa"):
            self.run_kappa()

    def test_record_without_both_labels_stops_no_sampling(self):
        bigger = self.d / "registry_lon.csv"
        self.write_registry(list(MAIN) + list(TRAIN) + ["WP2-T99"], bigger)
        with self.assertRaisesRegex(kp.KappaError, "1/11 ban ghi"):
            self.run_kappa(registry=bigger)

    def test_same_reader_twice_is_refused(self):
        with self.assertRaisesRegex(kp.KappaError, "cung reader_id"):
            self.run_kappa(b=self.form_a)

    def test_cli_writes_json_and_refuses_to_overwrite(self):
        out = self.d / "kappa.json"
        args = ["kappa", "--doc-a", str(self.form_a), "--doc-b", str(self.form_b), "--registry",
                str(self.registry), "--log", str(self.log), "--pham-vi", "chinh", "--tap-huan",
                str(self.training), "--output", str(out)]
        with redirect_stdout(io.StringIO()) as buf:
            self.assertEqual(kp.main(args), 0)
        self.assertIn("mau so n = 10", buf.getvalue())
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["kappa_exact"], "16/31")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(kp.main(args), 1)

    # --- the old report -----------------------------------------------------------

    def test_reproduces_the_2026_10_19_report_exactly(self):
        report = ROOT / "BaoCao/TriTam/du_lieu/20261019_WP2_KAPPA_REPORT_v1.0.json"
        self.assertEqual(kp.reproduce_old(report), [])


if __name__ == "__main__":
    unittest.main()
