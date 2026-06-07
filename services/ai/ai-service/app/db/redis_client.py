import aioredis
from app.core.config import settings
from typing import Optional


class RedisClient:
    def __init__(self, url: str = None):
        self.url = url or settings.REDIS_URL
        self._client: Optional[aioredis.Redis] = None

    async def get_client(self):
        if self._client is None:
            self._client = await aioredis.from_url(self.url, encoding="utf-8", decode_responses=True)
        return self._client


redis = RedisClient()
