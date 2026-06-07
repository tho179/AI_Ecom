"""Inventory schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.schemas.base import BaseSchema


class InventoryAdjustRequest(BaseSchema):
    """Schema for adjusting inventory quantities."""

    warehouse_code: str
    available_qty: int = Field(ge=0, description="Available quantity in stock")
    reserved_qty: int = Field(ge=0, description="Reserved quantity for pending orders")


class InventoryResponse(BaseSchema):
    """Schema for inventory response."""

    inventory_item_id: UUID
    product_id: UUID
    warehouse_code: str
    available_qty: int
    reserved_qty: int
    created_at: datetime
    updated_at: datetime
