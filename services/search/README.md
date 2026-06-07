Search Service

Features:
- Full text search (Postgres full-text)
- Semantic search (Qdrant vector DB)
- Autocomplete (prefix match)

Run:
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8007
# Search Service

## Responsibility
- Full-text and semantic product discovery
- Ranking, filtering, autocomplete, and facets
- Search indexing pipeline

## APIs
- `GET /search?q=...`
- `GET /suggest?q=...`
- `GET /search/facets`

## Database
- OpenSearch or Elasticsearch

## Communication
- REST for search queries
- gRPC for internal reindexing or query helpers
- Consumes product, review, and order events for indexing
