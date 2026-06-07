import pandas as pd
import numpy as np
import re


def normalize_text(s: str) -> str:
    if pd.isna(s):
        return s
    s = re.sub(r"\s+", " ", str(s))
    return s.strip()


def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    # common product fields normalization
    df = df.copy()
    # try common column names
    for col in ["title", "name", "product_title"]:
        if col in df.columns:
            df.rename(columns={col: "title"}, inplace=True)
            break
    for col in ["description", "product_description"]:
        if col in df.columns:
            df.rename(columns={col: "description"}, inplace=True)
            break

    if "title" in df.columns:
        df["title"] = df["title"].apply(normalize_text)
    if "description" in df.columns:
        df["description"] = df["description"].apply(normalize_text)

    # drop rows without product id or title
    id_cols = [c for c in df.columns if c.lower().endswith("id")]
    if id_cols:
        df = df.dropna(subset=[id_cols[0]])

    df = df.replace({np.nan: None})
    return df


def clean_reviews(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # normalize typical columns
    for col in ["reviewText", "review_text", "text"]:
        if col in df.columns:
            df.rename(columns={col: "body"}, inplace=True)
            break
    for col in ["summary", "title"]:
        if col in df.columns:
            df.rename(columns={col: "title"}, inplace=True)
            break

    if "body" in df.columns:
        df["body"] = df["body"].apply(normalize_text)
    if "title" in df.columns:
        df["title"] = df["title"].apply(normalize_text)

    # rating normalization
    for col in ["overall", "rating", "stars"]:
        if col in df.columns:
            df.rename(columns={col: "rating"}, inplace=True)
            break

    df = df.replace({np.nan: None})
    return df
