"""Product image schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.schemas.base import BaseSchema


class ProductImageCreate(BaseSchema):
    """Schema for creating a new product image."""

    image_url: str
    alt_text: str | None = None
    sort_order: int = 0


class ProductImageUpdate(BaseSchema):
    """Schema for updating an existing product image."""

    alt_text: str | None = None
    sort_order: int | None = None


class ProductImageResponse(BaseSchema):
    """Schema for product image response."""

    image_id: UUID
    product_id: UUID
    image_url: str
    alt_text: str | None
    sort_order: int
    created_at: datetime
    updated_at: datetime
