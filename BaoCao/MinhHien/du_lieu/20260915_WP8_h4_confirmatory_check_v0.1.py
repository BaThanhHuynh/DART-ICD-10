"""H4 on Tri Tam's 200-seed supplementary grid -- read only, nothing of his is written.

Three parts, all printed, nothing saved except what the caller redirects:

  A. Checklist F4 (10 boxes) on results/wp3b_confirmatory_20260911, recomputing what
     can be recomputed instead of trusting the tables.
  B. G2 across two replicates: the of-record grid and the new grid differ in their
     data (DEV-012, Python hash seed), so comparing their HNCS-vs-flat readings is a
     direct test of how fragile the 2/12 reading is.
  C. F-01 replay on this runtime, as Tri Tam asked: the three separate comparisons
     of his proposal (raw bytes / LF bytes / keyed strings), input hashes, and the
     summation probe.

Run from the repository root:
    .venv/Scripts/python.exe experiments/decision_report.py --output-dir <scratch>/f01_replay
    .venv/Scripts/python.exe BaoCao/MinhHien/du_lieu/20260915_WP8_h4_confirmatory_check_v0.1.py --f01-replay <scratch>/f01_replay
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import platform
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiments import decision_report as dr  # noqa: E402
from experiments.analyze_pilot import read_g2  # noqa: E402

GRID = ROOT / "results" / "wp3b_confirmatory_20260911"
OFFICIAL = ROOT / "results" / "confirmatory"
TAM_F01 = ROOT / "BaoCao" / "TriTam" / "du_lieu" / "20260911_F01_VERIFICATION_v1.0.json"
SIDE_BY_SIDE = ROOT / "BaoCao" / "TriTam" / "file_nop" / "20260912_WP3B_SIDE_BY_SIDE_v1.0.md"
# The metrics _cell_decision reads -- the only ones that can move G2.
CELL_METRICS = ("average_set_size", "average_tree_complexity", "extraneous_burden",
                "set_precision", "whole_label_rate")
PRIMARY_COMPARISONS = {f"{a}_minus_{b}" for a, b, _ in dr.PAIRINGS}

verdicts: list[tuple[str, bool]] = []


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def box(name: str, passed: bool, detail: str) -> None:
    verdicts.append((name, passed))
    print(f"  [{'DAT ' if passed else 'LOI '}] {name}: {detail}")


def section(title: str) -> None:
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def paired(left: dict[int, float], right: dict[int, float]) -> tuple[float, float, int]:
    """Own implementation (fsum), independent of decision_report._paired_difference."""
    shared = sorted(set(left) & set(right))
    diffs = [left[s] - right[s] for s in shared]
    n = len(diffs)
    mean = math.fsum(diffs) / n
    var = math.fsum((d - mean) ** 2 for d in diffs) / (n - 1)
    return mean, math.sqrt(var / n), n


def t_coverage(df: int, c: float = 2.0, steps: int = 20000) -> float:
    """P(|T_df| < c) by Simpson's rule on the Student-t density."""
    logk = math.lgamma((df + 1) / 2) - math.lgamma(df / 2) - 0.5 * math.log(df * math.pi)
    def f(t: float) -> float:
        return math.exp(logk - (df + 1) / 2 * math.log1p(t * t / df))
    h = c / steps
    s = f(0.0) + f(c) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, steps))
    return 2 * s * h / 3


def by_role(rows: list[dict[str, str]]) -> dict[tuple[str, str, str, str], dict[int, float]]:
    out: dict[tuple[str, str, str, str], dict[int, float]] = defaultdict(dict)
    for row in rows:
        role = dr._method_role(row)
        if role is None:
            continue
        for metric in dr.OBJECTIVES:
            out[(row["hierarchy"], row["scenario"], role, metric)][int(float(row["seed"]))] = float(row[metric])
    return out


def keyed(rows: list[dict[str, str]], keys: tuple[str, ...]) -> dict[tuple[str, ...], dict[str, str]]:
    out = {tuple(r[k] for k in keys): r for r in rows}
    assert len(out) == len(rows), "duplicate keys"
    return out


# --- A. checklist F4 ------------------------------------------------------------


