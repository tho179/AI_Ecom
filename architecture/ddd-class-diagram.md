# DDD Class Diagram - AI-Powered E-Commerce Platform

## Scope

This document defines the DDD class model for the entire system across all microservices.

### Microservices
- User Service
- Product Service
- Cart Service
- Order Service
- Payment Service
- Shipping Service
- Review Service
- Search Service
- AI Service
- Notification Service

## DDD Rules

- Each microservice owns its own Aggregate Roots, Entities, Value Objects, Repositories, and Domain Events.
- Database per service is assumed.
- Cross-service references use identity values, not direct object sharing.
- Shared Kernel is limited to stable primitives such as identifiers, money, address fragments, locale, and pagination.

## Entity Catalog

The system defines 100 entities, grouped by service.

### 1. User Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| UserAccount | Aggregate Root | userId: UUID, email: EmailAddress, passwordHash: String, status: AccountStatus, createdAt: Instant | Yes | UserAccountRepository | UserRegistered, UserStatusChanged |
| UserProfile | Entity | profileId: UUID, userId: UUID, fullName: String, avatarUrl: String, dateOfBirth: LocalDate | No | UserProfileRepository | UserProfileUpdated |
| UserAddress | Entity | addressId: UUID, userId: UUID, recipientName: String, street: String, city: String, country: String, postalCode: String | No | UserAddressRepository | UserAddressAdded, UserAddressUpdated |
| UserPreference | Entity | preferenceId: UUID, userId: UUID, preferredLanguage: String, preferredCurrency: String, marketingOptIn: Boolean | No | UserPreferenceRepository | UserPreferenceChanged |
| Role | Entity | roleId: UUID, name: String, description: String | No | RoleRepository | RoleAssigned, RoleRevoked |
| Permission | Entity | permissionId: UUID, code: String, description: String | No | PermissionRepository | PermissionDefined |
| SessionToken | Entity | tokenId: UUID, userId: UUID, tokenValue: String, expiresAt: Instant | No | SessionTokenRepository | SessionCreated, SessionRevoked |
| AuthCredential | Entity | credentialId: UUID, userId: UUID, provider: String, externalSubjectId: String | No | AuthCredentialRepository | AuthLinked |
| PasswordResetRequest | Entity | requestId: UUID, userId: UUID, resetToken: String, expiresAt: Instant, used: Boolean | No | PasswordResetRepository | PasswordResetRequested, PasswordResetCompleted |
| UserActivityLog | Entity | logId: UUID, userId: UUID, actionType: String, actionAt: Instant, metadata: String | No | UserActivityLogRepository | UserActivityLogged |

### 2. Product Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Product | Aggregate Root | productId: UUID, sku: SKU, name: String, description: String, status: ProductStatus, basePrice: Money | Yes | ProductRepository | ProductCreated, ProductUpdated |
| Category | Entity | categoryId: UUID, name: String, slug: String, parentCategoryId: UUID? | No | CategoryRepository | CategoryCreated, CategoryUpdated |
| Brand | Entity | brandId: UUID, name: String, logoUrl: String, active: Boolean | No | BrandRepository | BrandCreated, BrandUpdated |
| ProductVariant | Entity | variantId: UUID, productId: UUID, variantSku: SKU, color: String, size: String, priceDelta: Money | No | ProductVariantRepository | ProductVariantCreated, ProductVariantUpdated |
| ProductAttribute | Entity | attributeId: UUID, productId: UUID, key: String, value: String, valueType: String | No | ProductAttributeRepository | ProductAttributeChanged |
| InventoryItem | Entity | inventoryItemId: UUID, productId: UUID, warehouseId: UUID, availableQty: Int, reservedQty: Int | No | InventoryItemRepository | InventoryAdjusted |
| PriceHistory | Entity | priceHistoryId: UUID, productId: UUID, oldPrice: Money, newPrice: Money, changedAt: Instant | No | PriceHistoryRepository | PriceChanged |
| ProductImage | Entity | imageId: UUID, productId: UUID, url: String, altText: String, sortOrder: Int | No | ProductImageRepository | ProductImageAdded, ProductImageRemoved |
| ProductTag | Entity | tagId: UUID, productId: UUID, tagName: String, source: String | No | ProductTagRepository | ProductTagAdded, ProductTagRemoved |
| SpecificationSheet | Entity | specId: UUID, productId: UUID, content: Text, version: Int | No | SpecificationSheetRepository | SpecificationPublished |

