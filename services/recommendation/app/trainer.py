from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple

import numpy as np
import pandas as pd
import torch

from .config import RecommendationConfig
from .data import PreprocessedData, RetailRocketPreprocessor
from .graph import InteractionGraphBuilder
from .metrics import ndcg_at_k, precision_at_k, recall_at_k
from .models import LightGCN, Node2VecModel


@dataclass
class RecommendationArtifacts:
    user_to_idx: Dict[str, int]
    item_to_idx: Dict[str, int]
    idx_to_user: List[str]
    idx_to_item: List[str]
    adjacency: torch.Tensor
    lightgcn: LightGCN | None
    node2vec: Node2VecModel | None
    item_popularity: Dict[str, float]
    item_content: Dict[str, str]


class RecommendationTrainer:
    def __init__(self, config: RecommendationConfig | None = None):
        self.config = config or RecommendationConfig()
        self.preprocessor = RetailRocketPreprocessor(
            min_user_interactions=self.config.min_user_interactions,
            min_item_interactions=self.config.min_item_interactions,
        )
        self.graph_builder = InteractionGraphBuilder()

    def _build_mappings(self, data: pd.DataFrame) -> Tuple[Dict[str, int], Dict[str, int], List[str], List[str]]:
        idx_to_user = sorted(data["user_id"].unique().tolist())
        idx_to_item = sorted(data["item_id"].unique().tolist())
        user_to_idx = {u: i for i, u in enumerate(idx_to_user)}
        item_to_idx = {i: j for j, i in enumerate(idx_to_item)}
        return user_to_idx, item_to_idx, idx_to_user, idx_to_item

    def _build_lightgcn_adjacency(self, interactions: pd.DataFrame, user_to_idx: Dict[str, int], item_to_idx: Dict[str, int]) -> torch.Tensor:
        num_users = len(user_to_idx)
        num_items = len(item_to_idx)
        size = num_users + num_items
        adj = torch.zeros((size, size), dtype=torch.float32)
        for row in interactions.itertuples(index=False):
            u = user_to_idx[row.user_id]
            i = item_to_idx[row.item_id] + num_users
            adj[u, i] = 1.0
            adj[i, u] = 1.0
        degree = adj.sum(dim=1)
        degree[degree == 0] = 1.0
        norm = torch.diag(torch.pow(degree, -0.5))
        return norm @ adj @ norm

    def _build_content_profiles(self, interactions: pd.DataFrame) -> Dict[str, str]:
        profiles = {}
        for item_id, group in interactions.groupby("item_id"):
            profiles[item_id] = " ".join(
                [f"item {item_id}", f"events {int(group['event_count'].sum())}", f"score {float(group['score'].sum()):.2f}"]
            )
        return profiles

    def _item_popularity(self, interactions: pd.DataFrame) -> Dict[str, float]:
        popularity = interactions.groupby("item_id")["score"].sum().sort_values(ascending=False)
        return popularity.to_dict()

    def train(self, csv_path: str) -> Tuple[PreprocessedData, RecommendationArtifacts, Dict[str, float]]:
        preprocessed = self.preprocessor.preprocess(csv_path)
        interactions = preprocessed.interactions.copy()

        user_to_idx, item_to_idx, idx_to_user, idx_to_item = self._build_mappings(interactions)
        graph_data = self.graph_builder.build(interactions)

        node2vec = Node2VecModel(
            embedding_dim=self.config.embedding_dim,
            walk_length=self.config.walk_length,
            num_walks=self.config.num_walks,
            window_size=self.config.context_window,
            epochs=self.config.epochs,
            negative_samples=self.config.negative_samples,
            learning_rate=self.config.learning_rate,
        ).fit(graph_data)

        adj = self._build_lightgcn_adjacency(interactions, user_to_idx, item_to_idx)
        lightgcn = LightGCN(len(user_to_idx), len(item_to_idx), embedding_dim=self.config.embedding_dim, num_layers=2)
        optimizer = torch.optim.Adam(lightgcn.parameters(), lr=self.config.learning_rate)

        train_rows = list(interactions.itertuples(index=False))
        user_tensor = torch.tensor([user_to_idx[row.user_id] for row in train_rows], dtype=torch.long)
        pos_tensor = torch.tensor([item_to_idx[row.item_id] for row in train_rows], dtype=torch.long)
        neg_choices = []
        all_items = list(item_to_idx.values())
        for row in train_rows:
            negatives = [idx for idx in all_items if idx != item_to_idx[row.item_id]]
            neg_choices.append(int(np.random.choice(negatives)))
        neg_tensor = torch.tensor(neg_choices, dtype=torch.long)

        dataset_size = len(user_tensor)
        batch_size = min(self.config.batch_size, dataset_size)
        for _ in range(self.config.epochs):
            permutation = torch.randperm(dataset_size)
            for start in range(0, dataset_size, batch_size):
                batch_idx = permutation[start : start + batch_size]
                loss = lightgcn(
                    user_tensor[batch_idx],
                    pos_tensor[batch_idx],
                    neg_tensor[batch_idx],
                    adj,
                )
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

        truth = self._build_ground_truth(interactions)
        recommendations = self._batch_recommend(lightgcn, adj, interactions, user_to_idx, idx_to_item, top_k=self.config.top_k)
        metrics = {
            "precision_at_k": precision_at_k(recommendations, truth, self.config.top_k),
            "recall_at_k": recall_at_k(recommendations, truth, self.config.top_k),
            "ndcg_at_k": ndcg_at_k(recommendations, truth, self.config.top_k),
        }

        artifacts = RecommendationArtifacts(
            user_to_idx=user_to_idx,
            item_to_idx=item_to_idx,
            idx_to_user=idx_to_user,
            idx_to_item=idx_to_item,
            adjacency=adj,
            lightgcn=lightgcn,
            node2vec=node2vec,
            item_popularity=self._item_popularity(interactions),
            item_content=self._build_content_profiles(interactions),
        )
        return preprocessed, artifacts, metrics

    def _build_ground_truth(self, interactions: pd.DataFrame) -> Dict[str, List[str]]:
        truth: Dict[str, List[str]] = {}
        grouped = interactions.sort_values("last_event_at").groupby("user_id")
        for user_id, group in grouped:
            truth[user_id] = group["item_id"].tolist()[-self.config.top_k :]
        return truth

    def _batch_recommend(self, model: LightGCN, adj: torch.Tensor, interactions: pd.DataFrame, user_to_idx: Dict[str, int], idx_to_item: List[str], top_k: int) -> Dict[str, List[str]]:
        recommendations: Dict[str, List[str]] = {}
        item_vectors = model.propagate(adj)[1]
        for user_id, user_idx in user_to_idx.items():
            user_vector = model.propagate(adj)[0][user_idx]
            user_scores = torch.matmul(item_vectors, user_vector)
            top_indices = torch.topk(user_scores, k=min(top_k, len(idx_to_item))).indices.tolist()
            recommendations[user_id] = [idx_to_item[idx] for idx in top_indices]
        return recommendations
