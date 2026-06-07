from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.order import OrderCreate, OrderOut
from app.services.order_service import OrderService
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderOut)
async def create_order(payload: OrderCreate, db: AsyncSession = Depends(get_db)):
    svc = OrderService(db)
    try:
        order = await svc.create_order(payload)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return order


@router.post("/{order_id}/cancel", response_model=OrderOut)
async def cancel_order(order_id: UUID, db: AsyncSession = Depends(get_db)):
    svc = OrderService(db)
    try:
        order = await svc.cancel_order(order_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return order


@router.get("/{order_id}", response_model=OrderOut)
async def get_order(order_id: UUID, db: AsyncSession = Depends(get_db)):
    svc = OrderService(db)
    order = await svc.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="not_found")
    return order
