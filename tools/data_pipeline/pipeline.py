import os
import argparse
from dotenv import load_dotenv
load_dotenv()
from reader import read_file
from cleaner import clean_products, clean_reviews
from transformer import transform_products, transform_reviews
from pg_loader import get_engine, ensure_schema_and_tables, load_dataframe
from neo4j_loader import Neo4jLoader
from qdrant_loader import QdrantLoader
from dotenv import load_dotenv


def run_pipeline(product_source: str, review_source: str, retailrocket_source: str = None, pg_schema: str = "public"):
    # 1. Download (if URLs)
    def ensure_path(src):
        if src.startswith("http"):
            return download_url(src)
        return src

    prod_path = ensure_path(product_source)
    rev_path = ensure_path(review_source)
    rr_path = ensure_path(retailrocket_source) if retailrocket_source else None

    # 2. Read
    print("Reading product data from", prod_path)
    products_df = read_file(prod_path)
    print("Reading review data from", rev_path)
    reviews_df = read_file(rev_path)
    if rr_path:
        print("Reading retailrocket data from", rr_path)
        rr_df = read_file(rr_path)
    else:
        rr_df = None

    # 3. Clean
    print("Cleaning data")
    products_df = clean_products(products_df)
    reviews_df = clean_reviews(reviews_df)

    # 4. Transform
    print("Transforming data")
    products_std = transform_products(products_df)
    reviews_std = transform_reviews(reviews_df)

    # 5. Load into PostgreSQL
    pg_url = os.environ.get("POSTGRES_URL")
    if not pg_url:
        raise RuntimeError("POSTGRES_URL not set in environment")
    engine = get_engine(pg_url)
    ensure_schema_and_tables(engine, schema=pg_schema)
    print("Loading products to Postgres")
    load_dataframe(engine, products_std, "product", schema=pg_schema)
    print("Loading reviews to Postgres")
    load_dataframe(engine, reviews_std, "review", schema=pg_schema)

    # 6. Load into Neo4j
    neo4j_uri = os.environ.get("NEO4J_URI")
    neo4j_user = os.environ.get("NEO4J_USER")
    neo4j_pw = os.environ.get("NEO4J_PASSWORD")
    if neo4j_uri and neo4j_user and neo4j_pw:
        print("Loading into Neo4j")
        neo_loader = Neo4jLoader(neo4j_uri, neo4j_user, neo4j_pw)
        neo_loader.load_products(products_std.fillna({}).to_dict(orient="records"))
        neo_loader.load_reviews(reviews_std.fillna({}).to_dict(orient="records"))
        neo_loader.close()
    else:
        print("Skipping Neo4j load (env not set)")

    # 7. Load into Qdrant
    qdrant_url = os.environ.get("QDRANT_URL")
    qdrant_key = os.environ.get("QDRANT_API_KEY")
    qdrant_collection = os.environ.get("QDRANT_COLLECTION") or "documents"
    if qdrant_url:
        print("Upserting to Qdrant")
        q_loader = QdrantLoader(qdrant_url, qdrant_key, collection=qdrant_collection)
        # upsert products
        prod_docs = []
        for p in products_std.fillna({}).to_dict(orient="records"):
            prod_docs.append({"id": p.get("product_id"), "text": (p.get("title") or "") + "\n" + (p.get("description") or ""), "metadata": p})
        q_loader.upsert_documents(prod_docs, text_field="text")
        # upsert reviews
        rev_docs = []
        for r in reviews_std.fillna({}).to_dict(orient="records"):
            rev_docs.append({"id": r.get("review_id"), "text": (r.get("title") or "") + "\n" + (r.get("body") or ""), "metadata": r})
        q_loader.upsert_documents(rev_docs, text_field="text")
    else:
        print("Skipping Qdrant load (env not set)")

    print("Pipeline finished")


if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser(description="Data ingestion pipeline")
    parser.add_argument("--products", required=True, help="Path or URL to products dataset")
    parser.add_argument("--reviews", required=True, help="Path or URL to reviews dataset")
    parser.add_argument("--retailrocket", required=False, help="Path or URL to RetailRocket dataset")
    parser.add_argument("--pgschema", default="public")
    args = parser.parse_args()
    run_pipeline(args.products, args.reviews, args.retailrocket, pg_schema=args.pgschema)
