import pandas as pd
from typing import Tuple


def transform_products(df: pd.DataFrame) -> pd.DataFrame:
    # select/rename key fields
    df = df.copy()
    # choose first id-like column
    id_col = None
    for c in df.columns:
        if c.lower().endswith("id"):
            id_col = c
            break
    if id_col is None:
        raise ValueError("No id column found for products")
    df = df.rename(columns={id_col: "product_id"})
    # ensure product_id is string
    df["product_id"] = df["product_id"].astype(str)
    # keep common fields
    cols = [c for c in ["product_id", "title", "brand", "description", "price"] if c in df.columns]
    return df[cols]


def transform_reviews(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # find id columns
    id_col = None
    if "review_id" in df.columns:
        id_col = "review_id"
    else:
        for c in df.columns:
            if c.lower().endswith("id") and c.lower() != "product_id":
                id_col = c
                break
    if id_col is None:
        df["review_id"] = df.index.astype(str)
    else:
        df = df.rename(columns={id_col: "review_id"})

    # ensure product_id exists
    if "product_id" not in df.columns:
        raise ValueError("product_id not found in reviews")

    # keep standard fields
    cols = [c for c in ["review_id", "product_id", "user_id", "rating", "title", "body", "unixReviewTime", "reviewTime"] if c in df.columns]
    return df[cols]
