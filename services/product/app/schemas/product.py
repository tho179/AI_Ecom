"""Product schemas for the Product Service."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import Field, model_validator

from app.schemas.base import BaseSchema
from app.schemas.brand import BrandResponse
from app.schemas.category import CategoryResponse
from app.schemas.product_attribute import ProductAttributeResponse
from app.schemas.product_image import ProductImageResponse
from app.schemas.product_variant import ProductVariantResponse

VALID_PRODUCT_STATUSES = ("DRAFT", "ACTIVE", "INACTIVE", "ARCHIVED")


class ProductCreate(BaseSchema):
    """Schema for creating a new product."""

    brand_id: UUID
    category_id: UUID
    sku: str = Field(..., min_length=1, max_length=100)
    name: str = Field(..., min_length=1, max_length=500)
    description: str | None = None
    status: str = "DRAFT"
    base_price_amount: Decimal = Field(..., ge=0)
    base_price_currency: str = "USD"


class ProductUpdate(BaseSchema):
    """Schema for updating an existing product."""

    brand_id: UUID | None = None
    category_id: UUID | None = None
    name: str | None = None
    description: str | None = None
    status: str | None = None
    base_price_amount: Decimal | None = None
    base_price_currency: str | None = None

    @model_validator(mode="after")
    def validate_status(self) -> ProductUpdate:
        """Validate that status is a valid product status if provided."""
        if self.status is not None and self.status not in VALID_PRODUCT_STATUSES:
            raise ValueError(
                f"Invalid status '{self.status}'. "
                f"Must be one of: {', '.join(VALID_PRODUCT_STATUSES)}"
            )
        return self


class ProductResponse(BaseSchema):
    """Schema for product response."""

    product_id: UUID
    brand_id: UUID
    category_id: UUID
    sku: str
    name: str
    description: str | None
    status: str
    base_price_amount: Decimal
    base_price_currency: str
    created_at: datetime
    updated_at: datetime


class ProductDetailResponse(ProductResponse):
    """Schema for detailed product response with related entities."""

    brand: BrandResponse | None = None
    category: CategoryResponse | None = None
    variants: list[ProductVariantResponse] = []
    attributes: list[ProductAttributeResponse] = []
    images: list[ProductImageResponse] = []


class ProductListFilter(BaseSchema):
    """Schema for filtering product listings."""

    status: str | None = None
    brand_id: UUID | None = None
    category_id: UUID | None = None
    min_price: Decimal | None = None
    max_price: Decimal | None = None
    search: str | None = None
