export default function TermsPage() {
  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Điều khoản dịch vụ</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Quy định sử dụng dịch vụ</h1>
        </div>

        <section style={{ padding: '2rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))', display: 'grid', gap: '1rem' }}>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>
            Việc sử dụng AI Store đồng nghĩa với việc bạn đồng ý với các điều khoản sử dụng và chính sách hiện hành. Chúng tôi giữ quyền thay đổi điều khoản khi cần thiết.
          </p>
          <p style={{ margin: 0, color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>
            Nội dung trên nền tảng chỉ mang tính tham khảo; quyền sở hữu thuộc về AI Store. Mọi khiếu nại hoặc tranh chấp sẽ được giải quyết theo pháp luật Việt Nam.
          </p>
        </section>
      </div>
    </div>
  );
}
