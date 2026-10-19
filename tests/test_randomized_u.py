"""DEV-018 acceptance tests; use PYTHONHASHSEED=0 for the frozen baseline.

The grid cache belongs to one task/dataset seed, so dataset_seed does not need
to be added to its key. These tests check the local and grid paths separately.
"""
import hashlib
import json
import os
import platform
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch

import numpy as np

from dart_icd_v2 import simulation as sim
from dart_icd_v2.hierarchy import build_synthetic_hierarchy
from experiments import run_v2


def canonical(value):
    if isinstance(value, float):
        return value.hex()
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    if isinstance(value, dict):
        return {k: canonical(v) for k, v in sorted(value.items())}
    if isinstance(value, (list, tuple)):
        return [canonical(v) for v in value]
    return value


def task(methods, seed=11):
    scenario = asdict(sim.Scenario(name="dev018"))
    scenario.pop("name")
    return dict(n_labels=12, shape="balanced", scenario="dev018",
                scenario_values=scenario, methods=[asdict(m) for m in methods],
                seed=seed, n_calibration=30, n_test=30, alpha=.1, delta=.2)


def cases(seed=11):
    spec = build_synthetic_hierarchy(12, "balanced")
    rng = np.random.default_rng(seed)
    scenario = sim.Scenario(name="dev018")
    cal = sim.generate_cases(spec, 30, scenario, rng, "calibration")
    test = sim.generate_cases(spec, 30, scenario, rng, "test")
    return spec, cal, test


def observed_u(method, seed, grid=False):
    with patch.object(sim, "build_family_sequence", wraps=sim.build_family_sequence) as build:
        if grid:
            run_v2._task_worker(task([method], seed))
        else:
            spec, cal, test = cases()  # Same cases isolate the U seed dependency.
            sim.run_method_on_cases(spec, cal, test, method, .1, .2, dataset_seed=seed)
    return np.array([c.kwargs["u"] for c in build.call_args_list])


def deterministic_snapshot():
    methods = [sim.MethodSpec("flat", "flat", grid_size=21),
               sim.MethodSpec("hncs", "hncs", gamma=.5, grid_size=21),
               sim.MethodSpec("crsvp", "crsvp", max_complexity=3, grid_size=21)]
    spec, cal, test = cases()
    family = {m.name: canonical([
        sim.build_case_sequences(spec, cal, m, "calibration", dataset_seed=11),
        sim.build_case_sequences(spec, test, m, "test", dataset_seed=11)]) for m in methods}
    local = [sim.run_method_on_cases(spec, cal, test, m, .1, .2, dataset_seed=11) for m in methods]
    return canonical(dict(families=family, local=local, grid=run_v2._task_worker(task(methods))))


