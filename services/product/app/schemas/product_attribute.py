"""Product attribute schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.schemas.base import BaseSchema


class ProductAttributeCreate(BaseSchema):
    """Schema for creating a new product attribute."""

    attribute_key: str
    attribute_value: str
    value_type: str = "STRING"


class ProductAttributeUpdate(BaseSchema):
    """Schema for updating an existing product attribute."""

    attribute_value: str | None = None
    value_type: str | None = None


class ProductAttributeResponse(BaseSchema):
    """Schema for product attribute response."""

    attribute_id: UUID
    product_id: UUID
    attribute_key: str
    attribute_value: str
    value_type: str
    created_at: datetime
    updated_at: datetime
