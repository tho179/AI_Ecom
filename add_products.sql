-- Insert 50+ more products
INSERT INTO product_svc.product (product_id, brand_id, category_id, sku, name, description, status, base_price_amount, base_price_currency, created_at, updated_at)
VALUES
-- Điện thoại
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-APP-NEW-001', 'iPhone 15', 'iPhone 15 với màn hình OLED 6.1 inch', 'ACTIVE', 28000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-APP-NEW-002', 'iPhone 15 Plus', 'iPhone 15 Plus với pin lâu hơn', 'ACTIVE', 32000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-SAM-NEW-001', 'Samsung Galaxy S24', 'Flagship Samsung 2024 với AI tích hợp', 'ACTIVE', 28000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-SAM-NEW-002', 'Samsung Galaxy A54', 'Điện thoại tầm trung Samsung', 'ACTIVE', 9000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-ASU-NEW-001', 'Asus ROG Phone 8', 'Flagship gaming Asus', 'ACTIVE', 25000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-SAM-NEW-003', 'Samsung Galaxy Z Flip 5', 'Điện thoại gập ngang', 'ACTIVE', 35000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-APP-NEW-003', 'iPhone 13', 'iPhone 13 cũ nhưng còn mới', 'ACTIVE', 15000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-SAM-NEW-004', 'Samsung Galaxy A14', 'Điện thoại entry-level Samsung', 'ACTIVE', 5000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', 'fc5058b9-06d7-4a0e-8e16-1f5eed515f7b', 'SKU-ASU-NEW-002', 'Asus ZenFone 10', 'Smartphone compact Asus', 'ACTIVE', 12000000, 'VND', now(), now()),

-- Laptop
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-APP-NEW-004', 'MacBook Pro M4', 'MacBook Pro 14 inch với chip M4', 'ACTIVE', 75000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-APP-NEW-005', 'MacBook Pro M4 Max', 'MacBook Pro 16 inch M4 Max hiệu năng cao', 'ACTIVE', 95000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-APP-NEW-006', 'MacBook Air M3 Pro', 'MacBook Air M3 Pro giá rẻ hơn', 'ACTIVE', 45000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-SAM-NEW-005', 'Samsung Galaxy Book 4', 'Laptop Samsung chạy Windows 11', 'ACTIVE', 30000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-ASU-NEW-003', 'Asus Vivobook Pro', 'Laptop Asus chuyên đồ họa', 'ACTIVE', 35000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-ASU-NEW-004', 'Asus TUF Gaming A16', 'Laptop gaming Asus hiệu năng cao', 'ACTIVE', 55000000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-SON-NEW-001', 'Sony VAIO SX14', 'Ultrabook Sony nhẹ và mỏng', 'ACTIVE', 28000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-SAM-NEW-006', 'Samsung Galaxy Book 3 Pro', 'Laptop Samsung chuyên nghiệp', 'ACTIVE', 40000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', 'fa21ebae-4bf8-4937-87c0-8a53166c2cd5', 'SKU-ASU-NEW-005', 'Asus ExpertBook', 'Laptop doanh nhân Asus', 'ACTIVE', 28000000, 'VND', now(), now()),

-- Phụ kiện
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-APP-NEW-007', 'AirPods Pro 2', 'Tai nghe AirPods Pro thế hệ 2', 'ACTIVE', 5500000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-APP-NEW-008', 'AirPods Max', 'Tai nghe chụp tai Apple AirPods Max', 'ACTIVE', 11000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-SAM-NEW-007', 'Samsung Galaxy Buds 3 Pro', 'Tai nghe true wireless Samsung', 'ACTIVE', 4500000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-SON-NEW-002', 'Sony LinkBuds S', 'Tai nghe nhỏ gọn Sony', 'ACTIVE', 3500000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-LOG-NEW-001', 'Logitech Brio 100', 'Webcam FHD Logitech', 'ACTIVE', 1500000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-LOG-NEW-002', 'Logitech Logi Dock', 'Bàn phím + Hub USB Logitech', 'ACTIVE', 3000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-ASU-NEW-006', 'Asus ROG Strix Scope II', 'Bàn phím cơ RGB Asus', 'ACTIVE', 5000000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-SON-NEW-003', 'Sony UWP-D', 'Micro không dây chuyên nghiệp Sony', 'ACTIVE', 12000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-SAM-NEW-008', 'Samsung Galaxy Buds 2', 'Tai nghe true wireless Samsung 2', 'ACTIVE', 3000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-APP-NEW-009', 'Apple Magic Mouse', 'Chuột cảm ứng Apple', 'ACTIVE', 3000000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-LOG-NEW-003', 'Logitech MX Master 2S', 'Chuột không dây Logitech cũ', 'ACTIVE', 2000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-SAM-NEW-009', 'Samsung Smart Monitor', 'Màn hình thông minh Samsung', 'ACTIVE', 8000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', '721656ed-f584-4bea-899f-79cb5172ec39', 'SKU-ASU-NEW-007', 'Asus PA247CV', 'Màn hình chuyên sắc đẹp Asus', 'ACTIVE', 6000000, 'VND', now(), now()),

