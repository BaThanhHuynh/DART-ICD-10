from __future__ import annotations

from collections import defaultdict
from typing import Iterable, Mapping, Sequence
import math
import numpy as np


def summarize(rows: Sequence[Mapping[str, object]], group_keys: Sequence[str], metrics: Sequence[str]) -> list[dict[str, object]]:
    groups: dict[tuple[object, ...], list[Mapping[str, object]]] = defaultdict(list)
    for row in rows:
        groups[tuple(row[key] for key in group_keys)].append(row)
    output: list[dict[str, object]] = []
    for key, subset in groups.items():
        summary = {name: value for name, value in zip(group_keys, key)}
        summary["n_repetitions"] = len(subset)
        for metric in metrics:
            values = np.asarray([float(row[metric]) for row in subset], dtype=float)
            finite = values[np.isfinite(values)]
            if finite.size == 0:
                continue
            sd = float(finite.std(ddof=1)) if finite.size > 1 else 0.0
            summary[f"{metric}_mean"] = float(finite.mean())
            summary[f"{metric}_sd"] = sd
            summary[f"{metric}_mcse"] = sd / math.sqrt(finite.size) if finite.size else float("nan")
            summary[f"{metric}_q025"] = float(np.quantile(finite, 0.025))
            summary[f"{metric}_q975"] = float(np.quantile(finite, 0.975))
        output.append(summary)
    return output


def pareto_frontier(rows: Sequence[Mapping[str, object]], x: str, y: str, group_keys: Sequence[str]) -> list[dict[str, object]]:
    groups: dict[tuple[object, ...], list[Mapping[str, object]]] = defaultdict(list)
    for row in rows:
        groups[tuple(row[key] for key in group_keys)].append(row)
    output: list[dict[str, object]] = []
    for key, subset in groups.items():
        for candidate in subset:
            cx, cy = float(candidate[x]), float(candidate[y])
            dominated = any(
                (float(other[x]) <= cx and float(other[y]) <= cy)
                and (float(other[x]) < cx or float(other[y]) < cy)
                for other in subset if other is not candidate
            )
            if not dominated:
                result = dict(candidate)
                result["pareto_x"] = x
                result["pareto_y"] = y
                output.append(result)
    return output
