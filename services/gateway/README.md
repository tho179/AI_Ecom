# Gateway Service

## Responsibility
- Single entry point for external clients
- Authentication and authorization enforcement
- Routing, request aggregation, throttling, and observability

## APIs
- `POST /auth/login`
- `POST /auth/register`
- `GET /me`
- `GET /products`
- `GET /search?q=...`
- `POST /cart/items`
- `POST /checkout`
- `POST /chat/messages`

## Database
- No domain database
- Optional cache for sessions, tokens, or rate limit state

## Communication
- REST from clients
- gRPC or REST to internal services
- Consumes and forwards events indirectly through backend services
