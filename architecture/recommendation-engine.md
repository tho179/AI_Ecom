# Recommendation Engine Design - AI E-Commerce

## 1. Goal

Design a recommendation engine for ecommerce using:
- RetailRocket
- Amazon Reviews

Models:
- Collaborative Filtering
- Content Based
- Node2Vec
- GraphSAGE
- LightGCN

The system must support:
- Data Pipeline
- Feature Engineering
- Training Pipeline
- Serving Pipeline

## 2. ML Architecture

### Architecture layers

| Layer | Responsibility |
|---|---|
| Data ingestion | Collect and unify RetailRocket and Amazon Reviews data |
| Data processing | Clean, normalize, deduplicate, and prepare training data |
| Feature engineering | Build user, item, session, review, and graph features |
| Offline training | Train candidate models and evaluate ranking quality |
| Model registry | Store trained model versions and metrics |
| Online serving | Generate real-time recommendations for users and sessions |
| Feedback loop | Capture clicks, carts, purchases, and review signals |

## 3. Data Pipeline

### Input datasets

| Dataset | Main Signals | Usage |
|---|---|---|
| RetailRocket | clicks, add-to-cart, purchase, session sequence | collaborative filtering, session-based signals, graph edges |
| Amazon Reviews | ratings, text, helpful votes, review timestamps | content features, sentiment, user preference signals |

### Data flow
1. Ingest raw files from source datasets.
2. Normalize schemas into canonical user-item interaction format.
3. Clean noisy events and reviews.
4. Build offline feature tables.
5. Build graph input for Node2Vec, GraphSAGE, and LightGCN.
6. Generate embeddings and candidate features.
7. Store curated training sets and serving features.

## 4. Feature Engineering

### User features
- user_id
- session_count
- click_count
- add_to_cart_count
- purchase_count
- recency_score
- affinity_by_category
- affinity_by_brand
- average_rating_given
- review_sentiment_profile

### Item features
- item_id / product_id
- category_id
- brand_id
- title embedding
- description embedding
- review sentiment summary
- review count
- average rating
- price bucket
- popularity score

### Interaction features
- user-item interaction type
- interaction timestamp
- dwell time
- position in session
- session context
- conversion label

### Graph features
- user-item edges
- item-item co-view edges
- item-item co-purchase edges
- user-review edges
- item-review edges
- user-category affinity edges
- item-category edges
- item-brand edges

### Sequence features
- last viewed items
- last clicked categories
- session path order
- recency window
- next-item prediction context

## 5. Model Design

### Collaborative Filtering

| Aspect | Design |
|---|---|
| Input | user-item interactions from RetailRocket and Amazon Reviews |
| Output | latent user and item embeddings |
| Use case | baseline personalized ranking |
| Strength | simple, strong baseline, interpretable |
| Limitation | weak on cold-start and content understanding |

### Content Based

| Aspect | Design |
|---|---|
| Input | product title, description, category, brand, review summary |
| Output | item similarity scores |
| Use case | cold-start items and semantic similarity |
| Strength | handles new items better |
| Limitation | weaker on collaborative signals |

### Node2Vec

| Aspect | Design |
|---|---|
| Input | ecommerce interaction graph |
| Output | node embeddings |
| Use case | graph-based similarity and retrieval |
| Strength | captures neighborhood structure |
| Limitation | static graph, no feature awareness |

### GraphSAGE

| Aspect | Design |
|---|---|
| Input | graph + node features |
| Output | inductive embeddings |
| Use case | cold-start and dynamic recommendation |
| Strength | supports unseen nodes |
| Limitation | more complex training and feature design |

### LightGCN

| Aspect | Design |
|---|---|
| Input | user-item bipartite graph |
| Output | refined collaborative embeddings |
| Use case | top-N recommendation ranking |
| Strength | strong graph recommendation baseline |
| Limitation | less expressive on rich node features |

## 6. Training Pipeline

### Training stages

