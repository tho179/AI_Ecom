# Database Design - AI E-Commerce

## Principles

- Database per service.
- 3NF for each service-owned database.
- Cross-service references are UUID values only; no foreign keys across services.
- Audit logging is implemented with a dedicated audit table per service schema.
- Hot mutable data uses Redis only where appropriate (Cart service).

## Service Schemas

- `user_svc`
- `product_svc`
- `cart_svc`
- `order_svc`
- `payment_svc`
- `shipping_svc`
- `review_svc`

## User Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| user_account | user_account_id, email, password_hash, status, created_at, updated_at | user_account_id | - | unique(email), idx_user_account_status | email unique, status check |
| user_profile | profile_id, user_account_id, full_name, avatar_url, date_of_birth, created_at, updated_at | profile_id | user_account_id -> user_account.user_account_id | unique(user_account_id) | 1:1 with user_account |
| user_address | address_id, user_account_id, label, recipient_name, line1, line2, city, state, postal_code, country_code, phone_number, is_default, created_at, updated_at | address_id | user_account_id -> user_account.user_account_id | idx_user_address_user_account_id, idx_user_address_default | not null core address fields |
| user_preference | preference_id, user_account_id, preferred_language, preferred_currency, marketing_opt_in, created_at, updated_at | preference_id | user_account_id -> user_account.user_account_id | unique(user_account_id) | 1:1 with user_account |
| user_session | session_id, user_account_id, refresh_token_hash, expires_at, revoked_at, created_at, updated_at | session_id | user_account_id -> user_account.user_account_id | idx_user_session_user_account_id, idx_user_session_expires_at | refresh_token_hash unique |
| user_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_user_audit_log_entity, idx_user_audit_log_changed_at | append-only |

## Product Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| brand | brand_id, name, logo_url, active, created_at, updated_at | brand_id | - | unique(name), idx_brand_active | name unique |
| category | category_id, parent_category_id, name, slug, description, active, created_at, updated_at | category_id | parent_category_id -> category.category_id | unique(slug), idx_category_parent_category_id | slug unique |
| product | product_id, brand_id, category_id, sku, name, description, status, base_price_amount, base_price_currency, created_at, updated_at | product_id | brand_id -> brand.brand_id; category_id -> category.category_id | unique(sku), idx_product_brand_id, idx_product_category_id, idx_product_status | sku unique, status check |
| product_variant | variant_id, product_id, variant_sku, color, size, price_delta_amount, price_delta_currency, active, created_at, updated_at | variant_id | product_id -> product.product_id | unique(variant_sku), idx_product_variant_product_id | variant_sku unique |
| product_attribute | attribute_id, product_id, attribute_key, attribute_value, value_type, created_at, updated_at | attribute_id | product_id -> product.product_id | idx_product_attribute_product_id, idx_product_attribute_key | unique(product_id, attribute_key) |
| product_image | image_id, product_id, image_url, alt_text, sort_order, created_at, updated_at | image_id | product_id -> product.product_id | idx_product_image_product_id, idx_product_image_sort_order | unique(product_id, sort_order) |
| inventory_item | inventory_item_id, product_id, warehouse_code, available_qty, reserved_qty, created_at, updated_at | inventory_item_id | product_id -> product.product_id | idx_inventory_item_product_id, idx_inventory_item_warehouse_code | available_qty >= 0, reserved_qty >= 0 |
| product_price_history | price_history_id, product_id, old_price_amount, old_price_currency, new_price_amount, new_price_currency, changed_at, changed_by | price_history_id | product_id -> product.product_id | idx_product_price_history_product_id, idx_product_price_history_changed_at | amount > 0 |
| product_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_product_audit_log_entity, idx_product_audit_log_changed_at | append-only |

