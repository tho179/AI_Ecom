from fastapi import APIRouter
from app.services.retriever_graph import graph_retriever

router = APIRouter(prefix="/graph", tags=["graph"])


@router.post("/related")
async def related(cypher: str):
    results = await graph_retriever.related_documents_for_entity(cypher)
    return results
