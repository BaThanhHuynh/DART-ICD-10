from __future__ import annotations

from typing import Mapping
import numpy as np

from .core import ICDHierarchy, normalize_probabilities, hierarchy_nested_closure_sequence
from .baselines import flat_nested_sequence
from .crsvp import crsvp_nested_sequence


def lac_score_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    grid_size: int = 101,
) -> tuple[frozenset[str], ...]:
    """Nested least-ambiguous-classifier score family: s(x,y) = 1 - p_y(x).

    Fixed absolute thresholds t/(grid_size-1), unlike a per-case rank grid.
    Empty/full endpoints meet the common constructor contract. CP adaptations
    calibrate the first-entry index on this grid, not the continuous score;
    no target labels or expert plausibilities enter this constructor.
    """
    if isinstance(grid_size, bool) or not isinstance(grid_size, int) or grid_size < 3:
        raise ValueError("grid_size must be an integer >=3")
    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    sequence = [frozenset()]
    for index in range(1, grid_size):
        threshold = index / (grid_size - 1)
        sequence.append(frozenset(label for label, p in probs.items()
                                  if 1.0 - p <= threshold + 1e-12))
    sequence[-1] = hierarchy.leaf_labels
    return tuple(sequence)


def probability_score_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
    grid_size: int = 101,
    raps_lambda: float = 0.0,
    k_reg: int = 5,
    u: float = 0.0,
) -> tuple[frozenset[str], ...]:
    """APS/RAPS-like nested family over a fixed score grid.

    The score for label at rank r is cumulative probability through r plus
    RAPS regularization. A fixed grid makes all cases share one sequence length.

    ``u`` is the randomization term of Eq. 6 in arXiv:2501.19038v3 (following
    Romano et al., 2020): it discounts the label's own mass from its score, so
    that the discrete jumps between consecutive sets do not force conservative
    coverage. ``u = 0`` reproduces the deterministic variant, which the paper
    reports as over-covering; a per-case draw from U(0,1) gives the randomized
    variant. Both are kept so the effect can be measured rather than assumed.
    """
    if grid_size < 3:
        raise ValueError("grid_size must be >=3")
    if raps_lambda < 0:
        raise ValueError("raps_lambda must be non-negative")
    if not 0.0 <= u <= 1.0:
        raise ValueError("u must lie in [0, 1]")
    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    ordered = sorted(hierarchy.leaf_labels, key=lambda c: (-probs[c], c))
    cumulative = 0.0
    scores: dict[str, float] = {}
    for rank, label in enumerate(ordered, start=1):
        cumulative += probs[label]
        scores[label] = (
            cumulative - u * probs[label] + raps_lambda * max(rank - k_reg, 0)
        )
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
    max_complexity: int = 1,
    u: float = 0.0,
) -> tuple[frozenset[str], ...]:
    """Dispatch to a nested family with a common index space across cases.

    Rank families have K+1 entries; score families have ``grid_size`` entries.
    ``max_complexity`` applies to the CRSVP family only; ``u`` applies to the
    score-grid families only. The rank-based families (flat, HNCS, CRSVP) index
    directly on set inclusion and have no continuous score to randomize, so they
    are compared in their deterministic form throughout.
    """
    if family == "flat":
        return flat_nested_sequence(hierarchy, probabilities)
    if family == "lac":
        return lac_score_sequence(hierarchy, probabilities, grid_size)
    if family == "hncs":
        return hierarchy_nested_closure_sequence(hierarchy, probabilities, gamma=gamma)
    if family == "crsvp":
        return crsvp_nested_sequence(
            hierarchy, probabilities, max_complexity=max_complexity
        )
    if family == "aps":
        return probability_score_sequence(
            hierarchy, probabilities, grid_size=grid_size, u=u
        )
    if family == "raps":
        return probability_score_sequence(
            hierarchy, probabilities, grid_size=grid_size,
            raps_lambda=raps_lambda, k_reg=k_reg, u=u,
        )
    raise ValueError(f"Unknown family: {family}")
