import Image from "next/image";
import Link from "next/link";
import styles from "./page.module.css";
import Button from "@/components/ui/Button";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/Card";

// Mock data for initial UI before backend integration
const featuredProducts = [
  { id: '1', name: 'Điện thoại thông minh AI Pro', price: 29990000, category: 'Điện thoại', image: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&q=80' },
  { id: '2', name: 'Laptop Gaming Quantum', price: 45000000, category: 'Laptop', image: 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=500&q=80' },
  { id: '3', name: 'Tai nghe chống ồn không dây', price: 4500000, category: 'Phụ kiện', image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80' },
  { id: '4', name: 'Đồng hồ thông minh theo dõi sức khỏe', price: 6990000, category: 'Thiết bị đeo', image: 'https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&q=80' },
];

export default function Home() {
  return (
    <div className={styles.page}>
      {/* Hero Section */}
      <section className={styles.hero}>
        <div className={`container ${styles.heroContainer}`}>
          <div className={styles.heroContent}>
            <h1 className={styles.heroTitle}>
              Nâng tầm trải nghiệm với sản phẩm <span className={styles.heroHighlight}>Công Nghệ Đỉnh Cao</span>
            </h1>
            <p className={styles.heroSubtitle}>
              Khám phá các thiết bị điện tử, phần cứng và phụ kiện công nghệ hiện đại nhất. 
              Đề xuất thông minh, giao hàng hỏa tốc.
            </p>
            <div className={styles.heroActions}>
              <Link href="/products">
                <Button size="lg">Mua Sắm Ngay</Button>
              </Link>
              <Link href="/about">
                <Button variant="outline" size="lg">Tìm Hiểu Thêm</Button>
              </Link>
            </div>
          </div>
          <div className={styles.heroVisual}>
            <div className={styles.glowBlob}></div>
            <div className={`${styles.glassCard} glass`}>
              <div className={styles.visualPlaceholder}>
                <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="hsl(var(--primary))" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><path d="M12 2v20"></path><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Featured Products */}
      <section className={styles.featured}>
        <div className="container">
          <div className={styles.sectionHeader}>
            <h2 className={styles.sectionTitle}>Sản Phẩm Nổi Bật</h2>
            <Link href="/products" className={styles.viewAll}>
              Xem tất cả
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>
            </Link>
          </div>
          
          <div className={styles.productGrid}>
            {featuredProducts.map((product) => (
              <Card key={product.id} className={styles.productCard}>
                <div className={styles.productImageWrapper}>
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img src={product.image} alt={product.name} className={styles.productImage} />
                </div>
                <CardHeader>
                  <p className={styles.productCategory}>{product.category}</p>
                  <CardTitle className={styles.productTitle}>{product.name}</CardTitle>
                </CardHeader>
                <CardFooter className={styles.productFooter}>
                  <span className={styles.productPrice}>{product.price.toLocaleString('vi-VN')} ₫</span>
                  <Button variant="secondary" size="sm">Thêm vào giỏ</Button>
                </CardFooter>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Newsletter Section */}
      <section className={styles.newsletter}>
        <div className={`container ${styles.newsletterContainer}`}>
          <div className={`${styles.newsletterCard} glass`}>
            <h2 className={styles.newsletterTitle}>Nhận thông tin từ AI Store</h2>
            <p className={styles.newsletterDesc}>Cập nhật những sản phẩm công nghệ mới nhất và ưu đãi độc quyền.</p>
            <form className={styles.newsletterForm} action="">
              <input type="email" placeholder="Nhập email của bạn" className={styles.newsletterInput} />
              <Button type="button">Đăng ký</Button>
            </form>
          </div>
        </div>
      </section>
    </div>
  );
}
