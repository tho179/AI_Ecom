# GraphRAG Design for AI E-Commerce

## 1. Goal

Design a GraphRAG pipeline for ecommerce question answering using:
- Neo4j for graph retrieval and graph expansion
- Qdrant for dense semantic retrieval
- Llama 3 for final response generation

Pipeline:
Question -> Intent Detection -> Neo4j Retrieval -> Qdrant Retrieval -> Context Fusion -> LLM

## 2. Graph Retrieval

### Purpose
Use Neo4j to retrieve structured and relational evidence before or alongside vector retrieval.

### Graph retrieval targets
- Product -> Category -> Brand chains
- Product -> Review -> ReviewAspect chains
- Product -> Promotion -> Campaign chains
- Order -> Shipment -> Warehouse chains
- FAQ -> Answer -> Policy chains
- User -> Intent -> SearchKeyword -> Product chains

### Retrieval steps
1. Detect question intent.
2. Link entities from the question to graph nodes.
3. Retrieve first-hop and multi-hop graph neighborhoods.
4. Score graph paths by relevance and authority.
5. Convert graph subpaths into evidence items.

### Graph evidence types
- facts
- relationships
- policy constraints
- review-based summaries
- brand trust signals
- product similarity paths

## 3. Entity Linking

### Entity linking inputs
- question text
- detected intent
- extracted entities
- synonyms and aliases
- catalog vocabulary
- product/brand/category canonical ids

### Linking rules
- Use exact match first on product, brand, category, policy terms.
- Use synonym and alias matching second.
- Use graph neighborhood expansion third.
- Use confidence thresholds to avoid false positives.

### Example entity mappings
| Mention | Linked Node Type | Example |
|---|---|---|
| "Samsung" | Brand | brand node with canonical brandId |
| "return policy" | FAQ / Policy | policy or FAQ node |
| "wireless charger" | Product / SearchKeyword | product node and keyword node |
| "battery life" | Feature / ReviewAspect | feature or aspect node |

## 4. Graph Expansion

### Expansion strategy
Graph expansion enriches the initial entity match with related nodes.

### Expansion modes

| Mode | Hop Count | Purpose |
|---|---|---|
| 1-hop expansion | 1 | Immediate neighbors such as category, brand, review, policy |
| 2-hop expansion | 2 | Product -> Category -> Brand or Product -> Review -> Aspect |
| Path-based expansion | variable | Traverse meaningful semantic paths |
| Constraint-based expansion | variable | Expand only through allowed edge types |

### Preferred path patterns
- Product -> Category -> Brand
- Product -> Review -> ReviewAspect
- Product -> Promotion -> Campaign
- Product -> Feature -> Technology
- User -> Intent -> SearchKeyword -> Product
- FAQ -> Answer -> Policy

### Expansion guardrails
- Avoid infinite expansion loops.
- Prefer high-authority nodes such as FAQ, Policy, Product, Brand.
- Limit traversal by hop count and edge confidence.
- Prune low-signal paths early.

## 5. Qdrant Retrieval

Qdrant complements graph retrieval by providing dense semantic evidence.

### Qdrant collections used
- `product_chunks`
- `product_summary`
- `review_chunks`
- `faq_chunks`
- `policy_chunks`
- `brand_chunks`
- `graphrag_evidence`

### Retrieval roles
- Semantic matching for product questions
- Policy clause retrieval
- Review evidence retrieval
- Brand grounding retrieval
- Fallback evidence when graph is sparse

## 6. Ranking Strategy

### Ranking signals

| Signal | Weight | Description |
|---|---|---|
| Neo4j path relevance | 0.35 | Graph path quality and authority |
| Qdrant semantic similarity | 0.30 | Dense vector similarity |
| Entity overlap | 0.15 | Mention-node matching strength |
| Node authority | 0.10 | FAQ, policy, canonical product sources |
| Freshness | 0.05 | Recent content or policy update |
| Coverage | 0.05 | Evidence completeness |

### Combined ranking formula

$$
score = 0.35 \cdot graph + 0.30 \cdot vector + 0.15 \cdot entity + 0.10 \cdot authority + 0.05 \cdot freshness + 0.05 \cdot coverage
$$

### Ranking behavior
- If the question is factual or policy-related, prefer graph paths from canonical sources.
- If the question is broad or exploratory, prefer vector retrieval with graph-backed context.
- If graph and vector disagree, keep both and let context fusion decide.

## 7. Context Fusion

### Fusion inputs
- Ranked graph paths
- Ranked Qdrant chunks
- Intent label
- Extracted entities
- User locale and segment
- Policy constraints

### Fusion strategy
- Deduplicate semantically overlapping evidence.
- Group evidence by source type: product, policy, review, brand, FAQ.
- Order evidence by authority and rank.
- Keep citations and graph path references.
- Generate a compact context bundle for the LLM.

### Fusion output
- unified evidence block
- citation map
- path trace map
- answer constraints

## 8. Response Generation

### LLM
- Model: `Llama 3`
- Role: generate grounded ecommerce answers

### Response policy
- Use only fused context.
- Cite graph-derived facts and vector-derived facts.
- Ask a clarifying question if evidence is insufficient.
- Prefer policy and product facts over reviews when answering operational questions.

## 9. Component Responsibilities

| Component | Responsibility |
|---|---|
| Intent Detector | Classify query type |
| Entity Linker | Map mentions to graph nodes |
| Neo4j Retriever | Retrieve graph neighborhoods and paths |
| Qdrant Retriever | Retrieve dense semantic chunks |
| Ranking Engine | Score graph and vector candidates |
| Context Fusion | Merge evidence from both retrieval layers |
| Prompt Builder | Build Llama 3 prompt with citations |
| Response Generator | Produce final grounded answer |

## 10. API Design

| Endpoint | Method | Purpose |
|---|---|---|
| `/v1/graphrag/query` | POST | End-to-end GraphRAG answer generation |
| `/v1/graphrag/link-entities` | POST | Entity linking only |
| `/v1/graphrag/graph-retrieve` | POST | Neo4j retrieval and path expansion |
| `/v1/graphrag/vector-retrieve` | POST | Qdrant retrieval |
| `/v1/graphrag/fuse` | POST | Context fusion |
| `/v1/graphrag/health` | GET | Service health check |

## 11. Output Summary

| Requirement | Design |
|---|---|
| Graph Retrieval | Neo4j multi-hop path retrieval |
| Entity Linking | Mention-to-node resolution with aliases and confidence |
| Graph Expansion | 1-hop, 2-hop, path-based expansion |
| Ranking Strategy | Hybrid graph + vector scoring |
| Context Fusion | Deduplicate and merge graph and vector evidence |
