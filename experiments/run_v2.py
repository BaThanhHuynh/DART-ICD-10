from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dart_icd_v2.analysis import pareto_frontier, summarize
from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from dart_icd_v2.simulation import (
    MethodSpec, Scenario, build_case_sequences, generate_cases, _extra_metrics,
)
from dart_icd_v2.core import calibrate_dual_risk, evaluate_predictions

METRICS = [
    "intersection_coverage", "missed_expert_mass", "average_set_size",
    "average_tree_complexity", "acceptable_recall", "set_precision",
    "extraneous_burden", "whole_label_rate", "macro_intersection_coverage",
    "worst_label_coverage", "coverage_freq_common", "coverage_freq_medium",
    "coverage_freq_rare", "coverage_ambiguity_single",
    "coverage_ambiguity_within_block", "coverage_ambiguity_within_chapter",
    "coverage_ambiguity_cross_chapter", "calibrated_index",
]


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _scenario_objects(names: list[str]) -> dict[str, Scenario]:
    raw = _load_json(ROOT / "configs" / "scenarios.json")
    output = {}
    for name in names:
        if name not in raw:
            raise KeyError(f"Unknown scenario {name}")
        values = dict(raw[name])
        for key in ["support_size_probs", "ambiguity_relation_probs"]:
            if key in values:
                values[key] = tuple(float(x) for x in values[key])
        output[name] = Scenario(name=name, **values)
    return output


def _method_objects(raw_methods: list[dict[str, Any]]) -> list[MethodSpec]:
    return [MethodSpec(**method) for method in raw_methods]


