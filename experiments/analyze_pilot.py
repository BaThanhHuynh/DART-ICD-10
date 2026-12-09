"""WP8 pilot analysis: compute M01-M13 and read them against the locked thresholds.

The point of this script is that it exists *before* the pilot data does. Writing
it afterwards would let the analysis be adjusted to the results, which is the
leak the assignment (section 3.5, H3) sets this task up to prevent. It therefore
runs end to end on synthetic pilot data produced by experiments/make_fake_pilot.py.

Formulas are defined in
BaoCao/MinhHien/file_nop/20260910_WP8_STATISTICAL_ANALYSIS_PLAN_v1.0.md section 5.
Thresholds belong to BaoCao/BaThanh/file_nop/wp_ky_thuat/WP8_GO_NOGO_RULES_v1.0.md and are
locked; nothing here may change them. They are read at run time from
governance/WP8_THRESHOLDS.json (DEV-015): this script keeps no copy of its own
and stops when that file is missing or malformed.

Choices that depend on design questions (Q1-Q5, VH-5) live in
configs/pilot_analysis.json, not in this file. When a question is answered the
config changes, not the code.

Data that breaks the schema stops the analysis with every violation listed
(validate). Nothing is skipped silently: a skipped row changes a number that a
decision is read from.

Usage:
    python experiments/analyze_pilot.py --data <dir> [--config configs/pilot_analysis.json]
                                        [--retest-list <file>] [--report-md <file>]

--retest-list is mandatory on real data that holds round-2 annotations (QD4,
decision minutes v1.5, 2026-09-29; DEV-023): without it the run stops. A folder
counts as synthetic only when it carries DU_LIEU_GIA.txt, the marker that
experiments/make_fake_pilot.py writes; every other folder is real.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[1]
DECISION_TABLE = ROOT / "results" / "confirmatory" / "decision_table.csv"

Z = 1.959963984540054  # two-sided 95%

# Every go/no-go number is read from this file and from nowhere else (DEV-015,
# 2026-09-16). Keeping a second copy inside the script is what let DEV-010 remove
# the p90 clause from the G1 line of the document while the code went on printing
# comparisons against the old rule, and said nothing. A missing or malformed file
# therefore stops the run: falling back to a built-in default would rebuild the
# exact failure the file was created to end.
THRESHOLDS_FILE = ROOT / "governance" / "WP8_THRESHOLDS.json"
# WP4 codebook, locked 2026-10-16 (v1.0, DEV-033); current v1.1 (DEV-045), 15 codes.
CODEBOOK_FILE = ROOT / "BaoCao" / "VanHoang" / "du_lieu" / "WP4_CODEBOOK_v1.1.csv"

# Clause -> the flat name the report uses. The clause ids are the ones of
# go/no-go section 2, so a renamed or dropped clause in the JSON stops the run
# instead of silently losing a threshold.
_CLAUSE_KEYS = {
    "G3_guideline_taxonomy": ("G3", "G3a"),
    "G3_kappa_3char": ("G3", "G3b"),
    "G6_insufficient": ("G6", "G6a"),
    "G6_insufficient_ci": ("G6", "G6b"),
    "G4_multi_support": ("G4", "G4a"),
    "G4_multi_support_ci": ("G4", "G4b"),
    "G5_js_median": ("G5", "G5a"),
    "G5_spearman": ("G5", "G5b"),
    "G1_substantive_disagreement": ("G1", "G1a"),
    "G1_class_label_retest": ("G1", "G1b"),
    "G1_js_median": ("G1", "G1c"),
}

# The four clauses read by the confidence interval alone (DEV-014). They are not
# proportions on n = 100, so the 8-point margin of go/no-go section 1 does not
# apply to them; read_ci_only carries that rule.
CI_ONLY_CLAUSES = ("G3b", "G5a", "G5b", "G1c")
_CI_OPS = ("below", "at_most", "above")


class ThresholdsError(RuntimeError):
    """governance/WP8_THRESHOLDS.json is absent, unreadable, or does not say what
    the analysis needs. The run stops; no threshold is ever assumed."""


def _clause_node(raw: dict[str, Any], row: str, clause: str, problems: list[str],
                 needs: str = "value") -> dict[str, Any] | None:
    """One clause of the locked table, or a recorded problem and None."""
    node = raw.get("rows", {}).get(row, {}).get("clauses", {}).get(clause)
    if not isinstance(node, dict) or needs not in node:
        problems.append(f"thieu rows.{row}.clauses.{clause}.{needs}")
        return None
    return node


def load_codebook(path: Path = CODEBOOK_FILE) -> frozenset[str]:
    """The current_code column of the locked WP4 codebook (DEV-056 c)."""
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return frozenset(row["current_code"].strip() for row in csv.DictReader(handle))


def load_thresholds(path: Path = THRESHOLDS_FILE) -> dict[str, Any]:
    """Read the locked thresholds (DEV-015). Every problem stops the analysis.

    The check is deliberately wider than 'the keys exist'. The reading order, the
    G2 count and the G2 mismatch group are part of the decision rule too, and
    they used to sit in this file as constants; now they are read and any
    disagreement with what the code expects is an error, not a shrug.
    """
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ThresholdsError(
            f"khong doc duoc nguong: {path} khong ton tai.\n"
            "Day la NGUON DUY NHAT cua moi nguong go/no-go (DEV-015). Phan tich DUNG -"
            " khong co gia tri mac dinh nao duoc dung thay."
        ) from None
    except (OSError, json.JSONDecodeError) as exc:
        raise ThresholdsError(f"khong doc duoc nguong: {path} hong ({exc}).") from None

    problems: list[str] = []
    out: dict[str, Any] = {}
    for name, (row, clause) in _CLAUSE_KEYS.items():
        node = _clause_node(raw, row, clause, problems)
        if node is None:
            continue
        value = node["value"]
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            problems.append(f"rows.{row}.clauses.{clause}.value khong phai so: {value!r}")
            continue
        out[name] = float(value)

    rule = raw.get("reading_rule", {})
    margin = rule.get("proportion_rule", {}).get("grey_margin")
    if not isinstance(margin, (int, float)) or isinstance(margin, bool):
        problems.append("thieu reading_rule.proportion_rule.grey_margin (bien 8 diem cua muc 1)")
    else:
        out["margin"] = float(margin)

    if rule.get("proportion_rule", {}).get("ci_by_clause", {}).get("G1b") != "bootstrap_theo_ca_95":
        problems.append("reading_rule.proportion_rule.ci_by_clause.G1b phai la "
                        "'bootstrap_theo_ca_95' (DEV-055)")

    ci_only = rule.get("ci_only_rule", {})
    if sorted(ci_only.get("applies_to", [])) != sorted(CI_ONLY_CLAUSES):
        problems.append(
            "reading_rule.ci_only_rule.applies_to phai dung bon ve "
            f"{sorted(CI_ONLY_CLAUSES)} (DEV-014), dang la {ci_only.get('applies_to')!r}"
        )
    if ci_only.get("grey_margin") is not None:
        problems.append("ci_only_rule.grey_margin phai la null - DEV-014 cam ap bien 8 diem")
    ops: dict[str, str] = {}
    for clause in CI_ONLY_CLAUSES:
        row = clause[:2]
        node = _clause_node(raw, row, clause, problems, needs="op")
        op = (node or {}).get("op")
        if op not in _CI_OPS:
            problems.append(f"rows.{row}.clauses.{clause}.op khong doc duoc theo CI: {op!r}")
        else:
            ops[clause] = op
    out["ci_only_ops"] = ops

    order = raw.get("reading_order")
    if order != list(DECISION_ORDER):
        problems.append(
            f"reading_order trong tep la {order!r}, khac thu tu doc cua script "
            f"{list(DECISION_ORDER)!r} - thu tu la mot phan cua luat, khong tu sua"
        )

    g2a = _clause_node(raw, "G2", "G2a", problems) or {}
    if not isinstance(g2a.get("value"), int) or not isinstance(g2a.get("of_cells"), int):
        problems.append("thieu rows.G2.clauses.G2a.value / of_cells (dem o co loi)")
    else:
        out["G2_min_beneficial"] = g2a["value"]
        out["G2_cells"] = g2a["of_cells"]
    g2b = _clause_node(raw, "G2", "G2b", problems, needs="mismatch_group") or {}
    group = g2b.get("mismatch_group")
    if not isinstance(group, list) or not group:
        problems.append("thieu rows.G2.clauses.G2b.mismatch_group (nhom mismatch dinh truoc)")
    else:
        out["G2_mismatch_group"] = tuple(group)

    cut = raw.get("descriptive_only", {}).get("js_p90_cut")
    if not isinstance(cut, (int, float)) or isinstance(cut, bool):
        problems.append("thieu descriptive_only.js_p90_cut (nguong mo ta cua M11, DEV-010)")
    else:
        out["js_p90_cut"] = float(cut)

    if problems:
        raise ThresholdsError(
            f"{path} khong dung cau truc, {len(problems)} van de:\n"
            + "\n".join(f"  - {p}" for p in problems)
            + "\nPhan tich DUNG - khong doan nguong nao."
        )
    return out


CLASS_ABSENT = "absent"
SCHEMA_CLASSES = ("supported", "conditional", "contradicted")
# The debrief vocabulary of workbook v1.2 (BaoCao/VanHoang/du_lieu/
# 20260921_WP5_WORKBOOK_v1.2/gia_tri_hop_le.json). Pilot schema v0.1 had called
# the third label "genuine_clinical"; the workbook wins where the two differ (SAP
# v1.0 section 8 row 4). Until 2026-09-26 M09 counted the old label and nothing
# checked the column, so real data would have given M09 = 0 without a word.
DEBRIEF_CAUSES = ("guideline_error", "taxonomy_error", "substantive_clinical_disagreement")
SUBSTANTIVE_CAUSE = "substantive_clinical_disagreement"
OOC_DENOMINATORS = ("all_cases", "in_codebook")

class SchemaError(ValueError):
    """The pilot data breaks the schema. The analysis stops; it never skips rows."""

    def __init__(self, problems: Sequence[str]):
        self.problems = list(problems)
        super().__init__(
            f"{len(self.problems)} vi pham schema:\n"
            + "\n".join(f"  - {p}" for p in self.problems)
        )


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


def verdict(k: int, n: int, threshold: float, margin: float,
            ci: tuple[float, float] | None = None) -> str:
    """M12, the generic reading rule of go/no-go section 1.

    The margin is the grey margin of that section (8 points), passed in from
    governance/WP8_THRESHOLDS.json; this function holds no number of its own.
    The interval is Wilson unless the caller passes another one (G1b: the case
    bootstrap, DEV-055).

    An empty denominator is not a verdict of any kind; say so rather than
    returning something a reader could mistake for a measurement.
    """
    if n <= 0:
        return "khong_xac_dinh"
    lo, hi = ci or wilson(k, n)
    if k / n >= threshold and lo >= threshold - margin:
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

    The support is summed in sorted order. Iterating the set itself made the
    float sum depend on PYTHONHASHSEED, so the same data gave JSD values that
    differed in the last bits from one process to the next -- the class of
    problem behind F-01 and DEV-012 (found 2026-09-15).
    """
    support = set(p) | set(q)
    if not support:
        return float("nan")
    total = 0.0
    for code in sorted(support):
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


