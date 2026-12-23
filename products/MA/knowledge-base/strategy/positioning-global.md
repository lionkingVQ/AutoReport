# Positioning — Global

> **Cập nhật:** 19/04/2026 | **Nguồn:** Market Share data (Sensor Tower) + Business Metrics (internal)
> **Valid until:** 30/06/2026 (review mỗi quý)
> **File này là source of truth** cho positioning của Mazii. Các skill đọc file này thay vì tự phân tích lại.
> **Master doc (framework-applied):** [`Reports/Brand/global_brand_all_20260419_positioning-value-proposition-master_2026.md`](../../Reports/Brand/global_brand_all_20260419_positioning-value-proposition-master_2026.md) — hợp nhất positioning + VP Canvas + messaging hierarchy + competitive frame (Kotler STP + Aaker + Osterwalder + Dunford). Đọc khi cần VP Canvas per segment, anti-messages, hoặc framework academic.

---

## Core Positioning

- **Sản phẩm:** Mazii — từ điển & app học tiếng Nhật
- **Sứ mệnh:** Giúp mọi người chinh phục tiếng Nhật
- **Tầm nhìn 2030:** Hệ sinh thái tiếng Nhật số 1 thế giới
- **Định vị VN:** Bạn đồng hành tiếng Nhật tin cậy
- **Định vị quốc tế:** Super Japanese Dictionary

### Decision — Target lõi: người đi/sống/làm việc ở Nhật; Mazii KHÔNG phải app luyện thi
> Type: Decision | Confidence: ✅ | Source: Leader MKT - LuongTD xác nhận 19/08/2026 khi review IMC roadmap cả năm (`Reports/Campaigns/global_imc-roadmap_20260819_annual-jlpt-loop.md` §0, §1.1–§1.3); feature mix JP: `insights/jp.md` (Firebase GA4 T3–T4/2026)

- **Target lõi:** người đi Nhật làm việc (SSW/Tokutei Ginou, thực tập sinh TITP, EPA, du học-làm thêm) + người đang sống/làm việc tại Nhật. JTBD = sống và làm được ở Nhật: từ điển/dịch, tiếng Nhật công việc-đời sống, cộng đồng.
- **JLPT là lớp phụ theo mùa**, phục vụ mục tiêu đi làm (nhiều diện SSW cần N4+) — không phải bản chất sản phẩm. Mazii KHÔNG phải app luyện thi.
- **Bằng chứng nội bộ:** user JP dùng Mazii 43% views ở Dictionary (tra từ hằng ngày) so với 11% ở Study (JLPT + Flashcard + Grammar + Learning) — Firebase GA4 T3–T4/2026, 27 ngày, 15,3M views (`insights/jp.md`).
- **Áp dụng:** roadmap/campaign/positioning lấy hành trình sống và làm việc tại Nhật làm trục — giá trị quanh năm + 2 đỉnh "sang Nhật" T4 và T10 (acquisition chính); JLPT chỉ là lớp phụ quanh hai kỳ thi (đầu T7, đầu T12). VN/ID là nguồn lao động lớn (JTBD đi làm mạnh); TW/US nghiêng học vì quan tâm/du học — điều chỉnh content theo thị trường, không copy tuyến SSW.
- **Bốn "cổng sản phẩm" từng ghi trong KB ở dạng giả thuyết — Leader bác 19/08/2026:** (1) regression ~v6.8.0 ở JP/TW đã fix từ lâu, không còn là blocker; (2) AI substitution là headwind toàn ngành (user cả category dịch chuyển sang ChatGPT/Gemini), không phải lỗi riêng Mazii; (3) TW thiếu kênh Transfer không phải rào cản (TW quen trả bằng thẻ; vấn đề của TW là phục hồi acquisition: User Organic −50% trong 2025, Google Ads bị cắt có chủ đích); (4) ID CR thấp là giá trị-vs-giá (bản free đủ dùng + vừa tăng giá ~30%, đợt tăng giá 2 tháng 02/2026 — `actions/id/performance.md`), không phải niềm tin thanh toán. Đã sửa tương ứng ở `insights/{jp,tw,vn,id}.md` và `actions/jp/performance.md`.
- **Chưa đổi (quyết định này chưa kèm quyết định thay thế):** (a) bảng "Tổng quan vị thế per market" bên dưới — ưu tiên chiến lược của TW còn ghi "Mở rộng kênh thanh toán", xuất phát từ giả thuyết thiếu Transfer đã bị bác ở trên; (b) bảng "Key truyền thông" — core message TW và ID còn nhắc luyện thi/JLPT (bản Copywriter refined 15/04/2026).

## Tổng quan vị thế per market

| Market | DL Share (iOS 2025) | Position | DL Rank | Trạng thái | Ưu tiên chiến lược |
|--------|---------------------|----------|---------|------------|---------------------|
| VN | ~50.3% | **Dominant** | #1 | Mature | Defense + monetization |
| JP | ~19.3% | **Contender** | #2 | Mature | Tối ưu hiệu suất |
| TW | ~19.7% | **Contender** | #2 | Growth | Mở rộng kênh thanh toán + tối ưu CPI |
| ID | ~16.6% | **Contender** | #1 | Growth | Fix CR (product hook + pricing test) → tăng giá sau |
| US/EN | [TBD] | [TBD] | [TBD] | GTM | Xây dựng brand + tối ưu CPI |

