"""Product Service – FastAPI application entry point."""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.deps import get_settings
from app.api.router import api_router
from app.core.exceptions import AppException
from app.core.logging import setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    s = get_settings()
    setup_logging(s.LOG_LEVEL)
    
    import app.api.deps as deps
    from app.db.session import Database
    if deps._database is None:
        deps._database = Database(
            database_url=s.DATABASE_URL,
            pool_size=s.DB_POOL_SIZE,
            max_overflow=s.DB_MAX_OVERFLOW,
            echo=s.DB_ECHO,
        )
        
    from app.db.base import Base
    import app.models
    await deps._database.create_schema()
    async with deps._database.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
    yield
    # Dispose the database engine on shutdown
    if deps._database is not None:
        await deps._database.dispose()


def create_app() -> FastAPI:
    s = get_settings()

    app = FastAPI(
        title=s.APP_NAME,
        version=s.APP_VERSION,
        debug=s.DEBUG,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # ── Middleware ─────────────────────────────────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=s.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ── Exception handlers ────────────────────────────────────────
    @app.exception_handler(AppException)
    async def app_exception_handler(
        request: Request, exc: AppException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.error_code, "detail": exc.detail},
        )

    # ── Routers ───────────────────────────────────────────────────
    app.include_router(api_router)

    return app


app = create_app()
