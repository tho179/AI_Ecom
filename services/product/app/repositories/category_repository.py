"""Category repository with tree operations."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.category import Category
from app.repositories.base import BaseRepository


class CategoryRepository(BaseRepository[Category]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Category, session)

    async def get_by_slug(self, slug: str) -> Category | None:
        stmt = select(Category).where(Category.slug == slug)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_root_categories(self) -> Sequence[Category]:
        stmt = (
            select(Category)
            .where(Category.parent_category_id.is_(None))
            .where(Category.active.is_(True))
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_children(
        self, parent_id: uuid.UUID
    ) -> Sequence[Category]:
        stmt = select(Category).where(
            Category.parent_category_id == parent_id
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_tree(self) -> Sequence[Category]:
        """Load all root categories with eagerly loaded children."""
        stmt = (
            select(Category)
            .where(Category.parent_category_id.is_(None))
            .options(selectinload(Category.children))
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()
