"""Paired analysis and the WP3 keep-or-drop decision for HNCS.

Reads the confirmatory run-level rows, forms genuinely paired differences
(same hierarchy, scenario and dataset seed, different method), reports Monte
Carlo standard errors, and applies the decision rules of Table 10 in the project
guidance.

Nothing here selects a method or a gamma. Gamma was locked beforehand by
experiments/select_gamma.py; this script only measures and reports, including
results unfavourable to HNCS.

Usage:
    python experiments/decision_report.py
"""

from __future__ import annotations

import argparse
import csv
import math
import platform
import numpy as np
from collections import defaultdict
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parents[1]

# Objectives compared in every pairing. Direction says whether lower is better.
OBJECTIVES = {
    "average_set_size": "lower",
    "average_tree_complexity": "lower",
    "extraneous_burden": "lower",
    "set_precision": "higher",
    "intersection_coverage": "higher",
    "missed_expert_mass": "lower",
    "whole_label_rate": "lower",
}

# Pairings that answer the questions the guidance actually poses.
PAIRINGS = [
    ("hncs", "flat", "Does the tree-aware family beat the flat baseline?"),
    ("hncs", "crsvp_r3", "Does HNCS beat the nearest published hierarchical baseline?"),
    ("crsvp_r3", "flat", "Does the published hierarchical baseline beat flat?"),
    ("aps_rand", "aps", "Does randomization change the score-family behaviour?"),
]

# A difference counts only if it is both statistically resolvable and not
# trivially small. Two MCSEs is the resolvability bar; 5% is the relevance bar.
SIGNIFICANCE_MCSE_MULTIPLE = 2.0
RELATIVE_THRESHOLD = 0.05


