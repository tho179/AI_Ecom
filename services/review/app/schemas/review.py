from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class CreateReviewRequest(BaseModel):
    product_id: UUID
    user_id: UUID
    rating: int = Field(..., ge=1, le=5)
    title: str
    body: str


class UpdateReviewRequest(BaseModel):
    rating: Optional[int]
    title: Optional[str]
    body: Optional[str]


class ReviewOut(BaseModel):
    review_id: UUID
    product_id: UUID
    user_id: UUID
    rating: int
    title: str
    body: str
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class ReviewSummaryOut(BaseModel):
    product_id: UUID
    average_rating: float
    review_count: int
    last_updated: datetime

    class Config:
        orm_mode = True