## Cart Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| cart | cart_id, user_id, status, currency, expires_at, created_at, updated_at | cart_id | - | unique(user_id) when active, idx_cart_user_id, idx_cart_status | status check |
| cart_item | cart_item_id, cart_id, product_id, variant_id, quantity, unit_price_amount, unit_price_currency, created_at, updated_at | cart_item_id | cart_id -> cart.cart_id | idx_cart_item_cart_id, idx_cart_item_product_id | quantity > 0, unique(cart_id, product_id, variant_id) |
| cart_coupon | cart_coupon_id, cart_id, coupon_code, discount_amount, created_at, updated_at | cart_coupon_id | cart_id -> cart.cart_id | idx_cart_coupon_cart_id, unique(cart_id, coupon_code) | discount_amount >= 0 |
| cart_pricing_snapshot | pricing_snapshot_id, cart_id, subtotal_amount, tax_amount, shipping_amount, total_amount, calculated_at | pricing_snapshot_id | cart_id -> cart.cart_id | unique(cart_id), idx_cart_pricing_snapshot_cart_id | total_amount >= 0 |
| cart_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_cart_audit_log_entity, idx_cart_audit_log_changed_at | append-only |

## Order Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| order_header | order_id, order_number, user_id, cart_id, status, subtotal_amount, tax_amount, shipping_amount, total_amount, placed_at, created_at, updated_at | order_id | - | unique(order_number), idx_order_header_user_id, idx_order_header_status, idx_order_header_placed_at | order_number unique, amount >= 0 |
| order_line | order_line_id, order_id, product_id, variant_id, quantity, unit_price_amount, unit_price_currency, line_total_amount, created_at, updated_at | order_line_id | order_id -> order_header.order_id | idx_order_line_order_id, idx_order_line_product_id | quantity > 0 |
| order_address | order_address_id, order_id, recipient_name, line1, line2, city, state, postal_code, country_code, phone_number | order_address_id | order_id -> order_header.order_id | unique(order_id) | not null core address fields |
| order_payment_ref | order_payment_ref_id, order_id, payment_intent_id, payment_status, created_at, updated_at | order_payment_ref_id | order_id -> order_header.order_id | unique(order_id), idx_order_payment_ref_payment_intent_id | unique(payment_intent_id) |
| order_shipment_ref | order_shipment_ref_id, order_id, shipment_id, shipment_status, created_at, updated_at | order_shipment_ref_id | order_id -> order_header.order_id | unique(order_id), idx_order_shipment_ref_shipment_id | unique(shipment_id) |
| order_status_history | history_id, order_id, from_status, to_status, changed_at, changed_by | history_id | order_id -> order_header.order_id | idx_order_status_history_order_id, idx_order_status_history_changed_at | from_status <> to_status |
| return_request | return_request_id, order_id, reason, status, requested_at, resolved_at | return_request_id | order_id -> order_header.order_id | idx_return_request_order_id, idx_return_request_status | status check |
| order_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_order_audit_log_entity, idx_order_audit_log_changed_at | append-only |

## Payment Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| payment_intent | payment_intent_id, order_id, user_id, amount, currency, status, provider_name, idempotency_key, created_at, updated_at | payment_intent_id | - | unique(idempotency_key), idx_payment_intent_order_id, idx_payment_intent_status | amount > 0, status check |
| payment_transaction | payment_transaction_id, payment_intent_id, provider_transaction_id, transaction_type, amount, currency, status, created_at, updated_at | payment_transaction_id | payment_intent_id -> payment_intent.payment_intent_id | idx_payment_transaction_payment_intent_id, unique(provider_transaction_id) | amount > 0 |
| refund_request | refund_request_id, payment_intent_id, amount, currency, reason, status, requested_at, resolved_at | refund_request_id | payment_intent_id -> payment_intent.payment_intent_id | idx_refund_request_payment_intent_id, idx_refund_request_status | amount > 0 |
| payment_method | payment_method_id, user_id, type, masked_number, expiry_month, expiry_year, is_default, created_at, updated_at | payment_method_id | - | idx_payment_method_user_id, unique(user_id, masked_number) | expiry_month between 1 and 12 |
| payment_ledger_entry | ledger_entry_id, payment_intent_id, entry_type, amount, currency, created_at | ledger_entry_id | payment_intent_id -> payment_intent.payment_intent_id | idx_payment_ledger_entry_payment_intent_id | amount > 0 |
| payment_reconciliation | reconciliation_id, provider_name, provider_reference, reconciled_at, matched | reconciliation_id | - | idx_payment_reconciliation_provider_name, unique(provider_name, provider_reference) | matched boolean not null |
| payment_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_payment_audit_log_entity, idx_payment_audit_log_changed_at | append-only |

