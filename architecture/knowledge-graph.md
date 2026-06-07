# Knowledge Graph Design - AI E-Commerce

## 1. Goals

The knowledge graph is designed to support:

- Recommendation
- GraphRAG
- Personalization

It models products, users, sellers, content, interactions, and semantic signals as a connected graph for retrieval and reasoning.

## 2. Graph Schema Overview

### Core Node Types

| Node Type | Purpose |
|---|---|
| User | Shopper identity and behavior anchor |
| Product | Sellable item |
| Category | Product taxonomy |
| Brand | Product brand |
| Seller | Merchant or marketplace seller |
| Feature | Product feature or selling point |
| Technology | Technology or material associated with a product |
| Review | User feedback and sentiment source |
| Promotion | Discount / campaign object |
| Shipment | Fulfillment tracking object |
| Intent | User intent for search, recommendation, or purchase |
| SearchKeyword | Search term or keyword concept |
| Order | Order transaction anchor |
| Cart | Shopping cart state |
| Session | User browsing session |
| Device | Device fingerprint or class |
| Location | Geographic context |
| PricePoint | Historical or contextual price snapshot |
| Inventory | Stock snapshot |
| Warehouse | Inventory storage location |
| Collection | Curated product collection |
| Attribute | Canonical product attribute |
| Specification | Structured product specification |
| ImageAsset | Product image |
| VideoAsset | Product video |
| SubscriptionTier | Loyalty or membership tier |
| LoyaltyProgram | Loyalty program |
| Campaign | Marketing campaign |
| QueryLog | Search query log |
| Embedding | Vector representation |
| Recommendation | Recommendation result object |

### Additional Node Types for GraphRAG and Semantics

| Node Type | Purpose |
|---|---|
| ContentTopic | Semantic topic extracted from product/review text |
| EntityMention | Mention extracted from text |
| FAQ | Frequent question node |
| Answer | Grounded answer node |
| ReviewAspect | Aspect mined from reviews such as quality, delivery, price |
| IntentSignal | Derived intent strength |
| BrowseEvent | Browsing interaction |
| ClickEvent | Click interaction |
| AddToCartEvent | Add-to-cart interaction |
| PurchaseEvent | Purchase interaction |

## 3. Node Type Count

Total node types defined: 40

## 4. Relationship Types

