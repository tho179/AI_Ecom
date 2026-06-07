export default function AboutPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Giới thiệu AI Store</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Tương lai của thương mại điện tử</h1>
        </div>

        <div style={{ display: 'grid', gap: '1.5rem', color: 'hsl(var(--muted-foreground))' }}>
          <p>
            AI Store là nền tảng mua sắm được thiết kế cho người dùng thông minh. Chúng tôi kết hợp trí tuệ nhân tạo, đề xuất cá nhân hóa và trải nghiệm mua sắm mượt mà để giúp bạn tìm đúng sản phẩm nhanh nhất.
          </p>
          <p>
            Sứ mệnh của chúng tôi là mang tới trải nghiệm thương mại điện tử hiện đại, nhanh chóng và an toàn. Từ kho sản phẩm công nghệ đến dịch vụ hỗ trợ, AI Store luôn đồng hành cùng bạn.
          </p>
          <p>
            Chúng tôi tập trung vào thiết kế thân thiện, thông tin rõ ràng và các giải pháp AI giúp bạn tìm kiếm, so sánh và mua sắm hiệu quả hơn.
          </p>
        </div>
      </div>
    </div>
  );
}
