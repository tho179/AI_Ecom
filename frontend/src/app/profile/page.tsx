import Button from "@/components/ui/Button";
import Link from "next/link";

export default function ProfilePage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem', alignItems: 'center' }}>
          <div>
            <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Hồ sơ của tôi</p>
            <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Xin chào, khách hàng thân thiết</h1>
          </div>
          <Link href="/cart" style={{ color: 'hsl(var(--foreground))', fontWeight: 600 }}>Xem giỏ hàng</Link>
        </div>

        <section style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', display: 'grid', gap: '1rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '1.5rem', flexWrap: 'wrap' }}>
            <div style={{ width: '80px', height: '80px', borderRadius: '9999px', background: 'hsl(var(--muted))', display: 'grid', placeItems: 'center', fontSize: '1.75rem', fontWeight: 700, color: 'hsl(var(--primary))' }}>A</div>
            <div>
              <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>Nguyễn Văn A</h2>
              <p style={{ margin: '0.5rem 0 0', color: 'hsl(var(--muted-foreground))' }}>Email: nguyenvana@example.com</p>
            </div>
          </div>
          <div style={{ display: 'grid', gap: '1rem', gridTemplateColumns: 'repeat(auto-fit,minmax(240px,1fr))' }}>
            <div style={{ padding: '1.5rem', borderRadius: '1rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--secondary))' }}>
              <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))' }}>Đơn hàng đang xử lý</p>
              <p style={{ margin: '0.75rem 0 0', fontSize: '1.5rem', fontWeight: 700 }}>2</p>
            </div>
            <div style={{ padding: '1.5rem', borderRadius: '1rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--secondary))' }}>
              <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))' }}>Ưu đãi đang chờ</p>
              <p style={{ margin: '0.75rem 0 0', fontSize: '1.5rem', fontWeight: 700 }}>3</p>
            </div>
          </div>
        </section>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem', marginTop: '1rem' }}>
          <Button variant="secondary">Chỉnh sửa hồ sơ</Button>
          <Button variant="outline">Đăng xuất</Button>
        </div>
      </div>
    </div>
  );
}
