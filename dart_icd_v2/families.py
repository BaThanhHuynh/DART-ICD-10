from __future__ import annotations

from typing import Mapping
import numpy as np

from .core import ICDHierarchy, normalize_probabilities, hierarchy_nested_closure_sequence
from .baselines import flat_nested_sequence


def probability_score_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    grid_size: int = 101,
    raps_lambda: float = 0.0,
    k_reg: int = 5,
) -> tuple[frozenset[str], ...]:
    """APS/RAPS-like nested family over a fixed score grid.

    The score for label at rank r is cumulative probability through r plus
    RAPS regularization. A fixed grid makes all cases share one sequence length.
    Randomization is intentionally omitted for deterministic simulation.
    """
    if grid_size < 3:
        raise ValueError("grid_size must be >=3")
    if raps_lambda < 0:
        raise ValueError("raps_lambda must be non-negative")
    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    ordered = sorted(hierarchy.leaf_labels, key=lambda c: (-probs[c], c))
    cumulative = 0.0
    scores: dict[str, float] = {}
    for rank, label in enumerate(ordered, start=1):
        cumulative += probs[label]
        scores[label] = cumulative + raps_lambda * max(rank - k_reg, 0)
    max_score = max(scores.values())
    thresholds = np.linspace(0.0, max_score, grid_size)
    sequence: list[frozenset[str]] = []
    for threshold in thresholds:
        sequence.append(frozenset(label for label in ordered if scores[label] <= threshold + 1e-12))
    sequence[0] = frozenset()
    sequence[-1] = hierarchy.leaf_labels
    # Scores guarantee nestedness, but assert it explicitly.
    for previous, current in zip(sequence, sequence[1:]):
        if not previous.issubset(current):
            raise RuntimeError("Probability-score sequence is not nested")
    return tuple(sequence)


def build_family_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    family: str,
    gamma: float = 0.0,
    grid_size: int = 101,
    raps_lambda: float = 0.02,
    k_reg: int = 5,
) -> tuple[frozenset[str], ...]:
    if family == "flat":
        return flat_nested_sequence(hierarchy, probabilities)
    if family == "hncs":
        return hierarchy_nested_closure_sequence(hierarchy, probabilities, gamma=gamma)
    if family == "aps":
        return probability_score_sequence(hierarchy, probabilities, grid_size=grid_size)
    if family == "raps":
        return probability_score_sequence(
            hierarchy, probabilities, grid_size=grid_size,
            raps_lambda=raps_lambda, k_reg=k_reg,
        )
    raise ValueError(f"Unknown family: {family}")