## Position Definitions

| Position | Share | UA Strategy | Ngân sách |
|----------|-------|-------------|-----------|
| **Challenger** | < 10% | Aggressive acquisition — mở channel, test creative, scale | Me/Re cao chấp nhận được |
| **Contender** | 10-30% | Growth-focused — optimize channel mix, efficiency | Me/Re < 50-60% |
| **Leader** | 30-50% | Selective growth — defend + grow segments chưa reach | Me/Re < 30% |
| **Dominant** | > 50% | Defense only — brand bids, ASO maintenance, shift budget sang market khác | Me/Re < 30% |

## Methodology

**Nguồn data:**
- Competitor downloads: `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_{market}_iOS_2025.csv` (Sensor Tower, 45-53 apps tracked per market)
- Mazii actual installs: `Raw Data/Business Metrics/MA_busMetrics_{market}_iOS_2025.xlsx` (internal — chính xác hơn)
- Formula: `Adjusted DL Share = Mazii BusMetrics Installs / (Competitor DL từ MktShare + Mazii BusMetrics Installs)`

**Giới hạn:**
- iOS App Store only — Android share chưa tính (VN, JP có thể cao hơn nếu tính cả Android)
- Market = category cạnh tranh trực tiếp (Japanese dict/learning apps), KHÔNG phải toàn bộ "Education"

## Key truyền thông per market

> Mỗi market có 1 core message xuyên suốt tất cả kênh (ASO, Ads, Social, KOL, In-app). Chi tiết đầy đủ nằm trong `positioning-{market}.md` section "Key truyền thông".

| Market | Core Message | Status |
|--------|-------------|--------|
| VN | [TBD] | Chưa fill |
| JP | VN: *Để cuộc sống tại Nhật không còn khó* / EN: *Japanese doesn't have to be hard* / JP: *辞書だけじゃない、日本語のすべてがここに* | APPROVED — Copywriter refined 15/04 |
| TW | TW: *查字典、背單字、練考試，學日文一個APP就夠* / EN: *Japanese doesn't have to be hard* | Copywriter refined 15/04 — chờ MARU audit |
| ID | ID: *Serius mau ke Jepang? Latihan JLPT dan kamus lengkap, satu aplikasi* / EN: shared | Copywriter refined 15/04 — chờ Pricing test |
| US/EN | [TBD] | Chưa fill |

**Nguyên tắc:** Core message khác nhau per market vì target audience, competitive landscape, và product stage khác nhau. Nhưng tất cả phải trace về cùng brand vision: "Hệ sinh thái tiếng Nhật số 1 thế giới".

## Quy tắc cập nhật

- **Tần suất:** Mỗi quý (hoặc khi có sự kiện lớn: đối thủ mới, thay đổi policy, Mazii ra feature lớn)
- **Ai cập nhật:** UA Leader hoặc Leadership
- **Trigger cập nhật sớm:** Download share thay đổi >5% so với lần đo trước, đối thủ mới vào top 5, Mazii launch thị trường mới

### Quy trình archive khi cập nhật

```
1. Copy TẤT CẢ file positioning-*.md hiện hành vào positioning-history/[YYYY-Q#]/
2. Cập nhật bản hiện hành: data mới, Valid until mới, Last analyzed mới
3. Thêm dòng vào bảng Lịch sử thay đổi
4. KHÔNG xóa file trong positioning-history/ — dùng cho so sánh cùng kỳ
```

### Archive hiện có

| Quý | Thời điểm snapshot | Đường dẫn |
|-----|-------------------|-----------|
| Q1/2026 | 08/04/2026 | `positioning-history/2026-Q1/` |

## Lịch sử thay đổi

| Ngày | Thay đổi | Nguồn |
|------|----------|-------|
| 08/04/2026 | Initial — tính share từ data: VN 50.3%, JP 19.3%, TW 19.7%, ID 16.6% | UA Leader phân tích Market Share + BusMetrics |
| 15/04/2026 | ID strategy đổi từ "Tăng giá + scale volume" → "Fix CR trước → tăng giá sau". Lý do: CR 0.49% quá thấp, tăng giá sẽ phản tác dụng | Hypothesis testing CR — Leader MKT (LuongTD) |
| 08/04/2026 | JP điều chỉnh từ Leader (ước lượng 25%) → Contender (thực tế 19.3%) | Data-driven correction |
| 19/04/2026 | Link master Positioning & VP doc (consolidation 5 market + 4 framework + VP Canvas + messaging hierarchy + The Evil critique) | Leadership - CEO/Founder yêu cầu |
| 19/08/2026 (ghi vào KB 28/10/2026) | Thêm Decision "Target lõi": Mazii KHÔNG phải app luyện thi, JLPT là lớp phụ theo mùa; bốn "cổng sản phẩm" tự đoán (regression v6.8.0, AI substitution, TW thiếu Transfer, ID niềm tin thanh toán) bị bác | Leader MKT - LuongTD (review IMC roadmap 19/08/2026) |
