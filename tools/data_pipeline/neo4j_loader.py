from neo4j import GraphDatabase
from typing import List, Dict


class Neo4jLoader:
    def __init__(self, uri: str, user: str, password: str):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def load_products(self, products: List[Dict]):
        with self.driver.session() as session:
            for p in products:
                session.run(
                    "MERGE (prod:Product {id: $id}) SET prod.title = $title, prod.brand = $brand, prod.description = $description, prod.price = $price",
                    id=str(p.get("product_id")), title=p.get("title"), brand=p.get("brand"), description=p.get("description"), price=p.get("price"),
                )
                # categories: if present as list
                cats = p.get("categories") or []
                for c in cats:
                    session.run(
                        "MERGE (cat:Category {name: $name}) MERGE (prod:Product {id: $id}) MERGE (prod)-[:HAS_CATEGORY]->(cat)",
                        name=c, id=str(p.get("product_id")),
                    )

    def load_reviews(self, reviews: List[Dict]):
        with self.driver.session() as session:
            for r in reviews:
                session.run(
                    "MERGE (u:User {id: $user_id}) MERGE (rev:Review {id: $review_id}) SET rev.body = $body, rev.rating = $rating, rev.title = $title MERGE (u)-[:WROTE]->(rev)",
                    user_id=str(r.get("user_id")), review_id=str(r.get("review_id")), body=r.get("body"), rating=r.get("rating"), title=r.get("title"),
                )
                session.run(
                    "MERGE (prod:Product {id: $product_id}) MERGE (rev:Review {id: $review_id}) MERGE (rev)-[:REVIEWS]->(prod)",
                    product_id=str(r.get("product_id")), review_id=str(r.get("review_id")),
                )