def _task_worker(task: dict[str, Any]) -> list[dict[str, Any]]:
    spec = build_synthetic_hierarchy(task["n_labels"], task["shape"])
    scenario_values = dict(task["scenario_values"])
    for key in ["support_size_probs", "ambiguity_relation_probs"]:
        scenario_values[key] = tuple(scenario_values[key])
    scenario = Scenario(name=task["scenario"], **scenario_values)
    methods = [MethodSpec(**values) for values in task["methods"]]
    rng = np.random.default_rng(task["seed"])
    calibration_cases = generate_cases(spec, task["n_calibration"], scenario, rng, split="calibration")
    test_cases = generate_cases(spec, task["n_test"], scenario, rng, split="test")

    # Cache nested families and their dual-risk calibration. Ablations that use
    # the same family differ only in which calibrated index is selected.
    cache: dict[tuple[Any, ...], tuple[list[tuple[frozenset[str], ...]], list[tuple[frozenset[str], ...]], Any]] = {}
    rows: list[dict[str, Any]] = []
    for method in methods:
        key = (
            method.family, method.gamma, method.grid_size, method.raps_lambda,
            method.k_reg, method.max_complexity, method.randomize, method.seed,
        )
        if key not in cache:
            cal_sequences = build_case_sequences(
                spec, calibration_cases, method, "calibration"
            )
            calibration = calibrate_dual_risk(
                cal_sequences,
                [case.supported for case in calibration_cases],
                [case.plausibility for case in calibration_cases],
                spec.hierarchy.leaf_labels,
                alpha=task["alpha"], delta=task["delta"],
            )
            test_sequences = build_case_sequences(spec, test_cases, method, "test")
            cache[key] = (cal_sequences, test_sequences, calibration)
        _, test_sequences, calibration = cache[key]
        if method.calibration_mode == "dual":
            index = calibration.t_final
        elif method.calibration_mode == "intersection":
            index = calibration.t_intersection
        elif method.calibration_mode == "mass":
            index = calibration.t_mass
        else:
            raise ValueError(method.calibration_mode)
        predictions = [frozenset(sequence[index]) for sequence in test_sequences]
        metrics = evaluate_predictions(
            predictions,
            [case.supported for case in test_cases],
            [case.plausibility for case in test_cases],
            spec.hierarchy,
        )
        metrics.update(_extra_metrics(predictions, test_cases))
        row = dict(metrics)
        row.update({
            "method": method.name,
            "family": method.family,
            "calibration_mode": method.calibration_mode,
            "gamma": method.gamma,
            "max_complexity": float(method.max_complexity),
            "randomize": bool(method.randomize),
            "calibrated_index": float(index),
            "t_intersection": float(calibration.t_intersection),
            "t_mass": float(calibration.t_mass),
            "t_final": float(calibration.t_final),
            "scenario": task["scenario"],
            "hierarchy": spec.name,
            "n_labels": task["n_labels"],
            "tree_shape": task["shape"],
            "seed": task["seed"],
            "n_calibration": task["n_calibration"],
            "n_test": task["n_test"],
            "alpha": task["alpha"],
            "delta": task["delta"],
            "is_ood": int(scenario.model_mode_cal != scenario.model_mode_test or scenario.temperature_cal != scenario.temperature_test),
        })
        rows.append(row)
    return rows


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    columns = sorted({key for row in rows for key in row})
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def _plot(summary_rows: list[dict[str, Any]], output_dir: Path) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return

    # Pareto plots for each scenario/hierarchy at primary risk levels.
    selected = [row for row in summary_rows if float(row["alpha"]) == 0.10 and float(row["delta"]) == 0.20]
    keys = sorted({(str(r["scenario"]), str(r["hierarchy"])) for r in selected})
    for scenario, hierarchy in keys:
        subset = [r for r in selected if r["scenario"] == scenario and r["hierarchy"] == hierarchy]
        if not subset:
            continue
        plt.figure(figsize=(7.5, 5.2))
        for row in subset:
            x = float(row["average_set_size_mean"])
            y = float(row["average_tree_complexity_mean"])
            plt.scatter(x, y, s=55)
            plt.annotate(str(row["method"]), (x, y), xytext=(4, 4), textcoords="offset points", fontsize=7)
        plt.xlabel("Average set size")
        plt.ylabel("Average tree complexity")
        plt.title(f"Pareto view: {scenario} / {hierarchy}")
        plt.tight_layout()
        plt.savefig(output_dir / f"pareto_{scenario}_{hierarchy}.png", dpi=170)
        plt.close()

    # Risk overview for flat_dual, a middle HNCS, APS and RAPS.
    methods = ["flat_dual", "hncs_g2.0_dual", "aps_dual", "raps_dual"]
    subset = [r for r in selected if r["method"] in methods]
    if subset:
        labels = sorted({f"{r['scenario']}|{r['hierarchy']}" for r in subset})
        fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
        x = np.arange(len(labels))
        for method in methods:
            mapping = {f"{r['scenario']}|{r['hierarchy']}": r for r in subset if r["method"] == method}
            y_cov = [float(mapping[label]["intersection_coverage_mean"]) if label in mapping else np.nan for label in labels]
            y_mass = [float(mapping[label]["missed_expert_mass_mean"]) if label in mapping else np.nan for label in labels]
            axes[0].plot(x, y_cov, marker="o", label=method)
            axes[1].plot(x, y_mass, marker="o", label=method)
        axes[0].axhline(0.90, linestyle="--", linewidth=1)
        axes[1].axhline(0.20, linestyle="--", linewidth=1)
        axes[0].set_ylabel("Intersection coverage")
        axes[1].set_ylabel("Missed expert mass")
        axes[1].set_xticks(x, labels, rotation=55, ha="right")
        axes[0].legend(ncol=2)
        fig.tight_layout()
        fig.savefig(output_dir / "risk_overview.png", dpi=170)
        plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run DART-ICD Simulation v2")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "validation.json")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "validation")
    parser.add_argument("--repetitions", type=int, default=None)
    parser.add_argument("--workers", type=int, default=None)
    parser.add_argument("--n-calibration", type=int, default=None)
    parser.add_argument("--n-test", type=int, default=None)
    parser.add_argument(
        "--seed-offset", type=int, default=None,
        help="Shift the dataset seed stream. Use a disjoint offset for "
             "validation runs so gamma is never selected on confirmatory data.",
    )
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--n-shards", type=int, default=1)
    parser.add_argument("--checkpoint-every", type=int, default=10)
    args = parser.parse_args()

    config = _load_json(args.config)
    repetitions = args.repetitions or int(config.get("repetitions", 10))
    workers = args.workers or int(config.get("workers", max(1, os.cpu_count() or 1)))
    n_test = args.n_test or int(config.get("n_test", 300))
    # Disjoint seed streams keep gamma selection off the confirmatory data.
    # Section 5.4 of the project guidance forbids selecting gamma on the data
    # used for the final comparison.
    seed_offset = args.seed_offset if args.seed_offset is not None else int(config.get("seed_offset", 0))
    if args.n_calibration:
        n_cal_values = [args.n_calibration]
    elif "n_calibration_values" in config:
        n_cal_values = [int(x) for x in config["n_calibration_values"]]
    else:
        n_cal_values = [int(config.get("n_calibration", 150))]

    scenarios = _scenario_objects(list(config["scenarios"]))
    methods = _method_objects(list(config["methods"]))
    methods_raw = [method.__dict__ for method in methods]

    tasks = []
    for hierarchy in config["hierarchies"]:
        for scenario_name, scenario in scenarios.items():
            scenario_values = scenario.__dict__.copy()
            scenario_values.pop("name")
            for n_calibration in n_cal_values:
                for alpha in config["alpha_values"]:
                    for delta in config["delta_values"]:
                        for seed in range(seed_offset, seed_offset + repetitions):
                            tasks.append({
                                "n_labels": int(hierarchy["n_labels"]),
                                "shape": str(hierarchy["shape"]),
                                "scenario": scenario_name,
                                "scenario_values": scenario_values,
                                "methods": methods_raw,
                                "seed": seed,
                                "n_calibration": n_calibration,
                                "n_test": n_test,
                                "alpha": float(alpha),
                                "delta": float(delta),
                            })

    if args.n_shards < 1 or not 0 <= args.shard_index < args.n_shards:
        raise ValueError("Require 0 <= shard-index < n-shards")
    total_before_sharding = len(tasks)
    tasks = [task for index, task in enumerate(tasks) if index % args.n_shards == args.shard_index]

    args.output.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    print(
        f"Running shard {args.shard_index + 1}/{args.n_shards}: "
        f"{len(tasks)} of {total_before_sharding} paired datasets, "
        f"{len(methods)} methods each, workers={workers}"
    )
    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(_task_worker, task) for task in tasks]
        for index, future in enumerate(as_completed(futures), start=1):
            rows.extend(future.result())
            if args.checkpoint_every > 0 and index % args.checkpoint_every == 0:
                _write_csv(args.output / "simulation_v2_runs.partial.csv", rows)
            if index % max(1, len(tasks) // 20) == 0 or index == len(tasks):
                print(f"Completed {index}/{len(tasks)} datasets")

    _write_csv(args.output / "simulation_v2_runs.csv", rows)
    partial = args.output / "simulation_v2_runs.partial.csv"
    if partial.exists():
        partial.unlink()
    group_keys = ["scenario", "hierarchy", "n_labels", "tree_shape", "method", "family", "calibration_mode", "gamma", "max_complexity", "randomize", "n_calibration", "n_test", "alpha", "delta", "is_ood"]
    summary_rows = summarize(rows, group_keys, METRICS)
    _write_csv(args.output / "simulation_v2_summary.csv", summary_rows)

    primary = [row for row in summary_rows if float(row["alpha"]) == 0.10 and float(row["delta"]) == 0.20]
    pareto = pareto_frontier(
        primary,
        x="average_set_size_mean",
        y="average_tree_complexity_mean",
        group_keys=["scenario", "hierarchy", "alpha", "delta"],
    )
    _write_csv(args.output / "pareto_frontier.csv", pareto)
    _plot(summary_rows, args.output)

    metadata = {
        "config": str(args.config),
        "paired_datasets": len(tasks),
        "methods": len(methods),
        "total_rows": len(rows),
        "repetitions": repetitions,
        "seed_offset": seed_offset,
        "workers": workers,
        "n_test": n_test,
        "n_calibration_values": n_cal_values,
        "shard_index": args.shard_index,
        "n_shards": args.n_shards,
        "total_paired_datasets_before_sharding": total_before_sharding,
    }
    with (args.output / "run_metadata.json").open("w", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2)
    print(f"Wrote results to {args.output}")


if __name__ == "__main__":
    main()
