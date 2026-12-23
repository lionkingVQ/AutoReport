# Migii Sensei v1 — Ước lượng chi phí vận hành hàng tháng

> **Ngày:** 2026-09-17
> **Tác giả:** TrungTK (PM) + Claude (phân tích)
> **Trạng thái:** Draft — giá Premium Plus chưa chốt, cần thêm data giá AI competitor
> **Liên quan:** [[2026-09-10-ai-sensei-v1-PRD-draft]] · [[2026-09-10-ai-sensei-response-engine-spec]]

---

## 1. Tóm tắt

Báo cáo ước lượng chi phí LLM hàng tháng cho tính năng Migii Sensei v1 khi launch toàn bộ thị trường, dựa trên:
- Data GA4 thực tế T7-T8/2026
- Chi phí per-call từ AI Dev (benchmark thật)
- Mục tiêu adoption từ PRD

**Kết luận chính:**
- **Chi phí LLM dự kiến: $1,000–$5,000/tháng** tùy giai đoạn adoption
- **Learning Report narrative: weekly** (daily gấp 7.5x chi phí, không khả thi ở $0.20/query)
- **Giá Premium Plus cần cao hơn Premium: +$6–30/gói** tùy duration để cover chi phí AI
- **Guardrail cost/revenue:** đề xuất 25% giai đoạn launch → 15% khi mature

---

## 2. Data nền — GA4 JLPT T7-T8/2026

### 2.1 Tổng quan

| Metric | T7 (tháng thi JLPT) | T8 (bình thường) | Dùng cho tính toán |
|---|---|---|---|
| MAU tổng | 345,528 | 330,252 | **330K** |
| New users | 191,915 | 199,543 | |
| Sessions | 879,005 | 769,199 | |
| DAU trung bình | ~18,900 | ~17,000 | **17K** |
| DAU/MAU | 5.5% | 5.1% | **5.1%** |
| App MAU (Android+iOS) | 241K | 209K | **209K** |
| Web MAU | 103K | 124K | |
| Sessions/user (iOS) | 3.51 | — | |
| Sessions/user (Android) | 3.26 | — | |

### 2.2 Revenue & Purchasers

| Metric | T7 | T8 | Trung bình |
|---|---|---|---|
| Purchasers | 1,470 | 1,265 | **~1,350/tháng** |
| Revenue | $66,884 | $76,282 | **~$71.5K/tháng** |
| Revenue split | iOS 79% / Android 21% | | |
| ARPU per purchaser | $45.5 | $60.3 | **~$53** |

### 2.3 Platform breakdown (T7-T8)

| Platform | MAU T7 | MAU T8 |
|---|---|---|
| Android | 149,077 | 128,695 |
| iOS | 91,810 | 79,853 |
| Web | 103,492 | 123,919 |

### 2.4 DAU chi tiết T8

| Khoảng | DAU |
|---|---|
| Thấp nhất (T8) | 12,672 (ngày 08/08, cuối tuần) |
| Cao nhất (T8) | 27,975 (ngày 27/08, gần kỳ thi) |
| Trung bình | ~17,000 |

### 2.5 Ước lượng Premium active base

| Dữ liệu | Giá trị |
|---|---|
| New purchasers/tháng | ~1,350 |
| Avg subscription duration (estimate) | ~6 tháng |
| Steady-state active subs | ~8,100 |
| Lifetime buyers tích lũy | ~3,000–4,000 |
| **Tổng Premium active ước tính** | **~11,000–12,000** |

---

## 3. Tham số chi phí AI — Từ AI Dev

| Hạng mục | Đơn giá | Ghi chú |
|---|---|---|
| **Q&A (chip hoặc free text)** | **trung bình $0.004/call** | Bao gồm: intent classifier + context builder + LLM response + post-check |
| Q&A trường hợp nặng nhất | $0.01/call | Khi context kéo thêm dữ liệu hệ thống nhãn (236 nhãn) |
| **Narrative cá nhân hóa** | **tối đa $0.20/query** | Learning Report personalized (Mode C Wave 2) |

