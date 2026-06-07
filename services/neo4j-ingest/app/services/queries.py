from app.db.neo4j_client import neo4j
from typing import List, Dict, Any


async def recommend_similar_products(product_id: str, limit: int = 10) -> List[Dict[str, Any]]:
    q = (
        "MATCH (p:Product {productId: $productId})-[:SIMILAR_TO|CO_PURCHASED_WITH|VIEWED_WITH]->(candidate:Product)"
        " RETURN candidate.productId AS productId, candidate.title AS title, candidate.price AS price, candidate.ratingAvg AS ratingAvg"
        " ORDER BY candidate.ratingAvg DESC, candidate.price ASC LIMIT $limit"
    )
    res = await neo4j.run(q, {"productId": product_id, "limit": limit})
    return res


async def recommend_for_user_session(user_id: str, limit: int = 20) -> List[Dict[str, Any]]:
    q = (
        "MATCH (u:User {userId: $userId})-[:HAS_SESSION]->(s:Session)"
        " OPTIONAL MATCH (s)<-[:BASED_ON_SESSION]-(rec:Recommendation)-[:RECOMMENDS]->(p:Product)"
        " RETURN p.productId AS productId, p.title AS title, rec.score AS score ORDER BY rec.score DESC LIMIT $limit"
    )
    res = await neo4j.run(q, {"userId": user_id, "limit": limit})
    return res


async def search_keyword_map(keyword_text: str, limit: int = 10) -> List[Dict[str, Any]]:
    q = (
        "MATCH (kw:SearchKeyword)-[:MAPS_TO_PRODUCT]->(p:Product)"
        " WHERE kw.normalizedText = $text OR kw.text = $text"
        " RETURN kw.text AS keyword, p.productId AS productId, p.title AS title, p.ratingAvg AS ratingAvg"
        " ORDER BY kw.frequency DESC LIMIT $limit"
    )
    res = await neo4j.run(q, {"text": keyword_text, "limit": limit})
    return res


async def build_grag_context_for_query(query_text: str) -> Dict[str, Any]:
    """Return graph-grounded context for a search query or QueryLog node"""
    q = (
        "MATCH (q:QueryLog) WHERE q.queryText = $text OR q.normalizedQuery = $text"
        " OPTIONAL MATCH (q)-[:SEARCH_RESULT]->(p:Product)"
        " OPTIONAL MATCH (p)<-[:REVIEW_ABOUT]-(r:Review)"
        " OPTIONAL MATCH (r)-[:CONTAINS_TOPIC]->(t:ContentTopic)"
        " OPTIONAL MATCH (t)-[:SUPPORTS_ANSWER]->(a:Answer)"
        " RETURN p.productId AS productId, p.title AS productTitle, r.reviewId AS reviewId, r.title AS reviewTitle, t.topicId AS topicId, t.name AS topicName, a.answerId AS answerId, a.text AS answerText"
        " LIMIT 50"
    )
    rows = await neo4j.run(q, {"text": query_text})
    # aggregate by product
    ctx = {}
    for r in rows:
        pid = r.get("productId")
        if pid not in ctx:
            ctx[pid] = {"productTitle": r.get("productTitle"), "reviews": []}
        if r.get("reviewId"):
            ctx[pid]["reviews"].append({"reviewId": r.get("reviewId"), "reviewTitle": r.get("reviewTitle")})
        if r.get("topicId") and r.get("answerText"):
            ctx[pid].setdefault("answers", []).append({"topicId": r.get("topicId"), "topicName": r.get("topicName"), "answerText": r.get("answerText")})
    return ctx
