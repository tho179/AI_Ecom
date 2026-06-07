import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
import numpy as np
from scipy.sparse import coo_matrix
from typing import List, Tuple


class InteractionDataset(Dataset):
    def __init__(self, user_item_pairs: List[Tuple[int, int]], num_items: int, num_negatives: int = 1):
        self.ui = user_item_pairs
        self.num_items = num_items
        self.num_negatives = num_negatives

    def __len__(self):
        return len(self.ui)

    def __getitem__(self, idx):
        u, i = self.ui[idx]
        negs = np.random.randint(0, self.num_items, size=self.num_negatives)
        return u, i, negs


class LightGCN(nn.Module):
    def __init__(self, num_users: int, num_items: int, embedding_dim: int, adjacency: coo_matrix, n_layers: int = 3):
        super().__init__()
        self.num_users = num_users
        self.num_items = num_items
        self.embedding_dim = embedding_dim
        self.n_layers = n_layers
        self.user_emb = nn.Embedding(num_users, embedding_dim)
        self.item_emb = nn.Embedding(num_items, embedding_dim)
        # adjacency should be normalized sparse matrix
        self.register_buffer("adj_row", torch.from_numpy(adjacency.row.astype(np.int64)))
        self.register_buffer("adj_col", torch.from_numpy(adjacency.col.astype(np.int64)))
        self.register_buffer("adj_val", torch.from_numpy(adjacency.data.astype(np.float32)))

    def normalize_adj(self, edge_index, edge_weight, num_nodes):
        # not used; assuming adjacency passed is normalized
        return edge_index, edge_weight

    def propagate(self, embeddings):
        # simple dense propagation using sparse indices
        # reconstruct sparse matrix multiplication manually
        row = self.adj_row
        col = self.adj_col
        val = self.adj_val
        out = torch.zeros_like(embeddings)
        out.index_add_(0, row, embeddings[col] * val.unsqueeze(1))
        return out

    def forward(self):
        all_emb = torch.cat([self.user_emb.weight, self.item_emb.weight], dim=0)
        embs = [all_emb]
        for _ in range(self.n_layers):
            all_emb = self.propagate(all_emb)
            embs.append(all_emb)
        embs = torch.stack(embs, dim=1)
        final_emb = embs.mean(dim=1)
        u_emb = final_emb[:self.num_users]
        i_emb = final_emb[self.num_users:]
        return u_emb, i_emb

    def predict(self, users: torch.LongTensor, items: torch.LongTensor):
        u_emb, i_emb = self.forward()
        return (u_emb[users] * i_emb[items]).sum(dim=1)


def bpr_loss(pos_scores, neg_scores):
    # pos_scores: (batch,), neg_scores: (batch, neg)
    x = pos_scores.unsqueeze(1) - neg_scores
    return -F.logsigmoid(x).mean()


def train_lightgcn(model: LightGCN, train_pairs: List[Tuple[int,int]], num_items: int, epochs: int=10, batch_size: int=1024, lr: float=1e-3, device: str='cpu'):
    dataset = InteractionDataset(train_pairs, num_items)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=True, num_workers=0)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    model.to(device)
    for epoch in range(epochs):
        model.train()
        total_loss = 0.0
        for u, i, negs in loader:
            u = u.long().to(device)
            i = i.long().to(device)
            negs = negs.long().to(device)
            pos_scores = model.predict(u, i)
            # compute neg scores per negative sample
            neg_scores = torch.stack([model.predict(u, negs[:, j]) for j in range(negs.shape[1])], dim=1)
            loss = bpr_loss(pos_scores, neg_scores)
            opt.zero_grad()
            loss.backward()
            opt.step()
            total_loss += loss.item()
        print(f"Epoch {epoch+1}/{epochs}, loss={total_loss/len(loader):.4f}")
    return model
