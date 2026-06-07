"""Pytest fixtures for the Product Service test suite."""

from __future__ import annotations

import asyncio
import uuid
from typing import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import Settings
from app.db.base import Base


# ── Settings override ─────────────────────────────────────────────

@pytest.fixture(scope="session")
def test_settings() -> Settings:
    return Settings(
        DATABASE_URL="sqlite+aiosqlite:///",
        DB_POOL_SIZE=5,
        DB_MAX_OVERFLOW=0,
        DB_ECHO=False,
    )


# ── Event loop ────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


# ── Database engine & session ─────────────────────────────────────

@pytest_asyncio.fixture(scope="session")
async def async_engine(test_settings: Settings):
    engine = create_async_engine(
        test_settings.DATABASE_URL,
        echo=test_settings.DB_ECHO,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(async_engine) -> AsyncGenerator[AsyncSession, None]:
    session_factory = async_sessionmaker(
        async_engine, expire_on_commit=False
    )
    async with session_factory() as session:
        yield session
        await session.rollback()


# ── HTTP client ───────────────────────────────────────────────────

@pytest_asyncio.fixture
async def client(
    db_session: AsyncSession,
) -> AsyncGenerator[AsyncClient, None]:
    from app.api import deps
    from app.main import create_app

    app = create_app()

    async def _override_get_db():
        yield db_session

    app.dependency_overrides[deps.get_db] = _override_get_db

    transport = ASGITransport(app=app)
    async with AsyncClient(
        transport=transport, base_url="http://test"
    ) as ac:
        yield ac

    app.dependency_overrides.clear()


# ── Sample data fixtures ─────────────────────────────────────────

@pytest.fixture
def sample_brand_data() -> dict:
    return {
        "name": f"Test Brand {uuid.uuid4().hex[:6]}",
        "logo_url": "https://example.com/logo.png",
    }


@pytest.fixture
def sample_category_data() -> dict:
    slug = f"test-cat-{uuid.uuid4().hex[:6]}"
    return {
        "name": "Test Category",
        "slug": slug,
        "description": "A test category",
    }


@pytest.fixture
def sample_product_data() -> dict:
    return {
        "sku": f"TEST-SKU-{uuid.uuid4().hex[:8]}",
        "name": "Test Product",
        "description": "A test product description",
        "status": "DRAFT",
        "base_price_amount": "29.99",
        "base_price_currency": "USD",
    }
