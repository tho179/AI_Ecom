from qdrant_client import AsyncQdrantClient
from app.core.config import settings
from typing import List, Optional


class QdrantWrapper:
    def __init__(self, url: str = None, api_key: Optional[str] = None, collection: Optional[str] = None):
        self.url = url or settings.QDRANT_URL
        self.api_key = api_key or settings.QDRANT_API_KEY
        self.collection = collection or settings.QDRANT_COLLECTION
        self._client: Optional[AsyncQdrantClient] = None

    async def get_client(self) -> AsyncQdrantClient:
        if self._client is None:
            self._client = AsyncQdrantClient(url=self.url, api_key=self.api_key)
        return self._client

    async def upsert(self, id: str, vector: List[float], payload: dict):
        client = await self.get_client()
        await client.upsert(collection_name=self.collection, points=[{"id": id, "vector": vector, "payload": payload}])

    async def search(self, vector: List[float], top: int = 10):
        client = await self.get_client()
        res = await client.search(collection_name=self.collection, query_vector=vector, limit=top)
        return res

    async def search_by_text(self, text: str, top: int = 10):
        # Qdrant does not support text search natively; assuming payload contains searchable fields
        client = await self.get_client()
        # naive: search vector for embedding of text should be called externally
        raise NotImplementedError("Use embeddings + search for text queries")


qdrant = QdrantWrapper()