def quantile(values: Sequence[float], q: float) -> float:
    """Linear interpolation between the two neighbouring order statistics.

    The rule SAP 5.11 fixes for the p90 point estimate; reused for the bootstrap
    percentiles so the report has one quantile definition throughout.
    """
    if not values:
        return float("nan")
    srt = sorted(values)
    pos = q * (len(srt) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(srt) - 1)
    return srt[lo] + (srt[hi] - srt[lo]) * (pos - lo)


def bootstrap_ci(
    units: Sequence[Any],
    statistic: Callable[[Sequence[Any]], float],
    resamples: int,
    seed: int,
) -> tuple[float, float, int]:
    """Percentile bootstrap resampling whole CASES, 2.5%-97.5%. SAP 5.3, 5.7, 5.10.

    Returns (lo, hi, n_undefined). A resample on which the statistic is undefined
    (NaN -- every resampled case in one category, say) is dropped and COUNTED, so
    the report says how many there were instead of hiding them.
    """
    if not units:
        return float("nan"), float("nan"), 0
    rng = random.Random(seed)
    n = len(units)
    values: list[float] = []
    undefined = 0
    for _ in range(resamples):
        value = statistic([units[rng.randrange(n)] for _ in range(n)])
        if value == value:
            values.append(value)
        else:
            undefined += 1
    return quantile(values, 0.025), quantile(values, 0.975), undefined


# --- loading ------------------------------------------------------------------


def _read(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _as_bool(text: str) -> bool:
    return str(text).strip().lower() in ("true", "1", "yes")


def _codes(text: str) -> list[str]:
    return [c for c in str(text).split(";") if c]


# QD4 (decision minutes v1.5), DEV-023: the marker make_fake_pilot.py writes into
# every folder it generates. Its presence is the only thing that makes a folder
# synthetic. A real workbook export never carries it, so a folder without it is
# read as real, and a round 2 without the M13 list then stops the run.
FAKE_MARKER = "DU_LIEU_GIA.txt"


def load_pilot(data_dir: Path, adjudication_present: bool = True) -> dict[str, Any]:
    tables = {
        "annotations": _read(data_dir / "annotations.csv"),
        "plausibility": _read(data_dir / "plausibility.csv"),
        "debrief": _read(data_dir / "debrief.csv"),
    }
    path = data_dir / "adjudication.csv"
    if adjudication_present and not path.exists():
        # Schema v0.2 section 4: mandatory since VH-4 (guidance line 347). Falling
        # back to the majority branch here would change M03, M05 and M09 without
        # anyone having decided it.
        raise SchemaError([f"thieu {path.name} trong khi adjudication_present = true (schema v0.2 muc 4)"])
    tables["adjudication"] = _read(path) if adjudication_present else []
    tables["du_lieu_gia"] = (data_dir / FAKE_MARKER).exists()
    return tables


def check_retest_list(annotations: Sequence[dict[str, str]], record: dict[str, Any],
                      config: dict[str, Any]) -> list[str]:
    """M13, closing step: round 2 holds exactly the list the rule generated.

    select_retest.py writes the list once, after round 1, from a rule locked
    before it. That only protects anything if someone checks afterwards that
    the cases actually re-annotated are those cases -- by that annotator, no
    more, no fewer. Every mismatch is reported; none is fixed up.
    """
    problems: list[str] = []
    cases = [str(c) for c in record.get("cases", [])]
    digest = hashlib.sha256("\n".join(cases).encode("utf-8")).hexdigest()
    if digest != record.get("cases_sha256"):
        problems.append("danh sach test-retest: cases_sha256 khong khop voi chinh danh sach "
                        "(tep da bi sua sau khi sinh)")
    primary = config.get("retest_primary_annotator")
    if record.get("primary_annotator") != primary:
        problems.append(f"danh sach sinh cho bac si {record.get('primary_annotator')!r}, "
                        f"cau hinh ghi {primary!r}")
    second = [r for r in annotations if int(r["round"]) == 2]
    others = sorted({r["annotator_id"] for r in second} - {primary})
    if others:
        problems.append(f"vong 2 co phieu cua bac si khong phai bac si chinh: {', '.join(others)}")
    done = {r["case_id"] for r in second if r["annotator_id"] == primary}
    extra, missing = sorted(done - set(cases)), sorted(set(cases) - done)
    if extra:
        problems.append(f"{len(extra)} ca gan lai NGOAI danh sach M13: {', '.join(extra)}")
    if missing:
        problems.append(f"{len(missing)} ca trong danh sach M13 CHUA gan lai: {', '.join(missing)}")
    return problems


def _parse_date(text: Any) -> date | None:
    try:
        return date.fromisoformat(str(text).strip()[:10])
    except ValueError:
        return None


def validate(tables: dict[str, Any], config: dict[str, Any]) -> list[str]:
    """Every schema violation in the pilot tables, so they can all be fixed in one pass.

    Schema v0.1 sections 2-3 and v0.3. The three the team lead asked for on
    2026-09-11 are marked [BT]:

      annotations   (case, annotator, round) unique · round in {1, 2} · ISO date
                    [BT] round 2 at least retest_min_days after round 1 (DEV-011)
      plausibility  (case, annotator, round, code) unique · class in the enum ·
                    points an integer in 0..100
                    [BT] conditional and contradicted carry 0 points (guidance l.293)
                    [BT] the supported points of one annotation sum to 100
                    an INSUFFICIENT annotation carries no supported code (guidance 9.3)
      VH-5          the out_of_codebook columns exist exactly when the flag is on
      VH-6 (a)      a primary code lies inside the supported set of its own
                    ballot, or is empty (Van Hoang, 2026-09-21; guidance 9.3). An
                    empty primary code on a ballot that is not INSUFFICIENT is
                    legal: it is counted and printed, outside kappa
      debrief       one row per case · cause (and cause_secondary when filled)
                    in the workbook v1.2 vocabulary

      codebook      every plausibility code and primary code is a current_code of
                    the locked WP4 codebook v1.1 (DEV-056 c)
    """
    problems: list[str] = []
    codebook = load_codebook()
    try:
        ooc_on = _ooc_denominator(config) is not None
    except ValueError as exc:
        problems.append(f"cau hinh: {exc}")
        ooc_on = True
    min_days = config.get("retest_min_days")
    if not isinstance(min_days, int):
        problems.append("cau hinh: thieu retest_min_days (DEV-011 chot 14)")
    if config.get("js_p90_role", "descriptive") != "descriptive":
        problems.append("cau hinh: js_p90_role phai la 'descriptive' - DEV-010 da go p90 khoi G1")

    for table, column in (("annotations", "out_of_codebook"),
                          ("adjudication", "out_of_codebook_final")):
        rows = tables.get(table) or []
        if not rows:
            continue
        if ooc_on and column not in rows[0]:
            problems.append(f"{table}.csv: out_of_codebook_flag bat nhung thieu cot {column}")
        if not ooc_on and column in rows[0]:
            problems.append(f"{table}.csv: co cot {column} nhung out_of_codebook_flag = false "
                            "(VH-5 chua chot) - cot nay se bi bo qua lang le")

    seen: set[tuple[str, str, int]] = set()
    insufficient: set[tuple[str, str, int]] = set()
    dated: dict[tuple[str, str, int], date | None] = {}
    for i, row in enumerate(tables["annotations"], start=1):
        where = f"annotations.csv ban ghi {i}"
        rnd = str(row.get("round", "")).strip()
        if rnd not in ("1", "2"):
            problems.append(f"{where}: round = {rnd!r}, phai la 1 hoac 2")
            continue
        key = (row["case_id"], row["annotator_id"], int(rnd))
        if key in seen:
            problems.append(f"{where}: trung khoa (case, annotator, round) = {key}")
        seen.add(key)
        if _as_bool(row["insufficient"]):
            insufficient.add(key)
        dated[key] = _parse_date(row.get("annotated_at", ""))
        if dated[key] is None:
            problems.append(f"{where}: annotated_at = {row.get('annotated_at')!r} khong phai ngay ISO")

    if isinstance(min_days, int):
        for (case, annotator, rnd), second in sorted(dated.items()):
            if rnd != 2:
                continue
            if (case, annotator, 1) not in dated:
                problems.append(f"annotations.csv: {case}/{annotator} co vong 2 ma khong co vong 1")
                continue
            first = dated[(case, annotator, 1)]
            if first is not None and second is not None and (second - first).days < min_days:
                problems.append(f"annotations.csv: {case}/{annotator} gan lai sau "
                                f"{(second - first).days} ngay < {min_days} (DEV-011)")

    pseen: set[tuple[str, str, int, str]] = set()
    supported: dict[tuple[str, str, int], int] = defaultdict(int)
    supported_codes: dict[tuple[str, str, int], set[str]] = defaultdict(set)
    for i, row in enumerate(tables["plausibility"], start=1):
        where = f"plausibility.csv ban ghi {i}"
        rnd = str(row.get("round", "")).strip()
        if rnd not in ("1", "2"):
            problems.append(f"{where}: round = {rnd!r}, phai la 1 hoac 2")
            continue
        key = (row["case_id"], row["annotator_id"], int(rnd))
        if key + (row["code"],) in pseen:
            problems.append(f"{where}: trung khoa (case, annotator, round, code) = {key + (row['code'],)}")
        pseen.add(key + (row["code"],))
        if row["code"] not in codebook:
            problems.append(f"{where}: ma {row['code']!r} khong co trong so ma WP4 v1.1 (codebook, DEV-056)")
        klass = row.get("class", "")
        if klass not in SCHEMA_CLASSES:
            problems.append(f"{where}: class = {klass!r}, phai thuoc {SCHEMA_CLASSES}")
            continue
        try:
            points = int(str(row.get("points", "")).strip())
        except ValueError:
            problems.append(f"{where}: points = {row.get('points')!r} khong phai so nguyen")
            continue
        if not 0 <= points <= 100:
            problems.append(f"{where}: points = {points} nam ngoai 0..100")
            continue
        if klass != "supported" and points != 0:
            problems.append(f"{where}: ma {klass} co {points} diem, phai la 0 (huong dan 31/07 dong 293)")
        if klass == "supported":
            supported[key] += points
            supported_codes[key].add(row["code"])

    for key, total in sorted(supported.items()):
        if key in insufficient:
            problems.append(f"plausibility.csv: {key} la INSUFFICIENT nhung co ma supported (huong dan 9.3)")
        elif total != 100:
            problems.append(f"plausibility.csv: {key} tong diem supported = {total}, phai la 100")

    for i, row in enumerate(tables["annotations"], start=1):
        rnd = str(row.get("round", "")).strip()
        primary = (row.get("primary_code") or "").strip()
        if rnd not in ("1", "2") or not primary:
            continue
        key = (row["case_id"], row["annotator_id"], int(rnd))
        if primary not in codebook:
            problems.append(f"annotations.csv ban ghi {i}: primary_code = {primary!r} khong co trong "
                            "so ma WP4 v1.1 (codebook, DEV-056)")
        if primary not in supported_codes.get(key, set()):
            problems.append(f"annotations.csv ban ghi {i}: primary_code = {primary!r} khong nam trong "
                            f"tap supported cua chinh phieu {key} (huong dan 9.3, VH-6 phuong an a)")

    dseen: set[str] = set()
    for i, row in enumerate(tables.get("debrief") or [], start=1):
        where = f"debrief.csv ban ghi {i}"
        if row["case_id"] in dseen:
            problems.append(f"{where}: trung case_id {row['case_id']!r} - moi ca mot dong (VH-3)")
        dseen.add(row["case_id"])
        if row.get("cause") not in DEBRIEF_CAUSES:
            problems.append(f"{where}: cause = {row.get('cause')!r}, phai thuoc {DEBRIEF_CAUSES} "
                            "(workbook v1.2)")
        secondary = (row.get("cause_secondary") or "").strip()
        if secondary and secondary not in DEBRIEF_CAUSES:
            problems.append(f"{where}: cause_secondary = {secondary!r}, phai rong hoac thuoc {DEBRIEF_CAUSES}")
    return problems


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


def kappa_units(
    annotations: Sequence[dict[str, str]], level: str, config: dict[str, Any]
) -> list[list[str]]:
    """M02 units: per case, the round-1 primary codes truncated to `level`.

    VH-5 branch (off until decided): an OUT_OF_CODEBOOK vote is a category of its
    own, exactly like INSUFFICIENT under Q3, and it wins if both flags are set --
    the flag exists precisely so that such a case is not read as INSUFFICIENT.
    """
    per_case: dict[str, list[str]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) != 1:
            continue
        label, flagged = _vote(row, level, config)
        if flagged and config.get("insufficient_in_kappa") == "excluded":
            continue
        if label:
            per_case[row["case_id"]].append(label)
    return list(per_case.values())


def _vote(row: dict[str, str], level: str, config: dict[str, Any]) -> tuple[str | None, bool]:
    """(label, flagged) of one annotation row: the primary code cut to `level`, or
    the flag that replaces it. OUT_OF_CODEBOOK wins over INSUFFICIENT (VH-5)."""
    if config.get("out_of_codebook_flag") and _as_bool(row["out_of_codebook"]):
        return "OUT_OF_CODEBOOK", True
    if _as_bool(row["insufficient"]):
        return "INSUFFICIENT_INFORMATION", True
    return _truncate(row["primary_code"] or None, level), False


def kappa_of(units: Sequence[Sequence[str]], config: dict[str, Any]) -> float:
    if config.get("kappa_coefficient") == "krippendorff":
        return krippendorff_alpha(units)
    return fleiss_kappa(units)


def m02_kappa(
    annotations: Sequence[dict[str, str]], level: str, config: dict[str, Any]
) -> float:
    """M02. Unit is (case, annotator) -> the primary code truncated to `level`."""
    return kappa_of(kappa_units(annotations, level, config), config)


def _majority(flags: Sequence[bool]) -> bool:
    return sum(flags) * 2 > len(flags)


def _ooc_denominator(config: dict[str, Any]) -> str | None:
    """VH-5. None means the protocol has no OUT_OF_CODEBOOK flag (current state).

    A flag switched on without a decided denominator is refused, not defaulted:
    the denominator moves G6, G4 and G1 (du_lieu/20260911_WP8_VH5_MAU_SO_OUTPUT_v0.1.txt),
    so it has to be somebody's decision.
    """
    if not config.get("out_of_codebook_flag"):
        return None
    denominator = config.get("out_of_codebook_denominator")
    if denominator not in OOC_DENOMINATORS:
        raise ValueError(
            f"out_of_codebook_flag = true nhung out_of_codebook_denominator = {denominator!r}"
            f" chua chot (phai la mot trong {OOC_DENOMINATORS})"
        )
    return denominator


def case_status(
    adjudication: Sequence[dict[str, str]],
    annotations: Sequence[dict[str, str]],
    config: dict[str, Any],
) -> dict[str, tuple[bool, bool]]:
    """case -> (insufficient, out_of_codebook), adjudicated or else round-1 majority (A8)."""
    ooc_on = _ooc_denominator(config) is not None
    if adjudication:
        return {
            r["case_id"]: (_as_bool(r["insufficient_final"]),
                           ooc_on and _as_bool(r["out_of_codebook_final"]))
            for r in adjudication
        }
    votes: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) == 1:
            votes[row["case_id"]].append(
                (_as_bool(row["insufficient"]), ooc_on and _as_bool(row["out_of_codebook"]))
            )
    return {
        case: (_majority([a for a, _ in v]), _majority([b for _, b in v]))
        for case, v in votes.items()
    }


