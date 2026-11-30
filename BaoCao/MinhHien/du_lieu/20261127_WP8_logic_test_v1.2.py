"""WP8 A3 (GVHD guidance 2026-11-05, section 3.2): the go/no-go algorithm the GVHD asked
for, written as a reference function, and tested against experiments/analyze_pilot.py.

Every test states the EXPECTED result under the GVHD algorithm and checks the ACTUAL
behaviour of the code. Outcomes:

  ok    the code does what the algorithm expects
  FAIL  the code differs -- to be reported to Ba Thanh BEFORE any code change
        (guidance 3.2: a behaviour change needs a DEV line and go/no-go v1.1)
  skip  'CAN QUYET': the guidance does not say what should happen; the skip message
        records what the code does today

This file changes nothing: no code, no threshold (governance/WP8_THRESHOLDS.json is
only read). All data are FAKE (make_fake_pilot), never experimental results.
It lives outside tests/ on purpose: its FAILs are findings, not a broken suite.

Run from the repo root:
  .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20261127_WP8_logic_test_v1.2.py -v

v1.1 (2026-11-21, DEV-056): v1.0 took its out-of-codebook code from the fake data.
DEV-056 (c) makes make_fake_pilot.py draw only WP4 v1.1 codes, so v1.0 now stops in
setUpClass. v1.1 injects one code outside the codebook into a copy of the fake data;
the four *_ma_ngoai_so tests assert exactly what they asserted in v1.0. v1.0 is kept
unchanged as the record of the 12/11 report.

v1.2 (2026-11-27): T2 and T6 assert the rules v1.1 answers (Q-A line 128: only SUA
PROTOCOL; Q-B line 131: THU HEP) instead of skipping. v1.1 is kept unchanged.
"""
from __future__ import annotations

import copy
import csv
import importlib.util
import itertools
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# The repo's own test module: same loader, same fixtures, same thresholds (DEV-015).
tap = _load("test_analyze_pilot", ROOT / "tests" / "test_analyze_pilot.py")
ap = tap.ap
sr = tap.sr
T = tap.T
MARGIN = tap.MARGIN
CODEBOOK = {r["current_code"] for r in csv.DictReader(
    (ROOT / "BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv").open(encoding="utf-8-sig"))}

K, KK, X = "khop", "khong_khop", "khong_xac_dinh"      # readings of one row
GROWS = ("G3", "G6", "G4", "G5", "G2", "G1")
GO, GO_FLAT, SUA, HEP = "GO", "GO voi Flat dual-risk", "SUA PROTOCOL", "THU HEP"
HA_Q, DEFER, NONE = "HA q_sup", "THEM TANG defer", "KHONG DONG NAO KHOP"


class CanQuyet(Exception):
    """The guidance gives no rule for this combination."""


# --- the GVHD algorithm (section 3.2), as a reference function --------------------
#
# B1  G3 first. Match -> SUA PROTOCOL. Not readable -> stop (team lead, section 4).
# B2  G1 decides eligibility. Not readable -> stop. G2 is read ONLY once G1 is known:
#     G1 match -> G2 match: GO voi Flat; G2 no match: GO; G2 not readable: stop.
#     G1 no match -> no GO; G2 is not applied.
# B3  G4 / G5 adjust scope. G4 match -> THU HEP. G5 match -> add HA q_sup.
#     A G5 that is not readable is recorded and the reading goes on (decision v1.5 QD5).
# B4  G6 match -> add THEM TANG defer. It never replaces the main decision.
# B5  Nothing decided -> NONE (team lead).
#
# Assumptions, stated rather than guessed silently:
#  GT1 'G6 cong them khi du dieu kien' = when G6's own criterion holds (go/no-go v1.0:
#      'Khong chan G1 - hai quyet dinh cong don duoc'). The other reading -- only when
#      G1 matched -- is question Q-C of the report.
#  GT2 Once a reading stops ('DUNG@'), additions are not compared: the call is the
#      team lead's either way.
#  GT3 G3 + G6 together and G4 + G5 together have no rule: CanQuyet (Q-A, Q-B).

def thay(s: dict[str, str]) -> tuple[str, frozenset[str]]:
    if s["G3"] == K:
        if s["G6"] == K:
            raise CanQuyet("Q-A: G3 va G6 cung khop")
        return SUA, frozenset()
    if s["G3"] == X:
        return "DUNG@G3", frozenset()
    if s["G1"] == X:
        return "DUNG@G1", frozenset()
    main = None
    if s["G1"] == K:
        if s["G2"] == X:
            return "DUNG@G2", frozenset()
        main = GO_FLAT if s["G2"] == K else GO
    added = set()
    if s["G4"] == K:
        if s["G5"] == K:
            raise CanQuyet("Q-B: G4 va G5 cung khop")
        main = HEP
    elif s["G4"] == X and main is None:
        return "DUNG@G4", frozenset()
    if s["G5"] == K:
        added.add(HA_Q)
    if s["G6"] == K:
        added.add(DEFER)
    return (main or NONE), frozenset(added)


