from fastapi import APIRouter, HTTPException
from typing import List
from pydantic import BaseModel
from app.services.queries import recommend_similar_products, recommend_for_user_session, search_keyword_map, build_grag_context_for_query

router = APIRouter(prefix="/query", tags=["query"])


class ProductQuery(BaseModel):
    product_id: str
    limit: int = 10


class UserQuery(BaseModel):
    user_id: str
    limit: int = 20


@router.post("/recommend/similar")
async def recommend_similar(q: ProductQuery):
    res = await recommend_similar_products(q.product_id, q.limit)
    return res


@router.post("/recommend/user")
async def recommend_user(q: UserQuery):
    res = await recommend_for_user_session(q.user_id, q.limit)
    return res


@router.get("/keyword")
async def keyword_map(text: str, limit: int = 10):
    res = await search_keyword_map(text, limit=limit)
    return res


@router.get("/grag")
async def grag(text: str):
    ctx = await build_grag_context_for_query(text)
    return ctx
