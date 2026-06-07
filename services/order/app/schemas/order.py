from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from decimal import Decimal
from datetime import datetime


class OrderItemCreate(BaseModel):
    product_id: UUID
    variant_id: Optional[UUID]
    quantity: int
    unit_price_amount: Decimal
    unit_price_currency: str


class OrderCreate(BaseModel):
    user_id: UUID
    cart_id: Optional[UUID]
    items: List[OrderItemCreate]
    tax_amount: Decimal
    shipping_amount: Decimal


class OrderItemOut(BaseModel):
    order_line_id: UUID
    product_id: UUID
    variant_id: Optional[UUID]
    quantity: int
    unit_price_amount: Decimal
    unit_price_currency: str
    line_total_amount: Decimal

    class Config:
        orm_mode = True


class OrderOut(BaseModel):
    order_id: UUID
    order_number: str
    user_id: UUID
    status: str
    subtotal_amount: Decimal
    tax_amount: Decimal
    shipping_amount: Decimal
    total_amount: Decimal
    placed_at: Optional[datetime]
    created_at: datetime
    lines: List[OrderItemOut]

    class Config:
        orm_mode = True


class InvoiceOut(BaseModel):
    invoice_id: UUID
    order_id: UUID
    amount: Decimal
    currency: str
    issued_at: datetime

    class Config:
        orm_mode = True


# Domain events
class OrderCreatedEvent(BaseModel):
    order_id: UUID
    order_number: str
    user_id: UUID
    total_amount: Decimal


class OrderCancelledEvent(BaseModel):
    order_id: UUID
    order_number: str
    user_id: UUID
    reason: Optional[str]
