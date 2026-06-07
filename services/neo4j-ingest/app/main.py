from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import ingest, queries
from app.db.neo4j_client import neo4j

app = FastAPI(title="Neo4j Ingestion Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest.router)
app.include_router(queries.router)


@app.on_event("shutdown")
async def shutdown():
    await neo4j.close()


@app.get("/health")
async def health():
    return {"status": "ok"}
