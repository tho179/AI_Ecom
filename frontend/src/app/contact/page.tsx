import Button from "@/components/ui/Button";

export default function ContactPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Liên hệ</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Chúng tôi luôn sẵn sàng hỗ trợ</h1>
        </div>

        <div style={{ display: 'grid', gap: '1.5rem' }}>
          <div style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))' }}>
            <h2 style={{ margin: 0, fontSize: '1.25rem', fontWeight: 700 }}>Thông tin liên hệ</h2>
            <p style={{ margin: '1rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Email: support@aistore.vn</p>
            <p style={{ margin: '0.5rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Điện thoại: 1900 1234</p>
            <p style={{ margin: '0.5rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Giờ làm việc: Thứ 2 - Thứ 7, 8h00 - 18h00</p>
          </div>

          <form style={{ display: 'grid', gap: '1rem', padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))' }}>
            <input type="text" placeholder="Họ và tên" style={{ width: '100%', minHeight: '3rem', padding: '0 1rem', borderRadius: '0.75rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--secondary))', color: 'hsl(var(--foreground))' }} />
            <input type="email" placeholder="Email" style={{ width: '100%', minHeight: '3rem', padding: '0 1rem', borderRadius: '0.75rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--secondary))', color: 'hsl(var(--foreground))' }} />
            <textarea placeholder="Nội dung liên hệ" rows={6} style={{ width: '100%', padding: '1rem', borderRadius: '0.75rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--secondary))', color: 'hsl(var(--foreground))' }} />
            <Button type="button" size="lg">Gửi yêu cầu</Button>
          </form>
        </div>
      </div>
    </div>
  );
}
