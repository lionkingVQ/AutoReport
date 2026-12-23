# Insights — Foreigners tại Nhật Bản (Segment Intelligence)

> **Cập nhật:** 13/04/2026 | **Nguồn:** Research tổng hợp Leader MKT yêu cầu, tổng hợp Japan Immigration 2025 + JASSO 2024 + JITCO + Mazii KB
> Segment intelligence cho foreign residents tại JP — demographics, pain points, app behavior, WTP, reachability. Đọc khi cần phân tích target audience JP, quyết định localization, hoặc design campaign JP.

---

## Tổng quan

**4.13 triệu foreign residents tại JP (06/2025)**, +9.5% YoY, record high. Top 5 quốc tịch chiếm 80%: Trung Quốc 930K, Việt Nam 681K, Hàn Quốc 407K, Philippines 356K, Nepal 300K.

**Nguồn Research đầy đủ:** `Reports/Research/jp_research_all_20260413_foreigners-in-japan.md`

---

## 5 Segment chính — High-Level Fit Matrix

> Type: Observation | Confidence: ✅ Verified | Source: Japan Immigration Services Agency 2025 + JASSO 2024, phiên 13/04/2026

| Segment | Size | JP level | Mazii fit | WTP | Priority |
|---------|------|----------|-----------|-----|----------|
| Technical Intern/SSW | ~500K+ (VN, ID, PH, MM) | N5-N3 mandatory | 🟢 Cao | 🟡 Mid-low | ⭐⭐⭐⭐ |
| Du học sinh (Ryugakusei) | 336K (CN, NP, VN, MM) | N5→N1 ladder | 🟢 Rất cao | 🟡 Mid-low | ⭐⭐⭐⭐⭐ (tổng hợp) |
| Engineer/Humanities/IS | 419K (CN, KR, VN, NP, IN) | N3-N1 typical | 🟡 Mid | 🟢 High | ⭐⭐⭐ |
| Permanent Residents | 947K | Variable | 🟡 Low-Mid | Variable | ⭐ (retention-only) |
| EPA Nurses/Careworkers | ~15K (PH, ID, VN) | N3 mandatory | 🟢 Cao (niche) | 🟡 Mid | ⭐⭐⭐ |

---

## High-Value User Segments — Ranked

> Type: Recommendation | Confidence: 🟡 Likely | Source: Research 13/04/2026, based on WTP × Frequency × Retention × Reach

| Rank | Segment | Rationale |
|------|---------|-----------|
| **1** | Vietnamese all-visas | Already winning (40% Play reviews VN). Defend + monetization optimization |
| **2** | Nepalese students | +71% YoY growth, zero competitor lock-in, cần setup reach |
| **3** | Chinese students + IT engineers | Largest sending country, disposable income, MOJi lock-in → hard |
| **4** | Indonesian TITP/SSW | Growing + ID source market social cover được |
| **5** | Filipino EPA + SSW | Niche urgent, B2B with JICWELS attractive |

**Anti-personas (KHÔNG target):**
- Western casual learner (English bubble, Jisho lock-in)
- Japanese-born nisei/sansei (native-adjacent)
- Permanent resident settled 5+ năm N2+ (retention-only, not acquisition)

---

## Key insights cho chiến lược

### OCR hero hypothesis — CONTESTED bởi data nội bộ (revision 15/04/2026)
> Type: Hypothesis | Confidence: ⚠️ Assumption (hạ từ 🟡 Likely — xem lý do dưới) | Source: Research 13/04/2026; revised `knowledge-base/insights/jp.md` 15/04/2026

