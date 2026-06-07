from fastapi import APIRouter
from app.services.recommendation_service import recommendation_service

router = APIRouter(prefix="/recommend", tags=["recommend"])


@router.get("/by_text")
async def by_text(q: str, top_k: int = 10):
    return await recommendation_service.recommend_by_text(q, top_k=top_k)


@router.post("/similar")
async def similar(vector: list, top_k: int = 10):
    return await recommendation_service.recommend_similar(vector, top_k=top_k)
