from fastapi import APIRouter, Depends, HTTPException
from app.schemas.embedding import EmbeddingRequest, EmbeddingResponse
from app.services.embedding_service import embedding_service

router = APIRouter(prefix="/embeddings", tags=["embeddings"])


@router.post("/", response_model=EmbeddingResponse)
async def embed(req: EmbeddingRequest):
    vec = await embedding_service.embed_and_store(str(req.document_id), req.text)
    return {"document_id": req.document_id, "vector": vec}