def ma(s: dict[str, str]) -> tuple[str, frozenset[str]]:
    """What analyze_pilot.decision_path does with the same six row readings."""
    rows = [tap._row(name, s[name], combine="all" if name == "G1" else "any") for name in ap.DECISION_ORDER]
    path = ap.decision_path(rows)
    stop = path["stop"]
    if stop is None:
        main = NONE
    elif path["status"][stop] == "khop":
        main = ap.ACTIONS[stop]
    else:
        main = f"DUNG@{stop}"
    return main, frozenset(ap.ACTIONS[r] for r in path["recorded"])


def kha_thi(s: dict[str, str]) -> bool:
    """Combinations the data cannot produce. M05 and M09 share the denominator N_ca and
    M09 counts a subset of the M05 cases, so: G4 match forces a clear G1a miss (proved
    exhaustively in test_g4_khop_buoc_g1a_khong_dat_ro), and an empty N_ca (G4 not
    readable) leaves G1a unreadable, so G1 cannot match."""
    if s["G4"] == K and s["G1"] != KK:
        return False
    if s["G4"] == X and s["G1"] == K:
        return False
    return True


def so_sanh_vet_can() -> dict[str, list]:
    out = {"kha_thi": [], "can_quyet": [], "lech_quyet_dinh": [], "lech_nhan_dung": []}
    for combo in itertools.product((K, KK, X), repeat=6):
        s = dict(zip(GROWS, combo))
        if not kha_thi(s):
            continue
        out["kha_thi"].append(s)
        try:
            ref = thay(s)
        except CanQuyet:
            out["can_quyet"].append(s)
            continue
        got = ma(s)
        if ref == got:
            continue
        both_stop = ref[0].startswith("DUNG@") and got[0].startswith("DUNG@")
        out["lech_nhan_dung" if both_stop else "lech_quyet_dinh"].append((s, ref, got))
    return out


def _s(**over) -> dict[str, str]:
    return {name: over.get(name, KK) for name in GROWS}


# --- 1. reading order and combinations --------------------------------------------

