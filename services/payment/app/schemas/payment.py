from pydantic import BaseModel
from uuid import UUID
from decimal import Decimal
from typing import Optional
from datetime import datetime


class CreatePaymentRequest(BaseModel):
    order_id: UUID
    user_id: UUID
    amount: Decimal
    currency: str
    idempotency_key: str


class PaymentIntentOut(BaseModel):
    payment_intent_id: UUID
    order_id: UUID
    user_id: UUID
    amount: Decimal
    currency: str
    status: str
    idempotency_key: str
    created_at: datetime

    class Config:
        orm_mode = True


class VerifyPaymentRequest(BaseModel):
    provider_transaction_id: str
    provider_name: Optional[str]
    status: str


class RefundRequestIn(BaseModel):
    amount: Decimal
    currency: str
    reason: Optional[str]


class RefundOut(BaseModel):
    refund_request_id: UUID
    payment_intent_id: UUID
    amount: Decimal
    currency: str
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