def part_a() -> None:
    section("A. CHECKLIST F4 TREN LUOI 200 SEED  results/wp3b_confirmatory_20260911")
    rows = dr.load_runs(GRID)
    primary = read_csv(GRID / "primary_decision" / "paired_comparisons.csv")
    supp = read_csv(GRID / "analysis" / "baseline_paired_comparisons.csv")
    print(f"  {len(rows)} dong run-level; bang primary {len(primary)} dong; bang bo sung {len(supp)} dong")

    # 1 -- MCSE present, and recomputed independently.
    missing = [r for r in primary + supp if not r["mcse"] or not math.isfinite(float(r["mcse"]))]
    values = by_role(rows)
    exact = near = off = 0
    worst = 0.0
    for r in primary:
        left, right = r["comparison"].split("_minus_")
        cell = (r["hierarchy"], r["scenario"])
        mean, mcse, _ = paired(values[(*cell, left, r["metric"])], values[(*cell, right, r["metric"])])
        for mine, theirs in ((mean, r["mean_difference"]), (mcse, r["mcse"])):
            gap = abs(round(mine, 6) - float(theirs))
            worst = max(worst, gap)
            if f"{round(mine, 6)}" == theirs or round(mine, 6) == float(theirs):
                exact += 1
            elif gap <= 1.0000001e-6:
                near += 1
            else:
                off += 1
    by_method: dict[tuple[str, str, str, str], dict[int, float]] = defaultdict(dict)
    for row in rows:
        for metric in dr.OBJECTIVES:
            by_method[(row["hierarchy"], row["scenario"], row["method"], metric)][int(float(row["seed"]))] = float(row[metric])
    s_off = 0
    for r in supp:
        cell = (r["hierarchy"], r["scenario"])
        mean, mcse, _ = paired(by_method[(*cell, r["method"], r["metric"])],
                               by_method[(*cell, r["baseline"], r["metric"])])
        if not (math.isclose(mean, float(r["mean_difference"]), rel_tol=1e-9, abs_tol=1e-12)
                and math.isclose(mcse, float(r["mcse"]), rel_tol=1e-9, abs_tol=1e-12)):
            s_off += 1
    box("O 1 MCSE", not missing and off == 0 and s_off == 0,
        f"{len(missing)} dong thieu MCSE; tinh lai bang primary: {exact} o khop chuoi, {near} lech "
        f"dung 1 chu so cuoi (lam tron), {off} lech that; bang bo sung: {s_off}/{len(supp)} lech")

    # 2 -- pairing: the team's own validator, plus identical seed sets per cell.
    try:
        dr.validate_runs(rows, 200, 0)
        valid = "validate_runs dat"
    except ValueError as exc:
        valid = f"validate_runs LOI: {exc}"
    seeds: dict[tuple[str, str], dict[str, frozenset[int]]] = defaultdict(dict)
    grouped: dict[tuple[str, str, str], set[int]] = defaultdict(set)
    for row in rows:
        grouped[(row["hierarchy"], row["scenario"], row["method"])].add(int(float(row["seed"])))
    for (h, s, m), ss in grouped.items():
        seeds[(h, s)][m] = frozenset(ss)
    uneven = [cell for cell, per in seeds.items() if len(set(per.values())) != 1]
    ratios = []
    for (h, s, role, metric), left in values.items():
        if role != "hncs" or metric != "average_set_size":
            continue
        right = values[(h, s, "flat", metric)]
        _, mcse, n = paired(left, right)
        ml, mr = math.fsum(left.values()) / n, math.fsum(right.values()) / n
        vl = math.fsum((v - ml) ** 2 for v in left.values()) / (n - 1)
        vr = math.fsum((v - mr) ** 2 for v in right.values()) / (n - 1)
        unpaired = math.sqrt(vl / n + vr / n)
        if unpaired > 0:
            ratios.append(mcse / unpaired)
    ratios.sort()
    box("O 2 ghep cap", valid == "validate_runs dat" and not uneven,
        f"{valid}; {len(seeds)} o, {len(uneven)} o co tap seed khac nhau giua phuong phap; "
        f"MCSE ghep cap / SE khong ghep (hncs-flat, kich thuoc) trung vi {ratios[len(ratios)//2]:.3f}")

    # 3 -- same code in every cell, and the families the new methods use.
    metas = {p.parent.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(GRID.glob("*/run_metadata.json"))}
    hashes = {json.dumps(m["source_sha256"], sort_keys=True) for m in metas.values()}
    first = next(iter(metas.values()))["source_sha256"]
    raw_match = lf_match = 0
    for rel, digest in first.items():
        data = (ROOT / rel).read_bytes()
        raw_match += sha(data) == digest
        lf_match += sha(lf(data)) == digest
    pairs = sorted({(r["family"], r["calibration_mode"]) for r in rows})
    users = sorted(p.name for p in (ROOT / "dart_icd_v2").glob("*.py")
                   if "build_family_sequence" in p.read_text(encoding="utf-8"))
    box("O 3 cung ma nguon, qua build_family_sequence", len(hashes) == 1 and lf_match == len(first),
        f"{len(metas)} o, {len(hashes)} bo source hash; so voi checkout: {raw_match}/{len(first)} khop byte, "
        f"{lf_match}/{len(first)} khop sau LF; tep co build_family_sequence: {', '.join(users)}")
    print(f"       (ho, calibration_mode) trong luoi: {pairs}")

    # 4 -- gamma read from the lock, never reselected.
    locked = json.loads((ROOT / "governance" / "LOCKED_PARAMETERS.json").read_text(encoding="utf-8"))["selected_gamma"]
    hncs = [r for r in rows if r["family"] == "hncs"]
    wrong = [r for r in hncs if float(r["gamma"]) != float(locked[f"{r['hierarchy']}|{r['scenario']}"]["gamma"])]
    approval = json.loads((GRID / "approval_and_preflight.json").read_text(encoding="utf-8"))
    lp = (ROOT / "governance" / "LOCKED_PARAMETERS.json").read_bytes()
    lp_tier = ("khop byte" if sha(lp) == approval["locked_parameters_sha256"] else
               "khop sau LF" if sha(lf(lp)) == approval["locked_parameters_sha256"] else "LECH")
    box("O 4 gamma khoa", not wrong and lp_tier != "LECH",
        f"{len(wrong)}/{len(hncs)} dong hncs lech gamma khoa; LOCKED_PARAMETERS so voi preflight: {lp_tier}")

    # 5 -- no percentile from too few seeds; exploratory label off.
    small = [r for r in primary + supp if r["n_paired"] != "200"]
    statuses = sorted({r["analysis_status"] for r in supp})
    box("O 5 du seed", not small and not any("exploratory" in s for s in statuses),
        f"{len(small)} dong n_paired != 200; analysis_status = {statuses}")

    # 6 -- an exact zero difference is never 'worse' (DEV-005).
    zeros = [r for r in primary if float(r["mean_difference"]) == 0.0]
    bad = [r for r in zeros if r["verdict"] != "indistinguishable"]
    box("O 6 chenh lech bang 0", not bad and "verdict" not in supp[0],
        f"{len(zeros)}/{len(primary)} dong primary bang 0 chinh xac, {len(bad)} dong khong phai "
        f"'indistinguishable'; bang bo sung co cot verdict: {'verdict' in supp[0]}")

    # 7 -- raw run-level kept, and it is what Tam's analysis read.
    meta = json.loads((GRID / "analysis" / "comparison_metadata.json").read_text(encoding="utf-8"))
    recorded = {Path(k).parent.name: v for k, v in meta["sources"].items()}
    tiers = defaultdict(int)
    counts = []
    for path in sorted(GRID.glob("*/simulation_v2_runs.csv")):
        data = path.read_bytes()
        counts.append(len(read_csv(path)))
        want = recorded[path.parent.name]
        # The hashes were taken on a Windows disk where csv wrote CRLF; the checkout is
        # LF (.gitattributes). Same content, three different byte strings -- F-01's rule.
        crlf = lf(data).replace(b"\n", b"\r\n")
        tiers["byte" if sha(data) == want else "LF" if sha(lf(data)) == want
              else "chi khop khi doi sang CRLF" if sha(crlf) == want else "lech"] += 1
    box("O 7 du lieu tho", len(counts) == 12 and set(counts) == {3800} and tiers["lech"] == 0,
        f"{len(counts)} khoi, so dong moi khoi {sorted(set(counts))}; hash so voi comparison_metadata: {dict(tiers)}")

    # 8 -- resolvability bar unchanged.
    box("O 8 nguong", dr.SIGNIFICANCE_MCSE_MULTIPLE == 2.0 and dr.RELATIVE_THRESHOLD == 0.05,
        f"SIGNIFICANCE_MCSE_MULTIPLE = {dr.SIGNIFICANCE_MCSE_MULTIPLE}, RELATIVE_THRESHOLD = {dr.RELATIVE_THRESHOLD}")

    # 9 -- 2 x MCSE is only ~95 % when the degrees of freedom are there.
    n_min = min(int(r["n_paired"]) for r in primary + supp)
    box("O 9 bac tu do", n_min >= 30,
        f"n_paired nho nhat {n_min} -> df = {n_min - 1}: P(|T| < 2) = {t_coverage(n_min - 1):.4f} "
        f"(doi chieu: df = 1 cho {t_coverage(1):.4f})")

    # 10 -- CP never gets a G2 role; side-by-side always shows both risks.
    cp_roles = [r["method"] for r in rows if r["calibration_mode"] != "dual" and dr._method_role(r) is not None]
    comps = {r["comparison"] for r in primary}
    lines = SIDE_BY_SIDE.read_text(encoding="utf-8").splitlines()
    headers = [lines[i] for i in range(len(lines) - 1)
               if lines[i].startswith("|") and re.fullmatch(r"\|[\s:\-|]+\|", lines[i + 1].strip())]
    both = [h for h in headers if "intersection" in h.lower() and "missed" in h.lower()]
    non_dual = sorted({r["method"] for r in rows if r["calibration_mode"] != "dual"})
    cp_only = sorted({r["method"] for r in rows if r["calibration_mode"].endswith("cp")})
    box("O 10 CP ngoai G2, doc theo 4.3", not cp_roles and comps <= PRIMARY_COMPARISONS and len(both) == len(headers),
        f"{len(cp_roles)} dong khong-dual co vai tro G2; so sanh primary = {sorted(comps)}; "
        f"{len(both)}/{len(headers)} bang side-by-side co ca intersection lan missed")
    print(f"       CP (calibration_mode *_cp): {cp_only}")
    print(f"       tong so phuong phap khong-dual (CP + ablation mot rui ro): {len(non_dual)}")
    if headers:
        print(f"       tieu de bang side-by-side dau tien: {headers[0][:110]}")


