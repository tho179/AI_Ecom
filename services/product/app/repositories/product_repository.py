"""Product repository with filtering and eager-loading."""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Sequence

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

from app.models.product import Product
from app.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Product, session)

    async def get_by_sku(self, sku: str) -> Product | None:
        stmt = select(Product).where(Product.sku == sku)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_id_with_details(
        self, product_id: uuid.UUID
    ) -> Product | None:
        """Load a product with brand, category, variants, attributes, images."""
        stmt = (
            select(Product)
            .where(Product.product_id == product_id)
            .options(
                joinedload(Product.brand),
                joinedload(Product.category),
                selectinload(Product.variants),
                selectinload(Product.attributes),
                selectinload(Product.images),
            )
        )
        result = await self._session.execute(stmt)
        return result.unique().scalar_one_or_none()

    # ── Filtered queries ──────────────────────────────────────────

    def _apply_filters(
        self,
        stmt: Select,
        *,
        status: str | None = None,
        brand_id: uuid.UUID | None = None,
        category_id: uuid.UUID | None = None,
        min_price: Decimal | None = None,
        max_price: Decimal | None = None,
        search: str | None = None,
    ) -> Select:
        if status is not None:
            stmt = stmt.where(Product.status == status)
        if brand_id is not None:
            stmt = stmt.where(Product.brand_id == brand_id)
        if category_id is not None:
            stmt = stmt.where(Product.category_id == category_id)
        if min_price is not None:
            stmt = stmt.where(Product.base_price_amount >= min_price)
        if max_price is not None:
            stmt = stmt.where(Product.base_price_amount <= max_price)
        if search is not None:
            pattern = f"%{search}%"
            stmt = stmt.where(
                Product.name.ilike(pattern)
                | Product.description.ilike(pattern)
                | Product.sku.ilike(pattern)
            )
        return stmt

    async def get_filtered(
        self,
        *,
        status: str | None = None,
        brand_id: uuid.UUID | None = None,
        category_id: uuid.UUID | None = None,
        min_price: Decimal | None = None,
        max_price: Decimal | None = None,
        search: str | None = None,
        offset: int = 0,
        limit: int = 20,
    ) -> Sequence[Product]:
        stmt = select(Product)
        stmt = self._apply_filters(
            stmt,
            status=status,
            brand_id=brand_id,
            category_id=category_id,
            min_price=min_price,
            max_price=max_price,
            search=search,
        )
        stmt = stmt.order_by(Product.created_at.desc()).offset(offset).limit(limit)
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def count_filtered(
        self,
        *,
        status: str | None = None,
        brand_id: uuid.UUID | None = None,
        category_id: uuid.UUID | None = None,
        min_price: Decimal | None = None,
        max_price: Decimal | None = None,
        search: str | None = None,
    ) -> int:
        stmt = select(func.count()).select_from(Product)
        stmt = self._apply_filters(
            stmt,
            status=status,
            brand_id=brand_id,
            category_id=category_id,
            min_price=min_price,
            max_price=max_price,
            search=search,
        )
        result = await self._session.execute(stmt)
        return result.scalar_one()

    async def get_by_brand(
        self,
        brand_id: uuid.UUID,
        offset: int = 0,
        limit: int = 20,
    ) -> Sequence[Product]:
        stmt = (
            select(Product)
            .where(Product.brand_id == brand_id)
            .offset(offset)
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def get_by_category(
        self,
        category_id: uuid.UUID,
        offset: int = 0,
        limit: int = 20,
    ) -> Sequence[Product]:
        stmt = (
            select(Product)
            .where(Product.category_id == category_id)
            .offset(offset)
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()
