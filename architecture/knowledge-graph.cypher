// Knowledge Graph schema, constraints, sample data, and query examples
// Target: Neo4j 5+

// =========================================================
// 1. CONSTRAINTS AND INDEXES
// =========================================================
CREATE CONSTRAINT user_userId IF NOT EXISTS
FOR (n:User) REQUIRE n.userId IS UNIQUE;

CREATE CONSTRAINT product_productId IF NOT EXISTS
FOR (n:Product) REQUIRE n.productId IS UNIQUE;

CREATE CONSTRAINT category_categoryId IF NOT EXISTS
FOR (n:Category) REQUIRE n.categoryId IS UNIQUE;

CREATE CONSTRAINT brand_brandId IF NOT EXISTS
FOR (n:Brand) REQUIRE n.brandId IS UNIQUE;

CREATE CONSTRAINT seller_sellerId IF NOT EXISTS
FOR (n:Seller) REQUIRE n.sellerId IS UNIQUE;

CREATE CONSTRAINT review_reviewId IF NOT EXISTS
FOR (n:Review) REQUIRE n.reviewId IS UNIQUE;

CREATE CONSTRAINT promotion_promotionId IF NOT EXISTS
FOR (n:Promotion) REQUIRE n.promotionId IS UNIQUE;

CREATE CONSTRAINT shipment_shipmentId IF NOT EXISTS
FOR (n:Shipment) REQUIRE n.shipmentId IS UNIQUE;

CREATE CONSTRAINT intent_intentId IF NOT EXISTS
FOR (n:Intent) REQUIRE n.intentId IS UNIQUE;

CREATE CONSTRAINT searchKeyword_keywordId IF NOT EXISTS
FOR (n:SearchKeyword) REQUIRE n.keywordId IS UNIQUE;

CREATE CONSTRAINT order_orderId IF NOT EXISTS
FOR (n:Order) REQUIRE n.orderId IS UNIQUE;

CREATE CONSTRAINT cart_cartId IF NOT EXISTS
FOR (n:Cart) REQUIRE n.cartId IS UNIQUE;

CREATE CONSTRAINT session_sessionId IF NOT EXISTS
FOR (n:Session) REQUIRE n.sessionId IS UNIQUE;

CREATE CONSTRAINT device_deviceId IF NOT EXISTS
FOR (n:Device) REQUIRE n.deviceId IS UNIQUE;

CREATE CONSTRAINT location_locationId IF NOT EXISTS
FOR (n:Location) REQUIRE n.locationId IS UNIQUE;

CREATE CONSTRAINT pricePoint_pricePointId IF NOT EXISTS
FOR (n:PricePoint) REQUIRE n.pricePointId IS UNIQUE;

CREATE CONSTRAINT inventory_inventoryId IF NOT EXISTS
FOR (n:Inventory) REQUIRE n.inventoryId IS UNIQUE;

CREATE CONSTRAINT warehouse_warehouseId IF NOT EXISTS
FOR (n:Warehouse) REQUIRE n.warehouseId IS UNIQUE;

CREATE CONSTRAINT collection_collectionId IF NOT EXISTS
FOR (n:Collection) REQUIRE n.collectionId IS UNIQUE;

CREATE CONSTRAINT attribute_attributeId IF NOT EXISTS
FOR (n:Attribute) REQUIRE n.attributeId IS UNIQUE;

CREATE CONSTRAINT specification_specificationId IF NOT EXISTS
FOR (n:Specification) REQUIRE n.specificationId IS UNIQUE;

CREATE CONSTRAINT imageAsset_imageId IF NOT EXISTS
FOR (n:ImageAsset) REQUIRE n.imageId IS UNIQUE;

CREATE CONSTRAINT videoAsset_videoId IF NOT EXISTS
FOR (n:VideoAsset) REQUIRE n.videoId IS UNIQUE;

CREATE CONSTRAINT subscriptionTier_tierId IF NOT EXISTS
FOR (n:SubscriptionTier) REQUIRE n.tierId IS UNIQUE;

