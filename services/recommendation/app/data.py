from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import pandas as pd


RETAILROCKET_COLUMNS = ["session_id", "timestamp", "user_id", "item_id", "event_type"]


@dataclass
class PreprocessedData:
    interactions: pd.DataFrame
    users: pd.Index
    items: pd.Index


class RetailRocketPreprocessor:
    """Load and clean RetailRocket events into a canonical implicit-feedback table."""

    def __init__(self, min_user_interactions: int = 3, min_item_interactions: int = 3):
        self.min_user_interactions = min_user_interactions
        self.min_item_interactions = min_item_interactions

    def load(self, path: str | Path) -> pd.DataFrame:
        data = pd.read_csv(path)
        missing = set(RETAILROCKET_COLUMNS) - set(data.columns)
        if missing:
            raise ValueError(f"Missing required columns: {sorted(missing)}")
        data = data[RETAILROCKET_COLUMNS].copy()
        data["timestamp"] = pd.to_datetime(data["timestamp"], unit="s", errors="coerce")
        data = data.dropna(subset=["user_id", "item_id", "event_type", "timestamp"])
        data["user_id"] = data["user_id"].astype(str)
        data["item_id"] = data["item_id"].astype(str)
        data["event_type"] = data["event_type"].astype(str).str.lower()
        data = data.sort_values(["user_id", "timestamp", "item_id"]).drop_duplicates(
            subset=["user_id", "item_id", "timestamp", "event_type"]
        )
        return data.reset_index(drop=True)

    def build_implicit_feedback(self, events: pd.DataFrame) -> pd.DataFrame:
        weights = {"click": 1.0, "view": 1.0, "add_to_cart": 3.0, "cart": 3.0, "purchase": 5.0, "transaction": 5.0}
        feedback = events.copy()
        feedback["weight"] = feedback["event_type"].map(weights).fillna(1.0).astype(float)
        feedback = (
            feedback.groupby(["user_id", "item_id"], as_index=False)
            .agg(
                score=("weight", "sum"),
                last_event_at=("timestamp", "max"),
                event_count=("event_type", "count"),
            )
            .sort_values(["user_id", "last_event_at", "item_id"])
        )
        return feedback.reset_index(drop=True)

    def filter_sparse(self, feedback: pd.DataFrame) -> pd.DataFrame:
        user_counts = feedback.groupby("user_id")["item_id"].count()
        item_counts = feedback.groupby("item_id")["user_id"].count()
        valid_users = user_counts[user_counts >= self.min_user_interactions].index
        valid_items = item_counts[item_counts >= self.min_item_interactions].index
        filtered = feedback[
            feedback["user_id"].isin(valid_users) & feedback["item_id"].isin(valid_items)
        ].copy()
        return filtered.reset_index(drop=True)

    def preprocess(self, path: str | Path) -> PreprocessedData:
        raw = self.load(path)
        feedback = self.build_implicit_feedback(raw)
        feedback = self.filter_sparse(feedback)
        users = pd.Index(sorted(feedback["user_id"].unique()), name="user_id")
        items = pd.Index(sorted(feedback["item_id"].unique()), name="item_id")
        return PreprocessedData(interactions=feedback, users=users, items=items)
