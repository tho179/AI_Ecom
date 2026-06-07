import uuid
from decimal import Decimal
from app.repositories.payment_repo import PaymentRepository
from app.models.payment import PaymentIntent, PaymentTransaction, RefundRequest, PaymentStatus
from app.schemas.payment import CreatePaymentRequest, VerifyPaymentRequest, RefundRequestIn
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.event_publisher import EventPublisher
from datetime import datetime


class PaymentService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = PaymentRepository(db)
        self.publisher = EventPublisher()

    async def create_payment(self, payload: CreatePaymentRequest):
        # idempotency: check existing
        existing = await self.repo.get_by_idempotency(payload.idempotency_key)
        if existing:
            return existing

        intent = PaymentIntent(
            payment_intent_id=uuid.uuid4(),
            order_id=payload.order_id,
            user_id=payload.user_id,
            amount=payload.amount,
            currency=payload.currency,
            status=PaymentStatus.PENDING,
            idempotency_key=payload.idempotency_key,
        )
        created = await self.repo.create_intent(intent)

        # publish event
        await self.publisher.publish("payment.created", {
            "payment_intent_id": str(created.payment_intent_id),
            "order_id": str(created.order_id),
            "user_id": str(created.user_id),
            "amount": float(created.amount),
            "currency": created.currency,
            "status": created.status.value,
        })
        return created

    async def verify_payment(self, payment_intent_id, payload: VerifyPaymentRequest):
        intent = await self.repo.get_by_id(payment_intent_id)
        if not intent:
            raise ValueError("not_found")

        # save transaction
        tx = PaymentTransaction(
            payment_transaction_id=uuid.uuid4(),
            payment_intent_id=payment_intent_id,
            provider_transaction_id=payload.provider_transaction_id,
            transaction_type="authorization",
            amount=intent.amount,
            currency=intent.currency,
            status=payload.status,
        )
        await self.repo.save_transaction(tx)

        # update intent status
        if payload.status.upper() in ("AUTHORIZED", "CAPTURED"):
            intent.status = PaymentStatus.CAPTURED if payload.status.upper() == "CAPTURED" else PaymentStatus.AUTHORIZED
        else:
            intent.status = PaymentStatus.FAILED

        intent.provider_name = payload.provider_name
        intent.updated_at = datetime.utcnow()
        updated = await self.repo.update_intent(intent)

        # publish event
        await self.publisher.publish("payment.verified", {
            "payment_intent_id": str(updated.payment_intent_id),
            "order_id": str(updated.order_id),
            "status": updated.status.value,
        })
        return updated

    async def refund(self, payment_intent_id, payload: RefundRequestIn):
        intent = await self.repo.get_by_id(payment_intent_id)
        if not intent:
            raise ValueError("not_found")

        refund = RefundRequest(
            refund_request_id=uuid.uuid4(),
            payment_intent_id=payment_intent_id,
            amount=payload.amount,
            currency=payload.currency,
            reason=payload.reason,
            status="REQUESTED",
        )
        saved = await self.repo.save_refund(refund)

        # mark payment intent as refunded (simplified)
        intent.status = PaymentStatus.REFUNDED
        await self.repo.update_intent(intent)

        await self.publisher.publish("payment.refunded", {
            "payment_intent_id": str(payment_intent_id),
            "refund_request_id": str(saved.refund_request_id),
            "amount": float(saved.amount),
            "currency": saved.currency,
        })
        return saved
