from __future__ import annotations

from dataclasses import asdict
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional

import numpy as np
import pandas as pd
import torch
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .config import RecommendationConfig
from .trainer import RecommendationArtifacts, RecommendationTrainer


class RecommendationRequest(BaseModel):
    user_id: str
    top_k: int = Field(default=10, ge=1, le=100)
    session_items: List[str] = Field(default_factory=list)
    candidate_items: Optional[List[str]] = None


class RecommendationResponse(BaseModel):
    user_id: str
    top_k: int
    recommendations: List[dict]
    model: str


class TrainRequest(BaseModel):
    csv_path: str


class TrainResponse(BaseModel):
    metrics: dict
    users: int
    items: int


app = FastAPI(title="Recommendation Service", version="1.0.0")
config = RecommendationConfig()
trainer = RecommendationTrainer(config)
ARTIFACTS: RecommendationArtifacts | None = None


def _build_fallback_recommendations(top_k: int) -> List[dict]:
    if ARTIFACTS is None:
        return []
    items = sorted(ARTIFACTS.item_popularity.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
    return [{"item_id": item_id, "score": float(score), "reason": "popularity_fallback"} for item_id, score in items]


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "trained": ARTIFACTS is not None}


@app.post("/train", response_model=TrainResponse)
def train(request: TrainRequest) -> TrainResponse:
    global ARTIFACTS
    csv_path = Path(request.csv_path)
    if not csv_path.exists():
        raise HTTPException(status_code=400, detail=f"Dataset not found: {csv_path}")
    preprocessed, artifacts, metrics = trainer.train(str(csv_path))
    ARTIFACTS = artifacts
    return TrainResponse(metrics=metrics, users=len(preprocessed.users), items=len(preprocessed.items))


@app.post("/recommendations", response_model=RecommendationResponse)
def recommend(request: RecommendationRequest) -> RecommendationResponse:
    if ARTIFACTS is None or ARTIFACTS.lightgcn is None:
        return RecommendationResponse(
            user_id=request.user_id,
            top_k=request.top_k,
            recommendations=_build_fallback_recommendations(request.top_k),
            model="popularity_fallback",
        )

    if request.user_id not in ARTIFACTS.user_to_idx:
        return RecommendationResponse(
            user_id=request.user_id,
            top_k=request.top_k,
            recommendations=_build_fallback_recommendations(request.top_k),
            model="popularity_fallback",
        )

    user_idx = ARTIFACTS.user_to_idx[request.user_id]
    item_ids = ARTIFACTS.idx_to_item
    user_embs, item_embs = ARTIFACTS.lightgcn.propagate(ARTIFACTS.adjacency)
    user_scores = user_embs[user_idx]
    scores = torch.matmul(item_embs, user_scores)
    top_indices = torch.topk(scores, k=min(request.top_k, len(item_ids))).indices.tolist()
    results = []
    for idx in top_indices:
        item_id = item_ids[idx]
        results.append(
            {
                "item_id": item_id,
                "score": float(scores[idx].detach().cpu().item()),
                "reason": "lightgcn",
            }
        )
    return RecommendationResponse(user_id=request.user_id, top_k=request.top_k, recommendations=results, model="lightgcn")


@app.get("/metrics")
def metrics() -> dict:
    if ARTIFACTS is None:
        return {"trained": False}
    return {"trained": True, "models": ["node2vec", "lightgcn"], "item_count": len(ARTIFACTS.idx_to_item)}
