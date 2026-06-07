import numpy as np
from typing import List


def precision_at_k(recommended: List[List[int]], ground_truth: List[List[int]], k: int = 10) -> float:
    scores = []
    for recs, gt in zip(recommended, ground_truth):
        if not gt:
            continue
        topk = recs[:k]
        hits = len(set(topk) & set(gt))
        scores.append(hits / k)
    return float(np.mean(scores)) if scores else 0.0


def recall_at_k(recommended: List[List[int]], ground_truth: List[List[int]], k: int = 10) -> float:
    scores = []
    for recs, gt in zip(recommended, ground_truth):
        if not gt:
            continue
        topk = recs[:k]
        hits = len(set(topk) & set(gt))
        scores.append(hits / len(gt))
    return float(np.mean(scores)) if scores else 0.0


def ndcg_at_k(recommended: List[List[int]], ground_truth: List[List[int]], k: int = 10) -> float:
    def dcg(rels):
        return sum((2**r - 1) / np.log2(i + 2) for i, r in enumerate(rels))

    scores = []
    for recs, gt in zip(recommended, ground_truth):
        if not gt:
            continue
        topk = recs[:k]
        rels = [1 if item in gt else 0 for item in topk]
        ideal_rels = sorted(rels, reverse=True)
        denom = dcg(ideal_rels)
        if denom == 0:
            scores.append(0.0)
        else:
            scores.append(dcg(rels) / denom)
    return float(np.mean(scores)) if scores else 0.0
