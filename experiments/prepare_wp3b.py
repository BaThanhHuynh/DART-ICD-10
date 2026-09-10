"""Prepare reviewable WP3B cell configs from the locked confirmatory grid.

Does not select gamma or run experiments. Existing destinations are refused.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADDITIONS = [
    {"name": "lac_dual", "family": "lac", "calibration_mode": "dual", "grid_size": 101},
    {"name": "set_min_cp", "family": "lac", "calibration_mode": "set_min_cp", "grid_size": 101},
    {"name": "partial_max_cp", "family": "lac", "calibration_mode": "partial_max_cp", "grid_size": 101},
    {"name": "mc_cp_m1", "family": "lac", "calibration_mode": "mc_cp", "grid_size": 101,
     "mc_samples": 1, "seed": 20260910},
    {"name": "mc_cp_m10", "family": "lac", "calibration_mode": "mc_cp", "grid_size": 101,
     "mc_samples": 10, "seed": 20260910},
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "configs" / "wp3b")
    args = parser.parse_args()
    locked = json.loads((ROOT / "governance" / "LOCKED_PARAMETERS.json").read_text(encoding="utf-8"))
    configs = []
    for cell, selection in sorted(locked["selected_gamma"].items()):
        hierarchy, scenario = cell.split("|")
        name = f"{hierarchy}__{scenario}.json"
        config = json.loads((ROOT / "configs" / "confirmatory" / name).read_text(encoding="utf-8"))
        for method in config["methods"]:
            if method["family"] == "hncs" and method["gamma"] != selection["gamma"]:
                raise ValueError(f"Gamma differs from the lock in {name}")
        config["methods"].extend(ADDITIONS)
        config["_wp3b_status"] = "implementation_for_review; supplementary confirmatory run not yet approved"
        config["_wp3b_spec"] = "BaoCao/TriTam/file_nop/20260910_WP3B_BASELINE_SPEC_v0.1.md"
        configs.append((args.output / name, config))
    if any(path.exists() for path, _ in configs):
        raise FileExistsError("WP3B destination configs already exist; inspect changes before replacing them")
    args.output.mkdir(parents=True, exist_ok=True)
    for path, config in configs:
        path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Prepared {path.name}: {len(config['methods'])} methods, gamma from lock")


if __name__ == "__main__":
    main()