### Quota config (PRD)

| Tier | Chip | Free text | Ghi chú |
|---|---|---|---|
| Guest | ❌ Yêu cầu đăng nhập | ❌ | |
| Free | 3 lượt/ngày | ❌ | `quota_free = 3` |
| Premium | 3 lượt/ngày | ❌ | `quota_premium = 3` (= Free ở v1) |
| Premium Plus | Không giới hạn | 20 lượt/ngày | `quota_plus_free_text = 20` |

---

## 4. Mô hình chi phí — Toàn bộ thị trường, Learning Report weekly

### 4.1 Giả định

| Tham số | Giá trị | Nguồn |
|---|---|---|
| App MAU (baseline) | 209K | GA4 T8 |
| Logged-in app users | ~136K (~65% app MAU) | Estimate — Sensei yêu cầu login |
| Adoption target | 25% MAU (PRD) | Tăng dần: 10% → 18% → 25% |
| Sessions/user/tháng (app) | 3.3 | GA4 T7-T8 |
| Avg calls/Free-Premium user/tháng | 6–10 | Capped bởi quota 3/ngày |
| Avg calls/Plus user/tháng | 130–150 | Chips unlimited + free text |
| trial_reset | Daily | Khuyến nghị cho conversion funnel |
| Learning Report refresh | **Weekly** | Quyết định PM 17/09 |

### 4.2 Chi phí theo giai đoạn

#### Giai đoạn 1 — Tháng đầu (adoption 10%)

| Segment | Users | Calls/user/tháng | Tổng calls |
|---|---|---|---|
| Free/Premium trial | 13,000 | 6 | 78,000 |
| Premium Plus | 500 | 130 | 65,000 |
| **Tổng Q&A** | | | **143,000** |

| Hạng mục | Tính toán | Chi phí |
|---|---|---|
| Q&A | 143,000 × $0.004 | **$572** |
| Weekly narrative | 500 users × 4 tuần × $0.20 | **$400** |
| **Tổng tháng 1** | | **$972** |

#### Giai đoạn 2 — Tháng 3 (adoption 18%)

| Segment | Users | Calls/user/tháng | Tổng calls |
|---|---|---|---|
| Free/Premium trial | 23,500 | 8 | 188,000 |
| Premium Plus | 1,200 | 140 | 168,000 |
| **Tổng Q&A** | | | **356,000** |

| Hạng mục | Tính toán | Chi phí |
|---|---|---|
| Q&A | 356,000 × $0.004 | **$1,424** |
| Weekly narrative | 1,200 × 4 × $0.20 | **$960** |
| **Tổng tháng 3** | | **$2,384** |

#### Giai đoạn 3 — Tháng 6 (adoption 25%, đạt target PRD)

| Segment | Users | Calls/user/tháng | Tổng calls |
|---|---|---|---|
| Free/Premium trial | 32,000 | 10 | 320,000 |
| Premium Plus | 2,500 | 150 | 375,000 |
| **Tổng Q&A** | | | **695,000** |

| Hạng mục | Tính toán | Chi phí |
|---|---|---|
| Q&A | 695,000 × $0.004 | **$2,780** |
| Weekly narrative | 2,500 × 4 × $0.20 | **$2,000** |
| **Tổng tháng 6** | | **$4,780** |

### 4.3 Tổng hợp chi phí

| Giai đoạn | Q&A | Narrative (weekly) | **Tổng** |
|---|---|---|---|
| Tháng 1 | $572 | $400 | **$972** |
| Tháng 3 | $1,424 | $960 | **$2,384** |
| Tháng 6 | $2,780 | $2,000 | **$4,780** |

