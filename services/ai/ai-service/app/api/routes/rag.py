from fastapi import APIRouter
from app.services.retriever_hybrid import hybrid_retriever
from typing import List

router = APIRouter(prefix="/rag", tags=["rag"])


@router.get("/hybrid")
async def hybrid(query: str, top_k: int = 5):
    results = await hybrid_retriever.retrieve(query, top_k=top_k)
    return results
