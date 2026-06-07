"""Main API router – aggregates all endpoint routers."""

from fastapi import APIRouter

from app.api.endpoints import brands, categories, health, products

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(brands.router, prefix="/brands", tags=["Brands"])
api_router.include_router(
    categories.router, prefix="/categories", tags=["Categories"]
)
api_router.include_router(
    products.router, prefix="/products", tags=["Products"]
)