def m03_insufficient(
    adjudication: Sequence[dict[str, str]],
    annotations: Sequence[dict[str, str]],
    config: dict[str, Any] | None = None,
) -> tuple[int, int]:
    """M03. Post-adjudication status (A1), falling back to majority if absent.

    VH-5 branch, off until the flag is decided: a case judged out of the codebook
    never counts as INSUFFICIENT -- lumping the two can move P(G6) from about 1%
    to about 67%. Whether it stays in the denominator is out_of_codebook_denominator.
    """
    config = config or {}
    status = case_status(adjudication, annotations, config)
    hits = sum(1 for insufficient, ooc in status.values() if insufficient and not ooc)
    n = len(status)
    if _ooc_denominator(config) == "in_codebook":
        n -= sum(1 for _, ooc in status.values() if ooc)
    return hits, n


def _final_sets(
    adjudication: Sequence[dict[str, str]],
    plausibility: Sequence[dict[str, str]],
    annotations: Sequence[dict[str, str]] = (),
) -> dict[str, set[str]]:
    """A_sup per case: post-adjudication, or the union across annotators if not.

    In the union branch every round-1 case starts with an empty set. Building it
    from supported rows alone -- as v1.0 did -- silently dropped the cases with no
    supported code from the N_ca of M05 and M09, pushing both upwards.
    """
    if adjudication:
        return {r["case_id"]: set(_codes(r["A_sup_final"])) for r in adjudication}
    out: dict[str, set[str]] = {r["case_id"]: set() for r in annotations if int(r["round"]) == 1}
    for row in plausibility:
        if int(row["round"]) == 1 and row["class"] == "supported":
            out.setdefault(row["case_id"], set()).add(row["code"])
    return out


def m05_multi_support(a_sup: dict[str, set[str]]) -> tuple[int, int]:
    """M05."""
    return sum(1 for codes in a_sup.values() if len(codes) > 1), len(a_sup)


