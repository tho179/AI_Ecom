"""ProductAttribute ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, UniqueConstraint, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class ProductAttribute(Base):
    """Arbitrary key/value attributes attached to a product.

    Mapped to ``product_svc.product_attribute``.
    """

    __tablename__ = "product_attribute"
    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "attribute_key",
            name="uq_product_attribute_product_id_attribute_key",
        ),
    )

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    attribute_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("product.product_id", ondelete="CASCADE"),
        nullable=False,
    )
    attribute_key: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Attribute name, e.g. 'material', 'weight'",
    )
    attribute_value: Mapped[str] = mapped_column(
        String(1000),
        nullable=False,
        comment="Attribute value as a string",
    )
    value_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        comment="Data type hint, e.g. 'STRING', 'NUMBER', 'BOOLEAN'",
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
        back_populates="attributes",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ProductAttribute(attribute_id={self.attribute_id!r}, "
            f"key={self.attribute_key!r})>"
        )