CREATE CONSTRAINT loyaltyProgram_programId IF NOT EXISTS
FOR (n:LoyaltyProgram) REQUIRE n.programId IS UNIQUE;

CREATE CONSTRAINT campaign_campaignId IF NOT EXISTS
FOR (n:Campaign) REQUIRE n.campaignId IS UNIQUE;

CREATE CONSTRAINT queryLog_queryLogId IF NOT EXISTS
FOR (n:QueryLog) REQUIRE n.queryLogId IS UNIQUE;

CREATE CONSTRAINT embedding_embeddingId IF NOT EXISTS
FOR (n:Embedding) REQUIRE n.embeddingId IS UNIQUE;

CREATE CONSTRAINT recommendation_recommendationId IF NOT EXISTS
FOR (n:Recommendation) REQUIRE n.recommendationId IS UNIQUE;

CREATE CONSTRAINT contentTopic_topicId IF NOT EXISTS
FOR (n:ContentTopic) REQUIRE n.topicId IS UNIQUE;

CREATE CONSTRAINT entityMention_mentionId IF NOT EXISTS
FOR (n:EntityMention) REQUIRE n.mentionId IS UNIQUE;

CREATE CONSTRAINT faq_faqId IF NOT EXISTS
FOR (n:FAQ) REQUIRE n.faqId IS UNIQUE;

CREATE CONSTRAINT answer_answerId IF NOT EXISTS
FOR (n:Answer) REQUIRE n.answerId IS UNIQUE;

CREATE CONSTRAINT reviewAspect_aspectId IF NOT EXISTS
FOR (n:ReviewAspect) REQUIRE n.aspectId IS UNIQUE;

CREATE CONSTRAINT intentSignal_signalId IF NOT EXISTS
FOR (n:IntentSignal) REQUIRE n.signalId IS UNIQUE;

CREATE INDEX product_title IF NOT EXISTS
FOR (n:Product) ON (n.title);

CREATE INDEX product_asin IF NOT EXISTS
FOR (n:Product) ON (n.asin);

CREATE INDEX review_createdAt IF NOT EXISTS
FOR (n:Review) ON (n.createdAt);

CREATE INDEX searchKeyword_text IF NOT EXISTS
FOR (n:SearchKeyword) ON (n.text);

CREATE INDEX queryLog_queryText IF NOT EXISTS
FOR (n:QueryLog) ON (n.queryText);

// =========================================================
// 2. SAMPLE DATA
// =========================================================
MERGE (u1:User {userId: 'u-1001'})
SET u1.externalId = 'amazon-user-1001',
    u1.fullName = 'Anna Lee',
    u1.email = 'anna@example.com',
    u1.gender = 'F',
    u1.ageBand = '25-34',
    u1.language = 'en',
    u1.country = 'US',
    u1.createdAt = datetime('2026-01-01T10:00:00Z'),
    u1.lastActiveAt = datetime('2026-06-01T09:00:00Z');

MERGE (u2:User {userId: 'u-1002'})
SET u2.externalId = 'retailrocket-user-1002',
    u2.fullName = 'Minh Tran',
    u2.email = 'minh@example.com',
    u2.gender = 'M',
    u2.ageBand = '18-24',
    u2.language = 'en',
    u2.country = 'VN',
    u2.createdAt = datetime('2026-01-02T10:00:00Z'),
    u2.lastActiveAt = datetime('2026-06-01T08:30:00Z');

MERGE (c1:Category {categoryId: 'cat-1'})
SET c1.name = 'Electronics', c1.slug = 'electronics', c1.path = '/electronics', c1.level = 1;
MERGE (c2:Category {categoryId: 'cat-2'})
SET c2.name = 'Smartphones', c2.slug = 'smartphones', c2.path = '/electronics/smartphones', c2.level = 2;
MERGE (c3:Category {categoryId: 'cat-3'})
SET c3.name = 'Accessories', c3.slug = 'accessories', c3.path = '/electronics/accessories', c3.level = 2;

