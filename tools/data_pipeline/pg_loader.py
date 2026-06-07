from sqlalchemy import create_engine, MetaData, Table, Column, String, Text, Integer, Numeric, TIMESTAMP
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.schema import CreateSchema
import pandas as pd


def get_engine(pg_url: str):
    return create_engine(pg_url)


def ensure_schema_and_tables(engine, schema: str = "public"):
    meta = MetaData()
    with engine.connect() as conn:
        if schema != "public":
            conn.execute(CreateSchema(schema))
        # products table
        products = Table(
            "product",
            meta,
            Column("product_id", String, primary_key=True),
            Column("title", Text),
            Column("brand", String(255)),
            Column("description", Text),
            Column("price", Numeric),
            schema=schema,
        )
        reviews = Table(
            "review",
            meta,
            Column("review_id", String, primary_key=True),
            Column("product_id", String),
            Column("user_id", String),
            Column("rating", Integer),
            Column("title", Text),
            Column("body", Text),
            Column("created_at", TIMESTAMP),
            schema=schema,
        )
        meta.create_all(engine)


def load_dataframe(engine, df: pd.DataFrame, table_name: str, schema: str = "public", if_exists: str = "append"):
    df.to_sql(table_name, engine, schema=schema, if_exists=if_exists, index=False)
