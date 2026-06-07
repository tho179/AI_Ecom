Payment Service

Implements payment intents, verification and refunds. Publishes events to RabbitMQ:
- `payment.created`
- `payment.verified`
- `payment.refunded`

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --host 0.0.0.0 --port 8004 --reload
# Payment Service

## Responsibility
- Payment authorization, capture, and refund
- Ledger-friendly transaction handling and idempotency
- Abstraction over external payment providers

## APIs
- `POST /payments/intents`
- `POST /payments/{id}/capture`
- `POST /payments/{id}/refund`

## Database
- PostgreSQL

## Communication
- REST for admin or support operations
- gRPC for internal checkout workflows
- Publishes `PaymentAuthorized`, `PaymentCaptured`, `PaymentFailed`, `PaymentRefunded`
- Uses an Anti-Corruption Layer for PSP integration