def _load(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load_runs(runs: Path) -> list[dict[str, str]]:
    """Load run-level rows from a single CSV or from a directory of blocks.

    The confirmatory grid is executed as one directory per (hierarchy,
    scenario) cell, so the default is to gather every block rather than
    require a manual concatenation step.
    """
    if runs.name.lower() == "all_runs.csv" or runs.resolve().name.lower() == "all_runs.csv":
        raise ValueError("F-02: all_runs.csv is not a decision input. Use complete per-cell blocks.")
    if runs.name.endswith(".partial.csv"):
        raise ValueError("Partial checkpoints cannot be used for a decision.")
    if runs.is_file():
        return _load(runs)
    if not runs.is_dir():
        raise SystemExit(f"{runs} is neither a file nor a directory")
    rows: list[dict[str, str]] = []
    for path in sorted(runs.glob("*/simulation_v2_runs.csv")):
        rows.extend(_load(path))
    if not rows:
        raise SystemExit(
            f"No */simulation_v2_runs.csv found under {runs}. Partial "
            "checkpoints are ignored on purpose: a decision must not be taken "
            "on an incomplete block."
        )
    return rows


def validate_runs(
    rows: Sequence[dict[str, str]], expected_repetitions: int = 200,
    seed_offset: int = 0,
) -> None:
    """Fail before writing a conclusion when pairing or experiment settings differ.

    Filename checks alone miss renamed pooled files. Validate every method,
    including ablations, before dictionaries keyed by seed can discard rows.
    The default seed contract is the locked WP3 confirmatory stream.
    """
    if expected_repetitions < 2 or seed_offset < 0:
        raise ValueError("Require at least two paired repetitions and nonnegative seed offset")
    if not rows:
        raise ValueError("No run-level rows")
    expected_seeds = set(range(seed_offset, seed_offset + expected_repetitions))
    seeds: dict[tuple[str, str, str], set[int]] = defaultdict(set)
    settings: dict[tuple[str, str, str], tuple[str, ...]] = {}
    roles: dict[tuple[str, str], dict[str, str]] = defaultdict(dict)
    common = None
    signature_fields = ("family", "calibration_mode", "gamma", "max_complexity",
                        "randomize", "grid_size", "raps_lambda", "k_reg",
                        "method_seed", "mc_samples", "n_labels", "tree_shape", "is_ood")
    for row in rows:
        cell = (row["hierarchy"], row["scenario"])
        key = (*cell, row["method"])
        numeric_seed = float(row["seed"])
        if not math.isfinite(numeric_seed) or not numeric_seed.is_integer():
            raise ValueError(f"Invalid seed in {key}")
        seed = int(numeric_seed)
        if seed in seeds[key]:
            raise ValueError(f"Duplicate method/seed row: {key}, seed={seed}")
        seeds[key].add(seed)
        condition = tuple(float(row[field]) for field in
                          ("alpha", "delta", "n_calibration", "n_test"))
        if any(not math.isfinite(value) for value in condition):
            raise ValueError("Experiment settings must be finite")
        if common is None:
            common = condition
        elif common != condition:
            raise ValueError("Mixed risk levels or calibration/test sizes in decision input")
        signature = tuple(str(row.get(field, "")) for field in signature_fields)
        if key in settings and settings[key] != signature:
            raise ValueError(f"Method settings change across seeds: {key}")
        settings[key] = signature
        role = _method_role(row)
        if role is not None:
            previous = roles[cell].setdefault(role, row["method"])
            if previous != row["method"]:
                raise ValueError(f"Multiple methods map to role {role} in {cell}")
        for metric in OBJECTIVES:
            if not math.isfinite(float(row[metric])):
                raise ValueError(f"Decision metric {metric} must be finite: {key}")
    for key, actual in seeds.items():
        if actual != expected_seeds:
            raise ValueError(
                f"Incomplete or mixed seed stream for {key}: got {len(actual)}, "
                f"expected {expected_repetitions} seeds starting at {seed_offset}"
            )
    for cell in {(key[0], key[1]) for key in seeds}:
        missing = {"hncs", "flat", "crsvp_r3"} - roles[cell].keys()
        if missing:
            raise ValueError(f"Missing decision roles in {cell}: {sorted(missing)}")


def _method_role(row: dict[str, str]) -> str | None:
    """Map a method name onto the role used in PAIRINGS."""
    if row["calibration_mode"] != "dual":
        return None
    family = row["family"]
    randomized = str(row.get("randomize", "False")).lower() == "true"
    if family == "hncs":
        return "hncs"
    if family == "flat":
        return "flat"
    if family == "crsvp":
        return f"crsvp_r{int(float(row['max_complexity']))}"
    if family in ("aps", "raps"):
        return f"{family}_rand" if randomized else family
    return None


def _paired_difference(
    left: dict[int, float], right: dict[int, float]
) -> tuple[float, float, int]:
    """Mean difference (left - right) over shared seeds, with its MCSE."""
    shared = sorted(set(left) & set(right))
    if not shared:
        return float("nan"), float("nan"), 0
    diffs = [left[seed] - right[seed] for seed in shared]
    n = len(diffs)
    mean = sum(diffs) / n
    if n < 2:
        return mean, float("nan"), n
    variance = sum((d - mean) ** 2 for d in diffs) / (n - 1)
    return mean, math.sqrt(variance / n), n


def _verdict(mean: float, mcse: float, baseline: float, direction: str) -> str:
    """Classify one objective as better, worse, or indistinguishable."""
    if not math.isfinite(mean) or not math.isfinite(mcse):
        return "unknown"
    if mean == 0.0:
        # The two methods scored identically on every paired seed. Without this
        # guard the fallback below reads `0.0 < 0` as "not improved" and calls a
        # zero difference a regression, which is how a metric both methods leave
        # at zero (whole_label_rate) once flipped a whole cell to "harmful".
        return "indistinguishable"
    if mcse > 0 and abs(mean) < SIGNIFICANCE_MCSE_MULTIPLE * mcse:
        return "indistinguishable"
    if baseline > 0 and abs(mean) / abs(baseline) < RELATIVE_THRESHOLD:
        return "negligible"
    improved = mean < 0 if direction == "lower" else mean > 0
    return "better" if improved else "worse"


def _cell_decision(verdicts: dict[str, str]) -> str:
    """Apply Table 10 to a single (hierarchy, scenario) cell for HNCS vs flat."""
    inflates = verdicts.get("average_set_size") == "worse"
    burden_up = verdicts.get("extraneous_burden") == "worse"
    precision_down = verdicts.get("set_precision") == "worse"
    whole_label_up = verdicts.get("whole_label_rate") == "worse"
    complexity_down = verdicts.get("average_tree_complexity") == "better"
    size_down = verdicts.get("average_set_size") == "better"

    if (size_down or complexity_down) and not (inflates or burden_up or precision_down):
        return "beneficial"
    if inflates or burden_up or precision_down or whole_label_up:
        if complexity_down:
            return "complexity_only"
        return "harmful"
    return "neutral"


# Objectives that decide whether one family beats another. Tree complexity
# alone must never carry the verdict: the report is explicit that it has to be
# read together with set size, extraneous burden and precision.
DOMINANCE_METRICS = (
    "average_set_size",
    "average_tree_complexity",
    "extraneous_burden",
    "set_precision",
)


def _overall_verdict(beneficial: int, harmful: int, total: int) -> str:
    """Map the per-cell tally onto Table 10.

    The ordering matters. A method that helps in some cells and hurts in none
    is the "conditional policy" row, not the "nothing to see" row: benefit
    confined to pre-specified hard cases is a real finding, not an absence of
    one.
    """
    if harmful and harmful >= beneficial:
        return "flat_primary"
    if beneficial == total and total > 0:
        return "keep_primary"
    if beneficial:
        return "conditional"
    return "no_difference"


def _beats_baseline(verdicts: dict[str, str]) -> str:
    """Pareto test: better on some objective, worse on none.

    Anything weaker would let a single improved metric license an algorithmic
    contribution claim while the method regressed elsewhere.
    """
    relevant = [verdicts.get(metric, "unknown") for metric in DOMINANCE_METRICS]
    if any(verdict == "worse" for verdict in relevant):
        return "no"
    if any(verdict == "better" for verdict in relevant):
        return "yes"
    return "indistinguishable"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--runs", type=Path,
        default=ROOT / "results" / "confirmatory",
        help="A run-level CSV, or a directory holding one block per "
             "(hierarchy, scenario) cell.",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "results" / "confirmatory"
    )
    parser.add_argument("--expected-repetitions", type=int, default=200,
                        help="Expected complete seed count in every method/cell (locked WP3: 200).")
    parser.add_argument("--seed-offset", type=int, default=0)
    args = parser.parse_args()
    print(f"Runtime: Python {platform.python_version()}; NumPy {np.__version__}")

    rows = load_runs(args.runs)
    validate_runs(rows, args.expected_repetitions, args.seed_offset)
    if (args.expected_repetitions, args.seed_offset) != (200, 0):
        official = (ROOT / "results" / "confirmatory").resolve()
        if args.output_dir.resolve().is_relative_to(official):
            raise ValueError("Exploratory seed settings require an output outside results/confirmatory")
        print("EXPLORATORY: seed settings differ from the locked confirmatory stream.")

    # values[(hierarchy, scenario, role, metric)][seed] = value
    values: dict[tuple[str, str, str, str], dict[int, float]] = defaultdict(dict)
    for row in rows:
        role = _method_role(row)
        if role is None:
            continue
        seed = int(float(row["seed"]))
        for metric in OBJECTIVES:
            values[(row["hierarchy"], row["scenario"], role, metric)][seed] = float(
                row[metric]
            )

    cells = sorted({(key[0], key[1]) for key in values})
    roles = sorted({key[2] for key in values})

    comparison_rows: list[dict[str, Any]] = []
    decisions: list[dict[str, Any]] = []

    for hierarchy, scenario in cells:
        for left_role, right_role, question in PAIRINGS:
            if left_role not in roles or right_role not in roles:
                continue
            verdicts: dict[str, str] = {}
            for metric, direction in OBJECTIVES.items():
                left = values.get((hierarchy, scenario, left_role, metric), {})
                right = values.get((hierarchy, scenario, right_role, metric), {})
                mean, mcse, n = _paired_difference(left, right)
                if n == 0:
                    continue
                baseline = sum(right.values()) / len(right)
                verdict = _verdict(mean, mcse, baseline, direction)
                verdicts[metric] = verdict
                comparison_rows.append({
                    "hierarchy": hierarchy,
                    "scenario": scenario,
                    "comparison": f"{left_role}_minus_{right_role}",
                    "question": question,
                    "metric": metric,
                    "better_when": direction,
                    "n_paired": n,
                    "baseline_mean": round(baseline, 6),
                    "mean_difference": round(mean, 6),
                    "mcse": round(mcse, 6) if math.isfinite(mcse) else "",
                    "relative_change_pct": (
                        round(100.0 * mean / baseline, 4) if baseline else ""
                    ),
                    "verdict": verdict,
                })
            if (left_role, right_role) == ("hncs", "flat"):
                decisions.append({
                    "hierarchy": hierarchy,
                    "scenario": scenario,
                    "hncs_vs_flat": _cell_decision(verdicts),
                    **{f"verdict_{m}": verdicts.get(m, "unknown") for m in OBJECTIVES},
                })

    # Whether HNCS beats the nearest published hierarchical baseline anywhere.
    crsvp_verdicts: dict[tuple[str, str], dict[str, str]] = defaultdict(dict)
    for row in comparison_rows:
        if row["comparison"] != "hncs_minus_crsvp_r3":
            continue
        key = (row["hierarchy"], row["scenario"])
        crsvp_verdicts[key][row["metric"]] = row["verdict"]
    for decision in decisions:
        key = (decision["hierarchy"], decision["scenario"])
        decision["hncs_vs_crsvp_r3"] = _beats_baseline(crsvp_verdicts.get(key, {}))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    _write(args.output_dir / "paired_comparisons.csv", comparison_rows)
    _write(args.output_dir / "decision_table.csv", decisions)

    _print_summary(decisions)


