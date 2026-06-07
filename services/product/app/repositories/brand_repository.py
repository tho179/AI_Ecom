"""Brand repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.brand import Brand
from app.repositories.base import BaseRepository


class BrandRepository(BaseRepository[Brand]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Brand, session)

    async def get_by_name(self, name: str) -> Brand | None:
        stmt = select(Brand).where(Brand.name == name)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_active_brands(
        self,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Brand]:
        stmt = (
            select(Brand)
            .where(Brand.active.is_(True))
            .offset(offset)
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def count_active(self) -> int:
        stmt = (
            select(func.count())
            .select_from(Brand)
            .where(Brand.active.is_(True))
        )
        result = await self._session.execute(stmt)
        return result.scalar_one()
