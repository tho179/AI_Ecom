import Link from 'next/link';
import styles from './Footer.module.css';

export default function Footer() {
  return (
    <footer className={styles.footer}>
      <div className={`container ${styles.footerContainer}`}>
        <div className={styles.column}>
          <h3 className={styles.title}>AI<span className={styles.accent}>Store</span></h3>
          <p className={styles.description}>
            Trải nghiệm tương lai của thương mại điện tử. Mua sắm thông minh hơn, dành riêng cho bạn.
          </p>
        </div>
        <div className={styles.column}>
          <h4 className={styles.heading}>Cửa hàng</h4>
          <Link href="/products" className={styles.link}>Tất cả sản phẩm</Link>
          <Link href="/categories" className={styles.link}>Danh mục</Link>
          <Link href="/deals" className={styles.link}>Khuyến mãi</Link>
        </div>
        <div className={styles.column}>
          <h4 className={styles.heading}>Hỗ trợ</h4>
          <Link href="/faq" className={styles.link}>Hỏi đáp (FAQ)</Link>
          <Link href="/shipping" className={styles.link}>Giao hàng & Đổi trả</Link>
          <Link href="/contact" className={styles.link}>Liên hệ</Link>
        </div>
        <div className={styles.column}>
          <h4 className={styles.heading}>Pháp lý</h4>
          <Link href="/privacy" className={styles.link}>Chính sách bảo mật</Link>
          <Link href="/terms" className={styles.link}>Điều khoản dịch vụ</Link>
        </div>
      </div>
      <div className={styles.bottomBar}>
        <div className="container">
          <p>&copy; {new Date().getFullYear()} AI Store. Đã đăng ký bản quyền.</p>
        </div>
      </div>
    </footer>
  );
}
