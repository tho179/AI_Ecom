from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from decimal import Decimal
from datetime import datetime


class ParcelCreate(BaseModel):
    weight: Decimal
    length: Decimal
    width: Decimal
    height: Decimal


class ShipmentCreate(BaseModel):
    order_id: UUID
    carrier_id: UUID
    tracking_number: Optional[str]
    parcels: List[ParcelCreate]


class TrackingEventCreate(BaseModel):
    tracking_number: str
    event_code: str
    event_description: Optional[str]


class TrackingEventOut(BaseModel):
    tracking_event_id: UUID
    shipment_id: UUID
    tracking_number: str
    event_code: str
    event_description: Optional[str]
    occurred_at: datetime

    class Config:
        orm_mode = True


class ShipmentOut(BaseModel):
    shipment_id: UUID
    order_id: UUID
    carrier_id: UUID
    status: str
    tracking_number: Optional[str]
    shipped_at: Optional[datetime]
    delivered_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    tracking_events: List[TrackingEventOut]

    class Config:
        orm_mode = True