### 3. Cart Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Cart | Aggregate Root | cartId: UUID, userId: UUID, status: CartStatus, currency: CurrencyCode, updatedAt: Instant | Yes | CartRepository | CartCreated, CartCheckedOut |
| CartItem | Entity | cartItemId: UUID, cartId: UUID, productId: UUID, variantId: UUID?, quantity: Int, unitPrice: Money | No | CartItemRepository | CartItemAdded, CartItemUpdated, CartItemRemoved |
| CartCoupon | Entity | cartCouponId: UUID, cartId: UUID, couponCode: String, discountAmount: Money | No | CartCouponRepository | CartCouponApplied, CartCouponRemoved |
| CartPricingSnapshot | Entity | snapshotId: UUID, cartId: UUID, subtotal: Money, tax: Money, shippingEstimate: Money, total: Money | No | CartPricingSnapshotRepository | CartPriced |
| SavedCart | Entity | savedCartId: UUID, userId: UUID, name: String, savedAt: Instant | No | SavedCartRepository | CartSaved |
| CartNote | Entity | noteId: UUID, cartId: UUID, content: String, createdAt: Instant | No | CartNoteRepository | CartNoteAdded |
| CartValidationResult | Entity | resultId: UUID, cartId: UUID, valid: Boolean, message: String | No | CartValidationRepository | CartValidated |
| CartPromotion | Entity | promotionId: UUID, cartId: UUID, campaignCode: String, benefitText: String | No | CartPromotionRepository | CartPromotionApplied |
| AbandonedCart | Entity | abandonedCartId: UUID, cartId: UUID, abandonedAt: Instant, reminderSent: Boolean | No | AbandonedCartRepository | CartAbandoned |
| CartAuditTrail | Entity | auditId: UUID, cartId: UUID, action: String, actorId: UUID, actionAt: Instant | No | CartAuditTrailRepository | CartAudited |

### 4. Order Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Order | Aggregate Root | orderId: UUID, orderNumber: String, userId: UUID, status: OrderStatus, placedAt: Instant | Yes | OrderRepository | OrderCreated, OrderConfirmed, OrderCancelled, OrderCompleted |
| OrderLine | Entity | orderLineId: UUID, orderId: UUID, productId: UUID, variantId: UUID?, quantity: Int, unitPrice: Money | No | OrderLineRepository | OrderLineAdded |
| OrderAddress | Entity | orderAddressId: UUID, orderId: UUID, recipientName: String, street: String, city: String, country: String, postalCode: String | No | OrderAddressRepository | OrderAddressCaptured |
| OrderPaymentRef | Entity | orderPaymentRefId: UUID, orderId: UUID, paymentId: UUID, paymentStatus: String | No | OrderPaymentRefRepository | OrderPaymentLinked |
| OrderShipmentRef | Entity | orderShipmentRefId: UUID, orderId: UUID, shipmentId: UUID, shipmentStatus: String | No | OrderShipmentRefRepository | OrderShipmentLinked |
| OrderStatusHistory | Entity | historyId: UUID, orderId: UUID, fromStatus: OrderStatus, toStatus: OrderStatus, changedAt: Instant | No | OrderStatusHistoryRepository | OrderStatusChanged |
| ReturnRequest | Entity | returnRequestId: UUID, orderId: UUID, reason: String, status: ReturnStatus, createdAt: Instant | No | ReturnRequestRepository | ReturnRequested, ReturnApproved, ReturnRejected |
| CancellationRequest | Entity | cancellationRequestId: UUID, orderId: UUID, reason: String, createdAt: Instant | No | CancellationRequestRepository | OrderCancellationRequested |
| OrderNote | Entity | noteId: UUID, orderId: UUID, content: String, createdAt: Instant | No | OrderNoteRepository | OrderNoteAdded |
| OrderAuditTrail | Entity | auditId: UUID, orderId: UUID, action: String, actorId: UUID, actionAt: Instant | No | OrderAuditTrailRepository | OrderAudited |

