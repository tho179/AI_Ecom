import Link from "next/link";
import Button from "@/components/ui/Button";

export default async function CategoriesPage() {
  let categories = [];
  try {
    const res = await fetch('http://gateway/api/v1/categories', { cache: 'no-store' });
    if (res.ok) {
      const data = await res.json();
      categories = data.items || [];
    }
  } catch (err) {
    console.error("Failed to fetch categories:", err);
  }

  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container">
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem', marginBottom: '2.5rem' }}>
          <div>
            <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.14em', fontSize: '0.8rem' }}>Danh mục sản phẩm</p>
            <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Khám phá theo nhóm hàng</h1>
          </div>
          <Link href="/products" style={{ color: 'hsl(var(--foreground))', fontWeight: 600 }}>Xem tất cả sản phẩm</Link>
        </div>

        <div style={{ display: 'grid', gap: '1.5rem', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))' }}>
          {categories.map((category: any) => (
            <article key={category.id} style={{ background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', borderRadius: '1rem', padding: '1.75rem', boxShadow: '0 20px 50px rgba(0,0,0,0.05)' }}>
              <h2 style={{ margin: 0, fontSize: '1.5rem', fontWeight: 700 }}>{category.name}</h2>
              <p style={{ margin: '1rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>{category.description}</p>
              <div style={{ marginTop: '1.5rem' }}>
                <Link href={`/products?categoryId=${category.id}`}>
                  <Button variant="outline">Xem sản phẩm</Button>
                </Link>
              </div>
            </article>
          ))}
          {categories.length === 0 && (
            <p>Đang cập nhật danh mục...</p>
          )}
        </div>
      </div>
    </div>
  );
}
