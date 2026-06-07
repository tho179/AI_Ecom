"""ProductVariant ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    ForeignKey,
    Numeric,
    String,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class ProductVariant(Base):
    """A purchasable variant of a product (colour / size combinations, etc.).

    Mapped to ``product_svc.product_variant``.
    """

    __tablename__ = "product_variant"
    __table_args__ = (
        CheckConstraint(
            "price_delta_amount >= 0",
            name="price_delta_amount_non_negative",
        ),
    )

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    variant_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("product.product_id", ondelete="CASCADE"),
        nullable=False,
    )
    variant_sku: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        comment="Globally unique variant SKU",
    )
    color: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )
    size: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )
    price_delta_amount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
        default=Decimal("0.00"),
        server_default=text("0"),
        comment="Additional price on top of the product base price",
    )
    price_delta_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        comment="ISO-4217 currency code for the price delta",
    )
    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False,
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
    product: Mapped[Product] = relationship(
        "Product",
        back_populates="variants",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ProductVariant(variant_id={self.variant_id!r}, "
            f"variant_sku={self.variant_sku!r})>"
        )
