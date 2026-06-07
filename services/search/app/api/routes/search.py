from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.search_service import SearchService
from app.schemas.search import DocumentIn, FullTextSearchResult, SemanticSearchResult, AutocompleteItem
from typing import List

router = APIRouter(prefix="/search", tags=["search"])


@router.post("/index")
async def index_document(payload: DocumentIn, db: AsyncSession = Depends(get_db)):
    svc = SearchService(db)
    created = await svc.index_document(payload)
    return {"indexed": True, "document_id": str(created.document_id)}


@router.get("/full", response_model=List[FullTextSearchResult])
async def full_text(query: str, limit: int = 10, db: AsyncSession = Depends(get_db)):
    svc = SearchService(db)
    results = await svc.full_text_search(query, limit=limit)
    return results


@router.get("/autocomplete", response_model=List[AutocompleteItem])
async def autocomplete(q: str, limit: int = 10, db: AsyncSession = Depends(get_db)):
    svc = SearchService(db)
    results = await svc.autocomplete(q, limit=limit)
    return results


@router.post("/semantic", response_model=List[SemanticSearchResult])
async def semantic_search(vector: List[float], top: int = 10, db: AsyncSession = Depends(get_db)):
    svc = SearchService(db)
    results = await svc.semantic_search(vector=vector, top=top)
    # map results
    mapped = []
    for r in results:
        mapped.append({"document_id": r["id"], "title": r.get("payload", {}).get("title"), "score": r["score"]})
    return mapped
