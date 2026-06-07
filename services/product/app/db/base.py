"""
SQLAlchemy 2.0 declarative base and common mixins.

All ORM models should inherit from ``Base`` (and optionally mix in
``TimestampMixin``) to get automatic table naming and audit columns.
"""

from __future__ import annotations

import re
from datetime import datetime

from sqlalchemy import MetaData, func
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    declared_attr,
    mapped_column,
)

# Convention used by Alembic for auto-generated constraint names
NAMING_CONVENTION: dict[str, str] = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


def _camel_to_snake(name: str) -> str:
    """Convert a CamelCase class name to a snake_case table name.

    Examples
    --------
    >>> _camel_to_snake("ProductCategory")
    'product_category'
    >>> _camel_to_snake("HTMLParser")
    'html_parser'
    """
    s1 = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    return re.sub(r"([a-z\d])([A-Z])", r"\1_\2", s1).lower()


class Base(DeclarativeBase):
    """Application-wide declarative base.

    * All tables live under the ``product_svc`` schema.
    * Table names are auto-generated from the class name
      (``CamelCase`` → ``snake_case``).
    """

    metadata = MetaData(
        schema="product_svc",
        naming_convention=NAMING_CONVENTION,
    )

    @declared_attr.directive
    @classmethod
    def __tablename__(cls) -> str:  # noqa: N805
        return _camel_to_snake(cls.__name__)


class TimestampMixin:
    """Mixin that adds ``created_at`` and ``updated_at`` audit columns."""

    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
