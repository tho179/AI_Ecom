"""Brand schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from app.schemas.base import BaseSchema


class BrandCreate(BaseSchema):
    """Schema for creating a new brand."""

    name: str
    logo_url: str | None = None


class BrandUpdate(BaseSchema):
    """Schema for updating an existing brand."""

    name: str | None = None
    logo_url: str | None = None
    active: bool | None = None


class BrandResponse(BaseSchema):
    """Schema for brand response."""

    brand_id: UUID
    name: str
    logo_url: str | None
    active: bool
    created_at: datetime
    updated_at: datetime
