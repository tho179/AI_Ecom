"""Brand application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.models.brand import Brand
from app.repositories.audit_repository import AuditLogRepository
from app.repositories.brand_repository import BrandRepository
from app.schemas.brand import BrandCreate, BrandUpdate


class BrandService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = BrandRepository(session)
        self._audit = AuditLogRepository(session)

    async def create_brand(self, data: BrandCreate) -> Brand:
        existing = await self._repo.get_by_name(data.name)
        if existing is not None:
            raise ConflictException(
                detail=f"Brand with name '{data.name}' already exists"
            )
        brand = Brand(name=data.name, logo_url=data.logo_url)
        brand = await self._repo.create(brand)
        await self._audit.log("Brand", brand.brand_id, "CREATE")
        return brand

    async def get_brand(self, brand_id: uuid.UUID) -> Brand:
        brand = await self._repo.get_by_id(brand_id)
        if brand is None:
            raise NotFoundException(detail=f"Brand {brand_id} not found")
        return brand

    async def list_brands(
        self, page: int, size: int
    ) -> tuple[Sequence[Brand], int]:
        offset = (page - 1) * size
        brands = await self._repo.get_all(offset=offset, limit=size)
        total = await self._repo.count()
        return brands, total

    async def update_brand(
        self, brand_id: uuid.UUID, data: BrandUpdate
    ) -> Brand:
        brand = await self.get_brand(brand_id)
        if data.name is not None and data.name != brand.name:
            existing = await self._repo.get_by_name(data.name)
            if existing is not None:
                raise ConflictException(
                    detail=f"Brand with name '{data.name}' already exists"
                )
        update_fields: dict = {}
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(brand, field, value)
            update_fields[field] = value
        await self._session.flush()
        await self._session.refresh(brand)
        await self._audit.log(
            "Brand", brand.brand_id, "UPDATE", new_data=update_fields
        )
        return brand

    async def delete_brand(self, brand_id: uuid.UUID) -> None:
        brand = await self.get_brand(brand_id)
        await self._audit.log("Brand", brand.brand_id, "DELETE")
        await self._repo.delete(brand)
