"""Select the HNCS gamma on validation data and lock it before confirmatory runs.

Section 5.4 of the project guidance forbids selecting gamma on calibration or
test data. This script reads only the output of a validation run executed on a
disjoint seed stream, applies the pre-registered utility from the report's
section 11.1,

    U(C) = E|C| + lambda_T * E[R_T(C)] + lambda_E * E|C \\ A_sup|

(lower is better, ties broken toward the smaller gamma), and writes the winner
per (hierarchy, scenario) into governance/LOCKED_PARAMETERS.json.

Confirmatory configs are then generated from that file. They never re-select.

Usage:
    python experiments/select_gamma.py \\
        --summary results/validation_gamma/simulation_v2_summary.csv \\
        --output governance/LOCKED_PARAMETERS.json
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

# Pre-registered utility weights. The report gives the functional form but not
# the coefficients; equal weighting is the neutral choice and is reported as an
# assumption rather than tuned.
LAMBDA_TREE = 1.0
LAMBDA_EXTRANEOUS = 1.0

GAMMA_GRID = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]


def _utility(row: dict[str, str]) -> float:
    return (
        float(row["average_set_size_mean"])
        + LAMBDA_TREE * float(row["average_tree_complexity_mean"])
        + LAMBDA_EXTRANEOUS * float(row["extraneous_burden_mean"])
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--summary", type=Path,
        default=ROOT / "results" / "validation_gamma" / "simulation_v2_summary.csv",
    )
    parser.add_argument(
        "--metadata", type=Path,
        default=ROOT / "results" / "validation_gamma" / "run_metadata.json",
    )
    parser.add_argument(
        "--output", type=Path, default=ROOT / "governance" / "LOCKED_PARAMETERS.json"
    )
    args = parser.parse_args()

    with args.summary.open("r", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["family"] == "hncs"]
    if not rows:
        raise SystemExit(f"No HNCS rows found in {args.summary}")

    metadata: dict[str, Any] = {}
    if args.metadata.exists():
        metadata = json.loads(args.metadata.read_text(encoding="utf-8"))

    seed_offset = int(metadata.get("seed_offset", 0))
    if seed_offset == 0:
        raise SystemExit(
            "Refusing to lock gamma: the validation run reports seed_offset=0, "
            "which overlaps the confirmatory seed stream. Re-run the validation "
            "grid with a disjoint --seed-offset."
        )

    selections: dict[str, Any] = {}
    for row in rows:
        key = f"{row['hierarchy']}|{row['scenario']}"
        candidate = (_utility(row), float(row["gamma"]))
        current = selections.get(key)
        if current is None or candidate < (current["utility"], current["gamma"]):
            selections[key] = {
                "hierarchy": row["hierarchy"],
                "scenario": row["scenario"],
                "gamma": float(row["gamma"]),
                "utility": candidate[0],
                "average_set_size": float(row["average_set_size_mean"]),
                "average_tree_complexity": float(row["average_tree_complexity_mean"]),
                "extraneous_burden": float(row["extraneous_burden_mean"]),
            }

    payload = {
        "locked_on": date.today().isoformat(),
        "selection_rule": {
            "utility": "E|C| + lambda_T * E[R_T(C)] + lambda_E * E|C \\ A_sup|",
            "lambda_tree": LAMBDA_TREE,
            "lambda_extraneous": LAMBDA_EXTRANEOUS,
            "direction": "minimise",
            "tie_break": "smaller gamma",
            "gamma_grid": GAMMA_GRID,
        },
        "validation_run": {
            "summary_file": str(args.summary.relative_to(ROOT)).replace("\\", "/"),
            "summary_sha256": _sha256(args.summary),
            "seed_offset": seed_offset,
            "repetitions": metadata.get("repetitions"),
            "n_test": metadata.get("n_test"),
            "n_calibration_values": metadata.get("n_calibration_values"),
        },
        "confirmatory_seed_stream": "0..repetitions-1 (disjoint from the above)",
        "selected_gamma": {
            key: {
                "gamma": value["gamma"],
                "validation_utility": round(value["utility"], 6),
            }
            for key, value in sorted(selections.items())
        },
        "selection_detail": {key: selections[key] for key in sorted(selections)},
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)
        handle.write("\n")

    print(f"Locked gamma for {len(selections)} (hierarchy, scenario) cells -> {args.output}")
    for key in sorted(selections):
        entry = selections[key]
        print(f"  {key:38s} gamma={entry['gamma']:<5} U={entry['utility']:.4f}")


if __name__ == "__main__":
    main()