> **Chi phí chưa bao gồm:** Infrastructure (hosting Sensei Engine, Redis, DB: ước tính +$50–200/tháng), BTV review flagged responses (nhân sự), golden set trước beta (one-time).

---

## 5. Weekly vs Daily narrative — Phân tích loại trừ

| | Weekly | Daily | Gấp |
|---|---|---|---|
| Số query/Plus user/tháng | 4 | 30 | 7.5x |
| Cost/Plus user/tháng | $0.80 | $6.00 | 7.5x |
| Cost/Plus user/năm | $9.60 | $72.00 | 7.5x |
| Tổng narrative (2,500 Plus, tháng 6) | $2,000 | $15,000 | 7.5x |
| Tổng LLM cost tháng 6 | $4,780 | $17,780 | 3.7x |
| Narrative chiếm % tổng | 42% | 84% | |

**Quyết định PM (17/09): Weekly refresh.**

Điều kiện chuyển sang daily trong tương lai:
- AI Dev optimize cost/narrative query xuống **≤ $0.03** (giảm 85% so với hiện tại $0.20)
- Hoặc chuyển sang template + data (deterministic, $0) cho daily, chỉ dùng LLM cho summary tuần

---

## 6. Phân tích giá Premium Plus

### 6.1 Chi phí AI per Plus user

| Hạng mục | /tháng | /3 tháng | /năm |
|---|---|---|---|
| Q&A (150 calls × $0.004) | $0.60 | $1.80 | $7.20 |
| Weekly narrative (4 × $0.20) | $0.80 | $2.40 | $9.60 |
| **Tổng AI cost/user** | **$1.40** | **$4.20** | **$16.80** |

### 6.2 Giá Premium hiện tại (JLPT, best-sellers)

| Gói | VN (VND) | JP (¥) | US ($) | Ghi chú |
|---|---|---|---|---|
| 3 tháng Standard | 529K | ¥4,080 | $28.99 | |
| 3 tháng (free trial 3d) | 479K | ¥3,700 | $25.99 | |
| 1 năm Super Holiday | 649K | ¥5,280 | $29.99 | ⭐ TOP #1 (163 units T7) |
| 1 năm Holiday | 739K | ¥5,780 | $34.99 | |
| 1 năm Standard | 839K | ¥6,280 | $39.99 | |
| Lifetime Holiday | 2,249K | ¥16,980 | $99.99 | |

### 6.3 Delta giá tối thiểu (Apple/Google lấy 30%)

| Mục tiêu | Công thức | Delta cho 3M | Delta cho 1Y |
|---|---|---|---|
| **Hòa vốn AI** | AI cost / 0.70 | +$6.00 | +$24.00 |
| **Margin 50% trên AI cost** | AI cost / 0.35 | +$12.00 | +$48.00 |

### 6.4 Guardrail cost/revenue — Đề xuất theo giai đoạn

| Giai đoạn | Cost/Revenue target | Lý do |
|---|---|---|
| Launch (0–6 tháng) | ≤ 25% | Invest to grow, chấp nhận margin thấp ban đầu |
| Growth (6–12 tháng) | ≤ 20% | Optimize model/prompt giảm cost |
| Mature (12+ tháng) | ≤ 15% | Scale + batch optimization + giá có thể điều chỉnh |

### 6.5 Giá Premium Plus — ✅ ĐÃ CHỐT Moderate (+50-60%) ngày 24/09/2026

> Chốt kịch bản Moderate sau khi benchmark 6 competitor (Bunpro, LingoDeer, SuperChinese, HelloChinese, Todai, ELSA Speak). Chi tiết benchmark: xem file `2026-09-24-migii-sensei-v1-ai-pricing-research.xlsx` sheet "Competitor Benchmark". Cần A/B test trước khi release chính thức.