### 5. Payment Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| PaymentIntent | Aggregate Root | paymentIntentId: UUID, orderId: UUID, amount: Money, status: PaymentIntentStatus, createdAt: Instant | Yes | PaymentIntentRepository | PaymentIntentCreated, PaymentAuthorized, PaymentFailed |
| PaymentTransaction | Entity | transactionId: UUID, paymentIntentId: UUID, providerTxnId: String, txnType: String, amount: Money, status: String | No | PaymentTransactionRepository | PaymentCaptured, PaymentRefunded |
| RefundRequest | Entity | refundRequestId: UUID, paymentIntentId: UUID, amount: Money, reason: String, status: RefundStatus | No | RefundRequestRepository | RefundRequested |
| PaymentMethod | Entity | paymentMethodId: UUID, userId: UUID, type: String, maskedNumber: String, expiryMonth: Int, expiryYear: Int | No | PaymentMethodRepository | PaymentMethodAdded, PaymentMethodRemoved |
| PaymentProviderConfig | Entity | configId: UUID, providerName: String, apiKeyRef: String, active: Boolean | No | PaymentProviderConfigRepository | PaymentProviderActivated |
| PaymentLedgerEntry | Entity | ledgerEntryId: UUID, paymentIntentId: UUID, entryType: String, amount: Money, createdAt: Instant | No | PaymentLedgerRepository | LedgerEntryRecorded |
| PaymentReconciliationRecord | Entity | reconciliationId: UUID, providerRef: String, reconciledAt: Instant, matched: Boolean | No | PaymentReconciliationRepository | PaymentReconciled |
| IdempotencyRecord | Entity | idempotencyId: UUID, key: String, requestHash: String, expiresAt: Instant | No | IdempotencyRecordRepository | IdempotencyRegistered |
| ChargebackCase | Entity | chargebackId: UUID, paymentIntentId: UUID, reason: String, status: String | No | ChargebackCaseRepository | ChargebackOpened, ChargebackResolved |
| PaymentAuditTrail | Entity | auditId: UUID, paymentIntentId: UUID, action: String, actorId: UUID, actionAt: Instant | No | PaymentAuditTrailRepository | PaymentAudited |

### 6. Shipping Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Shipment | Aggregate Root | shipmentId: UUID, orderId: UUID, status: ShipmentStatus, carrierCode: String, createdAt: Instant | Yes | ShipmentRepository | ShipmentCreated, ShipmentDelivered |
| Parcel | Entity | parcelId: UUID, shipmentId: UUID, weight: Decimal, length: Decimal, width: Decimal, height: Decimal | No | ParcelRepository | ParcelPacked |
| TrackingEvent | Entity | trackingEventId: UUID, shipmentId: UUID, trackingNumber: String, eventCode: String, occurredAt: Instant | No | TrackingEventRepository | TrackingUpdated |
| ShippingLabel | Entity | labelId: UUID, shipmentId: UUID, labelUrl: String, generatedAt: Instant | No | ShippingLabelRepository | ShippingLabelGenerated |
| Carrier | Entity | carrierId: UUID, name: String, serviceLevel: String, active: Boolean | No | CarrierRepository | CarrierActivated |
| CarrierRate | Entity | rateId: UUID, carrierId: UUID, zone: String, price: Money | No | CarrierRateRepository | CarrierRateChanged |
| AddressValidationResult | Entity | validationId: UUID, shipmentId: UUID, valid: Boolean, message: String | No | AddressValidationRepository | AddressValidated |
| DeliveryPromise | Entity | promiseId: UUID, shipmentId: UUID, expectedDate: LocalDate, confidenceScore: Double | No | DeliveryPromiseRepository | DeliveryPromiseUpdated |
| ShipmentRoute | Entity | routeId: UUID, shipmentId: UUID, originHub: String, destinationHub: String, path: String | No | ShipmentRouteRepository | ShipmentRouted |
| ShipmentAuditTrail | Entity | auditId: UUID, shipmentId: UUID, action: String, actorId: UUID, actionAt: Instant | No | ShipmentAuditTrailRepository | ShipmentAudited |

