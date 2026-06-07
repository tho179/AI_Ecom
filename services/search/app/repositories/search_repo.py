from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, text
from app.models.document import Document
from typing import List, Optional


class SearchRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def upsert_document(self, doc: Document) -> Document:
        self.db.add(doc)
        await self.db.flush()
        await self.db.refresh(doc)
        return doc

    async def get_document(self, document_id) -> Optional[Document]:
        q = await self.db.execute(select(Document).filter(Document.document_id == document_id))
        return q.scalars().first()

    async def full_text_search(self, query: str, limit: int = 10) -> List[dict]:
        # Use PostgreSQL full-text search functions
        sql = text("""
            SELECT document_id, title, ts_headline('english', content, plainto_tsquery(:q)) AS snippet,
                   ts_rank_cd(to_tsvector('english', content), plainto_tsquery(:q)) AS rank
            FROM search_svc.document
            WHERE to_tsvector('english', content) @@ plainto_tsquery(:q)
            ORDER BY rank DESC
            LIMIT :limit
        """)
        res = await self.db.execute(sql.bindparams(q=query, limit=limit))
        rows = res.fetchall()
        results = []
        for r in rows:
            results.append({"document_id": r[0], "title": r[1], "snippet": r[2], "rank": float(r[3])})
        return results

    async def autocomplete(self, q: str, limit: int = 10) -> List[dict]:
        # simple prefix match on title
        stmt = select(Document.document_id, Document.title).where(Document.title.ilike(f"{q}%")).limit(limit)
        res = await self.db.execute(stmt)
        rows = res.fetchall()
        return [{"document_id": r[0], "title": r[1]} for r in rows]
