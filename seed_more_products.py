#!/usr/bin/env python3
"""Add more products to the database."""

import asyncio
import uuid
from decimal import Decimal
from datetime import datetime

import asyncpg

# Database connection
DATABASE_URL = "postgresql://ai_ecommerce:ai_ecommerce@localhost:5432/ai_ecommerce"

# Categories mapping
CATEGORIES = {
    "dien-thoai": "fc5058b9-06d7-4a0e-8e16-1f5eed515f7b",  # Điện thoại
    "laptop": "fa21ebae-4bf8-4937-87c0-8a53166c2cd5",      # Laptop
    "phu-kien": "721656ed-f584-4bea-899f-79cb5172ec39",    # Phụ kiện
    "thiet-bi-deo": "2d480455-f953-4796-91da-743df146ec01", # Thiết bị đeo
    "am-thanh": "175e16eb-5146-4ab9-8c98-0be14d267029",    # Âm thanh
}

# Brands mapping
BRANDS = {
    "Apple": "858f4932-275f-4b21-86ef-c8f6a7699293",
    "Samsung": "d8cff08f-6c95-4e5e-ae26-9b9acf0664e9",
    "Sony": "36495e9f-c570-4424-879c-bf45ccf2cea9",
    "Asus": "fb7ec875-d4f3-4436-83aa-d8844c0d1d01",
    "Logitech": "c919264e-3d39-4400-b2c0-2adf901b5bbf",
}

# Product data: (name, brand, category, price_vnd, description)
MORE_PRODUCTS = [
    # Điện thoại
    ("iPhone 15", "Apple", "dien-thoai", 28000000, "iPhone 15 với màn hình OLED 6.1 inch"),
    ("iPhone 15 Plus", "Apple", "dien-thoai", 32000000, "iPhone 15 Plus với pin lâu hơn"),
    ("Samsung Galaxy S24", "Samsung", "dien-thoai", 28000000, "Flagship Samsung 2024 với AI tích hợp"),
    ("Samsung Galaxy A54", "Samsung", "dien-thoai", 9000000, "Điện thoại tầm trung Samsung"),
    ("Asus ROG Phone 8", "Asus", "dien-thoai", 25000000, "Flagship gaming Asus"),
    ("Samsung Galaxy Z Flip 5", "Samsung", "dien-thoai", 35000000, "Điện thoại gập ngang"),
    
    # Laptop
    ("MacBook Pro M4", "Apple", "laptop", 75000000, "MacBook Pro 14 inch với chip M4"),
    ("MacBook Pro M4 Max", "Apple", "laptop", 95000000, "MacBook Pro 16 inch M4 Max hiệu năng cao"),
    ("MacBook Air M3 Pro", "Apple", "laptop", 45000000, "MacBook Air M3 Pro giá rẻ hơn"),
    ("Samsung Galaxy Book 4", "Samsung", "laptop", 30000000, "Laptop Samsung chạy Windows 11"),
    ("Asus Vivobook Pro", "Asus", "laptop", 35000000, "Laptop Asus chuyên đồ họa"),
    ("Asus TUF Gaming A16", "Asus", "laptop", 55000000, "Laptop gaming Asus hiệu năng cao"),
    ("Sony VAIO SX14", "Sony", "laptop", 28000000, "Ultrabook Sony nhẹ và mỏng"),
    
    # Phụ kiện
    ("AirPods Pro 2", "Apple", "phu-kien", 5500000, "Tai nghe AirPods Pro thế hệ 2"),
    ("AirPods Max", "Apple", "phu-kien", 11000000, "Tai nghe chụp tai Apple AirPods Max"),
    ("Samsung Galaxy Buds 3 Pro", "Samsung", "phu-kien", 4500000, "Tai nghe true wireless Samsung"),
    ("Sony LinkBuds S", "Sony", "phu-kien", 3500000, "Tai nghe nhỏ gọn Sony"),
    ("Logitech Brio 100", "Logitech", "phu-kien", 1500000, "Webcam FHD Logitech"),
    ("Logitech Logi Dock", "Logitech", "phu-kien", 3000000, "Bàn phím + Hub USB Logitech"),
    ("Asus ROG Strix Scope II", "Asus", "phu-kien", 5000000, "Bàn phím cơ RGB Asus"),
    ("Sony UWP-D", "Sony", "phu-kien", 12000000, "Micro không dây chuyên nghiệp Sony"),
    
    # Thiết bị đeo
    ("Apple Watch Series 10", "Apple", "thiet-bi-deo", 12000000, "Apple Watch Series 10 mới nhất"),
    ("Apple Watch SE", "Apple", "thiet-bi-deo", 6000000, "Apple Watch phiên bản rẻ"),
    ("Apple Watch Ultra 2", "Apple", "thiet-bi-deo", 15000000, "Apple Watch chuyên dụng thể thao"),
    ("Samsung Galaxy Watch 7", "Samsung", "thiet-bi-deo", 10000000, "Đồng hồ thông minh Samsung mới"),
    ("Samsung Galaxy Ring", "Samsung", "thiet-bi-deo", 9000000, "Vòng thông minh Samsung"),
    ("Sony SmartBand Talk", "Sony", "thiet-bi-deo", 5000000, "Vòng đeo tay Sony"),
    
    # Âm thanh
    ("AirPods 4", "Apple", "am-thanh", 3000000, "AirPods 4 với chế độ ANC"),
    ("Sony LinkBuds", "Sony", "am-thanh", 2800000, "Tai nghe mở tính năng Ambient"),
    ("Sony WH-CH720N", "Sony", "am-thanh", 4000000, "Tai nghe chụp tai chống ồn Sony"),
    ("Asus ROG Cetra", "Asus", "am-thanh", 3500000, "Tai nghe gaming Asus"),
    ("Logitech G435", "Logitech", "am-thanh", 2000000, "Headset gaming không dây Logitech"),
    ("Logitech Blue Yeti", "Logitech", "am-thanh", 3500000, "Micro USB chuyên đọc lạ Logitech"),
    
    # Thêm nhiều sản phẩm khác
    ("Samsung Galaxy Buds 2", "Samsung", "phu-kien", 3000000, "Tai nghe true wireless Samsung 2"),
    ("Asus VivoWatch 5", "Asus", "thiet-bi-deo", 8000000, "Đồng hồ thông minh Asus"),
    ("MacBook Air M2 2024", "Apple", "laptop", 32000000, "MacBook Air M2 màu mới 2024"),
    ("Samsung Galaxy S23", "Samsung", "dien-thoai", 18000000, "Flagship Samsung thế hệ cũ"),
    ("Sony WH-1000XM4", "Sony", "am-thanh", 7500000, "Tai nghe chụp tai chống ồn Sony"),
    ("Logitech MX Master 2S", "Logitech", "phu-kien", 2000000, "Chuột không dây Logitech cũ"),
    ("Apple Magic Mouse", "Apple", "phu-kien", 3000000, "Chuột cảm ứng Apple"),
    ("Samsung Smart Monitor", "Samsung", "phu-kien", 8000000, "Màn hình thông minh Samsung"),
    ("Sony Bravia LED K-65XR80", "Sony", "am-thanh", 45000000, "TV LED 4K Sony"),
    ("Asus PA247CV", "Asus", "phu-kien", 6000000, "Màn hình chuyên sắc đẹp Asus"),
    
    # Sản phẩm di động
    ("iPhone 13", "Apple", "dien-thoai", 15000000, "iPhone 13 cũ nhưng còn mới"),
    ("Samsung Galaxy A14", "Samsung", "dien-thoai", 5000000, "Điện thoại entry-level Samsung"),
    ("Asus ZenFone 10", "Asus", "dien-thoai", 12000000, "Smartphone compact Asus"),
    
    # Laptop thêm
    ("Samsung Galaxy Book 3 Pro", "Samsung", "laptop", 40000000, "Laptop Samsung chuyên nghiệp"),
    ("Asus ExpertBook", "Asus", "laptop", 28000000, "Laptop doanh nhân Asus"),
    
    # Phụ kiện chi tiết
    ("Sony WH-XB910N", "Sony", "am-thanh", 5500000, "Headphone chống ồn EXTRA BASS"),
    ("Logitech K480", "Logitech", "phu-kien", 1500000, "Bàn phím Bluetooth đa thiết bị"),
    ("Asus ROG Spatha", "Asus", "phu-kien", 4000000, "Chuột gaming 12 nút Asus"),
    ("Apple Magic Keyboard", "Apple", "phu-kien", 4500000, "Bàn phím không dây Apple"),
    ("Samsung Galaxy Fit 3", "Samsung", "thiet-bi-deo", 3000000, "Vòng đeo tay Samsung giá rẻ"),
]


