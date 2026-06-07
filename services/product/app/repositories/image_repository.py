"""Product image repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_image import ProductImage
from app.repositories.base import BaseRepository


class ProductImageRepository(BaseRepository[ProductImage]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ProductImage, session)

    async def get_by_product_id(
        self,
        product_id: uuid.UUID,
        *,
        ordered: bool = True,
    ) -> Sequence[ProductImage]:
        stmt = select(ProductImage).where(
            ProductImage.product_id == product_id
        )
        if ordered:
            stmt = stmt.order_by(ProductImage.sort_order.asc())
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_max_sort_order(self, product_id: uuid.UUID) -> int:
        stmt = (
            select(func.coalesce(func.max(ProductImage.sort_order), -1))
            .where(ProductImage.product_id == product_id)
        )
        result = await self._session.execute(stmt)
        return result.scalar_one()
