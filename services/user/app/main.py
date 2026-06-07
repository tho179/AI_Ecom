from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth as auth_router
from app.api.routes import users as users_router
from app.middleware.auth_middleware import JWTMiddleware

app = FastAPI(title="User Service")

app.add_middleware(JWTMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(users_router.router)


@app.on_event("startup")
async def on_startup():
    from app.db.session import engine
    from app.db.base import Base
    from app.models.user import User
    from app.models.address import Address
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}
