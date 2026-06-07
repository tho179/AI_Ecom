# Hybrid RAG Design for AI E-Commerce

## 1. Goal

Design a Hybrid RAG pipeline for ecommerce chat and answer generation using:
- Qdrant
- BGE Embedding
- Llama 3

The pipeline must support:
- intent detection
- entity extraction
- vector retrieval
- reranking
- context fusion
- prompt building
- response generation

## 2. Retrieval Pipeline

### End-to-end flow

| Step | Input | Output | Purpose |
|---|---|---|---|
| Question | User query | Raw question | Starting point |
| Intent Detection | Raw question | Intent label + confidence | Route to product search, policy QA, recommendation, or support |
| Entity Extraction | Raw question | Entities such as product, brand, category, policy, price range | Improve filtering and retrieval precision |
| Query Embedding | Question + intent + entities | Query vector | Dense semantic retrieval in Qdrant |
| Vector Retrieval | Query vector + filters | Top candidate chunks | Retrieve relevant product, FAQ, policy, review, and brand chunks |
| Chunk Ranking | Candidates + query features | Ranked chunks | Combine semantic score, metadata score, lexical score, freshness, quality |
| Context Fusion | Ranked chunks | Unified context bundle | Merge evidence into a coherent answer context |
| Prompt Building | Context bundle + system rules | Final prompt | Build grounded prompt for Llama 3 |
| Response Generation | Final prompt | Final answer | Produce answer with citations and guardrails |

### Retrieval pipeline design
- Use BGE embeddings for both query and passage vectors.
- Use metadata filters early when intent is clear.
- Use reranking after retrieval for final ordering.
- Preserve chunk provenance for citations.
- Fuse context from multiple source types: product, FAQ, policy, review, brand.

## 3. Chunk Ranking

### Ranking signals

| Signal | Weight | Description |
|---|---|---|
| Dense similarity | 0.55 | Semantic match from BGE vector search |
| Intent alignment | 0.15 | Match between query intent and chunk purpose |
| Entity overlap | 0.10 | Overlap of product, brand, category, policy entities |
| Lexical boost | 0.10 | Exact keyword and title match |
| Freshness | 0.05 | Prefer recent policies and updated product facts |
| Authority score | 0.05 | Prefer FAQ, policy, and canonical product sources |

### Ranking formula

$$
score = 0.55 \cdot sim + 0.15 \cdot intent + 0.10 \cdot entity + 0.10 \cdot lexical + 0.05 \cdot freshness + 0.05 \cdot authority
$$

### Ranking rules
- FAQ and policy chunks override lower-authority chunks when the question is policy-related.
- Product summary chunks are preferred for broad product questions.
- Review chunks are used to explain sentiment and experience, not to override factual product or policy information.
- Entity-rich chunks are preferred when the query contains product names, brands, or category hints.

## 4. Prompt Building

### Prompt structure

| Section | Purpose |
|---|---|
| System instruction | Set behavior, safety, and grounding rules |
| Query interpretation | Include intent and extracted entities |
| Retrieved evidence | Include ranked chunks with source references |
| Answer style | Short, factual, ecommerce-friendly tone |
| Citation rule | Require source citation for policy and product claims |
| Fallback rule | Ask clarification if evidence is insufficient |

### Prompt template

```text
You are an ecommerce assistant.
Answer using only the provided evidence unless you explicitly state a limitation.
If the question concerns product facts, shipping, return, warranty, or promotion policy, cite the relevant source chunks.
If the evidence is insufficient, ask one clarifying question.

User question:
{{question}}

Detected intent:
{{intent}}

Extracted entities:
{{entities}}

Evidence:
{{ranked_chunks}}

Instructions:
- Be concise and accurate.
- Prefer product and policy facts over reviews.
- If multiple products match, compare them clearly.
- Include bullet points when useful.
- Do not hallucinate unavailable facts.
```

### Prompt building rules
- Keep evidence ordered by rank.
- Include chunk text only up to the token budget.
- Preserve citation pointers: `source_id`, `document_id`, `chunk_id`, `section_path`.
- Merge duplicate chunks before prompt construction.
- Use a compact answer schema for structured responses when the query is comparative.