| Relationship Type | From | To | Meaning |
|---|---|---|---|
| PURCHASED | User | Product | User bought a product |
| VIEWED | User | Product | User viewed a product |
| CLICKED | User | Product | User clicked a product |
| ADDED_TO_CART | User | Product | User added a product to cart |
| REVIEWED | User | Review | User wrote a review |
| AUTHORED | User | Review | Same as reviewed, authored review |
| OWNS | User | Cart | User owns a cart |
| PLACED | User | Order | User placed an order |
| SEARCHED | User | SearchKeyword | User searched a keyword |
| HAS_SESSION | User | Session | User session participation |
| USES_DEVICE | Session | Device | Session uses a device |
| LOCATED_IN | User | Location | User location context |
| SHIPS_TO | Order | Shipment | Order ships through shipment |
| FULFILLED_BY | Shipment | Warehouse | Shipment fulfilled by warehouse |
| STORED_IN | Inventory | Warehouse | Inventory stored in warehouse |
| CONTAINS | Cart | Product | Cart contains product |
| ORDER_LINE_OF | Order | Product | Order line references product |
| BELONGS_TO_CATEGORY | Product | Category | Product belongs to category |
| BELONGS_TO_BRAND | Product | Brand | Product belongs to brand |
| SOLD_BY | Product | Seller | Product sold by seller |
| LISTED_BY | Seller | Product | Seller lists product |
| HAS_FEATURE | Product | Feature | Product has feature |
| USES_TECHNOLOGY | Product | Technology | Product uses a technology/material |
| HAS_ATTRIBUTE | Product | Attribute | Product has attribute |
| HAS_SPECIFICATION | Product | Specification | Product has specification |
| HAS_IMAGE | Product | ImageAsset | Product has image |
| HAS_VIDEO | Product | VideoAsset | Product has video |
| PRICED_AT | Product | PricePoint | Product priced at a point in time |
| HAS_INVENTORY | Product | Inventory | Product has inventory snapshot |
| PROMOTED_BY | Product | Promotion | Product promoted by campaign |
| PARTICIPATES_IN | Product | Campaign | Product participates in campaign |
| HAS_EMBEDDING | Product | Embedding | Product has vector representation |
| REVIEW_HAS_ASPECT | Review | ReviewAspect | Review discusses aspect |
| REVIEW_ABOUT | Review | Product | Review is about product |
| REVIEW_OF_CATEGORY | Review | Category | Review touches category semantics |
| REVIEW_OF_BRAND | Review | Brand | Review touches brand semantics |
| CONTAINS_TOPIC | Review | ContentTopic | Review contains topic |
| MENTIONS_ENTITY | Review | EntityMention | Review mentions entity |
| TRIGGERS_INTENT | SearchKeyword | Intent | Keyword triggers intent |
| MAPS_TO_PRODUCT | SearchKeyword | Product | Keyword maps to product |
| MAPS_TO_CATEGORY | SearchKeyword | Category | Keyword maps to category |
| MAPS_TO_BRAND | SearchKeyword | Brand | Keyword maps to brand |
| SIMILAR_TO | Product | Product | Product similarity |
| RELATED_TO | Product | Product | Related item relationship |
| CO_PURCHASED_WITH | Product | Product | Frequently bought together |
| VIEWED_WITH | Product | Product | Co-viewed relationship |
| RECOMMENDS | Recommendation | Product | Recommendation points to product |
| RECOMMENDED_FOR | Recommendation | User | Recommendation for user |
| GENERATED_FROM | Recommendation | QueryLog | Recommendation generated from query |
| BASED_ON_SESSION | Recommendation | Session | Recommendation based on session |
| BASED_ON_INTENT | Recommendation | Intent | Recommendation based on intent |
| DERIVED_FROM | Embedding | Product | Vector derived from product |
| DERIVED_FROM_REVIEW | Embedding | Review | Vector derived from review |
| DERIVED_FROM_USER | Embedding | User | Vector derived from user profile/behavior |
| DERIVED_FROM_SESSION | Embedding | Session | Vector derived from session |
| EXPRESSED_IN | Intent | SearchKeyword | Intent expressed as keyword |
| OCCURRED_IN | BrowseEvent | Session | Browse event occurs in session |
| CLICKS | BrowseEvent | Product | Browse event clicks product |
| ADDS | AddToCartEvent | Product | Event adds product |
| PURCHASES | PurchaseEvent | Product | Event purchases product |
| LEADS_TO | SearchKeyword | QueryLog | Search keyword leads to query log |
| SUPPORTS_ANSWER | ContentTopic | Answer | Topic supports grounded answer |
| ANSWERS | FAQ | Answer | FAQ mapped to answer |
| GENERATED_BY | Answer | QueryLog | Answer generated from query |
| GROUNDED_IN | Answer | Product | Answer grounded in product |
| GROUNDED_IN_REVIEW | Answer | Review | Answer grounded in review |
| GROUNDED_IN_TOPIC | Answer | ContentTopic | Answer grounded in topic |

Total relationship types defined: 60

## 5. Property Design

### User
- `userId: UUID`
- `externalId: String`
- `fullName: String`
- `email: String`
- `gender: String`
- `ageBand: String`
- `language: String`
- `country: String`
- `createdAt: datetime`
- `lastActiveAt: datetime`

### Product
- `productId: UUID`
- `asin: String`
- `sku: String`
- `title: String`
- `description: String`
- `price: Float`
- `currency: String`
- `ratingAvg: Float`
- `reviewCount: Int`
- `status: String`

### Category
- `categoryId: UUID`
- `name: String`
- `slug: String`
- `path: String`
- `level: Int`

### Brand
- `brandId: UUID`
- `name: String`
- `countryOfOrigin: String`
- `foundedYear: Int`

### Seller
- `sellerId: UUID`
- `name: String`
- `sellerType: String`
- `ratingScore: Float`
- `active: Boolean`

### Feature
- `featureId: UUID`
- `name: String`
- `featureType: String`
- `value: String`

### Technology
- `technologyId: UUID`
- `name: String`
- `category: String`
- `description: String`

### Review
- `reviewId: UUID`
- `rating: Int`
- `title: String`
- `body: String`
- `sentimentScore: Float`
- `helpfulnessScore: Float`
- `createdAt: datetime`

### Promotion
- `promotionId: UUID`
- `campaignCode: String`
- `discountType: String`
- `discountValue: Float`
- `startAt: datetime`
- `endAt: datetime`

### Shipment
- `shipmentId: UUID`
- `trackingNumber: String`
- `carrier: String`
- `status: String`
- `estimatedDeliveryDate: date`

### Intent
- `intentId: UUID`
- `intentType: String`
- `confidence: Float`
- `source: String`
- `createdAt: datetime`

### SearchKeyword
- `keywordId: UUID`
- `text: String`
- `normalizedText: String`
- `frequency: Int`
- `trendScore: Float`

### Order
- `orderId: UUID`
- `orderNumber: String`
- `orderStatus: String`
- `totalAmount: Float`
- `currency: String`
- `orderedAt: datetime`

