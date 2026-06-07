from qdrant_client.http import AsyncApiClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct, Filter, FieldCondition, MatchValue, Range
from app.core.config import settings
from typing import List, Dict, Any, Optional


class QdrantClient:
    def __init__(self, url: str = None, api_key: str | None = None):
        self.url = url or settings.QDRANT_URL
        self.api_key = api_key or settings.QDRANT_API_KEY
        self.collection = settings.COLLECTION
        self.dim = settings.VECTOR_SIZE
        self._client: Optional[AsyncApiClient] = None

    async def client(self) -> AsyncApiClient:
        if self._client is None:
            self._client = AsyncApiClient(url=self.url, api_key=self.api_key)
        return self._client

    async def create_collection(self, collection: Optional[str] = None, dim: Optional[int] = None):
        name = collection or self.collection
        d = dim or self.dim
        client = await self.client()
        await client.recreate_collection(collection_name=name, vectors_config=VectorParams(size=d, distance=Distance.COSINE))
        return True

    async def upsert_points(self, collection: Optional[str], points: List[PointStruct]):
        client = await self.client()
        coll = collection or self.collection
        await client.upsert(collection_name=coll, points=points)

    async def search(self, vector: List[float], top: int = 10, collection: Optional[str] = None, filter: Optional[Filter] = None):
        client = await self.client()
        coll = collection or self.collection
        res = await client.search(collection_name=coll, query_vector=vector, limit=top, query_filter=filter)
        return res

    async def scroll(self, collection: Optional[str] = None, limit: int = 100, offset: int = 0, filter: Optional[Filter] = None):
        client = await self.client()
        coll = collection or self.collection
        res = await client.scroll(collection_name=coll, limit=limit, offset=offset, filter=filter)
        return res

    async def delete(self, ids: List[str], collection: Optional[str] = None):
        client = await self.client()
        coll = collection or self.collection
        await client.delete(collection_name=coll, points_selector=ids)

    async def collection_info(self, collection: Optional[str] = None):
        client = await self.client()
        coll = collection or self.collection
        return await client.get_collection(coll)


qdrant = QdrantClient()
