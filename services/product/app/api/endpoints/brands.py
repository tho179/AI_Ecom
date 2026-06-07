"""Brand CRUD endpoints."""

from __future__ import annotations

import math
import uuid

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.schemas.base import MessageResponse, PaginatedResponse
from app.schemas.brand import BrandCreate, BrandResponse, BrandUpdate
from app.services.brand_service import BrandService

router = APIRouter()


@router.post(
    "/",
    response_model=BrandResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_brand(
    data: BrandCreate,
    session: AsyncSession = Depends(get_db),
) -> BrandResponse:
    svc = BrandService(session)
    brand = await svc.create_brand(data)
    return BrandResponse.model_validate(brand)


@router.get("/", response_model=PaginatedResponse[BrandResponse])
async def list_brands(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_db),
) -> PaginatedResponse[BrandResponse]:
    svc = BrandService(session)
    brands, total = await svc.list_brands(page, size)
    return PaginatedResponse[BrandResponse](
        items=[BrandResponse.model_validate(b) for b in brands],
        total=total,
        page=page,
        size=size,
        pages=math.ceil(total / size) if size else 0,
    )


@router.get("/{brand_id}", response_model=BrandResponse)
async def get_brand(
    brand_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> BrandResponse:
    svc = BrandService(session)
    brand = await svc.get_brand(brand_id)
    return BrandResponse.model_validate(brand)


@router.put("/{brand_id}", response_model=BrandResponse)
async def update_brand(
    brand_id: uuid.UUID,
    data: BrandUpdate,
    session: AsyncSession = Depends(get_db),
) -> BrandResponse:
    svc = BrandService(session)
    brand = await svc.update_brand(brand_id, data)
    return BrandResponse.model_validate(brand)


@router.delete("/{brand_id}", response_model=MessageResponse)
async def delete_brand(
    brand_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = BrandService(session)
    await svc.delete_brand(brand_id)
    return MessageResponse(message="Brand deleted successfully")