## Shipping Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| carrier | carrier_id, name, service_level, active, created_at, updated_at | carrier_id | - | unique(name, service_level), idx_carrier_active | active boolean not null |
| shipment | shipment_id, order_id, carrier_id, status, tracking_number, shipped_at, delivered_at, created_at, updated_at | shipment_id | carrier_id -> carrier.carrier_id | unique(tracking_number), idx_shipment_order_id, idx_shipment_status | status check |
| parcel | parcel_id, shipment_id, weight, length, width, height, created_at, updated_at | parcel_id | shipment_id -> shipment.shipment_id | idx_parcel_shipment_id | weight > 0, dimensions > 0 |
| tracking_event | tracking_event_id, shipment_id, tracking_number, event_code, event_description, occurred_at | tracking_event_id | shipment_id -> shipment.shipment_id | idx_tracking_event_shipment_id, idx_tracking_event_occurred_at | event_code not null |
| shipping_label | shipping_label_id, shipment_id, label_url, generated_at, generated_by | shipping_label_id | shipment_id -> shipment.shipment_id | unique(shipment_id) | label_url not null |
| carrier_rate | carrier_rate_id, carrier_id, zone_code, price_amount, price_currency, active, created_at, updated_at | carrier_rate_id | carrier_id -> carrier.carrier_id | idx_carrier_rate_carrier_id, unique(carrier_id, zone_code) | price_amount >= 0 |
| shipment_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_shipment_audit_log_entity, idx_shipment_audit_log_changed_at | append-only |

## Review Service

### Tables

| Table | Columns | PK | FK | Index | Constraint |
|---|---|---|---|---|---|
| review | review_id, product_id, user_id, rating, title, body, status, created_at, updated_at | review_id | - | idx_review_product_id, idx_review_user_id, idx_review_status, idx_review_created_at | rating between 1 and 5, status check |
| review_comment | review_comment_id, review_id, user_id, body, created_at, updated_at | review_comment_id | review_id -> review.review_id | idx_review_comment_review_id | body not null |
| review_vote | review_vote_id, review_id, user_id, helpful, voted_at | review_vote_id | review_id -> review.review_id | unique(review_id, user_id) | helpful boolean not null |
| review_report | review_report_id, review_id, reporter_id, reason, status, reported_at, resolved_at | review_report_id | review_id -> review.review_id | idx_review_report_review_id, idx_review_report_status | status check |
| review_moderation_action | moderation_action_id, review_id, moderator_id, action_type, reason, action_at | moderation_action_id | review_id -> review.review_id | idx_review_moderation_action_review_id | action_type not null |
| review_summary | review_summary_id, product_id, average_rating, review_count, last_updated | review_summary_id | - | unique(product_id), idx_review_summary_product_id | average_rating between 1 and 5 |
| review_audit_log | audit_id, entity_name, entity_id, action_type, changed_by, changed_at, old_data, new_data | audit_id | - | idx_review_audit_log_entity, idx_review_audit_log_changed_at | append-only |

## Scalability Notes

- Use UUID primary keys for horizontal scalability.
- Separate schemas by service to support independent deployment and migration.
- Index all FK columns and high-cardinality query columns.
- Keep audit tables append-only and partition by month when data grows.
- Use read replicas for heavy read services such as Product and Review.
- Use Redis for Cart hot state and short-lived session data.
- Use partitioning for Order, Payment, and Tracking tables if volume grows.

## Cross-Service Reference Policy

- `user_id`, `product_id`, `order_id`, `shipment_id`, `payment_intent_id` are stored as UUID references across services.
- No foreign keys are created across schemas.
- Consistency is enforced through application logic and RabbitMQ events.
