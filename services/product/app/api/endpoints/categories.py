"""Category CRUD endpoints."""

from __future__ import annotations

import math
import uuid
from typing import Sequence

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.schemas.base import MessageResponse, PaginatedResponse
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse,
    CategoryTreeResponse,
    CategoryUpdate,
)
from app.services.category_service import CategoryService

router = APIRouter()


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_category(
    data: CategoryCreate,
    session: AsyncSession = Depends(get_db),
) -> CategoryResponse:
    svc = CategoryService(session)
    category = await svc.create_category(data)
    return CategoryResponse.model_validate(category)


@router.get("/", response_model=PaginatedResponse[CategoryResponse])
async def list_categories(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_db),
) -> PaginatedResponse[CategoryResponse]:
    svc = CategoryService(session)
    categories, total = await svc.list_categories(page, size)
    return PaginatedResponse[CategoryResponse](
        items=[CategoryResponse.model_validate(c) for c in categories],
        total=total,
        page=page,
        size=size,
        pages=math.ceil(total / size) if size else 0,
    )


@router.get("/tree", response_model=list[CategoryTreeResponse])
async def get_category_tree(
    session: AsyncSession = Depends(get_db),
) -> Sequence[CategoryTreeResponse]:
    svc = CategoryService(session)
    roots = await svc.get_category_tree()
    return [CategoryTreeResponse.model_validate(r) for r in roots]


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> CategoryResponse:
    svc = CategoryService(session)
    category = await svc.get_category(category_id)
    return CategoryResponse.model_validate(category)


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: uuid.UUID,
    data: CategoryUpdate,
    session: AsyncSession = Depends(get_db),
) -> CategoryResponse:
    svc = CategoryService(session)
    category = await svc.update_category(category_id, data)
    return CategoryResponse.model_validate(category)


@router.delete("/{category_id}", response_model=MessageResponse)
async def delete_category(
    category_id: uuid.UUID,
    session: AsyncSession = Depends(get_db),
) -> MessageResponse:
    svc = CategoryService(session)
    await svc.delete_category(category_id)
    return MessageResponse(message="Category deleted successfully")
