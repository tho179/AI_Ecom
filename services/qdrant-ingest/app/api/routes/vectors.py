from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from app.services.ingest import create_collection, ingest_document
from app.services.retrieval import hybrid_search
from app.db.qdrant_client import qdrant

router = APIRouter(prefix="/v1/vector", tags=["vector"])


class CreateCollectionPayload(BaseModel):
    collection: str
    dim: Optional[int]


class UpsertDocPayload(BaseModel):
    collection: Optional[str]
    document_id: str
    text: str
    metadata: Dict[str, Any]


class SearchPayload(BaseModel):
    collection: Optional[str]
    query: str
    top_k: Optional[int] = 10
    filters: Optional[Dict[str, Any]] = None
    rerank: Optional[bool] = True


@router.put("/create")
async def api_create_collection(p: CreateCollectionPayload):
    try:
        await create_collection(p.collection, p.dim)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"created": True}


@router.post("/upsert")
async def api_upsert_doc(p: UpsertDocPayload):
    try:
        coll = p.collection or None
        n = await ingest_document(coll or None, p.document_id, p.text, p.metadata)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"upserted_chunks": n}


@router.post("/search")
async def api_search(p: SearchPayload):
    try:
        res = await hybrid_search(p.query, collection=p.collection, top_k=p.top_k, filters=p.filters, rerank=p.rerank)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return res


@router.get("/stats")
async def api_stats(collection: Optional[str] = None):
    try:
        info = await qdrant.collection_info(collection)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return info
