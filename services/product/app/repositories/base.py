"""Generic async base repository with CRUD operations."""

from __future__ import annotations

import uuid
from typing import Generic, Sequence, TypeVar

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """Generic async repository providing standard CRUD operations.

    Subclasses specify the concrete model type and can add
    domain-specific query methods.
    """

    def __init__(self, model: type[ModelType], session: AsyncSession) -> None:
        self._model = model
        self._session = session

    # ── Read ──────────────────────────────────────────────────────

    async def get_by_id(self, entity_id: uuid.UUID) -> ModelType | None:
        pk_column = list(self._model.__table__.primary_key.columns)[0]
        stmt = select(self._model).where(pk_column == entity_id)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[ModelType]:
        stmt = select(self._model).offset(offset).limit(limit)
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def count(self) -> int:
        stmt = select(func.count()).select_from(self._model)
        result = await self._session.execute(stmt)
        return result.scalar_one()

    # ── Write ─────────────────────────────────────────────────────

    async def create(self, entity: ModelType) -> ModelType:
        self._session.add(entity)
        await self._session.flush()
        await self._session.refresh(entity)
        return entity

    async def create_many(self, entities: list[ModelType]) -> list[ModelType]:
        self._session.add_all(entities)
        await self._session.flush()
        for entity in entities:
            await self._session.refresh(entity)
        return entities

    async def update(self, entity: ModelType) -> ModelType:
        merged = await self._session.merge(entity)
        await self._session.flush()
        await self._session.refresh(merged)
        return merged

    async def delete(self, entity: ModelType) -> None:
        await self._session.delete(entity)
        await self._session.flush()

    async def delete_by_id(self, entity_id: uuid.UUID) -> bool:
        pk_column = list(self._model.__table__.primary_key.columns)[0]
        stmt = delete(self._model).where(pk_column == entity_id)
        result = await self._session.execute(stmt)
        await self._session.flush()
        return result.rowcount > 0
