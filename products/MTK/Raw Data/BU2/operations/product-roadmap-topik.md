# Product Roadmap — Migii TOPIK
**Last updated**: 07/04/2026
**Owner**: Product Owner (PO)
**Review cycle**: Monthly

---

## Vision Alignment

> **2026**: Nền tảng ôn và luyện thi chứng chỉ TOPIK & EPS hàng đầu Việt Nam
> **2030**: Cộng đồng ôn và luyện thi chứng chỉ TOPIK & EPS hàng đầu châu Á

**Strategy link**: TOPIK = **STAR** trong BCG matrix — Scale aggressively. Target revenue 2026: tăng trưởng +30%. Doanh thu Q1/2026: 1.386M VND (+6,8% YoY).

**3 trụ cột chiến lược 2026:**
1. **Tăng Retention** — Gamification, Community, Micro Learning
2. **Tăng CR & ARPU** — Đề dự đoán, AI Writing, tách gói EPS, Premium+
3. **Mở rộng thị trường** — Phục hồi organic VN, scale KR, test PH/SG/BR

---

## Q1/2026 — Review (Đã hoàn thành)

### Metrics thực đạt

| Chỉ số | Target | Actual | vs Target | YoY |
|--------|--------|--------|-----------|-----|
| Doanh thu Q1 | 1.313M | **1.386M** | **+5,6%** | +6,8% |
| CR trung bình | 1.70% | **2.47%** | **+145%** | +56% |
| ARPPU | ~780K | 798K | +102% | +4,4% |
| D30 Retention | 3% | 1.96% | 65% | -3,6% |
| TOS (phút) | 18 | 12.26 | 68% | -8,5% |
| LTV/CAC | 5 | 3.97 | 79% | +26% |

### Highlights
- **Doanh thu T3 burst 644M** (vượt target 25%) nhờ kỳ TOPIK 105
- **CR vượt trội**: 2.92% tháng 3 (gần gấp đôi target)
- **KR market**: DT +139% YoY, CR nhảy từ 1.6% → 3.84%, web payment mới +36.3M
- **AFF đạt đỉnh 103M/tháng** (~25% rev tổng)

### Vấn đề cần giải quyết
- **Organic giảm mạnh**: VN -11.5%, KR -53.5%
- **D30 Retention chưa đạt** (1.96% vs target 3%)
- **Adoption rate luyện thi chỉ 30%** (thấp nhất trong 3 sản phẩm)
- **Web VN giảm 46.8%**
- **Đấu trường TOPIK**: đạt 1,000 người nhưng chưa chuyển đổi (logic chặn thời gian → drop cao)

### Actions đã triển khai Q1

| Task | Status | Kết quả |
|------|--------|---------|
| Lý thuyết từng dạng bài | Done | Adoption rate 25% (< target 60%) |
| Khoá bớt câu luyện tập (30→10) | Done | Đang đo CR |
| Học qua video ver 2 (dictation) | Done | Chưa thấy khác biệt đáng kể |
| Update UI module EPS | Done | Đang đo |
| AI chấm viết câu 53 | Done | Tăng gói bán AI |
| Đề dự đoán TOPIK 105 | Done | Impact tích cực lên DT T3 |
| Đấu trường TOPIK | Reviewed | 1,000 người. Chưa có chuyển đổi |
| Chuẩn hoá format đề thi | Done | ✓ |
| Event: Lời nhắn từ năm trước | Done | 497/500 lời nhắn |
| Sổ tay từ vựng (content) | In Progress | Chuyển sang Q2 |
| Đồng bộ UI app | In Progress | Chuyển sang Q2 |
| Thay thế câu bản quyền Yonsei | In Progress | Chuyển sang Q2 |

---

## Now — Tháng 4/2026 (Đang triển khai)

