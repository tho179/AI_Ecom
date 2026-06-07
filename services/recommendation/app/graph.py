from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

import networkx as nx
import pandas as pd


@dataclass
class BipartiteGraphData:
    graph: nx.Graph
    user_nodes: List[str]
    item_nodes: List[str]


class InteractionGraphBuilder:
    def build(self, interactions: pd.DataFrame) -> BipartiteGraphData:
        graph = nx.Graph()
        user_nodes = sorted(interactions["user_id"].unique().tolist())
        item_nodes = sorted(interactions["item_id"].unique().tolist())

        for user_id in user_nodes:
            graph.add_node(f"u:{user_id}", node_type="user", raw_id=user_id)
        for item_id in item_nodes:
            graph.add_node(f"i:{item_id}", node_type="item", raw_id=item_id)

        for row in interactions.itertuples(index=False):
            user_node = f"u:{row.user_id}"
            item_node = f"i:{row.item_id}"
            graph.add_edge(
                user_node,
                item_node,
                weight=float(row.score),
                last_event_at=str(row.last_event_at),
                event_count=int(row.event_count),
            )
        return BipartiteGraphData(graph=graph, user_nodes=user_nodes, item_nodes=item_nodes)