class ThuatToanDoc(unittest.TestCase):

    def test_vet_can_moi_to_hop_kha_thi(self):
        """[T0] 3^6 tổ hợp khả thi — mong đợi: mã và thuật toán thầy cho cùng quyết định."""
        r = so_sanh_vet_can()
        print(f"\n    kha thi {len(r['kha_thi'])} · can quyet {len(r['can_quyet'])} · "
              f"lech quyet dinh {len(r['lech_quyet_dinh'])} · chi lech nhan dong dung "
              f"{len(r['lech_nhan_dung'])}", file=sys.stderr)
        self.assertEqual(r["lech_quyet_dinh"], [])

    def test_g4_khop_buoc_g1a_khong_dat_ro(self):
        """[T1] G4 khớp ⇒ G1a không đạt rõ, mọi n ≤ 200 — vì vậy vị trí G4 trước/sau G1 không đổi quyết định."""
        for n in range(1, 201):
            for k5 in range(n + 1):
                if not (k5 / n < T["G4_multi_support"] and ap.wilson(k5, n)[1] < T["G4_multi_support_ci"]):
                    continue
                for k9 in range(k5 + 1):
                    self.assertEqual(ap.verdict(k9, n, T["G1_substantive_disagreement"], MARGIN),
                                     "khong_dat_ro", (n, k5, k9))

    def test_g3_va_g6_cung_xay_ra(self):
        """[T2] G3 và G6 cùng khớp — mong đợi: chỉ SỬA PROTOCOL (Q-A, rules v1.1 dòng 128)."""
        self.assertEqual(ma(_s(G3=K, G6=K, G1=K)), (SUA, frozenset()))

    def test_g6_va_g1_cung_xay_ra(self):
        """[T3] G6 và G1 cùng khớp — mong đợi: GO + THÊM TẦNG defer (G6 không thay G1)."""
        self.assertEqual(ma(_s(G6=K, G1=K)), (GO, frozenset({DEFER})))

    def test_g2_khi_chua_co_g1(self):
        """[T4] G2 khớp mô phỏng, G1 chưa đọc được — mong đợi: dừng ở G1 (G2 không xét)."""
        self.assertEqual(ma(_s(G2=K, G1=X)), thay(_s(G2=K, G1=X)))

    def test_g2_khi_g1_khong_khop(self):
        """[T5] G2 khớp mô phỏng, G1 không khớp — mong đợi: G2 không áp, không GO."""
        self.assertEqual(ma(_s(G2=K)), (NONE, frozenset()))

    def test_g4_va_g5_xung_dot(self):
        """[T6] G4 và G5 cùng khớp — mong đợi: THU HẸP (Q-B, rules v1.1 dòng 131)."""
        self.assertEqual(ma(_s(G4=K, G5=K)), (HEP, frozenset()))

    def test_ci_cat_qua_nguong_khong_tu_noi(self):
        """[T7] CI cắt qua ngưỡng — mong đợi: vùng xám, dừng, không GO, ngưỡng không đổi."""
        before = ap.load_thresholds()
        k = math.ceil(0.80 * 40)                     # point estimate on the G1b threshold
        self.assertEqual(ap.verdict(k, 40, T["G1_class_label_retest"], MARGIN), "vung_xam")
        self.assertEqual(ap.read_ci_only(0.30, 0.40, "below", T["G3_kappa_3char"]), "vung_xam")
        self.assertEqual(ma(_s(G1=X))[0], "DUNG@G1")
        self.assertEqual(ap.load_thresholds(), before)

    def test_thieu_mau_khong_co_ca_bat_dong(self):
        """[T8] Thiếu mẫu: N_bd = 0 — mong đợi: G3a không xác định, không quyết tự động."""
        self.assertEqual(ap.verdict(0, 0, T["G3_guideline_taxonomy"], MARGIN), "khong_xac_dinh")
        self.assertEqual(ma(_s(G3=X))[0], "DUNG@G3")

    def test_mat_mot_lop_kappa(self):
        """[T9] Mất một lớp: mọi bác sĩ cùng một mã — mong đợi: κ không xác định, không đọc thành khớp/không khớp."""
        kappa = ap.fleiss_kappa([["K29", "K29", "K29"]] * 10)
        self.assertTrue(kappa != kappa, kappa)
        self.assertEqual(ap.read_ci_only(float("nan"), float("nan"), "below", T["G3_kappa_3char"]), X)

    def test_dau_ra_rong(self):
        """[T10] Đầu ra rỗng — mong đợi: không crash, không GO, nói rõ chưa xác định."""
        empty = {"annotations": [], "plausibility": [], "adjudication": [], "debrief": [], "du_lieu_gia": True}
        res = ap.analyse(empty, tap._config())
        summary = ap._summary(ap.decision_path(ap.go_nogo(res, ap.read_g2())))
        self.assertTrue(summary.startswith("CHUA XAC DINH"), summary)


# --- 2. denominators --------------------------------------------------------------

def _fake():
    return tap._fake_tables()


def _validate_chan_ma_ngoai_so(tables) -> bool:
    return any("so ma" in p.lower() or "codebook" in p.lower() for p in ap.validate(tables, tap._config()))