| # | Feature | Nhóm mục tiêu | Status | Owner | OKR/Metric | ETA |
|---|---------|---------------|--------|-------|------------|-----|
| 1 | **Thay UI toàn app** (đồng bộ style) | Retention | In Progress | PO | D1 +5%, NPS | Sau 2 tháng |
| 2 | **Đề dự đoán kỳ 106** | CR | Planned | BA | DT burst T4 | T4 |
| 3 | **Update Đấu trường TOPIK phase 2** (bỏ chặn flow, update màn end) | CR | Planned | BA | CR từ đấu trường ≥1% | Sau 1 tháng |
| 4 | **Thêm gói bán AI học qua video** | CR | Planned | DevLead | DT gói AI ≥10M/tháng | Sau 2 tháng |
| 5 | **Update UI module EPS** (trong app TOPIK, không tách app. EPS thi T4) | CR | Planned | PO | UI EPS cải thiện, live trước kỳ thi T4/2026 | T4/2026 |
| 6 | **Sổ tay từ vựng** (hoàn thiện data) | TOS | In Progress | Content | TOS +1 phút | Sau 3 tháng |
| 7 | **AI chấm viết câu 51, 52** | CR | Planned | DevLead | Tăng gói bán AI | Sau 2 tháng |
| 8 | **Gộp gói Premium + AI** | ARPU | Planned | PO | ARPPU +10% | Sau 2 tháng |
| 9 | **Refactor API cũ** | Tech Debt | Planned | DevLead | Giảm tỷ lệ lỗi | Sau 1 tháng |

---

## Next — Tháng 5/2026

| # | Feature | Nhóm mục tiêu | Priority | Owner | OKR/Metric | Est. Effort |
|---|---------|---------------|----------|-------|------------|-------------|
| 1 | **Sổ tay từ vựng** (tính năng app) | TOS | P0 | PO | TOS +1 phút | M |
| 2 | **Tự tạo flashcard** | TOS | P0 | PO | Retention D7 +1% | M |
| 3 | **Module biên phiên dịch** (nghiên cứu + demo AI) | CR | P1 | Content | CR nhóm advanced | L |
| 4 | **Module biên phiên dịch** (soạn nội dung) | CR | P1 | Content | — | M |
| 5 | **Community Hub** (nghiên cứu giao diện + phương án) | Retention | P1 | Content | D30 +0.5% | M |
| 6 | **Leaderboard redesign** | Retention | P1 | DevLead | DAU/MAU +5% | M |
| 7 | **Home widget** (thiết kế) | Retention | P2 | PO | D1 +3% | S |

---

## Later — Tháng 6/2026

| # | Feature | Priority | OKR/Metric | Notes |
|---|---------|----------|------------|-------|
| 1 | **AI biên phiên dịch** (tích hợp lên app) | P0 | CR nhóm advanced (TOPIK 5-6) | Nhóm advanced có willingness-to-pay cao |
| 2 | **Community Hub** (content + event) | P1 | D30, viral growth | Vòng lặp: thi → chia sẻ → kéo user mới |
| 3 | **Leaderboard lên app** | P1 | DAU/MAU ratio | Liên kết với các hoạt động học |
| 4 | **Home widget** (dev) | P1 | D1 Retention | Quick re-engagement |
| 5 | **Quick Action** | P1 | Session frequency | Fast entry point |

---

## Q3-Q4/2026 — Horizon (từ Master Roadmap)

| Giai đoạn | Key Actions |
|-----------|-------------|
| **Q3/2026** | Đẩy mạnh tính năng cộng đồng. Tích hợp AI biên phiên dịch + đề dự đoán. Tiếp tục module EPS |
| **Q4/2026** | Gán nhãn + QC nội dung tiếng Anh. Chuẩn bị đẩy mạnh AI và mảng biên phiên dịch |

**Strategy Gate (2027)**: Nếu HSK Học+Luyện validated tại Gate 1a (Q1/2027), sẽ rollout mô hình Học+Luyện sang TOPIK (theo [[STRATEGY_4M_2026-2028]])

---

## Parking Lot (Backlog có giá trị nhưng chưa schedule)

| Feature | Lý do chưa schedule | Trigger để activate |
|---------|---------------------|---------------------|
| **Học+Luyện TOPIK** (Learning Path + Practice Lab) | Chờ HSK pilot validation (Gate 1a Q1/2027) | HSK Margin [BO-only], Niche share ≥20%, GTM ≥1 TT |
| **Luyện nói với AI** | User research cho thấy nhu cầu cao (đặc biệt SV Hanu), chưa có app nào đáp ứng | Resource sẵn sàng + AI speech tech mature |
| **iPad/Tablet optimization** | User feedback: "thích hợp học iPad hơn điện thoại" | DAU iPad đủ lớn |
| **Cẩm nang hướng dẫn thanh toán KR** | Hanpass, SBI, GMoney — user KR gặp khó thanh toán | KR revenue > 150M/tháng |
| **Tích hợp Weverse/idol content** | User insight: yếu tố idol là motivation chính để học tiếng Hàn | Partnership hoặc API available |
| **ASA competitor keyword** (KR) | ASO KR chỉ top 4, đối thủ rating cao hơn (4.7 vs 4.6) | Budget UA KR tăng |

