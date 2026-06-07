# Order Service

## Responsibility
- Create and manage order lifecycle
- Handle order state transitions, cancellation, and returns
- Coordinate checkout orchestration

## APIs
- `POST /orders`
- `GET /orders/{id}`
- `POST /orders/{id}/cancel`
- `POST /orders/{id}/return`

## Database
- PostgreSQL

## Communication
- REST for checkout and order lookup
- gRPC for internal orchestration
- Publishes `OrderCreated`, `OrderConfirmed`, `OrderCancelled`, `OrderCompleted`