- Reddit r/japanlife + GaijinPot + JLPT Samurai reviews đều đồng thuận: Yomiwa OCR là top recommendation cho "living in Japan" use case, không cho học từ sách
- User voice verify: "point camera at signs, menus, written text" = #1 use case khi sống ở Nhật
- Therefore: OCR hero cho Paid Ads targeting foreigners tại JP có evidence external mạnh (Reddit/GaijinPot, market nói chung). Giả thuyết này hiện đang **CONTESTED** bởi data sử dụng nội bộ của Mazii JP: OCR/Camera chỉ chiếm 0.5-1.1% tổng views (Firebase GA4, T3-T4/2026) và có độ dính thấp (user thử 1-2 lần rồi không quay lại). Rủi ro sai hướng KHÔNG giảm như đánh giá ban đầu — xem revision 15/04/2026 tại `knowledge-base/insights/jp.md`.
- **How to apply:** KHÔNG lead creative/ASO JP bằng OCR camera cho tới khi giải quyết mâu thuẫn evidence external (Reddit/GaijinPot) vs data nội bộ (0.5-1.1% views). Nếu cần chọn message lead trong lúc chờ verify thêm → ưu tiên dictionary lead (core usage nội bộ), test OCR như 1 trong nhiều angle chứ không phải mặc định.

### Pricing tier không fit low-income segments
> Type: Observation | Confidence: ✅ Verified | Source: Research 13/04/2026 + packages-pricing.md cross-reference

- Gói Daily JP Vĩnh viễn ¥5,300 = 2.8% thu nhập tháng Technical Intern (¥190K)
- = 4-6% thu nhập tháng du học sinh part-time (¥95K)
- Competitor: MOJi 辞書 $7.99/năm (~¥1,200/năm) dominant Chinese segment chứng minh low price unlocks volume
- Therefore: Need tier ¥900-1,500/tháng để serve TITP/SSW/Student segments
- **How to apply:** Khi plan monetization JP → segment-based pricing, không market-based. Test monthly tier thấp với sub-segment pre-commitment.

### Chinese + Nepalese = biggest zero-touchpoint opportunities
> Type: Observation | Confidence: ✅ Verified | Source: Research 13/04/2026

- Chinese: 930K residents (số 1) + 123K students (+7% YoY). MOJi 辞書 dominant.
- Nepalese: 300K residents + 64K students (+71% YoY). **Không có competitor dominant.**
- **Therefore:** 
  - Nepalese = **easier quick-win** — cần verify Mazii có Nepali UI/dictionary chưa. Nếu có, activate reach channels.
  - Chinese = **long-play** — cần business case CN localization + Xiaohongshu/Douyin UA trước khi commit
- **How to apply:** Expansion decisions cho JP → ưu tiên Nepalese trước Chinese về ROI.

### Reachability — 3 tier channels
> Type: Observation | Confidence: 🟡 Likely | Source: Research 13/04/2026

- **Tier 1 (active):** VN FB groups (100K+ members), VN source market social spillover (40% reach)
- **Tier 2 (partial):** ID source market, TW source market social
- **Tier 3 (zero):** Chinese (WeChat/Xiaohongshu), Nepalese (FB groups), Filipino (JICWELS network), Korean (Papago ecosystem)
- **Physical touchpoints chưa khai thác:** Nghiệp đoàn/supervising organizations (JITCO), language schools Tokyo/Osaka, EPA training centers PH/ID
- **How to apply:** UA strategy JP không chỉ Paid Ads + ASO — cần B2B partnership design cho Tier 3 + physical touchpoints.

### Technical Intern needs ≠ Engineer needs
> Type: Observation | Confidence: ✅ Verified | Source: Research 13/04/2026

- TITP Job: "help me not get fired because I couldn't understand safety instructions"
- Engineer Job: "help me transition from conversational to professional Japanese"
- TITP: time-scarce, income-scarce, kanji-shocked, dormitory-isolated
- Engineer: business etiquette, technical kanji, switching risk to native tools
- **Therefore:** Same product features, very different messaging + pricing + channels
- **How to apply:** Creative Paid Ads không được generic — tách theo segment intent (target FB groups, keywords Tokyo prefecture, income/device filters)

---

