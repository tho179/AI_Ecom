# Data Pipeline - AI E-Commerce

## 1. Goal

Build a data pipeline for three datasets:

1. Amazon Product Metadata
2. Amazon Reviews
3. RetailRocket

The pipeline supports:
- Data ingestion
- ETL
- Data cleaning
- Feature engineering
- Data lake storage
- Data mapping to PostgreSQL, Neo4j, and Qdrant

## 2. Pipeline Overview

### Source layer
- Amazon Product Metadata: product catalog, category, brand, attributes, images, pricing hints
- Amazon Reviews: review text, rating, helpful votes, timestamps, reviewer metadata
- RetailRocket: user sessions, clicks, add-to-cart, purchases, product interaction signals

### Processing layer
- Ingestion jobs
- Schema normalization
- Cleaning and deduplication
- Feature extraction and enrichment
- Entity resolution
- Embedding generation
- Graph relationship building

### Storage layer
- Data Lake: raw, cleansed, curated zones
- PostgreSQL: normalized business tables
- Neo4j: knowledge graph and relationships
- Qdrant: vector embeddings for semantic retrieval and recommendation

## 3. Data Ingestion

| Source | Input Format | Ingestion Method | Ingestion Output |
|---|---|---|---|
| Amazon Product Metadata | JSON / TSV / CSV | Batch ingestion | Raw product files in data lake |
| Amazon Reviews | JSON / CSV | Batch ingestion | Raw review files in data lake |
| RetailRocket | CSV / event logs | Batch + incremental ingestion | Raw interaction files in data lake |

### Ingestion rules
- Store source files unchanged in the raw zone.
- Add ingestion metadata: source name, load time, batch id, file hash, schema version.
- Reject malformed files into a quarantine area.
- Support idempotent reprocessing by batch id and file hash.

## 4. ETL Architecture

### Extract
- Read source files from raw zone.
- Parse source-specific schemas.
- Validate required columns and formats.

### Transform
- Standardize field names and datatypes.
- Normalize product, review, and event entities.
- Clean missing values and duplicates.
- Enforce canonical identifiers.
- Build derived features for analytics, recommendation, and GraphRAG.

### Load
- Load curated product entities into PostgreSQL.
- Load relationship edges into Neo4j.
- Load feature vectors into Qdrant.
- Keep the data lake as historical source of truth for analytics.

## 5. Cleaning

### Product Metadata Cleaning
- Remove duplicate products by ASIN / product key.
- Normalize category hierarchy.
- Clean brand names and attribute keys.
- Standardize currency and price formats.
- Filter invalid or empty records.

### Review Cleaning
- Remove duplicated review records.
- Strip HTML, URLs, emojis, and noisy tokens where needed.
- Normalize rating scale.
- Detect language.
- Remove spam or extremely low-quality records.

### RetailRocket Cleaning
- Deduplicate session events.
- Normalize user/session/product identifiers.
- Remove impossible timestamps.
- Sort events by time.
- Drop corrupted click or purchase events.

## 6. Feature Engineering

### Product features
- Category path
- Brand embedding
- Attribute tokens
- Price bucket
- Title embedding
- Text embedding from description

### Review features
- Sentiment score
- Helpfulness ratio
- Review length
- Review embedding
- Rating deviation from product average

### User / session features
- Click frequency
- Add-to-cart frequency
- Purchase intent score
- Recency score
- Session embedding

### Graph features
- Product-to-category relation
- Product-to-brand relation
- User-to-product interaction edges
- User-to-review edges
- Product similarity edges

### Vector features
- Product text embedding
- Review text embedding
- User preference embedding
- Session embedding
- Graph-aware embedding for GraphRAG retrieval

## 7. Data Lake Design

Use a three-zone data lake.

| Zone | Purpose | Content |
|---|---|---|
| Raw / Bronze | Immutable source landing | Original Amazon and RetailRocket files |
| Clean / Silver | Standardized and cleaned records | Deduplicated, validated, normalized datasets |
| Curated / Gold | Analytics-ready and ML-ready views | Feature tables, graph export tables, embedding input sets |

### Suggested folder structure
- `lake/raw/amazon-products/`
- `lake/raw/amazon-reviews/`
- `lake/raw/retailrocket/`
- `lake/silver/products/`
- `lake/silver/reviews/`
- `lake/silver/events/`
- `lake/gold/product_features/`
- `lake/gold/review_features/`
- `lake/gold/session_features/`
- `lake/gold/graph_export/`
- `lake/gold/vector_input/`

## 8. Mapping to Target Stores

### PostgreSQL
Use PostgreSQL for normalized operational and analytical-ready tables.

| Target Table | Source | Purpose |
|---|---|---|
| product | Amazon Product Metadata | Product master data |
| brand | Amazon Product Metadata | Brand normalization |
| category | Amazon Product Metadata | Category hierarchy |
| product_attribute | Amazon Product Metadata | Attributes and specs |
| review | Amazon Reviews | Review records |
| user_interaction_event | RetailRocket | Click, cart, purchase events |
| session_fact | RetailRocket | Session-level metrics |

### Neo4j
Use Neo4j for entity relationships and GraphRAG support.

| Node / Edge | Source | Purpose |
|---|---|---|
| Product node | Amazon Product Metadata | Product entity |
| Brand node | Amazon Product Metadata | Brand entity |
| Category node | Amazon Product Metadata | Category hierarchy |
| User node | RetailRocket | Anonymous or resolved user/session identity |
| Review node | Amazon Reviews | Review entity |
| InteractsWith edge | RetailRocket | User interaction graph |
| Reviewed edge | Amazon Reviews | User-to-product review relation |
| BelongsTo edge | Amazon Product Metadata | Product-category hierarchy |
| SimilarTo edge | Derived | Product similarity graph |

### Qdrant
Use Qdrant for embeddings, similarity search, and recommendation retrieval.

| Collection | Source | Vector Purpose |
|---|---|---|
| product_embeddings | Amazon Product Metadata | Semantic product search and related-item retrieval |
| review_embeddings | Amazon Reviews | Review clustering and sentiment-aware search |
| user_embeddings | RetailRocket | User preference modeling |
| session_embeddings | RetailRocket | Session-based recommendation |
| graphrag_embeddings | Combined sources | GraphRAG retrieval and grounded answer support |

## 9. Recommended Processing Stages

1. Ingest raw files into data lake.
2. Validate schema and quarantine bad records.
3. Clean and normalize source data.
4. Resolve identities and canonical product keys.
5. Generate features and embeddings.
6. Export curated views to PostgreSQL, Neo4j, and Qdrant.
7. Publish pipeline completion events for downstream services.

## 10. Operational Concerns

- Use batch partitioning by source date and ingestion batch id.
- Track lineage from raw file to target row or node.
- Keep audit metadata for every ETL run.
- Make jobs idempotent and re-runnable.
- Separate training-ready data from operational sync data.
- Use retry and dead-letter handling for failed loads.

## 11. Output Summary

- Data Ingestion: source files to raw zone
- ETL: cleaning, normalization, feature engineering
- Data Lake: raw, silver, gold zones
- PostgreSQL: business tables and structured facts
- Neo4j: product-user-review interaction graph
- Qdrant: embeddings and semantic retrieval collections
