"""Price history schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from app.schemas.base import BaseSchema


class PriceHistoryResponse(BaseSchema):
    """Schema for price history response."""

    price_history_id: UUID
    product_id: UUID
    old_price_amount: Decimal
    old_price_currency: str
    new_price_amount: Decimal
    new_price_currency: str
    changed_at: datetime
    changed_by: UUID | None
