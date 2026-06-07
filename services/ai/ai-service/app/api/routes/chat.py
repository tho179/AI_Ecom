from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chatbot_service import chatbot_service
from app.db.redis_client import redis
from app.db.qdrant_client import qdrant
from app.db.neo4j_client import neo4j_client
from app.db import redis_client

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
async def chat(req: ChatRequest):
    resp = await chatbot_service.chat(req.user_id, req.message, req.history)
    return {"reply": resp.get("reply"), "source_documents": resp.get("sources")}
