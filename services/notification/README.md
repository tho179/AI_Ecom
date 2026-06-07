# Notification Service

## Responsibility
- Email, SMS, push, and in-app notification delivery
- Notification templates and delivery tracking
- Retry and failure handling

## APIs
- `POST /notifications/test`
- `GET /notifications/{userId}`

## Database
- PostgreSQL

## Communication
- REST for admin and testing
- Event-driven consumers for business notifications
- Consumes order, payment, shipping, and promotion events
