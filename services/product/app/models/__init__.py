"""Product Service – SQLAlchemy ORM models.

Import every model here so that:

1. ``Base.metadata`` discovers all tables for Alembic ``autogenerate``.
2. Consumers can do ``from app.models import Product, Brand, ...`` directly.
"""

from app.models.audit_log import ProductAuditLog
from app.models.brand import Brand
from app.models.category import Category
from app.models.inventory_item import InventoryItem
from app.models.price_history import ProductPriceHistory
from app.models.product import Product
from app.models.product_attribute import ProductAttribute
from app.models.product_image import ProductImage
from app.models.product_variant import ProductVariant

__all__: list[str] = [
    "Brand",
    "Category",
    "InventoryItem",
    "Product",
    "ProductAttribute",
    "ProductAuditLog",
    "ProductImage",
    "ProductPriceHistory",
    "ProductVariant",
]
