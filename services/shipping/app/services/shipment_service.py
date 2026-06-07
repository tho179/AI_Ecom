import uuid
from datetime import datetime
from app.repositories.shipment_repo import ShipmentRepository
from app.models.shipment import Shipment, Parcel, TrackingEvent, ShipmentStatus
from app.schemas.shipment import ShipmentCreate, ParcelCreate, TrackingEventCreate
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional


class ShipmentService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ShipmentRepository(db)

    async def create_shipment(self, payload: ShipmentCreate):
        shipment = Shipment(
            shipment_id=uuid.uuid4(),
            order_id=payload.order_id,
            carrier_id=payload.carrier_id,
            status=ShipmentStatus.PENDING,
            tracking_number=payload.tracking_number,
            shipped_at=None,
        )

        for p in payload.parcels:
            parcel = Parcel(
                parcel_id=uuid.uuid4(),
                shipment_id=shipment.shipment_id,
                weight=p.weight,
                length=p.length,
                width=p.width,
                height=p.height,
            )
            shipment.parcels.append(parcel)

        created = await self.repo.create_shipment(shipment)
        return created

    async def update_tracking(self, shipment_id, payload: TrackingEventCreate):
        shipment = await self.repo.get_shipment(shipment_id)
        if not shipment:
            raise ValueError("not_found")

        event = TrackingEvent(
            tracking_event_id=uuid.uuid4(),
            shipment_id=shipment.shipment_id,
            tracking_number=payload.tracking_number,
            event_code=payload.event_code,
            event_description=payload.event_description,
        )
        saved = await self.repo.add_tracking_event(event)

        # update shipment status based on event_code simple mapping
        code = payload.event_code.upper()
        if code in ("DELIVERED", "DELIVERED_TO_RECIPIENT"):
            shipment.status = ShipmentStatus.DELIVERED
            shipment.delivered_at = datetime.utcnow()
        elif code in ("IN_TRANSIT", "OUT_FOR_DELIVERY", "IN_TRANSIT_SCAN"):
            shipment.status = ShipmentStatus.IN_TRANSIT
            if not shipment.shipped_at:
                shipment.shipped_at = datetime.utcnow()
        elif code in ("FAILED", "RETURNED"):
            shipment.status = ShipmentStatus.FAILED

        await self.repo.update_shipment(shipment)
        return saved

    async def get_shipment_status(self, shipment_id):
        shipment = await self.repo.get_shipment(shipment_id)
        if not shipment:
            raise ValueError("not_found")
        events = await self.repo.list_tracking_events(shipment_id)
        return shipment, events
