from app.db.neo4j_client import neo4j
from typing import Dict, List


async def load_nodes(label: str, nodes: List[Dict]):
    """Load nodes of a given label. Nodes is list of dicts containing id property and other properties.
    The id property name is inferred by label (e.g., Product -> productId) or provided as 'id' in dict.
    """
    # infer id property
    id_prop = f"{label[0].lower()}{label[1:]}Id"  # e.g., Product -> productId

    for n in nodes:
        node_id = n.get("id") or n.get(id_prop)
        if not node_id:
            raise ValueError(f"Missing id for node label {label}: {n}")
        props = {k: v for k, v in n.items() if k != "id"}
        params = {"id": str(node_id), **props}
        set_clause = ", ".join([f"n.{k} = ${k}" for k in props.keys()]) if props else ""
        query = f"MERGE (n:{label} {{{id_prop}: $id}})"
        if set_clause:
            query += f"\nSET {set_clause}"
        await neo4j.run_write(query, params)
