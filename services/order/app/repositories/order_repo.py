from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.models.order import OrderHeader, OrderLine
from typing import Optional


class OrderRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_order(self, order: OrderHeader) -> OrderHeader:
        self.db.add(order)
        await self.db.flush()
        await self.db.refresh(order)
        return order

    async def get_order(self, order_id) -> Optional[OrderHeader]:
        q = await self.db.execute(select(OrderHeader).filter(OrderHeader.order_id == order_id))
        return q.scalars().first()

    async def update_order(self, order: OrderHeader) -> OrderHeader:
        self.db.add(order)
        await self.db.flush()
        await self.db.refresh(order)
        return order

    async def list_orders_by_user(self, user_id):
        q = await self.db.execute(select(OrderHeader).filter(OrderHeader.user_id == user_id))
        return q.scalars().all()
