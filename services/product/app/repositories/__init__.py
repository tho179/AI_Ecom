"""Product Service – Repository layer."""

from app.repositories.audit_repository import AuditLogRepository
from app.repositories.attribute_repository import ProductAttributeRepository
from app.repositories.base import BaseRepository
from app.repositories.brand_repository import BrandRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.image_repository import ProductImageRepository
from app.repositories.inventory_repository import InventoryItemRepository
from app.repositories.price_history_repository import PriceHistoryRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.variant_repository import ProductVariantRepository

__all__: list[str] = [
    "AuditLogRepository",
    "BaseRepository",
    "BrandRepository",
    "CategoryRepository",
    "InventoryItemRepository",
    "PriceHistoryRepository",
    "ProductAttributeRepository",
    "ProductImageRepository",
    "ProductRepository",
    "ProductVariantRepository",
]
