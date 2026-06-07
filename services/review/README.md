Review Service

Endpoints:
- `POST /reviews` - create review
- `PUT /reviews/{review_id}` - update review
- `DELETE /reviews/{review_id}` - delete review
- `GET /reviews/product/{product_id}/rating` - get product rating summary

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8006
# Review Service

## Responsibility
- Product ratings and reviews
- Review moderation and helpful votes
- Review aggregation for product reputation

## APIs
- `POST /reviews`
- `GET /products/{id}/reviews`
- `POST /reviews/{id}/helpful`

## Database
- PostgreSQL
- MongoDB is also acceptable when review text and moderation metadata are highly flexible

## Communication
- REST for customer-facing operations
- gRPC for moderation or internal queries
- Publishes `ReviewCreated` and `ReviewModerated`
