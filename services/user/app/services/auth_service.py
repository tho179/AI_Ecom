import uuid
from datetime import timedelta
from typing import Tuple
from app.core.config import settings
from app.core.security import create_access_token
import aioredis


class AuthService:
    def __init__(self, redis_url: str = None):
        self.redis_url = redis_url or settings.REDIS_URL
        self._redis = None

    async def _get_redis(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(self.redis_url, encoding="utf-8", decode_responses=True)
        return self._redis

    async def create_tokens(self, subject: str, role: str) -> Tuple[str, str]:
        access_payload = {"sub": str(subject), "role": role}
        access_token = create_access_token(access_payload)

        refresh_token = str(uuid.uuid4())
        redis = await self._get_redis()
        # store refresh token -> user mapping with expiration
        await redis.set(f"refresh:{refresh_token}", subject, ex=int(timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS).total_seconds()))
        return access_token, refresh_token

    async def refresh(self, refresh_token: str) -> Tuple[str, str]:
        redis = await self._get_redis()
        subject = await redis.get(f"refresh:{refresh_token}")
        if not subject:
            raise ValueError("invalid_refresh")
        # optionally rotate refresh token
        await redis.delete(f"refresh:{refresh_token}")
        # create new tokens
        access_token, new_refresh = await self.create_tokens(subject, role="user")
        return access_token, new_refresh

    async def revoke_refresh(self, refresh_token: str) -> None:
        redis = await self._get_redis()
        await redis.delete(f"refresh:{refresh_token}")
