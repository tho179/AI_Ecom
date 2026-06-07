import httpx
from app.core.config import settings
from typing import Any, Dict, List


class OpenAIClient:
    def __init__(self, api_url: str = None, api_key: str = None):
        self.api_url = api_url or settings.OPENAI_API_URL
        self.api_key = api_key or settings.OPENAI_API_KEY
        self._headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    async def embeddings(self, model: str, input: List[str]) -> List[List[float]]:
        url = f"{self.api_url}/v1/embeddings"
        payload = {"model": model, "input": input}
        async with httpx.AsyncClient(timeout=30) as client:
            r = await client.post(url, json=payload, headers=self._headers)
            r.raise_for_status()
            data = r.json()
        return [item["embedding"] for item in data["data"]]

    async def completion(self, model: str, prompt: str, max_tokens: int = 512) -> str:
        url = f"{self.api_url}/v1/chat/completions"
        payload = {"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens}
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(url, json=payload, headers=self._headers)
            r.raise_for_status()
            data = r.json()
        # accept chat completion style
        if "choices" in data and len(data["choices"])>0:
            return data["choices"][0]["message"]["content"]
        return data.get("text", "")


openai_client = OpenAIClient()
