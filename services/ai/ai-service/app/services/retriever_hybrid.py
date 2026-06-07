from app.services.embedding_service import embedding_service
from app.db.qdrant_client import qdrant
from typing import List


class HybridRetriever:
    def __init__(self):
        self.embedding = embedding_service
        self.qdrant = qdrant

    async def retrieve(self, query: str, top_k: int = 5):
        # embed query
        vec = await self.embedding.embed_text(query)
        hits = await self.qdrant.search(vector=vec, top=top_k)
        # map results
        results = []
        for p in hits:
            results.append({"id": p.id, "score": p.score, "payload": p.payload})
        return results


hybrid_retriever = HybridRetriever()
