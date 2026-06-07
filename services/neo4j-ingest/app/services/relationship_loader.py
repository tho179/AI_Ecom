from app.db.neo4j_client import neo4j
from typing import Dict, List


async def load_relationships(relations: List[Dict]):
    """Each relation dict should contain: from_label, from_id, to_label, to_id, rel_type, and optional properties dict."""
    for r in relations:
        from_label = r["from_label"]
        to_label = r["to_label"]
        rel_type = r["rel_type"]
        from_id = r.get("from_id") or r.get("from")
        to_id = r.get("to_id") or r.get("to")
        from_id_prop = f"{from_label[0].lower()}{from_label[1:]}Id"
        to_id_prop = f"{to_label[0].lower()}{to_label[1:]}Id"

        params = {"from_id": str(from_id), "to_id": str(to_id)}
        query = (
            f"MATCH (a:{from_label} {{{from_id_prop}: $from_id}}), (b:{to_label} {{{to_id_prop}: $to_id}})"
            f"\nMERGE (a)-[r:{rel_type}]->(b)"
        )
        # set rel props
        props = r.get("properties", {})
        if props:
            set_clause = ", ".join([f"r.{k} = ${k}" for k in props.keys()])
            query += f"\nSET {set_clause}"
            params.update(props)

        await neo4j.run_write(query, params)
