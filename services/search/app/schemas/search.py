from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from decimal import Decimal


class DocumentIn(BaseModel):
    document_id: UUID
    title: Optional[str]
    content: str
    vector: Optional[List[float]] = None


class DocumentOut(BaseModel):
    document_id: UUID
    title: Optional[str]
    content: str
    created_at: datetime

    class Config:
        orm_mode = True


class FullTextSearchResult(BaseModel):
    document_id: UUID
    title: Optional[str]
    snippet: Optional[str]
    rank: Optional[float]


class SemanticSearchResult(BaseModel):
    document_id: UUID
    title: Optional[str]
    score: float


class AutocompleteItem(BaseModel):
    document_id: UUID
    title: Optional[str]
