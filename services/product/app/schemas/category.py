"""Category schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.schemas.base import BaseSchema


class CategoryCreate(BaseSchema):
    """Schema for creating a new category."""

    parent_category_id: UUID | None = None
    name: str
    slug: str
    description: str | None = None


class CategoryUpdate(BaseSchema):
    """Schema for updating an existing category."""

    parent_category_id: UUID | None = None
    name: str | None = None
    slug: str | None = None
    description: str | None = None
    active: bool | None = None


class CategoryResponse(BaseSchema):
    """Schema for category response."""

    category_id: UUID
    parent_category_id: UUID | None
    name: str
    slug: str
    description: str | None
    active: bool
    created_at: datetime
    updated_at: datetime


class CategoryTreeResponse(CategoryResponse):
    """Schema for category tree response with nested children."""

    children: list[CategoryTreeResponse] = []
