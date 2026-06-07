"""Category ORM model (self-referential / hierarchical)."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String, Text, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class Category(Base):
    """Hierarchical product category with self-referential parent/children.

    Mapped to ``product_svc.category``.
    """

    __tablename__ = "category"

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    category_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    parent_category_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey(
            "category.category_id",
            ondelete="SET NULL",
        ),
        nullable=True,
        comment="FK to parent category (NULL = root node)",
    )
    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Human-readable category name",
    )
    slug: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        comment="URL-safe identifier for the category",
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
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
    # Self-referential relationships
    # ------------------------------------------------------------------
    parent: Mapped[Category | None] = relationship(
        "Category",
        back_populates="children",
        remote_side="Category.category_id",
        lazy="selectin",
    )
    children: Mapped[list[Category]] = relationship(
        "Category",
        back_populates="parent",
        lazy="selectin",
    )

    # ------------------------------------------------------------------
    # Relationship to products
    # ------------------------------------------------------------------
    products: Mapped[list[Product]] = relationship(
        "Product",
        back_populates="category",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<Category(category_id={self.category_id!r}, "
            f"slug={self.slug!r})>"
        )
