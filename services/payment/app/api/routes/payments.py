from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.payment import CreatePaymentRequest, PaymentIntentOut, VerifyPaymentRequest, RefundRequestIn, RefundOut
from app.services.payment_service import PaymentService
from uuid import UUID

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/", response_model=PaymentIntentOut)
async def create_payment(payload: CreatePaymentRequest, db: AsyncSession = Depends(get_db)):
    svc = PaymentService(db)
    try:
        intent = await svc.create_payment(payload)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return intent


@router.post("/{payment_id}/verify", response_model=PaymentIntentOut)
async def verify_payment(payment_id: UUID, payload: VerifyPaymentRequest, db: AsyncSession = Depends(get_db)):
    svc = PaymentService(db)
    try:
        updated = await svc.verify_payment(payment_id, payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return updated


@router.post("/{payment_id}/refund", response_model=RefundOut)
async def refund(payment_id: UUID, payload: RefundRequestIn, db: AsyncSession = Depends(get_db)):
    svc = PaymentService(db)
    try:
        refund = await svc.refund(payment_id, payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return refund
