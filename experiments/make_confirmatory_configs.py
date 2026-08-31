"""Generate confirmatory configs from the locked gamma file.

One config is written per (hierarchy, scenario) cell, each carrying only the
gamma that was locked for that cell. Emitting the whole gamma grid into the
confirmatory run would leave the door open to picking a winner afterwards,
which section 5.4 of the project guidance forbids.

Run experiments/select_gamma.py first.

Usage:
    python experiments/make_confirmatory_configs.py
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "configs" / "confirmatory"

# Randomization seeds are fixed per cell so a run is reproducible.
RANDOMIZE_SEED = 20260901


def _methods(gamma: float) -> list[dict[str, Any]]:
    """Methods for one cell.

    Ablations reuse a family that is already built for the dual-risk method, so
    they cost almost nothing: only the calibrated index differs.
    """
    return [
        # Primary comparison, all at the same alpha and delta.
        {"name": "flat_dual", "family": "flat", "calibration_mode": "dual"},
        {"name": f"hncs_g{gamma}_dual", "family": "hncs", "calibration_mode": "dual", "gamma": gamma},
        {"name": "crsvp_r1_dual", "family": "crsvp", "calibration_mode": "dual", "max_complexity": 1},
        {"name": "crsvp_r3_dual", "family": "crsvp", "calibration_mode": "dual", "max_complexity": 3},
        {"name": "aps_dual", "family": "aps", "calibration_mode": "dual", "grid_size": 101},
        {"name": "raps_dual", "family": "raps", "calibration_mode": "dual", "grid_size": 101, "raps_lambda": 0.02, "k_reg": 5},
        # Randomized score families, to separate over-coverage caused by the
        # missing randomization term from over-coverage caused by dual risk.
        {"name": "aps_rand_dual", "family": "aps", "calibration_mode": "dual", "grid_size": 101, "randomize": True, "seed": RANDOMIZE_SEED},
        {"name": "raps_rand_dual", "family": "raps", "calibration_mode": "dual", "grid_size": 101, "raps_lambda": 0.02, "k_reg": 5, "randomize": True, "seed": RANDOMIZE_SEED},
        # Risk ablations: isolate the contribution of dual-risk calibration.
        {"name": "flat_intersection", "family": "flat", "calibration_mode": "intersection"},
        {"name": "flat_mass", "family": "flat", "calibration_mode": "mass"},
        {"name": f"hncs_g{gamma}_intersection", "family": "hncs", "calibration_mode": "intersection", "gamma": gamma},
        {"name": f"hncs_g{gamma}_mass", "family": "hncs", "calibration_mode": "mass", "gamma": gamma},
        {"name": "crsvp_r3_intersection", "family": "crsvp", "calibration_mode": "intersection", "max_complexity": 3},
        {"name": "crsvp_r3_mass", "family": "crsvp", "calibration_mode": "mass", "max_complexity": 3},
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--locked", type=Path, default=ROOT / "governance" / "LOCKED_PARAMETERS.json"
    )
    parser.add_argument("--repetitions", type=int, default=200)
    parser.add_argument("--n-calibration", type=int, default=150)
    parser.add_argument("--n-test", type=int, default=300)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    if not args.locked.exists():
        raise SystemExit(
            f"{args.locked} is missing. Run experiments/select_gamma.py first; "
            "confirmatory configs must not choose gamma themselves."
        )
    locked = json.loads(args.locked.read_text(encoding="utf-8"))
    detail = locked["selection_detail"]

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    written = []
    for key, entry in sorted(detail.items()):
        hierarchy_name = entry["hierarchy"]
        scenario = entry["scenario"]
        gamma = float(entry["gamma"])
        n_labels = int(hierarchy_name.split("_")[-1])
        shape = "unbalanced" if "unbalanced" in hierarchy_name else "balanced"

        config = {
            "_comment": (
                f"Confirmatory cell {key}. Gamma {gamma} was locked on the "
                f"validation seed stream (offset "
                f"{locked['validation_run']['seed_offset']}) before this run "
                "existed. Do not edit gamma here."
            ),
            "_locked_gamma_source": str(args.locked.relative_to(ROOT)).replace("\\", "/"),
            "hierarchies": [{"n_labels": n_labels, "shape": shape}],
            "scenarios": [scenario],
            "methods": _methods(gamma),
            "repetitions": args.repetitions,
            "seed_offset": 0,
            "n_calibration": args.n_calibration,
            "n_test": args.n_test,
            "alpha_values": [0.10],
            "delta_values": [0.20],
            "workers": args.workers,
        }
        path = OUTPUT_DIR / f"{hierarchy_name}__{scenario}.json"
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(config, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        written.append(path)

    print(f"Wrote {len(written)} confirmatory configs to {OUTPUT_DIR.relative_to(ROOT)}")
    for path in written:
        print(f"  {path.name}")


if __name__ == "__main__":
    main()
