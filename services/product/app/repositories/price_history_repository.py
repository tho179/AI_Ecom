"""Product price history repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.price_history import ProductPriceHistory
from app.repositories.base import BaseRepository


class PriceHistoryRepository(BaseRepository[ProductPriceHistory]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ProductPriceHistory, session)

    async def get_by_product_id(
        self,
        product_id: uuid.UUID,
        *,
        limit: int = 50,
    ) -> Sequence[ProductPriceHistory]:
        stmt = (
            select(ProductPriceHistory)
            .where(ProductPriceHistory.product_id == product_id)
            .order_by(ProductPriceHistory.changed_at.desc())
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()
