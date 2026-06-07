"""InventoryItem ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.product import Product


class InventoryItem(Base):
    """Per-warehouse stock record for a product.

    Mapped to ``product_svc.inventory_item``.
    """

    __tablename__ = "inventory_item"
    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "warehouse_code",
            name="uq_inventory_item_product_id_warehouse_code",
        ),
        CheckConstraint(
            "available_qty >= 0",
            name="available_qty_non_negative",
        ),
        CheckConstraint(
            "reserved_qty >= 0",
            name="reserved_qty_non_negative",
        ),
    )

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    inventory_item_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("product.product_id", ondelete="CASCADE"),
        nullable=False,
    )
    warehouse_code: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        comment="Identifier for the warehouse / fulfilment centre",
    )
    available_qty: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
        comment="Units available for sale",
    )
    reserved_qty: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
        comment="Units reserved by pending orders",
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
        back_populates="inventory_items",
        lazy="selectin",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<InventoryItem(inventory_item_id={self.inventory_item_id!r}, "
            f"warehouse_code={self.warehouse_code!r})>"
        )