> ⚠️ **Cập nhật 28/09 — giá đang chạy trên store đã đổi theo mốc chuẩn ×1,5** (Premium Plus = Premium cùng thời hạn và cùng loại sale × 1,5; AI Plus theo luật chống lách giá). Bảng dưới là bản 24/09, **đã lỗi thời**. Giá đang chạy: PRD Migii Sensei §F.3 · `shared-migii-product/JLPT/prd/2026-09-26-premium-plus-price-standard-proposal.xlsx`. Thay đổi chính: VN Plus 1 năm 1.299.000 → 1.259.000đ; AI Plus VN 329k / 479k / 619k (T2 / T3 / T4); KR ₩11.900 / ₩21.900 / ₩38.900; TW Plus 3 tháng 790 → 1.140 (Proposal cũ lấy nhầm giá Premium 1 tháng).

**✅ Giá chốt — Kịch bản Moderate (+50-60% vs Premium Standard):**

| Thị trường | Plus 3M (KR: 6M) | Plus 1Y Standard | Plus 1Y Holiday | Plus 1Y Super Holiday | AI cost % net 3M | AI cost % net 1Y |
|---|---|---|---|---|---|---|
| **VN** | 799,000 | 1,299,000 | 1,149,000 | 999,000 | 14% | 9% |
| **JP** | ¥5,980 | ¥9,800 | ¥8,800 | ¥7,800 | 14% | 10% |
| **KR** | ₩62,000 (6M) | ₩78,000 | ₩68,000 | ₩62,000 | 14% | 10% |
| **ID** | 329,000 IDR | 499,000 | 439,000 | 389,000 | 16% | 11% |
| **TW** | 790 TWD | 1,490 | 1,290 | 1,090 | 14% | 8% |
| **US** | $39.99 | $59.99 | $52.99 | $46.99 | 15% | 8% |

> - Holiday và Super Holiday Plus: giữ tỉ lệ discount tương tự Premium (~-12% và ~-23% vs Standard)
> - KR dùng 6 tháng thay 3 tháng theo cấu trúc gói hiện tại
> - **Không bán Lifetime Plus** — đúng pattern toàn ngành

**Kịch bản B — Aggressive (+80-100%) — tham chiếu, không chọn:**

| Gói Plus | US | VN | JP | KR | ID | TW | AI cost % rev |
|---|---|---|---|---|---|---|---|
| **3 tháng** | $49.99 | 999K | ¥7,500 | ₩78,000 (6M) | 399K IDR | 990 TWD | ~12% |
| **1 năm** | $69.99 | 1,499K | ¥10,800 | ₩92,000 | 599K IDR | 1,790 TWD | ~10% |

### 6.6 Tham chiếu nội bộ — Giá AI products eUp đã bán

| Product | Gói | US | VN | Ghi chú |
|---|---|---|---|---|
| HSK MiA 1Y Standard | Subscription | $59.99 | 1,499K | AI Writing & Chatbot |
| HSK MiA 1Y Holiday | Subscription | $34.99 | 899K | Discount |
| HSK MiA Lifetime Super Holiday | IAP | — | 999K | |
| TOPIK Premium+AI 1Y Standard | Subscription | $49.99 | 1,599K | Bundle Premium + AI |
| TOPIK Premium+AI 1Y Super | Subscription | $39.99 | 1,279K | Discount |
| TOPIK MiA Plus 1Y | Subscription | $20.99 | 549K | AI add-on riêng |

### 6.7 Cần bổ sung trước khi chốt giá

- [ ] Khảo sát giá gói AI của competitor JLPT (Bunpro AI, Renshuu, Todai, LingoDeer AI, Duolingo Max)
- [ ] Willingness-to-pay survey hoặc conjoint analysis với user Premium hiện tại
- [ ] A/B test pricing trên 1-2 thị trường trước khi mở toàn bộ
- [ ] Xác nhận SKU naming convention cho Plus (đề xuất: `mytest_jlpt_plus_{duration}`)
- [x] Giá upgrade từ Premium → Plus (differential pricing cho existing subscribers) → xem 6.8 (AI Plus)
- [x] Giá Lifetime Plus (nếu có) → không bán Lifetime Plus; Lifetime mua AI Plus theo kỳ, xem 6.8

