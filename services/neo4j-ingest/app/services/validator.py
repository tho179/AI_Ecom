from app.db.neo4j_client import neo4j
from typing import List


EXPECTED_CONSTRAINTS = [
    ("User", "userId"),
    ("Product", "productId"),
    ("Category", "categoryId"),
    ("Brand", "brandId"),
    ("Review", "reviewId"),
    ("Recommendation", "recommendationId"),
    ("Embedding", "embeddingId"),
]


async def validate_constraints() -> List[str]:
    """Returns list of missing constraints descriptions."""
    # SHOW CONSTRAINTS works in Neo4j 4/5; we'll query and parse
    records = await neo4j.run("SHOW CONSTRAINTS")
    existing = []
    for r in records:
        # r is dict with keys including 'name' and 'labelsOrTypes' and 'properties'
        labels = r.get("labelsOrTypes") or r.get("labels") or []
        props = r.get("properties") or []
        if labels and props:
            existing.append((labels[0], props[0]))

    missing = []
    for label, prop in EXPECTED_CONSTRAINTS:
        if (label, prop) not in existing:
            missing.append(f"Constraint missing for {label}.{prop}")
    return missing


async def validate_counts(sample_checks: dict) -> List[str]:
    """sample_checks: {label: min_count} -> returns messages if below expected counts"""
    errors = []
    for label, min_count in sample_checks.items():
        q = f"MATCH (n:{label}) RETURN count(n) as cnt"
        res = await neo4j.run(q)
        cnt = res[0].get("cnt", 0) if res else 0
        if cnt < min_count:
            errors.append(f"Label {label} count {cnt} < expected {min_count}")
    return errors
