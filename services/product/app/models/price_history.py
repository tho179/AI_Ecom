"""ProductPriceHistory ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric, String, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class ProductPriceHistory(Base):
    """Immutable audit trail for every base-price change on a product.

    Mapped to ``product_svc.product_price_history``.
    """

    __tablename__ = "product_price_history"

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    price_history_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("product.product_id", ondelete="CASCADE"),
        nullable=False,
    )
    old_price_amount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
    )
    old_price_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        comment="ISO-4217 currency code",
    )
    new_price_amount: Mapped[Decimal] = mapped_column(
        Numeric(18, 2),
        nullable=False,
    )
    new_price_currency: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        comment="ISO-4217 currency code",
    )
    changed_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now(),
    )
    changed_by: Mapped[uuid.UUID | None] = mapped_column(
        nullable=True,
        comment="User / service principal that triggered the change",
    )

    # ------------------------------------------------------------------
    # Relationships
    # ------------------------------------------------------------------
    product: Mapped[Product] = relationship(
        "Product",
        back_populates="price_history",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ProductPriceHistory(price_history_id={self.price_history_id!r}, "
            f"product_id={self.product_id!r})>"
        )
