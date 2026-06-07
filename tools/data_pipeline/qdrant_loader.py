import os
import requests
from qdrant_client import QdrantClient
from qdrant_client.http import models as rest
from typing import List, Dict

class QdrantLoader:
    def __init__(self, url: str, api_key: str | None = None, collection: str = "documents", dim: int = 384):
        self.client = QdrantClient(url=url, api_key=api_key)
        self.collection = collection
        self.dim = dim
        self.cf_account = os.environ.get("CLOUDFLARE_ACCOUNT_ID", "")
        self.cf_token = os.environ.get("CLOUDFLARE_API_TOKEN", "")
        
        # create collection if not exists
        try:
            self.client.get_collection(self.collection)
        except Exception:
            self.client.recreate_collection(collection_name=self.collection, vectors_config=rest.VectorParams(size=self.dim, distance=rest.Distance.COSINE))

    def _vectorize_texts(self, texts: List[str]) -> List[List[float]]:
        if not self.cf_account or not self.cf_token:
            raise RuntimeError("CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN must be set")
            
        model = "@cf/baai/bge-small-en-v1.5"
        url = f"https://api.cloudflare.com/client/v4/accounts/{self.cf_account}/ai/run/{model}"
        headers = {"Authorization": f"Bearer {self.cf_token}", "Content-Type": "application/json"}
        
        vectors = []
        for text in texts:
            # simple batching by making individual requests for now to avoid size limits
            res = requests.post(url, headers=headers, json={"text": text})
            res.raise_for_status()
            data = res.json()
            vectors.append(data["result"]["data"][0])
        return vectors

    def upsert_documents(self, docs: List[Dict], text_field: str = "text"):
        texts = [d.get(text_field, "") for d in docs]
        vectors = self._vectorize_texts(texts)
        points = []
        for d, v in zip(docs, vectors):
            points.append(rest.PointStruct(id=str(d.get("id", d.get("document_id", None)) or ""), vector=v, payload=d))
        self.client.upsert(collection_name=self.collection, points=points)
