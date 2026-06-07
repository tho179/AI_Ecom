"""Product variant schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from app.schemas.base import BaseSchema


class ProductVariantCreate(BaseSchema):
    """Schema for creating a new product variant."""

    variant_sku: str
    color: str | None = None
    size: str | None = None
    price_delta_amount: Decimal = Decimal("0")
    price_delta_currency: str = "USD"


class ProductVariantUpdate(BaseSchema):
    """Schema for updating an existing product variant."""

    color: str | None = None
    size: str | None = None
    price_delta_amount: Decimal | None = None
    active: bool | None = None


class ProductVariantResponse(BaseSchema):
    """Schema for product variant response."""

    variant_id: UUID
    product_id: UUID
    variant_sku: str
    color: str | None
    size: str | None
    price_delta_amount: Decimal
    price_delta_currency: str
    active: bool
    created_at: datetime
    updated_at: datetime
