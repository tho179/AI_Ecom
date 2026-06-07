# Qdrant Vector Database Design

## 1. Goal

Design a Qdrant vector database for the AI E-Commerce platform using the embedding model `BAAI/bge-large-en-v1.5`.

The vector database supports:
- semantic product search
- recommendation retrieval
- GraphRAG evidence retrieval
- chatbot grounding
- personalization re-ranking

## 2. Embedding Model

### Model
- `BAAI/bge-large-en-v1.5`

### Recommended configuration

| Property | Value |
|---|---|
| Model name | `BAAI/bge-large-en-v1.5` |
| Vector size | `1024` |
| Distance metric | `Cosine` |
| Normalization | L2 normalization before upsert |
| Chunk level | semantic chunk / FAQ pair / policy clause |
| Retrieval mode | dense vector first, metadata filter second, rerank third |

### Text encoding rules
- Prefix queries with search intent when needed, such as `query:` or task-specific prompt prefixing for BGE.
- Prefix documents with document role when useful, such as `passage:`.
- Use one canonical embedding model across all collections for consistency.
- Store the model version in payload for reproducibility.

## 3. Collection Design

### Recommended collections

| Collection | Purpose | Vector Type | Main Content |
|---|---|---|---|
| `product_chunks` | Product semantic retrieval | Dense | product title, description, attributes, feature summary |
| `product_summary` | Product-level shortcut retrieval | Dense | condensed product summary and high-signal facts |
| `review_chunks` | Review semantic retrieval | Dense | review text, aspect snippets, sentiment-bearing chunks |
| `faq_chunks` | FAQ grounding retrieval | Dense | question-answer pairs |
| `policy_chunks` | Policy-aware chatbot responses | Dense | return, shipping, warranty, promotion clauses |
| `brand_chunks` | Brand-aware retrieval and personalization | Dense | brand story, brand values, trust signals |
| `user_profile_vectors` | Personalization | Dense | preference summary, affinity profile, user intent summary |
| `session_vectors` | Session-based recommendation | Dense | session behavior summary, click/cart sequence embedding |
| `graphrag_evidence` | Evidence chunks for GraphRAG | Dense | grounded passages with traceable source pointers |
| `intent_vectors` | Intent classification and routing | Dense | query intent, search intent, support intent, purchase intent |

### Collection sizing guidance
- `product_chunks`: largest collection
- `review_chunks`: second largest collection
- `graphrag_evidence`: curated subset of high-quality evidence
- `user_profile_vectors` and `session_vectors`: frequently updated, smaller collections

## 4. Payload Design

### Common payload fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Point identifier |
| `collection` | string | Collection name |
| `source_type` | string | product_metadata, product_description, technical_specification, faq, return_policy, shipping_policy, warranty_policy, promotion_policy, brand_information, review, session, user_profile |
| `source_id` | string | Source-side identifier |
| `entity_type` | string | Product, Review, Policy, Brand, User, Session, FAQ |
| `entity_id` | string | Entity identifier |
| `chunk_id` | string | Chunk identifier if the point is chunk-based |
| `document_id` | string | Parent document identifier |
| `title` | string | Human-readable title |
| `text` | string | Indexed text |
| `language` | string | Language code |
| `locale` | string | Locale code |
| `brand_id` | string | Brand reference |
| `category_id` | string | Category reference |
| `product_id` | string | Product reference |
| `review_id` | string | Review reference |
| `policy_type` | string | return, shipping, warranty, promotion |
| `source_system` | string | PIM, CMS, FAQ portal, policy repository, review pipeline, session pipeline |
| `version` | int | Content version |
| `checksum` | string | Content hash |
| `chunk_index` | int | Chunk order |
| `section_path` | string | Hierarchical section path |
| `token_count` | int | Token count |
| `embedding_model` | string | `BAAI/bge-large-en-v1.5` |
| `embedding_version` | string | Model version |
| `created_at` | datetime | Created time |
| `updated_at` | datetime | Updated time |
| `effective_from` | date | Policy or promotion start date |
| `effective_to` | date | Policy or promotion end date |
| `tags` | array[string] | Product, topic, policy, intent tags |
| `quality_score` | float | Data quality or evidence confidence |
| `sentiment_score` | float | Review sentiment when relevant |
| `rating` | float | Review rating when relevant |
| `availability` | string | in_stock, out_of_stock, limited |
| `price` | float | Numeric price when relevant |
| `currency` | string | Currency code |
| `intent_type` | string | query, browse, compare, buy, support |
| `user_segment` | string | New, returning, high_value, etc. |

