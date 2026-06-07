from app.db.neo4j_client import neo4j_client
from app.services.embedding_service import embedding_service
from app.db.qdrant_client import qdrant
from typing import List


class GraphRetriever:
    def __init__(self):
        self.neo4j = neo4j_client
        self.embedding = embedding_service
        self.qdrant = qdrant

    async def related_documents_for_entity(self, cypher_query: str, params: dict = None, top_k: int = 5):
        # run cypher to get node ids or texts
        records = await self.neo4j.run_cypher(cypher_query, params)
        texts = []
        for r in records:
            # Expect record contains a 'text' field or 'id'
            if "text" in r:
                texts.append(r["text"])
            elif "id" in r:
                texts.append(str(r["id"]))

        # embed first text (or query) and search qdrant
        if not texts:
            return []
        query_vec = await self.embedding.embed_text(texts[0])
        hits = await self.qdrant.search(vector=query_vec, top=top_k)
        return [{"id": p.id, "score": p.score, "payload": p.payload} for p in hits]


graph_retriever = GraphRetriever()
