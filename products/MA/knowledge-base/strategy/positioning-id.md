# Positioning — Indonesia

> **Cập nhật:** 15/04/2026 | **Nguồn:** Market Share (Sensor Tower iOS 2025) + Business Metrics + Hypothesis Testing (CR analysis 15/04/2026)
> **Valid until:** 30/06/2026
> Positioning chi tiết thị trường Indonesia. Đọc khi cần phân tích vị thế, đối thủ, chiến lược tại ID.

---

## Vị thế

- **Position:** Contender (~16.6% DL share iOS 2025)
- **Download Rank:** #1
- **Trạng thái:** Growth
- **Chiến lược:** Fix CR trước (product hook + pricing test) → tăng giá SAU khi CR > 0.8%

> **Lý do đổi chiến lược (15/04/2026):** Chiến lược cũ "Tăng giá + scale volume" không phù hợp khi CR 0.49% — thấp nhất hệ thống. Tăng giá ở mức CR này sẽ giảm CR thêm, phản tác dụng. Cần fix conversion trước, tăng giá khi nền CR ổn định.

## Competitive Landscape

| App | DL (iOS 2025) | Ghi chú |
|-----|---------------|---------|
| **Mazii** | #1 | Rank 1 nhưng share chỉ 16.6% |
| Migii JLPT | #2, ~29.4K | Đối thủ sát nhất — owns "JLPT prep" positioning |
| MARU | #3, ~26.4K | Growing presence, chưa audit kỹ |
| Takoboto | ~1.6M DL Android | Free dictionary, đe dọa lớn ở Android |
| Duolingo | ~3.5M DL ID | Mass market "learn Japanese", khác segment |

**Ghi chú:** DL rank #1 nhưng share chỉ 16.6% — market phân tán, nhiều app nhỏ chia nhau share.

## Hypothesis — Tại sao CR thấp

> **Cập nhật:** 15/04/2026 | **Nguồn:** Hypothesis testing từ BM, Play Console, Retention data, IAP data
> **Kết luận:** CR thấp do **user lifecycle** (H2 ~70%) + **product-market fit gap** (H1 ~30%)

### H2: User lifecycle — chưa đi Nhật, chưa cần premium (~70%)

90% user Android ID là school students (SMA/SMK). Nhu cầu chính là luyện JLPT, phỏng vấn, chuẩn bị hồ sơ SSW — giai đoạn "pre-Japan". Dictionary = nice-to-have (chưa sống/làm việc ở Nhật).

**Bằng chứng:**

| Test | Kết quả | Ý nghĩa |
|------|---------|---------|
| iOS vs Android CR (cùng product) | iOS 2.08% vs Adr 0.49% — gap 4.2x | iOS user (giàu hơn, career-oriented) convert ngang market khác. Vấn đề ở user demographics, không phải product |
| ID iOS CR vs other market Adr CR | ID iOS 2.08% ≈ VN Adr 1.67%, TW Adr 1.54% | Khi user có purchasing power, CR comparable |
| JLPT seasonal pattern | CR prep months (T6, T11) = 0.54% vs post-exam (T1, T8) = 0.40% | Khi cần thi cấp bách, WTP tăng |
| Denominator effect | User giảm 50% (T4/25→T3/26) nhưng CR tăng 0.38%→0.61% | Casual users rời đi → remaining users chất lượng cao hơn |
| IAP behavior | ID avg revenue/purchase = $9.33 vs JP $22.06 | User ID chọn gói rẻ/ngắn nhất — chưa cam kết lâu dài |

**Confidence:** 🟡 Likely — data cross-platform rõ ràng, chưa có user survey trực tiếp xác nhận.

### H1: Product-market fit gap — thiếu daily hook cho pre-Japan (~30%)

App hiện tại serve tốt "post-Japan user" (dictionary hàng ngày). Nhưng "pre-Japan user" (90% ID) cần JLPT practice, progress tracking — những thứ tạo lý do quay lại hàng ngày mà app chưa đủ strong.

**Bằng chứng:**

