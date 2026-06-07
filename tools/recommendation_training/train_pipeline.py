import argparse
import os
import pandas as pd
import numpy as np
import torch
from data_preprocess import load_interactions, train_val_test_split, build_id_mappings
from graph_builder import build_item_cooccurrence_graph
from node2vec import train_node2vec_embeddings
from lightgcn import LightGCN, train_lightgcn
from metrics import precision_at_k, recall_at_k, ndcg_at_k
from scipy.sparse import coo_matrix
import networkx as nx


def run(args):
    df = load_interactions(args.input, user_col=args.user_col, item_col=args.item_col, time_col=args.time_col)
    train, val, test = train_val_test_split(df, user_col=args.user_col, item_col=args.item_col, test_ratio=args.test_ratio, val_ratio=args.val_ratio, time_col=args.time_col)
    user2id, item2id = build_id_mappings(train, user_col=args.user_col, item_col=args.item_col)

    # build item-item graph for node2vec
    graph = build_item_cooccurrence_graph(train, user_col=args.user_col, item_col=args.item_col, window_size=args.window_size)
    # train node2vec embeddings
    print("Training Node2Vec embeddings...")
    embeddings, w2v_model = train_node2vec_embeddings(graph, embedding_dim=args.n2v_dim, walk_length=args.walk_length, num_walks=args.num_walks, window=args.w2v_window, epochs=args.w2v_epochs, workers=1)

    # Prepare LightGCN training data
    # map train interactions to ids (only include items in item2id)
    train_pairs = []
    for _, r in train.iterrows():
        u = user2id.get(r[args.user_col])
        i = item2id.get(r[args.item_col])
        if u is None or i is None:
            continue
        train_pairs.append((u, i))

    num_users = len(user2id)
    num_items = len(item2id)

    # build normalized adjacency matrix for LightGCN
    rows = []
    cols = []
    data = []
    for u, i in train_pairs:
        rows.append(u)
        cols.append(i + num_users)
        data.append(1.0)
        # symmetric
        rows.append(i + num_users)
        cols.append(u)
        data.append(1.0)

    num_nodes = num_users + num_items
    adj = coo_matrix((np.array(data), (np.array(rows), np.array(cols))), shape=(num_nodes, num_nodes))
    # normalize adjacency by row sum
    rowsum = np.array(adj.sum(axis=1)).squeeze()
    rowsum[rowsum == 0] = 1
    inv_rowsum = 1.0 / rowsum
    D_inv = inv_rowsum[adj.row]
    adj.data = adj.data * D_inv

    # instantiate and train LightGCN
    model = LightGCN(num_users=num_users, num_items=num_items, embedding_dim=args.lgcn_dim, adjacency=adj, n_layers=args.lgcn_layers)
    print("Training LightGCN...")
    model = train_lightgcn(model, train_pairs, num_items, epochs=args.lgcn_epochs, batch_size=args.batch_size, lr=args.lr, device=args.device)

    # Evaluation: generate top-k recommendations for each user in test and compute metrics
    # Build ground truth list and candidate ranking using dot product of embeddings
    print("Evaluating...")
    # prepare item embeddings from LightGCN
    model.eval()
    with torch.no_grad():
        u_emb, i_emb = model.forward()
    u_emb = u_emb.cpu().numpy()
    i_emb = i_emb.cpu().numpy()

    # prepare test ground truth per user
    test_gt = {}
    for _, r in test.iterrows():
        u = r[args.user_col]
        it = r[args.item_col]
        if u not in test_gt:
            test_gt[u] = []
        test_gt[u].append(it)

    recommended = []
    ground_truth = []
    for u_raw, u_idx in user2id.items():
        # skip users with no ground truth
        if u_raw not in test_gt:
            continue
        scores = i_emb.dot(u_emb[u_idx])
        # rank items by score
        topk_idxs = np.argsort(-scores)[:args.k]
        # map back to raw item ids: build reverse mapping
        rev_item = {v: k for k, v in item2id.items()}
        recs = [rev_item[i] for i in topk_idxs if i in rev_item]
        recommended.append(recs)
        ground_truth.append(test_gt[u_raw])

    p = precision_at_k(recommended, ground_truth, k=args.k)
    r = recall_at_k(recommended, ground_truth, k=args.k)
    nd = ndcg_at_k(recommended, ground_truth, k=args.k)
    print(f"Precision@{args.k}={p:.4f}, Recall@{args.k}={r:.4f}, NDCG@{args.k}={nd:.4f}")


if __name__ == '__main__':
    import torch
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--user_col', default='user_id')
    parser.add_argument('--item_col', default='item_id')
    parser.add_argument('--time_col', default=None)
    parser.add_argument('--test_ratio', type=float, default=0.2)
    parser.add_argument('--val_ratio', type=float, default=0.1)
    parser.add_argument('--window_size', type=int, default=5)
    parser.add_argument('--n2v_dim', type=int, default=128)
    parser.add_argument('--walk_length', type=int, default=30)
    parser.add_argument('--num_walks', type=int, default=10)
    parser.add_argument('--w2v_window', type=int, default=5)
    parser.add_argument('--w2v_epochs', type=int, default=5)
    parser.add_argument('--lgcn_dim', type=int, default=64)
    parser.add_argument('--lgcn_layers', type=int, default=3)
    parser.add_argument('--lgcn_epochs', type=int, default=10)
    parser.add_argument('--batch_size', type=int, default=1024)
    parser.add_argument('--lr', type=float, default=1e-3)
    parser.add_argument('--device', default='cpu')
    parser.add_argument('--k', type=int, default=10)
    args = parser.parse_args()
    run(args)
