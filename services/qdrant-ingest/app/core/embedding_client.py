import httpx
from app.core.config import settings
from typing import List


class EmbeddingClient:
    def __init__(self, api_url: str = None, api_key: str | None = None):
        self.api_url = api_url or settings.EMBEDDING_API_URL
        self.api_key = api_key or settings.EMBEDDING_API_KEY
        self.headers = {"Content-Type": "application/json"}
        if self.api_key:
            self.headers["Authorization"] = f"Bearer {self.api_key}"

    async def embed(self, model: str, texts: List[str]) -> List[List[float]]:
        if not self.api_url:
            raise RuntimeError("No embedding API URL configured")
        payload = {"model": model, "input": texts}
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(self.api_url, json=payload, headers=self.headers)
            r.raise_for_status()
            data = r.json()
        # support both OpenAI-style and ai-service style
        if "data" in data and isinstance(data["data"], list):
            return [item["embedding"] for item in data["data"]]
        if "embeddings" in data:
            return data["embeddings"]
        raise RuntimeError("Unexpected embedding response format")


embed_client = EmbeddingClient()
