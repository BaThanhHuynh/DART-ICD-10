from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dart_icd_v2.analysis import summarize, pareto_frontier

METRICS = [
    "intersection_coverage", "missed_expert_mass", "average_set_size",
    "average_tree_complexity", "acceptable_recall", "set_precision",
    "extraneous_burden", "whole_label_rate", "macro_intersection_coverage",
    "worst_label_coverage", "coverage_freq_common", "coverage_freq_medium",
    "coverage_freq_rare", "calibrated_index",
]
GROUP_KEYS = [
    "scenario", "hierarchy", "n_labels", "tree_shape", "method", "family",
    "calibration_mode", "gamma", "n_calibration", "n_test", "alpha", "delta", "is_ood",
]


def write_csv(path: Path, rows):
    if not rows:
        return
    columns = sorted({key for row in rows for key in row})
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader(); writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    paths = sorted(args.input_root.glob("shard_*/simulation_v2_runs.csv"))
    if not paths:
        raise FileNotFoundError("No shard_*/simulation_v2_runs.csv files found")
    rows = []
    for path in paths:
        with path.open("r", encoding="utf-8") as handle:
            rows.extend(csv.DictReader(handle))
    args.output.mkdir(parents=True, exist_ok=True)
    write_csv(args.output / "simulation_v2_runs.csv", rows)
    summary = summarize(rows, GROUP_KEYS, METRICS)
    write_csv(args.output / "simulation_v2_summary.csv", summary)
    primary = [row for row in summary if float(row["alpha"]) == 0.10 and float(row["delta"]) == 0.20]
    pareto = pareto_frontier(primary, "average_set_size_mean", "average_tree_complexity_mean", ["scenario", "hierarchy", "alpha", "delta"])
    write_csv(args.output / "pareto_frontier.csv", pareto)
    print(f"Merged {len(paths)} shards and {len(rows)} method rows")

if __name__ == "__main__":
    main()
