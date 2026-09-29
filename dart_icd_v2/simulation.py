from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Mapping, Sequence
import math
import numpy as np

from .core import calibrate_dual_risk, evaluate_predictions
from .families import build_family_sequence
from .target_baselines import TARGET_MODES, calibrate_target
from .hierarchy import HierarchySpec, labels_in_same_block, labels_in_same_chapter, relation_between


@dataclass(frozen=True)
class Scenario:
    name: str
    support_size_probs: tuple[float, float, float] = (0.60, 0.30, 0.10)
    ambiguity_relation_probs: tuple[float, float, float] = (0.65, 0.25, 0.10)  # block/chapter/cross
    model_mode_cal: str = "aligned"
    model_mode_test: str = "aligned"
    model_strength: float = 3.0
    class_imbalance: float = 0.0
    annotator_omission: float = 0.05
    annotator_addition: float = 0.03
    n_annotators: int = 3
    temperature_cal: float = 1.0
    temperature_test: float = 1.0
    rare_penalty: float = 0.0


@dataclass(frozen=True)
class MethodSpec:
    name: str
    family: str
    calibration_mode: str = "dual"  # CRC: intersection/mass/dual; opt-in target CP modes
    gamma: float = 0.0
    grid_size: int = 101
    raps_lambda: float = 0.02
    k_reg: int = 5
    # CRSVP only: the representation-complexity bound r of Eq. 8.
    max_complexity: int = 1
    # Score-grid families only: draw a per-case randomization term u ~ U(0,1)
    # instead of the deterministic u = 0. `seed` keeps that draw reproducible.
    randomize: bool = False
    seed: int = 0
    mc_samples: int = 1

    def __post_init__(self):
        if self.calibration_mode not in {"dual", "intersection", "mass"} | TARGET_MODES:
            raise ValueError(f"Unknown calibration mode: {self.calibration_mode}")
        if self.calibration_mode in TARGET_MODES and (self.family != "lac" or self.randomize):
            raise ValueError("Target CP adaptations require the deterministic lac family")
        if isinstance(self.mc_samples, bool) or not isinstance(self.mc_samples, int) or self.mc_samples < 1:
            raise ValueError("mc_samples must be a positive integer")


@dataclass(frozen=True)
class SyntheticCase:
    probabilities: dict[str, float]
    supported: frozenset[str]
    plausibility: dict[str, float]
    latent_supported: frozenset[str]
    primary: str
    ambiguity_type: str
    frequency_group: str


def _zipf_weights(n: int, exponent: float) -> np.ndarray:
    if exponent <= 0:
        return np.ones(n, dtype=float) / n
    weights = 1.0 / np.power(np.arange(1, n + 1), exponent)
    return weights / weights.sum()


def _frequency_group(rank: int, n: int) -> str:
    percentile = rank / n
    if percentile <= 1 / 3:
        return "common"
    if percentile <= 2 / 3:
        return "medium"
    return "rare"


def _choose_related_label(
    spec: HierarchySpec,
    primary: str,
    relation: str,
    rng: np.random.Generator,
    excluded: set[str],
) -> str | None:
    labels = sorted(spec.hierarchy.leaf_labels)
    if relation == "within_block":
        candidates = [x for x in labels_in_same_block(spec, primary) if x not in excluded]
    elif relation == "within_chapter":
        block = set(labels_in_same_block(spec, primary))
        candidates = [x for x in labels_in_same_chapter(spec, primary) if x not in block and x not in excluded]
    elif relation == "cross_chapter":
        candidates = [x for x in labels if spec.chapter_of[x] != spec.chapter_of[primary] and x not in excluded]
    else:
        raise ValueError(relation)
    if not candidates:
        candidates = [x for x in labels if x not in excluded]
    return str(rng.choice(candidates)) if candidates else None


