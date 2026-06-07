"""Product variant repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_variant import ProductVariant
from app.repositories.base import BaseRepository


class ProductVariantRepository(BaseRepository[ProductVariant]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ProductVariant, session)

    async def get_by_sku(self, variant_sku: str) -> ProductVariant | None:
        stmt = select(ProductVariant).where(
            ProductVariant.variant_sku == variant_sku
        )
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_product_id(
        self, product_id: uuid.UUID
    ) -> Sequence[ProductVariant]:
        stmt = select(ProductVariant).where(
            ProductVariant.product_id == product_id
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()
