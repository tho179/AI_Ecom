"""Product endpoints – the richest router in the service."""

from __future__ import annotations

import math
import uuid
from decimal import Decimal
from typing import Sequence

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.schemas.base import MessageResponse, PaginatedResponse
from app.schemas.inventory import InventoryAdjustRequest, InventoryResponse
from app.schemas.price_history import PriceHistoryResponse
from app.schemas.product import (
    ProductCreate,
    ProductDetailResponse,
    ProductListFilter,
    ProductResponse,
    ProductUpdate,
)
from app.schemas.product_attribute import (
    ProductAttributeCreate,
    ProductAttributeResponse,
    ProductAttributeUpdate,
)
from app.schemas.product_image import (
    ProductImageCreate,
    ProductImageResponse,
    ProductImageUpdate,
)
from app.schemas.product_variant import (
    ProductVariantCreate,
    ProductVariantResponse,
    ProductVariantUpdate,
)
from app.services.attribute_service import ProductAttributeService
from app.services.image_service import ProductImageService
from app.services.inventory_service import InventoryService
from app.services.product_service import ProductService
from app.services.variant_service import ProductVariantService

router = APIRouter()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Products
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.post(
    "/",
    response_model=ProductDetailResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_product(
    data: ProductCreate,
    session: AsyncSession = Depends(get_db),
) -> ProductDetailResponse:
    svc = ProductService(session)
    product = await svc.create_product(data)
    product = await svc.get_product(product.product_id)
    return ProductDetailResponse.model_validate(product)


@router.get("/", response_model=PaginatedResponse[ProductResponse])
async def list_products(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    status_filter: str | None = Query(None, alias="status"),
    brand_id: uuid.UUID | None = None,
    category_id: uuid.UUID | None = None,
    min_price: Decimal | None = None,
    max_price: Decimal | None = None,
    search: str | None = None,
    session: AsyncSession = Depends(get_db),
) -> PaginatedResponse[ProductResponse]:
    svc = ProductService(session)
    filters = ProductListFilter(
        status=status_filter,
        brand_id=brand_id,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        search=search,
    )
    products, total = await svc.list_products(filters, page, size)
    return PaginatedResponse[ProductResponse](
        items=[ProductResponse.model_validate(p) for p in products],
        total=total,
        page=page,
        size=size,
        pages=math.ceil(total / size) if size else 0,
    )


@router.get("/{product_id}", response_model=ProductDetailResponse)
async def get_product(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> ProductDetailResponse:
    svc = ProductService(session)
    product = await svc.get_product(product_id)
    return ProductDetailResponse.model_validate(product)


@router.put("/{product_id}", response_model=ProductDetailResponse)
async def update_product(
    product_id: uuid.UUID,
    data: ProductUpdate,
    session: AsyncSession = Depends(get_db),
) -> ProductDetailResponse:
    svc = ProductService(session)
    product = await svc.update_product(product_id, data)
    product = await svc.get_product(product.product_id)
    return ProductDetailResponse.model_validate(product)


@router.delete("/{product_id}", response_model=MessageResponse)
async def delete_product(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = ProductService(session)
    await svc.delete_product(product_id)
    return MessageResponse(message="Product deleted successfully")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Variants
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.post(
    "/{product_id}/variants",
    response_model=ProductVariantResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_variant(
    product_id: uuid.UUID,
    data: ProductVariantCreate,
    session: AsyncSession = Depends(get_db),
) -> ProductVariantResponse:
    svc = ProductVariantService(session)
    variant = await svc.add_variant(product_id, data)
    return ProductVariantResponse.model_validate(variant)


@router.get(
    "/{product_id}/variants",
    response_model=list[ProductVariantResponse],
)
async def list_variants(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> Sequence[ProductVariantResponse]:
    svc = ProductVariantService(session)
    variants = await svc.list_variants(product_id)
    return [ProductVariantResponse.model_validate(v) for v in variants]


@router.put(
    "/{product_id}/variants/{variant_id}",
    response_model=ProductVariantResponse,
)
async def update_variant(
    product_id: uuid.UUID,
    variant_id: uuid.UUID,
    data: ProductVariantUpdate,
    session: AsyncSession = Depends(get_db),
) -> ProductVariantResponse:
    svc = ProductVariantService(session)
    variant = await svc.update_variant(variant_id, data)
    return ProductVariantResponse.model_validate(variant)


@router.delete(
    "/{product_id}/variants/{variant_id}",
    response_model=MessageResponse,
)
async def delete_variant(
    product_id: uuid.UUID,
    variant_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = ProductVariantService(session)
    await svc.delete_variant(variant_id)
    return MessageResponse(message="Variant deleted successfully")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Attributes
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.post(
    "/{product_id}/attributes",
    response_model=ProductAttributeResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_attribute(
    product_id: uuid.UUID,
    data: ProductAttributeCreate,
    session: AsyncSession = Depends(get_db),
) -> ProductAttributeResponse:
    svc = ProductAttributeService(session)
    attr = await svc.add_attribute(product_id, data)
    return ProductAttributeResponse.model_validate(attr)


@router.get(
    "/{product_id}/attributes",
    response_model=list[ProductAttributeResponse],
)
async def list_attributes(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> Sequence[ProductAttributeResponse]:
    svc = ProductAttributeService(session)
    attrs = await svc.list_attributes(product_id)
    return [ProductAttributeResponse.model_validate(a) for a in attrs]


@router.put(
    "/{product_id}/attributes/{attribute_id}",
    response_model=ProductAttributeResponse,
)
async def update_attribute(
    product_id: uuid.UUID,
    attribute_id: uuid.UUID,
    data: ProductAttributeUpdate,
    session: AsyncSession = Depends(get_db),
) -> ProductAttributeResponse:
    svc = ProductAttributeService(session)
    attr = await svc.update_attribute(attribute_id, data)
    return ProductAttributeResponse.model_validate(attr)


@router.delete(
    "/{product_id}/attributes/{attribute_id}",
    response_model=MessageResponse,
)
async def delete_attribute(
    product_id: uuid.UUID,
    attribute_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = ProductAttributeService(session)
    await svc.delete_attribute(attribute_id)
    return MessageResponse(message="Attribute deleted successfully")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Images
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.post(
    "/{product_id}/images",
    response_model=ProductImageResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_image(
    product_id: uuid.UUID,
    data: ProductImageCreate,
    session: AsyncSession = Depends(get_db),
) -> ProductImageResponse:
    svc = ProductImageService(session)
    image = await svc.add_image(product_id, data)
    return ProductImageResponse.model_validate(image)


@router.get(
    "/{product_id}/images",
    response_model=list[ProductImageResponse],
)
async def list_images(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> Sequence[ProductImageResponse]:
    svc = ProductImageService(session)
    images = await svc.list_images(product_id)
    return [ProductImageResponse.model_validate(i) for i in images]


@router.put(
    "/{product_id}/images/{image_id}",
    response_model=ProductImageResponse,
)
async def update_image(
    product_id: uuid.UUID,
    image_id: uuid.UUID,
    data: ProductImageUpdate,
    session: AsyncSession = Depends(get_db),
) -> ProductImageResponse:
    svc = ProductImageService(session)
    image = await svc.update_image(image_id, data)
    return ProductImageResponse.model_validate(image)


@router.delete(
    "/{product_id}/images/{image_id}",
    response_model=MessageResponse,
)
async def delete_image(
    product_id: uuid.UUID,
    image_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = ProductImageService(session)
    await svc.delete_image(image_id)
    return MessageResponse(message="Image deleted successfully")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Inventory
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.post(
    "/{product_id}/inventory",
    response_model=InventoryResponse,
)
async def adjust_inventory(
    product_id: uuid.UUID,
    data: InventoryAdjustRequest,
    session: AsyncSession = Depends(get_db),
) -> InventoryResponse:
    svc = InventoryService(session)
    item = await svc.adjust_inventory(product_id, data)
    return InventoryResponse.model_validate(item)


@router.get(
    "/{product_id}/inventory",
    response_model=list[InventoryResponse],
)
async def get_inventory(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> Sequence[InventoryResponse]:
    svc = InventoryService(session)
    items = await svc.get_inventory(product_id)
    return [InventoryResponse.model_validate(i) for i in items]


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Price History
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━


@router.get(
    "/{product_id}/price-history",
    response_model=list[PriceHistoryResponse],
)
async def get_price_history(
    product_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> Sequence[PriceHistoryResponse]:
    from app.repositories.price_history_repository import PriceHistoryRepository

    repo = PriceHistoryRepository(session)
    history = await repo.get_by_product_id(product_id)
    return [PriceHistoryResponse.model_validate(h) for h in history]
