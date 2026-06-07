import json
import asyncio
from app.core.config import settings
import aio_pika


class EventPublisher:
    def __init__(self, url: str = None):
        self.url = url or settings.RABBITMQ_URL
        self._connection = None
        self._channel = None

    async def connect(self):
        if self._connection:
            return
        self._connection = await aio_pika.connect_robust(self.url)
        self._channel = await self._connection.channel()

    async def publish(self, routing_key: str, message: dict):
        await self.connect()
        body = json.dumps(message).encode()
        await self._channel.default_exchange.publish(
            aio_pika.Message(body=body), routing_key=routing_key
        )

    async def close(self):
        if self._connection:
            await self._connection.close()
