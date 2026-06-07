"""Product variant application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.models.product_variant import ProductVariant
from app.repositories.product_repository import ProductRepository
from app.repositories.variant_repository import ProductVariantRepository
from app.schemas.product_variant import ProductVariantCreate, ProductVariantUpdate


class ProductVariantService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = ProductVariantRepository(session)
        self._product_repo = ProductRepository(session)

    async def add_variant(
        self, product_id: uuid.UUID, data: ProductVariantCreate
    ) -> ProductVariant:
        product = await self._product_repo.get_by_id(product_id)
        if product is None:
            raise NotFoundException(
                detail=f"Product {product_id} not found"
            )
        existing = await self._repo.get_by_sku(data.variant_sku)
        if existing is not None:
            raise ConflictException(
                detail=f"Variant SKU '{data.variant_sku}' already exists"
            )
        variant = ProductVariant(product_id=product_id, **data.model_dump())
        return await self._repo.create(variant)

    async def list_variants(
        self, product_id: uuid.UUID
    ) -> Sequence[ProductVariant]:
        return await self._repo.get_by_product_id(product_id)

    async def update_variant(
        self, variant_id: uuid.UUID, data: ProductVariantUpdate
    ) -> ProductVariant:
        variant = await self._repo.get_by_id(variant_id)
        if variant is None:
            raise NotFoundException(
                detail=f"Variant {variant_id} not found"
            )
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(variant, field, value)
        await self._session.flush()
        await self._session.refresh(variant)
        return variant

    async def delete_variant(self, variant_id: uuid.UUID) -> None:
        variant = await self._repo.get_by_id(variant_id)
        if variant is None:
            raise NotFoundException(
                detail=f"Variant {variant_id} not found"
            )
        await self._repo.delete(variant)