# --- B. G2 across replicates --------------------------------------------------------


def part_b() -> None:
    section("B. G2 QUA HAI LUOT: of-record (hash seed khong ro) vs luoi moi (PYTHONHASHSEED=0)")
    old_g2 = read_g2(OFFICIAL / "decision_table.csv")
    new_g2 = read_g2(GRID / "primary_decision" / "decision_table.csv")
    for name, g in (("of-record", old_g2), ("luoi moi ", new_g2)):
        print(f"  {name}: HNCS co loi {g['beneficial']}/{g['cells']} o {g['helped']} -> G2 khop = {g['observation']}")

    old = keyed(read_csv(OFFICIAL / "decision_table.csv"), ("hierarchy", "scenario"))
    new = keyed(read_csv(GRID / "primary_decision" / "decision_table.csv"), ("hierarchy", "scenario"))
    assert old.keys() == new.keys()
    diffs = [(k, f, old[k][f], new[k][f]) for k in sorted(old) for f in old[k] if old[k][f] != new[k][f]]
    print(f"  Bang quyet dinh: {len(diffs)} gia tri khac, tren {len({d[0] for d in diffs})} o:")
    for key, field, a, b in diffs:
        tag = "  <- dau vao cua _cell_decision" if field.replace("verdict_", "") in CELL_METRICS else ""
        print(f"    {'/'.join(key):<36}{field:<34}{a:>18} -> {b}{tag}")

    keys = ("hierarchy", "scenario", "comparison", "metric")
    op = keyed(read_csv(OFFICIAL / "paired_comparisons.csv"), keys)
    np_ = keyed(read_csv(GRID / "primary_decision" / "paired_comparisons.csv"), keys)
    assert op.keys() == np_.keys()
    zs = []
    for k in op:
        a, b = op[k], np_[k]
        s = math.sqrt(float(a["mcse"] or 0) ** 2 + float(b["mcse"] or 0) ** 2)
        if s > 0:
            zs.append(((float(b["mean_difference"]) - float(a["mean_difference"])) / s, k))
    flips = [k for k in op if op[k]["verdict"] != np_[k]["verdict"]]
    big2 = sum(1 for z, _ in zs if abs(z) > 2)
    big3 = sorted(((abs(z), k) for z, k in zs if abs(z) > 3), reverse=True)
    print(f"  Bang ghep cap: {len(flips)}/{len(op)} verdict doi; z = (moi - cu)/sqrt(mcse_cu^2 + mcse_moi^2) "
          f"tren {len(zs)} dong: |z| > 2 o {big2} dong ({100 * big2 / len(zs):.1f} %), |z| > 3 o {len(big3)} dong")
    for z, k in big3[:8]:
        print(f"    |z| = {z:.2f}  {'/'.join(k)}")

    print("  Bien an toan cua hai o co loi (hncs_minus_flat), cac metric _cell_decision doc:")
    print(f"    {'o':<28}{'metric':<26}{'luot':<10}{'mean':>11}{'mcse':>10}{'|mean|/mcse':>13}{'% doi':>9}  verdict")
    for cell in sorted({tuple(c.split('/')) for c in old_g2["helped"] + new_g2["helped"]}):
        for metric in CELL_METRICS:
            k = (*cell, "hncs_minus_flat", metric)
            for label, table in (("cu", op), ("moi", np_)):
                r = table[k]
                mcse = float(r["mcse"] or 0)
                ratio = abs(float(r["mean_difference"])) / mcse if mcse else float("inf")
                print(f"    {'/'.join(cell):<28}{metric:<26}{label:<10}{float(r['mean_difference']):>11.5f}"
                      f"{mcse:>10.5f}{ratio:>13.1f}{r['relative_change_pct']:>9}  {r['verdict']}")


