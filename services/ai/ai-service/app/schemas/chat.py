from pydantic import BaseModel
from typing import List, Optional


class ChatRequest(BaseModel):
    user_id: str
    message: str
    history: Optional[List[dict]] = None


class ChatResponse(BaseModel):
    reply: str
    source_documents: Optional[List[dict]] = None
