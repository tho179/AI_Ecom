import uuid
import json
from app.repositories.cart_repo import CartRepository
from app.models.cart import Cart, CartItem
from app.schemas.cart import AddToCartRequest, UpdateCartItemRequest, RemoveFromCartRequest
from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession
import aioredis
from decimal import Decimal
from typing import Optional


class CartService:
    def __init__(self, db: AsyncSession, redis_url: str = None):
        self.db = db
        self.repo = CartRepository(db)
        self.redis_url = redis_url or settings.REDIS_URL
        self._redis = None

    async def _get_redis(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(self.redis_url, encoding="utf-8", decode_responses=True)
        return self._redis

    async def _cache_cart(self, user_id, cart_data: dict):
        redis = await self._get_redis()
        await redis.set(f"cart:{user_id}", json.dumps(cart_data))

    async def _get_cached_cart(self, user_id) -> Optional[dict]:
        redis = await self._get_redis()
        raw = await redis.get(f"cart:{user_id}")
        if not raw:
            return None
        return json.loads(raw)

    async def add_to_cart(self, payload: AddToCartRequest):
        # get or create cart
        cart = await self.repo.get_or_create_cart(payload.user_id)
        # try find existing item
        existing = await self.repo.find_item(cart.cart_id, payload.item.product_id, payload.item.variant_id)
        if existing:
            existing.quantity += payload.item.quantity
            updated = await self.repo.update_item(existing, existing.quantity)
            item = updated
        else:
            item = CartItem(
                cart_item_id=uuid.uuid4(),
                cart_id=cart.cart_id,
                product_id=payload.item.product_id,
                variant_id=payload.item.variant_id,
                quantity=payload.item.quantity,
                unit_price_amount=payload.item.unit_price_amount,
                unit_price_currency=payload.item.unit_price_currency,
            )
            item = await self.repo.add_item(item)

        # update cache
        items = await self.repo.list_items(cart.cart_id)
        cart_data = {"cart_id": str(cart.cart_id), "user_id": str(cart.user_id), "items": [
            {"cart_item_id": str(i.cart_item_id), "product_id": str(i.product_id), "variant_id": str(i.variant_id) if i.variant_id else None, "quantity": i.quantity, "unit_price_amount": float(i.unit_price_amount), "unit_price_currency": i.unit_price_currency}
            for i in items
        ]}
        await self._cache_cart(payload.user_id, cart_data)
        return item

    async def remove_from_cart(self, payload: RemoveFromCartRequest):
        cart = await self.repo.get_or_create_cart(payload.user_id)
        q = await self.repo.find_item(cart.cart_id, None)  # placeholder
        # find by cart_item_id instead
        items = await self.repo.list_items(cart.cart_id)
        item = next((i for i in items if str(i.cart_item_id) == str(payload.cart_item_id)), None)
        if not item:
            raise ValueError("item_not_found")
        await self.repo.remove_item(item)
        # update cache
        items = await self.repo.list_items(cart.cart_id)
        cart_data = {"cart_id": str(cart.cart_id), "user_id": str(cart.user_id), "items": [
            {"cart_item_id": str(i.cart_item_id), "product_id": str(i.product_id), "variant_id": str(i.variant_id) if i.variant_id else None, "quantity": i.quantity, "unit_price_amount": float(i.unit_price_amount), "unit_price_currency": i.unit_price_currency}
            for i in items
        ]}
        await self._cache_cart(payload.user_id, cart_data)
        return True

    async def update_quantity(self, payload: UpdateCartItemRequest):
        cart = await self.repo.get_or_create_cart(payload.user_id)
        items = await self.repo.list_items(cart.cart_id)
        item = next((i for i in items if str(i.cart_item_id) == str(payload.cart_item_id)), None)
        if not item:
            raise ValueError("item_not_found")
        updated = await self.repo.update_item(item, payload.quantity)
        # update cache
        items = await self.repo.list_items(cart.cart_id)
        cart_data = {"cart_id": str(cart.cart_id), "user_id": str(cart.user_id), "items": [
            {"cart_item_id": str(i.cart_item_id), "product_id": str(i.product_id), "variant_id": str(i.variant_id) if i.variant_id else None, "quantity": i.quantity, "unit_price_amount": float(i.unit_price_amount), "unit_price_currency": i.unit_price_currency}
            for i in items
        ]}
        await self._cache_cart(payload.user_id, cart_data)
        return updated

    async def get_cart(self, user_id):
        # try cached first
        cached = await self._get_cached_cart(user_id)
        if cached:
            return cached
        cart = await self.repo.get_or_create_cart(user_id)
        items = await self.repo.list_items(cart.cart_id)
        cart_data = {"cart_id": str(cart.cart_id), "user_id": str(cart.user_id), "items": [
            {"cart_item_id": str(i.cart_item_id), "product_id": str(i.product_id), "variant_id": str(i.variant_id) if i.variant_id else None, "quantity": i.quantity, "unit_price_amount": float(i.unit_price_amount), "unit_price_currency": i.unit_price_currency}
            for i in items
        ]}
        await self._cache_cart(user_id, cart_data)
        return cart_data

    async def checkout(self, user_id):
        cart = await self.repo.get_or_create_cart(user_id)
        # mark checked out
        cart.status = "CHECKED_OUT"
        await self.repo.save_cart(cart)
        items = await self.repo.list_items(cart.cart_id)
        cart_payload = {"cart_id": str(cart.cart_id), "user_id": str(cart.user_id), "items": [
            {"product_id": str(i.product_id), "variant_id": str(i.variant_id) if i.variant_id else None, "quantity": i.quantity, "unit_price_amount": float(i.unit_price_amount), "unit_price_currency": i.unit_price_currency}
            for i in items
        ]}
        # publish to redis channel for order service to consume
        redis = await self._get_redis()
        await redis.publish("cart:checkout", json.dumps(cart_payload))
        return cart_payload
