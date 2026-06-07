from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.review import Review, ReviewSummary
from typing import Optional
import uuid


class ReviewRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_review(self, review: Review) -> Review:
        self.db.add(review)
        await self.db.flush()
        await self.db.refresh(review)
        return review

    async def get_review(self, review_id) -> Optional[Review]:
        q = await self.db.execute(select(Review).filter(Review.review_id == review_id))
        return q.scalars().first()

    async def update_review(self, review: Review) -> Review:
        self.db.add(review)
        await self.db.flush()
        await self.db.refresh(review)
        return review

    async def delete_review(self, review: Review) -> None:
        await self.db.delete(review)
        await self.db.flush()

    async def list_reviews_by_product(self, product_id):
        q = await self.db.execute(select(Review).filter(Review.product_id == product_id, Review.status == 'PUBLISHED'))
        return q.scalars().all()

    async def get_summary(self, product_id) -> Optional[ReviewSummary]:
        q = await self.db.execute(select(ReviewSummary).filter(ReviewSummary.product_id == product_id))
        return q.scalars().first()

    async def upsert_summary(self, product_id, average_rating, review_count):
        summary = await self.get_summary(product_id)
        if summary:
            summary.average_rating = average_rating
            summary.review_count = review_count
            self.db.add(summary)
            await self.db.flush()
            await self.db.refresh(summary)
            return summary
        else:
            s = ReviewSummary(review_summary_id=uuid.uuid4(), product_id=product_id, average_rating=average_rating, review_count=review_count)
            self.db.add(s)
            await self.db.flush()
            await self.db.refresh(s)
            return s

    async def recalc_summary(self, product_id):
        q = await self.db.execute(select(func.count(Review.review_id), func.avg(Review.rating)).filter(Review.product_id == product_id, Review.status == 'PUBLISHED'))
        cnt, avg = q.first()
        if cnt is None:
            cnt = 0
            avg = 0
        return int(cnt), float(avg or 0)
