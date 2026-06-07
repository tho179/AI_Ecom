from app.repositories.search_repo import SearchRepository
from app.services.vector_client import QdrantClientWrapper
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.document import Document
from app.schemas.search import DocumentIn
import uuid
from typing import List


class SearchService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = SearchRepository(db)
        self.vector_client = QdrantClientWrapper()

    async def index_document(self, payload: DocumentIn):
        doc = Document(document_id=payload.document_id, title=payload.title, content=payload.content)
        created = await self.repo.upsert_document(doc)
        # if vector provided, upsert into qdrant
        if payload.vector:
            await self.vector_client.upsert(id=str(payload.document_id), vector=payload.vector, payload={"title": payload.title})
        return created

    async def full_text_search(self, query: str, limit: int = 10):
        return await self.repo.full_text_search(query, limit=limit)

    async def autocomplete(self, q: str, limit: int = 10):
        return await self.repo.autocomplete(q, limit=limit)

    async def semantic_search(self, vector: List[float], top: int = 10):
        return await self.vector_client.semantic_search(vector=vector, top=top)