class RandomizedUTests(unittest.TestCase):
    def test_1_repeat_and_common_u_follow_approved_seed(self):
        expected = np.concatenate([np.random.default_rng([7, 11, s]).uniform(size=30) for s in (1, 2)])
        for grid in (False, True):
            for family in ("aps", "raps"):
                with self.subTest(grid=grid, family=family):
                    m = sim.MethodSpec(family, family, randomize=True, seed=7, grid_size=21)
                    first = observed_u(m, 11, grid)
                    np.testing.assert_array_equal(first, observed_u(m, 11, grid))
                    np.testing.assert_array_equal(first, expected)

    def test_2_changing_dataset_changes_u_in_both_runners(self):
        m = sim.MethodSpec("aps", "aps", randomize=True, seed=7, grid_size=21)
        for grid in (False, True):
            with self.subTest(grid=grid):
                self.assertFalse(np.array_equal(observed_u(m, 11, grid), observed_u(m, 12, grid)))

    def test_3_calibration_and_test_use_approved_distinct_streams(self):
        m = sim.MethodSpec("raps", "raps", randomize=True, seed=7, grid_size=21)
        for grid in (False, True):
            with self.subTest(grid=grid):
                u = observed_u(m, 11, grid)
                self.assertFalse(np.array_equal(u[:30], u[30:]))
                for stream, actual in ((1, u[:30]), (2, u[30:])):
                    np.testing.assert_array_equal(actual, np.random.default_rng([7, 11, stream]).uniform(size=30))

    def test_4_adding_or_reordering_methods_keeps_dataset(self):
        flat = sim.MethodSpec("flat", "flat", grid_size=21)
        aps = sim.MethodSpec("aps", "aps", randomize=True, seed=7, grid_size=21)
        raps = sim.MethodSpec("raps", "raps", randomize=True, seed=7, grid_size=21)
        fingerprints = []
        for methods in ([flat], [flat, aps, raps], [raps, aps, flat]):
            captured = []
            original = sim.generate_cases
            def record(*args, **kwargs):
                output = original(*args, **kwargs)
                captured.append(canonical([asdict(c) for c in output]))
                return output
            with patch.object(run_v2, "generate_cases", side_effect=record) as generate:
                run_v2._task_worker(task(methods))
            self.assertEqual(generate.call_count, 2)
            fingerprints.append(hashlib.sha256(json.dumps(captured, sort_keys=True).encode()).hexdigest())
        self.assertEqual(len(set(fingerprints)), 1)

    def test_5_deterministic_families_ignore_randomization_stream(self):
        spec, cal, _ = cases()
        for family in ("flat", "hncs", "crsvp"):
            method = sim.MethodSpec(family, family, gamma=.5, grid_size=21,
                                    max_complexity=3)
            expected = [sim.build_family_sequence(
                spec.hierarchy, case.probabilities, method.family,
                gamma=method.gamma, grid_size=method.grid_size,
                raps_lambda=method.raps_lambda, k_reg=method.k_reg,
                max_complexity=method.max_complexity, u=0.0) for case in cal]
            for dataset_seed in (11, 12):
                for split in ("calibration", "test"):
                    with self.subTest(family=family, seed=dataset_seed, split=split):
                        self.assertEqual(sim.build_case_sequences(
                            spec, cal, method, split, dataset_seed=dataset_seed), expected)
                first = sim.run_method_on_cases(spec, cal, cal, method, .1, .2,
                                                dataset_seed=11)
                other = sim.run_method_on_cases(spec, cal, cal, method, .1, .2,
                                                dataset_seed=dataset_seed)
                self.assertEqual(canonical(first), canonical(other))

    def test_dataset_seed_is_required(self):
        spec, cal, _ = cases()
        method = sim.MethodSpec("aps", "aps", randomize=True)
        with self.assertRaises(TypeError):
            sim.build_case_sequences(spec, cal, method, "calibration")

    def test_upper_layers_require_dataset_seed(self):
        spec, cal, _ = cases()
        method = sim.MethodSpec("flat", "flat")
        with self.assertRaises(TypeError):
            sim.run_method_on_cases(spec, cal, cal, method, .1, .2)
        with self.assertRaises(TypeError):
            sim.calibrate_case_sequences(spec, [], cal, method, .1, .2)

    def test_6_frozen_snapshot_on_matching_runtime(self):
        path = Path(__file__).parent / "fixtures" / "dev018_deterministic_baseline.json"
        frozen = json.loads(path.read_text(encoding="utf-8"))
        runtime = (".".join(platform.python_version_tuple()[:2]), np.__version__, os.getenv("PYTHONHASHSEED"))
        required = (".".join(frozen["python"].split(".")[:2]), frozen["numpy"], frozen["PYTHONHASHSEED"])
        if runtime != required:
            self.skipTest(f"Frozen snapshot requires Python major.minor/NumPy/hashseed {required}; got {runtime}")
        self.assertEqual(deterministic_snapshot(), frozen["snapshot"])


if __name__ == "__main__":
    unittest.main()
