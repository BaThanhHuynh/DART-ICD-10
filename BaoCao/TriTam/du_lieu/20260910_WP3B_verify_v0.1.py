"""Reproducible smoke/provenance audit; never writes the of-record decision."""
from __future__ import annotations
import csv
import hashlib
import json
import math
import os
from datetime import datetime
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiments.decision_report import load_runs, validate_runs


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("PASS:", message)


def main():
    smoke = ROOT / "results" / "wp3b_smoke_20260910"
    rows = load_runs(smoke)
    validate_runs(rows, expected_repetitions=2, seed_offset=800000)
    check(len(rows) == 12 * 2 * 19, "12 cells x 2 paired seeds x 19 methods; full streams, no duplicates")
    locked = json.loads((ROOT / "governance" / "LOCKED_PARAMETERS.json").read_text(encoding="utf-8"))
    for row in rows:
        if row["family"] == "hncs":
            check_gamma = locked["selected_gamma"][row["hierarchy"] + "|" + row["scenario"]]["gamma"]
            assert float(row["gamma"]) == check_gamma
    print("PASS: every HNCS gamma matches LOCKED_PARAMETERS; validation not rerun")
    for block in sorted(smoke.glob("*/run_metadata.json")):
        metadata = json.loads(block.read_text(encoding="utf-8"))
        assert len(metadata["git_commit"]) == 40 and metadata["git_dirty"] is True
        start = datetime.fromisoformat(metadata["started_at_utc"])
        end = datetime.fromisoformat(metadata["finished_at_utc"])
        assert start.utcoffset().total_seconds() == end.utcoffset().total_seconds() == 0
        assert end >= start and metadata["elapsed_seconds"] > 0
        assert metadata["total_rows"] == 38 and metadata["seed_offset"] == 800000
        assert metadata["n_test"] == 30 and metadata["n_calibration_values"] == [30]
        assert metadata["repetitions"] == 2 and len(metadata["method_specs"]) == 19
        for source, digest in metadata["source_sha256"].items():
            assert hashlib.sha256((ROOT / source).read_bytes()).hexdigest() == digest, source
        assert hashlib.sha256(Path(metadata["config"]).read_bytes()).hexdigest() == metadata["config_sha256"]
    print("PASS: all 12 metadata files have real commit/dirty state, UTC timing, effective args and matching source/config hashes")
    for path in (ROOT / "results" / "combined" / "all_runs.csv", smoke):
        try:
            validate_runs(load_runs(path))
        except ValueError as exc:
            print(f"PASS: default decision rejects {path.name}: {exc}")
        else:
            raise AssertionError("Unsafe input unexpectedly accepted")
    for config_path in sorted((ROOT / "configs" / "wp3b").glob("*.json")):
        config = json.loads(config_path.read_text(encoding="utf-8"))
        assert (config["repetitions"], config["seed_offset"], config["n_calibration"], config["n_test"]) == (200, 0, 150, 300)
    print("PASS: review configs retain 200 seeds / n_cal=150 / n_test=300; smoke uses explicit overrides")

    official = ROOT / "results" / "confirmatory"
    replay = ROOT / "results" / "scratch" / "wp3b_decision_check"
    with (official / "decision_table.csv").open(encoding="utf-8", newline="") as handle:
        original_decisions = list(csv.DictReader(handle))
    with (replay / "decision_table.csv").open(encoding="utf-8", newline="") as handle:
        replay_decisions = list(csv.DictReader(handle))
    check(original_decisions == replay_decisions,
          "all fields of the 12 of-record decision rows reproduce exactly in scratch")
    print("INFO: CSV byte equality is not required: repository LF versus writer CRLF on Windows")
    with (replay / "paired_comparisons.csv").open(encoding="utf-8", newline="") as handle:
        paired = list(csv.DictReader(handle))
    check(len(paired) == 336 and all(int(r["n_paired"]) == 200 for r in paired),
          "all 336 original comparisons retain n_paired=200")
    with (official / "paired_comparisons.csv").open(encoding="utf-8", newline="") as handle:
        original_paired = list(csv.DictReader(handle))
    changed = [(i, field, old[field], new[field]) for i, (old, new) in enumerate(zip(original_paired, paired))
               for field in old if old[field] != new[field]]
    assert all(field == "baseline_mean" and abs(float(a) - float(b)) <= 1.000001e-6
               for _, field, a, b in changed)
    print("INFO: original comparison rounding differences (existing F-01):", changed)

    # Run the HEAD implementation from a temporary snapshot, independent of
    # the editable checkout, on one of the same smoke datasets.
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    with tempfile.TemporaryDirectory(prefix="dart_wp3b_legacy_") as temporary:
        legacy = Path(temporary)
        files = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", revision,
                                         "dart_icd_v2", "experiments/run_v2.py", "configs/scenarios.json"],
                                        cwd=ROOT, text=True).splitlines()
        for file in files:
            if not (file.endswith(".py") or file.endswith(".json")):
                continue
            target = legacy / file
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(subprocess.check_output(["git", "show", f"{revision}:{file}"], cwd=ROOT))
        config = json.loads((ROOT / "configs/confirmatory/unbalanced_30__high_ambiguity.json").read_text(encoding="utf-8"))
        script = '''import json
from experiments.run_v2 import _scenario_objects, _task_worker
config = json.load(open("input.json", encoding="utf-8"))
scenario = _scenario_objects(config["scenarios"])["high_ambiguity"].__dict__.copy()
scenario.pop("name")
task = dict(n_labels=30, shape="unbalanced", scenario="high_ambiguity", scenario_values=scenario,
            methods=config["methods"], seed=800000, n_calibration=30, n_test=30, alpha=.1, delta=.2)
json.dump(_task_worker(task), open("legacy_rows.json", "w", encoding="utf-8"))
'''
        (legacy / "input.json").write_text(json.dumps(config), encoding="utf-8")
        (legacy / "check_legacy.py").write_text(script, encoding="utf-8")
        subprocess.run([sys.executable, str(legacy / "check_legacy.py")], cwd=legacy,
                       env={**os.environ, "PYTHONHASHSEED": "0", "PYTHONIOENCODING": "utf-8"},
                       check=True, timeout=120)
        old_rows = json.loads((legacy / "legacy_rows.json").read_text(encoding="utf-8"))
        current = {r["method"]: r for r in rows if r["hierarchy"] == "unbalanced_30"
                   and r["scenario"] == "high_ambiguity" and int(r["seed"]) == 800000}
        for old in old_rows:
            new = current[old["method"]]
            for field, value in old.items():
                if isinstance(value, bool):
                    assert str(value) == new[field], (old["method"], field)
                elif isinstance(value, (int, float)):
                    actual = float(new[field])
                    assert value == actual or math.isnan(value) and math.isnan(actual), (old["method"], field, value, actual)
                else:
                    assert value == new[field], (old["method"], field)
        print(f"PASS: all legacy columns of 14 existing methods match HEAD {revision} exactly on the same dataset")


if __name__ == "__main__":
    main()
