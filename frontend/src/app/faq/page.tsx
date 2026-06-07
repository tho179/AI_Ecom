export default function FAQPage() {
  const questions = [
    { question: 'Làm sao để đặt hàng?', answer: 'Chọn sản phẩm, thêm vào giỏ hàng, sau đó đi tới thanh toán và hoàn tất đơn hàng.' },
    { question: 'Thời gian giao hàng bao lâu?', answer: 'Thường từ 2-5 ngày làm việc, tùy khu vực và sản phẩm.' },
    { question: 'Chính sách đổi trả như thế nào?', answer: 'Bạn có thể đổi trả trong vòng 7 ngày nếu sản phẩm còn nguyên vẹn và không bị hư hỏng.' },
    { question: 'Tôi có thể thanh toán bằng phương thức nào?', answer: 'Hỗ trợ thanh toán thẻ, chuyển khoản và nhiều phương thức khác tùy theo chương trình.' },
  ];

  return (
    <div style={{ padding: '3rem 0 5rem' }}>
      <div className="container" style={{ display: 'grid', gap: '2rem' }}>
        <div>
          <p style={{ margin: 0, color: 'hsl(var(--primary))', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', fontSize: '0.8rem' }}>Hỏi đáp</p>
          <h1 style={{ margin: '0.75rem 0 0', fontSize: 'clamp(2rem, 4vw, 3rem)', fontWeight: 800 }}>Câu hỏi thường gặp</h1>
        </div>

        <div style={{ display: 'grid', gap: '1rem' }}>
          {questions.map((item) => (
            <section key={item.question} style={{ padding: '1.75rem', borderRadius: '1rem', background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))' }}>
              <h2 style={{ margin: 0, fontSize: '1.1rem', fontWeight: 700 }}>{item.question}</h2>
              <p style={{ margin: '0.75rem 0 0', color: 'hsl(var(--muted-foreground))', lineHeight: 1.75 }}>{item.answer}</p>
            </section>
          ))}
        </div>
      </div>
    </div>
  );
}
