"""Probe: does case generation / family output depend on PYTHONHASHSEED?

Usage: python hash_probe.py <repo_root> [patch]
Prints sha256 fingerprints of (a) generated cases, (b) flat/hncs/crsvp outputs.
With 'patch': simulation._simulate_annotators iterates sorted(latent_supported).
"""
import hashlib
import json
import sys
from dataclasses import asdict

sys.path.insert(0, sys.argv[1])
import numpy as np

from dart_icd_v2 import simulation as sim
from dart_icd_v2.hierarchy import build_synthetic_hierarchy

if len(sys.argv) > 2 and sys.argv[2] == "patch":
    import inspect
    src = inspect.getsource(sim._simulate_annotators)
    old = "for label in latent_supported if rng.random()"
    assert src.count(old) == 1
    ns = {}
    exec(src.replace(old, "for label in sorted(latent_supported) if rng.random()"), sim.__dict__, ns)
    sim._simulate_annotators = ns["_simulate_annotators"]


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


def fp(obj):
    return hashlib.sha256(json.dumps(canonical(obj), sort_keys=True).encode()).hexdigest()[:12]


spec = build_synthetic_hierarchy(48, "balanced")
rng = np.random.default_rng(11)
scenario = sim.Scenario(name="probe")
cal = sim.generate_cases(spec, 200, scenario, rng, "calibration")
print("cases", fp([asdict(c) for c in cal]))
for family in ("flat", "hncs", "crsvp"):
    method = sim.MethodSpec(family, family, gamma=.5, grid_size=21, max_complexity=3)
    out = [sim.build_family_sequence(spec.hierarchy, c.probabilities, family, gamma=.5,
                                     grid_size=21, raps_lambda=method.raps_lambda,
                                     k_reg=method.k_reg, max_complexity=3, u=0.0) for c in cal]
    print(family, fp(out))
    res = sim.run_method_on_cases(spec, cal, cal, method, .1, .2, dataset_seed=11)
    print(family, "run", fp(res))
