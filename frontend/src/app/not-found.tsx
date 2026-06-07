import Link from "next/link";
import Button from "@/components/ui/Button";

export default function NotFoundPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem', textAlign: 'center' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Không tìm thấy trang</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Trang bạn tìm kiếm không tồn tại</h1>
        </div>
        <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>Xin lỗi, nhưng có vẻ như trang này đã bị xóa hoặc đường dẫn không chính xác. Hãy quay lại trang chủ để tiếp tục khám phá.</p>
        <div style={{ display: 'flex', justifyContent: 'center' }}>
          <Link href="/">
            <Button>Về trang chủ</Button>
          </Link>
        </div>
      </div>
    </div>
  );
}