def _simulate_latent_supported(
    spec: HierarchySpec,
    primary: str,
    scenario: Scenario,
    rng: np.random.Generator,
) -> tuple[frozenset[str], str, dict[str, float]]:
    size = int(rng.choice([1, 2, 3], p=np.asarray(scenario.support_size_probs) / sum(scenario.support_size_probs)))
    supported = {primary}
    relations = ["within_block", "within_chapter", "cross_chapter"]
    rel_probs = np.asarray(scenario.ambiguity_relation_probs, dtype=float)
    rel_probs /= rel_probs.sum()
    used_relations: list[str] = []
    while len(supported) < size:
        relation = str(rng.choice(relations, p=rel_probs))
        candidate = _choose_related_label(spec, primary, relation, rng, supported)
        if candidate is None:
            break
        supported.add(candidate)
        used_relations.append(relation)
    ambiguity_type = "single" if len(supported) == 1 else max(used_relations, key=relations.index)
    alpha = np.ones(len(supported)) * 3.0
    mass = rng.dirichlet(alpha)
    q = {label: 0.0 for label in spec.hierarchy.leaf_labels}
    for label, value in zip(sorted(supported), mass):
        q[label] = float(value)
    return frozenset(supported), ambiguity_type, q


def _simulate_annotators(
    spec: HierarchySpec,
    latent_supported: frozenset[str],
    latent_q: Mapping[str, float],
    primary: str,
    scenario: Scenario,
    rng: np.random.Generator,
) -> tuple[frozenset[str], dict[str, float]]:
    selections: list[set[str]] = []
    allocations: list[dict[str, float]] = []
    labels = sorted(spec.hierarchy.leaf_labels)
    for _ in range(scenario.n_annotators):
        selected = {label for label in latent_supported if rng.random() >= scenario.annotator_omission}
        if not selected:
            selected.add(primary)
        if rng.random() < scenario.annotator_addition:
            relation = str(rng.choice(["within_block", "within_chapter", "cross_chapter"], p=[0.65, 0.25, 0.10]))
            added = _choose_related_label(spec, primary, relation, rng, selected)
            if added:
                selected.add(added)
        base = np.asarray([max(latent_q.get(label, 0.0), 0.03) for label in sorted(selected)])
        concentration = 12.0 * base / base.sum() + 0.5
        drawn = rng.dirichlet(concentration)
        selections.append(selected)
        allocations.append({label: float(value) for label, value in zip(sorted(selected), drawn)})

    threshold = math.ceil(scenario.n_annotators / 2)
    counts = {label: sum(label in selection for selection in selections) for label in labels}
    supported = {label for label, count in counts.items() if count >= threshold}
    if not supported:
        supported = {primary}
    q = {label: 0.0 for label in labels}
    for allocation in allocations:
        for label in supported:
            q[label] += allocation.get(label, 0.0) / scenario.n_annotators
    total = sum(q.values())
    if total <= 0:
        q[primary] = 1.0
    else:
        q = {label: value / total for label, value in q.items()}
    return frozenset(supported), q


def _distractor_for_mode(spec: HierarchySpec, primary: str, mode: str, rng: np.random.Generator) -> str | None:
    relation = {
        "within_block_error": "within_block",
        "within_chapter_error": "within_chapter",
        "cross_chapter_error": "cross_chapter",
        "ood_cross_chapter": "cross_chapter",
    }.get(mode)
    if relation is None:
        return None
    return _choose_related_label(spec, primary, relation, rng, {primary})


