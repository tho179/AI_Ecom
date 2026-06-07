from qdrant_client.http import AsyncApiClient
from app.core.config import settings
from typing import List, Optional


class QdrantClientWrapper:
    def __init__(self, url: str = None, api_key: Optional[str] = None, collection: str = None):
        self.url = url or settings.QDRANT_URL
        self.api_key = api_key or settings.QDRANT_API_KEY
        self.collection = collection or settings.QDRANT_COLLECTION
        self._client: Optional[AsyncApiClient] = None

    async def get_client(self) -> AsyncApiClient:
        if self._client is None:
            self._client = AsyncApiClient(url=self.url, api_key=self.api_key)
        return self._client

    async def upsert(self, id: str, vector: List[float], payload: dict):
        client = await self.get_client()
        await client.upsert(collection_name=self.collection, points=[{
            "id": id,
            "vector": vector,
            "payload": payload,
        }])

    async def semantic_search(self, vector: List[float], top: int = 10):
        client = await self.get_client()
        res = await client.search(collection_name=self.collection, query_vector=vector, limit=top)
        # res is list of ScoredPoint
        results = []
        for p in res:
            results.append({"id": p.id, "score": p.score, "payload": p.payload})
        return results