MERGE (b1:Brand {brandId: 'brand-1'})
SET b1.name = 'Samsung', b1.countryOfOrigin = 'KR', b1.foundedYear = 1938;
MERGE (b2:Brand {brandId: 'brand-2'})
SET b2.name = 'Anker', b2.countryOfOrigin = 'CN', b2.foundedYear = 2011;

MERGE (s1:Seller {sellerId: 'seller-1'})
SET s1.name = 'Official Store', s1.sellerType = 'BRAND_OWNER', s1.ratingScore = 4.9, s1.active = true;

MERGE (p1:Product {productId: 'p-1001'})
SET p1.asin = 'B0AAA111', p1.sku = 'SKU-1001', p1.title = 'Galaxy S25 Ultra',
    p1.description = 'Flagship smartphone with AI camera and titanium frame',
    p1.price = 1199.00, p1.currency = 'USD', p1.ratingAvg = 4.8, p1.reviewCount = 1542, p1.status = 'ACTIVE';

MERGE (p2:Product {productId: 'p-1002'})
SET p2.asin = 'B0BBB222', p2.sku = 'SKU-1002', p2.title = 'Wireless Charger 2-in-1',
    p2.description = 'Fast wireless charging stand for phone and watch',
    p2.price = 49.99, p2.currency = 'USD', p2.ratingAvg = 4.6, p2.reviewCount = 311, p2.status = 'ACTIVE';

MERGE (f1:Feature {featureId: 'feat-1'})
SET f1.name = 'AI Camera', f1.featureType = 'HIGHLIGHT', f1.value = 'multi-lens';
MERGE (f2:Feature {featureId: 'feat-2'})
SET f2.name = 'Fast Charging', f2.featureType = 'HIGHLIGHT', f2.value = '15W';

MERGE (t1:Technology {technologyId: 'tech-1'})
SET t1.name = 'Titanium Frame', t1.category = 'material', t1.description = 'Premium lightweight metal';

MERGE (r1:Review {reviewId: 'rev-1'})
SET r1.rating = 5, r1.title = 'Excellent camera',
    r1.body = 'The camera quality and battery are outstanding.',
    r1.sentimentScore = 0.95, r1.helpfulnessScore = 0.81,
    r1.createdAt = datetime('2026-05-28T12:00:00Z');

MERGE (r2:Review {reviewId: 'rev-2'})
SET r2.rating = 4, r2.title = 'Good charger',
    r2.body = 'Charges quickly and fits my desk setup.',
    r2.sentimentScore = 0.78, r2.helpfulnessScore = 0.61,
    r2.createdAt = datetime('2026-05-29T11:30:00Z');

MERGE (kw1:SearchKeyword {keywordId: 'kw-1'})
SET kw1.text = 'best camera phone', kw1.normalizedText = 'best camera phone', kw1.frequency = 150, kw1.trendScore = 0.92;
MERGE (kw2:SearchKeyword {keywordId: 'kw-2'})
SET kw2.text = 'wireless charger', kw2.normalizedText = 'wireless charger', kw2.frequency = 95, kw2.trendScore = 0.70;

MERGE (i1:Intent {intentId: 'intent-1'})
SET i1.intentType = 'BUY', i1.confidence = 0.93, i1.source = 'search', i1.createdAt = datetime('2026-06-01T08:00:00Z');

MERGE (q1:QueryLog {queryLogId: 'q-1'})
SET q1.queryText = 'best camera phone', q1.normalizedQuery = 'best camera phone', q1.clickedCount = 2, q1.createdAt = datetime('2026-06-01T08:01:00Z');

MERGE (sess1:Session {sessionId: 'sess-1'})
SET sess1.startedAt = datetime('2026-06-01T08:00:00Z'), sess1.channel = 'web', sess1.deviceType = 'mobile';

MERGE (dev1:Device {deviceId: 'dev-1'})
SET dev1.deviceType = 'mobile', dev1.browser = 'Chrome', dev1.os = 'Android';