# --- C. F-01 replay -------------------------------------------------------------------


def part_c(replay: Path) -> None:
    section("C. F-01: DOI CHIEU THEO QUY TAC BA TANG CUA TAM, TREN RUNTIME NAY")
    print(f"  git HEAD  : {subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()}")
    print(f"  Python    : {sys.version.split()[0]}   ({platform.platform()})")
    tam = json.loads(TAM_F01.read_text(encoding="utf-8"))
    print(f"  Tam       : Python {tam['python'].split()[0]}, commit {tam['git_commit'][:7]}")
    for name, keys in (("decision_table.csv", ("hierarchy", "scenario")),
                       ("paired_comparisons.csv", ("hierarchy", "scenario", "comparison", "metric"))):
        a, b = (OFFICIAL / name).read_bytes(), (replay / name).read_bytes()
        ka = keyed(list(csv.DictReader(io.StringIO(a.decode("utf-8"), newline=""))), keys)
        kb = keyed(list(csv.DictReader(io.StringIO(b.decode("utf-8"), newline=""))), keys)
        assert ka.keys() == kb.keys()
        diff = [(k, f, ka[k][f], kb[k][f]) for k in sorted(ka) for f in ka[k] if ka[k][f] != kb[k][f]]
        print(f"  {name:<24} tang 1 byte: {'khop' if a == b else 'lech'} | tang 2 LF: "
              f"{'khop' if lf(a) == lf(b) else 'lech'} | tang 3 theo khoa: {len(diff)} truong khac / {len(ka)} dong")
        for k, f, x, y in diff:
            print(f"    {'/'.join(k)}  {f}: of-record {x}  ->  replay {y}")
    mine = {str(p.relative_to(ROOT)): p.read_bytes() for p in sorted(OFFICIAL.glob("*/simulation_v2_runs.csv"))}
    theirs = tam["raw_input_sha256"]
    raw = sum(sha(v) == theirs.get(k) for k, v in mine.items())
    lfm = sum(sha(lf(v)) == theirs.get(k) for k, v in mine.items())
    print(f"  12 tep dau vao so voi hash cua Tam: {raw}/12 khop byte, {lfm}/12 khop sau LF")
    rows = dr.load_runs(OFFICIAL)
    values = [float(r["set_precision"]) for r in rows if r["hierarchy"] == "unbalanced_30"
              and r["scenario"] == "overconfident_shift" and r["method"] == "flat_dual"]
    naive = 0.0
    for v in values:
        naive += v
    print(f"  Phep cong 200 gia tri set_precision (flat_dual, 30/overconfident_shift):")
    print(f"    sum() tren runtime nay : {sum(values) / len(values)!r:<24} -> {round(sum(values) / len(values), 6)}")
    print(f"    math.fsum             : {math.fsum(values) / len(values)!r:<24} -> {round(math.fsum(values) / len(values), 6)}")
    print(f"    cong tuan tu          : {naive / len(values)!r:<24} -> {round(naive / len(values), 6)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--f01-replay", type=Path, required=True,
                        help="Thu muc output cua decision_report.py --output-dir tren runtime nay")
    args = parser.parse_args()
    part_a()
    part_b()
    part_c(args.f01_replay)
    section("TONG KET CHECKLIST F4")
    print(f"  {sum(p for _, p in verdicts)}/{len(verdicts)} o dat")
    for name, passed in verdicts:
        if not passed:
            print(f"  LOI: {name}")


if __name__ == "__main__":
    main()
