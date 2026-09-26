"""WP8 power, version 1.1: can the locked reading rules return an answer at all?

v1.1 (2026-09-26) changes ONE thing: the fake data it reads is pilot_gia_v0.3.
Since 26/09 analyze_pilot.validate enforces VH-6 (a) and the workbook v1.2 debrief
vocabulary, and pilot_gia_v0.2 breaks both (98 violations), so v1.0 stops at the
current HEAD; it still reproduces at commit 28a583a. Blocks [1]-[5] are exact
binomial enumerations and do not read the fake data at all -- they cannot change.
Blocks [6] and [7] read CI widths from the fake data, and are re-run here.

v0.1 (2026-09-09) asked that question for the reading rule of go/no-go section 1.
Three things have changed since, all before any pilot data exists:

  DEV-010  the 90th-percentile clause left G1 and became descriptive (closes KQ-1)
  DEV-011  the test-retest list is generated after round 1 by a rule locked before
           it, so N_tr stays at 20 eligible cases (closes KQ-8)
  DEV-014  G3b, G5a, G5b and G1c are read by the 95% CI alone, with no 8-point
           margin (re-opens KQ-2 with a different rule, and is the new work here)

Nothing here proposes a threshold. Thresholds are read from
governance/WP8_THRESHOLDS.json (DEV-015), and the reading rules are imported from
experiments/analyze_pilot.py rather than reimplemented, so that a power number and
the pilot analysis can never drift apart.

The binomial parts are exact: every reading is enumerated over k = 0..n. The two
coefficient parts (kappa, Spearman) use the bootstrap standard error actually
observed on the fake pilot data, and say so.

Run:
    .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260926_WP8_power_v1.1.py
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FAKE_DATA = ROOT / "BaoCao" / "MinhHien" / "du_lieu" / "pilot_gia_v0.3"
CONFIG = ROOT / "configs" / "pilot_analysis.json"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "experiments" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ap = _load("analyze_pilot")
T = ap.load_thresholds()
MARGIN = T["margin"]
HALF = 0.5  # 'median above c' is exactly 'more than half the cases above c'


def binom_pmf(k: int, n: int, p: float) -> float:
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def proportion_rule(n: int, p_true: float, threshold: float) -> dict[str, float]:
    """Section 1 of go/no-go, enumerated exactly (the rule of v0.1)."""
    out = {"dat": 0.0, "vung_xam": 0.0, "khong_dat_ro": 0.0, "khong_xac_dinh": 0.0}
    for k in range(n + 1):
        out[ap.verdict(k, n, threshold, MARGIN)] += binom_pmf(k, n, p_true)
    return out


def ci_only_rule(n: int, p_true: float, op: str, threshold: float) -> dict[str, float]:
    """Section 1.1 of go/no-go (DEV-014), enumerated exactly."""
    out = {"khop": 0.0, "vung_xam": 0.0, "khong_khop": 0.0, "khong_xac_dinh": 0.0}
    for k in range(n + 1):
        lo, hi = ap.wilson(k, n)
        out[ap.read_ci_only(lo, hi, op, threshold)] += binom_pmf(k, n, p_true)
    return out


def decision_window(n: int, op: str, threshold: float) -> dict[str, list[int]]:
    """Which observed counts decide anything at all, at this n."""
    window: dict[str, list[int]] = {"khop": [], "vung_xam": [], "khong_khop": []}
    for k in range(n + 1):
        lo, hi = ap.wilson(k, n)
        window[ap.read_ci_only(lo, hi, op, threshold)].append(k)
    return window


def smallest_n(op: str, threshold: float, p_true: float, target: float,
               reading: str = "khop", limit: int = 600) -> int | None:
    for n in range(5, limit + 1):
        if ci_only_rule(n, p_true, op, threshold)[reading] >= target:
            return n
    return None


def se_from_ci(lo: float, hi: float) -> float:
    """The bootstrap interval, read back as a standard error on the normal scale."""
    return (hi - lo) / (2 * ap.Z)


def line(char: str = "=") -> None:
    print(char * 78)


def block(title: str) -> None:
    print()
    line()
    print(title)
    line()


def main() -> None:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    tables = ap.load_pilot(FAKE_DATA, config.get("adjudication_present", True))
    res = ap.analyse(tables, config, T)
    n_tr = res["M06_tail_g1"][1]
    ops = T["ci_only_ops"]

    print("WP8 - CO MAU VA DO MANH, BAN v1.1")
    print(f"Nguong doc tu: {ap.THRESHOLDS_FILE.relative_to(ROOT)} (DEV-015)")
    print(f"Quy tac doc nhap tu: experiments/analyze_pilot.py (verdict, read_ci_only)")
    print(f"Du lieu gia de lay do rong CI thuc te: {FAKE_DATA.relative_to(ROOT)}")
    print(f"N_tr hieu dung tren du lieu gia: {n_tr} (KQ-8)")

    block("[1] Cac ve TY LE - quy tac muc 1, bien 8 diem (khong doi so voi v0.1)")
    for name, key, threshold, direction in (
        ("G1a bat dong thuc chat >= nguong", "G1_substantive_disagreement",
         T["G1_substantive_disagreement"], "dat"),
        ("G1b agreement nhan lop >= nguong", "G1_class_label_retest",
         T["G1_class_label_retest"], "dat"),
        ("G3a loi guideline/taxonomy >= nguong (mau so N_bd, khong phai 100)",
         "G3_guideline_taxonomy", T["G3_guideline_taxonomy"], "dat"),
    ):
        print(f"\n  {name} = {threshold:.2f}")
        print(f"  {'p that':>8}{'n':>6}{'P(dat)':>10}{'P(xam)':>10}{'P(ko dat)':>12}")
        for n in (100, 72, 20):
            for p in (threshold - 0.10, threshold - 0.05, threshold, threshold + 0.05,
                      threshold + 0.10):
                if not 0.0 <= p <= 1.0:
                    continue
                r = proportion_rule(n, p, threshold)
                print(f"  {p:>8.2f}{n:>6}{r['dat'] * 100:>10.1f}"
                      f"{r['vung_xam'] * 100:>10.1f}{r['khong_dat_ro'] * 100:>12.1f}")
            print()

    block("[2] G1c - JSD trung vi <= nguong, doc CHI THEO CI (DEV-014)")
    print(f"  Ve: ty le ca co JSD > {T['G1_js_median']:.2f} phai <= {HALF:.2f}")
    print(f"  {'p that':>8}{'N_tr':>6}{'P(khop)':>10}{'P(xam)':>10}{'P(ko khop)':>12}")
    for n in (18, 20, 30, 50, 85, 100):
        for p in (0.10, 0.20, 0.30, 0.40, 0.50, 0.60):
            r = ci_only_rule(n, p, ops["G1c"], HALF)
            print(f"  {p:>8.2f}{n:>6}{r['khop'] * 100:>10.1f}"
                  f"{r['vung_xam'] * 100:>10.1f}{r['khong_khop'] * 100:>12.1f}")
        print()

    block("[3] G5a - JSD trung vi > nguong, doc CHI THEO CI (DEV-014)")
    print(f"  Ve: ty le ca co JSD > {T['G5_js_median']:.2f} phai > {HALF:.2f}")
    print(f"  {'p that':>8}{'N_tr':>6}{'P(khop)':>10}{'P(xam)':>10}{'P(ko khop)':>12}")
    for n in (18, 20, 30, 50, 100):
        for p in (0.40, 0.50, 0.60, 0.70, 0.80, 0.90):
            r = ci_only_rule(n, p, ops["G5a"], HALF)
            print(f"  {p:>8.2f}{n:>6}{r['khop'] * 100:>10.1f}"
                  f"{r['vung_xam'] * 100:>10.1f}{r['khong_khop'] * 100:>12.1f}")
        print()

    block("[4] Cua so quyet dinh - so ca duoi duong doc duoc dieu gi")
    for label, clause, op in (("G1c", "G1c", ops["G1c"]), ("G5a", "G5a", ops["G5a"])):
        for n in (n_tr, 20):
            w = decision_window(n, op, HALF)
            def span(name: str) -> str:
                ks = w[name]
                return f"{ks[0]}..{ks[-1]}" if ks else "khong co k nao"
            print(f"  {label}, N_tr = {n:>3}: khop k = {span('khop'):>10} | "
                  f"xam k = {span('vung_xam'):>10} | khong khop k = {span('khong_khop'):>10}")
        print()

    block("[5] Can bao nhieu ca test-retest de doc duoc, theo quy tac moi")
    for label, op, targets in (("G1c (chieu KHOP, tuc thuan loi)", ops["G1c"],
                                (0.20, 0.25, 0.30, 0.35)),
                               ("G5a (chieu KHOP, tuc kich hoat HA q_sup)", ops["G5a"],
                                (0.80, 0.75, 0.70, 0.65))):
        print(f"  {label}")
        for p in targets:
            n80 = smallest_n(op, HALF, p, 0.80)
            n90 = smallest_n(op, HALF, p, 0.90)
            print(f"    p that = {p:.2f}  ->  N_tr >= {n80} cho 80%, "
                  f">= {n90} cho 90%")
        print()

    block("[6] G3b va G5b - he so, khong phai ty le")
    klo, khi, _ = res["M02_three_char_ci"]
    slo, shi, _ = res["M07_ci"]
    for label, point, lo, hi, threshold, unit_n in (
        ("G3b kappa 3 ky tu", res["M02_three_char"], klo, khi, T["G3_kappa_3char"],
         res["N_ca"]),
        ("G5b Spearman q_sup", res["M07"], slo, shi, T["G5_spearman"], n_tr),
    ):
        se = se_from_ci(lo, hi)
        need = ap.Z * se
        print(f"\n  {label}: diem {point:.4f}, CI [{lo:.3f}, {hi:.3f}] tren du lieu gia")
        print(f"    SE bootstrap = {se:.4f} (n = {unit_n} don vi tai lay mau)")
        print(f"    De doc duoc (ca CI mot phia), gia tri that phai cach nguong "
              f"{threshold:.2f} it nhat {need:.3f}")
        print(f"      -> quyet duoc khi gia tri that < {threshold - need:.3f} "
              f"hoac > {threshold + need:.3f}")
        print(f"      -> nam giua hai moc do la VUNG XAM, du lay dung diem uoc luong nao")
        for target in (0.10, 0.15, 0.20):
            # SE ~ 1/sqrt(n): n can de 1.96*SE < target
            n_need = math.ceil(unit_n * (need / target) ** 2)
            print(f"    Cach nguong {target:.2f} thi can khoang {n_need} don vi "
                  f"(gia dinh SE ~ 1/can(n))")
    print()
    print("  Ky vong kappa theo MedicalGraph cung muc ma 3 ky tu: 0.4706.")
    kse = se_from_ci(klo, khi)
    print(f"    Cach nguong {T['G3_kappa_3char']:.2f} la "
          f"{0.4706 - T['G3_kappa_3char']:.4f} > {ap.Z * kse:.3f} -> G3b DOC DUOC "
          f"neu kappa that o muc do.")

    block("[7] Quy tac cu vs quy tac moi tren cung du lieu gia")
    rows = ap.go_nogo(res, ap.read_g2(thresholds=T), T)
    print(f"  {'Ve':>5}{'diem':>10}{'CI 95%':>20}{'doc theo DIEM':>16}{'doc theo CI':>14}")
    point_reading = {
        "G3b": "khong_khop" if not res["M02_three_char"] < T["G3_kappa_3char"] else "khop",
        "G5b": "khong_khop" if not res["M07"] < T["G5_spearman"] else "khop",
    }
    for clause in ("G3b", "G5b"):
        c = [x for r in rows for x in r["clauses"] if x["id"] == clause][0]
        print(f"  {clause:>5}{c['estimate']:>10}{c['ci']:>20}"
              f"{point_reading[clause]:>16}{c['reading']:>14}")
    for clause, key in (("G5a", "M06_tail_g5"), ("G1c", "M06_tail_g1")):
        k, n = res[key]
        c = [x for r in rows for x in r["clauses"] if x["id"] == clause][0]
        if clause == "G5a":
            old = "khop" if n and k / n > HALF else "khong_khop"
        else:
            old = "khop" if n and k / n <= HALF else "khong_khop"
        est = f"{k}/{n}"
        print(f"  {clause:>5}{est:>10}{c['ci']:>20}{old:>16}{c['reading']:>14}")
    print()
    print("  Doc theo diem tra ve mot ket luan cung o moi truong hop. Doc theo CI tra ve")
    print("  'vung xam' khi du lieu khong du de ket luan - do la thong tin, khong phai loi.")
    print()


if __name__ == "__main__":
    main()