-- Thiết bị đeo
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '2d480455-f953-4796-91da-743df146ec01', 'SKU-APP-NEW-010', 'Apple Watch Series 10', 'Apple Watch Series 10 mới nhất', 'ACTIVE', 12000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '2d480455-f953-4796-91da-743df146ec01', 'SKU-APP-NEW-011', 'Apple Watch SE', 'Apple Watch phiên bản rẻ', 'ACTIVE', 6000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '2d480455-f953-4796-91da-743df146ec01', 'SKU-APP-NEW-012', 'Apple Watch Ultra 2', 'Apple Watch chuyên dụng thể thao', 'ACTIVE', 15000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '2d480455-f953-4796-91da-743df146ec01', 'SKU-SAM-NEW-010', 'Samsung Galaxy Watch 7', 'Đồng hồ thông minh Samsung mới', 'ACTIVE', 10000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '2d480455-f953-4796-91da-743df146ec01', 'SKU-SAM-NEW-011', 'Samsung Galaxy Ring', 'Vòng thông minh Samsung', 'ACTIVE', 9000000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '2d480455-f953-4796-91da-743df146ec01', 'SKU-SON-NEW-004', 'Sony SmartBand Talk', 'Vòng đeo tay Sony', 'ACTIVE', 5000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', '2d480455-f953-4796-91da-743df146ec01', 'SKU-ASU-NEW-008', 'Asus VivoWatch 5', 'Đồng hồ thông minh Asus', 'ACTIVE', 8000000, 'VND', now(), now()),
(gen_random_uuid(), 'd8cff08f-6c95-4e5e-ae26-9b9acf0664e9', '2d480455-f953-4796-91da-743df146ec01', 'SKU-SAM-NEW-012', 'Samsung Galaxy Fit 3', 'Vòng đeo tay Samsung giá rẻ', 'ACTIVE', 3000000, 'VND', now(), now()),

-- Âm thanh
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-APP-NEW-013', 'AirPods 4', 'AirPods 4 với chế độ ANC', 'ACTIVE', 3000000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-SON-NEW-005', 'Sony LinkBuds', 'Tai nghe mở tính năng Ambient', 'ACTIVE', 2800000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-SON-NEW-006', 'Sony WH-CH720N', 'Tai nghe chụp tai chống ồn Sony', 'ACTIVE', 4000000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-ASU-NEW-009', 'Asus ROG Cetra', 'Tai nghe gaming Asus', 'ACTIVE', 3500000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-LOG-NEW-004', 'Logitech G435', 'Headset gaming không dây Logitech', 'ACTIVE', 2000000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-LOG-NEW-005', 'Logitech Blue Yeti', 'Micro USB chuyên đọc lạ Logitech', 'ACTIVE', 3500000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-SON-NEW-007', 'Sony WH-XB910N', 'Headphone chống ồn EXTRA BASS', 'ACTIVE', 5500000, 'VND', now(), now()),
(gen_random_uuid(), '36495e9f-c570-4424-879c-bf45ccf2cea9', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-SON-NEW-008', 'Sony Bravia LED K-65XR80', 'TV LED 4K Sony', 'ACTIVE', 45000000, 'VND', now(), now()),
(gen_random_uuid(), 'c919264e-3d39-4400-b2c0-2adf901b5bbf', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-LOG-NEW-006', 'Logitech K480', 'Bàn phím Bluetooth đa thiết bị', 'ACTIVE', 1500000, 'VND', now(), now()),
(gen_random_uuid(), 'fb7ec875-d4f3-4436-83aa-d8844c0d1d01', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-ASU-NEW-010', 'Asus ROG Spatha', 'Chuột gaming 12 nút Asus', 'ACTIVE', 4000000, 'VND', now(), now()),
(gen_random_uuid(), '858f4932-275f-4b21-86ef-c8f6a7699293', '175e16eb-5146-4ab9-8c98-0be14d267029', 'SKU-APP-NEW-014', 'Apple Magic Keyboard', 'Bàn phím không dây Apple', 'ACTIVE', 4500000, 'VND', now(), now());

-- Check total products
SELECT COUNT(*) as total_products FROM product_svc.product;
