"""Brand ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String, Text, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class Brand(Base):
    """Represents a product brand / manufacturer.

    Mapped to ``product_svc.brand``.
    """

    __tablename__ = "brand"

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    brand_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    name: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        comment="Brand display name",
    )
    logo_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="URL pointing to the brand logo asset",
    )
    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=text("true"),
        nullable=False,
        comment="Soft-delete / deactivation flag",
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
    products: Mapped[list[Product]] = relationship(
        "Product",
        back_populates="brand",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Brand(brand_id={self.brand_id!r}, name={self.name!r})>"
