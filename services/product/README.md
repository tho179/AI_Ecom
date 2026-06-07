# Product Service

## Responsibility
- Product catalog, SKU, category, and attribute management
- Pricing snapshot and product availability view
- Source of truth for product master data

## APIs
- `GET /products/{id}`
- `GET /products`
- `GET /categories`
- `GET /products/{id}/related`

## Database
- PostgreSQL
- Optional Redis cache for hot reads

## Communication
- REST for catalog browsing
- gRPC for internal product lookups
- Publishes `ProductCreated`, `ProductUpdated`, `PriceChanged`, `InventoryChanged`
