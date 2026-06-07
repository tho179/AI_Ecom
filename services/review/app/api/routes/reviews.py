from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.review import CreateReviewRequest, UpdateReviewRequest, ReviewOut, ReviewSummaryOut
from app.services.review_service import ReviewService
from uuid import UUID

router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.post("/", response_model=ReviewOut)
async def create_review(payload: CreateReviewRequest, db: AsyncSession = Depends(get_db)):
    svc = ReviewService(db)
    try:
        r = await svc.create_review(payload)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return r


@router.put("/{review_id}", response_model=ReviewOut)
async def update_review(review_id: UUID, payload: UpdateReviewRequest, db: AsyncSession = Depends(get_db)):
    svc = ReviewService(db)
    try:
        r = await svc.update_review(review_id, payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return r


@router.delete("/{review_id}")
async def delete_review(review_id: UUID, db: AsyncSession = Depends(get_db)):
    svc = ReviewService(db)
    try:
        await svc.delete_review(review_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="not_found")
    return {"deleted": True}


@router.get("/product/{product_id}/rating", response_model=ReviewSummaryOut)
async def product_rating(product_id: UUID, db: AsyncSession = Depends(get_db)):
    svc = ReviewService(db)
    summary = await svc.get_product_rating(product_id)
    return summary
