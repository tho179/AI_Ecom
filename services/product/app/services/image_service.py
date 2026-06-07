"""Product image application service."""

from __future__ import annotations

import uuid
from typing import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.product_image import ProductImage
from app.repositories.image_repository import ProductImageRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.product_image import ProductImageCreate, ProductImageUpdate


class ProductImageService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._repo = ProductImageRepository(session)
        self._product_repo = ProductRepository(session)

    async def add_image(
        self, product_id: uuid.UUID, data: ProductImageCreate
    ) -> ProductImage:
        product = await self._product_repo.get_by_id(product_id)
        if product is None:
            raise NotFoundException(
                detail=f"Product {product_id} not found"
            )
        image = ProductImage(product_id=product_id, **data.model_dump())
        return await self._repo.create(image)

    async def list_images(
        self, product_id: uuid.UUID
    ) -> Sequence[ProductImage]:
        return await self._repo.get_by_product_id(product_id)

    async def update_image(
        self, image_id: uuid.UUID, data: ProductImageUpdate
    ) -> ProductImage:
        image = await self._repo.get_by_id(image_id)
        if image is None:
            raise NotFoundException(detail=f"Image {image_id} not found")
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(image, field, value)
        await self._session.flush()
        await self._session.refresh(image)
        return image

    async def delete_image(self, image_id: uuid.UUID) -> None:
        image = await self._repo.get_by_id(image_id)
        if image is None:
            raise NotFoundException(detail=f"Image {image_id} not found")
        await self._repo.delete(image)
