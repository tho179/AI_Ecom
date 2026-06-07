"""Pydantic v2 schemas for the Product Service."""

from app.schemas.base import (
    BaseSchema,
    MessageResponse,
    PaginatedResponse,
    PaginationParams,
)
from app.schemas.brand import BrandCreate, BrandResponse, BrandUpdate
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse,
    CategoryTreeResponse,
    CategoryUpdate,
)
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

__all__ = [
    # Base
    "BaseSchema",
    "MessageResponse",
    "PaginatedResponse",
    "PaginationParams",
    # Brand
    "BrandCreate",
    "BrandResponse",
    "BrandUpdate",
    # Category
    "CategoryCreate",
    "CategoryResponse",
    "CategoryTreeResponse",
    "CategoryUpdate",
    # Inventory
    "InventoryAdjustRequest",
    "InventoryResponse",
    # Price History
    "PriceHistoryResponse",
    # Product
    "ProductCreate",
    "ProductDetailResponse",
    "ProductListFilter",
    "ProductResponse",
    "ProductUpdate",
    # Product Attribute
    "ProductAttributeCreate",
    "ProductAttributeResponse",
    "ProductAttributeUpdate",
    # Product Image
    "ProductImageCreate",
    "ProductImageResponse",
    "ProductImageUpdate",
    # Product Variant
    "ProductVariantCreate",
    "ProductVariantResponse",
    "ProductVariantUpdate",
]
