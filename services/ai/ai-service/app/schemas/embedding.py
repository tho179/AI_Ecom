from pydantic import BaseModel
from typing import List
from uuid import UUID


class EmbeddingRequest(BaseModel):
    document_id: UUID
    text: str


class EmbeddingResponse(BaseModel):
    document_id: UUID
    vector: List[float]
