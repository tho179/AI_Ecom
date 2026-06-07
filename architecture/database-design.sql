BEGIN;

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE SCHEMA IF NOT EXISTS user_svc;
CREATE SCHEMA IF NOT EXISTS product_svc;
CREATE SCHEMA IF NOT EXISTS cart_svc;
CREATE SCHEMA IF NOT EXISTS order_svc;
CREATE SCHEMA IF NOT EXISTS payment_svc;
CREATE SCHEMA IF NOT EXISTS shipping_svc;
CREATE SCHEMA IF NOT EXISTS review_svc;

-- =========================
-- USER SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS user_svc.user_account (
    user_account_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_user_account_email UNIQUE (email),
    CONSTRAINT ck_user_account_status CHECK (status IN ('ACTIVE', 'LOCKED', 'DISABLED'))
);

CREATE TABLE IF NOT EXISTS user_svc.user_profile (
    profile_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_account_id UUID NOT NULL,
    full_name TEXT NOT NULL,
    avatar_url TEXT,
    date_of_birth DATE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_user_profile_user_account UNIQUE (user_account_id),
    CONSTRAINT fk_user_profile_user_account FOREIGN KEY (user_account_id)
        REFERENCES user_svc.user_account (user_account_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_user_profile_user_account_id ON user_svc.user_profile (user_account_id);

CREATE TABLE IF NOT EXISTS user_svc.user_address (
    address_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_account_id UUID NOT NULL,
    label TEXT NOT NULL,
    recipient_name TEXT NOT NULL,
    line1 TEXT NOT NULL,
    line2 TEXT,
    city TEXT NOT NULL,
    state TEXT,
    postal_code TEXT NOT NULL,
    country_code CHAR(2) NOT NULL,
    phone_number TEXT,
    is_default BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_user_address_user_account FOREIGN KEY (user_account_id)
        REFERENCES user_svc.user_account (user_account_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_user_address_label UNIQUE (user_account_id, label)
);
CREATE INDEX IF NOT EXISTS idx_user_address_user_account_id ON user_svc.user_address (user_account_id);
CREATE INDEX IF NOT EXISTS idx_user_address_default ON user_svc.user_address (user_account_id, is_default);

CREATE TABLE IF NOT EXISTS user_svc.user_preference (
    preference_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_account_id UUID NOT NULL,
    preferred_language TEXT NOT NULL DEFAULT 'en',
    preferred_currency TEXT NOT NULL DEFAULT 'USD',
    marketing_opt_in BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_user_preference_user_account UNIQUE (user_account_id),
    CONSTRAINT fk_user_preference_user_account FOREIGN KEY (user_account_id)
        REFERENCES user_svc.user_account (user_account_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_user_preference_user_account_id ON user_svc.user_preference (user_account_id);

CREATE TABLE IF NOT EXISTS user_svc.user_session (
    session_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_account_id UUID NOT NULL,
    refresh_token_hash TEXT NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    revoked_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_user_session_user_account FOREIGN KEY (user_account_id)
        REFERENCES user_svc.user_account (user_account_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_user_session_user_account_id ON user_svc.user_session (user_account_id);
CREATE INDEX IF NOT EXISTS idx_user_session_expires_at ON user_svc.user_session (expires_at);
CREATE UNIQUE INDEX IF NOT EXISTS uq_user_session_refresh_token_hash ON user_svc.user_session (refresh_token_hash);

CREATE TABLE IF NOT EXISTS user_svc.user_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_user_audit_log_entity ON user_svc.user_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_user_audit_log_changed_at ON user_svc.user_audit_log (changed_at DESC);

-- =========================
-- PRODUCT SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS product_svc.brand (
    brand_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    logo_url TEXT,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_brand_name UNIQUE (name)
);
CREATE INDEX IF NOT EXISTS idx_brand_active ON product_svc.brand (active);

CREATE TABLE IF NOT EXISTS product_svc.category (
    category_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    parent_category_id UUID,
    name TEXT NOT NULL,
    slug TEXT NOT NULL,
    description TEXT,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_category_slug UNIQUE (slug),
    CONSTRAINT fk_category_parent FOREIGN KEY (parent_category_id)
        REFERENCES product_svc.category (category_id)
        ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS idx_category_parent_category_id ON product_svc.category (parent_category_id);

CREATE TABLE IF NOT EXISTS product_svc.product (
    product_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    brand_id UUID NOT NULL,
    category_id UUID NOT NULL,
    sku TEXT NOT NULL,
    name TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'DRAFT',
    base_price_amount NUMERIC(18,2) NOT NULL,
    base_price_currency TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_product_sku UNIQUE (sku),
    CONSTRAINT fk_product_brand FOREIGN KEY (brand_id)
        REFERENCES product_svc.brand (brand_id)
        ON DELETE RESTRICT,
    CONSTRAINT fk_product_category FOREIGN KEY (category_id)
        REFERENCES product_svc.category (category_id)
        ON DELETE RESTRICT,
    CONSTRAINT ck_product_status CHECK (status IN ('DRAFT', 'ACTIVE', 'INACTIVE', 'ARCHIVED')),
    CONSTRAINT ck_product_price CHECK (base_price_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_product_brand_id ON product_svc.product (brand_id);
CREATE INDEX IF NOT EXISTS idx_product_category_id ON product_svc.product (category_id);
CREATE INDEX IF NOT EXISTS idx_product_status ON product_svc.product (status);

CREATE TABLE IF NOT EXISTS product_svc.product_variant (
    variant_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    variant_sku TEXT NOT NULL,
    color TEXT,
    size TEXT,
    price_delta_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    price_delta_currency TEXT NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_product_variant_sku UNIQUE (variant_sku),
    CONSTRAINT fk_product_variant_product FOREIGN KEY (product_id)
        REFERENCES product_svc.product (product_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_product_variant_price_delta CHECK (price_delta_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_product_variant_product_id ON product_svc.product_variant (product_id);

CREATE TABLE IF NOT EXISTS product_svc.product_attribute (
    attribute_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    attribute_key TEXT NOT NULL,
    attribute_value TEXT NOT NULL,
    value_type TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_product_attribute_product FOREIGN KEY (product_id)
        REFERENCES product_svc.product (product_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_product_attribute_key UNIQUE (product_id, attribute_key)
);
CREATE INDEX IF NOT EXISTS idx_product_attribute_product_id ON product_svc.product_attribute (product_id);
CREATE INDEX IF NOT EXISTS idx_product_attribute_key ON product_svc.product_attribute (attribute_key);

CREATE TABLE IF NOT EXISTS product_svc.product_image (
    image_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    image_url TEXT NOT NULL,
    alt_text TEXT,
    sort_order INT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_product_image_product FOREIGN KEY (product_id)
        REFERENCES product_svc.product (product_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_product_image_sort UNIQUE (product_id, sort_order)
);
CREATE INDEX IF NOT EXISTS idx_product_image_product_id ON product_svc.product_image (product_id);

CREATE TABLE IF NOT EXISTS product_svc.inventory_item (
    inventory_item_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    warehouse_code TEXT NOT NULL,
    available_qty INT NOT NULL DEFAULT 0,
    reserved_qty INT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_inventory_item_product FOREIGN KEY (product_id)
        REFERENCES product_svc.product (product_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_inventory_item_qty CHECK (available_qty >= 0 AND reserved_qty >= 0),
    CONSTRAINT uq_inventory_item_warehouse UNIQUE (product_id, warehouse_code)
);
CREATE INDEX IF NOT EXISTS idx_inventory_item_product_id ON product_svc.inventory_item (product_id);
CREATE INDEX IF NOT EXISTS idx_inventory_item_warehouse_code ON product_svc.inventory_item (warehouse_code);

CREATE TABLE IF NOT EXISTS product_svc.product_price_history (
    price_history_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    old_price_amount NUMERIC(18,2) NOT NULL,
    old_price_currency TEXT NOT NULL,
    new_price_amount NUMERIC(18,2) NOT NULL,
    new_price_currency TEXT NOT NULL,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    changed_by UUID,
    CONSTRAINT fk_product_price_history_product FOREIGN KEY (product_id)
        REFERENCES product_svc.product (product_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_product_price_history_amount CHECK (old_price_amount >= 0 AND new_price_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_product_price_history_product_id ON product_svc.product_price_history (product_id);
CREATE INDEX IF NOT EXISTS idx_product_price_history_changed_at ON product_svc.product_price_history (changed_at DESC);

CREATE TABLE IF NOT EXISTS product_svc.product_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_product_audit_log_entity ON product_svc.product_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_product_audit_log_changed_at ON product_svc.product_audit_log (changed_at DESC);

-- =========================
-- CART SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS cart_svc.cart (
    cart_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    status TEXT NOT NULL DEFAULT 'ACTIVE',
    currency TEXT NOT NULL,
    expires_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_cart_active_user UNIQUE (user_id),
    CONSTRAINT ck_cart_status CHECK (status IN ('ACTIVE', 'CHECKED_OUT', 'ABANDONED', 'EXPIRED'))
);
CREATE INDEX IF NOT EXISTS idx_cart_user_id ON cart_svc.cart (user_id);
CREATE INDEX IF NOT EXISTS idx_cart_status ON cart_svc.cart (status);

CREATE TABLE IF NOT EXISTS cart_svc.cart_item (
    cart_item_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cart_id UUID NOT NULL,
    product_id UUID NOT NULL,
    variant_id UUID,
    quantity INT NOT NULL,
    unit_price_amount NUMERIC(18,2) NOT NULL,
    unit_price_currency TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_cart_item_cart FOREIGN KEY (cart_id)
        REFERENCES cart_svc.cart (cart_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_cart_item_quantity CHECK (quantity > 0),
    CONSTRAINT uq_cart_item_identity UNIQUE (cart_id, product_id, variant_id)
);
CREATE INDEX IF NOT EXISTS idx_cart_item_cart_id ON cart_svc.cart_item (cart_id);
CREATE INDEX IF NOT EXISTS idx_cart_item_product_id ON cart_svc.cart_item (product_id);

CREATE TABLE IF NOT EXISTS cart_svc.cart_coupon (
    cart_coupon_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cart_id UUID NOT NULL,
    coupon_code TEXT NOT NULL,
    discount_amount NUMERIC(18,2) NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_cart_coupon_cart FOREIGN KEY (cart_id)
        REFERENCES cart_svc.cart (cart_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_cart_coupon_code UNIQUE (cart_id, coupon_code),
    CONSTRAINT ck_cart_coupon_discount CHECK (discount_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_cart_coupon_cart_id ON cart_svc.cart_coupon (cart_id);

CREATE TABLE IF NOT EXISTS cart_svc.cart_pricing_snapshot (
    pricing_snapshot_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    cart_id UUID NOT NULL,
    subtotal_amount NUMERIC(18,2) NOT NULL,
    tax_amount NUMERIC(18,2) NOT NULL,
    shipping_amount NUMERIC(18,2) NOT NULL,
    total_amount NUMERIC(18,2) NOT NULL,
    calculated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_cart_pricing_snapshot_cart FOREIGN KEY (cart_id)
        REFERENCES cart_svc.cart (cart_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_cart_pricing_snapshot_cart UNIQUE (cart_id),
    CONSTRAINT ck_cart_pricing_snapshot_amount CHECK (subtotal_amount >= 0 AND tax_amount >= 0 AND shipping_amount >= 0 AND total_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_cart_pricing_snapshot_cart_id ON cart_svc.cart_pricing_snapshot (cart_id);

CREATE TABLE IF NOT EXISTS cart_svc.cart_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_cart_audit_log_entity ON cart_svc.cart_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_cart_audit_log_changed_at ON cart_svc.cart_audit_log (changed_at DESC);

-- =========================
-- ORDER SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS order_svc.order_header (
    order_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_number TEXT NOT NULL,
    user_id UUID NOT NULL,
    cart_id UUID,
    status TEXT NOT NULL DEFAULT 'PENDING',
    subtotal_amount NUMERIC(18,2) NOT NULL,
    tax_amount NUMERIC(18,2) NOT NULL,
    shipping_amount NUMERIC(18,2) NOT NULL,
    total_amount NUMERIC(18,2) NOT NULL,
    placed_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_order_header_order_number UNIQUE (order_number),
    CONSTRAINT ck_order_header_status CHECK (status IN ('PENDING', 'PAID', 'PROCESSING', 'SHIPPED', 'COMPLETED', 'CANCELLED', 'RETURNED')),
    CONSTRAINT ck_order_header_amount CHECK (subtotal_amount >= 0 AND tax_amount >= 0 AND shipping_amount >= 0 AND total_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_order_header_user_id ON order_svc.order_header (user_id);
CREATE INDEX IF NOT EXISTS idx_order_header_status ON order_svc.order_header (status);
CREATE INDEX IF NOT EXISTS idx_order_header_placed_at ON order_svc.order_header (placed_at DESC);

CREATE TABLE IF NOT EXISTS order_svc.order_line (
    order_line_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    product_id UUID NOT NULL,
    variant_id UUID,
    quantity INT NOT NULL,
    unit_price_amount NUMERIC(18,2) NOT NULL,
    unit_price_currency TEXT NOT NULL,
    line_total_amount NUMERIC(18,2) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_order_line_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_order_line_quantity CHECK (quantity > 0),
    CONSTRAINT ck_order_line_amount CHECK (line_total_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_order_line_order_id ON order_svc.order_line (order_id);
CREATE INDEX IF NOT EXISTS idx_order_line_product_id ON order_svc.order_line (product_id);

CREATE TABLE IF NOT EXISTS order_svc.order_address (
    order_address_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    recipient_name TEXT NOT NULL,
    line1 TEXT NOT NULL,
    line2 TEXT,
    city TEXT NOT NULL,
    state TEXT,
    postal_code TEXT NOT NULL,
    country_code CHAR(2) NOT NULL,
    phone_number TEXT,
    CONSTRAINT fk_order_address_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_order_address_order UNIQUE (order_id)
);

CREATE TABLE IF NOT EXISTS order_svc.order_payment_ref (
    order_payment_ref_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    payment_intent_id UUID NOT NULL,
    payment_status TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_order_payment_ref_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_order_payment_ref_order UNIQUE (order_id),
    CONSTRAINT uq_order_payment_ref_payment_intent UNIQUE (payment_intent_id)
);
CREATE INDEX IF NOT EXISTS idx_order_payment_ref_payment_intent_id ON order_svc.order_payment_ref (payment_intent_id);

CREATE TABLE IF NOT EXISTS order_svc.order_shipment_ref (
    order_shipment_ref_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    shipment_id UUID NOT NULL,
    shipment_status TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_order_shipment_ref_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_order_shipment_ref_order UNIQUE (order_id),
    CONSTRAINT uq_order_shipment_ref_shipment UNIQUE (shipment_id)
);
CREATE INDEX IF NOT EXISTS idx_order_shipment_ref_shipment_id ON order_svc.order_shipment_ref (shipment_id);

CREATE TABLE IF NOT EXISTS order_svc.order_status_history (
    history_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    from_status TEXT NOT NULL,
    to_status TEXT NOT NULL,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    changed_by UUID,
    CONSTRAINT fk_order_status_history_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_order_status_history_transition CHECK (from_status <> to_status)
);
CREATE INDEX IF NOT EXISTS idx_order_status_history_order_id ON order_svc.order_status_history (order_id);
CREATE INDEX IF NOT EXISTS idx_order_status_history_changed_at ON order_svc.order_status_history (changed_at DESC);

CREATE TABLE IF NOT EXISTS order_svc.return_request (
    return_request_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    reason TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'REQUESTED',
    requested_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    resolved_at TIMESTAMPTZ,
    CONSTRAINT fk_return_request_order FOREIGN KEY (order_id)
        REFERENCES order_svc.order_header (order_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_return_request_status CHECK (status IN ('REQUESTED', 'APPROVED', 'REJECTED', 'PICKED_UP', 'COMPLETED'))
);
CREATE INDEX IF NOT EXISTS idx_return_request_order_id ON order_svc.return_request (order_id);
CREATE INDEX IF NOT EXISTS idx_return_request_status ON order_svc.return_request (status);

CREATE TABLE IF NOT EXISTS order_svc.order_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_order_audit_log_entity ON order_svc.order_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_order_audit_log_changed_at ON order_svc.order_audit_log (changed_at DESC);

-- =========================
-- PAYMENT SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS payment_svc.payment_intent (
    payment_intent_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    user_id UUID NOT NULL,
    amount NUMERIC(18,2) NOT NULL,
    currency TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING',
    provider_name TEXT,
    idempotency_key TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_payment_intent_idempotency UNIQUE (idempotency_key),
    CONSTRAINT ck_payment_intent_amount CHECK (amount > 0),
    CONSTRAINT ck_payment_intent_status CHECK (status IN ('PENDING', 'AUTHORIZED', 'CAPTURED', 'FAILED', 'REFUNDED', 'CANCELLED'))
);
CREATE INDEX IF NOT EXISTS idx_payment_intent_order_id ON payment_svc.payment_intent (order_id);
CREATE INDEX IF NOT EXISTS idx_payment_intent_status ON payment_svc.payment_intent (status);

CREATE TABLE IF NOT EXISTS payment_svc.payment_transaction (
    payment_transaction_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    payment_intent_id UUID NOT NULL,
    provider_transaction_id TEXT NOT NULL,
    transaction_type TEXT NOT NULL,
    amount NUMERIC(18,2) NOT NULL,
    currency TEXT NOT NULL,
    status TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_payment_transaction_intent FOREIGN KEY (payment_intent_id)
        REFERENCES payment_svc.payment_intent (payment_intent_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_payment_transaction_provider UNIQUE (provider_transaction_id),
    CONSTRAINT ck_payment_transaction_amount CHECK (amount > 0)
);
CREATE INDEX IF NOT EXISTS idx_payment_transaction_payment_intent_id ON payment_svc.payment_transaction (payment_intent_id);

CREATE TABLE IF NOT EXISTS payment_svc.refund_request (
    refund_request_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    payment_intent_id UUID NOT NULL,
    amount NUMERIC(18,2) NOT NULL,
    currency TEXT NOT NULL,
    reason TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'REQUESTED',
    requested_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    resolved_at TIMESTAMPTZ,
    CONSTRAINT fk_refund_request_intent FOREIGN KEY (payment_intent_id)
        REFERENCES payment_svc.payment_intent (payment_intent_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_refund_request_amount CHECK (amount > 0),
    CONSTRAINT ck_refund_request_status CHECK (status IN ('REQUESTED', 'APPROVED', 'REJECTED', 'PROCESSED'))
);
CREATE INDEX IF NOT EXISTS idx_refund_request_payment_intent_id ON payment_svc.refund_request (payment_intent_id);
CREATE INDEX IF NOT EXISTS idx_refund_request_status ON payment_svc.refund_request (status);

CREATE TABLE IF NOT EXISTS payment_svc.payment_method (
    payment_method_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    type TEXT NOT NULL,
    masked_number TEXT NOT NULL,
    expiry_month INT NOT NULL,
    expiry_year INT NOT NULL,
    is_default BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_payment_method_unique UNIQUE (user_id, masked_number),
    CONSTRAINT ck_payment_method_expiry_month CHECK (expiry_month BETWEEN 1 AND 12)
);
CREATE INDEX IF NOT EXISTS idx_payment_method_user_id ON payment_svc.payment_method (user_id);

CREATE TABLE IF NOT EXISTS payment_svc.payment_ledger_entry (
    ledger_entry_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    payment_intent_id UUID NOT NULL,
    entry_type TEXT NOT NULL,
    amount NUMERIC(18,2) NOT NULL,
    currency TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_payment_ledger_entry_intent FOREIGN KEY (payment_intent_id)
        REFERENCES payment_svc.payment_intent (payment_intent_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_payment_ledger_entry_amount CHECK (amount > 0)
);
CREATE INDEX IF NOT EXISTS idx_payment_ledger_entry_payment_intent_id ON payment_svc.payment_ledger_entry (payment_intent_id);

CREATE TABLE IF NOT EXISTS payment_svc.payment_reconciliation (
    reconciliation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    provider_name TEXT NOT NULL,
    provider_reference TEXT NOT NULL,
    reconciled_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    matched BOOLEAN NOT NULL DEFAULT FALSE,
    CONSTRAINT uq_payment_reconciliation_provider UNIQUE (provider_name, provider_reference)
);
CREATE INDEX IF NOT EXISTS idx_payment_reconciliation_provider_name ON payment_svc.payment_reconciliation (provider_name);

CREATE TABLE IF NOT EXISTS payment_svc.payment_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_payment_audit_log_entity ON payment_svc.payment_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_payment_audit_log_changed_at ON payment_svc.payment_audit_log (changed_at DESC);

-- =========================
-- SHIPPING SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS shipping_svc.carrier (
    carrier_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    service_level TEXT NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_carrier_name_service UNIQUE (name, service_level)
);
CREATE INDEX IF NOT EXISTS idx_carrier_active ON shipping_svc.carrier (active);

CREATE TABLE IF NOT EXISTS shipping_svc.shipment (
    shipment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL,
    carrier_id UUID NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING',
    tracking_number TEXT NOT NULL,
    shipped_at TIMESTAMPTZ,
    delivered_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_shipment_carrier FOREIGN KEY (carrier_id)
        REFERENCES shipping_svc.carrier (carrier_id)
        ON DELETE RESTRICT,
    CONSTRAINT uq_shipment_tracking_number UNIQUE (tracking_number),
    CONSTRAINT ck_shipment_status CHECK (status IN ('PENDING', 'PACKED', 'IN_TRANSIT', 'DELIVERED', 'FAILED', 'RETURNED'))
);
CREATE INDEX IF NOT EXISTS idx_shipment_order_id ON shipping_svc.shipment (order_id);
CREATE INDEX IF NOT EXISTS idx_shipment_status ON shipping_svc.shipment (status);

CREATE TABLE IF NOT EXISTS shipping_svc.parcel (
    parcel_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    shipment_id UUID NOT NULL,
    weight NUMERIC(10,2) NOT NULL,
    length NUMERIC(10,2) NOT NULL,
    width NUMERIC(10,2) NOT NULL,
    height NUMERIC(10,2) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_parcel_shipment FOREIGN KEY (shipment_id)
        REFERENCES shipping_svc.shipment (shipment_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_parcel_dimensions CHECK (weight > 0 AND length > 0 AND width > 0 AND height > 0)
);
CREATE INDEX IF NOT EXISTS idx_parcel_shipment_id ON shipping_svc.parcel (shipment_id);

CREATE TABLE IF NOT EXISTS shipping_svc.tracking_event (
    tracking_event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    shipment_id UUID NOT NULL,
    tracking_number TEXT NOT NULL,
    event_code TEXT NOT NULL,
    event_description TEXT,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_tracking_event_shipment FOREIGN KEY (shipment_id)
        REFERENCES shipping_svc.shipment (shipment_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_tracking_event_shipment_id ON shipping_svc.tracking_event (shipment_id);
CREATE INDEX IF NOT EXISTS idx_tracking_event_occurred_at ON shipping_svc.tracking_event (occurred_at DESC);

CREATE TABLE IF NOT EXISTS shipping_svc.shipping_label (
    shipping_label_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    shipment_id UUID NOT NULL,
    label_url TEXT NOT NULL,
    generated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    generated_by UUID,
    CONSTRAINT fk_shipping_label_shipment FOREIGN KEY (shipment_id)
        REFERENCES shipping_svc.shipment (shipment_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_shipping_label_shipment UNIQUE (shipment_id)
);

CREATE TABLE IF NOT EXISTS shipping_svc.carrier_rate (
    carrier_rate_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    carrier_id UUID NOT NULL,
    zone_code TEXT NOT NULL,
    price_amount NUMERIC(18,2) NOT NULL,
    price_currency TEXT NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_carrier_rate_carrier FOREIGN KEY (carrier_id)
        REFERENCES shipping_svc.carrier (carrier_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_carrier_rate_zone UNIQUE (carrier_id, zone_code),
    CONSTRAINT ck_carrier_rate_price CHECK (price_amount >= 0)
);
CREATE INDEX IF NOT EXISTS idx_carrier_rate_carrier_id ON shipping_svc.carrier_rate (carrier_id);

CREATE TABLE IF NOT EXISTS shipping_svc.shipment_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_shipment_audit_log_entity ON shipping_svc.shipment_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_shipment_audit_log_changed_at ON shipping_svc.shipment_audit_log (changed_at DESC);

-- =========================
-- REVIEW SERVICE
-- =========================
CREATE TABLE IF NOT EXISTS review_svc.review (
    review_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    user_id UUID NOT NULL,
    rating INT NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PUBLISHED',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT ck_review_rating CHECK (rating BETWEEN 1 AND 5),
    CONSTRAINT ck_review_status CHECK (status IN ('PENDING', 'PUBLISHED', 'HIDDEN', 'REJECTED'))
);
CREATE INDEX IF NOT EXISTS idx_review_product_id ON review_svc.review (product_id);
CREATE INDEX IF NOT EXISTS idx_review_user_id ON review_svc.review (user_id);
CREATE INDEX IF NOT EXISTS idx_review_status ON review_svc.review (status);
CREATE INDEX IF NOT EXISTS idx_review_created_at ON review_svc.review (created_at DESC);

CREATE TABLE IF NOT EXISTS review_svc.review_comment (
    review_comment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    review_id UUID NOT NULL,
    user_id UUID NOT NULL,
    body TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_review_comment_review FOREIGN KEY (review_id)
        REFERENCES review_svc.review (review_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_review_comment_review_id ON review_svc.review_comment (review_id);

CREATE TABLE IF NOT EXISTS review_svc.review_vote (
    review_vote_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    review_id UUID NOT NULL,
    user_id UUID NOT NULL,
    helpful BOOLEAN NOT NULL,
    voted_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_review_vote_review FOREIGN KEY (review_id)
        REFERENCES review_svc.review (review_id)
        ON DELETE CASCADE,
    CONSTRAINT uq_review_vote_unique UNIQUE (review_id, user_id)
);

CREATE TABLE IF NOT EXISTS review_svc.review_report (
    review_report_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    review_id UUID NOT NULL,
    reporter_id UUID NOT NULL,
    reason TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'OPEN',
    reported_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    resolved_at TIMESTAMPTZ,
    CONSTRAINT fk_review_report_review FOREIGN KEY (review_id)
        REFERENCES review_svc.review (review_id)
        ON DELETE CASCADE,
    CONSTRAINT ck_review_report_status CHECK (status IN ('OPEN', 'INVESTIGATING', 'RESOLVED', 'REJECTED'))
);
CREATE INDEX IF NOT EXISTS idx_review_report_review_id ON review_svc.review_report (review_id);
CREATE INDEX IF NOT EXISTS idx_review_report_status ON review_svc.review_report (status);

CREATE TABLE IF NOT EXISTS review_svc.review_moderation_action (
    moderation_action_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    review_id UUID NOT NULL,
    moderator_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    reason TEXT,
    action_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT fk_review_moderation_action_review FOREIGN KEY (review_id)
        REFERENCES review_svc.review (review_id)
        ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_review_moderation_action_review_id ON review_svc.review_moderation_action (review_id);

CREATE TABLE IF NOT EXISTS review_svc.review_summary (
    review_summary_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL,
    average_rating NUMERIC(3,2) NOT NULL,
    review_count INT NOT NULL DEFAULT 0,
    last_updated TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_review_summary_product UNIQUE (product_id),
    CONSTRAINT ck_review_summary_rating CHECK (average_rating BETWEEN 1 AND 5)
);
CREATE INDEX IF NOT EXISTS idx_review_summary_product_id ON review_svc.review_summary (product_id);

CREATE TABLE IF NOT EXISTS review_svc.review_audit_log (
    audit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entity_name TEXT NOT NULL,
    entity_id UUID NOT NULL,
    action_type TEXT NOT NULL,
    changed_by UUID,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    old_data JSONB,
    new_data JSONB
);
CREATE INDEX IF NOT EXISTS idx_review_audit_log_entity ON review_svc.review_audit_log (entity_name, entity_id);
CREATE INDEX IF NOT EXISTS idx_review_audit_log_changed_at ON review_svc.review_audit_log (changed_at DESC);

COMMIT;
