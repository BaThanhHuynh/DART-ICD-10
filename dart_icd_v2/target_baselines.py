"""Opt-in grid-score adaptations; never substitutes for the primary dual CRC.

Set-min: weak/set-intersection CP, induced score min_{y in A} entry(x,y).
Partial-max: pessimistic candidate calibration, Javanmardi et al. (2023), Eq.10.
MC: Stutz et al. (2023), Algorithm 1 / Eq.13 using dependent pseudo-labels.
The constructor grid discretizes scores. Guarantees refer to supported sets
or aggregated expert mass, never a clinical truth or an OOD guarantee.
See BaoCao/TriTam/file_nop/20260910_WP3B_BASELINE_SPEC_v0.1.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Mapping, Sequence

import numpy as np

from .core import validate_supported_set_and_distribution

TARGET_MODES = frozenset({"set_min_cp", "partial_max_cp", "mc_cp"})


@dataclass(frozen=True)
class TargetCalibration:
    index: int
    target: str
    risk_level: float
    internal_level: float
    mc_samples: int = 0


def _entry_scores(sequences, labels):
    if not sequences or not labels:
        raise ValueError("Calibration cases and labels must be non-empty")
    length = len(sequences[0])
    if length < 2:
        raise ValueError("A sequence requires empty and full endpoints")
    entries = []
    for sequence in sequences:
        if len(sequence) != length:
            raise ValueError("All nested sequences must share the same length")
        if sequence[0] or frozenset(sequence[-1]) != labels:
            raise ValueError("Sequences must start empty and end at the full space")
        first = {}
        previous = frozenset()
        for index, raw in enumerate(sequence):
            current = frozenset(raw)
            if not previous <= current <= labels:
                raise ValueError("Sequences must be nested and contain only known labels")
            first.update({label: index for label in current - previous})
            previous = current
        entries.append(first)
    return entries, length - 1


def monte_carlo_index(scores: np.ndarray, level: float, full_index: int) -> int:
    """Eq.13 expressed as a nonconformity order statistic (1-based rank).

    rank = nm - floor(eta*m*(n+1)) + m. The +m correction, not +1,
    retains dependence between m labels from one example. A rank above nm
    gives the full label space. No interpolated numpy quantile is used.
    """
    scores = np.asarray(scores)
    if scores.ndim != 2 or min(scores.shape) < 1:
        raise ValueError("scores must have nonempty shape (n_cases, m_samples)")
    if not 0 < level < 1:
        raise ValueError("level must lie in (0, 1)")
    if (not np.all(np.isfinite(scores)) or np.any(scores < 1)
            or np.any(scores > full_index) or np.any(scores != np.floor(scores))):
        raise ValueError("scores must be finite entry indices in [1, full_index]")
    n, m = scores.shape
    # Decimal risk levels (e.g. 0.1) must not shift an exact integer boundary.
    quantity = Fraction(str(level)) * m * (n + 1)
    rank = n * m - quantity.numerator // quantity.denominator + m
    if rank > n * m:
        return full_index
    return int(np.sort(scores, axis=None)[rank - 1])


def calibrate_target(
    sequences: Sequence[Sequence[frozenset[str]]],
    supported_sets: Sequence[Iterable[str]],
    plausibilities: Sequence[Mapping[str, float]],
    labels: Iterable[str],
    mode: str,
    alpha: float,
    delta: float,
    mc_samples: int = 1,
    seed: int = 0,
    dataset_seed: int = 0,
) -> TargetCalibration:
    """Use calibration targets only; test targets are deliberately not accepted."""
    if mode not in TARGET_MODES:
        raise ValueError(f"Unknown target calibration mode: {mode}")
    if not (0 < alpha < 1 and 0 < delta < 1):
        raise ValueError("alpha and delta must lie in (0, 1)")
    label_set = frozenset(labels)
    entries, full_index = _entry_scores(sequences, label_set)
    if not len(entries) == len(supported_sets) == len(plausibilities):
        raise ValueError("Calibration inputs must have equal length")
    validated = [validate_supported_set_and_distribution(s, q, label_set)
                 for s, q in zip(supported_sets, plausibilities)]
    if mode in {"set_min_cp", "partial_max_cp"}:
        aggregate = min if mode == "set_min_cp" else max
        scores = np.array([[aggregate(entry[label] for label in supported)]
                           for entry, (supported, _) in zip(entries, validated)])
        index = monte_carlo_index(scores, alpha, full_index)
        target = "supported_intersection" if mode == "set_min_cp" else "supported_containment"
        return TargetCalibration(index, target, alpha, alpha)

    if isinstance(mc_samples, bool) or not isinstance(mc_samples, int) or mc_samples < 1:
        raise ValueError("mc_samples must be a positive integer")
    # Separate auxiliary stream: never consumes dataset generation or APS draws.
    rng = np.random.default_rng([seed, dataset_seed, 3])
    ordered = sorted(label_set)
    scores = np.empty((len(entries), mc_samples), dtype=int)
    for i, (entry, (_, q)) in enumerate(zip(entries, validated)):
        weights = np.array([q[label] for label in ordered])
        sampled = rng.choice(ordered, size=mc_samples, p=weights / weights.sum())
        scores[i] = [entry[label] for label in sampled]
    # Eq.13 guarantees 1-eta for m=1, 1-2*eta otherwise. Match the requested
    # missed-q_sup mass delta, not the different intersection-risk alpha.
    level = delta if mc_samples == 1 else delta / 2
    return TargetCalibration(monte_carlo_index(scores, level, full_index),
                             "aggregated_expert_mass", delta, level, mc_samples)