def _model_probabilities(
    spec: HierarchySpec,
    latent_supported: frozenset[str],
    latent_q: Mapping[str, float],
    primary: str,
    scenario: Scenario,
    mode: str,
    temperature: float,
    rng: np.random.Generator,
) -> dict[str, float]:
    labels = sorted(spec.hierarchy.leaf_labels)
    logits = rng.normal(0.0, 1.0, size=len(labels))
    n = len(labels)
    for i, label in enumerate(labels):
        q = latent_q.get(label, 0.0)
        if label in latent_supported:
            logits[i] += scenario.model_strength * (0.35 + q)
        rank = spec.frequency_rank[label]
        if scenario.rare_penalty > 0:
            logits[i] -= scenario.rare_penalty * (rank - 1) / max(n - 1, 1)

    if mode in {"weak", "weak_aligned"}:
        logits = 0.55 * logits + rng.normal(0, 0.8, size=n)
    elif mode == "q_mismatch":
        # Prefer the least plausible supported label and a nearby unsupported distractor.
        supported_sorted = sorted(latent_supported, key=lambda c: latent_q.get(c, 0.0))
        if supported_sorted:
            logits[labels.index(supported_sorted[0])] += scenario.model_strength * 1.1
            logits[labels.index(primary)] -= scenario.model_strength * 0.7
        distractor = _choose_related_label(spec, primary, "within_block", rng, set(latent_supported))
        if distractor:
            logits[labels.index(distractor)] += scenario.model_strength * 0.9
    elif mode in {"within_block_error", "within_chapter_error", "cross_chapter_error", "ood_cross_chapter"}:
        distractor = _distractor_for_mode(spec, primary, mode, rng)
        if distractor:
            logits[labels.index(distractor)] += scenario.model_strength * 1.6
            logits[labels.index(primary)] -= scenario.model_strength * 0.9
    elif mode == "random":
        logits = rng.normal(0, 1, size=n)
    elif mode != "aligned":
        raise ValueError(f"Unknown model mode: {mode}")

    temperature = max(float(temperature), 0.05)
    logits /= temperature
    exp_logits = np.exp(logits - logits.max())
    probs = exp_logits / exp_logits.sum()
    return {label: float(probs[i]) for i, label in enumerate(labels)}


def generate_cases(
    spec: HierarchySpec,
    n_cases: int,
    scenario: Scenario,
    rng: np.random.Generator,
    split: str,
) -> list[SyntheticCase]:
    labels = sorted(spec.hierarchy.leaf_labels)
    class_weights = _zipf_weights(len(labels), scenario.class_imbalance)
    mode = scenario.model_mode_cal if split == "calibration" else scenario.model_mode_test
    temperature = scenario.temperature_cal if split == "calibration" else scenario.temperature_test
    cases: list[SyntheticCase] = []
    for _ in range(n_cases):
        primary = str(rng.choice(labels, p=class_weights))
        latent_supported, ambiguity_type, latent_q = _simulate_latent_supported(spec, primary, scenario, rng)
        supported, q = _simulate_annotators(spec, latent_supported, latent_q, primary, scenario, rng)
        probabilities = _model_probabilities(
            spec, latent_supported, latent_q, primary, scenario, mode, temperature, rng
        )
        cases.append(SyntheticCase(
            probabilities=probabilities,
            supported=supported,
            plausibility=q,
            latent_supported=latent_supported,
            primary=primary,
            ambiguity_type=ambiguity_type,
            frequency_group=_frequency_group(spec.frequency_rank[primary], len(labels)),
        ))
    return cases


def _calibrated_index(calibration, mode: str) -> int:
    if mode == "dual":
        return calibration.t_final
    if mode == "intersection":
        return calibration.t_intersection
    if mode == "mass":
        return calibration.t_mass
    raise ValueError(mode)


def _extra_metrics(predictions: Sequence[frozenset[str]], cases: Sequence[SyntheticCase]) -> dict[str, float]:
    by_label: dict[str, list[float]] = {}
    by_freq: dict[str, list[float]] = {"common": [], "medium": [], "rare": []}
    by_ambiguity: dict[str, list[float]] = {}
    for prediction, case in zip(predictions, cases):
        covered = float(bool(prediction.intersection(case.supported)))
        by_label.setdefault(case.primary, []).append(covered)
        by_freq[case.frequency_group].append(covered)
        by_ambiguity.setdefault(case.ambiguity_type, []).append(covered)
    label_coverages = [float(np.mean(values)) for values in by_label.values() if values]
    output = {
        "macro_intersection_coverage": float(np.mean(label_coverages)),
        "worst_label_coverage": float(np.min(label_coverages)),
    }
    for group, values in by_freq.items():
        output[f"coverage_freq_{group}"] = float(np.mean(values)) if values else float("nan")
    for group in ["single", "within_block", "within_chapter", "cross_chapter"]:
        values = by_ambiguity.get(group, [])
        output[f"coverage_ambiguity_{group}"] = float(np.mean(values)) if values else float("nan")
    return output