### 6.8 Gói AI Plus — ✅ Chốt luật + giá VN/KR ngày 24/09/2026

**Mô hình bán theo tệp user:**

| Tệp | Gói mời | Loại gói |
|---|---|---|
| Free | Premium Plus 1 năm · 3 tháng (KR: 6 tháng) | Thuê bao tự gia hạn |
| Premium có thời hạn | **AI Plus theo bậc** số ngày Premium còn lại — AI hết cùng ngày Premium | Mua 1 lần (non-renewing / one-time) |
| Premium Lifetime | **AI Plus 1 năm · 3 tháng** (KR: 6 tháng) | Theo kỳ |

Chuyển khoản và IAP dùng chung product ID → mọi gói có giá cố định.

**Bậc AI Plus cho Premium có thời hạn:** T1 ≤30 ngày (không bán, mời Premium Plus) · T2 31–90 · T3 91–180 · T4 > 180 ngày (Sensei theo đúng hạn Premium, kể cả > 365 ngày).

**Luật giá (chống lách giá):**

```
Giá AI Plus bậc ≥ Premium Plus Standard − Premium rẻ nhất cùng thời hạn
                   (tính cả Holiday, Super Holiday, free trial)
T2 ↔ gói 3 tháng · T4 ↔ gói 1 năm · T3 nằm giữa T2 và T4
AI Plus Lifetime dùng chung giá: 1 năm = T4 · 3 tháng = T2 (KR: 6 tháng = T3)
```

Lý do đổi từ luật "chênh lệch Standard − Standard" (bản nháp cùng ngày: T2 279k / T3 369k / T4 469k): Premium bán chạy nhất là **1 năm Super Holiday 649k** → 649k + 469k = 1.118k, rẻ hơn Premium Plus 1 năm Standard 1.299k (lỗ hổng 181k). Premium 3 tháng free trial 479k + 279k = 758k < Premium Plus 3 tháng 799k (lỗ hổng 41k).

**Giá chốt VN:**

| Bậc / gói | Tính | Tối thiểu | Giá |
|---|---|---|---|
| T2 = AI Plus 3 tháng | 799k − 479k (Premium 3M free trial) | 320k | **329.000đ** |
| T3 | giữa T2 và T4 | — | **499.000đ** |
| T4 = AI Plus 1 năm | 1.299k − 649k (Premium 1Y Super Holiday) | 650k | **659.000đ** |

Kiểm tra: 649k + 659k = 1.308k ≥ 1.299k ✅ · 479k + 329k = 808k ≥ 799k ✅ · so với Premium Plus Super Holiday 999k ✅.

**Giá chốt KR:**

| Bậc / gói | Tính | Giá |
|---|---|---|
| T2 | Không có Premium Plus 3 tháng ở KR; giữ mức thấp theo tỷ lệ ngày | **₩11.000** |
| T3 = AI Plus 6 tháng | ₩62.000 − ₩41.900 (Premium 6M) = ₩20.100 | **₩23.000** |
| T4 = AI Plus 1 năm | ₩78.000 − ₩38.900 (Premium 1Y Super Holiday) = ₩39.100 | **₩40.000** |

**Chi phí AI (gói Lifetime tự gánh vì không có doanh thu Premium đi kèm):** hòa vốn sau phí store 30% = $6 / 3 tháng, $24 / năm (user dùng nhiều, mục 6.1). VN 329k (~$13) và 659k (~$26) đều trên ngưỡng.

**Đánh đổi đã chấp nhận:** user Premium giá Standard (839k) còn 300 ngày trả tổng 1.498k, đắt hơn mua thẳng Premium Plus 199k — để đóng lỗ hổng mà vẫn giữ 1 giá mỗi bậc.