### Payload design by collection

| Collection | Important Payload Fields |
|---|---|
| `product_chunks` | product_id, category_id, brand_id, price, availability, tags, section_path |
| `product_summary` | product_id, category_id, brand_id, price, rating, review_count, tags |
| `review_chunks` | review_id, product_id, rating, sentiment_score, helpfulness_score, tags |
| `faq_chunks` | source_id, faq_id, product_id, policy_type, tags |
| `policy_chunks` | policy_type, jurisdiction, effective_from, effective_to, tags |
| `brand_chunks` | brand_id, brand_name, trust_score, tags |
| `user_profile_vectors` | user_id, user_segment, category_affinity, price_sensitivity, brand_affinity |
| `session_vectors` | session_id, user_id, device_type, intent_type, category_path, recency |
| `graphrag_evidence` | product_id, review_id, policy_type, source_id, quality_score, citation_ref |
| `intent_vectors` | intent_type, query_text, normalized_query, confidence, tags |

## 5. Metadata Design

### Metadata principles
- Metadata must be queryable by filters.
- Metadata must support lineage and explainability.
- Metadata must store enough context to reconstruct the source document.
- Metadata must be versioned and checksum-based.

### Recommended metadata groups

#### Source lineage
- source_type
- source_id
- source_system
- document_id
- chunk_id
- version
- checksum
- embedding_model
- embedding_version

#### Business context
- product_id
- category_id
- brand_id
- review_id
- policy_type
- locale
- language
- tags
- user_segment
- intent_type

#### Retrieval context
- chunk_index
- section_path
- token_count
- quality_score
- sentiment_score
- rating
- price
- availability

#### Governance
- created_at
- updated_at
- effective_from
- effective_to
- status
- sensitivity

## 6. Hybrid Search

### Target approach
Use dense-vector search with `BAAI/bge-large-en-v1.5` and combine it with metadata filtering and lexical boosting.

### Hybrid search pattern
1. Embed the query with the same model.
2. Search candidate vectors in Qdrant using cosine similarity.
3. Apply metadata filters such as brand, category, policy_type, locale, price range, availability.
4. Boost or re-rank by lexical match in `title`, `tags`, or normalized query fields.
5. Return top-N results with citation metadata.

### Hybrid scoring formula

| Signal | Weight | Notes |
|---|---|---|
| Dense vector similarity | 0.55 | Primary semantic match |
| Metadata filter match | 0.20 | Hard or soft constraint |
| Lexical title/tag match | 0.15 | Boost exact keyword alignment |
| Freshness / recency | 0.05 | Useful for policy and promotion |
| Quality score | 0.05 | Prefer curated evidence |

### Hybrid search use cases
- product discovery
- FAQ answer retrieval
- policy question answering
- brand-aware recommendation
- session-aware re-ranking

## 7. Filtering Strategy

### Filter dimensions

| Filter | Example Values | Purpose |
|---|---|---|
| `entity_type` | Product, Review, Policy, Brand, FAQ | Narrow content class |
| `source_type` | technical_specification, shipping_policy | Content selection |
| `brand_id` | samsung, sony | Brand-specific retrieval |
| `category_id` | smartphones, accessories | Category-specific retrieval |
| `product_id` | p-1001 | Product-specific grounding |
| `policy_type` | return, warranty, shipping, promotion | Policy answers |
| `locale` | en-US, vi-VN | Market-specific retrieval |
| `language` | en, vi | Language routing |
| `availability` | in_stock | Merchandising control |
| `price` | range filter | Budget-aware recommendation |
| `rating` | min rating | Quality filtering |
| `sentiment_score` | positive threshold | Review filtering |
| `intent_type` | buy, compare, support | Intent routing |
| `user_segment` | new, loyal, high_value | Personalization |
| `effective_from/effective_to` | date range | Active policy filtering |

