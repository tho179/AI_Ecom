from app.core.openai_client import openai_client
from app.db.qdrant_client import qdrant
from app.core.config import settings
from typing import List


class EmbeddingService:
    def __init__(self):
        self.client = openai_client
        self.qdrant = qdrant

    async def embed_and_store(self, document_id: str, text: str, metadata: dict = None):
        vectors = await self.client.embeddings(model=settings.EMBEDDING_MODEL, input=[text])
        vector = vectors[0]
        await self.qdrant.upsert(id=document_id, vector=vector, payload={"text": text, **(metadata or {})})
        return vector

    async def embed_text(self, text: str) -> List[float]:
        vectors = await self.client.embeddings(model=settings.EMBEDDING_MODEL, input=[text])
        return vectors[0]


embedding_service = EmbeddingService()
