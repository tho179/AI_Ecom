"""Inventory item repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.inventory_item import InventoryItem
from app.repositories.base import BaseRepository


class InventoryItemRepository(BaseRepository[InventoryItem]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(InventoryItem, session)

    async def get_by_product_id(
        self, product_id: uuid.UUID
    ) -> Sequence[InventoryItem]:
        stmt = select(InventoryItem).where(
            InventoryItem.product_id == product_id
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_by_product_and_warehouse(
        self, product_id: uuid.UUID, warehouse_code: str
    ) -> InventoryItem | None:
        stmt = select(InventoryItem).where(
            InventoryItem.product_id == product_id,
            InventoryItem.warehouse_code == warehouse_code,
        )
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_total_available(self, product_id: uuid.UUID) -> int:
        stmt = (
            select(
                func.coalesce(func.sum(InventoryItem.available_qty), 0)
            ).where(InventoryItem.product_id == product_id)
        )
        result = await self._session.execute(stmt)
        return result.scalar_one()