### Cart
- `cartId: UUID`
- `status: String`
- `currency: String`
- `updatedAt: datetime`

### Session
- `sessionId: UUID`
- `startedAt: datetime`
- `endedAt: datetime`
- `channel: String`
- `deviceType: String`

### Device
- `deviceId: UUID`
- `deviceType: String`
- `browser: String`
- `os: String`

### Location
- `locationId: UUID`
- `country: String`
- `state: String`
- `city: String`
- `geoHash: String`

### PricePoint
- `pricePointId: UUID`
- `amount: Float`
- `currency: String`
- `capturedAt: datetime`

### Inventory
- `inventoryId: UUID`
- `availableQty: Int`
- `reservedQty: Int`
- `warehouseCode: String`

### Warehouse
- `warehouseId: UUID`
- `name: String`
- `country: String`
- `city: String`

### Collection
- `collectionId: UUID`
- `name: String`
- `type: String`
- `createdAt: datetime`

### Attribute
- `attributeId: UUID`
- `key: String`
- `value: String`
- `valueType: String`

### Specification
- `specificationId: UUID`
- `specKey: String`
- `specValue: String`
- `unit: String`

### ImageAsset
- `imageId: UUID`
- `url: String`
- `altText: String`
- `width: Int`
- `height: Int`

### VideoAsset
- `videoId: UUID`
- `url: String`
- `durationSec: Int`
- `provider: String`

### SubscriptionTier
- `tierId: UUID`
- `name: String`
- `benefits: String`
- `level: Int`

### LoyaltyProgram
- `programId: UUID`
- `name: String`
- `status: String`
- `pointsPerCurrencyUnit: Float`

### Campaign
- `campaignId: UUID`
- `name: String`
- `objective: String`
- `status: String`

### QueryLog
- `queryLogId: UUID`
- `queryText: String`
- `normalizedQuery: String`
- `clickedCount: Int`
- `createdAt: datetime`

### Embedding
- `embeddingId: UUID`
- `vectorId: String`
- `modelName: String`
- `dimensions: Int`
- `createdAt: datetime`

### Recommendation
- `recommendationId: UUID`
- `score: Float`
- `rank: Int`
- `reason: String`
- `generatedAt: datetime`

### ContentTopic
- `topicId: UUID`
- `name: String`
- `confidence: Float`

### EntityMention
- `mentionId: UUID`
- `entityType: String`
- `mentionText: String`
- `confidence: Float`

### FAQ
- `faqId: UUID`
- `question: String`
- `answerText: String`

### Answer
- `answerId: UUID`
- `text: String`
- `grounded: Boolean`
- `createdAt: datetime`

### ReviewAspect
- `aspectId: UUID`
- `name: String`
- `score: Float`
- `sentiment: String`

### IntentSignal
- `signalId: UUID`
- `strength: Float`
- `source: String`
- `capturedAt: datetime`

### Events
- `eventId: UUID`
- `eventType: String`
- `eventTime: datetime`
- `payloadRef: String`

## 6. Design for Recommendation

Use these graph patterns:
- User -> Session -> BrowseEvent -> Product
- User -> PurchaseEvent -> Product
- Product -> SimilarTo -> Product
- Product -> Co_Purchased_With -> Product
- Product -> Has_Feature -> Feature
- Product -> Belongs_To_Category -> Category
- Product -> Belongs_To_Brand -> Brand
- User -> Intent -> SearchKeyword -> Product

Signals used:
- click-through rate
- add-to-cart frequency
- purchase affinity
- category similarity
- review sentiment
- price sensitivity
- brand affinity

## 7. Design for GraphRAG

Use these patterns:
- QueryLog -> SearchKeyword -> Product -> Review -> Answer
- Product -> Specification -> Feature -> Technology
- Review -> ContentTopic -> Answer
- FAQ -> Answer
- Answer is grounded in Product, Review, and ContentTopic nodes

GraphRAG retrieval supports:
- fact lookup
- explanation generation
- grounded answer synthesis
- citation traceability

## 8. Design for Personalization

Personalization uses:
- User
- Session
- Device
- Location
- Intent
- SearchKeyword
- BrowseEvent
- AddToCartEvent
- PurchaseEvent
- SubscriptionTier
- LoyaltyProgram

Outputs:
- personalized ranking
- search re-ranking
- recommended collections
- promotional targeting
- cross-sell / upsell candidates

## 9. Graph Schema Summary

This graph contains:
- 40 node types
- 60 relationship types
- properties for users, products, sessions, reviews, intents, and recommendations

## 10. Query Examples

See [knowledge-graph.cypher](knowledge-graph.cypher).