def m09_substantive(
    a_sup: dict[str, set[str]], debrief: Sequence[dict[str, str]]
) -> tuple[int, int]:
    """M09. Dual condition, and the denominator is N_ca -- not N_bd like M01."""
    genuine = {r["case_id"] for r in debrief if r["cause"] == SUBSTANTIVE_CAUSE}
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

    Wired to a command in experiments/select_retest.py, which also writes the
    list with SHA-256 hashes so anyone can re-run it and get the same list.
    """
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


def spearman_units(plausibility: Sequence[dict[str, str]]) -> list[list[tuple[float, float]]]:
    """M07 pairs (round 1, round 2) over the union of codes, grouped by retested case."""
    q = _q_sup(plausibility)
    units: list[list[tuple[float, float]]] = []
    for case, ann in sorted({(c, a) for (c, a, r) in q if r == 2}):
        first, second = q.get((case, ann, 1)), q.get((case, ann, 2))
        if first is None or second is None:
            continue
        units.append([(first.get(code, 0.0), second.get(code, 0.0))
                      for code in sorted(set(first) | set(second))])
    return units


def pooled_spearman(units: Sequence[Sequence[tuple[float, float]]]) -> float:
    pairs = [pair for unit in units for pair in unit]
    return spearman([x for x, _ in pairs], [y for _, y in pairs])


def m07_spearman(plausibility: Sequence[dict[str, str]]) -> float:
    """M07: ONE pooled coefficient over (case, annotator, code in the union).

    Never a per-case coefficient averaged afterwards: those vectors are 2-6 long,
    sometimes 1, and the mean of meaningless numbers is not meaningful.
    """
    return pooled_spearman(spearman_units(plausibility))


def m10_units(plausibility: Sequence[dict[str, str]]) -> list[tuple[int, int]]:
    """(agreeing codes, codes in the union) per retested case, for M10 and its bootstrap."""
    labels: dict[tuple[str, str, int], dict[str, str]] = defaultdict(dict)
    for row in plausibility:
        key = (row["case_id"], row["annotator_id"], int(row["round"]))
        labels[key][row["code"]] = row["class"]
    units: list[tuple[int, int]] = []
    for case, ann in sorted({(c, a) for (c, a, r) in labels if r == 2}):
        first = labels.get((case, ann, 1), {})
        second = labels.get((case, ann, 2), {})
        union = set(first) | set(second)
        agree = sum(1 for code in union
                    if first.get(code, CLASS_ABSENT) == second.get(code, CLASS_ABSENT))
        units.append((agree, len(union)))
    return units


def m10_class_label_retest(plausibility: Sequence[dict[str, str]]) -> tuple[int, int]:
    """M10. Unit is the UNION of codes touched by either round -- see SAP 5.10.

    Using the whole codebook instead would score 0.867 for an annotator who
    switched to an entirely different code, because the codes nobody used
    'agree' on being absent. That passes the 0.80 threshold.
    """
    units = m10_units(plausibility)
    return sum(a for a, _ in units), sum(t for _, t in units)


# --- descriptive only (SAP section 7) -----------------------------------------
# None of these is read against a threshold. They are here because SAP 7 lists
# them: a plan that names a number the script never prints is a plan nobody keeps.


def raw_agreement(units: Sequence[Sequence[str]]) -> float:
    """Raw agreement on the primary code (SAP 7): the observed agreement P_o.

    Mean over cases of the share of annotator pairs that agree, on exactly the
    units of M02 -- so it is the P_o inside Fleiss' kappa at the same level, and
    kappa = (P_o - P_e) / (1 - P_e) can be checked by hand from the two numbers.
    Cases with fewer than two votes carry no pair and are left out, as in M02.
    """
    terms = []
    for unit in units:
        m = len(unit)
        if m < 2:
            continue
        per: dict[str, int] = defaultdict(int)
        for c in unit:
            per[c] += 1
        terms.append((sum(v * v for v in per.values()) - m) / (m * (m - 1)))
    return sum(terms) / len(terms) if terms else float("nan")


def retest_primary_code(
    annotations: Sequence[dict[str, str]], level: str, config: dict[str, Any]
) -> tuple[int, int]:
    """Test-retest on the primary code (SAP 7): same annotator, round 1 vs round 2.

    A flag is a label like any other, so INSUFFICIENT in both rounds agrees and
    INSUFFICIENT in one round only does not. A pair counts only when both rounds
    exist; a vote with neither a code nor a flag (VH-6) is left out.
    """
    votes: dict[tuple[str, str, int], str | None] = {}
    for row in annotations:
        votes[(row["case_id"], row["annotator_id"], int(row["round"]))] = _vote(row, level, config)[0]
    agree = total = 0
    for (case, ann, rnd), second in sorted(votes.items()):
        if rnd != 2:
            continue
        first = votes.get((case, ann, 1))
        if first is None or second is None:
            continue
        total += 1
        agree += first == second
    return agree, total


def retest_jaccard(plausibility: Sequence[dict[str, str]]) -> tuple[float, int, int]:
    """Mean Jaccard |A1 & A2| / |A1 | A2| of the supported set between rounds (SAP 7).

    A_t is the set of codes the annotator marked supported in round t. A pair with
    no supported code in either round has no Jaccard at all; it is counted apart
    rather than scored 0 or 1. Returns (mean, pairs used, pairs undefined).
    """
    sets: dict[tuple[str, str, int], set[str]] = defaultdict(set)
    rounds: set[tuple[str, str, int]] = set()
    for row in plausibility:
        key = (row["case_id"], row["annotator_id"], int(row["round"]))
        rounds.add(key)
        if row["class"] == "supported":
            sets[key].add(row["code"])
    values: list[float] = []
    undefined = 0
    for case, ann, rnd in sorted(rounds):
        if rnd != 2 or (case, ann, 1) not in rounds:
            continue
        first, second = sets[(case, ann, 1)], sets[(case, ann, 2)]
        union = first | second
        if not union:
            undefined += 1
            continue
        values.append(len(first & second) / len(union))
    mean = sum(values) / len(values) if values else float("nan")
    return mean, len(values), undefined


def q_vote_entropy(
    annotations: Sequence[dict[str, str]], config: dict[str, Any]
) -> tuple[list[float], int]:
    """Entropy (log2) of q_vote per case, round 1 (SAP 7). Definition approved in
    the decision minutes v1.5, QD8 (2026-09-29).

    q_vote(i)(c) = |{r : y(i,r) = c}| / R_i over the round-1 ballots of case i,
    y(i,r) being the primary code at full code level. A flag is a label of its
    own -- INSUFFICIENT, and OUT_OF_CODEBOOK while that flag is on -- whatever
    insufficient_in_kappa says: that key picks a kappa variant (Q3), it does not
    decide what a vote is, which is why kappa_units is not reused here. A ballot
    with no primary code (VH-6) is not counted, so R_i is the number of labelled
    round-1 ballots of case i. A case with none has no q_vote at all; it is
    counted apart rather than scored 0, which would read as full agreement.

    Cases are taken in case_id order and each distribution in code order, so no
    float sum depends on PYTHONHASHSEED (DEV-012). Returns (entropies, cases with
    no labelled round-1 ballot).
    """
    cases: set[str] = set()
    labels: dict[str, list[str]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) != 1:
            continue
        cases.add(row["case_id"])
        label, _flagged = _vote(row, "full", config)
        if label:
            labels[row["case_id"]].append(label)
    entropies: list[float] = []
    no_ballot = 0
    for case in sorted(cases):
        votes = labels.get(case)
        if not votes:
            no_ballot += 1
            continue
        counts = _count(votes)
        entropies.append(_entropy2({c: counts[c] / len(votes) for c in sorted(counts)}))
    return entropies, no_ballot


def _pooled_rate(units: Sequence[tuple[int, int]]) -> float:
    total = sum(t for _, t in units)
    return sum(a for a, _ in units) / total if total else float("nan")


def read_g2(path: Path = DECISION_TABLE,
            thresholds: dict[str, Any] | None = None) -> dict[str, Any]:
    """G2, read -- not recomputed -- from the confirmatory decision table (SAP 5.8).

    The per-cell verdict hncs_vs_flat was produced by decision_report._cell_decision
    on 200 paired datasets per cell. G2 is a count over the whole pre-specified
    grid, not a sample proportion, so it has no confidence interval of its own.

    The count 2/12 and the pre-specified mismatch group (docs/DECISION_WP3.md
    line 14) are thresholds like any other, so they are read from the locked file.
    """
    t = load_thresholds() if thresholds is None else thresholds
    rows = _read(path)
    helped = [f"{r['hierarchy']}/{r['scenario']}" for r in rows if r["hncs_vs_flat"] == "beneficial"]
    mismatch_helped = [c for c in helped if c.split("/")[1] in t["G2_mismatch_group"]]
    return {
        "path": path,
        "beneficial": len(helped),
        "cells": len(rows),
        "helped": helped,
        "observation": len(helped) < t["G2_min_beneficial"] or not mismatch_helped,
    }


# --- reporting ----------------------------------------------------------------

CI_ONLY = "CI 95% (DEV-014)"
DECISION_ORDER = ("G3", "G6", "G4", "G5", "G2", "G1")
ACTIONS = {
    "G3": "SUA PROTOCOL", "G6": "THEM TANG defer", "G4": "THU HEP",
    "G5": "HA q_sup", "G2": "GO voi Flat dual-risk", "G1": "GO",
}
# Recorded, and the reading goes on: G6 'khong chan G1' (go/no-go section 2), G5
# keeps A_sup usable 'neu G1 dat'. Any other row that matches ends the reading.
CUMULATIVE = ("G6", "G5")


def _fmt_rate(k: int, n: int) -> str:
    if n <= 0:
        return "  n/a (mau so = 0)"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k/n:.3f}  CI95 [{lo:.3f}, {hi:.3f}]"


def _num(x: float) -> str:
    return f"{x:.4f}" if x == x else "n/a"


def _ci(lo: float, hi: float) -> str:
    return f"[{lo:.3f}, {hi:.3f}]" if lo == lo else "-"


def _rate(k: int, n: int) -> tuple[str, str]:
    if n <= 0:
        return "n/a (mau so = 0)", "-"
    return f"{k}/{n} = {k / n:.3f}", _ci(*wilson(k, n))


def _m12(k: int, n: int, threshold: float, margin: float,
         ci: tuple[float, float] | None = None) -> str:
    """M12 for an 'at least threshold' observation, in the vocabulary of the tree."""
    v = verdict(k, n, threshold, margin, ci)
    return {"dat": "khop", "khong_dat_ro": "khong_khop"}.get(v, v)


def _holds(value: bool | None) -> str:
    if value is None:
        return "khong_xac_dinh"
    return "khop" if value else "khong_khop"


def read_ci_only(lo: float, hi: float, op: str, threshold: float) -> str:
    """The reading rule of go/no-go section 1.1, locked by DEV-014 (2026-09-16).

    The clause matches only when the WHOLE 95% interval lies on the matching
    side, fails clearly only when the whole interval lies on the other side, and
    is grey in between -- grey being resolved by section 4 (more cases, or the
    more conservative call), never by moving the threshold.

    The 8-point margin of section 1 is deliberately not applied: it is calibrated
    for a proportion read on n = 100, and kappa and Spearman are not proportions
    while the two JSD clauses are read on N_tr = 20.
    """
    if lo != lo or hi != hi:
        return "khong_xac_dinh"
    if op == "below":
        match, clear_fail = hi < threshold, lo >= threshold
    elif op == "at_most":
        match, clear_fail = hi <= threshold, lo > threshold
    elif op == "above":
        match, clear_fail = lo > threshold, hi <= threshold
    else:
        raise ThresholdsError(f"khong doc duoc ve theo CI voi op {op!r}")
    if match:
        return "khop"
    return "khong_khop" if clear_fail else "vung_xam"


def _clause(cid: str, label: str, estimate: str, ci: str, method: str,
            threshold: str, reading: str, rule: str) -> dict[str, str]:
    return {"id": cid, "label": label, "estimate": estimate, "ci": ci, "method": method,
            "threshold": threshold, "reading": reading, "rule": rule}


def go_nogo(res: dict[str, Any], g2: dict[str, Any],
            thresholds: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """The six rows of go/no-go section 2, every clause with its estimate and CI.

    A clause is read with the rule the locked documents give it: M12 for an 'at
    least' rate, the own rules of G4 and G6, and -- for the four clauses of
    section 1.1 that are not proportions on n = 100 -- the CI-only rule of
    DEV-014. No clause is read on the point estimate any more.
    """
    t = load_thresholds() if thresholds is None else thresholds
    ops = t["ci_only_ops"]
    margin = t["margin"]
    # The two JSD clauses are read as tail shares: 'median > c' is exactly 'more
    # than half the cases lie above c', so the CI rule is applied to the share
    # against 0.5. The 0.5 is the identity, not a threshold.
    half = 0.5
    rows: list[dict[str, Any]] = []

    k, n = res["M01"]
    est, ci = _rate(k, n)
    kap = res["M02_three_char"]
    klo, khi, _ = res["M02_three_char_ci"]
    rows.append({"row": "G3", "combine": "any", "clauses": [
        _clause("G3a", "loi guideline/taxonomy tren N_bd", est, ci, "Wilson",
                f">= {t['G3_guideline_taxonomy']:.2f}",
                _m12(k, n, t["G3_guideline_taxonomy"], margin), "M12"),
        _clause("G3b", "kappa ma 3 ky tu (Fleiss)", _num(kap), _ci(klo, khi), "bootstrap theo ca",
                f"< {t['G3_kappa_3char']:.2f}",
                read_ci_only(klo, khi, ops["G3b"], t["G3_kappa_3char"]), CI_ONLY),
    ]})

    k, n = res["M03"]
    est, ci = _rate(k, n)
    fired = None if n == 0 else (k / n > t["G6_insufficient"]
                                 and wilson(k, n)[0] > t["G6_insufficient_ci"])
    rows.append({"row": "G6", "combine": "any", "clauses": [
        _clause("G6", "INSUFFICIENT sau phan xu", est, ci, "Wilson",
                f"> {t['G6_insufficient']:.2f} va can duoi > {t['G6_insufficient_ci']:.2f}",
                _holds(fired), "rieng G6"),
    ]})

    k, n = res["M05"]
    est, ci = _rate(k, n)
    fired = None if n == 0 else (k / n < t["G4_multi_support"]
                                 and wilson(k, n)[1] < t["G4_multi_support_ci"])
    rows.append({"row": "G4", "combine": "any", "clauses": [
        _clause("G4", "|A_sup| > 1", est, ci, "Wilson",
                f"< {t['G4_multi_support']:.2f} va can tren < {t['G4_multi_support_ci']:.2f}",
                _holds(fired), "rieng G4"),
    ]})

    k, n = res["M06_tail_g5"]
    est, ci = _rate(k, n)
    sp = res["M07"]
    slo, shi, _ = res["M07_ci"]
    jlo, jhi = wilson(k, n) if n else (float("nan"), float("nan"))
    rows.append({"row": "G5", "combine": "any", "clauses": [
        _clause("G5a", f"ty le JSD > {t['G5_js_median']:.2f} (trung vi > {t['G5_js_median']:.2f})",
                est, ci, "Wilson", "> 0.50 cua ty le",
                read_ci_only(jlo, jhi, ops["G5a"], half), CI_ONLY),
        _clause("G5b", "Spearman gop q_sup", _num(sp), _ci(slo, shi), "bootstrap theo ca",
                f"< {t['G5_spearman']:.2f}",
                read_ci_only(slo, shi, ops["G5b"], t["G5_spearman"]), CI_ONLY),
    ]})

    rows.append({"row": "G2", "combine": "any", "clauses": [
        _clause("G2", "o HNCS co loi / tong o", f"{g2['beneficial']}/{g2['cells']}",
                "khong ap dung", "dem tren ca luoi da dinh truoc, moi o da co MCSE",
                "< 2/12 hoac 0 o mismatch", _holds(g2["observation"]), "mo phong"),
    ]})

    k, n = res["M09"]
    est, ci = _rate(k, n)
    k10, n10 = res["M10"]
    est10, ci10 = _rate(k10, n10)
    blo, bhi, _ = res["M10_bootstrap_ci"]
    kt, nt = res["M06_tail_g1"]
    estt, cit = _rate(kt, nt)
    k90, n90 = res["M11_tail"]
    tlo, thi = wilson(kt, nt) if nt else (float("nan"), float("nan"))
    rows.append({"row": "G1", "combine": "all", "clauses": [
        _clause("G1a", "bat dong thuc chat tren N_ca", est, ci, "Wilson",
                f">= {t['G1_substantive_disagreement']:.2f}",
                _m12(k, n, t["G1_substantive_disagreement"], margin), "M12"),
        _clause("G1b", "agreement nhan lop (hop hai luot)", est10, _ci(blo, bhi),
                f"bootstrap theo ca (DEV-055); Wilson doi chieu {ci10}",
                f">= {t['G1_class_label_retest']:.2f}",
                _m12(k10, n10, t["G1_class_label_retest"], margin, (blo, bhi)), "M12"),
        _clause("G1c", f"ty le JSD > {t['G1_js_median']:.2f} (trung vi <= {t['G1_js_median']:.2f})",
                estt, cit, "Wilson", "<= 0.50 cua ty le",
                read_ci_only(tlo, thi, ops["G1c"], half), CI_ONLY),
        _clause("G1d", "JSD phan vi 90", _num(res["M11_p90"]), "khong co can tren huu han",
                f"thong ke thu tu; ty le JSD > {t['js_p90_cut']:.2f}: {_rate(k90, n90)[0]}",
                "-", "mo_ta",
                "mo ta (DEV-010)"),
    ]})
    return rows


def _row_status(row: dict[str, Any]) -> str:
    readings = [c["reading"] for c in row["clauses"] if c["reading"] != "mo_ta"]
    if row["combine"] == "all":
        if all(r == "khop" for r in readings):
            return "khop"
        return "khong_khop" if "khong_khop" in readings else "chua_xac_dinh"
    if "khop" in readings:
        return "khop"
    return "khong_khop" if all(r == "khong_khop" for r in readings) else "chua_xac_dinh"


def decision_path(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """SAP section 6: read top to bottom; the first matching row decides.

    G2 applies only to data that pass G1 ('Du lieu dat G1 nhung ...'), so its
    status is its simulation observation AND G1. A row that cannot be read --
    grey zone, empty denominator -- stops the automatic reading: go/no-go
    section 4 gives that call to the team lead, and the script does not guess it.
    """
    by_row = {r["row"]: r for r in rows}
    status = {name: _row_status(by_row[name]) for name in DECISION_ORDER}
    if "khong_khop" in (status["G2"], status["G1"]):
        status["G2"] = "khong_khop"
    elif status["G1"] != "khop":
        status["G2"] = "chua_xac_dinh"

    roles: dict[str, str] = {}
    stop = None
    recorded: list[str] = []
    for name in DECISION_ORDER:
        if stop is not None:
            roles[name] = "after"
        elif status[name] == "khop" and name in CUMULATIVE:
            roles[name] = "recorded"
            recorded.append(name)
        elif status[name] == "khop":
            roles[name] = "decides"
            stop = name
        elif status[name] == "chua_xac_dinh":
            roles[name] = "undetermined"
            # DEV-056 (d), T4: a G2 left undetermined only because G1 cannot be read
            # does not stop the reading; it stops at G1, the row that is the cause.
            if name not in CUMULATIVE and not (name == "G2" and status["G1"] == "chua_xac_dinh"):
                stop = name
        else:
            roles[name] = "no_match"
    return {"status": status, "roles": roles, "stop": stop, "recorded": recorded}


def _role_text(name: str, path: dict[str, Any]) -> str:
    role, stop = path["roles"][name], path["stop"]
    if role == "decides":
        return f"QUYET DINH: {ACTIONS[name]}"
    if role == "recorded":
        return f"ghi nhan {ACTIONS[name]} (cong don, doc tiep)"
    if role == "undetermined":
        return "CHUA XAC DINH - truong nhom quyet (go/no-go muc 4)"
    if role == "after":
        why = "khop" if path["status"][stop] == "khop" else "dung duong doc"
        return f"da doc, khong dan toi quyet dinh vi dong {stop} {why} truoc"
    return "khong khop"


def _summary(path: dict[str, Any]) -> str:
    stop = path["stop"]
    if stop is None:
        text = "KHONG DONG NAO KHOP - bo quy tac khong cho quyet dinh; truong nhom quyet (muc 4)"
    elif path["status"][stop] == "khop":
        text = f"{ACTIONS[stop]} (dong {stop})"
    else:
        text = f"CHUA XAC DINH - duong doc dung o dong {stop}"
    return text + "".join(f" + {ACTIONS[r]} ({r})" for r in path["recorded"])


def _entropy2(p: dict[str, float]) -> float:
    return 0.0 - sum(v * math.log2(v) for v in p.values() if v > 0)


def analyse(tables: dict[str, Any], config: dict[str, Any],
            thresholds: dict[str, Any] | None = None) -> dict[str, Any]:
    t = load_thresholds() if thresholds is None else thresholds
    problems = validate(tables, config)
    # DEV-056 (a), (b): a missing debrief or adjudication row would shrink the
    # denominator of M01 (N_bd) or of M05/M09 (N_ca) without a word, so both stop.
    round_one = [r for r in tables["annotations"] if str(r.get("round", "")).strip() == "1"]
    debriefed = {r["case_id"] for r in tables.get("debrief") or []}
    missing = sorted(disagreement_cases(round_one) - debriefed)
    if missing:
        problems.append(f"debrief.csv: {len(missing)} ca bat dong thieu dong debrief ({', '.join(missing)})"
                        " - mau so N_bd cua M01 se co lai lang le (DEV-056 a)")
    adjudicated = {r["case_id"] for r in tables.get("adjudication") or []}
    if adjudicated:
        missing = sorted({r["case_id"] for r in round_one} - adjudicated)
        if missing:
            problems.append(f"adjudication.csv: {len(missing)} ca thieu dong phan xu ({', '.join(missing)})"
                            " - mau so N_ca cua M05/M09 se co lai lang le (DEV-056 b)")
    record = tables.get("retest_list")
    if record is not None:
        problems += check_retest_list(tables["annotations"], record, config)
    elif tables.get("du_lieu_gia") is not True and any(
            str(r.get("round", "")).strip() == "2" for r in tables["annotations"]):
        # QD4 (decision minutes v1.5, 2026-09-29), DEV-023. The M13 list stops a
        # hand-picked retest only if nobody can skip checking round 2 against it,
        # so on real data the check is no longer optional. It sits here, not in
        # main(), so that no caller gets round it. Round 1 alone needs no list: the
        # list is generated after round 1. Only an explicit True counts as fake.
        problems.append("du lieu that co vong 2 nhung thieu danh sach test-retest M13 (--retest-list)"
                        " - bat buoc tu 2026-09-29 (QD4, DEV-023)")
    if problems:
        raise SchemaError(problems)

    annotations = tables["annotations"]
    plausibility = tables["plausibility"]
    adjudication = tables["adjudication"]
    debrief = tables["debrief"]

    status = case_status(adjudication, annotations, config)
    ooc_cases = {case for case, (_insufficient, ooc) in status.items() if ooc}
    a_sup = _final_sets(adjudication, plausibility, annotations)
    a_sup_all_cases = a_sup      # Q-D: M09 is also printed on the whole N_ca (DEV-056 e)
    if _ooc_denominator(config) == "in_codebook":
        a_sup = {case: codes for case, codes in a_sup.items() if case not in ooc_cases}

    disagreed = disagreement_cases(annotations)
    js_values = m06_js_values(plausibility)
    resamples = int(config["bootstrap_resamples"])
    seed = int(config["bootstrap_seed"])
    units_k3 = kappa_units(annotations, "three_char", config)
    units_sp = spearman_units(plausibility)
    units_m10 = m10_units(plausibility)
    sensitivity = dict(config, insufficient_in_kappa=config.get("kappa_sensitivity_variant"))

    by_annotator: dict[str, list[bool]] = defaultdict(list)
    for row in annotations:
        if int(row["round"]) == 1:
            by_annotator[row["annotator_id"]].append(_as_bool(row["insufficient"]))
    q = _q_sup(plausibility)
    # Round-1 votes with no primary code that are neither INSUFFICIENT nor out of the
    # codebook. kappa_units cannot place them, so they leave kappa. Whether such a
    # vote is legal is open (schema v0.1 section 2 vs guidance 9.3, VH-6); until it
    # is settled they are counted and printed, not stopped on and not hidden.
    ooc_on = _ooc_denominator(config) is not None
    no_primary = sum(
        1 for r in annotations
        if int(r["round"]) == 1 and not r["primary_code"] and not _as_bool(r["insufficient"])
        and not (ooc_on and _as_bool(r["out_of_codebook"]))
    )
    q_vote, q_vote_no_ballot = q_vote_entropy(annotations, config)

    out: dict[str, Any] = {
        "N_ca": len(status),
        "N_ooc": len(ooc_cases),
        "N_bd": len(disagreed),
        "N_debriefed": sum(1 for r in debrief if r["case_id"] in disagreed),
        "N_retest_rows": sum(1 for r in annotations if int(r["round"]) == 2),
        "retest_list_sha256": record.get("cases_sha256") if record is not None else None,
        "du_lieu_gia": tables.get("du_lieu_gia") is True,
        "N_no_primary": no_primary,
        "annotators": sorted(by_annotator),
        "M01": m01_guideline_taxonomy(debrief, disagreed),
        "M02_chapter": m02_kappa(annotations, "chapter", config),
        "M02_three_char": kappa_of(units_k3, config),
        "M02_three_char_ci": bootstrap_ci(units_k3, lambda u: kappa_of(u, config), resamples, seed),
        "M02_full": m02_kappa(annotations, "full", config),
        "M02_three_char_sensitivity": m02_kappa(annotations, "three_char", sensitivity),
        "raw_agreement": {level: raw_agreement(kappa_units(annotations, level, config))
                          for level in ("chapter", "three_char", "full")},
        "retest_primary": {level: retest_primary_code(annotations, level, config)
                           for level in ("chapter", "three_char", "full")},
        "retest_jaccard": retest_jaccard(plausibility),
        "M03": m03_insufficient(adjudication, annotations, config),
        "M05": m05_multi_support(a_sup),
        "M09": m09_substantive(a_sup, debrief),
        "M09_all_cases": m09_substantive(a_sup_all_cases, debrief),
        "M06_values": js_values,
        "M06_tail_g1": m06_m11_tail(js_values, t["G1_js_median"]),
        "M06_tail_g5": m06_m11_tail(js_values, t["G5_js_median"]),
        "M11_tail": m06_m11_tail(js_values, t["js_p90_cut"]),
        "M11_p90": quantile(js_values, 0.9),
        "M07": m07_spearman(plausibility),
        "M07_ci": bootstrap_ci(units_sp, pooled_spearman, resamples, seed),
        "M10": m10_class_label_retest(plausibility),
        "M10_bootstrap_ci": bootstrap_ci(units_m10, _pooled_rate, resamples, seed),
        "A_sup_sizes": dict(sorted(_count(len(c) for c in a_sup.values()).items())),
        "A_cond_sizes": (dict(sorted(_count(len(_codes(r["A_cond_final"])) for r in adjudication).items()))
                         if adjudication else None),
        "contradicted_cases": (sum(1 for r in adjudication if _codes(r.get("contradicted_final", "")))
                               if adjudication else None),
        "insufficient_by_annotator": {a: (sum(f), len(f)) for a, f in sorted(by_annotator.items())},
        "q_sup_entropy": [_entropy2(p) for (c, a, r), p in sorted(q.items()) if r == 1 and p],
        "q_vote_entropy": q_vote,
        "q_vote_no_ballot": q_vote_no_ballot,
        "debrief_causes": dict(sorted(_count(r["cause"] for r in debrief if r["case_id"] in disagreed).items())),
    }
    return out


def _count(values: Iterable[Any]) -> dict[Any, int]:
    counts: dict[Any, int] = defaultdict(int)
    for value in values:
        counts[value] += 1
    return counts


def report(res: dict[str, Any], config: dict[str, Any], rows: Sequence[dict[str, Any]]) -> None:
    def line(label: str, text: str) -> None:
        print(f"  {label:<34}{text}")

    def block(title: str) -> None:
        print()
        print("-" * 78)
        print(title)
        print("-" * 78)

    print("=" * 78)
    print("WP8 PILOT ANALYSIS")
    print("=" * 78)
    print(f"  SAP {config.get('sap_version')} | kappa={config.get('kappa_coefficient')}"
          f" | insufficient={config.get('insufficient_in_kappa')}"
          f" | js_unit={config.get('js_unit')}")
    denominator = _ooc_denominator(config)
    print("  VH-5 co OUT_OF_CODEBOOK: " + ("tat (chua chot)" if denominator is None else
          f"BAT, mau so = {denominator}, {res['N_ooc']} ca ngoai so ma"))
    print("  Schema: hop le - da kiem truoc khi tinh, khong bo qua dong nao")
    if res["du_lieu_gia"]:
        print(f"  Du lieu GIA (thu muc co tep {FAKE_MARKER}): danh sach M13 khong bat buoc (QD4)")
    if res["retest_list_sha256"]:
        print(f"  Danh sach test-retest M13: khop vong 2 (cases_sha256 {res['retest_list_sha256'][:16]}...)")
    elif res["N_retest_rows"]:
        print("  !! Danh sach test-retest M13: CHUA DOI CHIEU - chay kem --retest-list <tep json>")
    if config.get("_status", "").startswith("DRAFT"):
        print("  !! CAU HINH DANG O TRANG THAI DRAFT - khong dung cho du lieu that.")

    block("KHOI 1 - AGREEMENT")
    klo, khi, kbad = res["M02_three_char_ci"]
    line("M02 kappa chapter", f"{_num(res['M02_chapter'])}     (mo ta)")
    line("M02 kappa three_char", f"{_num(res['M02_three_char'])}  CI95 {_ci(klo, khi)} bootstrap  <- G3")
    line("M02 kappa full", f"{_num(res['M02_full'])}     (mo ta)")
    line("M02 three_char, ban nhay cam", f"{_num(res['M02_three_char_sensitivity'])}"
         f"     (mo ta, INSUFFICIENT {config.get('kappa_sensitivity_variant')})")
    if kbad:
        print(f"       {kbad} resample khong xac dinh da bi loai khoi bootstrap")
    for level, value in res["raw_agreement"].items():
        line(f"raw agreement, {level}", f"{_num(value)}     (mo ta, SAP 7 - P_o cua kappa)")
    line("phieu vong 1 khong co ma chinh", f"{res['N_no_primary']}     (hop le theo VH-6 a: tap supported rong, nam ngoai kappa)")

    block("KHOI 2 - AMBIGUITY")
    line("M05 ty le |A_sup| > 1", _fmt_rate(*res["M05"]) + "   <- G4")
    line("M09 bat dong thuc chat", _fmt_rate(*res["M09"]) + f"   <- G1a, mau so {denominator or 'N_ca'}")
    line("M09 tren toan bo N_ca (Q-D)", _fmt_rate(*res["M09_all_cases"]) + "   (doi chieu, khong doc G1a)")
    line("phan bo |A_sup|", "  ".join(f"{k}:{v}" for k, v in res["A_sup_sizes"].items()))
    qv = sorted(res["q_vote_entropy"])
    line("entropy q_vote, vong 1, full",
         (f"{len(qv)} ca: min {qv[0]:.3f}  trung vi {quantile(qv, 0.5):.3f}  TB {sum(qv) / len(qv):.3f}"
          f"  max {qv[-1]:.3f}" if qv else "n/a (khong ca nao co phieu co nhan)")
         + "   (mo ta, SAP 7, QD8)")
    if res["q_vote_no_ballot"]:
        print(f"       {res['q_vote_no_ballot']} ca khong co phieu vong 1 nao co nhan (VH-6):"
              " khong co q_vote, dem rieng, khong tinh 0")

    block("KHOI 3 - STABILITY")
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
    line("M11 phan vi 90 cua JSD", f"{_num(res['M11_p90'])}     (mo ta)")
    line("M11 duoi > 0.25", f"{_fmt_rate(*res['M11_tail'])}     (mo ta)")
    print("       DEV-010 (2026-09-11): phan vi 90 la CHI SO MO TA PHU, KHONG con la")
    print("       dieu kien G1. O N_tr = 20 CI 95% khong co can tren huu han (KQ-1).")
    slo, shi, sbad = res["M07_ci"]
    line("M07 Spearman gop", f"{_num(res['M07'])}  CI95 {_ci(slo, shi)} bootstrap  <- G5")
    blo, bhi, _ = res["M10_bootstrap_ci"]
    line("M10 agreement nhan lop", _fmt_rate(*res["M10"]) + "   <- G1")
    line("M10 bootstrap theo ca (doc G1b)", f"CI95 {_ci(blo, bhi)}  (DEV-055: Wilson hep hon thuc te)")
    if sbad:
        print(f"       {sbad} resample Spearman khong xac dinh da bi loai")
    for level, (k, n) in res["retest_primary"].items():
        line(f"test-retest ma chinh, {level}", _fmt_rate(k, n) + "   (mo ta, SAP 7)")
    jac, jn, jbad = res["retest_jaccard"]
    line("Jaccard A_sup hai luot, TB", f"{_num(jac)}   tren {jn} cap"
         + (f", {jbad} cap khong xac dinh (ca hai luot rong)" if jbad else "") + "   (mo ta, SAP 7)")

    block("KHOI 4 - LABEL QUALITY")
    line("M03 ty le INSUFFICIENT", _fmt_rate(*res["M03"]) + "   <- G6")
    for annotator, (k, n) in res["insufficient_by_annotator"].items():
        line(f"  vong 1, {annotator}", f"{_fmt_rate(k, n)}     (mo ta, SAP 5.4)")

    block("DOI CHIEU SAU DONG G1-G6 (doc theo thu tu go/no-go)")
    print(f"  N_bd (mau so cua G3) = {res['N_bd']}"
          + ("   !! DO_TIN_CAY_THAP (< 30)" if res["N_bd"] < 30 else ""))
    path = decision_path(rows)
    for row in rows:
        print()
        print(f"  {row['row']}  -> {path['status'][row['row']]}  | {_role_text(row['row'], path)}")
        for c in row["clauses"]:
            print(f"    {c['id']:<4}{c['label']:<36}{c['estimate']}")
            print(f"        CI95 {c['ci']} ({c['method']}) | nguong {c['threshold']}"
                  f" | doc: {c['reading']} [{c['rule']}]")
    print()
    print(f"  KET QUA DOC TU DONG: {_summary(path)}")
    print("  Quyet dinh cuoi do truong nhom ky (go/no-go muc 4) - script khong ky thay.")
    grey = [c["id"] for r in rows for c in r["clauses"] if c["reading"] == "vung_xam"]
    if grey:
        print("  !! Vung xam - xu theo go/no-go muc 4 (thu them ca, hoac quyet theo huong")
        print(f"     than trong hon; KHONG duoc noi nguong): {', '.join(grey)}")
    if "G5b" in grey:
        print("  !! G5b xam: da chot TRUOC (bien ban v1.5 QD5, KQ-11 duong b) - giu q_sup lam")
        print("     phan tich phu cho toi khi co bang chung on dinh; khong them ca test-retest.")
    print("  !! Canh bao M12 (SAP 5.12): bien 8 pp tro o G1 (n = 100) nhung siet o G3")
    print("     khi N_bd nho; khong nguong nao tu xac nhan duoc chinh no (P(dat) ~ 50%")
    print("     khi gia tri that nam dung tai nguong).")
    print()
    print("  Moi dong deu duoc in ra ke ca dong khong dan toi quyet dinh -")
    print("  nguyen tac 5 cam chon loc chi bao cao ket qua thuan loi.")
    print()


# --- pilot report skeleton (guidance 31/07 section 10.3) ----------------------

_LABEL_MD = {
    "G3a": "Ca bất đồng do lỗi guideline hoặc taxonomy (trên `N_bd`)",
    "G3b": "κ mức mã 3 ký tự (Fleiss)",
    "G6": "Ca `INSUFFICIENT_INFORMATION` sau phân xử",
    "G4": "Ca có \\|`A_sup`\\| > 1",
    "G5a": "Tỷ lệ ca có JSD > 0,25 (⟺ trung vị > 0,25)",
    "G5b": "Spearman gộp của `q_sup` giữa hai lượt",
    "G2": "Ô HNCS có lợi trong simulation xác nhận",
    "G1a": "Bất đồng thực chất (trên `N_ca`)",
    "G1b": "Test–retest agreement trên nhãn lớp",
    "G1c": "Tỷ lệ ca có JSD > 0,10 (⟺ trung vị ≤ 0,10)",
    "G1d": "Phân vị 90 của JSD",
}
_READING_MD = {"khop": "khớp", "khong_khop": "không khớp", "vung_xam": "**vùng xám**",
               "khong_xac_dinh": "không xác định (n = 0)", "mo_ta": "mô tả"}
_RULE_MD = {"M12": "M12 (§1 go/no-go)", "rieng G6": "quy tắc riêng G6",
            "rieng G4": "quy tắc riêng G4", CI_ONLY: "chỉ theo CI 95 % (DEV-014, §1.1)",
            "mo phong": "đọc từ simulation", "mo ta (DEV-010)": "chỉ mô tả (DEV-010)"}
_STATUS_MD = {"khop": "khớp", "khong_khop": "không khớp", "chua_xac_dinh": "**chưa xác định**"}
_ACTION_MD = {"G3": "SỬA PROTOCOL", "G6": "THÊM TẦNG defer", "G4": "THU HẸP",
              "G5": "HẠ `q_sup`", "G2": "GO với Flat dual-risk", "G1": "GO"}


_VI = (
    ("n/a (mau so = 0)", "n/a (mẫu số = 0)"), (" va can duoi ", " và cận dưới "),
    (" va can tren ", " và cận trên "), (" hoac 0 o mismatch", " hoặc 0 ô mismatch"),
    ("khong ap dung", "không áp dụng"), ("khong co can tren huu han", "không có cận trên hữu hạn"),
    ("dem tren ca luoi da dinh truoc, moi o da co MCSE", "đếm trên cả lưới đã định trước, mỗi ô đã có MCSE"),
    ("thong ke thu tu; ty le JSD > 0.25:", "thống kê thứ tự; tỷ lệ JSD > 0,25:"),
    ("; Wilson doi chieu", "; Wilson đối chiếu"),
)


def _vi(text: str) -> str:
    """The few ASCII phrases of the clause cells, in Vietnamese for the document."""
    for ascii_text, vietnamese in _VI:
        text = text.replace(ascii_text, vietnamese)
    return text


def _rel(path: Path) -> str:
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return Path(path).as_posix()


def _summary_md(path: dict[str, Any]) -> str:
    stop = path["stop"]
    if stop is None:
        text = "không dòng nào khớp — bộ quy tắc không cho quyết định; trưởng nhóm quyết (§4)"
    elif path["status"][stop] == "khop":
        text = f"{_ACTION_MD[stop]} (dòng {stop})"
    else:
        text = f"chưa xác định — đường đọc dừng ở dòng {stop}"
    return text + "".join(f" + {_ACTION_MD[r]} ({r})" for r in path["recorded"])


def _role_md(name: str, path: dict[str, Any]) -> str:
    role, stop = path["roles"][name], path["stop"]
    if role == "decides":
        return f"**quyết định: {_ACTION_MD[name]}**"
    if role == "recorded":
        return f"ghi nhận {_ACTION_MD[name]} — cộng dồn, đọc tiếp"
    if role == "undetermined":
        return "chưa xác định — trưởng nhóm quyết theo §4 go/no-go"
    if role == "after":
        why = "khớp" if path["status"][stop] == "khop" else "dừng đường đọc"
        return f"đã đọc, không dẫn tới quyết định vì dòng {stop} {why} trước"
    return "không khớp"


def report_md(res: dict[str, Any], config: dict[str, Any], rows: Sequence[dict[str, Any]],
              data_dir: Path, input_hashes: dict[str, str], g2: dict[str, Any],
              note: str = "") -> str:
    """Pilot report skeleton, the six items of guidance 31/07 section 10.3.

    Every number comes from the data; nothing is typed in by hand. Narrative the
    team has to write is left as [...] -- the script does not invent it.
    """
    path = decision_path(rows)
    denominator = _ooc_denominator(config)
    vals = res["M06_values"]
    retest_n = config.get("retest_n")
    primary = config.get("retest_primary_annotator") or "*chưa chốt trong cấu hình*"
    k3lo, k3hi, _ = res["M02_three_char_ci"]
    slo, shi, _ = res["M07_ci"]
    blo, bhi, _ = res["M10_bootstrap_ci"]
    ent = sorted(res["q_sup_entropy"])
    out: list[str] = []
    add = out.append

    add("# Báo cáo pilot WP8 — [ngày]")
    add("")
    if note:
        add(f"> 🔴 **{note}**")
        add("")
    add("> **Khung sinh tự động** bởi `experiments/analyze_pilot.py --report-md`, theo sáu mục của")
    add("> mục 10.3 hướng dẫn 31/07. Mọi con số lấy thẳng từ các tệp đầu vào dưới đây — **không")
    add("> chép tay, không sửa tay**. Chỗ `[…]` là phần nhóm tự viết; script không bịa phần đó.")
    add("")
    add("| Nguồn | Giá trị |")
    add("|---|---|")
    add(f"| Thư mục dữ liệu | `{_rel(data_dir)}` |")
    add("| Loại dữ liệu | " + (f"giả (có tệp `{FAKE_MARKER}`)" if res["du_lieu_gia"] else "thật") + " |")
    for name, digest in input_hashes.items():
        add(f"| SHA-256 `{name}` | `{digest}` |")
    add(f"| Cấu hình | SAP {config.get('sap_version')} · `_status` = {config.get('_status')} |")
    add(f"| Bảng đọc G2 | `{_rel(g2['path'])}` |")
    add("")

    add("## 1. Nguồn ca, sổ mã và người gán nhãn")
    add("")
    add("| Mục | Giá trị |")
    add("|---|---|")
    add(f"| Số ca `N_ca` | {res['N_ca']} |")
    add(f"| Bác sĩ ở vòng 1 | {', '.join(res['annotators'])} |")
    add(f"| Bác sĩ chính (test–retest) | {primary} |")
    if res["retest_list_sha256"]:
        add(f"| Danh sách test–retest (M13) | đã đối chiếu với vòng 2, khớp — `cases_sha256` "
            f"`{res['retest_list_sha256']}` |")
    elif res["N_retest_rows"]:
        add("| Danh sách test–retest (M13) | ⚠️ **chưa đối chiếu** — chạy lại với `--retest-list` |")
    add(f"| Bước phân xử | {'có' if config.get('adjudication_present') else 'không'} |")
    add(f"| Cỡ sổ mã trong cấu hình | {config.get('codebook_size')} (A7 — sổ mã WP4 v1.1 đã khoá, DEV-045) |")
    add("| Cờ `OUT_OF_CODEBOOK` (VH-5) | " + ("tắt — chưa chốt" if denominator is None else
        f"bật · mẫu số `{denominator}` · {res['N_ooc']} ca ngoài sổ mã") + " |")
    add("")
    add("- Nguồn ca: […hồ sơ dữ liệu WP6, tiêu chí chọn ca, thời gian thu…]")
    add("- Sổ mã: […phiên bản sổ mã WP4 đã khoá, ngày khoá, danh sách mã…]")
    add("- Người gán nhãn: […chuyên khoa, số năm kinh nghiệm, đào tạo 20 ca WP5 — không ghi danh tính…]")
    add("")

    add("## 2. Flowchart số ca qua từng bước")
    add("")
    sizes = res["A_sup_sizes"]
    add("```")
    add(f"{res['N_ca']} ca vào vòng 1 ({len(res['annotators'])} bác sĩ)")
    add(f" ├─ INSUFFICIENT sau phân xử ............... {res['M03'][0]}")
    add(" ├─ ngoài sổ mã (cờ VH-5) .................. " + ("cờ tắt" if denominator is None else str(res["N_ooc"])))
    add(" ├─ |A_sup| = " + " / ".join(str(k) for k in sizes) + " ............... "
        + " / ".join(str(v) for v in sizes.values()))
    add(f" ├─ bất đồng mức 3 ký tự (N_bd) ............ {res['N_bd']}  → đã debrief {res['N_debriefed']}")
    add(f" └─ test–retest: kế hoạch {retest_n} → gán lại {res['N_retest_rows']} (ca × bác sĩ)"
        f" → vào mẫu JSD {len(vals)}")
    add("```")
    add("")

    add("## 3. Bảng agreement và stability")
    add("")
    add("| Chỉ số | Giá trị | CI 95 % | Vai trò |")
    add("|---|---|---|---|")
    add(f"| κ mức chương | {_num(res['M02_chapter'])} | — | mô tả |")
    add(f"| κ mức mã 3 ký tự | {_num(res['M02_three_char'])} | {_ci(k3lo, k3hi)} bootstrap | **G3** |")
    add(f"| κ mức mã đầy đủ | {_num(res['M02_full'])} | — | mô tả |")
    add(f"| κ 3 ký tự — bản nhạy cảm ({config.get('kappa_sensitivity_variant')}) "
        f"| {_num(res['M02_three_char_sensitivity'])} | — | mô tả |")
    k10, n10 = res["M10"]
    add(f"| Agreement nhãn lớp (`M10`) | {_rate(k10, n10)[0]} | {_rate(k10, n10)[1]} Wilson · "
        f"{_ci(blo, bhi)} bootstrap | **G1** |")
    if vals:
        srt = sorted(vals)
        add(f"| JSD trung vị | {quantile(srt, 0.5):.4f} | xem G1c, G5a | **G1 · G5** |")
        add(f"| JSD trung bình | {sum(vals) / len(vals):.4f} | — | mô tả |")
    add(f"| JSD phân vị 90 | {_num(res['M11_p90'])} | không có cận trên hữu hạn ở `N_tr` = 20 | mô tả (DEV-010) |")
    add(f"| Spearman gộp `q_sup` | {_num(res['M07'])} | {_ci(slo, shi)} bootstrap | **G5** |")
    add("")
    add(f"Phiếu vòng 1 **không có mã chính** mà không `INSUFFICIENT`: {res['N_no_primary']} — nằm ngoài κ.")
    add("Hợp lệ theo VH-6 phương án (a) (Văn Hoàng, 21/09): tập supported của phiếu rỗng thì mã chính")
    add("để rỗng. Con số này phải báo cáo, vì κ tính trên mẫu hẹp hơn đúng bằng chừng ấy phiếu.")
    add("")
    add("**Chỉ số mô tả SAP §7** — không đọc với ngưỡng nào:")
    add("")
    add("| Chỉ số | Chương | Mã 3 ký tự | Mã đầy đủ |")
    add("|---|---|---|---|")
    ra = res["raw_agreement"]
    add(f"| Raw agreement mã chính (P_o của κ, vòng 1) | {_num(ra['chapter'])} | {_num(ra['three_char'])} "
        f"| {_num(ra['full'])} |")
    rp = res["retest_primary"]
    add("| Test–retest mã chính | " + " | ".join(_rate(*rp[lv])[0] for lv in ("chapter", "three_char", "full"))
        + " |")
    add("")
    jac, jn, jbad = res["retest_jaccard"]
    add(f"Jaccard tập mã supported giữa hai lượt, trung bình trên {jn} cặp: **{_num(jac)}**"
        + (f" ({jbad} cặp không xác định vì cả hai lượt đều không có mã supported)." if jbad else "."))
    add("")

    add("## 4. Phân bố `A_sup`, `A_cond`, `q_sup` và insufficient")
    add("")
    (k9, n9), (k9a, n9a) = res["M09"], res["M09_all_cases"]
    add(f"M09 (bất đồng thực chất): **{k9}/{n9}** trên mẫu số `{denominator or 'N_ca'}` — số G1a đọc (DEV-013) · "
        f"{k9a}/{n9a} trên toàn bộ `N_ca` — chỉ để đối chiếu (Q-D, go/no-go v1.1).")
    add("")
    add("| \\|`A_sup`\\| | " + " | ".join(str(k) for k in sizes) + " |")
    add("|---|" + "---|" * len(sizes))
    add("| số ca | " + " | ".join(str(v) for v in sizes.values()) + " |")
    add("")
    if res["A_cond_sizes"] is not None:
        cond = res["A_cond_sizes"]
        add("| \\|`A_cond`\\| | " + " | ".join(str(k) for k in cond) + " |")
        add("|---|" + "---|" * len(cond))
        add("| số ca | " + " | ".join(str(v) for v in cond.values()) + " |")
        add("")
        add(f"Ca có mã contradicted sau phân xử: {res['contradicted_cases']}/{res['N_ca']}.")
        add("")
    if ent:
        add(f"Entropy (log₂) của `q_sup`, vòng 1, {len(ent)} phiếu có mã supported: nhỏ nhất "
            f"{ent[0]:.3f} · trung vị {quantile(ent, 0.5):.3f} · lớn nhất {ent[-1]:.3f}.")
        add("")
    add("`INSUFFICIENT` theo từng bác sĩ, vòng 1, **trước** phân xử (SAP §5.4):")
    add("")
    add("| Bác sĩ | Tỷ lệ | CI 95 % |")
    add("|---|---|---|")
    for annotator, (k, n) in res["insufficient_by_annotator"].items():
        est, ci = _rate(k, n)
        add(f"| {annotator} | {est} | {ci} |")
    add("")
    qv = sorted(res["q_vote_entropy"])
    if qv:
        add(f"Entropy (log₂) của `q_vote`, vòng 1, mã chính mức đầy đủ, {len(qv)} ca: nhỏ nhất "
            f"{qv[0]:.3f} · trung vị {quantile(qv, 0.5):.3f} · trung bình {sum(qv) / len(qv):.3f} "
            f"· lớn nhất {qv[-1]:.3f}.")
    else:
        add("Entropy (log₂) của `q_vote`: không ca nào có phiếu vòng 1 có nhãn.")
    add("`q_vote(i)(c) = |{r : y(i,r) = c}| / R_i` trên phiếu vòng 1, định nghĩa duyệt ở biên bản v1.5")
    add("QĐ8: `INSUFFICIENT` (và `OUT_OF_CODEBOOK` khi cờ VH-5 bật) là một nhãn; phiếu không có mã chính")
    add("(VH-6) không tính vào `R_i`. Chỉ số mô tả (SAP §7), không đọc với ngưỡng nào.")
    if res["q_vote_no_ballot"]:
        add(f"{res['q_vote_no_ballot']} ca không có phiếu vòng 1 nào có nhãn — không có `q_vote`, "
            "đếm riêng, không tính là 0.")
    add("")

    add("## 5. Phân tích các ca bất đồng điển hình")
    add("")
    add(f"`N_bd` = {res['N_bd']}" + (" — **`DO_TIN_CAY_THAP`** (< 30, SAP §2)" if res["N_bd"] < 30 else "")
        + f". Nguyên nhân debrief trên {res['N_debriefed']} ca đã debrief:")
    add("")
    add("| Nguyên nhân | Số ca |")
    add("|---|---|")
    for cause, count in res["debrief_causes"].items():
        add(f"| `{cause}` | {count} |")
    add("")
    add("[…3–5 ca điển hình: mã chính từng bác sĩ, nguyên nhân debrief, điều cần sửa ở protocol")
    add("hay sổ mã. **Không** chép cột `notes` — schema cấm đưa vào phân tích và vào commit…]")
    add("")

    add("## 6. Quyết định go/no-go")
    add("")
    add("Đọc theo thứ tự **G3 → G6 → G4 → G5 → G2 → G1** (go/no-go §2, SAP §6). Mọi dòng đều in,")
    add("kể cả dòng nằm sau dòng đã khớp.")
    add("")
    add("| Dòng | Vế | Đại lượng | Ước lượng | CI 95 % | Cách tính CI | Ngưỡng | Đọc | Quy tắc đọc |")
    add("|---|---|---|---|---|---|---|---|---|")
    for row in rows:
        for c in row["clauses"]:
            add(f"| {row['row']} | {c['id']} | {_LABEL_MD[c['id']]} | {_vi(c['estimate'])} "
                f"| {_vi(c['ci'])} | {_vi(c['method'])} | {_vi(c['threshold'])} "
                f"| {_READING_MD.get(c['reading'], c['reading'])} | {_RULE_MD.get(c['rule'], c['rule'])} |")
    add("")
    add("**Đường đọc**")
    add("")
    add("| Dòng | Trạng thái | Vai trò |")
    add("|---|---|---|")
    for name in DECISION_ORDER:
        add(f"| {name} | {_STATUS_MD[path['status'][name]]} | {_role_md(name, path)} |")
    add("")
    add(f"**Kết quả đọc tự động:** {_summary_md(path)}")
    add("")
    ci_only = [c["id"] for r in rows for c in r["clauses"] if c["rule"] == CI_ONLY]
    if ci_only:
        add(f"Bốn vế **{', '.join(ci_only)}** đọc **chỉ theo khoảng tin cậy 95 %** (go/no-go §1.1,")
        add("DEV-014 ngày 16/09): khớp khi **cả** khoảng nằm phía khớp, không khớp rõ ràng khi **cả**")
        add("khoảng nằm phía kia, còn lại là vùng xám. **Không** áp biên 8 điểm của §1 cho bốn vế này.")
        add("")
    grey = [c["id"] for r in rows for c in r["clauses"] if c["reading"] == "vung_xam"]
    if grey:
        add(f"⚠️ **Vùng xám:** {', '.join(grey)}. Xử theo go/no-go §4 — thu thêm ca cho tới khi CI đủ")
        add("hẹp, hoặc quyết theo hướng thận trọng hơn. Không bao giờ bằng cách nới ngưỡng.")
        add("")
    add("⚠️ **Hai cảnh báo M12** (SAP §5.12): biên 8 điểm phần trăm trơ ở G1 (n = 100) nhưng siết mạnh")
    add("ở G3 khi `N_bd` nhỏ; và không ngưỡng nào tự xác nhận được chính nó — khi giá trị thật nằm")
    add("đúng tại ngưỡng, P(đạt) ≈ 50 %.")
    add("")
    add("**Cách xử G5b đã chốt trước khi có dữ liệu** (biên bản v1.5 QĐ5, KQ-11 đường b): giữ 20 ca")
    add("test–retest, và G5b (Spearman `q_sup` trên `N_tr` = 20) được chấp nhận trước là sẽ rơi vùng")
    add("xám. Khi đó quyết theo hướng thận trọng hơn: giữ `q_sup` làm **phân tích phụ** cho tới khi có")
    add("bằng chứng ổn định; không thu thêm ca test–retest. Lý do: power v1.0 KQ-11 — ở `N_tr` = 20,")
    add("G5b chỉ quyết được khi ρ thật dưới khoảng 0,17 hoặc trên khoảng 0,83.")
    g5b = next((c for r in rows for c in r["clauses"] if c["id"] == "G5b"), None)
    if g5b is not None and g5b["reading"] == "vung_xam":
        add("")
        add(f"→ **Lượt này G5b ở vùng xám** ({_vi(g5b['estimate'])}, CI 95 % {_vi(g5b['ci'])}): áp đúng")
        add("cách xử trên. Đây là quyết định đã khoá, không phải lựa chọn sau khi xem số.")
    add("")
    add("**Quyết định của trưởng nhóm** (go/no-go §4 — script không ký thay):")
    add("")
    add("- Quyết định: […]")
    add("- Dòng vùng xám hoặc chưa xác định, và cách xử (thu thêm ca / theo hướng thận trọng hơn): […]")
    add("")
    add("| Vai trò | Người | Ngày | Chữ ký |")
    add("|---|---|---|---|")
    add("| Trưởng nhóm | Bá Thành | | |")
    add("| Statistics | Minh Hiền | | |")
    add("| Data + Annotation QC | Văn Hoàng | | |")
    add("")
    return "\n".join(out)


def sha256_file(path: Path) -> str:
    """Raw bytes, no line-ending normalisation: the hash names exactly this file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True,
                        help="Thu muc chua annotations.csv, plausibility.csv, "
                             "adjudication.csv, debrief.csv")
    parser.add_argument("--config", type=Path,
                        default=ROOT / "configs" / "pilot_analysis.json")
    parser.add_argument("--decision-table", type=Path, default=DECISION_TABLE,
                        help="Bang quyet dinh xac nhan, nguon doc G2 (SAP 5.8)")
    parser.add_argument("--retest-list", type=Path,
                        help="Danh sach test-retest do select_retest.py sinh (M13). Vong 2 phai "
                             "khop dung danh sach, lech la DUNG. BAT BUOC tren du lieu that co "
                             f"vong 2 (QD4, DEV-023); chi thu muc co tep {FAKE_MARKER} (du lieu "
                             "gia) duoc chay thieu")
    parser.add_argument("--thresholds", type=Path, default=THRESHOLDS_FILE,
                        help="Nguong go/no-go da khoa (DEV-015). Thieu hoac hong la DUNG.")
    parser.add_argument("--report-md", type=Path,
                        help="Ghi khung bao cao pilot (muc 10.3 huong dan 31/07) ra tep nay")
    parser.add_argument("--note", default="",
                        help="Dong canh bao in dam o dau khung, vd. khi chay tren du lieu gia")
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    try:
        thresholds = load_thresholds(args.thresholds)
    except ThresholdsError as exc:
        sys.exit(f"DUNG PHAN TICH - khong co nguong da khoa (DEV-015).\n{exc}")
    try:
        tables = load_pilot(args.data, config.get("adjudication_present", True))
        if args.retest_list:
            tables["retest_list"] = json.loads(args.retest_list.read_text(encoding="utf-8"))
        res = analyse(tables, config, thresholds)
    except SchemaError as exc:
        sys.exit(f"DUNG PHAN TICH - du lieu vi pham schema, khong bo qua dong nao.\n{exc}")
    g2 = read_g2(args.decision_table, thresholds)
    rows = go_nogo(res, g2, thresholds)
    report(res, config, rows)
    if args.report_md:
        names = ["annotations.csv", "plausibility.csv", "adjudication.csv", "debrief.csv"]
        hashes = {n: sha256_file(args.data / n) for n in names if (args.data / n).exists()}
        args.report_md.write_text(report_md(res, config, rows, args.data, hashes, g2, args.note),
                                  encoding="utf-8", newline="\n")
        print(f"Da ghi khung bao cao pilot: {args.report_md}")


if __name__ == "__main__":
    main()
