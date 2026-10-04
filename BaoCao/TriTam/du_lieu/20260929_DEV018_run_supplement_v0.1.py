"""Run approved randomized-only supplement into a new directory; never overwrite."""
import csv
import hashlib
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "results/wp3b_dev018_supplementary_20260929"

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

if __name__ == "__main__":
    assert platform.python_version() == "3.13.0" and np.__version__ == "2.5.3"
    assert os.environ.get("PYTHONHASHSEED") == "0"
    assert not OUT.exists(), "Choose a new output directory; no overwrites"
    lock = ROOT / "governance/LOCKED_PARAMETERS.json"
    locked = json.loads(lock.read_text())["selected_gamma"]
    configs = sorted((ROOT / "configs/wp3b").glob("*.json"))
    assert len(configs) == 12
    prepared = []
    for src in configs:
        c = json.loads(src.read_text())
        assert (c["repetitions"], c["seed_offset"], c["n_calibration"], c["n_test"]) == (200, 0, 150, 300)
        key = src.stem.replace("__", "|")
        assert all(m["gamma"] == locked[key]["gamma"] for m in c["methods"] if m["family"] == "hncs")
        c["methods"] = [m for m in c["methods"] if m.get("randomize") and m["family"] in ("aps", "raps")]
        assert len(c["methods"]) == 2
        c["_wp3b_status"] = "supplementary_DEV018_signed_20260926"
        c["_source_config"] = src.relative_to(ROOT).as_posix()
        c["_source_config_sha256"] = digest(src)
        c["_locked_parameters_sha256"] = digest(lock)
        prepared.append((src.stem, c))
    OUT.mkdir()
    (OUT / "configs").mkdir()
    manifest = {"status": "running", "classification": "supplementary", "of_record": False,
                "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
                "locked_sha256": digest(lock), "cells": []}
    def save():
        (OUT / "SUPPLEMENTARY_RUN.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    save()
    for name, c in prepared:
        cfg = OUT / "configs" / (name + ".json")
        cfg.write_text(json.dumps(c, indent=2)+"\n", encoding="utf-8")
        dest = OUT / name
        with (OUT / (name + ".log")).open("w", encoding="utf-8") as log:
            subprocess.run([sys.executable, "-u", "experiments/run_v2.py", "--config", cfg.relative_to(ROOT).as_posix(),
                            "--output", dest.relative_to(ROOT).as_posix()], cwd=ROOT, check=True,
                           stdout=log, stderr=subprocess.STDOUT,
                           env={**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8"})
        rows = list(csv.DictReader((dest / "simulation_v2_runs.csv").open(encoding="utf-8")))
        assert len(rows) == 400
        for method in c["methods"]:
            rs = [r for r in rows if r["method"] == method["name"]]
            assert len(rs) == 200 and {int(r["seed"]) for r in rs} == set(range(200))
        assert all(int(r["n_calibration"]) == 150 and int(r["n_test"]) == 300 for r in rows)
        meta = json.loads((dest / "run_metadata.json").read_text())
        assert meta["PYTHONHASHSEED"] == "0" and meta["numpy_version"] == "2.5.3"
        assert meta["git_commit"] == manifest["source_commit"]
        assert meta["u_scheme"] == "method_dataset_split_v1"
        manifest["cells"].append({"cell": name, "rows": len(rows), "raw_sha256": digest(dest / "simulation_v2_runs.csv"),
                                  "metadata_sha256": digest(dest / "run_metadata.json")})
        save()
        print(name + ": 400 rows verified", flush=True)
    assert digest(lock) == manifest["locked_sha256"]
    manifest["status"] = "complete"
    save()
