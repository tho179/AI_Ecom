Cart Service

Endpoints:
- `POST /cart/add` - add item
- `POST /cart/remove` - remove item
- `POST /cart/update` - update quantity
- `POST /cart/{cart_id}/checkout` - checkout

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8003
# Cart Service

## Responsibility
- Manage shopping cart lifecycle
- Add, update, remove items
- Validate price preview and selected items before checkout

## APIs
- `GET /carts/{userId}`
- `POST /carts/{userId}/items`
- `PATCH /carts/{userId}/items/{itemId}`
- `DELETE /carts/{userId}/items/{itemId}`

## Database
- Redis for fast mutable cart state
- MongoDB is also acceptable if persistence is preferred over TTL-first behavior

## Communication
- REST for client-facing cart operations
- gRPC for internal validation
- Publishes `ItemAddedToCart` and `CartCheckedOut`
