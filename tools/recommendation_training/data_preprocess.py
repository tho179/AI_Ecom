import pandas as pd
import numpy as np
from typing import Tuple


def load_interactions(path: str, user_col: str = "user_id", item_col: str = "item_id", time_col: str | None = None) -> pd.DataFrame:
    df = pd.read_csv(path)
    if user_col not in df.columns or item_col not in df.columns:
        raise ValueError(f"Columns {user_col} and {item_col} must exist in input")
    if time_col and time_col in df.columns:
        df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
        df = df.sort_values(time_col)
    return df[[user_col, item_col] + ([time_col] if time_col else [])]


def train_val_test_split(df: pd.DataFrame, user_col: str = "user_id", item_col: str = "item_id", test_ratio: float = 0.2, val_ratio: float = 0.1, time_col: str | None = None) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    # time-based split per user if time_col provided, otherwise random per user interactions
    users = df[user_col].unique()
    train_rows = []
    val_rows = []
    test_rows = []
    for u in users:
        user_df = df[df[user_col] == u]
        n = len(user_df)
        if n < 3:
            train_rows.append(user_df)
            continue
        if time_col and time_col in user_df.columns:
            user_df = user_df.sort_values(time_col)
        # holdout last interactions for test and val
        n_test = max(1, int(n * test_ratio))
        n_val = max(1, int(n * val_ratio))
        train_end = n - n_test - n_val
        if train_end <= 0:
            train_rows.append(user_df.iloc[:1])
            val_rows.append(user_df.iloc[1:2])
            test_rows.append(user_df.iloc[2:3])
            continue
        train_rows.append(user_df.iloc[:train_end])
        val_rows.append(user_df.iloc[train_end:train_end + n_val])
        test_rows.append(user_df.iloc[train_end + n_val:])

    train = pd.concat(train_rows).reset_index(drop=True) if train_rows else pd.DataFrame(columns=df.columns)
    val = pd.concat(val_rows).reset_index(drop=True) if val_rows else pd.DataFrame(columns=df.columns)
    test = pd.concat(test_rows).reset_index(drop=True) if test_rows else pd.DataFrame(columns=df.columns)
    return train, val, test


def build_id_mappings(train_df: pd.DataFrame, user_col: str = "user_id", item_col: str = "item_id"):
    users = train_df[user_col].unique()
    items = train_df[item_col].unique()
    user2id = {u: i for i, u in enumerate(users)}
    item2id = {i: j for j, i in enumerate(items)}
    return user2id, item2id