class MauSo(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tables = _fake()
        cls.res = ap.analyse(cls.tables, tap._config())
        # v1.1: the fake data now hold only codebook codes (DEV-056 c), so the
        # out-of-codebook code is injected into a copy, not found in the data.
        cls.ooc_code = "J10"
        assert cls.ooc_code not in CODEBOOK
        cls.tables_ooc = copy.deepcopy(cls.tables)
        cls.tables_ooc["plausibility"][0]["code"] = cls.ooc_code

    def _quyet_bang_so(self, tables, key):
        """None when validate stops the run (the expected outcome for missing data)."""
        try:
            return ap.analyse(tables, tap._config())[key]
        except ap.SchemaError:
            return None

    # M01 ---------------------------------------------------------------------------
    def test_m01_mau_so_la_N_bd(self):
        """[M01-a] Mẫu số M01 = N_bd khi đủ debrief."""
        self.assertEqual(self.res["M01"][1], self.res["N_bd"])

    def test_m01_ca_thieu_debrief(self):
        """[M01-b] Thiếu debrief 1 ca bất đồng — mong đợi: dừng, hoặc mẫu số vẫn là N_bd."""
        t = copy.deepcopy(self.tables)
        drop = sorted(ap.disagreement_cases(t["annotations"]))[0]
        t["debrief"] = [r for r in t["debrief"] if r["case_id"] != drop]
        got = self._quyet_bang_so(t, "M01")
        self.assertTrue(got is None or got[1] == self.res["N_bd"],
                        f"thuc te M01 = {got} trong khi N_bd = {self.res['N_bd']}, khong bao loi")

    def test_m01_toan_bo_thieu(self):
        """[M01-c] Không có debrief nào — mong đợi: dừng, hoặc M01 không xác định."""
        t = copy.deepcopy(self.tables)
        t["debrief"] = []
        got = self._quyet_bang_so(t, "M01")
        self.assertTrue(got is None or ap.verdict(*got, T["G3_guideline_taxonomy"], MARGIN) == X, got)

    def test_m01_ma_ngoai_so(self):
        """[M01-d] Mã ngoài sổ WP4 v1.1 trong primary_code — mong đợi: validate chặn hoặc đánh dấu."""
        self.assertTrue(_validate_chan_ma_ngoai_so(self.tables_ooc),
                        f"ma '{self.ooc_code}' khong co trong WP4 v1.1 van vao D cua M01, validate khong bao")

    # M09 ---------------------------------------------------------------------------
    def test_m09_mau_so(self):
        """[M09-a] Mẫu số M09 = N_ca − ca ngoài sổ (in_codebook, DEV-013); thầy ghi N_ca = 100 → Q-D."""
        self.assertEqual(self.res["M09"][1], self.res["N_ca"] - self.res["N_ooc"])

    def test_m09_ca_thieu_phan_xu(self):
        """[M09-b] Thiếu 1 dòng phân xử — mong đợi: dừng, không lặng lẽ co N_ca."""
        t = copy.deepcopy(self.tables)
        t["adjudication"] = t["adjudication"][1:]
        got = self._quyet_bang_so(t, "M09")
        self.assertIsNone(got, f"thuc te M09 = {got} (mau so co lai), khong bao loi")

    def test_m09_toan_bo_thieu_debrief(self):
        """[M09-c] Không có debrief nào — mong đợi: dừng hoặc G1a không xác định, KHÔNG ra 'không đạt rõ'."""
        t = copy.deepcopy(self.tables)
        t["debrief"] = []
        got = self._quyet_bang_so(t, "M09")
        reading = None if got is None else ap.verdict(*got, T["G1_substantive_disagreement"], MARGIN)
        self.assertIn(reading, (None, X), f"thuc te M09 = {got} -> G1a '{reading}'")

    def test_m09_ma_ngoai_so(self):
        """[M09-d] Mã ngoài sổ trong A_sup — mong đợi: validate chặn hoặc đánh dấu."""
        self.assertTrue(_validate_chan_ma_ngoai_so(self.tables_ooc),
                        f"ma '{self.ooc_code}' vao A_sup va |A_sup| > 1 cua M09, validate khong bao")

    # M13 ---------------------------------------------------------------------------
    def _record(self, annotations, plausibility):
        d = Path(self._tmp.name)
        for name, rows in (("annotations.csv", annotations), ("plausibility.csv", plausibility)):
            if rows:
                tap._write_csv(d / name, rows)
            else:
                (d / name).write_text("case_id,annotator_id,round\n", encoding="utf-8")
        return sr.build_record(d, tap._config())

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._tmp.cleanup()

    def _round1(self):
        ann = [r for r in self.tables["annotations"] if r["round"] == "1"]
        pl = [r for r in self.tables["plausibility"] if r["round"] == "1"]
        return ann, pl

    def test_m13_chon_dung_N_tr(self):
        """[M13-a] Đủ ca hợp lệ — mong đợi: chọn đúng N_tr = 20."""
        rec = self._record(*self._round1())
        self.assertEqual((rec["n_selected"], rec["finding"]), (tap._config()["retest_n"], None))

    def test_m13_thieu_ca_hop_le(self):
        """[M13-b] Chỉ 15 ca hợp lệ — mong đợi: báo thiếu, không lặng lẽ nhận 15."""
        ann, pl = copy.deepcopy(self._round1())
        primary = tap._config()["retest_primary_annotator"]
        insufficient = {r["case_id"] for r in ann if r["annotator_id"] == primary and r["insufficient"] == "true"}
        keep = set(sorted({r["case_id"] for r in pl if r["annotator_id"] == primary
                           and r["class"] == "supported"} - insufficient)[:15])
        # The other cases become INSUFFICIENT for the primary annotator: a legal ballot
        # (no supported code, empty primary code) that the M13 rule must skip.
        for r in ann:
            if r["annotator_id"] == primary and r["case_id"] not in keep:
                r.update(insufficient="true", primary_code="")
        rec = self._record(ann, [r for r in pl if r["annotator_id"] != primary or r["case_id"] in keep])
        self.assertEqual(rec["n_selected"], 15)
        self.assertIn("CHI 15 CA HOP LE", rec["finding"] or "")

    def test_m13_toan_bo_thieu(self):
        """[M13-c] Không có dữ liệu vòng 1 — mong đợi: dừng có thông báo."""
        with self.assertRaises((ap.SchemaError, ValueError, KeyError)):
            self._record([], [])

    def test_m13_ma_ngoai_so(self):
        """[M13-d] Ca chỉ có mã ngoài sổ vẫn tính là 'hợp lệ' — mong đợi: validate chặn hoặc đánh dấu."""
        self.assertTrue(_validate_chan_ma_ngoai_so(self.tables_ooc),
                        f"ca chi co ma '{self.ooc_code}' van duoc chon vao 20 ca retest")

    # M10 ---------------------------------------------------------------------------
    def test_m10_hop_hai_luot_ma_vang_khong_tinh(self):
        """[M10-a] Đơn vị = hợp hai lượt; mã vắng ở cả hai lượt không tính là đồng ý."""
        pl = (tap._plaus("C1", "D01", 1, [("K29", 100)]) + tap._plaus("C1", "D01", 2, [("K29", 100)]))
        self.assertEqual(ap.m10_class_label_retest(pl), (1, 1))

    def test_m10_phan_vi_du_nhan_doi_hoan_toan(self):
        """[M10-b] Phản ví dụ: nhãn đổi hoàn toàn giữa hai lượt — mong đợi: M10 thấp (= 0)."""
        pl = (tap._plaus("C1", "D01", 1, [("K29", 100)]) + tap._plaus("C1", "D01", 1, [("K30", 0)], "conditional")
              + tap._plaus("C1", "D01", 2, [("K35", 100)]) + tap._plaus("C1", "D01", 2, [("K80", 0)], "conditional"))
        k, n = ap.m10_class_label_retest(pl)
        self.assertEqual((k, n), (0, 4))
        self.assertEqual(ap.verdict(k, n, T["G1_class_label_retest"], MARGIN), "khong_dat_ro")

    def test_m10_g1b_doc_bang_bootstrap_theo_ca(self):
        """[M10-c] G1b phải đọc bằng bootstrap theo ca (mã trong một ca không độc lập)."""
        g1 = [r for r in ap.go_nogo(self.res, ap.read_g2()) if r["row"] == "G1"][0]
        g1b = [c for c in g1["clauses"] if c["id"] == "G1b"][0]
        # Clustered example: 15 cases agree on all 5 codes, 3 cases on none.
        units = [(5, 5)] * 15 + [(0, 5)] * 3
        k, n = sum(a for a, _ in units), sum(t for _, t in units)
        lo, _hi, _ = ap.bootstrap_ci(units, ap._pooled_rate, 2000, 20260909)
        self.assertTrue(g1b["method"].startswith("bootstrap"),
                        f"G1b doc bang '{g1b['method'][:30]}...'; vi du cum: Wilson {k}/{n} -> "
                        f"{ap._m12(k, n, T['G1_class_label_retest'], MARGIN)}, can duoi bootstrap theo ca "
                        f"{lo:.3f} < {T['G1_class_label_retest'] - MARGIN:.2f}")

    def test_m10_ca_thieu_vong_1(self):
        """[M10-d] Ca retest thiếu nhãn vòng 1 — mong đợi: dừng, không tính thành 'đổi hoàn toàn'."""
        t = copy.deepcopy(self.tables)
        case, ann = sorted({(r["case_id"], r["annotator_id"]) for r in t["annotations"] if r["round"] == "2"})[0]
        t["plausibility"] = [r for r in t["plausibility"]
                             if not (r["case_id"] == case and r["annotator_id"] == ann and r["round"] == "1")]
        self.assertIsNone(self._quyet_bang_so(t, "M10"))

    def test_m10_toan_bo_thieu(self):
        """[M10-e] Không có vòng 2 — mong đợi: M10 không xác định."""
        t = copy.deepcopy(self.tables)
        t["annotations"] = [r for r in t["annotations"] if r["round"] == "1"]
        t["plausibility"] = [r for r in t["plausibility"] if r["round"] == "1"]
        got = self._quyet_bang_so(t, "M10")
        self.assertTrue(got is None or ap.verdict(*got, T["G1_class_label_retest"], MARGIN) == X, got)

    def test_m10_ma_ngoai_so(self):
        """[M10-f] Mã ngoài sổ trong nhãn lớp — mong đợi: validate chặn hoặc đánh dấu."""
        self.assertTrue(_validate_chan_ma_ngoai_so(self.tables_ooc),
                        f"ma '{self.ooc_code}' vao hop hai luot cua M10, validate khong bao")


if __name__ == "__main__":
    unittest.main()
