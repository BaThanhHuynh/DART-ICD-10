"""DEV-006: provenance must describe the checkout and the actual run."""
import subprocess
import hashlib
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

from experiments.run_v2 import _git_provenance


class ProvenanceTests(unittest.TestCase):
    def test_commit_and_dirty_state_are_independent(self):
        replies = [
            subprocess.CompletedProcess([], 0, "a" * 40 + "\n", ""),
            subprocess.CompletedProcess([], 0, " M experiments/run_v2.py\n", ""),
        ]
        with patch("experiments.run_v2.subprocess.run", side_effect=replies) as run:
            result = _git_provenance(Path("."))
        self.assertEqual(result["git_commit"], "a" * 40)
        self.assertIs(result["git_dirty"], True)
        self.assertEqual(run.call_args.kwargs["cwd"], Path("."))

    def test_missing_git_is_explicit_not_a_fake_commit(self):
        with patch("experiments.run_v2.subprocess.run", side_effect=FileNotFoundError):
            result = _git_provenance(Path("."))
        self.assertIsNone(result["git_commit"])
        self.assertIsNone(result["git_dirty"])
        self.assertTrue(result["git_error"])

    def test_clean_checkout(self):
        replies = [subprocess.CompletedProcess([], 0, "b" * 40, ""),
                   subprocess.CompletedProcess([], 0, "", "")]
        with patch("experiments.run_v2.subprocess.run", side_effect=replies):
            result = _git_provenance(Path("."))
        self.assertIs(result["git_dirty"], False)

    def test_git_timeout_is_explicit(self):
        with patch("experiments.run_v2.subprocess.run",
                   side_effect=subprocess.TimeoutExpired("git", 10)):
            result = _git_provenance(Path("."))
        self.assertEqual(result["git_error"], "TimeoutExpired")

    def test_real_runner_records_effective_overrides_and_timing(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory(prefix="dart_metadata_") as folder:
            work = Path(folder)
            config = work / "config.json"
            config.write_text(json.dumps(dict(
                hierarchies=[dict(n_labels=12, shape="balanced")], scenarios=["id_moderate"],
                methods=[dict(name="flat_dual", family="flat"),
                         dict(name="mc1", family="lac", calibration_mode="mc_cp", grid_size=11)],
                repetitions=10, n_calibration=150, n_test=300, alpha_values=[.1], delta_values=[.2],
            )), encoding="utf-8")
            subprocess.run([sys.executable, str(root / "experiments" / "run_v2.py"),
                            "--config", str(config), "--output", str(work / "output"),
                            "--repetitions", "1", "--seed-offset", "800000", "--n-calibration", "12",
                            "--n-test", "3", "--workers", "1"], cwd=root, check=True,
                           capture_output=True, text=True, timeout=60,
                           env={**os.environ, "MPLBACKEND": "Agg", "MPLCONFIGDIR": str(work / "mplconfig"),
                                "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0"})
            metadata = json.loads((work / "output" / "run_metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(metadata["PYTHONHASHSEED"], "0")
            self.assertEqual(metadata["u_scheme"], "method_dataset_split_v1")
            self.assertEqual(metadata["repetitions"], 1)
            self.assertEqual(metadata["config_snapshot"]["repetitions"], 10)
            self.assertEqual(metadata["n_calibration_values"], [12])
            self.assertEqual(metadata["total_rows"], 2)
            self.assertEqual(metadata["seed_offset"], 800000)
            self.assertEqual(metadata["config_sha256"], hashlib.sha256(config.read_bytes()).hexdigest())
            self.assertGreater(metadata["elapsed_seconds"], 0)
            start = datetime.fromisoformat(metadata["started_at_utc"])
            end = datetime.fromisoformat(metadata["finished_at_utc"])
            self.assertIsNotNone(start.tzinfo)
            self.assertGreaterEqual(end, start)
            for path, digest in metadata["source_sha256"].items():
                self.assertEqual(digest, hashlib.sha256((root / path).read_bytes()).hexdigest())
