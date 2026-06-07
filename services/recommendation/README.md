# Recommendation Service

## Responsibility
- Personalized product ranking
- Cross-sell and upsell suggestions
- Similar item retrieval and user affinity scoring

## APIs
- `GET /recommendations/users/{id}`
- `GET /recommendations/products/{id}`

## Database
- Vector DB for embeddings
- Redis for hot recommendation cache

## Communication
- REST for external consumption
- gRPC for internal low-latency calls
- Consumes user, product, cart, order, and review events
