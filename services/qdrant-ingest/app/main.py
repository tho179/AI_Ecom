from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import vectors

app = FastAPI(title="Qdrant Ingestion Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vectors.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
