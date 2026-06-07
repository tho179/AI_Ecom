from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np
import pandas as pd
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from .graph import BipartiteGraphData


class Node2VecModel:
    """Practical Node2Vec implementation using random walks + Skip-gram with negative sampling."""

    def __init__(self, embedding_dim: int = 64, walk_length: int = 20, num_walks: int = 10, window_size: int = 5, epochs: int = 5, negative_samples: int = 5, learning_rate: float = 1e-3):
        self.embedding_dim = embedding_dim
        self.walk_length = walk_length
        self.num_walks = num_walks
        self.window_size = window_size
        self.epochs = epochs
        self.negative_samples = negative_samples
        self.learning_rate = learning_rate
        self.node_to_idx: Dict[str, int] = {}
        self.idx_to_node: List[str] = []
        self.embeddings: Dict[str, np.ndarray] = {}

    def _random_walk(self, graph: nx.Graph, start: str) -> List[str]:
        walk = [start]
        while len(walk) < self.walk_length:
            neighbors = list(graph.neighbors(walk[-1]))
            if not neighbors:
                break
            walk.append(np.random.choice(neighbors))
        return walk

    def fit(self, graph_data: BipartiteGraphData) -> "Node2VecModel":
        import networkx as nx

        graph = graph_data.graph
        self.idx_to_node = list(graph.nodes())
        self.node_to_idx = {node: idx for idx, node in enumerate(self.idx_to_node)}
        walks = []
        nodes = self.idx_to_node.copy()
        for _ in range(self.num_walks):
            np.random.shuffle(nodes)
            for node in nodes:
                walks.append(self._random_walk(graph, node))

        pairs = []
        for walk in walks:
            for i, center in enumerate(walk):
                left = max(0, i - self.window_size)
                right = min(len(walk), i + self.window_size + 1)
                for j in range(left, right):
                    if i == j:
                        continue
                    pairs.append((self.node_to_idx[center], self.node_to_idx[walk[j]]))

        if not pairs:
            raise ValueError("No training pairs generated for Node2Vec")

        center_idx = torch.tensor([p[0] for p in pairs], dtype=torch.long)
        context_idx = torch.tensor([p[1] for p in pairs], dtype=torch.long)
        dataset = TensorDataset(center_idx, context_idx)
        loader = DataLoader(dataset, batch_size=1024, shuffle=True)

        embeddings = nn.Embedding(len(self.idx_to_node), self.embedding_dim)
        context_embeddings = nn.Embedding(len(self.idx_to_node), self.embedding_dim)
        optimizer = torch.optim.Adam(list(embeddings.parameters()) + list(context_embeddings.parameters()), lr=self.learning_rate)

        for _ in range(self.epochs):
            for center_batch, context_batch in loader:
                neg_batch = torch.randint(0, len(self.idx_to_node), (len(center_batch), self.negative_samples), dtype=torch.long)
                center_vec = embeddings(center_batch)
                context_vec = context_embeddings(context_batch)
                pos_score = torch.sum(center_vec * context_vec, dim=-1)
                pos_loss = torch.log(torch.sigmoid(pos_score) + 1e-9).mean()
                neg_vec = context_embeddings(neg_batch)
                neg_score = torch.sum(center_vec.unsqueeze(1) * neg_vec, dim=-1)
                neg_loss = torch.log(torch.sigmoid(-neg_score) + 1e-9).mean()
                loss = -(pos_loss + neg_loss)
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

        with torch.no_grad():
            matrix = embeddings.weight.detach().cpu().numpy()
        self.embeddings = {node: matrix[idx] for idx, node in enumerate(self.idx_to_node)}
        return self

    def embedding(self, node_id: str) -> np.ndarray:
        key = node_id if node_id.startswith(("u:", "i:")) else node_id
        if key not in self.embeddings:
            return np.zeros(self.embedding_dim, dtype=np.float32)
        return self.embeddings[key]


class LightGCN(nn.Module):
    def __init__(self, num_users: int, num_items: int, embedding_dim: int = 64, num_layers: int = 2):
        super().__init__()
        self.num_users = num_users
        self.num_items = num_items
        self.embedding_dim = embedding_dim
        self.num_layers = num_layers
        self.user_embedding = nn.Embedding(num_users, embedding_dim)
        self.item_embedding = nn.Embedding(num_items, embedding_dim)
        nn.init.xavier_uniform_(self.user_embedding.weight)
        nn.init.xavier_uniform_(self.item_embedding.weight)

    def propagate(self, adj: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        all_embeddings = torch.cat([self.user_embedding.weight, self.item_embedding.weight], dim=0)
        layer_embeddings = [all_embeddings]
        current = all_embeddings
        for _ in range(self.num_layers):
            current = torch.matmul(adj, current)
            layer_embeddings.append(current)
        mean_embedding = torch.stack(layer_embeddings, dim=0).mean(dim=0)
        user_final = mean_embedding[: self.num_users]
        item_final = mean_embedding[self.num_users :]
        return user_final, item_final

    def forward(self, users: torch.Tensor, pos_items: torch.Tensor, neg_items: torch.Tensor, adj: torch.Tensor) -> torch.Tensor:
        user_final, item_final = self.propagate(adj)
        user_vec = user_final[users]
        pos_vec = item_final[pos_items]
        neg_vec = item_final[neg_items]
        pos_score = torch.sum(user_vec * pos_vec, dim=-1)
        neg_score = torch.sum(user_vec * neg_vec, dim=-1)
        loss = -torch.log(torch.sigmoid(pos_score - neg_score) + 1e-9).mean()
        return loss

    def score(self, users: torch.Tensor, item_matrix: torch.Tensor, adj: torch.Tensor) -> torch.Tensor:
        user_final, item_final = self.propagate(adj)
        return torch.matmul(user_final[users], item_final.t())
