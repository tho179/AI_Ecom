import Link from "next/link";
import Image from "next/image";
import styles from "./page.module.css";
import Button from "@/components/ui/Button";

// Mock cart items
const cartItems = [
  { id: '1', name: 'Điện thoại thông minh AI Pro', price: 29990000, quantity: 1, image: 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=200&q=80' },
  { id: '3', name: 'Tai nghe chống ồn không dây', price: 4500000, quantity: 2, image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=200&q=80' },
];

export default function CartPage() {
  const subtotal = cartItems.reduce((acc, item) => acc + (item.price * item.quantity), 0);
  const tax = subtotal * 0.1; // 10% mock VAT tax
  const total = subtotal + tax;

  return (
    <div className={styles.page}>
      <div className={`container ${styles.container}`}>
        <h1 className={styles.title}>Giỏ hàng của bạn</h1>
        
        {cartItems.length > 0 ? (
          <div className={styles.cartLayout}>
            <div className={styles.cartItemsList}>
              {cartItems.map((item) => (
                <div key={item.id} className={styles.cartItem}>
                  <div className={styles.itemImageWrapper}>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={item.image} alt={item.name} className={styles.itemImage} />
                  </div>
                  
                  <div className={styles.itemDetails}>
                    <h3 className={styles.itemName}>
                      <Link href={`/products/${item.id}`}>{item.name}</Link>
                    </h3>
                    <p className={styles.itemPrice}>{item.price.toLocaleString('vi-VN')} ₫</p>
                  </div>
                  
                  <div className={styles.itemActions}>
                    <div className={styles.quantityControl}>
                      <button className={styles.qtyBtn}>-</button>
                      <span className={styles.qtyValue}>{item.quantity}</span>
                      <button className={styles.qtyBtn}>+</button>
                    </div>
                    <button className={styles.removeBtn}>
                      <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M3 6h18"></path><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"></path><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"></path><line x1="10" y1="11" x2="10" y2="17"></line><line x1="14" y1="11" x2="14" y2="17"></line></svg>
                    </button>
                  </div>
                </div>
              ))}
            </div>

            <div className={styles.summarySection}>
              <div className={`${styles.summaryCard} glass`}>
                <h2 className={styles.summaryTitle}>Tóm tắt đơn hàng</h2>
                
                <div className={styles.summaryRow}>
                  <span>Tạm tính</span>
                  <span>{subtotal.toLocaleString('vi-VN')} ₫</span>
                </div>
                
                <div className={styles.summaryRow}>
                  <span>Thuế (VAT 10%)</span>
                  <span>{tax.toLocaleString('vi-VN')} ₫</span>
                </div>
                
                <div className={styles.divider}></div>
                
                <div className={`${styles.summaryRow} ${styles.totalRow}`}>
                  <span>Tổng cộng</span>
                  <span>{total.toLocaleString('vi-VN')} ₫</span>
                </div>
                
                <Button size="lg" className={styles.checkoutBtn}>Tiến hành thanh toán</Button>
                
                <p className={styles.secureText}>
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
                  Thanh toán bảo mật
                </p>
              </div>
            </div>
          </div>
        ) : (
          <div className={styles.emptyCart}>
            <div className={styles.emptyIcon}>
              <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round"><circle cx="9" cy="21" r="1"></circle><circle cx="20" cy="21" r="1"></circle><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path></svg>
            </div>
            <h2>Giỏ hàng của bạn đang trống</h2>
            <p>Có vẻ như bạn chưa thêm sản phẩm nào vào giỏ hàng.</p>
            <Link href="/products">
              <Button>Bắt đầu mua sắm</Button>
            </Link>
          </div>
        )}
      </div>
    </div>
  );
}
