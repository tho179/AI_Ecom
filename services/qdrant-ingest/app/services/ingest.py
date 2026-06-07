import uuid
from typing import List, Dict, Any
from app.services.chunker import simple_chunk_text
from app.core.embedding_client import embed_client
from app.db.qdrant_client import qdrant
from qdrant_client.http.models import PointStruct
from app.core.config import settings
import numpy as np


async def create_collection(collection: str = None, dim: int = None):
    return await qdrant.create_collection(collection=collection, dim=dim)


def l2_normalize(v: List[float]) -> List[float]:
    a = np.array(v, dtype=float)
    norm = np.linalg.norm(a)
    if norm == 0:
        return a.tolist()
    return (a / norm).tolist()


async def ingest_document(collection: str, document_id: str, text: str, metadata: Dict[str, Any], chunk_chars: int = 1000, overlap: int = 200):
    """Chunk the document, compute embeddings in batches, normalize, and upsert into Qdrant."""
    chunks = simple_chunk_text(text, max_chars=chunk_chars, overlap=overlap)
    if not chunks:
        return 0
    # compute embeddings in batch
    vectors = await embed_client.embed(settings.EMBEDDING_MODEL, chunks)
    points = []
    for i, (chunk_text, vec) in enumerate(zip(chunks, vectors)):
        vecn = l2_normalize(vec)
        point_id = f"{document_id}::chunk::{i}"
        payload = {
            "id": point_id,
            "collection": collection,
            "source_type": metadata.get("source_type"),
            "source_id": metadata.get("source_id"),
            "entity_type": metadata.get("entity_type"),
            "entity_id": metadata.get("entity_id"),
            "document_id": document_id,
            "chunk_id": f"{i}",
            "title": metadata.get("title"),
            "text": chunk_text,
            "language": metadata.get("language"),
            "locale": metadata.get("locale"),
            "brand_id": metadata.get("brand_id"),
            "category_id": metadata.get("category_id"),
            "product_id": metadata.get("product_id"),
            "token_count": len(chunk_text.split()),
            "embedding_model": settings.EMBEDDING_MODEL,
        }
        points.append(PointStruct(id=point_id, vector=vecn, payload=payload))

    await qdrant.upsert_points(collection=collection, points=points)
    return len(points)
