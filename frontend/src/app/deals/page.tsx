import Link from "next/link";
import Button from "@/components/ui/Button";

const deals = [
  { title: 'Giảm giá hot đến 30%', subtitle: 'Săn đồ công nghệ AI với mức giá tốt nhất trong tuần này.' },
  { title: 'Mua 1 tặng 1 phụ kiện', subtitle: 'Áp dụng cho tai nghe, sạc nhanh và chuột không dây.' },
  { title: 'Thanh toán 0% lãi suất', subtitle: 'Chia nhỏ đơn hàng thoải mái, không phí phát sinh.' },
];

export default function DealsPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container">
        <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem', marginBottom: '2.5rem' }}>
          <div>
            <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.14em', fontSize: '0.8rem' }}>Ưu đãi đặc biệt</p>
            <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Ưu đãi tốt nhất hôm nay</h1>
          </div>
          <Link href="/products" style={{ color: 'hsl(var(--foreground))', fontWeight: 600 }}>Khám phá ngay</Link>
        </div>

        <div style={{ display: 'grid', gap: '1.5rem', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))' }}>
          {deals.map((deal) => (
            <section key={deal.title} style={{ padding: '2rem', borderRadius: '1rem', background: 'linear-gradient(135deg, rgba(124, 58, 237, 0.1), rgba(59, 130, 246, 0.08))', border: '1px solid hsl(var(--border))' }}>
              <h2 style={{ margin: 0, fontSize: '1.75rem', fontWeight: 700 }}>{deal.title}</h2>
              <p style={{ margin: '1rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.8 }}>{deal.subtitle}</p>
              <div style={{ marginTop: '1.5rem' }}>
                <Button>Áp dụng ngay</Button>
              </div>
            </section>
          ))}
        </div>
      </div>
    </div>
  );
}
