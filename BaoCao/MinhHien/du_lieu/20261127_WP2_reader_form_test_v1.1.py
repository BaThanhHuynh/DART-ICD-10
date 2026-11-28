"""Tests for 20261127_WP2_reader_form_v1.1.py on FAKE records (WP2-T01..T04).

Run with the system Python (openpyxl):  python <this file> -v
"""
import csv
import importlib.util
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("reader_form", HERE / "20261127_WP2_reader_form_v1.1.py")
rf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rf)

GOOD = {"decision": "include", "read_date": "2026-11-20", "fulltext_needed": "false",
        "prior_exposure": "false"}


class ReaderFormTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.registry = d / "registry.csv"
        with self.registry.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["record_id", "title", "abstract_original", "screening_eligible",
                        "ai_decision", "ai_reason"])
            for i, ok in enumerate(["true", "true", "true", "false"], start=1):
                w.writerow([f"WP2-T0{i}", f"Title {i}", f"Abstract {i}", ok, "exclude", "AI says"])
        self.codes = d / "ma.csv"
        self.write_codes(with_e=True)
        self.log = d / "lock_log.csv"
        self.form = d / "form.xlsx"
        self.run_cli("tao", "--output", str(self.form), "--reader", "MinhHien",
                     "--registry", str(self.registry))

    def tearDown(self):
        self.tmp.cleanup()

    def write_codes(self, with_e: bool):
        rows = [("E01", "fake E"), ("E02", "fake E")] if with_e else []
        rows += [(f"U0{i}", "U") for i in range(1, 5)]
        with self.codes.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["code", "meaning", "source"])
            w.writerows([(c, m, "test") for c, m in rows])

    def run_cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = rf.main(list(args) + ["--ma", str(self.codes)])
        return code, buf.getvalue()

    def fill(self, rows: dict, extra_rows=(), extra_header=None):
        """rows: record_id -> field overrides on top of GOOD."""
        wb = load_workbook(self.form)
        ws = wb[rf.SHEET]
        header = [c.value for c in ws[1]]
        for r in range(2, ws.max_row + 1):
            rid = ws.cell(row=r, column=1).value
            if not rid:
                continue
            for name, value in {**GOOD, **rows.get(rid, {})}.items():
                ws.cell(row=r, column=header.index(name) + 1, value=value)
        for values in extra_rows:
            ws.append([values.get(h, GOOD.get(h, "MinhHien" if h == "reader_id" else ""))
                       for h in header])
        if extra_header:
            ws.cell(row=1, column=len(header) + 1, value=extra_header)
        wb.save(self.form)

    def errors(self):
        return rf.check(self.form, self.codes, self.registry, self.log)["errors"]

    # --- the four blocking errors of guidance 3.1 ------------------------------------

    def test_exclude_without_e_code_blocked(self):
        self.fill({"WP2-T01": {"decision": "exclude"}})
        self.assertTrue(any("exclude thieu ma E" in e for e in self.errors()))

    def test_exclude_with_unknown_e_code_blocked(self):
        self.fill({"WP2-T01": {"decision": "exclude", "exclusion_reason": "E99"}})
        self.assertTrue(any("E99" in e for e in self.errors()))

    def test_uncertain_without_u_code_blocked(self):
        self.fill({"WP2-T02": {"decision": "uncertain", "unresolved_question": "scope (d)?"}})
        self.assertTrue(any("thieu ma U" in e for e in self.errors()))

    def test_uncertain_without_question_blocked(self):
        self.fill({"WP2-T02": {"decision": "uncertain", "uncertainty_reason": "U02"}})
        self.assertTrue(any("cau hoi con treo" in e for e in self.errors()))

    def test_u02_without_fulltext_needed_blocked(self):
        self.fill({"WP2-T02": {"decision": "uncertain", "uncertainty_reason": "U02",
                               "unresolved_question": "chua truy duoc bai goc B", "fulltext_needed": "false"}})
        self.assertTrue(any("U02" in e and "fulltext_needed" in e for e in self.errors()))

    def test_record_not_in_registry_blocked(self):
        self.fill({}, extra_rows=[{"record_id": "WP2-T99"}])
        self.assertTrue(any("WP2-T99" in e and "danh muc chuan" in e for e in self.errors()))

    def test_ineligible_record_counts_as_not_in_registry(self):
        self.fill({}, extra_rows=[{"record_id": "WP2-T04"}])
        self.assertTrue(any("WP2-T04" in e and "danh muc chuan" in e for e in self.errors()))

    def test_duplicate_record_blocked(self):
        self.fill({}, extra_rows=[{"record_id": "WP2-T01"}])
        self.assertTrue(any("trung dong" in e for e in self.errors()))

    def test_ai_column_blocked(self):
        self.fill({}, extra_header="ai_decision")
        self.assertTrue(any("cot AI" in e for e in self.errors()))

    # --- the form itself ------------------------------------------------------------

    def test_built_form_has_no_ai_column_and_only_eligible_records(self):
        ws = load_workbook(self.form)[rf.SHEET]
        header = [c.value for c in ws[1]]
        self.assertFalse([h for h in header if h.lower().startswith("ai_")])
        ids = [ws.cell(row=r, column=1).value for r in range(2, ws.max_row + 1)]
        self.assertEqual([i for i in ids if i], ["WP2-T01", "WP2-T02", "WP2-T03"])

    def test_clean_form_passes_and_uncertain_stays_uncertain(self):
        self.fill({"WP2-T01": {"decision": "exclude", "exclusion_reason": "E01"},
                   "WP2-T02": {"decision": "uncertain", "uncertainty_reason": "U04",
                               "unresolved_question": "within scope (c)?"}})
        res = rf.check(self.form, self.codes, self.registry, self.log)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["counts"], {"include": 1, "exclude": 1, "uncertain": 1})

    def test_reason_code_must_match_decision(self):
        self.fill({"WP2-T01": {"exclusion_reason": "E01"}})
        self.assertTrue(any("khong khop quyet dinh" in e for e in self.errors()))

    # --- lock -----------------------------------------------------------------------

    def test_lock_refused_while_records_unread(self):
        code, out = self.run_cli("khoa", str(self.form), "--registry", str(self.registry),
                                 "--log", str(self.log))
        self.assertEqual(code, 1)
        self.assertIn("chua co quyet dinh", out)
        self.assertFalse(self.log.exists())

    def test_lock_refused_without_e_codes(self):
        self.fill({})
        self.write_codes(with_e=False)
        code, out = self.run_cli("khoa", str(self.form), "--registry", str(self.registry),
                                 "--log", str(self.log))
        self.assertEqual(code, 1)
        self.assertIn("chua co ma E", out)

    def test_lock_records_sha_then_edit_is_detected_and_relock_refused(self):
        self.fill({})
        code, _ = self.run_cli("khoa", str(self.form), "--registry", str(self.registry),
                               "--log", str(self.log))
        self.assertEqual(code, 0)
        self.assertEqual(len(list(csv.DictReader(self.log.open(encoding="utf-8")))), 1)
        self.fill({"WP2-T01": {"decision": "exclude", "exclusion_reason": "E01"}})
        self.assertTrue(any("SHA-256 da doi" in e for e in self.errors()))
        code, out = self.run_cli("khoa", str(self.form), "--registry", str(self.registry),
                                 "--log", str(self.log))
        self.assertEqual(code, 1)
        self.assertIn("da khoa truoc do", out)

    def test_kiem_exit_code(self):
        self.fill({"WP2-T01": {"decision": "exclude"}})
        code, out = self.run_cli("kiem", str(self.form), "--registry", str(self.registry))
        self.assertEqual(code, 1)
        self.assertIn("KIEM: FAIL", out)

    def test_build_refuses_to_overwrite(self):
        code, _ = self.run_cli("tao", "--output", str(self.form), "--reader", "MinhHien")
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
