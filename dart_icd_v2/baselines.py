from __future__ import annotations

from typing import Mapping

from .core import ICDHierarchy, normalize_probabilities


def flat_nested_sequence(
    hierarchy: ICDHierarchy,
    probabilities: Mapping[str, float],
) -> tuple[frozenset[str], ...]:
    """Create a flat top-k nested family C_0,...,C_K.

    Labels are ordered by decreasing normalized probability with a deterministic
    lexical tie-break. This baseline shares the same K+1 index space as HNCS.
    """
    probs = normalize_probabilities(probabilities, hierarchy.leaf_labels)
    ordered = sorted(hierarchy.leaf_labels, key=lambda c: (-probs[c], c))
    sequence = [frozenset()]
    current: set[str] = set()
    for label in ordered:
        current.add(label)
        sequence.append(frozenset(current))
    return tuple(sequence)
