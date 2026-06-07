"""Category application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.models.category import Category
from app.repositories.audit_repository import AuditLogRepository
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryUpdate


class CategoryService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = CategoryRepository(session)
        self._audit = AuditLogRepository(session)

    async def create_category(self, data: CategoryCreate) -> Category:
        existing = await self._repo.get_by_slug(data.slug)
        if existing is not None:
            raise ConflictException(
                detail=f"Category with slug '{data.slug}' already exists"
            )
        if data.parent_category_id is not None:
            parent = await self._repo.get_by_id(data.parent_category_id)
            if parent is None:
                raise NotFoundException(
                    detail=f"Parent category {data.parent_category_id} not found"
                )
        category = Category(**data.model_dump())
        category = await self._repo.create(category)
        await self._audit.log("Category", category.category_id, "CREATE")
        return category

    async def get_category(self, category_id: uuid.UUID) -> Category:
        category = await self._repo.get_by_id(category_id)
        if category is None:
            raise NotFoundException(
                detail=f"Category {category_id} not found"
            )
        return category

    async def list_categories(
        self, page: int, size: int
    ) -> tuple[Sequence[Category], int]:
        offset = (page - 1) * size
        categories = await self._repo.get_all(offset=offset, limit=size)
        total = await self._repo.count()
        return categories, total

    async def get_category_tree(self) -> Sequence[Category]:
        return await self._repo.get_tree()

    async def update_category(
        self, category_id: uuid.UUID, data: CategoryUpdate
    ) -> Category:
        category = await self.get_category(category_id)
        if data.slug is not None and data.slug != category.slug:
            existing = await self._repo.get_by_slug(data.slug)
            if existing is not None:
                raise ConflictException(
                    detail=f"Category with slug '{data.slug}' already exists"
                )
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(category, field, value)
        await self._session.flush()
        await self._session.refresh(category)
        await self._audit.log("Category", category.category_id, "UPDATE")
        return category

    async def delete_category(self, category_id: uuid.UUID) -> None:
        category = await self.get_category(category_id)
        await self._audit.log("Category", category.category_id, "DELETE")
        await self._repo.delete(category)