### Filtering rules
- Use hard filters for policy type, locale, language, and availability.
- Use soft filters for brand affinity, category affinity, price, and rating.
- Use time filters for promotion and policy validity.
- Use user-segment filters only in personalization flows.

## 8. API Design

### Qdrant-facing logical API

| API | Method | Purpose |
|---|---|---|
| `/collections/{collection}/points` | POST | Upsert vectors and payload |
| `/collections/{collection}/points/search` | POST | Dense vector similarity search |
| `/collections/{collection}/points/scroll` | POST | Paginated retrieval by filters |
| `/collections/{collection}/points/delete` | POST | Delete vectors by ids or filter |
| `/collections/{collection}` | PUT | Create or update collection |
| `/collections/{collection}` | GET | Describe collection |
| `/collections/{collection}/index` | POST | Build payload indexes |

### AI Service wrapper API

| API | Method | Purpose |
|---|---|---|
| `/v1/vector/upsert` | POST | Ingest vectors into a collection |
| `/v1/vector/search` | POST | Hybrid vector search |
| `/v1/vector/filter-search` | POST | Filter-first retrieval |
| `/v1/vector/delete` | POST | Delete vectors |
| `/v1/vector/rebuild` | POST | Rebuild embeddings for a collection |
| `/v1/vector/stats` | GET | Collection stats and counts |

### Request example

```json
{
  "collection": "product_chunks",
  "query": "best camera phone",
  "top_k": 5,
  "filters": {
    "entity_type": ["Product"],
    "category_id": ["smartphones"],
    "availability": ["in_stock"],
    "price": { "gte": 500, "lte": 1500 }
  },
  "rerank": true,
  "include_payload": true
}
```

### Response example

```json
{
  "query": "best camera phone",
  "collection": "product_chunks",
  "results": [
    {
      "id": "chunk-001",
      "score": 0.93,
      "product_id": "p-1001",
      "title": "Galaxy S25 Ultra",
      "text": "Flagship smartphone with AI camera and titanium frame",
      "payload": {
        "brand_id": "brand-1",
        "category_id": "smartphones",
        "price": 1199.0,
        "currency": "USD"
      }
    }
  ]
}
```

## 9. Storage Architecture

```mermaid
flowchart LR
    SRC[Source Systems\nPIM / CMS / FAQ / Policy / Brand / Reviews / Sessions]
    AI[AI Service\nEmbedding + Retrieval]
    QD[(Qdrant)]
    PG[(Metadata Registry\nPostgreSQL)]
    NEO[(Graph Links\nNeo4j)]

    SRC --> AI
    AI --> QD
    AI --> PG
    AI --> NEO
    PG --> QD
    NEO --> QD

    subgraph Qdrant Collections
      PC[product_chunks]
      PS[product_summary]
      RC[review_chunks]
      FC[faq_chunks]
      POL[policy_chunks]
      BC[brand_chunks]
      UP[user_profile_vectors]
      SC[session_vectors]
      GE[graphrag_evidence]
      IN[intent_vectors]
    end

    QD --> PC
    QD --> PS
    QD --> RC
    QD --> FC
    QD --> POL
    QD --> BC
    QD --> UP
    QD --> SC
    QD --> GE
    QD --> IN
```

## 10. Operational Strategy

- Re-embed when document content, chunking rules, or embedding model version changes.
- Use payload indexes for frequently filtered fields such as brand, category, product, policy_type, and locale.
- Archive old vectors when policy versions or product descriptions are superseded.
- Keep lineage in PostgreSQL and graph links in Neo4j for traceability.
- Use collection-level partitioning by content class, not by raw source file.

## 11. Summary

| Requirement | Design |
|---|---|
| Collection Design | Multi-collection by content type and retrieval purpose |
| Payload Design | Source lineage + business context + retrieval context + governance |
| Metadata Design | Versioned, filterable, explainable metadata |
| Hybrid Search | Dense vector search + payload filters + lexical boosts |
| Filtering Strategy | Hard filters for policy/locale, soft filters for business context |
| Embedding Model | `BAAI/bge-large-en-v1.5` with cosine distance |
