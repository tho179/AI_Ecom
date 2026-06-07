import Link from "next/link";
import styles from "./page.module.css";
import Button from "@/components/ui/Button";

export default async function ProductPage({ params }: { params: { id: string } }) {
  const { id } = params;
  
  let product: any = null;
  try {
    const res = await fetch(`http://gateway/api/v1/products/${id}`, { cache: 'no-store' });
    if (res.ok) {
      product = await res.json();
    }
  } catch (err) {
    console.error("Failed to fetch product:", err);
  }

  if (!product) {
    return (
      <div className={styles.page}>
        <div className={`container ${styles.container}`}>
          <h1>Không tìm thấy sản phẩm</h1>
          <Link href="/products">Quay lại danh sách sản phẩm</Link>
        </div>
      </div>
    );
  }

  return (
    <div className={styles.page}>
      <div className={`container ${styles.container}`}>
        
        <div className={styles.breadcrumb}>
          <Link href="/">Trang chủ</Link>
          <span className={styles.separator}>/</span>
          <Link href="/products">Sản phẩm</Link>
          <span className={styles.separator}>/</span>
          <span className={styles.current}>{product.name}</span>
        </div>

        <div className={styles.productLayout}>
          <div className={styles.imageSection}>
            <div className={`${styles.imageWrapper} glass`}>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={product.images && product.images.length > 0 ? product.images[0] : 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=1000&q=80'} alt={product.name} className={styles.productImage} />
            </div>
          </div>
          
          <div className={styles.infoSection}>
            <h1 className={styles.title}>{product.name}</h1>
            <p className={styles.price}>{Math.round(product.base_price_amount || product.price || 0).toLocaleString('vi-VN')} ₫</p>
            
            <p className={styles.description}>{product.description}</p>
            
            <div className={styles.features}>
              <h3 className={styles.featuresTitle}>Thông tin thêm</h3>
              <ul className={styles.featureList}>
                <li>
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={styles.checkIcon}><polyline points="20 6 9 17 4 12"></polyline></svg>
                  Mã SP: {product.sku || 'N/A'}
                </li>
              </ul>
            </div>

            <div className={styles.status}>
              <span className={product.stock_quantity > 0 ? styles.inStock : styles.outOfStock}>
                {product.stock_quantity > 0 ? 'Còn hàng' : 'Hết hàng'}
              </span>
            </div>

            <div className={styles.actions}>
              <div className={styles.quantity}>
                <button className={styles.qtyBtn}>-</button>
                <input type="number" defaultValue="1" className={styles.qtyInput} min="1" max={product.stock_quantity || 1} />
                <button className={styles.qtyBtn}>+</button>
              </div>
              <Button size="lg" className={styles.addToCartBtn}>Thêm vào giỏ hàng</Button>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
