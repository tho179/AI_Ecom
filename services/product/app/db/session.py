"""
Async database session management.

Provides the ``Database`` helper that owns the async engine and
session factory.  Use ``get_session`` as an async context-manager /
generator to obtain a scoped ``AsyncSession``.
"""

from __future__ import annotations

import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from sqlalchemy import event, text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

logger = logging.getLogger(__name__)

SCHEMA_NAME = "product_svc"


class Database:
    """Manages the async SQLAlchemy engine and session factory."""

    def __init__(
        self,
        database_url: str,
        pool_size: int = 20,
        max_overflow: int = 10,
        echo: bool = False,
    ) -> None:
        self._database_url = database_url
        self._pool_size = pool_size
        self._max_overflow = max_overflow
        self._echo = echo
        self._engine = create_async_engine(
            self._database_url,
            pool_size=self._pool_size,
            max_overflow=self._max_overflow,
            echo=self._echo,
            pool_pre_ping=True,
            pool_recycle=3600,
        )
        self._session_factory = async_sessionmaker(
            bind=self._engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )

        # Ensure every new connection sets the search_path to our schema
        @event.listens_for(self._engine.sync_engine, "connect")
        def _set_search_path(dbapi_connection, _connection_record):  # type: ignore[no-untyped-def]
            cursor = dbapi_connection.cursor()
            cursor.execute(f"SET search_path TO {SCHEMA_NAME}, public")
            cursor.close()

    async def create_schema(self) -> None:
        """Create the ``product_svc`` schema if it does not exist."""
        async with self._engine.begin() as conn:
            await conn.execute(
                text(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_NAME}")
            )
        logger.info("Ensured schema '%s' exists", SCHEMA_NAME)

    @asynccontextmanager
    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        """Yield an ``AsyncSession`` and guarantee proper cleanup."""
        session: AsyncSession = self._session_factory()
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

    async def dispose(self) -> None:
        """Dispose of the connection pool (call on shutdown)."""
        await self._engine.dispose()
        logger.info("Database engine disposed")

    @property
    def engine(self):  # noqa: ANN201
        return self._engine

    @property
    def session_factory(self) -> async_sessionmaker[AsyncSession]:
        return self._session_factory
