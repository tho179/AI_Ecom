import Link from "next/link";
import styles from "./page.module.css";
import Button from "@/components/ui/Button";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/Card";

export default async function ProductsPage({
  searchParams,
}: {
  searchParams: { [key: string]: string | string[] | undefined };
}) {
  const categoryId = searchParams.categoryId as string | undefined;

  let products = [];
  try {
    // Fetch from gateway internally
    let url = 'http://gateway/api/v1/products';
    if (categoryId) {
      url += `?category_id=${categoryId}`;
    }
    const res = await fetch(url, { cache: 'no-store' });
    if (res.ok) {
      const data = await res.json();
      products = data.items || [];
    }
  } catch (err) {
    console.error("Failed to fetch products:", err);
  }

  return (
    <div className={styles.page}>
      <div className={`container ${styles.container}`}>
        <aside className={styles.sidebar}>
          <div className={`${styles.filterCard} glass`}>
            <h2 className={styles.filterTitle}>Bộ Lọc</h2>
            
            <div className={styles.filterSection}>
              <h3 className={styles.filterSectionTitle}>Danh mục</h3>
              <ul className={styles.filterList}>
                <li><label><input type="checkbox" /> Điện thoại</label></li>
                <li><label><input type="checkbox" /> Laptop</label></li>
                <li><label><input type="checkbox" /> Phụ kiện</label></li>
                <li><label><input type="checkbox" /> Thiết bị đeo</label></li>
                <li><label><input type="checkbox" /> Âm thanh</label></li>
              </ul>
            </div>

            <div className={styles.filterSection}>
              <h3 className={styles.filterSectionTitle}>Mức giá</h3>
              <ul className={styles.filterList}>
                <li><label><input type="checkbox" /> Dưới 2 triệu</label></li>
                <li><label><input type="checkbox" /> 2 - 10 triệu</label></li>
                <li><label><input type="checkbox" /> 10 - 20 triệu</label></li>
                <li><label><input type="checkbox" /> Trên 20 triệu</label></li>
              </ul>
            </div>
            
            <Button className={styles.filterApply}>Áp dụng</Button>
          </div>
        </aside>

        <main className={styles.mainContent}>
          <div className={styles.header}>
            <h1 className={styles.title}>Tất cả sản phẩm</h1>
            <div className={styles.sort}>
              <label htmlFor="sort">Sắp xếp:</label>
              <select id="sort" className={styles.sortSelect}>
                <option>Nổi bật</option>
                <option>Giá: Thấp đến Cao</option>
                <option>Giá: Cao đến Thấp</option>
                <option>Hàng mới về</option>
              </select>
            </div>
          </div>

          <div className={styles.productGrid}>
            {products.map((product: any) => {
              const productId = product.product_id || product.id;
              const price = product.base_price_amount || product.price || 0;
              return (
                <Card key={productId} className={styles.productCard}>
                  <Link href={`/products/${productId}`} className={styles.productImageWrapper}>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={product.images && product.images.length > 0 ? product.images[0] : 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&q=80'} alt={product.name} className={styles.productImage} />
                  </Link>
                  <CardHeader>
                    <Link href={`/products/${productId}`}>
                      <CardTitle className={styles.productTitle}>{product.name}</CardTitle>
                    </Link>
                  </CardHeader>
                  <CardFooter className={styles.productFooter}>
                    <span className={styles.productPrice}>{Math.round(price).toLocaleString('vi-VN')} ₫</span>
                    <Button variant="secondary" size="sm">Thêm vào giỏ</Button>
                  </CardFooter>
                </Card>
              );
            })}
            {products.length === 0 && (
              <p>Không tìm thấy sản phẩm nào.</p>
            )}
          </div>
        </main>
      </div>
    </div>
  );
}
