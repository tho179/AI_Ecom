export default function PrivacyPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Chính sách bảo mật</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Dữ liệu của bạn luôn được bảo vệ</h1>
        </div>

        <section style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', display: 'grid', gap: '1rem' }}>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>
            Chúng tôi cam kết bảo mật thông tin cá nhân của bạn. Mọi dữ liệu được thu thập nhằm cải thiện trải nghiệm mua sắm và không được chia sẻ trái phép.
          </p>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>
            Bạn có quyền xem, sửa và yêu cầu xóa dữ liệu theo quy định hiện hành. Mọi yêu cầu vui lòng liên hệ bộ phận hỗ trợ.
          </p>
        </section>
      </div>
    </div>
  );
}
