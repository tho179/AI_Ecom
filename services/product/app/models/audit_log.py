"""ProductAuditLog ORM model."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import JSON, String, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ProductAuditLog(Base):
    """Generic audit-log table that captures before/after snapshots of
    any entity mutation within the Product Service.

    Mapped to ``product_svc.product_audit_log``.
    """

    __tablename__ = "product_audit_log"

    # ------------------------------------------------------------------
    # Columns
    # ------------------------------------------------------------------
    audit_id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    entity_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="Name of the entity being audited, e.g. 'Product'",
    )
    entity_id: Mapped[uuid.UUID] = mapped_column(
        nullable=False,
        comment="PK of the entity row that was mutated",
    )
    action_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        comment="INSERT / UPDATE / DELETE",
    )
    changed_by: Mapped[uuid.UUID | None] = mapped_column(
        nullable=True,
        comment="User / service principal that triggered the change",
    )
    changed_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now(),
    )
    old_data: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
        comment="Snapshot of the entity BEFORE the change",
    )
    new_data: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
        comment="Snapshot of the entity AFTER the change",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"<ProductAuditLog(audit_id={self.audit_id!r}, "
            f"entity_name={self.entity_name!r}, "
            f"action_type={self.action_type!r})>"
        )
