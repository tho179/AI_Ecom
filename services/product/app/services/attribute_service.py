"""Product attribute application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.models.product_attribute import ProductAttribute
from app.repositories.attribute_repository import ProductAttributeRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.product_attribute import (
    ProductAttributeCreate,
    ProductAttributeUpdate,
)


class ProductAttributeService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = ProductAttributeRepository(session)
        self._product_repo = ProductRepository(session)

    async def add_attribute(
        self, product_id: uuid.UUID, data: ProductAttributeCreate
    ) -> ProductAttribute:
        product = await self._product_repo.get_by_id(product_id)
        if product is None:
            raise NotFoundException(
                detail=f"Product {product_id} not found"
            )
        existing = await self._repo.get_by_product_and_key(
            product_id, data.attribute_key
        )
        if existing is not None:
            raise ConflictException(
                detail=(
                    f"Attribute '{data.attribute_key}' already exists "
                    f"for product {product_id}"
                )
            )
        attribute = ProductAttribute(
            product_id=product_id, **data.model_dump()
        )
        return await self._repo.create(attribute)

    async def list_attributes(
        self, product_id: uuid.UUID
    ) -> Sequence[ProductAttribute]:
        return await self._repo.get_by_product_id(product_id)

    async def update_attribute(
        self, attribute_id: uuid.UUID, data: ProductAttributeUpdate
    ) -> ProductAttribute:
        attribute = await self._repo.get_by_id(attribute_id)
        if attribute is None:
            raise NotFoundException(
                detail=f"Attribute {attribute_id} not found"
            )
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(attribute, field, value)
        await self._session.flush()
        await self._session.refresh(attribute)
        return attribute

    async def delete_attribute(self, attribute_id: uuid.UUID) -> None:
        attribute = await self._repo.get_by_id(attribute_id)
        if attribute is None:
            raise NotFoundException(
                detail=f"Attribute {attribute_id} not found"
            )
        await self._repo.delete(attribute)