MERGE (loc1:Location {locationId: 'loc-1'})
SET loc1.country = 'US', loc1.state = 'CA', loc1.city = 'San Jose', loc1.geoHash = '9q9';

MERGE (cart1:Cart {cartId: 'cart-1'})
SET cart1.status = 'ACTIVE', cart1.currency = 'USD', cart1.updatedAt = datetime('2026-06-01T08:10:00Z');

MERGE (order1:Order {orderId: 'ord-1'})
SET order1.orderNumber = 'ORD-10001', order1.orderStatus = 'PAID', order1.totalAmount = 1248.99, order1.currency = 'USD', order1.orderedAt = datetime('2026-06-01T08:20:00Z');

MERGE (ship1:Shipment {shipmentId: 'ship-1'})
SET ship1.trackingNumber = 'TRK123456', ship1.carrier = 'DHL', ship1.status = 'IN_TRANSIT', ship1.estimatedDeliveryDate = date('2026-06-05');

MERGE (promo1:Promotion {promotionId: 'promo-1'})
SET promo1.campaignCode = 'SUMMER26', promo1.discountType = 'PERCENT', promo1.discountValue = 10, promo1.startAt = datetime('2026-06-01T00:00:00Z'), promo1.endAt = datetime('2026-06-30T23:59:59Z');

MERGE (camp1:Campaign {campaignId: 'camp-1'})
SET camp1.name = 'Summer Sale', camp1.objective = 'conversion', camp1.status = 'ACTIVE';

MERGE (price1:PricePoint {pricePointId: 'pp-1'})
SET price1.amount = 1199.00, price1.currency = 'USD', price1.capturedAt = datetime('2026-06-01T00:00:00Z');

MERGE (inv1:Inventory {inventoryId: 'inv-1'})
SET inv1.availableQty = 120, inv1.reservedQty = 15, inv1.warehouseCode = 'WH-A';

MERGE (wh1:Warehouse {warehouseId: 'wh-1'})
SET wh1.name = 'US West DC', wh1.country = 'US', wh1.city = 'San Jose';

MERGE (col1:Collection {collectionId: 'col-1'})
SET col1.name = 'Top Rated Phones', col1.type = 'curated', col1.createdAt = datetime('2026-06-01T00:00:00Z');

MERGE (attr1:Attribute {attributeId: 'attr-1'})
SET attr1.key = 'screen_size', attr1.value = '6.8', attr1.valueType = 'number';

MERGE (spec1:Specification {specificationId: 'spec-1'})
SET spec1.specKey = 'battery', spec1.specValue = '5000mAh', spec1.unit = 'mAh';

MERGE (img1:ImageAsset {imageId: 'img-1'})
SET img1.url = 'https://cdn.example.com/p1.jpg', img1.altText = 'Galaxy S25 Ultra front view', img1.width = 1200, img1.height = 1200;

MERGE (vid1:VideoAsset {videoId: 'vid-1'})
SET vid1.url = 'https://cdn.example.com/p1.mp4', vid1.durationSec = 42, vid1.provider = 'cdn';

MERGE (tier1:SubscriptionTier {tierId: 'tier-1'})
SET tier1.name = 'Gold', tier1.benefits = 'free shipping, premium support', tier1.level = 2;

MERGE (lp1:LoyaltyProgram {programId: 'lp-1'})
SET lp1.name = 'Points Plus', lp1.status = 'ACTIVE', lp1.pointsPerCurrencyUnit = 1.5;

MERGE (emb1:Embedding {embeddingId: 'emb-1'})
SET emb1.vectorId = 'vec-p-1001', emb1.modelName = 'text-embedding-3-large', emb1.dimensions = 3072, emb1.createdAt = datetime('2026-06-01T08:30:00Z');

MERGE (emb2:Embedding {embeddingId: 'emb-2'})
SET emb2.vectorId = 'vec-rev-1', emb2.modelName = 'text-embedding-3-large', emb2.dimensions = 3072, emb2.createdAt = datetime('2026-06-01T08:31:00Z');

