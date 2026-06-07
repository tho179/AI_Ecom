from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import reviews as reviews_router

app = FastAPI(title="Review Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(reviews_router.router)


@app.on_event("startup")
async def on_startup():
    from app.db.session import engine
    from app.db.base import Base
    from app.models.review import Review, ReviewSummary
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}