**Còn mở:**
- [ ] Giá AI Plus JP / ID / TW / US theo cùng luật
- [ ] TW: Premium Plus 3 tháng 790 TWD chỉ +4% so với Premium 3 tháng iOS 760 → cần xem lại trước khi tính AI Plus TW
- [ ] JP: giá Premium 3 tháng khác nhau iOS ¥4.500 / Android ¥4.080 → lấy giá thấp hơn khi tính
- [ ] Có chạy sale cho AI Plus không (nếu có phải kiểm tra lại luật với giá Premium sale thấp nhất)
- [ ] Mức giá thực trên store: chọn mức gần nhất không thấp hơn số trên

---

## 7. Sensitivity analysis — Các biến ảnh hưởng lớn nhất

| Biến | Thay đổi | Ảnh hưởng tới tổng chi phí tháng 6 |
|---|---|---|
| **Cost/Q&A call** | $0.004 → $0.008 (gấp đôi) | +$2,780 (+58%) |
| **Cost/narrative query** | $0.20 → $0.10 (giảm nửa) | -$1,000 (-21%) |
| **Plus users** | 2,500 → 5,000 (gấp đôi) | +$3,640 (+76%) |
| **Free/Premium adoption** | 25% → 35% | +$1,280 (+27%) |
| **trial_reset** | daily → total (one-time 3 calls) | -$800 (-17%) |
| **Weekly → Daily narrative** | 4 → 30 queries/user | +$13,000 (+272%) ⚠️ |

**Biến nhạy cảm nhất:** Số lượng Plus users và tần suất narrative refresh.

---

## 8. Roadmap tối ưu chi phí

| Giai đoạn | Action | Impact |
|---|---|---|
| Pre-launch | Golden set 200 câu (mode A) + 100 câu (mode B), BTV chấm | Quality gate, $0 ongoing |
| Launch | Weekly narrative, model nhẹ (gpt-4.1-mini) cho chips | Baseline cost |
| Tháng 2 | Monitor table stakes intent ratio (>60% → redesign chips) | Giảm calls không giá trị |
| Tháng 3 | Evaluate narrative cost — nếu avg < $0.10 → giữ; nếu gần $0.20 → optimize prompt | -20-50% narrative cost |
| Tháng 6 | Xem xét batch pre-compute narrative thay vì on-demand | Có thể dùng model rẻ hơn cho batch |
| Tháng 6+ | Nếu cost/revenue > 20% → hạ model tier qua config, không cần release | Emergency lever |

---

## Phụ lục A — Công thức tính

```
Monthly LLM Cost =
  (Free_Premium_trial_users × avg_calls_per_month × $0.004)
+ (Plus_users × avg_calls_per_month × $0.004)
+ (Plus_users × 4_weeks × $0.20)

Minimum Plus retail price (breakeven) =
  AI_cost_per_period / 0.70

Minimum Plus retail price (target margin X%) =
  AI_cost_per_period / (0.70 × X%)

AI cost % revenue =
  AI_cost_per_user_per_month / (retail_price_per_month × 0.70) × 100%
```

## Phụ lục B — Nguồn dữ liệu

| Data | Nguồn | Ngày lấy |
|---|---|---|
| MAU, DAU, sessions, revenue | GA4 property JLPT (analytics_217236032) | 2026-09-17 |
| Chi phí Q&A | AI Dev benchmark (chat 17/09) | 2026-09-17 |
| Chi phí narrative | AI Dev benchmark (chat 17/09) | 2026-09-17 |
| Pricing catalog | App Store Connect + Google Play API (cập nhật 21/08) | 2026-08-21 |
| PRD targets | [[2026-09-10-ai-sensei-v1-PRD-draft]] v0.6 | 2026-09-10 |
| Engine Spec | [[2026-09-10-ai-sensei-response-engine-spec]] v0 | 2026-09-10 |

---

