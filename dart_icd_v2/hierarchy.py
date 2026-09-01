from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .core import ICDHierarchy


@dataclass(frozen=True)
class HierarchySpec:
    name: str
    n_labels: int
    shape: str
    hierarchy: ICDHierarchy
    chapter_of: dict[str, str]
    block_of: dict[str, str]
    frequency_rank: dict[str, int]


def _label_code(index: int) -> str:
    # Synthetic three-character-like labels. They are not real ICD codes.
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return f"{letters[(index // 100) % len(letters)]}{index % 100:02d}"


def _balanced_layout(n_labels: int) -> list[list[int]]:
    if n_labels == 12:
        return [[2, 2], [2, 2], [2, 2]]
    if n_labels == 30:
        return [[3, 3], [3, 3], [3, 3], [3, 3], [3, 3]]
    if n_labels == 40:
        return [[4, 4], [4, 4], [4, 4], [4, 4], [4, 4]]
    # Generic fallback: 4-6 chapters, two blocks each.
    n_chapters = min(6, max(3, round(n_labels / 8)))
    base = n_labels // (2 * n_chapters)
    remainder = n_labels - base * 2 * n_chapters
    layout: list[list[int]] = []
    for chapter in range(n_chapters):
        sizes = [base, base]
        for j in range(2):
            if remainder > 0:
                sizes[j] += 1
                remainder -= 1
        layout.append(sizes)
    return layout


def _unbalanced_layout(n_labels: int) -> list[list[int]]:
    if n_labels == 12:
        return [[1, 2], [1, 3], [2, 3]]
    if n_labels == 30:
        return [[1, 2, 4], [2, 5], [1, 3, 6], [2, 4]]
    if n_labels == 40:
        return [[1, 2, 3, 6], [2, 7], [1, 4, 8], [2, 4]]
    # Deterministic skewed generic layout.
    sizes = []
    remaining = n_labels
    candidate = [1, 2, 3, 5, 8, 4, 6, 1, 7, 3, 2, 5]
    idx = 0
    while remaining > 0:
        take = min(candidate[idx % len(candidate)], remaining)
        sizes.append(take)
        remaining -= take
        idx += 1
    chapters: list[list[int]] = []
    cursor = 0
    while cursor < len(sizes):
        width = 2 if len(chapters) % 2 == 0 else 3
        chapters.append(sizes[cursor: cursor + width])
        cursor += width
    return chapters


def build_synthetic_hierarchy(n_labels: int, shape: str = "balanced") -> HierarchySpec:
    if n_labels < 4:
        raise ValueError("n_labels must be at least 4")
    if shape not in {"balanced", "unbalanced"}:
        raise ValueError("shape must be balanced or unbalanced")

    layout = _balanced_layout(n_labels) if shape == "balanced" else _unbalanced_layout(n_labels)
    if sum(sum(chapter) for chapter in layout) != n_labels:
        raise RuntimeError("Internal hierarchy layout error")

    children: dict[str, tuple[str, ...]] = {}
    root = "ROOT"
    chapter_nodes: list[str] = []
    chapter_of: dict[str, str] = {}
    block_of: dict[str, str] = {}
    labels: list[str] = []
    label_index = 0

    for chapter_index, block_sizes in enumerate(layout, start=1):
        chapter = f"CH_{chapter_index:02d}"
        chapter_nodes.append(chapter)
        block_nodes: list[str] = []
        for block_index, block_size in enumerate(block_sizes, start=1):
            block = f"{chapter}_BL_{block_index:02d}"
            block_nodes.append(block)
            block_labels: list[str] = []
            for _ in range(block_size):
                label = _label_code(label_index)
                label_index += 1
                labels.append(label)
                block_labels.append(label)
                chapter_of[label] = chapter
                block_of[label] = block
            children[block] = tuple(block_labels)
        children[chapter] = tuple(block_nodes)
    children[root] = tuple(chapter_nodes)

    hierarchy = ICDHierarchy(root=root, children=children, leaf_labels=set(labels))
    frequency_rank = {label: rank + 1 for rank, label in enumerate(labels)}
    return HierarchySpec(
        name=f"{shape}_{n_labels}",
        n_labels=n_labels,
        shape=shape,
        hierarchy=hierarchy,
        chapter_of=chapter_of,
        block_of=block_of,
        frequency_rank=frequency_rank,
    )


def labels_in_same_block(spec: HierarchySpec, label: str) -> list[str]:
    block = spec.block_of[label]
    return sorted(spec.hierarchy.descendants(block))


def labels_in_same_chapter(spec: HierarchySpec, label: str) -> list[str]:
    chapter = spec.chapter_of[label]
    return sorted(spec.hierarchy.descendants(chapter))


def relation_between(spec: HierarchySpec, a: str, b: str) -> str:
    if a == b:
        return "same_label"
    if spec.block_of[a] == spec.block_of[b]:
        return "same_block"
    if spec.chapter_of[a] == spec.chapter_of[b]:
        return "same_chapter"
    return "cross_chapter"
