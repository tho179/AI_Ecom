"""Product attribute repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_attribute import ProductAttribute
from app.repositories.base import BaseRepository


class ProductAttributeRepository(BaseRepository[ProductAttribute]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ProductAttribute, session)

    async def get_by_product_id(
        self, product_id: uuid.UUID
    ) -> Sequence[ProductAttribute]:
        stmt = select(ProductAttribute).where(
            ProductAttribute.product_id == product_id
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_by_product_and_key(
        self, product_id: uuid.UUID, key: str
    ) -> ProductAttribute | None:
        stmt = select(ProductAttribute).where(
            ProductAttribute.product_id == product_id,
            ProductAttribute.attribute_key == key,
        )
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()
