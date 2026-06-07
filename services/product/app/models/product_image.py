"""ProductImage ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class ProductImage(Base):
    """Image associated with a product, with explicit sort order.

    Mapped to ``product_svc.product_image``.
    """

    __tablename__ = "product_image"
    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "sort_order",
            name="uq_product_image_product_id_sort_order",
        ),
    )

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    image_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("product.product_id", ondelete="CASCADE"),
        nullable=False,
    )
    image_url: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Fully-qualified URL of the image asset",
    )
    alt_text: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
        comment="Accessible alt-text for the image",
    )
    sort_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
        comment="Display order (0 = primary image)",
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
        back_populates="images",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ProductImage(image_id={self.image_id!r}, "
            f"sort_order={self.sort_order!r})>"
        )
