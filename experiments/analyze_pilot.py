"""WP8 pilot analysis: compute M01-M13 and read them against the locked thresholds.

The point of this script is that it exists *before* the pilot data does. Writing
it afterwards would let the analysis be adjusted to the results, which is the
leak the assignment (section 3.5, H3) sets this task up to prevent. It therefore
runs end to end on synthetic pilot data produced by experiments/make_fake_pilot.py.

Formulas are defined in
BaoCao/MinhHien/file_nop/20260909_WP8_STATISTICAL_ANALYSIS_PLAN_v0.1.md section 5.
Thresholds belong to BaoCao/BaThanh/file_nop/WP8_GO_NOGO_RULES_v1.0.md and are
locked; nothing here may change them. They are carried in THRESHOLDS purely so
the printed report can show the comparison.

Choices that depend on unanswered design questions (Q1-Q5) live in
configs/pilot_analysis.json, not in this file. When those questions are answered
the config changes, not the code.

Usage:
    python experiments/analyze_pilot.py --data <dir> [--config configs/pilot_analysis.json]
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]

Z = 1.959963984540054  # two-sided 95%
MARGIN = 0.08  # go/no-go section 1: lower bound may sit at most 8 pp below

# Locked in WP8_GO_NOGO_RULES_v1.0.md, which is prose, not a machine-readable file.
# These constants are therefore a SECOND COPY of numbers that live somewhere else,
# which is the two-sources-of-truth pattern the SAP itself objects to for M08.
#
# The risk is concrete: if the team lead revises a threshold through a deviation
# entry, this dict goes stale and the script keeps printing comparisons against
# the old value without complaining.
#
# Not fixed here on purpose. The fix -- a machine-readable copy of the locked
# thresholds -- would mean deriving a governed artifact from the team lead's
# document, which is his call and not the statistician's. Raised for decision;
# see the H4 checklist report.
THRESHOLDS = {
    "G1_substantive_disagreement": 0.20,
    "G1_class_label_retest": 0.80,
    "G1_js_median": 0.10,
    "G1_js_p90": 0.25,
    "G3_guideline_taxonomy": 0.50,
    "G3_kappa_3char": 0.35,
    "G4_multi_support": 0.10,
    "G4_multi_support_ci": 0.20,
    "G5_js_median": 0.25,
    "G5_spearman": 0.50,
    "G6_insufficient": 0.10,
    "G6_insufficient_ci": 0.05,
}

CLASS_ABSENT = "absent"


# --- basic statistics ---------------------------------------------------------


def wilson(k: int, n: int, z: float = Z) -> tuple[float, float]:
    """Wilson score interval, no continuity correction. M04."""
    if n <= 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def verdict(k: int, n: int, threshold: float) -> str:
    """M12, the generic reading rule of go/no-go section 1.

    An empty denominator is not a verdict of any kind; say so rather than
    returning something a reader could mistake for a measurement.
    """
    if n <= 0:
        return "khong_xac_dinh"
    lo, hi = wilson(k, n)
    if k / n >= threshold and lo >= threshold - MARGIN:
        return "dat"
    if hi < threshold:
        return "khong_dat_ro"
    return "vung_xam"


def js_divergence(p: dict[str, float], q: dict[str, float]) -> float:
    """Jensen-Shannon divergence, log base 2, so the result lies in [0, 1]. M06.

    The base is not a detail. With natural log the range is [0, ln 2] and every
    locked threshold would be read on the wrong scale, silently, because both
    scales produce numbers below 1.

    Support is the union of the two rounds, missing coordinates padded with 0,
    under the convention 0*log0 = 0. Two identical distributions give exactly
    0.0, never NaN.
    """
    support = set(p) | set(q)
    if not support:
        return float("nan")
    total = 0.0
    for code in support:
        pi = p.get(code, 0.0)
        qi = q.get(code, 0.0)
        m = 0.5 * (pi + qi)
        if m <= 0.0:
            continue
        if pi > 0.0:
            total += 0.5 * pi * math.log2(pi / m)
        if qi > 0.0:
            total += 0.5 * qi * math.log2(qi / m)
    return max(0.0, total)


def _average_ranks(values: Sequence[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        shared = (i + j) / 2.0 + 1.0
        for t in range(i, j + 1):
            ranks[order[t]] = shared
        i = j + 1
    return ranks


def spearman(xs: Sequence[float], ys: Sequence[float]) -> float:
    """Spearman correlation with average ranks for ties. M07.

    Returns NaN when it is not defined: fewer than three pairs, or one of the
    variables constant (which is the common case when q_sup is read over a
    codebook that is mostly zeros).
    """
    if len(xs) != len(ys) or len(xs) < 3:
        return float("nan")
    rx, ry = _average_ranks(xs), _average_ranks(ys)
    n = len(rx)
    mx, my = sum(rx) / n, sum(ry) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    if sxx <= 0.0 or syy <= 0.0:
        return float("nan")
    return sxy / math.sqrt(sxx * syy)


def fleiss_kappa(assignments: Sequence[Sequence[str]]) -> float:
    """Fleiss kappa. `assignments[i]` are the categories given to case i.

    Cases rated fewer than twice carry no agreement information and are dropped.
    """
    units = [a for a in assignments if len(a) >= 2]
    if not units:
        return float("nan")
    categories = sorted({c for unit in units for c in unit})
    if len(categories) < 2:
        return float("nan")  # everyone agreed on one category: kappa undefined
    p_bar_terms = []
    counts: dict[str, int] = defaultdict(int)
    total_ratings = 0
    for unit in units:
        m = len(unit)
        per: dict[str, int] = defaultdict(int)
        for c in unit:
            per[c] += 1
            counts[c] += 1
        total_ratings += m
        p_bar_terms.append((sum(v * v for v in per.values()) - m) / (m * (m - 1)))
    p_bar = sum(p_bar_terms) / len(p_bar_terms)
    p_e = sum((counts[c] / total_ratings) ** 2 for c in categories)
    if p_e >= 1.0:
        return float("nan")
    return (p_bar - p_e) / (1.0 - p_e)


def krippendorff_alpha(assignments: Sequence[Sequence[str]]) -> float:
    """Krippendorff alpha with the nominal difference function.

    Unlike Fleiss it tolerates a different number of raters per case, which is
    why it is the branch for a rotating panel (Q1).
    """
    units = [a for a in assignments if len(a) >= 2]
    if not units:
        return float("nan")
    coincidence: dict[tuple[str, str], float] = defaultdict(float)
    for unit in units:
        m = len(unit)
        per: dict[str, int] = defaultdict(int)
        for c in unit:
            per[c] += 1
        for c, nc in per.items():
            for k, nk in per.items():
                delta = 1.0 if c == k else 0.0
                coincidence[(c, k)] += nc * (nk - delta) / (m - 1)
    marginals: dict[str, float] = defaultdict(float)
    for (c, _k), v in coincidence.items():
        marginals[c] += v
    n = sum(marginals.values())
    if n <= 1:
        return float("nan")
    d_o = sum(v for (c, k), v in coincidence.items() if c != k)
    d_e = sum(
        marginals[c] * marginals[k] / (n - 1)
        for c in marginals
        for k in marginals
        if c != k
    )
    if d_e <= 0.0:
        return float("nan")
    return 1.0 - d_o / d_e


# --- loading ------------------------------------------------------------------


def _read(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _as_bool(text: str) -> bool:
    return str(text).strip().lower() in ("true", "1", "yes")


def _codes(text: str) -> list[str]:
    return [c for c in str(text).split(";") if c]


def load_pilot(data_dir: Path, adjudication_present: bool = True) -> dict[str, Any]:
    tables = {
        "annotations": _read(data_dir / "annotations.csv"),
        "plausibility": _read(data_dir / "plausibility.csv"),
        "debrief": _read(data_dir / "debrief.csv"),
    }
    path = data_dir / "adjudication.csv"
    tables["adjudication"] = _read(path) if adjudication_present and path.exists() else []
    return tables


def _truncate(code: str | None, level: str) -> str | None:
    if not code:
        return None
    if level == "chapter":
        return code[:1]
    if level == "three_char":
        return code[:3]
    return code


# --- the thirteen quantities --------------------------------------------------


def disagreement_cases(annotations: Sequence[dict[str, str]]) -> set[str]:
    """Set D of M01: cases where two annotators differ at the 3-character level.

    Round 1 only: a retest round is the same annotator, not a second opinion.
    """
    by_case: dict[str, set[str | None]] = defaultdict(set)
    for row in annotations:
        if int(row["round"]) != 1:
            continue
        by_case[row["case_id"]].add(_truncate(row["primary_code"] or None, "three_char"))
    return {case for case, codes in by_case.items() if len(codes) > 1}


def m01_guideline_taxonomy(
    debrief: Sequence[dict[str, str]], disagreed: set[str]
) -> tuple[int, int]:
    """M01. Denominator is N_bd, the number of disagreement cases -- not 100."""
    rows = [r for r in debrief if r["case_id"] in disagreed]
    hits = sum(
        1 for r in rows if r["cause"] in ("guideline_error", "taxonomy_error")
    )
    return hits, len(rows)


def m02_kappa(
    annotations: Sequence[dict[str, str]], level: str, config: dict[str, Any]
) -> float:
    """M02. Unit is (case, annotator) -> the primary code truncated to `level`."""
    per_case: dict[str, list[str]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) != 1:
            continue
        if _as_bool(row["insufficient"]):
            if config.get("insufficient_in_kappa") == "excluded":
                continue
            per_case[row["case_id"]].append("INSUFFICIENT_INFORMATION")
            continue
        code = _truncate(row["primary_code"] or None, level)
        if code:
            per_case[row["case_id"]].append(code)
    units = list(per_case.values())
    if config.get("kappa_coefficient") == "krippendorff":
        return krippendorff_alpha(units)
    return fleiss_kappa(units)


def m03_insufficient(
    adjudication: Sequence[dict[str, str]], annotations: Sequence[dict[str, str]]
) -> tuple[int, int]:
    """M03. Post-adjudication status (A1), falling back to majority if absent."""
    if adjudication:
        hits = sum(1 for r in adjudication if _as_bool(r["insufficient_final"]))
        return hits, len(adjudication)
    per_case: dict[str, list[bool]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) == 1:
            per_case[row["case_id"]].append(_as_bool(row["insufficient"]))
    hits = sum(1 for flags in per_case.values() if sum(flags) * 2 > len(flags))
    return hits, len(per_case)


def _final_sets(
    adjudication: Sequence[dict[str, str]], plausibility: Sequence[dict[str, str]]
) -> dict[str, set[str]]:
    """A_sup per case: post-adjudication, or the union across annotators if not."""
    if adjudication:
        return {r["case_id"]: set(_codes(r["A_sup_final"])) for r in adjudication}
    out: dict[str, set[str]] = defaultdict(set)
    for row in plausibility:
        if int(row["round"]) == 1 and row["class"] == "supported":
            out[row["case_id"]].add(row["code"])
    return dict(out)


def m05_multi_support(a_sup: dict[str, set[str]]) -> tuple[int, int]:
    """M05."""
    return sum(1 for codes in a_sup.values() if len(codes) > 1), len(a_sup)


def m09_substantive(
    a_sup: dict[str, set[str]], debrief: Sequence[dict[str, str]]
) -> tuple[int, int]:
    """M09. Dual condition, and the denominator is N_ca -- not N_bd like M01."""
    genuine = {r["case_id"] for r in debrief if r["cause"] == "genuine_clinical"}
    hits = sum(
        1 for case, codes in a_sup.items() if len(codes) > 1 and case in genuine
    )
    return hits, len(a_sup)


def _q_sup(plausibility: Sequence[dict[str, str]]) -> dict[tuple[str, str, int], dict[str, float]]:
    """Normalised plausibility over supported codes, keyed by (case, annotator, round)."""
    raw: dict[tuple[str, str, int], dict[str, float]] = defaultdict(dict)
    for row in plausibility:
        if row["class"] != "supported":
            continue
        key = (row["case_id"], row["annotator_id"], int(row["round"]))
        raw[key][row["code"]] = float(row["points"])
    out: dict[tuple[str, str, int], dict[str, float]] = {}
    for key, points in raw.items():
        total = sum(points.values())
        out[key] = {c: v / total for c, v in points.items()} if total > 0 else {}
    return out


def m06_js_values(plausibility: Sequence[dict[str, str]]) -> list[float]:
    """JS divergence per retested (case, annotator). M06."""
    q = _q_sup(plausibility)
    pairs = sorted(
        {(case, ann) for (case, ann, rnd) in q if rnd == 2}
    )
    values = []
    for case, ann in pairs:
        first = q.get((case, ann, 1))
        second = q.get((case, ann, 2))
        if first is None or second is None:
            continue
        if not first and not second:
            continue  # both rounds insufficient: no distribution to compare
        values.append(js_divergence(first, second))
    return values


def m06_m11_tail(values: Sequence[float], threshold: float) -> tuple[int, int]:
    """Quantile criteria expressed as a proportion, so M04 (Wilson) applies.

    'median <= t' is 'share of cases above t <= 50%'.
    'p90 <= t'    is 'share of cases above t <= 10%'.
    """
    return sum(1 for v in values if v > threshold), len(values)


def select_retest_cases(
    annotations: Sequence[dict[str, str]],
    plausibility: Sequence[dict[str, str]],
    primary_annotator: str,
    n: int,
    seed: int,
) -> list[str]:
    """M13: pick the test-retest cases AFTER round 1, by a rule locked BEFORE it.

    Locked 2026-09-10 (Q2): shuffle the case ids with `seed`, then take the first
    `n` cases the primary annotator scored validly in round 1. Valid means not
    INSUFFICIENT_INFORMATION and carrying at least one supported code -- those are
    exactly the cases that contribute nothing to the JS divergence sample, which
    is why N_tr fell to 18 on the synthetic run (report KQ-8).

    Selecting after round 1 is what makes N_tr actually 20. The rule is fixed in
    advance and the list is generated, never chosen by hand: that is the whole
    difference between this and picking convenient cases.
    """
    import random

    scored: set[str] = set()
    for row in plausibility:
        if (
            int(row["round"]) == 1
            and row["annotator_id"] == primary_annotator
            and row["class"] == "supported"
        ):
            scored.add(row["case_id"])

    insufficient = {
        row["case_id"]
        for row in annotations
        if int(row["round"]) == 1
        and row["annotator_id"] == primary_annotator
        and _as_bool(row["insufficient"])
    }

    cases = sorted({row["case_id"] for row in annotations})
    random.Random(seed).shuffle(cases)
    eligible = [c for c in cases if c in scored and c not in insufficient]
    return eligible[:n]


def m07_spearman(plausibility: Sequence[dict[str, str]]) -> float:
    """M07: ONE pooled coefficient over (case, annotator, code in the union).

    Never a per-case coefficient averaged afterwards: those vectors are 2-6 long,
    sometimes 1, and the mean of meaningless numbers is not meaningful.
    """
    q = _q_sup(plausibility)
    xs: list[float] = []
    ys: list[float] = []
    for case, ann in sorted({(c, a) for (c, a, r) in q if r == 2}):
        first, second = q.get((case, ann, 1)), q.get((case, ann, 2))
        if first is None or second is None:
            continue
        for code in sorted(set(first) | set(second)):
            xs.append(first.get(code, 0.0))
            ys.append(second.get(code, 0.0))
    return spearman(xs, ys)


def m10_class_label_retest(plausibility: Sequence[dict[str, str]]) -> tuple[int, int]:
    """M10. Unit is the UNION of codes touched by either round -- see SAP 5.10.

    Using the whole codebook instead would score 0.867 for an annotator who
    switched to an entirely different code, because the codes nobody used
    'agree' on being absent. That passes the 0.80 threshold.
    """
    labels: dict[tuple[str, str, int], dict[str, str]] = defaultdict(dict)
    for row in plausibility:
        key = (row["case_id"], row["annotator_id"], int(row["round"]))
        labels[key][row["code"]] = row["class"]
    agree = 0
    total = 0
    for case, ann in sorted({(c, a) for (c, a, r) in labels if r == 2}):
        first = labels.get((case, ann, 1), {})
        second = labels.get((case, ann, 2), {})
        for code in set(first) | set(second):
            total += 1
            if first.get(code, CLASS_ABSENT) == second.get(code, CLASS_ABSENT):
                agree += 1
    return agree, total


# --- reporting ----------------------------------------------------------------


def _fmt_rate(k: int, n: int) -> str:
    if n <= 0:
        return "  n/a (mau so = 0)"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k/n:.3f}  CI95 [{lo:.3f}, {hi:.3f}]"


def analyse(tables: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    annotations = tables["annotations"]
    plausibility = tables["plausibility"]
    adjudication = tables["adjudication"]
    debrief = tables["debrief"]

    disagreed = disagreement_cases(annotations)
    a_sup = _final_sets(adjudication, plausibility)
    js_values = m06_js_values(plausibility)

    out: dict[str, Any] = {
        "N_bd": len(disagreed),
        "M01": m01_guideline_taxonomy(debrief, disagreed),
        "M02_chapter": m02_kappa(annotations, "chapter", config),
        "M02_three_char": m02_kappa(annotations, "three_char", config),
        "M02_full": m02_kappa(annotations, "full", config),
        "M03": m03_insufficient(adjudication, annotations),
        "M05": m05_multi_support(a_sup),
        "M09": m09_substantive(a_sup, debrief),
        "M06_values": js_values,
        "M06_tail_g1": m06_m11_tail(js_values, THRESHOLDS["G1_js_median"]),
        "M06_tail_g5": m06_m11_tail(js_values, THRESHOLDS["G5_js_median"]),
        "M11_tail": m06_m11_tail(js_values, THRESHOLDS["G1_js_p90"]),
        "M07": m07_spearman(plausibility),
        "M10": m10_class_label_retest(plausibility),
    }
    return out


def report(res: dict[str, Any], config: dict[str, Any]) -> None:
    def line(label: str, text: str) -> None:
        print(f"  {label:<34}{text}")

    print("=" * 78)
    print("WP8 PILOT ANALYSIS")
    print("=" * 78)
    print(f"  SAP {config.get('sap_version')} | kappa={config.get('kappa_coefficient')}"
          f" | insufficient={config.get('insufficient_in_kappa')}"
          f" | js_unit={config.get('js_unit')}")
    if config.get("_status", "").startswith("DRAFT"):
        print("  !! CAU HINH DANG O TRANG THAI DRAFT - khong dung cho du lieu that.")

    print()
    print("-" * 78)
    print("KHOI 1 - AGREEMENT")
    print("-" * 78)
    for level in ("chapter", "three_char", "full"):
        k = res[f"M02_{level}"]
        mark = "  <- G3" if level == "three_char" else "     (mo ta)"
        line(f"M02 kappa {level}", f"{k:.4f}{mark}" if k == k else f"n/a{mark}")

    print()
    print("-" * 78)
    print("KHOI 2 - AMBIGUITY")
    print("-" * 78)
    line("M05 ty le |A_sup| > 1", _fmt_rate(*res["M05"]) + "   <- G4")

    print()
    print("-" * 78)
    print("KHOI 3 - STABILITY")
    print("-" * 78)
    vals = res["M06_values"]
    if vals:
        srt = sorted(vals)
        med = srt[len(srt) // 2] if len(srt) % 2 else 0.5 * (srt[len(srt)//2 - 1] + srt[len(srt)//2])
        line("M06 JSD trung vi (uoc luong diem)", f"{med:.4f}   tren {len(vals)} quan sat")
        if config.get("js_report_mean"):
            line("M06 JSD trung binh (Q5)", f"{sum(vals)/len(vals):.4f}     (mo ta)")
    else:
        line("M06 JSD trung vi", "n/a (khong co ca test-retest)")
    line("M06 duoi > 0.10 (G1)", _fmt_rate(*res["M06_tail_g1"]))
    line("M06 duoi > 0.25 (G5)", _fmt_rate(*res["M06_tail_g5"]))
    role = config.get("js_p90_role", "descriptive")
    line("M11 phan vi 90 cua JSD", f"{_fmt_rate(*res['M11_tail'])}     ({role})")
    if role == "descriptive":
        print("       Chot 2026-09-10 (Phuong an A): phan vi 90 la CHI SO MO TA PHU,")
        print("       KHONG dung lam dieu kien No-Go. Ly do: o N_tr = 20 khoang tin cay")
        print("       95% khong co can tren huu han (do phu toi da 87.8% < 95%). KQ-1.")
    sp = res["M07"]
    line("M07 Spearman gop", f"{sp:.4f}" if sp == sp else "n/a (khong xac dinh)")
    line("M10 agreement nhan lop", _fmt_rate(*res["M10"]) + "   <- G1")

    print()
    print("-" * 78)
    print("KHOI 4 - LABEL QUALITY")
    print("-" * 78)
    line("M03 ty le INSUFFICIENT", _fmt_rate(*res["M03"]) + "   <- G6")

    print()
    print("-" * 78)
    print("DOI CHIEU SAU DONG G1-G6 (doc theo thu tu go/no-go)")
    print("-" * 78)
    print(f"  N_bd (mau so cua G3) = {res['N_bd']}"
          + ("   !! DO_TIN_CAY_THAP (< 30)" if res["N_bd"] < 30 else ""))
    print()

    k, n = res["M01"]
    print(f"  G3a  loi guideline/taxonomy  {_fmt_rate(k, n)}")
    print(f"       verdict = {verdict(k, n, THRESHOLDS['G3_guideline_taxonomy'])}"
          f"   (nguong {THRESHOLDS['G3_guideline_taxonomy']})")
    kap = res["M02_three_char"]
    print(f"  G3b  kappa 3 ky tu           {kap:.4f}" if kap == kap else "  G3b  kappa 3 ky tu           n/a")
    print(f"       nguong {THRESHOLDS['G3_kappa_3char']}"
          f" - kappa khong phai ty le, CI can bootstrap (SAP 5.3)")

    k, n = res["M03"]
    lo, _hi = wilson(k, n) if n else (float("nan"), float("nan"))
    fired = n > 0 and k / n > THRESHOLDS["G6_insufficient"] and lo > THRESHOLDS["G6_insufficient_ci"]
    print(f"  G6   INSUFFICIENT            {_fmt_rate(k, n)}")
    print(f"       kich hoat THEM TANG defer = {fired}")

    k, n = res["M05"]
    _lo, hi = wilson(k, n) if n else (float("nan"), float("nan"))
    fired = n > 0 and k / n < THRESHOLDS["G4_multi_support"] and hi < THRESHOLDS["G4_multi_support_ci"]
    print(f"  G4   |A_sup| > 1             {_fmt_rate(k, n)}")
    print(f"       kich hoat THU HEP = {fired}")

    print(f"  G5   JSD duoi > 0.25         {_fmt_rate(*res['M06_tail_g5'])}")
    print(f"       Spearman = " + (f"{sp:.4f}" if sp == sp else "n/a")
          + f"   (nguong {THRESHOLDS['G5_spearman']})")

    print("  G2   khong tinh o day - doc tu results/confirmatory/decision_table.csv")
    print("       qua experiments/decision_report.py::_cell_decision (SAP 5.8)")

    k, n = res["M09"]
    print(f"  G1a  bat dong thuc chat      {_fmt_rate(k, n)}")
    print(f"       verdict = {verdict(k, n, THRESHOLDS['G1_substantive_disagreement'])}"
          f"   (nguong {THRESHOLDS['G1_substantive_disagreement']})")
    k, n = res["M10"]
    print(f"  G1b  agreement nhan lop      {_fmt_rate(k, n)}")
    print(f"       verdict = {verdict(k, n, THRESHOLDS['G1_class_label_retest'])}"
          f"   (nguong {THRESHOLDS['G1_class_label_retest']})")
    print(f"  G1c  JSD trung vi <= 0.10    {_fmt_rate(*res['M06_tail_g1'])}"
          f"   (duoi phai <= 50%)")
    if config.get("js_p90_role", "descriptive") == "descriptive":
        print("  G1d  JSD phan vi 90          DA HA xuong chi so mo ta 2026-09-10")
        print("       (Phuong an A) - khong con la mot ve cua dieu kien GO")
    else:
        print("  G1d  JSD phan vi 90 <= 0.25  " + _fmt_rate(*res["M11_tail"]))

    print()
    print("  Moi dong deu duoc in ra ke ca dong khong dan toi quyet dinh -")
    print("  nguyen tac 5 cam chon loc chi bao cao ket qua thuan loi.")
    print()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True,
                        help="Thu muc chua annotations.csv, plausibility.csv, "
                             "adjudication.csv, debrief.csv")
    parser.add_argument("--config", type=Path,
                        default=ROOT / "configs" / "pilot_analysis.json")
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    tables = load_pilot(args.data, config.get("adjudication_present", True))
    report(analyse(tables, config), config)


if __name__ == "__main__":
    main()
