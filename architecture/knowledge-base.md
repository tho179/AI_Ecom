# Knowledge Base Design for AI Chatbot

## 1. Goal

Build a retrieval-ready knowledge base for the AI Chatbot using product and policy content.

### Source Data
- Product Metadata
- Product Description
- Technical Specification
- FAQ
- Return Policy
- Shipping Policy
- Warranty Policy
- Promotion Policy
- Brand Information

## 2. Knowledge Base Structure

### Folder Structure

| Folder | Purpose | Content |
|---|---|---|
| `kb/raw/` | Immutable source landing | Original JSON, CSV, HTML, PDF, markdown, API dumps |
| `kb/staging/` | Normalized intermediate layer | Parsed text, normalized JSON, OCR output, extracted tables |
| `kb/chunks/` | Chunked knowledge units | Chunk JSON, chunk text, metadata, source pointers |
| `kb/embeddings/` | Vector-ready artifacts | Embedding input files, model version info, vector IDs |
| `kb/index/` | Retrieval index artifacts | Search index manifests, document maps, chunk routing tables |
| `kb/archive/` | Historical versions | Superseded or deprecated knowledge snapshots |
| `kb/quarantine/` | Invalid or broken inputs | Malformed files, failed parsing outputs |

### Recommended Physical Storage

| Storage | Role |
|---|---|
| Object Storage / File Storage | Store raw, staging, chunks, and archives |
| PostgreSQL | Store metadata, versioning, source lineage, and chunk registry |
| Qdrant | Store embeddings and similarity search vectors |
| Neo4j | Store knowledge relationships such as Product-BRAND-FAQ-policy links |

## 3. Metadata Schema

### Document Metadata

| Field | Type | Description |
|---|---|---|
| document_id | UUID | Unique document identifier |
| source_type | String | product_metadata, product_description, technical_specification, faq, return_policy, shipping_policy, warranty_policy, promotion_policy, brand_information |
| source_id | String | Source-side identifier such as SKU, ASIN, FAQ id, policy id |
| title | String | Human-readable document title |
| language | String | Document language |
| locale | String | Market locale, e.g. en-US |
| content_type | String | text, html, json, pdf, csv |
| checksum | String | Content hash for deduplication and change detection |
| version | Int | Document version |
| status | String | active, archived, quarantined |
| created_at | Timestamp | Created timestamp |
| updated_at | Timestamp | Updated timestamp |
| source_system | String | CMS, PIM, FAQ portal, policy repository |
| owner_team | String | Responsible team |
| sensitivity | String | public, internal, restricted |

### Chunk Metadata

| Field | Type | Description |
|---|---|---|
| chunk_id | UUID | Unique chunk identifier |
| document_id | UUID | Parent document |
| chunk_index | Int | Order of chunk in the document |
| chunk_type | String | heading, paragraph, table, bullet, policy_clause, spec_item, faq_pair |
| text | Text | Chunk body |
| token_count | Int | Token size |
| section_path | String | Hierarchical section path |
| language | String | Chunk language |
| checksum | String | Chunk hash for deduplication |
| embedding_model | String | Embedding model name |
| embedding_version | String | Model version |
| vector_id | String | Qdrant point id |
| tags | JSON | Topic, brand, product, policy labels |

### Policy Metadata

| Field | Type | Description |
|---|---|---|
| policy_id | UUID | Policy node identifier |
| policy_type | String | return, shipping, warranty, promotion |
| effective_from | Date | Start date |
| effective_to | Date | End date |
| jurisdiction | String | Market or legal region |
| canonical_text | Text | Approved policy text |
| approval_status | String | draft, approved, retired |

## 4. Chunking Strategy

### Chunking Rules

| Source | Strategy | Target Chunk Size | Overlap | Notes |
|---|---|---|---|---|
| Product Metadata | Field-based chunking | 150-300 tokens | 10-20 tokens | Keep product identity, attributes, and category together |
| Product Description | Semantic paragraph chunking | 200-400 tokens | 30-50 tokens | Preserve narrative and feature context |
| Technical Specification | Section + table-aware chunking | 100-250 tokens | 10-20 tokens | Do not split specification rows across chunks |
| FAQ | Question-answer pair chunking | 80-180 tokens | 0-20 tokens | One FAQ pair should remain atomic whenever possible |
| Return Policy | Clause-based chunking | 120-250 tokens | 10-20 tokens | Preserve legal and policy meaning |
| Shipping Policy | Clause-based chunking | 120-250 tokens | 10-20 tokens | Preserve SLA and exceptions |
| Warranty Policy | Clause-based chunking | 120-250 tokens | 10-20 tokens | Preserve coverage and exclusions |
| Promotion Policy | Rule-based chunking | 100-220 tokens | 10-20 tokens | Preserve discount conditions and validity |
| Brand Information | Section-based chunking | 150-300 tokens | 20-30 tokens | Keep brand story, identity, and trust signals together |

