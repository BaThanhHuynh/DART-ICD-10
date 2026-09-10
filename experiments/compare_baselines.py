"""Paired supplementary estimates against flat dual, without a keep/drop verdict.

Reads complete per-cell blocks. The primary decision rules remain in
decision_report.py; risk-specific CP comparators must not masquerade as dual CRC.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.decision_report import OBJECTIVES, _paired_difference, _write, load_runs, validate_runs


def compare(rows, expected_repetitions=200, seed_offset=0):
    validate_runs(rows, expected_repetitions, seed_offset)
    cells = defaultdict(lambda: defaultdict(dict))
    for row in rows:
        cells[row["hierarchy"], row["scenario"]][row["method"]][int(float(row["seed"]))] = row
    output = []
    for (hierarchy, scenario), methods in sorted(cells.items()):
        flat_names = [name for name, runs in methods.items()
                      if next(iter(runs.values()))["family"] == "flat"
                      and next(iter(runs.values()))["calibration_mode"] == "dual"]
        if len(flat_names) != 1:
            raise ValueError(f"Require exactly one flat dual baseline in {hierarchy}/{scenario}")
        baseline = flat_names[0]
        for method, runs in sorted(methods.items()):
            if method == baseline:
                continue
            first = next(iter(runs.values()))
            for metric in OBJECTIVES:
                left = {seed: float(row[metric]) for seed, row in runs.items()}
                right = {seed: float(row[metric]) for seed, row in methods[baseline].items()}
                mean, mcse, n = _paired_difference(left, right)
                output.append(dict(hierarchy=hierarchy, scenario=scenario, method=method,
                                   baseline=baseline, calibration_mode=first["calibration_mode"],
                                   metric=metric, n_paired=n, mean_difference=mean, mcse=mcse,
                                   baseline_mean=sum(right.values()) / n,
                                   analysis_status="exploratory" if (expected_repetitions, seed_offset) != (200, 0)
                                   else "supplementary_estimates_pending_scientific_review"))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--expected-repetitions", type=int, default=200)
    parser.add_argument("--seed-offset", type=int, default=0)
    args = parser.parse_args()
    if args.output_dir.resolve().is_relative_to((ROOT / "results" / "confirmatory").resolve()):
        raise ValueError("Supplementary estimates require their own output directory")
    result = compare(load_runs(args.runs), args.expected_repetitions, args.seed_offset)
    sources = [args.runs] if args.runs.is_file() else sorted(args.runs.glob("*/simulation_v2_runs.csv"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    _write(args.output_dir / "baseline_paired_comparisons.csv", result)
    metadata = dict(expected_repetitions=args.expected_repetitions, seed_offset=args.seed_offset,
                    sources={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
                    report_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    decision_source_sha256=hashlib.sha256((ROOT / "experiments" / "decision_report.py").read_bytes()).hexdigest())
    (args.output_dir / "comparison_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
