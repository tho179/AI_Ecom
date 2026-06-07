from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import cart as cart_router

app = FastAPI(title="Cart Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cart_router.router)


@app.on_event("startup")
async def on_startup():
    from app.db.session import engine
    from app.db.base import Base
    from app.models.cart import Cart, CartItem
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}
