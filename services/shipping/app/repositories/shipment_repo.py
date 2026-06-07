from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.shipment import Shipment, Parcel, TrackingEvent
from typing import Optional


class ShipmentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_shipment(self, shipment: Shipment) -> Shipment:
        self.db.add(shipment)
        await self.db.flush()
        await self.db.refresh(shipment)
        return shipment

    async def get_shipment(self, shipment_id) -> Optional[Shipment]:
        q = await self.db.execute(select(Shipment).filter(Shipment.shipment_id == shipment_id))
        return q.scalars().first()

    async def update_shipment(self, shipment: Shipment) -> Shipment:
        self.db.add(shipment)
        await self.db.flush()
        await self.db.refresh(shipment)
        return shipment

    async def add_tracking_event(self, event: TrackingEvent) -> TrackingEvent:
        self.db.add(event)
        await self.db.flush()
        await self.db.refresh(event)
        return event

    async def list_tracking_events(self, shipment_id):
        q = await self.db.execute(select(TrackingEvent).filter(TrackingEvent.shipment_id == shipment_id))
        return q.scalars().all()