## 5. Response Generation

### LLM
- Model: `Llama 3`
- Role: final answer generation and grounding synthesis

### Response policy
- Generate answers only from provided evidence.
- Provide citations for factual and policy statements.
- If the question is ambiguous, ask a clarifying question.
- If the confidence is low, return a safe fallback response.

### Output shape

| Field | Description |
|---|---|
| `answer` | Final natural-language answer |
| `citations` | List of source references |
| `intent` | Detected intent |
| `entities` | Extracted entities |
| `confidence` | Answer confidence |
| `follow_up_question` | Optional clarification prompt |

## 6. Component Responsibilities

| Component | Responsibility |
|---|---|
| Intent Detector | Classify query intent such as product search, policy, comparison, support, recommendation |
| Entity Extractor | Extract product, brand, category, policy, price range, and attribute entities |
| Query Embedder | Convert query into BGE vector |
| Qdrant Retriever | Retrieve dense candidate chunks |
| Chunk Reranker | Combine semantic, lexical, and metadata signals |
| Context Fusion | Merge and deduplicate evidence into a single context bundle |
| Prompt Builder | Create final prompt for Llama 3 |
| Response Generator | Produce final grounded answer |

## 7. API Design

### Public API

| Endpoint | Method | Request | Response |
|---|---|---|---|
| `/v1/hybrid-rag/query` | POST | question, user_context, filters | answer, citations, confidence |
| `/v1/hybrid-rag/intent` | POST | question | intent, confidence |
| `/v1/hybrid-rag/entities` | POST | question | extracted entities |
| `/v1/hybrid-rag/retrieve` | POST | question, intent, entities, filters | candidate chunks |
| `/v1/hybrid-rag/rerank` | POST | question, candidates | ranked chunks |
| `/v1/hybrid-rag/prompt` | POST | question, ranked chunks | final prompt |
| `/v1/hybrid-rag/health` | GET | - | service status |

### Request example

```json
{
  "question": "What is the return policy for Samsung phones?",
  "user_context": {
    "locale": "en-US",
    "user_segment": "returning"
  },
  "filters": {
    "brand_id": ["samsung"],
    "policy_type": ["return"],
    "language": ["en"]
  }
}
```

### Response example

```json
{
  "intent": "policy_qa",
  "confidence": 0.96,
  "entities": [
    { "type": "brand", "value": "Samsung" },
    { "type": "policy_type", "value": "return" }
  ],
  "answer": "Samsung phones can be returned within 14 days if they are unused and in original packaging.",
  "citations": [
    { "source_id": "return-policy-001", "chunk_id": "chunk-12" }
  ],
  "follow_up_question": null
}
```

## 8. Storage Architecture

```mermaid
flowchart LR
    Q[Question]
    ID[Intent Detection]
    EX[Entity Extraction]
    EM[Query Embedding\nBGE]
    QT[(Qdrant)]
    RK[Chunk Ranking]
    CF[Context Fusion]
    PB[Prompt Builder]
    LL[Llama 3]
    AN[Answer]

    Q --> ID --> EX --> EM --> QT --> RK --> CF --> PB --> LL --> AN
```

## 9. Design Notes

- Use Qdrant as the dense retrieval layer.
- Keep policy and FAQ sources higher priority than review content.
- Use BGE for both document and query embeddings.
- Use Llama 3 only after context fusion to reduce hallucination.
- Persist citations and traceability metadata for every answer.
- Cache repeated queries and common policy answers.

## 10. Summary

| Requirement | Design |
|---|---|
| Retrieval Pipeline | Question -> intent -> entities -> retrieval -> rerank -> fusion -> prompt -> LLM |
| Chunk Ranking | Weighted score combining similarity, intent, entity, lexical, freshness, authority |
| Prompt Building | Grounded prompt with evidence and citation rules |
| Response Generation | Llama 3 answer generation with confidence and citations |
| Stack | Qdrant + BGE + Llama 3 |