| Test | Kết quả | Ý nghĩa |
|------|---------|---------|
| D7→D30 retention gap | ID Adr: 4.9%→2.3% (rơi 53%). JP: 12.4%→11.9% (rơi 4%) | User ID mở ngày đầu OK, nhưng không quay lại sau tuần 1 |
| Cross-market D30 | ID 2.3% vs JP 11.9%, VN 8.8%, TW 4.8% | ID thấp nhất — product chưa giữ user ID |
| Feature gating | JLPT: chỉ 3 đề free → premium. Minitest: có nhưng không có streak/daily hook | Pre-Japan users chạm paywall quá sớm mà chưa thấy đủ giá trị |

**Confidence:** 🟡 Likely — retention data rõ, cần A/B test product hook để confirm.

### What NOT causes low CR

| Giả thuyết | Status | Lý do loại |
|------------|--------|------------|
| Product bị lỗi / rating thấp | ❌ Loại | Rating 4.57 sao, D1 16.8% (acceptable) |
| Thiếu discoverability | ❌ Loại | Brand search "mazii" +17.3%, generic "kamus bahasa jepang" stable |
| Competition lấy user | ⚠️ Chưa loại hẳn | Cần audit MARU (#3), nhưng không giải thích iOS/Adr gap |

## Feature Positioning

| Dimension | Assessment | Evidence |
|-----------|-----------|----------|
| Current hero feature | **Dictionary** (kamus) | Giữ nguyên hero — brand identity, ASO title lead |
| JLPT | **Nâng từ "secondary seasonal" → year-round prominent** | 90% user ID cần JLPT year-round (school exam + SSW visa bắt buộc N4+). Không chỉ seasonal quanh T7/T12 |
| Hero đã dominate? | Chưa — ID share 16.6% (Contender), Growth stage, market phân tán | DL rank #1 nhưng share thấp |
| Adjacent niches | JLPT (year-round cho 90% SMA/SMK + SSW), Career path (10% high-value) | KB insights/id.md — SSW demand +33% YoY |
| Recommendation | **Giữ Dictionary hero** nhưng JLPT messaging year-round (không chỉ seasonal). Paywall/ASO phải mention JLPT prominently bên cạnh Dictionary | Hypothesis test: 90% user cần JLPT, D7→D30 drop vì thiếu daily JLPT hook |
| Test design | A/B test: Dictionary+JLPT balanced creative vs Dictionary-only creative (Paid Ads + ASO subtitle) | 4 tuần, metric: CTR, CVR, D7 retention |

## Key truyền thông

> **Status:** DRAFT — chờ Pricing A/B test (P0) + messaging A/B test
> **Report đầy đủ:** `Reports/Brand/id_brand_all_20260414_positioning-strategy-key-message.md`
> **Blocking:** Pricing A/B test — CR 0.49% có thể là pricing issue, không chỉ positioning.

**Positioning direction:** Focus high-value users (Career + SSW) — "Bước đệm cho sự nghiệp Nhật Bản." School/anime segment tự nhiên dùng free tier nhưng messaging KHÔNG target họ.

**Core messages — 2-tier strategy:**

| Context | Core message | Mục đích |
|---------|-------------|----------|
| **Tier 1: ID listing** (entry) | *Serius mau ke Jepang? Latihan JLPT dan kamus lengkap, satu aplikasi* | Thu hút tất cả segment — functional clarity |
| **Tier 2: Paywall/in-app** (upgrade) | *Langkah pertamamu menuju Jepang* ("Bước đầu tiên của bạn đến Nhật Bản") | Convert serious learners — career/SSW motivation |
| **Paywall CTA** | *Akses 100 soal JLPT + kamus offline* | Thay "Mở khóa tất cả tính năng" — specific value, JLPT lead |
| **EN listing** (catch-all) | *Japanese doesn't have to be hard* | Đa quốc tịch, functional-emotional |

**Anti-messages:** "Kamus terbaik" (dictionary commodity), "Lulus JLPT pasti" (Migii red ocean), "Belajar Bahasa Jepang" (Duolingo territory), "Gratis" (race to bottom), "Nonton anime tanpa subtitle" (low-value segment), "Fitur lengkap" (quá generic, không justify premium)

**Feature hero trong messaging:** Dictionary + JLPT balanced. ASO title: "Mazii - Kamus Jepang & JLPT". Feature hero là biến A/B test.

## CR Improvement Roadmap

> **Cập nhật:** 15/04/2026 | **Nguồn:** Hypothesis testing — Leader MKT approve
> 3 track song song, 4 phase (16 tuần). Gate giữa mỗi phase.

### Track 1: Product Hook (fix D7→D30 retention)

| # | Action | Chi tiết | Priority |
|---|--------|---------|----------|
| P1 | JLPT Daily Quiz | 1 quiz/ngày 5 câu, streak tracking, push reminder. Gate: free 7 ngày → premium | P0 |
| P2 | Progress Path "Road to N4" | Visual milestone: "Bạn đã hoàn thành 40% N5 → N4". Dựa trên minitest + vocab learned | P1 |
| P3 | JLPT Gate rebalance | Hiện tại: 3 đề free → premium. Test: 5 đề free (tăng sampling, giảm friction) | P1 |
| P4 | Bahasa UI completion | 6/10 → 10/10. Audit full Bahasa Indonesia coverage | P1 |

### Track 2: Pricing Test (tách pricing issue khỏi product issue)

| # | Action | Chi tiết | Priority |
|---|--------|---------|----------|
| $1 | A/B test monthly Rp49K vs Rp79K | Firebase Remote Config. Metric: CR free→paid, revenue/user, total revenue. 4 tuần | P0 (blocking) |
| $2 | JLPT Season Bundle | Gói 3 tháng đặc biệt trước JLPT (T4-T6, T9-T11). Pricing: Rp149K (vs daily Rp119K×1 = giảm ~25%) | P1 |
| $3 | Weekly plan test | Rp25K/tuần cho ID only. Test "micro-commitment" cho price-sensitive segment | P2 |

### Track 3: Messaging Alignment

| # | Action | Chi tiết | Priority |
|---|--------|---------|----------|
| M1 | ASO metadata: JLPT prominent | ID listing: title "Mazii - Kamus Jepang & JLPT". Subtitle mention cả dictionary + JLPT prominently | P0 |
| M2 | Paywall copy shift | "Akses 100 soal JLPT + kamus offline" thay "Mở khóa Premium". A/B test variant | P0 |
| M3 | Paid Ads creative: 70% JLPT/career angle | 3 variants: SSW visa path, career at JP company, JLPT countdown. 30% dictionary/general | P1 |
| M4 | Push noti JLPT calendar | Registration opens, 90-day countdown, 30-day, 7-day, post-exam "tiếp tục lên N3" | P1 |

### 4-Phase Timeline

| Phase | Tuần | Focus | Gate sang phase tiếp |
|-------|------|-------|---------------------|
| 0: Foundation | 1-4 | Pricing A/B live + Bahasa audit + ASO metadata update | Pricing test running |
| 1: Test | 5-8 | JLPT daily quiz MVP + paywall copy A/B + paid ads creative test | CR > 0.6% hoặc pricing result clear |
| 2: Expand | 9-12 | Progress Path UI + JLPT Season Bundle + social content shift | CR > 0.8% target |
| 3: Commit | 13-16 | Full messaging overhaul + evaluate tăng giá nếu CR improved | CR stable > 0.8%, revenue tăng |

### Falsification — khi nào dừng/đổi hướng

1. **Pricing A/B:** Rp49K tăng CR >50% nhưng revenue neutral → vấn đề IS pricing, adjust pricing strategy thay vì product
2. **JLPT daily quiz:** D7 retention không cải thiện >2pp sau 4 tuần → quiz format sai, cần user research trước khi iterate
3. **CR vẫn < 0.6% sau Phase 2** → problem deeper (market WTP structurally low), shift sang monetization model khác (AdMob optimization, freemium+ with ads)

### KPI Targets

| Metric | Current (Q1/2026) | Target Phase 2 | Target Phase 3 |
|--------|-------------------|----------------|----------------|
| CR_Tổng Adr | 0.49% | 0.65% | 0.80% |
| CR_NU Adr | 0.74% | 1.00% | 1.20% |
| D7 Retention | 4.9% | 6.5% | 8.0% |
| D30 Retention | 2.3% | 3.5% | 5.0% |
| ARPPU | 288K | 280K (chấp nhận giảm nếu giá giảm) | 300K+ |

## Dept-specific Notes

### ASO
- **Title target:** "Mazii - Kamus Jepang & JLPT" (hiện tại cần check)
- **Keyword landscape:** Brand "mazii" +17.3%, generic "kamus bahasa jepang" stable (-0.4%), long-tail giảm -74%
- **Store CR:** 35% (T4/2025) → 27% (T3/2026) — cần refresh screenshots/description
- **Action:** M1 (ASO metadata update) — P0

### Paid Ads
- **Channel:** Google Ads 91-100% conversions, CPI tăng từ 750 → 1,105 VND
- **Organic cannibalization:** Google UAC hiển thị ads trên Play Store search → attribution shift organic → paid
- **Creative:** Chưa refresh > 11 tháng. Cần localized Bahasa creative
- **Action:** M3 (70% JLPT/career creative) + test pause UAC 2 tuần để đo true organic — P1

### Social
- Instagram ID: có data đến 31/03/2026 (380 posts)
- **Content shift đề xuất:** 30% Career success stories + 20% SSW/Visa tips + 20% JLPT tips + 20% Anime/Fun + 10% Testimonials
- **Action:** Chờ Phase 2 (sau khi validate messaging direction qua Paid Ads)

## Q2/2026 Constraints + Direction

> **Cập nhật:** 17/04/2026 | **Nguồn:** Leader MKT - LuongTD direct
> Constraints ngoài CR Roadmap section đã có. KHÔNG tăng giá (market price-sensitive), KHÔNG build Daily Quiz feature Q2 (dev resource chưa rõ).

### Q2 Target Audience focus

| Segment | Base | WTP | Approach |
|---|---|---|---|
| SSW/Tokutei Ginou | ~10% | 3/5 | JLPT N4 mandatory cho visa |
| Career learner | ~5-10% | 5/5 | N3-N2 cho công ty Nhật tại ID |
| School student | ~90% | 1/5 | KEEP as entry point free tier, KHÔNG push out, KHÔNG over-target Paid Ads |
| Anime fan | — | low | moderate entry point |
| Corporate B2B | — | — | DEFER Q3 |

### Monetization constraints

- KHÔNG tăng giá, KHÔNG tăng ARPPU
- Fix CR tại giá hiện tại (Rp49K monthly)
- Test pricing **DOWNWARD** hoặc **BUNDLE** (total amount không tăng per user): weekly micro-plan Rp19K/week, Season Bundle Rp99K/3 months
- Focus volume buyers + paywall optimization

### Retention approach (KHÔNG build feature mới Q2)

- KHÔNG build Daily Quiz feature Q2 (dev resource unclear)
- Leverage EXISTING asset: **notebook từ vựng JLPT N5-N1 + từ vựng ngành nghề** đã có trong app
- Marketing campaign quanh notebook: "Langkah Jepang 30 hari" challenge, push daily reminder, gamify qua analytics/push, content + KOL demo
- Target realistic (marketing-only): D7 4.9% → 5.5%, D30 2.3% → 3.0%

### Constraint Ramadan

- T2-T3/2026 distort data, T4 là clean baseline tháng đầu
- Tất cả A/B test GATE by T4 clean data

### Asset có sẵn

- ASO Bahasa Indonesia
- Social channels ID riêng
- KOL/KOC ID network
- Partnership trung tâm dạy tiếng Nhật ID (INBOUND only, giống VN/JP, KHÔNG outreach)
- In-App notebook JLPT N5-N1 + notebook từ vựng ngành nghề
- Bahasa Indonesia UI 6/10 (in-progress → 10/10 T4-T5)

## Lịch sử thay đổi

| Ngày | Thay đổi | Nguồn |
|------|----------|-------|
| 15/04/2026 | **Major update:** Thêm Hypothesis section, sửa chiến lược (fix CR trước → tăng giá sau), nâng JLPT từ secondary seasonal → year-round prominent, thêm CR Improvement Roadmap 4-phase, cập nhật Dept Notes, thêm Tier 2 paywall message + CTA, thêm competitors Takoboto/Duolingo | Hypothesis testing CR — Leader MKT (LuongTD) |
| 14/04/2026 | Thêm section "Key truyền thông" template | Leader MKT yêu cầu |
| 08/04/2026 | Initial: Contender 16.6%, rank #1 (market phân tán) | UA Leader phân tích |