---

## Key Decisions Made

| Ngày | Quyết định | Lý do |
|------|-----------|-------|
| Q1/2026 | Đề dự đoán là lever mạnh cho CR và DT | T3 burst +25% target, CR 2.92% |
| Q1/2026 | Adoption rate luyện thi thấp (30%) → cần redesign UX luyện thi | So với JLPT >60%, HSK >40% |
| Q1/2026 | Đấu trường TOPIK cần bỏ logic chặn thời gian | Drop rate cao do chặn flow làm bài |
| Q1/2026 | AFF TOPIK hiệu quả nhưng phụ thuộc 2 đối tác → cần mở rộng >10 mã | 80%+ DT AFF từ 2 publisher |
| Q1/2026 | Web VN sụt 46.8% → cần điều tra và phục hồi | Chưa rõ nguyên nhân gốc |
| Q2/2026 | Update UI module EPS trong app TOPIK (không tách app) | EPS thi 1 lần/năm T4 → deadline cứng T4/2026. Strategy v2.4 |

---

## Alignment Check vs Company Strategy

| Strategy Direction | Roadmap Status | Alignment |
|-------------------|---------------|-----------|
| TOPIK = STAR → Scale aggressively | Q2 có 9 features tháng 4, 7 features tháng 5 | ✅ Aligned |
| Trục 1 Depth: Học+Luyện rollout TOPIK (2027) | Parking lot — chờ HSK validation | ✅ Aligned (đúng sequence) |
| EPS UI update trong app TOPIK (không tách app) | Q2: Update UI module EPS trước kỳ thi T4 | ✅ Aligned (Strategy v2.4) |
| Mở rộng KR market | Review Q1: KR +139% DT, nhưng organic -53.5% | ⚠️ Cần ASO KR lên top 2, chiến lược giữ user giữa kỳ thi |
| D30 Retention fix | Multiple features (Leaderboard, Community, Widget, Flashcard) | ✅ Aligned nhưng D30 vẫn xa target (1.96% vs 3%) |
| AI integration | AI chấm viết mở rộng (51,52) + AI biên phiên dịch (Q3) | ✅ Aligned |

### Cảnh báo

1. **Adoption rate luyện thi 30%** — Nếu không cải thiện, các feature mới trên module luyện thi sẽ bị hạn chế impact. **Đề xuất**: Ưu tiên redesign UX luyện thi trước khi thêm feature mới lên đó.

2. **Organic user giảm mạnh** — Product roadmap tập trung vào feature nhưng thiếu hành động cho organic discovery. Cần phối hợp chặt với Marketing (ASO top 1 VN, top 2 KR, phục hồi Seeding/Threads).

3. **KR phụ thuộc mùa thi** — Cần feature giữ chân user giữa các kỳ thi (Community Hub, Flashcard daily, Micro Learning) để giảm sự phụ thuộc vào burst revenue.

---

## Competitor Watch

| Đối thủ | Thị trường | Động thái đáng chú ý |
|---------|-----------|---------------------|
| TOPIK - 한국어능력시험 | KR | ASO #1 KR, rating 4.7 vs Migii 4.6. Lượt tải tăng mạnh đầu 2026 (~140/ngày). Cập nhật description chi tiết hơn |
| Topik Test - Learn Korean | VN | DT thấp (~$25/ngày), không update mới. Ít đe doạ |
| TOPIK Writing - Easy6 | KR | **Đáng chú ý**: Thêm luyện đọc thông minh, lưới viết PBT, chế độ IBT. Đang scale lên |
| My TOPIK | VN | Đánh ASA keyword "migii topik" trực tiếp. Cạnh tranh trực tiếp |
| hanjahero.com | VN | Web + App mới, mở free, core features giống Migii TOPIK |
| topik.go.kr | Global | Web ôn thi chính thống miễn phí từ BTC. Cạnh tranh trực tiếp phần làm đề |

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể
- [[2026-Q2-TOPIK-plan]] — Kế hoạch chi tiết Q2/2026
- [[2026-Q1-TOPIK-lions-converted]] — LIONS Report Q1/2026
- [[2026-topik-competitors-analysis-converted]] — Phân tích đối thủ
- [[user-research-migii-topik-phong-van-khach-hang]] — User research phỏng vấn
- [[product-roadmap-master]] — Master Roadmap toàn sản phẩm
- [[product-roadmap-detail]] — Feature Roadmap chi tiết
