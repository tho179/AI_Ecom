from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from decimal import Decimal
from datetime import datetime


class CartItemCreate(BaseModel):
    product_id: UUID
    variant_id: Optional[UUID]
    quantity: int
    unit_price_amount: Decimal
    unit_price_currency: str


class AddToCartRequest(BaseModel):
    user_id: UUID
    item: CartItemCreate


class UpdateCartItemRequest(BaseModel):
    user_id: UUID
    cart_item_id: UUID
    quantity: int


class RemoveFromCartRequest(BaseModel):
    user_id: UUID
    cart_item_id: UUID


class CartItemOut(BaseModel):
    cart_item_id: UUID
    product_id: UUID
    variant_id: Optional[UUID]
    quantity: int
    unit_price_amount: Decimal
    unit_price_currency: str

    class Config:
        orm_mode = True


class CartOut(BaseModel):
    cart_id: UUID
    user_id: UUID
    status: str
    currency: str
    created_at: datetime
    updated_at: datetime
    items: List[CartItemOut]

    class Config:
        orm_mode = True
