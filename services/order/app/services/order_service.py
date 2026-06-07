import uuid
from decimal import Decimal
from datetime import datetime
from app.repositories.order_repo import OrderRepository
from app.models.order import OrderHeader, OrderLine, OrderStatus
from app.schemas.order import OrderCreate, OrderItemCreate, OrderCreatedEvent, OrderCancelledEvent
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.event_publisher import EventPublisher
from typing import Optional


class OrderService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = OrderRepository(db)
        self.publisher = EventPublisher()

    async def _generate_order_number(self) -> str:
        return f"ORD-{uuid.uuid4().hex[:12].upper()}"

    async def create_order(self, payload: OrderCreate):
        subtotal = Decimal(0)
        lines = []
        for item in payload.items:
            line_total = item.unit_price_amount * item.quantity
            subtotal += line_total
            lines.append({
                "order_line_id": uuid.uuid4(),
                "product_id": item.product_id,
                "variant_id": item.variant_id,
                "quantity": item.quantity,
                "unit_price_amount": item.unit_price_amount,
                "unit_price_currency": item.unit_price_currency,
                "line_total_amount": line_total,
            })

        total = subtotal + payload.tax_amount + payload.shipping_amount

        order = OrderHeader(
            order_id=uuid.uuid4(),
            order_number=await self._generate_order_number(),
            user_id=payload.user_id,
            cart_id=payload.cart_id,
            status=OrderStatus.PENDING,
            subtotal_amount=subtotal,
            tax_amount=payload.tax_amount,
            shipping_amount=payload.shipping_amount,
            total_amount=total,
            placed_at=None,
        )

        # attach lines
        for l in lines:
            order.lines.append(OrderLine(**l))

        created = await self.repo.create_order(order)

        # publish domain event
        event = OrderCreatedEvent(order_id=created.order_id, order_number=created.order_number, user_id=created.user_id, total_amount=created.total_amount)
        await self.publisher.publish(routing_key="order.created", message=event.dict())

        return created

    async def cancel_order(self, order_id, reason: Optional[str] = None):
        order = await self.repo.get_order(order_id)
        if not order:
            raise ValueError("not_found")
        if order.status == OrderStatus.CANCELLED:
            return order
        prev = order.status
        order.status = OrderStatus.CANCELLED
        order.updated_at = datetime.utcnow()
        updated = await self.repo.update_order(order)

        event = OrderCancelledEvent(order_id=updated.order_id, order_number=updated.order_number, user_id=updated.user_id, reason=reason)
        await self.publisher.publish(routing_key="order.cancelled", message=event.dict())
        return updated

    async def get_order(self, order_id):
        return await self.repo.get_order(order_id)
