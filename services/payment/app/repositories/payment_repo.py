from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.payment import PaymentIntent, PaymentTransaction, RefundRequest
from typing import Optional


class PaymentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_intent(self, intent: PaymentIntent) -> PaymentIntent:
        self.db.add(intent)
        await self.db.flush()
        await self.db.refresh(intent)
        return intent

    async def get_by_id(self, intent_id) -> Optional[PaymentIntent]:
        q = await self.db.execute(select(PaymentIntent).filter(PaymentIntent.payment_intent_id == intent_id))
        return q.scalars().first()

    async def get_by_idempotency(self, idempotency_key: str) -> Optional[PaymentIntent]:
        q = await self.db.execute(select(PaymentIntent).filter(PaymentIntent.idempotency_key == idempotency_key))
        return q.scalars().first()

    async def save_transaction(self, tx: PaymentTransaction) -> PaymentTransaction:
        self.db.add(tx)
        await self.db.flush()
        await self.db.refresh(tx)
        return tx

    async def save_refund(self, refund: RefundRequest) -> RefundRequest:
        self.db.add(refund)
        await self.db.flush()
        await self.db.refresh(refund)
        return refund

    async def update_intent(self, intent: PaymentIntent) -> PaymentIntent:
        self.db.add(intent)
        await self.db.flush()
        await self.db.refresh(intent)
        return intent