_SPLIT_STREAM = {"calibration": 1, "test": 2}


def build_case_sequences(
    spec: HierarchySpec,
    cases: Sequence[SyntheticCase],
    method: MethodSpec,
    split: str,
    *,
    dataset_seed: int,
) -> list[tuple[frozenset[str], ...]]:
    """Build one nested family per case, drawing randomization terms if asked.

    Calibration and test draw from separate streams derived from the method
    and dataset seeds, so dataset repetitions resample U while APS/RAPS
    with the same method seed retain common draws within each split.
    """
    if method.randomize:
        stream = _SPLIT_STREAM[split]
        rng = np.random.default_rng([method.seed, dataset_seed, stream])
        us = rng.uniform(size=len(cases))
    else:
        us = np.zeros(len(cases))
    return [
        build_family_sequence(
            spec.hierarchy, case.probabilities, method.family,
            gamma=method.gamma, grid_size=method.grid_size,
            raps_lambda=method.raps_lambda, k_reg=method.k_reg,
            max_complexity=method.max_complexity, u=float(u),
        )
        for case, u in zip(cases, us)
    ]


def run_method_on_cases(
    spec: HierarchySpec,
    calibration_cases: Sequence[SyntheticCase],
    test_cases: Sequence[SyntheticCase],
    method: MethodSpec,
    alpha: float,
    delta: float,
    dataset_seed: int = 0,
) -> dict[str, float | str]:
    calibration_sequences = build_case_sequences(
        spec, calibration_cases, method, "calibration", dataset_seed=dataset_seed
    )
    index, calibration_details = calibrate_case_sequences(
        spec, calibration_sequences, calibration_cases, method, alpha, delta,
        dataset_seed=dataset_seed,
    )
    test_sequences = build_case_sequences(spec, test_cases, method, "test", dataset_seed=dataset_seed)
    predictions = [frozenset(sequence[index]) for sequence in test_sequences]
    metrics = evaluate_predictions(
        predictions,
        [case.supported for case in test_cases],
        [case.plausibility for case in test_cases],
        spec.hierarchy,
    )
    metrics.update(_extra_metrics(predictions, test_cases))
    metrics.update({
        "method": method.name,
        "family": method.family,
        "calibration_mode": method.calibration_mode,
        "gamma": method.gamma,
        "calibrated_index": float(index),
        **calibration_details,
    })
    return metrics


def calibrate_case_sequences(
    spec, sequences, cases, method, alpha, delta, dataset_seed=0, dual_calibration=None,
):
    """One dispatch shared by the local and multiprocessing runners.

    Primary methods retain the original dual CRC calculation and cache. CP
    baselines are explicitly tagged comparators with their own target/rule.
    """
    if method.calibration_mode in TARGET_MODES:
        result = calibrate_target(
            sequences, [case.supported for case in cases],
            [case.plausibility for case in cases], spec.hierarchy.leaf_labels,
            method.calibration_mode, alpha, delta, mc_samples=method.mc_samples,
            seed=method.seed, dataset_seed=dataset_seed,
        )
        return result.index, {
            "t_intersection": "", "t_mass": "", "t_final": "",
            "calibration_rule": method.calibration_mode,
            "calibration_target": result.target,
            "calibration_risk_level": result.risk_level,
            "calibration_internal_level": result.internal_level,
        }
    calibration = dual_calibration
    if calibration is None:
        calibration = calibrate_dual_risk(
            sequences, [case.supported for case in cases],
            [case.plausibility for case in cases], spec.hierarchy.leaf_labels,
            alpha=alpha, delta=delta,
        )
    return _calibrated_index(calibration, method.calibration_mode), {
        "t_intersection": float(calibration.t_intersection),
        "t_mass": float(calibration.t_mass), "t_final": float(calibration.t_final),
        "calibration_rule": "crc_" + method.calibration_mode,
        "calibration_target": method.calibration_mode,
        "calibration_risk_level": "", "calibration_internal_level": "",
    }


def scenario_to_dict(scenario: Scenario) -> dict[str, object]:
    return asdict(scenario)
