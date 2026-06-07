"""Inventory application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.inventory_item import InventoryItem
from app.repositories.inventory_repository import InventoryItemRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.inventory import InventoryAdjustRequest


class InventoryService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = InventoryItemRepository(session)
        self._product_repo = ProductRepository(session)

    async def adjust_inventory(
        self, product_id: uuid.UUID, data: InventoryAdjustRequest
    ) -> InventoryItem:
        product = await self._product_repo.get_by_id(product_id)
        if product is None:
            raise NotFoundException(
                detail=f"Product {product_id} not found"
            )
        existing = await self._repo.get_by_product_and_warehouse(
            product_id, data.warehouse_code
        )
        if existing is not None:
            existing.available_qty = data.available_qty
            existing.reserved_qty = data.reserved_qty
            await self._session.flush()
            await self._session.refresh(existing)
            return existing

        item = InventoryItem(product_id=product_id, **data.model_dump())
        return await self._repo.create(item)

    async def get_inventory(
        self, product_id: uuid.UUID
    ) -> Sequence[InventoryItem]:
        return await self._repo.get_by_product_id(product_id)

    async def get_total_available(self, product_id: uuid.UUID) -> int:
        return await self._repo.get_total_available(product_id)
