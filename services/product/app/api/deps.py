"""FastAPI dependency injection helpers."""

from __future__ import annotations

from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.db.session import Database

_settings: Settings | None = None
_database: Database | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    global _database
    if _database is None:
        s = get_settings()
        _database = Database(
            database_url=s.DATABASE_URL,
            pool_size=s.DB_POOL_SIZE,
            max_overflow=s.DB_MAX_OVERFLOW,
            echo=s.DB_ECHO,
        )
    async with _database.get_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
