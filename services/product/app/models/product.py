"""Product ORM model – the aggregate root of the Product Service."""

from __future__ import annotations

import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    Numeric,
    String,
    Text,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.brand import Brand
    from app.models.category import Category
    from app.models.inventory_item import InventoryItem
    from app.models.price_history import ProductPriceHistory
    from app.models.product_attribute import ProductAttribute
    from app.models.product_image import ProductImage
    from app.models.product_variant import ProductVariant


class Product(Base):
    """Core product entity – the aggregate root.

    Mapped to ``product_svc.product``.
    """

    __tablename__ = "product"
    __table_args__ = (
        CheckConstraint(
            "status IN ('DRAFT', 'ACTIVE', 'INACTIVE', 'ARCHIVED')",
            name="product_status_check",
        ),
        CheckConstraint(
            "base_price_amount >= 0",
            name="base_price_amount_non_negative",
        ),
    )

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    product_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    brand_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("brand.brand_id", ondelete="RESTRICT"),
        nullable=False,
    )
    category_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("category.category_id", ondelete="RESTRICT"),
        nullable=False,
    )
    sku: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        comment="Stock-keeping unit – globally unique product code",
    )
    name: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="DRAFT",
        server_default=text("'DRAFT'"),
        comment="Lifecycle status of the product",
    )
    base_price_amount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
        comment="Base price amount (before variant deltas)",
    )
    base_price_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        comment="ISO-4217 currency code for the base price",
    )
    created_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------
    brand: Mapped[Brand] = relationship(
        "Brand",
        back_populates="products",
        lazy="selectin",
    )
    category: Mapped[Category] = relationship(
        "Category",
        back_populates="products",
        lazy="selectin",
    )
    variants: Mapped[list[ProductVariant]] = relationship(
        "ProductVariant",
        back_populates="product",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    attributes: Mapped[list[ProductAttribute]] = relationship(
        "ProductAttribute",
        back_populates="product",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    images: Mapped[list[ProductImage]] = relationship(
        "ProductImage",
        back_populates="product",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    inventory_items: Mapped[list[InventoryItem]] = relationship(
        "InventoryItem",
        back_populates="product",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
    price_history: Mapped[list[ProductPriceHistory]] = relationship(
        "ProductPriceHistory",
        back_populates="product",
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<Product(product_id={self.product_id!r}, sku={self.sku!r})>"
        )
