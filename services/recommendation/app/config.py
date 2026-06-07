from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RecommendationConfig:
    data_path: str = "data/retailrocket.csv"
    min_user_interactions: int = 3
    min_item_interactions: int = 3
    walk_length: int = 20
    num_walks: int = 10
    embedding_dim: int = 64
    context_window: int = 5
    negative_samples: int = 5
    epochs: int = 5
    batch_size: int = 1024
    learning_rate: float = 1e-3
    top_k: int = 10
