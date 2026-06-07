"""Product audit log repository."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import ProductAuditLog
from app.repositories.base import BaseRepository


class AuditLogRepository(BaseRepository[ProductAuditLog]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(ProductAuditLog, session)

    async def log(
        self,
        entity_name: str,
        entity_id: uuid.UUID,
        action_type: str,
        changed_by: uuid.UUID | None = None,
        old_data: dict | None = None,
        new_data: dict | None = None,
    ) -> ProductAuditLog:
        entry = ProductAuditLog(
            entity_name=entity_name,
            entity_id=entity_id,
            action_type=action_type,
            changed_by=changed_by,
            old_data=old_data,
            new_data=new_data,
        )
        return await self.create(entry)

    async def get_by_entity(
        self,
        entity_name: str,
        entity_id: uuid.UUID,
    ) -> Sequence[ProductAuditLog]:
        stmt = (
            select(ProductAuditLog)
            .where(
                ProductAuditLog.entity_name == entity_name,
                ProductAuditLog.entity_id == entity_id,
            )
            .order_by(ProductAuditLog.changed_at.desc())
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()
