# AI E-Commerce Architecture

## 1. Target Stack

- Frontend: React
- API Gateway: Nginx
- Business services: Spring Boot
- AI services: FastAPI
- Database: PostgreSQL
- Cache and cart/session: Redis
- Event bus: RabbitMQ
- Knowledge graph: Neo4j
- Vector store: Qdrant
- Containerization: Docker and Docker Compose

## 2. Design Principles

- Database per service
- REST for client-facing APIs
- gRPC for internal synchronous calls where latency and contract strictness matter
- RabbitMQ for asynchronous integration and workflow propagation
- Neo4j for relationship-centric knowledge modeling
- Qdrant for embeddings and semantic retrieval
- Anti-Corruption Layer for AI vendors and external logistics/payment providers
- Shared Kernel only for stable reference concepts

## 3. Service Map

| Service | Type | Business Responsibility | Primary Database | Public API | Internal API | Event Role |
|---|---|---|---|---|---|---|
| API Gateway | Edge | Routing, auth forwarding, rate limit, aggregation | None | `POST /auth/login`, `GET /products`, `POST /checkout`, `POST /chat/messages` | Proxy to downstream services | Consumes no domain event |
| User Service | Spring Boot | Accounts, profile, address, preferences | PostgreSQL | `GET /users/{id}`, `PUT /users/{id}`, `POST /users/{id}/addresses` | `GetUser`, `GetUserPreferences` | Publishes `UserRegistered`, `UserUpdated` |
| Product Service | Spring Boot | Catalog, SKU, category, price snapshot | PostgreSQL | `GET /products`, `GET /products/{id}`, `GET /categories` | `GetProductSnapshot`, `ListProducts` | Publishes `ProductCreated`, `ProductUpdated`, `PriceChanged` |
| Cart Service | Spring Boot | Cart lifecycle, item operations, price preview | Redis | `GET /carts/{userId}`, `POST /carts/{userId}/items` | `GetCart`, `ValidateCart`, `ReserveItems` | Publishes `ItemAddedToCart`, `CartCheckedOut` |
| Order Service | Spring Boot | Checkout orchestration, order lifecycle, returns | PostgreSQL | `POST /orders`, `GET /orders/{id}`, `POST /orders/{id}/cancel` | `CreateOrder`, `ConfirmOrder`, `CancelOrder` | Publishes `OrderCreated`, `OrderConfirmed`, `OrderCancelled`, `OrderCompleted` |
| Payment Service | Spring Boot | Payment authorization, capture, refund | PostgreSQL | `POST /payments/intents`, `POST /payments/{id}/capture`, `POST /payments/{id}/refund` | `AuthorizePayment`, `CapturePayment`, `RefundPayment` | Publishes `PaymentAuthorized`, `PaymentCaptured`, `PaymentFailed`, `PaymentRefunded` |
| Shipping Service | Spring Boot | Shipment creation, tracking, carrier abstraction | PostgreSQL | `POST /shipments`, `GET /shipments/{id}`, `GET /shipments/{id}/tracking` | `CreateShipment`, `UpdateTracking`, `GetShipment` | Publishes `ShipmentCreated`, `TrackingUpdated`, `ShipmentDelivered` |
| Review Service | Spring Boot | Ratings, reviews, moderation | PostgreSQL | `POST /reviews`, `GET /products/{id}/reviews`, `POST /reviews/{id}/helpful` | `CreateReview`, `ModerateReview`, `ListReviews` | Publishes `ReviewCreated`, `ReviewModerated` |
| Search Service | Spring Boot | Semantic and full-text search, ranking, facets | PostgreSQL for metadata + Qdrant for vector retrieval | `GET /search?q=...`, `GET /suggest?q=...` | `Search`, `Reindex`, `IndexDocument` | Consumes product/review/order events |
| AI Service | FastAPI | GraphRAG orchestration, chatbot, recommendation inference | Neo4j + Qdrant + Redis | `POST /chat/messages`, `POST /rag/query`, `GET /recommendations/users/{id}` | `RetrieveContext`, `GenerateAnswer`, `RankRecommendations` | Consumes product/review/order/search/user events |
| Notification Service | Spring Boot | Email, SMS, push, in-app notifications | PostgreSQL + Redis | `POST /notifications/test`, `GET /notifications/{userId}` | `SendNotification`, `RetryNotification`, `ScheduleNotification` | Consumes order/payment/shipping/review events |

## 4. Domain Interaction Rules

| From | To | Relationship | Meaning |
|---|---|---|---|
| Product | Search | Open Host Service + Conformist | Search conforms to published catalog language |
| Product | Cart | Customer-Supplier | Cart consumes product snapshot and pricing rules |
| Product | Order | Customer-Supplier | Order consumes product facts for checkout |
| Product | Review | Open Host Service | Review attaches to product identity and taxonomy |
| Product | AI | Customer-Supplier | AI uses product facts for retrieval and grounding |
| User | Cart / Order / Review / AI | Open Host Service + Customer-Supplier | User provides identity, profile, and preferences |
| Cart | Order | Customer-Supplier | Order consumes checkout summary from Cart |
| Order | Payment | Customer-Supplier | Payment responds to order payment needs |
| Order | Shipping | Customer-Supplier | Shipping responds to fulfillment needs |
| Review | Search | Customer-Supplier | Search uses review signals for ranking |
| Review | AI | Customer-Supplier | AI uses review evidence for answer grounding |
| Search | AI | Customer-Supplier | AI uses search results as retrieval input |
| AI | Neo4j / Qdrant / External LLM | Anti-Corruption Layer | Isolates vendor APIs from domain model |