async def seed_products():
    """Seed additional products to the database."""
    # Connect to database
    conn = await asyncpg.connect(DATABASE_URL)
    
    try:
        total_inserted = 0
        failed = 0
        
        for i, (name, brand_name, category_slug, price_vnd, description) in enumerate(MORE_PRODUCTS, start=1):
            try:
                brand_id = BRANDS.get(brand_name)
                category_id = CATEGORIES.get(category_slug)
                
                if not brand_id or not category_id:
                    print(f"❌ Product {i}: Missing brand or category - {name}")
                    failed += 1
                    continue
                
                # Generate SKU
                sku = f"SKU-{brand_name[:3].upper()}-{5000 + i:04d}"
                product_id = str(uuid.uuid4())
                
                # Insert product
                await conn.execute(
                    """
                    INSERT INTO product_svc.product 
                    (product_id, brand_id, category_id, sku, name, description, status, 
                     base_price_amount, base_price_currency, created_at, updated_at)
                    VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11)
                    """,
                    product_id, brand_id, category_id, sku, name, description, "ACTIVE",
                    Decimal(str(price_vnd)), "VND", datetime.utcnow(), datetime.utcnow()
                )
                
                print(f"✅ Product {i}: {name} ({price_vnd:,} VND)")
                total_inserted += 1
                
            except Exception as e:
                print(f"❌ Product {i} failed: {name} - {str(e)}")
                failed += 1
        
        print(f"\n📊 Summary:")
        print(f"   Total inserted: {total_inserted}")
        print(f"   Failed: {failed}")
        
        # Verify total count
        total = await conn.fetchval("SELECT COUNT(*) FROM product_svc.product")
        print(f"   Total products in database: {total}")
        
    finally:
        await conn.close()


if __name__ == "__main__":
    print("🚀 Starting to seed more products...\n")
    asyncio.run(seed_products())
    print("\n✨ Done!")