## Hành vi học / khó khăn / động lực học — theo quốc tịch (bổ sung 27/10/2026)

> Type: Observation + Hypothesis | Confidence: 🟡 Likely (mức tin cậy khác nhau theo từng quốc tịch, xem report gốc) | Source: `products/MA/Reports/Research/jp/2026/10/jp_research_all_20261027_foreign-worker-learning-behavior-vn-id-mm-np.md` — secondary research (cộng đồng công khai, YouTube, tin tức, học thuật), 4 segment Việt Nam/Indonesia/Myanmar/Nepal (Đài Loan đã loại khỏi phạm vi)

- Việt Nam: mặc cảm thân phận + phân tầng nội bộ theo diện visa chi phối tâm lý nhiều hơn bản thân việc học; rào cản mang tính cấu trúc (môi giới định hướng sai lệch bất kể bằng cấp), không chỉ năng lực học.
- Indonesia: Reddit chỉ phản ánh thiểu số đô thị-có học, KHÔNG đại diện đa số lao động phổ thông thật (83% theo MHLW) — tránh dùng riêng Reddit để suy ra persona Indonesia. Việc học được thể chế hoá qua chính quyền địa phương (≥20 tỉnh/huyện tài trợ lớp học), khác mô hình thương mại của Việt Nam.
- Myanmar: mẫu cực mỏng (14 bài công khai) — mọi kết luận ở mức 🟡/⚠️. Phát hiện đáng chú ý đã cross-check: thiếu tiếng Nhật dẫn tới hậu quả vật lý (vụ bạo hành lao động Hokkaido). Nhóm "hoạt động đặc định" (~20-22% theo thống kê chính thức) CHƯA xác minh được bản chất, chỉ có gợi ý gián tiếp liên quan tình hình chính trị quê nhà.
- Nepal: du học sinh + gia đình đi theo chiếm hơn 60% dân số Nepal tại Nhật, nhưng dữ liệu công khai chỉ có tiếng nói du học sinh. Động lực chủ đạo là dịch chuyển xã hội/thoát nghèo, không phải văn hoá.
- **Điểm chung cả 4 nước:** không có dữ liệu nào về giai đoạn SAU KHI đạt mục tiêu tiếng Nhật bắt buộc (không kết luận được độ bền động lực dài hạn) — đây là khoảng trống lớn nhất cần primary research mới lấp được.
- **How to apply:** Dùng report gốc khi cần viết content/định vị riêng từng quốc tịch — đừng chỉ đọc phần tóm tắt này, mỗi nước có nhiều finding + trích dẫn + nhãn độ tin cậy chi tiết hơn trong report gốc.

## Data Gaps — cần follow-up

> Type: Recommendation | Confidence: ✅ Verified | Source: Research 13/04/2026

- CR per acquisition source JP (đã flag trong `jp.md` từ 09/04/2026)
- Mazii user JP breakdown theo nationality (chỉ có proxy 40% VN reviews)
- Mazii localization status per language (Nepali/Tagalog/CN Traditional — chưa verified)
- Internal OCR usage analytics để validate hero hypothesis
- JLPT domestic JP examinees breakdown by nationality (JLPT official không public)

---

## Links

- **Research report chính:** `Reports/Research/jp_research_all_20260413_foreigners-in-japan.md`
- **Research hành vi học/khó khăn/động lực theo quốc tịch (27/10/2026):** `products/MA/Reports/Research/jp/2026/10/jp_research_all_20261027_foreign-worker-learning-behavior-vn-id-mm-np.md`
- **KB cross-reference:**
  - `insights/jp.md` — UA health, ASO audit, competitor-adjacent insights
  - `strategy/positioning-jp.md` — Positioning (Contender 19.3%), feature hero analysis
  - `insights/competitors.md` — Competitor deep profiles (MOJi, Yomiwa, Migii, etc.)
  - `product/global.md` + `product/packages-pricing.md` — Product + pricing context