## 5. Database Design

| Service | Database | Usage |
|---|---|---|
| User | PostgreSQL | Users, addresses, preferences |
| Product | PostgreSQL | Product master data, attributes, categories |
| Cart | Redis | Hot cart state, TTL, fast updates |
| Order | PostgreSQL | Order lifecycle, order lines, status history |
| Payment | PostgreSQL | Payment ledger, idempotency, refund history |
| Shipping | PostgreSQL | Shipment state, tracking events |
| Review | PostgreSQL | Reviews, ratings, moderation status |
| Search | PostgreSQL + Qdrant | Search metadata, embeddings, retrieval indexes |
| AI | Neo4j + Qdrant + Redis | Knowledge graph, vectors, session/context cache |
| Notification | PostgreSQL + Redis | Delivery log, retry queue cache |

## 6. Messaging Design with RabbitMQ

### Exchange and routing suggestion

- `product.events`
- `user.events`
- `cart.events`
- `order.events`
- `payment.events`
- `shipping.events`
- `review.events`
- `search.events`
- `ai.events`
- `notification.events`

### Core event flows

- Product -> Search, AI, Notification
- User -> AI, Notification
- Cart -> Order
- Order -> Payment, Shipping, Notification, AI
- Payment -> Order, Notification
- Shipping -> Order, Notification, AI
- Review -> Search, AI
- Search -> AI for retrieval feedback

## 7. API Policy

### REST
- Client to Gateway
- Public CRUD and query endpoints
- Admin and backoffice endpoints

### gRPC
- Internal low-latency calls between services
- Checkout orchestration
- Search to AI retrieval calls
- AI calls to Product, Review, User, Search

### Event-driven
- Search indexing
- Recommendation updates
- GraphRAG ingestion
- Notification fan-out
- Long-running order/payment/shipping workflow

## 8. Architecture Diagram

```mermaid
flowchart LR
    UI[React Frontend] --> NG[Nginx API Gateway]

    NG --> US[User Service\nSpring Boot]
    NG --> PS[Product Service\nSpring Boot]
    NG --> CS[Cart Service\nSpring Boot]
    NG --> OS[Order Service\nSpring Boot]
    NG --> PMS[Payment Service\nSpring Boot]
    NG --> SHS[Shipping Service\nSpring Boot]
    NG --> RS[Review Service\nSpring Boot]
    NG --> SS[Search Service\nSpring Boot]
    NG --> AIS[AI Service\nFastAPI]
    NG --> NS[Notification Service\nSpring Boot]

    US --> PUS[(PostgreSQL)]
    PS --> PPS[(PostgreSQL)]
    CS --> RCS[(Redis)]
    OS --> POS[(PostgreSQL)]
    PMS --> PPY[(PostgreSQL)]
    SHS --> PSH[(PostgreSQL)]
    RS --> PRS[(PostgreSQL)]
    SS --> PSS[(PostgreSQL)]
    SS --> QD[(Qdrant)]
    AIS --> NEO[(Neo4j)]
    AIS --> QD
    AIS --> RAI[(Redis)]
    NS --> PNS[(PostgreSQL)]
    NS --> RNS[(Redis)]

    BUS[(RabbitMQ)]

    US --> BUS
    PS --> BUS
    CS --> BUS
    OS --> BUS
    PMS --> BUS
    SHS --> BUS
    RS --> BUS
    SS --> BUS
    AIS --> BUS
    NS --> BUS

    BUS --> SS
    BUS --> AIS
    BUS --> NS
    BUS --> OS
    BUS --> SHS
```

## 9. Implementation Notes

- Use outbox pattern for reliable RabbitMQ publishing.
- Keep the shared kernel minimal: ProductId, SKU, CategoryId, Currency, Locale, UserId.
- Put LLM calls, embedding generation, and reranking behind an ACL inside AI Service.
- Do not let Search read Product database directly; use events and a local read model.
- Do not share PostgreSQL schemas across services.
- Use saga/orchestration for checkout.

## 10. Next Implementation Step

If you want to turn this architecture into code, scaffold these folders next:

- `frontend/react-app`
- `gateway/nginx`
- `services/user-service`
- `services/product-service`
- `services/cart-service`
- `services/order-service`
- `services/payment-service`
- `services/shipping-service`
- `services/review-service`
- `services/search-service`
- `services/ai-service`
- `services/notification-service`
- `infra/docker-compose.yml`
- `contracts/`
- `shared-kernel/`
