import requests
import random

BASE_URL = "http://localhost/api/v1"

CATEGORIES = [
    {"name": "Điện thoại", "slug": "dien-thoai", "description": "Điện thoại thông minh"},
    {"name": "Laptop", "slug": "laptop", "description": "Máy tính xách tay"},
    {"name": "Phụ kiện", "slug": "phu-kien", "description": "Tai nghe, bàn phím, chuột"},
    {"name": "Thiết bị đeo", "slug": "thiet-bi-deo", "description": "Đồng hồ thông minh"},
    {"name": "Âm thanh", "slug": "am-thanh", "description": "Loa, hệ thống âm thanh"}
]

BRANDS = [
    {"name": "Apple", "slug": "apple", "description": "Apple Inc."},
    {"name": "Samsung", "slug": "samsung", "description": "Samsung Electronics"},
    {"name": "Sony", "slug": "sony", "description": "Sony Corporation"},
    {"name": "Asus", "slug": "asus", "description": "AsusTek Computer Inc."},
    {"name": "Logitech", "slug": "logitech", "description": "Logitech International S.A."}
]

# Generate fake products based on category and brand
PRODUCTS_DATA = [
    ("iPhone 15 Pro Max", "Apple", "Điện thoại", 35000000, "Điện thoại Apple mới nhất", "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80"),
    ("Samsung Galaxy S24 Ultra", "Samsung", "Điện thoại", 32000000, "Điện thoại cao cấp Samsung", "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=800&q=80"),
    ("MacBook Pro M3 16-inch", "Apple", "Laptop", 65000000, "Laptop chip M3 mạnh mẽ", "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&q=80"),
    ("Asus ROG Zephyrus G14", "Asus", "Laptop", 45000000, "Laptop gaming mỏng nhẹ", "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=800&q=80"),
    ("Sony WH-1000XM5", "Sony", "Phụ kiện", 8000000, "Tai nghe chống ồn đỉnh cao", "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=800&q=80"),
    ("Apple Watch Series 9", "Apple", "Thiết bị đeo", 11000000, "Đồng hồ thông minh Apple", "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?w=800&q=80"),
    ("Samsung Galaxy Watch 6", "Samsung", "Thiết bị đeo", 8500000, "Đồng hồ thông minh Samsung", "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=800&q=80"),
    ("Loa Sony SRS-XB43", "Sony", "Âm thanh", 4500000, "Loa bluetooth EXTRA BASS", "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&q=80"),
    ("Chuột Logitech MX Master 3S", "Logitech", "Phụ kiện", 2500000, "Chuột không dây cao cấp", "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=800&q=80"),
    ("Bàn phím cơ Asus ROG Azoth", "Asus", "Phụ kiện", 6000000, "Bàn phím cơ không dây", "https://images.unsplash.com/photo-1595225476474-87563907a212?w=800&q=80"),
    ("iPhone 14", "Apple", "Điện thoại", 20000000, "Điện thoại Apple iPhone 14", "https://images.unsplash.com/photo-1605236453806-6ff36851218e?w=800&q=80"),
    ("Samsung Galaxy Z Fold 5", "Samsung", "Điện thoại", 40000000, "Điện thoại màn hình gập", "https://images.unsplash.com/photo-1585060544812-6b45742d762f?w=800&q=80"),
    ("Asus Zenbook 14", "Asus", "Laptop", 25000000, "Laptop văn phòng", "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=800&q=80"),
]

def create_item(endpoint, data):
    try:
        r = requests.post(f"{BASE_URL}/{endpoint}", json=data)
        if r.status_code == 201:
            return r.json()
        elif r.status_code == 400 and "already exists" in r.text:
            print(f"{endpoint} already exists")
            # Fetch and return existing
            res = requests.get(f"{BASE_URL}/{endpoint}")
            for item in res.json().get('items', []):
                if item.get('slug') == data.get('slug') or item.get('name') == data.get('name'):
                    return item
        else:
            print(f"Error creating {endpoint}: {r.status_code} - {r.text}")
    except Exception as e:
        print(f"Error connecting to {endpoint}: {e}")
    return None

def main():
    print("Seeding Categories...")
    cat_map = {}
    for c in CATEGORIES:
        res = create_item("categories", c)
        if res:
            cat_map[c['name']] = res['id']
            print(f"Category {c['name']} seeded.")

    print("\nSeeding Brands...")
    brand_map = {}
    for b in BRANDS:
        res = create_item("brands", b)
        if res:
            brand_map[b['name']] = res['id']
            print(f"Brand {b['name']} seeded.")

    print("\nSeeding Products...")
    for idx, p in enumerate(PRODUCTS_DATA):
        name, brand_name, cat_name, price, desc, img = p
        brand_id = brand_map.get(brand_name)
        cat_id = cat_map.get(cat_name)

        if not brand_id or not cat_id:
            print(f"Skipping product {name} due to missing brand or category ID.")
            continue
        
        prod_data = {
            "name": name,
            "slug": name.lower().replace(" ", "-") + f"-{idx}",
            "description": desc,
            "price": price,
            "sku": f"SKU-{random.randint(1000, 9999)}",
            "brand_id": brand_id,
            "category_id": cat_id,
            "is_active": True,
            "images": [img],
            "stock_quantity": random.randint(10, 100)
        }
        res = create_item("products", prod_data)
        if res:
            print(f"Product {name} seeded.")

if __name__ == "__main__":
    main()
