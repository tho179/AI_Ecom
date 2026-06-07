from app.repositories.review_repo import ReviewRepository
from app.models.review import Review, ReviewSummary, ReviewStatus
from app.schemas.review import CreateReviewRequest, UpdateReviewRequest
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from datetime import datetime


class ReviewService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ReviewRepository(db)

    async def create_review(self, payload: CreateReviewRequest):
        review = Review(
            review_id=uuid.uuid4(),
            product_id=payload.product_id,
            user_id=payload.user_id,
            rating=payload.rating,
            title=payload.title,
            body=payload.body,
            status=ReviewStatus.PUBLISHED,
        )
        created = await self.repo.create_review(review)
        # recalc summary
        cnt, avg = await self.repo.recalc_summary(payload.product_id)
        await self.repo.upsert_summary(payload.product_id, avg, cnt)
        return created

    async def update_review(self, review_id, payload: UpdateReviewRequest):
        review = await self.repo.get_review(review_id)
        if not review:
            raise ValueError("not_found")
        if payload.rating is not None:
            review.rating = payload.rating
        if payload.title is not None:
            review.title = payload.title
        if payload.body is not None:
            review.body = payload.body
        review.updated_at = datetime.utcnow()
        updated = await self.repo.update_review(review)
        # recalc summary
        cnt, avg = await self.repo.recalc_summary(updated.product_id)
        await self.repo.upsert_summary(updated.product_id, avg, cnt)
        return updated

    async def delete_review(self, review_id):
        review = await self.repo.get_review(review_id)
        if not review:
            raise ValueError("not_found")
        product_id = review.product_id
        await self.repo.delete_review(review)
        cnt, avg = await self.repo.recalc_summary(product_id)
        await self.repo.upsert_summary(product_id, avg, cnt)
        return True

    async def get_product_rating(self, product_id):
        summary = await self.repo.get_summary(product_id)
        if not summary:
            cnt, avg = await self.repo.recalc_summary(product_id)
            summary = await self.repo.upsert_summary(product_id, avg, cnt)
        return summary
