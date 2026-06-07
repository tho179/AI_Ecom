import urllib.request
import urllib.error
import json
import random
import time

BASE_URL = "http://localhost:8000/api/v1"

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

# (name, brand_name, category_name, price_vnd, description)
PRODUCTS_DATA = [
    ("iPhone 15 Pro Max", "Apple", "Điện thoại", 35000000, "Điện thoại Apple mới nhất với chip A17 Pro và camera 48MP"),
    ("Samsung Galaxy S24 Ultra", "Samsung", "Điện thoại", 32000000, "Điện thoại cao cấp Samsung với S Pen và AI tích hợp"),
    ("MacBook Pro M3 16-inch", "Apple", "Laptop", 65000000, "Laptop chip M3 mạnh mẽ dành cho chuyên gia"),
    ("Asus ROG Zephyrus G14", "Asus", "Laptop", 45000000, "Laptop gaming mỏng nhẹ hiệu năng cao"),
    ("Sony WH-1000XM5", "Sony", "Phụ kiện", 8000000, "Tai nghe chống ồn đỉnh cao, pin 30 giờ"),
    ("Apple Watch Series 9", "Apple", "Thiết bị đeo", 11000000, "Đồng hồ thông minh Apple với cảm biến sức khỏe tiên tiến"),
    ("Samsung Galaxy Watch 6", "Samsung", "Thiết bị đeo", 8500000, "Đồng hồ thông minh Samsung theo dõi sức khỏe toàn diện"),
    ("Loa Sony SRS-XB43", "Sony", "Âm thanh", 4500000, "Loa bluetooth EXTRA BASS chống nước, pin 24 giờ"),
    ("Chuột Logitech MX Master 3S", "Logitech", "Phụ kiện", 2500000, "Chuột không dây cao cấp cho năng suất làm việc"),
    ("Bàn phím cơ Asus ROG Azoth", "Asus", "Phụ kiện", 6000000, "Bàn phím cơ không dây 75% với màn hình OLED"),
    ("iPhone 14", "Apple", "Điện thoại", 20000000, "iPhone 14 với camera cải tiến và Dynamic Island"),
    ("Samsung Galaxy Z Fold 5", "Samsung", "Điện thoại", 40000000, "Điện thoại màn hình gập thế hệ mới siêu mỏng"),
    ("Asus Zenbook 14 OLED", "Asus", "Laptop", 25000000, "Laptop văn phòng màn hình OLED sắc nét"),
    ("Sony WF-1000XM5", "Sony", "Phụ kiện", 6500000, "Tai nghe true wireless chống ồn hàng đầu"),
    ("Logitech MX Keys S", "Logitech", "Phụ kiện", 3000000, "Bàn phím wireless thông minh đa thiết bị"),
    ("MacBook Air M2", "Apple", "Laptop", 29000000, "Laptop siêu mỏng chip M2 hiệu năng xuất sắc"),
    ("Samsung Galaxy Tab S9 Ultra", "Samsung", "Thiết bị đeo", 28000000, "Máy tính bảng cao cấp màn hình 14.6 inch AMOLED"),
    ("Sony Bravia OLED A80L", "Sony", "Âm thanh", 55000000, "TV OLED 4K với âm thanh Acoustic Surface Audio+"),
    ("Asus ROG Phone 7", "Asus", "Điện thoại", 22000000, "Điện thoại gaming mạnh nhất với Snapdragon 8 Gen 2"),
    ("Logitech G Pro X Superlight 2", "Logitech", "Phụ kiện", 3500000, "Chuột gaming siêu nhẹ 60g cho eSports chuyên nghiệp"),
]


def make_request(url, data=None, method="GET"):
    req = urllib.request.Request(url, method=method)
    if data is not None:
        req.add_header('Content-Type', 'application/json')
        jsondataasbytes = json.dumps(data).encode('utf-8')
        req.add_header('Content-Length', len(jsondataasbytes))
        try:
            response = urllib.request.urlopen(req, jsondataasbytes)
            return response.status, json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8')
            return e.code, body
    else:
        try:
            response = urllib.request.urlopen(req)
            return response.status, json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8')
            return e.code, body


def post_item(endpoint, data):
    url = f"{BASE_URL}/{endpoint}/"
    status, response = make_request(url, data, "POST")
    if status == 201:
        return response
    elif status in (400, 409) and "already exists" in str(response):
        print(f"  {endpoint} already exists, fetching...")
        status2, res_data = make_request(url)
        if status2 == 200:
            items = res_data.get('items', [])
            for item in items:
                if item.get('slug') == data.get('slug') or item.get('name') == data.get('name'):
                    return item
    else:
        print(f"  Error creating {endpoint}: {status} - {response}")
    return None


def main():
    print("Waiting for API...")
    for _ in range(15):
        try:
            status, _ = make_request(f"{BASE_URL}/health")
            if status == 200:
                print("API is ready.")
                break
        except Exception:
            pass
        time.sleep(1)

    # --- Categories ---
    print("\nSeeding Categories...")
    cat_map = {}
    for c in CATEGORIES:
        res = post_item("categories", c)
        if res:
            cid = res.get('category_id') or res.get('id')
            if cid:
                cat_map[c['name']] = cid
                print(f"  ✓ Category: {c['name']} → {cid}")
            else:
                print(f"  ✗ No ID in response for {c['name']}: {res}")
        else:
            print(f"  ✗ Failed: {c['name']}")

    # --- Brands ---
    print("\nSeeding Brands...")
    brand_map = {}
    for b in BRANDS:
        res = post_item("brands", b)
        if res:
            bid = res.get('brand_id') or res.get('id')
            if bid:
                brand_map[b['name']] = bid
                print(f"  ✓ Brand: {b['name']} → {bid}")
            else:
                print(f"  ✗ No ID in response for {b['name']}: {res}")
        else:
            print(f"  ✗ Failed: {b['name']}")

    print(f"\nCategories: {list(cat_map.keys())}")
    print(f"Brands: {list(brand_map.keys())}")

    # --- Products ---
    print("\nSeeding Products...")
    for idx, (name, brand_name, cat_name, price, desc) in enumerate(PRODUCTS_DATA):
        brand_id = brand_map.get(brand_name)
        cat_id = cat_map.get(cat_name)

        if not brand_id or not cat_id:
            print(f"  ✗ Skipping {name}: missing brand({brand_name}={brand_id}) or category({cat_name}={cat_id})")
            continue

        sku = f"SKU-{brand_name[:3].upper()}-{idx:04d}"
        prod_data = {
            "name": name,
            "sku": sku,
            "description": desc,
            "brand_id": brand_id,
            "category_id": cat_id,
            "base_price_amount": str(price),
            "base_price_currency": "VND",
            "status": "ACTIVE",
        }
        res = post_item("products", prod_data)
        if res:
            pid = res.get('product_id') or res.get('id')
            print(f"  ✓ Product: {name} → {pid}")
        else:
            print(f"  ✗ Failed: {name}")

    print("\nDone!")


if __name__ == "__main__":
    main()
