export default function ShippingPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Giao hàng & Đổi trả</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Chính sách giao hàng và đổi trả</h1>
        </div>

        <section style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', display: 'grid', gap: '1rem' }}>
          <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>Giao hàng</h2>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Chúng tôi giao hàng nhanh trong vòng 2-5 ngày làm việc. Đối với khu vực nội thành, có thể giao trong ngày hoặc trong vòng 24 giờ nếu đơn hàng được hoàn tất sớm.</p>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Miễn phí vận chuyển cho đơn hàng từ 1.000.000₫ trở lên. Bạn cũng có thể theo dõi trạng thái đơn hàng qua email và thông báo tại trang hồ sơ.</p>
        </section>

        <section style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', display: 'grid', gap: '1rem' }}>
          <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>Đổi trả</h2>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Sản phẩm lỗi hoặc không đúng mô tả có thể đổi trả trong vòng 7 ngày kể từ ngày nhận hàng. Sản phẩm cần còn nguyên tem, hộp và phụ kiện đi kèm.</p>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Liên hệ bộ phận hỗ trợ để được hướng dẫn thủ tục đổi trả nhanh chóng.</p>
        </section>
      </div>
    </div>
  );
}
