from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import chat, embedding, rag, graph, recommendation

app = FastAPI(title="AI Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(embedding.router)
app.include_router(rag.router)
app.include_router(graph.router)
app.include_router(recommendation.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