| Stage | Input | Output |
|---|---|---|
| Data assembly | clean interactions and review-derived features | training-ready dataset |
| Feature generation | user/item/graph features | model input tensors or tables |
| Negative sampling | positive interactions | balanced training samples |
| Split | time-based or session-based split | train, validation, test sets |
| Model training | training sets | candidate model checkpoints |
| Evaluation | validation/test sets | ranking metrics |
| Selection | candidate metrics | production model version |
| Registry | selected model | versioned artifact |

### Recommended training strategy
- Train collaborative filtering as the baseline.
- Train content-based model for cold-start and fallback.
- Train Node2Vec for graph similarity embeddings.
- Train GraphSAGE for inductive graph learning.
- Train LightGCN as the main top-N ranking model.
- Use offline evaluation to compare all models.

### Evaluation metrics
- Precision@K
- Recall@K
- NDCG@K
- MAP@K
- HitRate@K
- Coverage
- Novelty
- Diversity

### Model selection policy
- Use LightGCN as the primary ranking model if it wins top-K metrics.
- Use GraphSAGE for cold-start and feature-rich candidates.
- Use Node2Vec for graph augmentation.
- Use content-based fallback for new items and sparse users.
- Use collaborative filtering as a robust baseline and fallback.

## 7. Serving Pipeline

### Serving stages
1. Receive user request or session context.
2. Build user and session feature vector.
3. Retrieve candidate items from collaborative filtering and graph embeddings.
4. Add content-based candidates for cold-start and semantic similarity.
5. Merge candidates and deduplicate.
6. Apply ranking model or scoring ensemble.
7. Re-rank by business rules such as availability, price, brand, and promotion.
8. Return top-N recommendations.

### Serving modes

| Mode | Description |
|---|---|
| Real-time | For logged-in users and active sessions |
| Near real-time | For periodic refresh of session recommendations |
| Batch | For homepage, email, and campaign recommendations |
| Fallback | For sparse users or cold-start items |

### Serving outputs
- personalized product recommendations
- similar items
- complementary items
- session-based next-item predictions
- homepage ranking
- promotion-aware ranking

## 8. Model Serving Architecture

### Online components
- Feature store cache
- Candidate generator
- Ranking service
- Re-ranking and business rule layer
- Recommendation API

### Offline components
- Training jobs
- Feature builder
- Graph builder
- Model registry
- Evaluation and monitoring

## 9. Storage Architecture

| Store | Role |
|---|---|
| Data Lake | raw and curated training data |
| PostgreSQL | normalized user-item interactions, features, and model metadata |
| Neo4j | interaction graph, item graph, user affinity graph |
| Qdrant | item embeddings, user embeddings, graph-aware vectors |
| Model Registry | trained model versions and metrics |

## 10. Product Data Flow by Model

| Model | Main Data Source | Feature Type | Serving Purpose |
|---|---|---|---|
| Collaborative Filtering | RetailRocket, Amazon Reviews | interaction matrix | baseline personalized ranking |
| Content Based | Amazon Reviews, product metadata | text and category features | semantic similarity and cold-start |
| Node2Vec | Neo4j graph | graph embeddings | graph similarity |
| GraphSAGE | Neo4j + node features | inductive graph embeddings | cold-start and graph reasoning |
| LightGCN | user-item graph | collaborative graph embeddings | main ranking model |

## 11. API Design

| Endpoint | Method | Purpose |
|---|---|---|
| `/v1/recommendations/users/{id}` | GET | Get personalized recommendations |
| `/v1/recommendations/sessions/{id}` | GET | Get session-based recommendations |
| `/v1/recommendations/items/{id}/similar` | GET | Get similar items |
| `/v1/recommendations/candidates` | POST | Generate candidate set |
| `/v1/recommendations/rank` | POST | Rank and re-rank candidates |
| `/v1/recommendations/feedback` | POST | Capture click/cart/purchase feedback |

## 12. Output Summary

| Requirement | Design |
|---|---|
| Data Pipeline | RetailRocket + Amazon Reviews ingestion, cleaning, normalization, graph build |
| Feature Engineering | user, item, interaction, sequence, graph, content features |
| Training Pipeline | baseline + graph + content + GNN training and evaluation |
| Serving Pipeline | candidate generation, ranking, business rule re-ranking |