### 7. Review Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Review | Aggregate Root | reviewId: UUID, productId: UUID, userId: UUID, rating: Int, title: String, body: Text, status: ReviewStatus | Yes | ReviewRepository | ReviewCreated, ReviewModerated |
| ReviewComment | Entity | commentId: UUID, reviewId: UUID, userId: UUID, body: Text, createdAt: Instant | No | ReviewCommentRepository | ReviewCommentAdded |
| ReviewVote | Entity | voteId: UUID, reviewId: UUID, userId: UUID, helpful: Boolean, votedAt: Instant | No | ReviewVoteRepository | ReviewVoted |
| ReviewModerationAction | Entity | actionId: UUID, reviewId: UUID, moderatorId: UUID, actionType: String, actionAt: Instant | No | ReviewModerationRepository | ReviewModerationActionTaken |
| ReviewImage | Entity | imageId: UUID, reviewId: UUID, url: String, sortOrder: Int | No | ReviewImageRepository | ReviewImageAdded |
| ReviewReport | Entity | reportId: UUID, reviewId: UUID, reporterId: UUID, reason: String, status: String | No | ReviewReportRepository | ReviewReported |
| ReviewSummary | Entity | summaryId: UUID, productId: UUID, averageRating: Double, reviewCount: Int, lastUpdated: Instant | No | ReviewSummaryRepository | ReviewSummaryUpdated |
| SentimentScore | Entity | scoreId: UUID, reviewId: UUID, score: Double, source: String | No | SentimentScoreRepository | SentimentAnalyzed |
| ReviewTag | Entity | tagId: UUID, reviewId: UUID, tagName: String | No | ReviewTagRepository | ReviewTagged |
| ReviewAuditTrail | Entity | auditId: UUID, reviewId: UUID, action: String, actorId: UUID, actionAt: Instant | No | ReviewAuditTrailRepository | ReviewAudited |

### 8. Search Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| SearchIndex | Aggregate Root | indexId: UUID, name: String, version: Int, active: Boolean | Yes | SearchIndexRepository | SearchIndexCreated, SearchIndexRebuilt |
| SearchDocument | Entity | documentId: UUID, indexId: UUID, entityType: String, entityId: UUID, content: Text | No | SearchDocumentRepository | DocumentIndexed |
| SearchQuery | Entity | queryId: UUID, userId: UUID?, queryText: String, issuedAt: Instant | No | SearchQueryRepository | SearchQueryExecuted |
| SearchResult | Entity | resultId: UUID, queryId: UUID, documentId: UUID, score: Double, rank: Int | No | SearchResultRepository | SearchResultReturned |
| FacetBucket | Entity | bucketId: UUID, queryId: UUID, facetKey: String, facetValue: String, count: Int | No | FacetBucketRepository | FacetsCalculated |
| SuggestionEntry | Entity | suggestionId: UUID, queryPrefix: String, suggestionText: String, popularityScore: Double | No | SuggestionEntryRepository | SuggestionGenerated |
| SearchFilter | Entity | filterId: UUID, queryId: UUID, fieldName: String, operator: String, value: String | No | SearchFilterRepository | FilterApplied |
| SearchSynonym | Entity | synonymId: UUID, term: String, synonymTerm: String | No | SearchSynonymRepository | SynonymDefined |
| SearchBoostRule | Entity | boostRuleId: UUID, fieldName: String, weight: Double, active: Boolean | No | SearchBoostRuleRepository | BoostRuleUpdated |
| SearchTelemetry | Entity | telemetryId: UUID, queryId: UUID, clickedDocumentId: UUID?, dwellTimeSec: Int | No | SearchTelemetryRepository | SearchTelemetryCaptured |

### 9. AI Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| ChatSession | Aggregate Root | sessionId: UUID, userId: UUID, status: SessionStatus, startedAt: Instant | Yes | ChatSessionRepository | ChatSessionStarted, ChatSessionClosed |
| ChatMessage | Entity | messageId: UUID, sessionId: UUID, senderType: String, content: Text, createdAt: Instant | No | ChatMessageRepository | ChatMessageSent |
| RetrievalRequest | Entity | requestId: UUID, sessionId: UUID, queryText: String, topK: Int, createdAt: Instant | No | RetrievalRequestRepository | RetrievalRequested |
| RetrievalEvidence | Entity | evidenceId: UUID, requestId: UUID, sourceType: String, sourceId: String, score: Double | No | RetrievalEvidenceRepository | EvidenceCollected |
| RagAnswer | Entity | answerId: UUID, requestId: UUID, answerText: Text, grounded: Boolean, createdAt: Instant | No | RagAnswerRepository | AnswerGenerated |
| RecommendationRequest | Entity | requestId: UUID, userId: UUID, contextType: String, createdAt: Instant | No | RecommendationRequestRepository | RecommendationRequested |
| RecommendationItem | Entity | itemId: UUID, requestId: UUID, productId: UUID, score: Double, reason: String | No | RecommendationItemRepository | RecommendationServed |
| GraphNode | Entity | nodeId: UUID, graphType: String, externalKey: String, label: String | No | GraphNodeRepository | GraphNodeUpserted |
| GraphEdge | Entity | edgeId: UUID, fromNodeId: UUID, toNodeId: UUID, relationType: String, weight: Double | No | GraphEdgeRepository | GraphEdgeUpserted |
| PromptTemplate | Entity | templateId: UUID, name: String, version: Int, templateText: Text | No | PromptTemplateRepository | PromptTemplatePublished |