def _write(path: Path, rows: Sequence[dict[str, Any]]) -> None:
    if not rows:
        return
    columns = list(rows[0])
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {path} ({len(rows)} rows)")


def _print_summary(decisions: Sequence[dict[str, Any]]) -> None:
    if not decisions:
        return
    print("\nHNCS vs flat dual-risk, per cell:")
    tally: dict[str, int] = defaultdict(int)
    for decision in decisions:
        verdict = decision["hncs_vs_flat"]
        tally[verdict] += 1
        print(
            f"  {decision['hierarchy']:>16s} / {decision['scenario']:<20s} "
            f"{verdict:<16s} (vs CRSVP-3: {decision['hncs_vs_crsvp_r3']})"
        )

    total = len(decisions)
    beneficial = tally.get("beneficial", 0)
    harmful = tally.get("harmful", 0) + tally.get("complexity_only", 0)
    print(f"\n  beneficial {beneficial}/{total}, harmful-or-complexity-only {harmful}/{total}")

    verdict = _overall_verdict(beneficial, harmful, total)
    messages = {
        "keep_primary": "  Keep HNCS as the primary method.",
        "conditional": (
            "  HNCS is conditionally beneficial. Keep it as a variant or a\n"
            "  conditional policy, scoped to the cells where it helps, and\n"
            "  report every cell including the unfavourable ones."
        ),
        "flat_primary": (
            "  Use flat dual-risk as the primary method and report HNCS as a\n"
            "  negative result."
        ),
        "no_difference": (
            "  No resolvable difference; flat dual-risk is the simpler choice."
        ),
    }
    print("\nTable 10 reading:")
    print(messages[verdict])

    if verdict == "conditional":
        helped = sorted(
            {d["scenario"] for d in decisions if d["hncs_vs_flat"] == "beneficial"}
        )
        print(f"  Scenarios where HNCS helps: {', '.join(helped)}")

    never_beats = all(d["hncs_vs_crsvp_r3"] != "yes" for d in decisions)
    if never_beats:
        print(
            "  HNCS does not beat the nearest published hierarchical baseline "
            "in any cell: do not claim an algorithmic contribution for HNCS."
        )


if __name__ == "__main__":
    main()
