from app.db.qdrant_client import qdrant
from app.core.embedding_client import embed_client
from app.core.config import settings
from qdrant_client.http.models import Filter, FieldCondition, MatchValue, Range
from typing import List, Dict, Any, Optional
import numpy as np


def build_qdrant_filter(filters: Dict[str, Any]) -> Optional[Filter]:
    if not filters:
        return None
    conditions = []
    for k, v in filters.items():
        # handle range
        if isinstance(v, dict) and ("gte" in v or "lte" in v):
            rc = Range(gte=v.get("gte"), lte=v.get("lte"))
            conditions.append(FieldCondition(key=k, range=rc))
        elif isinstance(v, list):
            conditions.append(FieldCondition(key=k, match=MatchValue(any=v)))
        else:
            conditions.append(FieldCondition(key=k, match=MatchValue(value=v)))
    return Filter(must=conditions)


def lexical_boost_score(item: Dict[str, Any], query: str) -> float:
    # simple lexical match: check presence in title or tags
    q = query.lower()
    score = 0.0
    title = (item.get("payload") or {}).get("title") or ""
    if q in title.lower():
        score += 0.15
    tags = (item.get("payload") or {}).get("tags") or []
    for t in tags:
        if q in str(t).lower():
            score += 0.05
    return score


def hybrid_score(similarity_score: float, metadata_match: float, lexical: float, quality_score: float = 0.0, freshness: float = 0.0) -> float:
    # weights per design
    return 0.55 * similarity_score + 0.20 * metadata_match + 0.15 * lexical + 0.05 * freshness + 0.05 * quality_score


async def hybrid_search(query: str, collection: Optional[str] = None, top_k: int = 10, filters: Dict[str, Any] = None, rerank: bool = True) -> Dict[str, Any]:
    vec = await embed_client.embed(settings.EMBEDDING_MODEL, [query])
    v = vec[0]
    v = (np.array(v) / np.linalg.norm(v)).tolist()
    qfilter = build_qdrant_filter(filters or {})
    results = await qdrant.search(vector=v, top=top_k * 3, collection=collection, filter=qfilter)
    items = []
    for p in results:
        payload = p.payload or {}
        # metadata match: simple boolean fraction of matching filter fields
        metadata_match = 0.0
        if filters:
            matches = 0
            for k, val in filters.items():
                if k in payload:
                    if isinstance(val, list) and payload.get(k) in val:
                        matches += 1
                    elif not isinstance(val, list) and payload.get(k) == val:
                        matches += 1
            metadata_match = matches / max(1, len(filters))
        lexical = lexical_boost_score({"payload": payload}, query)
        quality = float(payload.get("quality_score") or 0.0)
        freshness = 0.0
        score = hybrid_score(p.score, metadata_match, lexical, quality, freshness)
        items.append({"id": p.id, "score": score, "raw_score": p.score, "payload": payload})

    # rerank and trim
    if rerank:
        items = sorted(items, key=lambda x: x["score"], reverse=True)[:top_k]
    else:
        items = items[:top_k]

    return {"query": query, "collection": collection or settings.COLLECTION, "results": items}
