import Button from "@/components/ui/Button";

export default function SearchPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>
            Tìm kiếm sản phẩm
          </p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Tìm kiếm nhanh các sản phẩm AI</h1>
        </div>

        <div style={{ display: 'grid', gap: '1rem', alignItems: 'start' }}>
          <input type="text" placeholder="Nhập tên sản phẩm, danh mục hoặc tính năng" style={{ width: '100%', minHeight: '3.5rem', padding: '0 1rem', borderRadius: '0.85rem', border: '1px solid hsl(var(--border))', background: 'hsl(var(--card))', color: 'hsl(var(--foreground))', fontSize: '1rem' }} />
          <Button size="lg">Tìm kiếm</Button>
        </div>

        <div style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))' }}>
          <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>Tính năng tìm kiếm</h2>
          <ul style={{ marginTop: '1rem', listStyle: 'disc', paddingLeft: '1.25rem', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>
            <li>Tìm theo tên sản phẩm hoặc danh mục.</li>
            <li>Lọc nhanh theo giá và tham số kỹ thuật.</li>
            <li>Hỗ trợ tìm kiếm AI cho đề xuất sản phẩm phù hợp.</li>
          </ul>
        </div>
      </div>
    </div>
  );
}
