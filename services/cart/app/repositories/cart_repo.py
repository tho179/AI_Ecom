from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from sqlalchemy import select
from app.models.cart import Cart, CartItem
from typing import Optional


class CartRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_or_create_cart(self, user_id, currency: str = "USD") -> Cart:
        q = await self.db.execute(select(Cart).filter(Cart.user_id == user_id, Cart.status == "ACTIVE"))
        cart = q.scalars().first()
        if cart:
            return cart
        cart = Cart(cart_id=uuid.uuid4(), user_id=user_id, currency=currency)
        self.db.add(cart)
        await self.db.flush()
        await self.db.refresh(cart)
        return cart

    async def get_cart_by_id(self, cart_id) -> Optional[Cart]:
        q = await self.db.execute(select(Cart).filter(Cart.cart_id == cart_id))
        return q.scalars().first()

    async def add_item(self, item: CartItem) -> CartItem:
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def remove_item(self, item: CartItem) -> None:
        await self.db.delete(item)
        await self.db.flush()

    async def update_item(self, item: CartItem, quantity: int) -> CartItem:
        item.quantity = quantity
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def find_item(self, cart_id, product_id, variant_id=None) -> Optional[CartItem]:
        q = await self.db.execute(select(CartItem).filter(CartItem.cart_id == cart_id, CartItem.product_id == product_id, CartItem.variant_id == variant_id))
        return q.scalars().first()

    async def list_items(self, cart_id):
        q = await self.db.execute(select(CartItem).filter(CartItem.cart_id == cart_id))
        return q.scalars().all()

    async def save_cart(self, cart: Cart):
        self.db.add(cart)
        await self.db.flush()
        await self.db.refresh(cart)
        return cart