### Chunking Principles
- Keep semantic boundaries intact.
- Prefer atomic chunks for FAQ and policy clauses.
- Attach rich metadata to every chunk.
- Support hierarchical retrieval: document -> section -> chunk.
- Allow parent-child chunk references for GraphRAG and traceability.

## 5. Embedding Strategy

### Embedding Targets

| Content Type | Embedding Purpose | Vector Store |
|---|---|---|
| Product Description | semantic product search, similar item retrieval | Qdrant |
| Technical Specification | technical matching, spec-based retrieval | Qdrant |
| FAQ | direct question answering, intent matching | Qdrant |
| Policies | policy-grounded answers | Qdrant |
| Brand Information | brand-aware personalization and retrieval | Qdrant |
| Product Metadata | structured semantic indexing | Qdrant |

### Embedding Design
- Use one primary embedding model for all chunk types to keep retrieval consistent.
- Store model name, version, and dimension in metadata.
- Generate separate embeddings for title, body, and summary when needed.
- For long documents, create both chunk embeddings and document summary embeddings.
- Use hybrid retrieval: dense vectors + metadata filters.
- For GraphRAG, store linkable evidence chunks with source pointers and policy anchors.

### Recommended Vector Fields
- `chunk_vector`
- `summary_vector`
- `title_vector`
- `policy_vector`

## 6. Update Strategy

### Update Modes

| Mode | Trigger | Behavior |
|---|---|---|
| Full Rebuild | Schema changes, embedding model changes, major content migration | Reprocess all source data from raw zone |
| Incremental Update | Product, FAQ, policy, or brand changes | Reprocess only changed documents and dependent chunks |
| Event-Driven Update | Content publish or product update event | Rebuild affected chunks and embeddings immediately or near-real-time |
| Scheduled Refresh | Nightly or hourly sync | Reconcile stale content and rerun drift checks |

### Change Detection
- Use checksum comparison at document and chunk level.
- Track version and last updated timestamps.
- Maintain dependency graph between source documents and derived chunks.
- Re-embed only when text or model version changes.

### Update Workflow
1. Detect source change.
2. Ingest new or changed document into `kb/raw/`.
3. Normalize and validate document in `kb/staging/`.
4. Re-chunk affected sections.
5. Recompute embeddings.
6. Update PostgreSQL registry and lineage tables.
7. Upsert vectors in Qdrant.
8. Update related graph references in Neo4j if needed.
9. Archive old version.

## 7. Storage Architecture

```mermaid
flowchart LR
    SRC[Source Systems\nPIM / CMS / FAQ / Policy / Brand]
    RAW[(kb/raw)]
    STG[(kb/staging)]
    CHK[(kb/chunks)]
    EMB[(kb/embeddings)]
    IDX[(kb/index)]
    ARC[(kb/archive)]
    QRT[(Qdrant)]
    PG[(PostgreSQL Registry)]
    NEO[(Neo4j Links)]

    SRC --> RAW
    RAW --> STG
    STG --> CHK
    CHK --> EMB
    CHK --> IDX
    RAW --> ARC
    CHK --> ARC

    STG --> PG
    CHK --> PG
    EMB --> QRT
    IDX --> QRT
    CHK --> NEO
    PG --> NEO

    note bottom of QRT
    Holds dense vectors for retrieval
    end note

    note bottom of NEO
    Holds relationships for GraphRAG
    end note
```

## 8. Design for AI Chatbot

The knowledge base should support:
- product Q&A
- policy-aware answers
- comparison questions
- return and shipping explanation
- brand-aware recommendations
- grounded citations

### Retrieval layers
- Exact match on FAQ and policy clauses
- Semantic match on product description and specification chunks
- Graph traversal for product-brand-category-policy context
- Hybrid ranking using metadata filters and embeddings

## 9. Output Summary

| Requirement | Design Result |
|---|---|
| Folder Structure | Raw, staging, chunks, embeddings, index, archive, quarantine |
| Metadata Schema | Document, chunk, and policy metadata |
| Chunking Strategy | Source-aware, semantic, atomic where needed |
| Embedding Strategy | Dense vectors in Qdrant with versioned metadata |
| Update Strategy | Full rebuild, incremental, event-driven, scheduled |
| Storage Architecture | PostgreSQL registry, Qdrant vectors, Neo4j links, object storage files |
