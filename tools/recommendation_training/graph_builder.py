import networkx as nx
import pandas as pd
from typing import Tuple


def build_item_cooccurrence_graph(interactions: pd.DataFrame, user_col: str = "user_id", item_col: str = "item_id", window_size: int = 5) -> nx.Graph:
    """Build an undirected item-item co-occurrence graph from user interaction sequences.
    For each user, sort interactions by time if available and slide a window to add co-occurrence edges.
    Edge weight is incremented by co-occurrence counts.
    """
    G = nx.Graph()
    # ensure interactions grouped by user and ordered
    grouped = interactions.groupby(user_col)
    for u, group in grouped:
        seq = list(group[item_col])
        n = len(seq)
        for i in range(n):
            for j in range(i+1, min(i+window_size, n)):
                a = seq[i]
                b = seq[j]
                if a == b:
                    continue
                if G.has_edge(a, b):
                    G[a][b]['weight'] += 1
                else:
                    G.add_edge(a, b, weight=1)
    return G


def build_bipartite_user_item_graph(interactions: pd.DataFrame, user_col: str = "user_id", item_col: str = "item_id") -> nx.Graph:
    B = nx.Graph()
    for _, row in interactions.iterrows():
        u = f"u:{row[user_col]}"
        i = f"i:{row[item_col]}"
        B.add_node(u, bipartite=0)
        B.add_node(i, bipartite=1)
        if B.has_edge(u, i):
            B[u][i]['weight'] += 1
        else:
            B.add_edge(u, i, weight=1)
    return B
