# AI Service

## Responsibility
- GraphRAG orchestration
- Chatbot conversation management
- Recommendation inference and ranking
- Knowledge-graph grounded retrieval

## Stack
- FastAPI
- Neo4j
- Qdrant
- Redis

## Public APIs
- `POST /chat/messages`
- `POST /rag/query`
- `GET /recommendations/users/{id}`
- `GET /recommendations/products/{id}`

## Internal APIs
- `RetrieveContext`
- `GenerateAnswer`
- `RankRecommendations`
- `BuildEvidenceSet`

## Event Role
- Consumes product, user, review, order, and search events
- Publishes AI interaction and recommendation telemetry

## Notes
- Use an Anti-Corruption Layer for external LLM providers.
- Keep retrieval, prompting, and vendor integrations isolated from domain services.
