$BaseUrl = "http://localhost/api/v1"

$Categories = @(
    @{ name = "Điện thoại"; slug = "dien-thoai"; description = "Điện thoại thông minh" },
    @{ name = "Laptop"; slug = "laptop"; description = "Máy tính xách tay" },
    @{ name = "Phụ kiện"; slug = "phu-kien"; description = "Tai nghe, bàn phím, chuột" },
    @{ name = "Thiết bị đeo"; slug = "thiet-bi-deo"; description = "Đồng hồ thông minh" },
    @{ name = "Âm thanh"; slug = "am-thanh"; description = "Loa, hệ thống âm thanh" }
)

$Brands = @(
    @{ name = "Apple"; slug = "apple"; description = "Apple Inc." },
    @{ name = "Samsung"; slug = "samsung"; description = "Samsung Electronics" },
    @{ name = "Sony"; slug = "sony"; description = "Sony Corporation" },
    @{ name = "Asus"; slug = "asus"; description = "AsusTek Computer Inc." },
    @{ name = "Logitech"; slug = "logitech"; description = "Logitech International S.A." }
)

$Products = @(
    @{ name = "iPhone 15 Pro Max"; brand = "Apple"; category = "Điện thoại"; price = 35000000; desc = "Điện thoại Apple mới nhất"; img = "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80" },
    @{ name = "Samsung Galaxy S24 Ultra"; brand = "Samsung"; category = "Điện thoại"; price = 32000000; desc = "Điện thoại cao cấp Samsung"; img = "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=800&q=80" },
    @{ name = "MacBook Pro M3 16-inch"; brand = "Apple"; category = "Laptop"; price = 65000000; desc = "Laptop chip M3 mạnh mẽ"; img = "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&q=80" },
    @{ name = "Asus ROG Zephyrus G14"; brand = "Asus"; category = "Laptop"; price = 45000000; desc = "Laptop gaming mỏng nhẹ"; img = "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=800&q=80" },
    @{ name = "Sony WH-1000XM5"; brand = "Sony"; category = "Phụ kiện"; price = 8000000; desc = "Tai nghe chống ồn đỉnh cao"; img = "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=800&q=80" },
    @{ name = "Apple Watch Series 9"; brand = "Apple"; category = "Thiết bị đeo"; price = 11000000; desc = "Đồng hồ thông minh Apple"; img = "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?w=800&q=80" },
    @{ name = "Samsung Galaxy Watch 6"; brand = "Samsung"; category = "Thiết bị đeo"; price = 8500000; desc = "Đồng hồ thông minh Samsung"; img = "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=800&q=80" },
    @{ name = "Loa Sony SRS-XB43"; brand = "Sony"; category = "Âm thanh"; price = 4500000; desc = "Loa bluetooth EXTRA BASS"; img = "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&q=80" },
    @{ name = "Chuột Logitech MX Master 3S"; brand = "Logitech"; category = "Phụ kiện"; price = 2500000; desc = "Chuột không dây cao cấp"; img = "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=800&q=80" },
    @{ name = "Bàn phím cơ Asus ROG Azoth"; brand = "Asus"; category = "Phụ kiện"; price = 6000000; desc = "Bàn phím cơ không dây"; img = "https://images.unsplash.com/photo-1595225476474-87563907a212?w=800&q=80" },
    @{ name = "iPhone 14"; brand = "Apple"; category = "Điện thoại"; price = 20000000; desc = "Điện thoại Apple iPhone 14"; img = "https://images.unsplash.com/photo-1605236453806-6ff36851218e?w=800&q=80" },
    @{ name = "Samsung Galaxy Z Fold 5"; brand = "Samsung"; category = "Điện thoại"; price = 40000000; desc = "Điện thoại màn hình gập"; img = "https://images.unsplash.com/photo-1585060544812-6b45742d762f?w=800&q=80" },
    @{ name = "Asus Zenbook 14"; brand = "Asus"; category = "Laptop"; price = 25000000; desc = "Laptop văn phòng"; img = "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=800&q=80" }
)

$CatMap = @{}
$BrandMap = @{}

Write-Host "Seeding Categories..."
foreach ($c in $Categories) {
    try {
        $res = Invoke-RestMethod -Uri "$BaseUrl/categories" -Method Post -Body ($c | ConvertTo-Json) -ContentType "application/json"
        $CatMap[$c.name] = $res.id
        Write-Host "Category $($c.name) seeded."
    } catch {
        Write-Host "Category $($c.name) might exist or error: $($_.Exception.Message)"
        $res = Invoke-RestMethod -Uri "$BaseUrl/categories" -Method Get
        foreach ($item in $res.items) {
            if ($item.slug -eq $c.slug) {
                $CatMap[$c.name] = $item.id
            }
        }
    }
}

Write-Host "Seeding Brands..."
foreach ($b in $Brands) {
    try {
        $res = Invoke-RestMethod -Uri "$BaseUrl/brands" -Method Post -Body ($b | ConvertTo-Json) -ContentType "application/json"
        $BrandMap[$b.name] = $res.id
        Write-Host "Brand $($b.name) seeded."
    } catch {
        Write-Host "Brand $($b.name) might exist or error: $($_.Exception.Message)"
        $res = Invoke-RestMethod -Uri "$BaseUrl/brands" -Method Get
        foreach ($item in $res.items) {
            if ($item.slug -eq $b.slug) {
                $BrandMap[$b.name] = $item.id
            }
        }
    }
}

Write-Host "Seeding Products..."
$idx = 1
foreach ($p in $Products) {
    $brand_id = $BrandMap[$p.brand]
    $cat_id = $CatMap[$p.category]
    
    if (-not $brand_id -or -not $cat_id) {
        Write-Host "Skipping $($p.name) due to missing brand/cat id"
        continue
    }
    
    $sku = "SKU-$(Get-Random -Minimum 1000 -Maximum 9999)"
    $slug = ($p.name.ToLower() -replace " ","-") + "-$idx"
    
    $prod = @{
        name = $p.name;
        slug = $slug;
        description = $p.desc;
        price = $p.price;
        sku = $sku;
        brand_id = $brand_id;
        category_id = $cat_id;
        is_active = $true;
        images = @($p.img);
        stock_quantity = (Get-Random -Minimum 10 -Maximum 100)
    }
    
    try {
        $res = Invoke-RestMethod -Uri "$BaseUrl/products" -Method Post -Body ($prod | ConvertTo-Json -Depth 10) -ContentType "application/json"
        Write-Host "Product $($p.name) seeded."
    } catch {
        Write-Host "Product $($p.name) failed: $($_.Exception.Message)"
    }
    $idx++
}

Write-Host "Done seeding!"