## 9. Benchmark giá gói AI — 6 Competitor (nghiên cứu 17/09/2026)

### 9.1 Bảng tổng hợp

| App | Ngôn ngữ | Gói thường (annual) | Gói AI (annual) | Delta giá | Delta % | AI features chính |
|---|---|---|---|---|---|---|
| **Bunpro** | JLPT | $5/tháng · $150 lifetime | Bundled (= gói thường) | **$0** | **0%** | AI grammar explanations — table stakes, không upsell |
| **LingoDeer** | Multi | $79.99–95.99/năm · $159.99 lifetime | Bundled (= gói thường) | **$0** | **0%** | AI dialogues — bundled, không tier riêng |
| **SuperChinese** | HSK | PLUS $11.99/tháng · $59.99/năm | CHAO $24.99/tháng · $109.99/năm | **+$13/tháng · +$50/năm** | **+108% tháng · +83% năm** | AI Tutor cá nhân, sửa lỗi, đánh giá trình độ |
| **HelloChinese** | HSK | Premium ~$9-12/tháng · ~$60-70/năm | Premium+ ~$16-20/tháng · ~$120/năm | **+$7-8/tháng · +$50-60/năm** | **+70-100%** | Immersion content + roleplay (không phải LLM chatbot) |
| **Todai** | Japanese | ~$35/năm (Standard) | AI Pro ~$45/năm | **+$10/năm** | **+30%** | Tomo Chat — AI speaking practice |
| **ELSA Speak** | English | Pro $129.99/năm | Premium $159.99/năm | **+$30/năm** | **+23%** | AI conversation partner, unlimited Speech Analyzer |

### 9.2 Pattern quan trọng

**Nhóm 1 — AI bundled miễn phí (table stakes):**
- Bunpro, LingoDeer: AI features nhẹ (grammar explanation, dialogues), **không tạo tier riêng**
- Chiến lược: AI là cost of doing business, dùng để giữ competitive parity

**Nhóm 2 — AI tier riêng, premium 20-30%:**
- ELSA Speak (+23%), Todai (+30%): AI feature rõ ràng (conversation partner, speech analysis)
- Delta moderate, phù hợp thị trường đã có base lớn

**Nhóm 3 — AI tier riêng, premium 70-108%:**
- SuperChinese (+83-108%), HelloChinese (+70-100%): AI/Content tier cao
- SuperChinese là benchmark trực tiếp nhất cho Migii Sensei (cùng segment exam prep + AI tutor)

### 9.3 Lifetime cho gói AI

| App | Lifetime gói AI? | Ghi chú |
|---|---|---|
| Bunpro | ✅ $150 (AI bundled) | AI cost thấp (grammar explanation, không LLM nặng) |
| LingoDeer | ✅ $159.99 (AI bundled) | Tương tự Bunpro |
| SuperChinese | ❌ Không có | Chỉ PLUS có lifetime ($139.99), CHAO (AI) không |
| HelloChinese | ❌ Không tìm thấy | |
| Todai | ❌ Chỉ Premium Forever $69.99 (không AI) | AI Pro không có lifetime |
| ELSA Speak | ❌ Chỉ Pro có lifetime ($249.99), Premium (AI) không | **Tránh open-ended AI cost** |

> **Pattern rõ ràng:** Không app nào có LLM-based AI feature mà bán lifetime. Chỉ apps bundle AI nhẹ (không dùng LLM mỗi request) mới dám bán lifetime.

### 9.4 Áp dụng cho Migii Sensei — Positioning

**Migii Sensei so với market:**
- Feature: AI Q&A cá nhân hóa (gần SuperChinese CHAO) + Weekly Learning Report (unique, không ai có)
- Moat: data cá nhân (accuracy per label, θ, trap history) — mạnh hơn SuperChinese
- Weakness: chỉ text-based v1, chưa có voice/conversation (ELSA, SuperChinese có)

**Khung giá phù hợp:**