### 10. Notification Service (10 entities)
| Entity | Type | Key Attributes | Aggregate Root | Repository | Domain Event |
|---|---|---|---|---|---|
| Notification | Aggregate Root | notificationId: UUID, userId: UUID, channel: NotificationChannel, title: String, status: NotificationStatus | Yes | NotificationRepository | NotificationCreated, NotificationSent, NotificationFailed |
| NotificationTemplate | Entity | templateId: UUID, channel: NotificationChannel, templateKey: String, content: Text | No | NotificationTemplateRepository | NotificationTemplateUpdated |
| DeliveryAttempt | Entity | attemptId: UUID, notificationId: UUID, attemptNo: Int, attemptedAt: Instant, status: String | No | DeliveryAttemptRepository | DeliveryAttemptRecorded |
| NotificationPreference | Entity | preferenceId: UUID, userId: UUID, emailEnabled: Boolean, smsEnabled: Boolean, pushEnabled: Boolean | No | NotificationPreferenceRepository | NotificationPreferenceChanged |
| NotificationRecipient | Entity | recipientId: UUID, notificationId: UUID, recipientAddress: String, recipientType: String | No | NotificationRecipientRepository | NotificationRecipientResolved |
| NotificationChannelConfig | Entity | configId: UUID, channel: NotificationChannel, providerName: String, active: Boolean | No | NotificationChannelConfigRepository | NotificationChannelConfigured |
| ScheduledNotification | Entity | scheduledId: UUID, notificationId: UUID, scheduledAt: Instant, executed: Boolean | No | ScheduledNotificationRepository | NotificationScheduled |
| NotificationBatch | Entity | batchId: UUID, channel: NotificationChannel, totalCount: Int, createdAt: Instant | No | NotificationBatchRepository | NotificationBatchCreated |
| NotificationAuditTrail | Entity | auditId: UUID, notificationId: UUID, action: String, actorId: UUID, actionAt: Instant | No | NotificationAuditTrailRepository | NotificationAudited |
| NotificationDeadLetter | Entity | deadLetterId: UUID, notificationId: UUID, reason: String, failedAt: Instant | No | NotificationDeadLetterRepository | NotificationDeadLettered |

## Aggregates and Key Relations

### User Service
- UserAccount 1 -- 1 UserProfile
- UserAccount 1 -- * UserAddress
- UserAccount 1 -- * UserPreference
- UserAccount 1 -- * SessionToken
- UserAccount 1 -- * AuthCredential
- UserAccount 1 -- * PasswordResetRequest
- UserAccount 1 -- * UserActivityLog

### Product Service
- Product 1 -- * ProductVariant
- Product 1 -- * ProductAttribute
- Product 1 -- * InventoryItem
- Product 1 -- * PriceHistory
- Product 1 -- * ProductImage
- Product 1 -- * ProductTag
- Product 1 -- 1 SpecificationSheet
- Category 1 -- * Category (self-reference)
- Brand 1 -- * Product

### Cart Service
- Cart 1 -- * CartItem
- Cart 1 -- * CartCoupon
- Cart 1 -- 1 CartPricingSnapshot
- Cart 1 -- * CartNote
- Cart 1 -- * CartValidationResult
- Cart 1 -- * CartPromotion
- Cart 1 -- * CartAuditTrail
- Cart 1 -- 0..1 AbandonedCart

### Order Service
- Order 1 -- * OrderLine
- Order 1 -- 1 OrderAddress
- Order 1 -- * OrderPaymentRef
- Order 1 -- * OrderShipmentRef
- Order 1 -- * OrderStatusHistory
- Order 1 -- * ReturnRequest
- Order 1 -- * CancellationRequest
- Order 1 -- * OrderNote
- Order 1 -- * OrderAuditTrail