MERGE (rt1:ReviewAspect {aspectId: 'asp-1'})
SET rt1.name = 'camera', rt1.score = 0.92, rt1.sentiment = 'positive';

MERGE (ct1:ContentTopic {topicId: 'topic-1'})
SET ct1.name = 'Camera Quality', ct1.confidence = 0.96;

MERGE (em1:EntityMention {mentionId: 'mention-1'})
SET em1.entityType = 'Brand', em1.mentionText = 'Samsung', em1.confidence = 0.99;

MERGE (faq1:FAQ {faqId: 'faq-1'})
SET faq1.question = 'Does the phone support wireless charging?', faq1.answerText = 'Yes, it supports fast wireless charging.';

MERGE (ans1:Answer {answerId: 'ans-1'})
SET ans1.text = 'The phone supports fast wireless charging and has a 5000mAh battery.', ans1.grounded = true, ans1.createdAt = datetime('2026-06-01T08:40:00Z');

MERGE (is1:IntentSignal {signalId: 'sig-1'})
SET is1.strength = 0.88, is1.source = 'search', is1.capturedAt = datetime('2026-06-01T08:05:00Z');

// =========================================================
// 3. RELATIONSHIPS
// =========================================================
MERGE (u1)-[:SEARCHED]->(kw1)
MERGE (u1)-[:VIEWED]->(p1)
MERGE (u1)-[:CLICKED]->(p1)
MERGE (u1)-[:ADDED_TO_CART]->(p1)
MERGE (u1)-[:HAS_SESSION]->(sess1)
MERGE (sess1)-[:USES_DEVICE]->(dev1)
MERGE (u1)-[:LOCATED_IN]->(loc1)
MERGE (u1)-[:AUTHORED]->(r1)
MERGE (u2)-[:AUTHORED]->(r2)
MERGE (u1)-[:PLACED]->(order1)
MERGE (u1)-[:OWNS]->(cart1)
MERGE (u1)-[:PURCHASED]->(p1)

MERGE (p1)-[:BELONGS_TO_CATEGORY]->(c2)
MERGE (p1)-[:BELONGS_TO_BRAND]->(b1)
MERGE (p1)-[:SOLD_BY]->(s1)
MERGE (p1)-[:HAS_FEATURE]->(f1)
MERGE (p1)-[:USES_TECHNOLOGY]->(t1)
MERGE (p1)-[:HAS_ATTRIBUTE]->(attr1)
MERGE (p1)-[:HAS_SPECIFICATION]->(spec1)
MERGE (p1)-[:HAS_IMAGE]->(img1)
MERGE (p1)-[:HAS_VIDEO]->(vid1)
MERGE (p1)-[:PRICED_AT]->(price1)
MERGE (p1)-[:HAS_INVENTORY]->(inv1)
MERGE (p1)-[:PROMOTED_BY]->(promo1)
MERGE (p1)-[:PARTICIPATES_IN]->(camp1)
MERGE (p1)-[:HAS_EMBEDDING]->(emb1)
MERGE (p1)-[:SIMILAR_TO]->(p2)
MERGE (p1)-[:CO_PURCHASED_WITH]->(p2)
MERGE (p1)-[:VIEWED_WITH]->(p2)

MERGE (p2)-[:BELONGS_TO_CATEGORY]->(c3)
MERGE (p2)-[:BELONGS_TO_BRAND]->(b2)
MERGE (p2)-[:SOLD_BY]->(s1)
MERGE (p2)-[:HAS_FEATURE]->(f2)
MERGE (p2)-[:HAS_EMBEDDING]->(emb2)

