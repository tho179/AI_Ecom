"""Product application service – the main domain service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.models.price_history import ProductPriceHistory
from app.models.product import Product
from app.repositories.audit_repository import AuditLogRepository
from app.repositories.brand_repository import BrandRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.price_history_repository import PriceHistoryRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductListFilter, ProductUpdate


class ProductService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = ProductRepository(session)
        self._brand_repo = BrandRepository(session)
        self._category_repo = CategoryRepository(session)
        self._price_history_repo = PriceHistoryRepository(session)
        self._audit = AuditLogRepository(session)

    # ── Create ────────────────────────────────────────────────────

    async def create_product(self, data: ProductCreate) -> Product:
        # Validate references
        brand = await self._brand_repo.get_by_id(data.brand_id)
        if brand is None:
            raise NotFoundException(
                detail=f"Brand {data.brand_id} not found"
            )
        category = await self._category_repo.get_by_id(data.category_id)
        if category is None:
            raise NotFoundException(
                detail=f"Category {data.category_id} not found"
            )
        existing = await self._repo.get_by_sku(data.sku)
        if existing is not None:
            raise ConflictException(
                detail=f"Product with SKU '{data.sku}' already exists"
            )
        product = Product(**data.model_dump())
        product = await self._repo.create(product)
        await self._audit.log("Product", product.product_id, "CREATE")
        return product

    # ── Read ──────────────────────────────────────────────────────

    async def get_product(self, product_id: uuid.UUID) -> Product:
        product = await self._repo.get_by_id_with_details(product_id)
        if product is None:
            raise NotFoundException(
                detail=f"Product {product_id} not found"
            )
        return product

    async def get_product_by_sku(self, sku: str) -> Product:
        product = await self._repo.get_by_sku(sku)
        if product is None:
            raise NotFoundException(
                detail=f"Product with SKU '{sku}' not found"
            )
        return product

    async def list_products(
        self,
        filters: ProductListFilter,
        page: int,
        size: int,
    ) -> tuple[Sequence[Product], int]:
        offset = (page - 1) * size
        filter_kwargs = filters.model_dump(exclude_none=True)
        products = await self._repo.get_filtered(
            offset=offset, limit=size, **filter_kwargs
        )
        total = await self._repo.count_filtered(**filter_kwargs)
        return products, total

    # ── Update ────────────────────────────────────────────────────

    async def update_product(
        self, product_id: uuid.UUID, data: ProductUpdate
    ) -> Product:
        product = await self.get_product(product_id)

        # Validate new brand if changing
        if data.brand_id is not None and data.brand_id != product.brand_id:
            brand = await self._brand_repo.get_by_id(data.brand_id)
            if brand is None:
                raise NotFoundException(
                    detail=f"Brand {data.brand_id} not found"
                )

        # Validate new category if changing
        if (
            data.category_id is not None
            and data.category_id != product.category_id
        ):
            category = await self._category_repo.get_by_id(data.category_id)
            if category is None:
                raise NotFoundException(
                    detail=f"Category {data.category_id} not found"
                )

        # Record price history if price is changing
        if (
            data.base_price_amount is not None
            and data.base_price_amount != product.base_price_amount
        ):
            price_record = ProductPriceHistory(
                product_id=product.product_id,
                old_price_amount=product.base_price_amount,
                old_price_currency=product.base_price_currency,
                new_price_amount=data.base_price_amount,
                new_price_currency=(
                    data.base_price_currency or product.base_price_currency
                ),
            )
            await self._price_history_repo.create(price_record)

        update_fields: dict = {}
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(product, field, value)
            update_fields[field] = str(value)

        await self._session.flush()
        await self._session.refresh(product)
        await self._audit.log(
            "Product",
            product.product_id,
            "UPDATE",
            new_data=update_fields,
        )
        return product

    # ── Delete ────────────────────────────────────────────────────

    async def delete_product(self, product_id: uuid.UUID) -> None:
        product = await self.get_product(product_id)
        await self._audit.log("Product", product.product_id, "DELETE")
        await self._repo.delete(product)