| Approach | Delta vs Premium | Lý do | Phù hợp với |
|---|---|---|---|
| **Conservative (+30%)** | 3M: +$8 · 1Y: +$9 | Như Todai/ELSA — market an toàn | Thị trường nhạy giá (VN, ID, MM) |
| **Moderate (+50-60%)** | 3M: +$14 · 1Y: +$18 | Giữa ELSA và SuperChinese | Thị trường chính (JP, KR, TW) |
| **Aggressive (+80-100%)** | 3M: +$23 · 1Y: +$30 | Như SuperChinese/HelloChinese | Nếu AI feature rất mạnh, adoption cao |

### 9.5 Đề xuất giá Premium Plus (cập nhật sau benchmark)

Dựa trên benchmark, đề xuất approach **Moderate (+50-60%)** cho JLPT — lý do:
1. Migii chưa có voice/conversation (feature kém SuperChinese) → không nên aggressive bằng
2. Weekly Learning Report là unique → có thể justify premium cao hơn ELSA/Todai
3. Thị trường JLPT (JP, KR) có purchasing power cao hơn average

**Đề xuất giá retail (USD, iOS):**

| Gói Plus | Giá | So với Premium 1Y Super Holiday ($29.99) | So với Premium 1Y Standard ($39.99) | AI cost % net rev |
|---|---|---|---|---|
| **3 tháng** | **$39.99** | — | — | 15% |
| **1 năm Holiday** | **$49.99** | +$20 (+67%) | +$10 (+25%) | 10% ✅ |
| **1 năm Standard** | **$59.99** | +$30 (+100%) | +$20 (+50%) | 8% ✅ |

**Quy đổi các thị trường chính (1 năm Standard Plus):**

| Thị trường | Premium 1Y Standard | Plus 1Y Standard đề xuất | Delta |
|---|---|---|---|
| **US** | $39.99 | **$59.99** | +$20 (+50%) |
| **VN** | 839K VND | **1,299K** | +460K (+55%) |
| **JP** | ¥6,280 | **¥9,800** | +¥3,520 (+56%) |
| **KR** | ₩50,900 | **₩78,000** | +₩27,100 (+53%) |
| **ID** | 309K IDR | **499K** | +190K (+61%) |
| **TW** | 1,070 TWD | **1,490** | +420 (+39%) |

**Về Lifetime Plus:** Khuyến nghị **KHÔNG bán Lifetime** cho gói AI — đúng pattern toàn ngành (SuperChinese, ELSA, Todai đều không có). Chi phí LLM ongoing không thể cap bằng one-time payment.

---

## 10. Kết luận và next steps

### Quyết định đã chốt
- ✅ Learning Report: **weekly refresh** (không daily)
- ✅ Launch: **toàn bộ thị trường** (VI+EN language trước, mở rộng sau)

### Cần chốt tiếp
- [ ] Giá Premium Plus 3M và 1Y (draft ở mục 9.5, cần PM review + A/B test)
- [ ] **Không bán Lifetime Plus** (khuyến nghị mạnh, cần PM confirm)
- [ ] trial_reset: daily hay total
- [ ] Guardrail cost/revenue: 25% launch → 15% mature
- [ ] AI Dev: benchmark cost/narrative thực tế (avg vs max $0.20)
- [ ] SKU naming: `mytest_jlpt_plus_{duration}[_sale_{percent}]`
- [x] Giá upgrade differential cho existing Premium subscribers → Plus → AI Plus theo bậc (mục 6.8, chốt 24/09)

---

## Related Documents

- [[2026-09-10-ai-sensei-v1-PRD-draft]] — PRD đầy đủ Migii Sensei v1
- [[2026-09-10-ai-sensei-response-engine-spec]] — Engine Spec cho AI Dev
- [[2026-08-01-migii-pricing-catalog]] — Bảng giá đầy đủ JLPT/HSK/TOPIK