MERGE (c2)-[:PARENT_OF]->(c3)
MERGE (b1)-[:HAS_PRODUCT]->(p1)
MERGE (s1)-[:LISTED_BY]->(p1)
MERGE (wh1)-[:STORES]->(inv1)
MERGE (ship1)-[:FULFILLED_BY]->(wh1)
MERGE (cart1)-[:CONTAINS]->(p1)
MERGE (order1)-[:ORDER_LINE_OF]->(p1)
MERGE (order1)-[:SHIPS_TO]->(ship1)
MERGE (ship1)-[:FULFILLED_BY]->(wh1)
MERGE (r1)-[:REVIEW_ABOUT]->(p1)
MERGE (r1)-[:REVIEW_OF_BRAND]->(b1)
MERGE (r1)-[:REVIEW_OF_CATEGORY]->(c2)
MERGE (r1)-[:HAS_ASPECT]->(rt1)
MERGE (r1)-[:CONTAINS_TOPIC]->(ct1)
MERGE (r1)-[:MENTIONS_ENTITY]->(em1)
MERGE (r1)-[:HAS_EMBEDDING]->(emb2)
MERGE (kw1)-[:TRIGGERS_INTENT]->(i1)
MERGE (kw1)-[:MAPS_TO_PRODUCT]->(p1)
MERGE (kw1)-[:MAPS_TO_CATEGORY]->(c2)
MERGE (kw1)-[:MAPS_TO_BRAND]->(b1)
MERGE (kw1)-[:LEADS_TO]->(q1)
MERGE (q1)-[:SEARCH_RESULT]->(p1)
MERGE (rec1:Recommendation {recommendationId: 'rec-1', score: 0.97, rank: 1, reason: 'high intent + high rating + category similarity', generatedAt: datetime('2026-06-01T08:41:00Z')})
MERGE (rec1)-[:RECOMMENDS]->(p1)
MERGE (rec1)-[:RECOMMENDED_FOR]->(u1)
MERGE (rec1)-[:GENERATED_FROM]->(q1)
MERGE (rec1)-[:BASED_ON_SESSION]->(sess1)
MERGE (rec1)-[:BASED_ON_INTENT]->(i1)
MERGE (ct1)-[:SUPPORTS_ANSWER]->(ans1)
MERGE (faq1)-[:ANSWERS]->(ans1)
MERGE (ans1)-[:GROUNDED_IN]->(p1)
MERGE (ans1)-[:GROUNDED_IN_REVIEW]->(r1)
MERGE (ans1)-[:GROUNDED_IN_TOPIC]->(ct1)
MERGE (is1)-[:REFLECTS]->(i1)

// =========================================================
// 4. QUERY EXAMPLES
// =========================================================

// Recommendation example:
// Find products similar to a target product and return top candidate recommendations.
// MATCH (p:Product {productId: 'p-1001'})-[:SIMILAR_TO|CO_PURCHASED_WITH|VIEWED_WITH]->(candidate:Product)
// RETURN candidate.title, candidate.price, candidate.ratingAvg
// ORDER BY candidate.ratingAvg DESC, candidate.price ASC
// LIMIT 10;

// GraphRAG example:
// Build grounded answer context from product, review, topic, and FAQ nodes.
// MATCH (q:QueryLog {queryText: 'best camera phone'})-[:SEARCH_RESULT]->(p:Product)
// OPTIONAL MATCH (p)<-[:REVIEW_ABOUT]-(r:Review)
// OPTIONAL MATCH (r)-[:CONTAINS_TOPIC]->(t:ContentTopic)
// OPTIONAL MATCH (t)-[:SUPPORTS_ANSWER]->(a:Answer)
// RETURN p.title, r.title, t.name, a.text;

// Personalization example:
// Use session, intent, and location to re-rank products.
// MATCH (u:User {userId: 'u-1001'})-[:HAS_SESSION]->(s:Session)
// OPTIONAL MATCH (u)-[:LOCATED_IN]->(l:Location)
// OPTIONAL MATCH (s)<-[:BASED_ON_SESSION]-(rec:Recommendation)-[:RECOMMENDS]->(p:Product)
// RETURN p.title, rec.score, l.country
// ORDER BY rec.score DESC
// LIMIT 20;

// Search intent example:
// MATCH (kw:SearchKeyword)-[:MAPS_TO_PRODUCT]->(p:Product)
// RETURN kw.text, p.title, p.ratingAvg
// ORDER BY kw.frequency DESC;
