from app.db.qdrant_client import qdrant
from app.services.embedding_service import embedding_service
from typing import List


class RecommendationService:
    def __init__(self):
        self.qdrant = qdrant
        self.embedding = embedding_service

    async def recommend_by_text(self, text: str, top_k: int = 10):
        vec = await self.embedding.embed_text(text)
        hits = await self.qdrant.search(vector=vec, top=top_k)
        return [{"id": p.id, "score": p.score, "payload": p.payload} for p in hits]

    async def recommend_similar(self, item_vector: List[float], top_k: int = 10):
        hits = await self.qdrant.search(vector=item_vector, top=top_k)
        return [{"id": p.id, "score": p.score, "payload": p.payload} for p in hits]


recommendation_service = RecommendationService()