### Payment Service
- PaymentIntent 1 -- * PaymentTransaction
- PaymentIntent 1 -- * RefundRequest
- PaymentIntent 1 -- * PaymentLedgerEntry
- PaymentIntent 1 -- * PaymentReconciliationRecord
- PaymentIntent 1 -- * IdempotencyRecord
- PaymentIntent 1 -- * ChargebackCase
- PaymentIntent 1 -- * PaymentAuditTrail
- PaymentMethod belongs to User identity across service boundary

### Shipping Service
- Shipment 1 -- * Parcel
- Shipment 1 -- * TrackingEvent
- Shipment 1 -- 1 ShippingLabel
- Shipment 1 -- 1 AddressValidationResult
- Shipment 1 -- 1 DeliveryPromise
- Shipment 1 -- 1 ShipmentRoute
- Shipment 1 -- * ShipmentAuditTrail
- Carrier 1 -- * CarrierRate

### Review Service
- Review 1 -- * ReviewComment
- Review 1 -- * ReviewVote
- Review 1 -- * ReviewModerationAction
- Review 1 -- * ReviewImage
- Review 1 -- * ReviewReport
- Product 1 -- 1 ReviewSummary (cached projection)
- Review 1 -- 0..1 SentimentScore
- Review 1 -- * ReviewTag
- Review 1 -- * ReviewAuditTrail

### Search Service
- SearchIndex 1 -- * SearchDocument
- SearchDocument 1 -- * SearchResult
- SearchQuery 1 -- * SearchResult
- SearchQuery 1 -- * FacetBucket
- SearchQuery 1 -- * SearchFilter
- SearchQuery 1 -- * SearchTelemetry
- SearchQuery 1 -- * SuggestionEntry
- SearchIndex 1 -- * SearchSynonym
- SearchIndex 1 -- * SearchBoostRule

### AI Service
- ChatSession 1 -- * ChatMessage
- ChatSession 1 -- * RetrievalRequest
- RetrievalRequest 1 -- * RetrievalEvidence
- RetrievalRequest 1 -- 1 RagAnswer
- RecommendationRequest 1 -- * RecommendationItem
- GraphNode 1 -- * GraphEdge (from / to relationship)
- PromptTemplate 1 -- * RagAnswer (template-driven generation)
- GraphNode can represent Product, User, Review, Order, Category entities

### Notification Service
- Notification 1 -- * DeliveryAttempt
- Notification 1 -- 1 NotificationTemplate
- Notification 1 -- 1 NotificationPreference
- Notification 1 -- * NotificationRecipient
- Notification 1 -- * ScheduledNotification
- Notification 1 -- * NotificationBatch
- Notification 1 -- * NotificationAuditTrail
- Notification 1 -- 0..1 NotificationDeadLetter

## Notes on Cross-Service Relations

- Cross-service UML associations are represented by ID references, not direct object ownership.
- Example: Order references UserAccount.userId and Product.productId.
- Example: AI references Search query outputs, Review summaries, and Product projections.
- Example: Notification subscribes to Order, Payment, and Shipping domain events.

## Value Objects Used Across Services

| Value Object | Type | Reuse Scope |
|---|---|---|
| UUID | Identifier | All services |
| EmailAddress | VO | User, Notification |
| Money | VO | Product, Cart, Order, Payment, Shipping, Search |
| CurrencyCode | VO | Cart, Product, Order, Payment |
| SKU | VO | Product, Cart, Order, Search, AI |
| Address | VO | User, Order, Shipping |
| PhoneNumber | VO | User, Notification |
| Locale | VO | User, Product, Search, AI, Notification |
| OrderStatus | Enum VO | Order, Shipping, Notification |
| PaymentIntentStatus | Enum VO | Payment, Order, Notification |
| ShipmentStatus | Enum VO | Shipping, Order, Notification |
| ReviewStatus | Enum VO | Review, Search, AI |
| SessionStatus | Enum VO | AI |
| NotificationChannel | Enum VO | Notification |
| Text | VO | Review, Search, AI |

## PlantUML Source

See [ddd-class-diagram.puml](ddd-class-diagram.puml).
