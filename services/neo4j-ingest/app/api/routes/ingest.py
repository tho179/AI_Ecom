from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from app.services.node_loader import load_nodes
from app.services.relationship_loader import load_relationships
from app.services.validator import validate_constraints, validate_counts

router = APIRouter(prefix="/ingest", tags=["ingest"])


class NodesPayload(BaseModel):
    label: str
    nodes: List[Dict[str, Any]]


class RelationsPayload(BaseModel):
    relations: List[Dict[str, Any]]


@router.post("/nodes")
async def ingest_nodes(payload: NodesPayload):
    try:
        await load_nodes(payload.label, payload.nodes)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"ingested": len(payload.nodes)}


@router.post("/relations")
async def ingest_relations(payload: RelationsPayload):
    try:
        await load_relationships(payload.relations)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"ingested": len(payload.relations)}


@router.get("/validate/constraints")
async def validate():
    missing = await validate_constraints()
    return {"missing": missing}


@router.post("/validate/counts")
async def validate_counts_route(checks: Dict[str, int]):
    errs = await validate_counts(checks)
    return {"errors": errs}
