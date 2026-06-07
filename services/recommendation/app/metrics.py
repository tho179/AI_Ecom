from __future__ import annotations

from collections import defaultdict
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np


def precision_at_k(recommendations: Dict[str, Sequence[str]], truth: Dict[str, Sequence[str]], k: int) -> float:
    scores = []
    for user_id, recs in recommendations.items():
        relevant = set(truth.get(user_id, []))
        if not relevant:
            continue
        hits = sum(1 for item in recs[:k] if item in relevant)
        scores.append(hits / k)
    return float(np.mean(scores)) if scores else 0.0


def recall_at_k(recommendations: Dict[str, Sequence[str]], truth: Dict[str, Sequence[str]], k: int) -> float:
    scores = []
    for user_id, recs in recommendations.items():
        relevant = set(truth.get(user_id, []))
        if not relevant:
            continue
        hits = sum(1 for item in recs[:k] if item in relevant)
        scores.append(hits / len(relevant))
    return float(np.mean(scores)) if scores else 0.0


def ndcg_at_k(recommendations: Dict[str, Sequence[str]], truth: Dict[str, Sequence[str]], k: int) -> float:
    def dcg(rels: List[int]) -> float:
        return sum(rel / np.log2(idx + 2) for idx, rel in enumerate(rels))

    scores = []
    for user_id, recs in recommendations.items():
        relevant = set(truth.get(user_id, []))
        if not relevant:
            continue
        gains = [1 if item in relevant else 0 for item in recs[:k]]
        ideal_gains = sorted(gains, reverse=True)
        ideal_dcg = dcg(ideal_gains)
        scores.append(dcg(gains) / ideal_dcg if ideal_dcg > 0 else 0.0)
    return float(np.mean(scores)) if scores else 0.0
