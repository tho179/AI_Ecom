from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.shipment import ShipmentCreate, TrackingEventCreate, ShipmentOut, TrackingEventOut
from app.services.shipment_service import ShipmentService
from uuid import UUID

router = APIRouter(prefix="/shipments", tags=["shipments"])


@router.post("/", response_model=ShipmentOut)
async def create_shipment(payload: ShipmentCreate, db: AsyncSession = Depends(get_db)):
    svc = ShipmentService(db)
    try:
        shipment = await svc.create_shipment(payload)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return shipment


@router.post("/{shipment_id}/tracking", response_model=TrackingEventOut)
async def add_tracking(shipment_id: UUID, payload: TrackingEventCreate, db: AsyncSession = Depends(get_db)):
    svc = ShipmentService(db)
    try:
        event = await svc.update_tracking(shipment_id, payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return event


@router.get("/{shipment_id}/status", response_model=ShipmentOut)
async def get_status(shipment_id: UUID, db: AsyncSession = Depends(get_db)):
    svc = ShipmentService(db)
    try:
        shipment, events = await svc.get_shipment_status(shipment_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    # attach events for response
    shipment.tracking_events = events
    return shipment
