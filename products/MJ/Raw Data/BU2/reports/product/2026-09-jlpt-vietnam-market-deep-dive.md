# JLPT Vietnam Market Deep Dive — T7-T9/2026

> **Ngày tạo:** 2026-09-17
> **Nguồn dữ liệu:** GA4 Data API + BigQuery (analytics_217236032) + Báo cáo marketing T8/2026 + Product Quarterly Report Q3
> **Phạm vi:** T7/2026 – T9/2026 (16/9), so sánh VN vs JP/TW/ID

---

## 1. Tổng quan JLPT VN — Revenue & User

### 1.1 Revenue by market (Báo cáo marketing T8/2026)

| Market | T8/2026 Re | YoY | 9 ngày cuối YoY | Me/Re | Đánh giá |
|--------|-----------|-----|-----------------|-------|----------|
| 🇯🇵 JP | 389,0M | **+32,2%** ✅ | +34,4% | 24,60% | Ổn định |
| 🇮🇩 ID | 264,8M | **+96,1%** ✅ | +111,8% | 15,70% ✅ | Tăng mạnh nhất |
| 🇹🇼 TW | 234,7M | **+70,7%** ✅ | +120,7% | 26,55% | Hiệu quả UA tốt |
| 🇻🇳 **VN** | **104,4M** | **-20,4%** 🔴 | **-31,4%** 🔴 | 22,92% | **Duy nhất suy giảm** |
| 🇺🇸 US | 131,8M | -16,9% | -0,7% | 13,86% ✅ | Chủ động cắt ME |

**VN là thị trường DUY NHẤT suy giảm** trong 5 market lớn. Suy giảm gia tốc cuối tháng (-31,4% vs -20,4% cả tháng) — tín hiệu xấu đi, không phải đang hồi phục.

### 1.2 Ma trận chất lượng VN vs 4 thị trường (YoY T8)

| Chiều | VN | JP | TW | ID | US |
|-------|-----|-----|-----|-----|-----|
| Revenue | **-20,4%** 🔴 | +32,2% | +70,7% | +96,1% | -16,9% |
| CR | **-13,4%** 🔴 | +16,8% | +54,2% | +30,1% | +71,2% |
| ARPU | **-11,6%** 🔴 | +23,2% | +48,7% | +44,0% | +55,3% |
| User | -10,0% | +7,3% | +14,8% | +36,2% | -46,5% |
| ME spend | -12,3% | +53,6% | +38,9% | +165,1% | -37,6% |

**VN là thị trường DUY NHẤT có cả CR (-13,4%) và ARPU (-11,6%) cùng giảm YoY.** Các thị trường khác giảm revenue vì lý do cấu trúc chi (US cắt ME) hoặc chủ đích — VN giảm cả "chất" lẫn "lượng".

---

## 2. Engagement — GA4 Data API

### 2.1 Engagement metrics VN vs key markets (JLPT)

| Metric | Month | 🇻🇳 VN | 🇯🇵 JP | 🇹🇼 TW | 🇮🇩 ID |
|--------|-------|--------|--------|--------|--------|
| **Active Users** | T7 | 31,991 | 85,616 | 20,898 | 81,513 |
| | T8 | 28,184 | 78,537 | 18,452 | 74,686 |
| | T9 (1-16) | 16,510 | 53,365 | 10,331 | 47,616 |
| **DAU/MAU** | T7 | 0.53 | 0.56 | 0.55 | **0.60** |
| | T8 | 0.53 | **0.58** | 0.56 | 0.56 |
| | T9 (1-16) | **0.42** 🔴 | 0.49 | 0.42 | 0.46 |
| **Sessions/User** | T7 | **2.24** 🔴 | 2.99 | 2.98 | 2.53 |
| | T8 | **2.29** 🔴 | 2.93 | 2.63 | 2.48 |
| | T9 (1-16) | **2.10** 🔴 | 2.75 | 2.83 | 2.34 |
| **Avg Session (sec)** | T7 | **1,205** | 1,356 | 1,524 | **1,804** |
| | T8 | **989** 🔴 | 1,157 | 1,213 | 1,655 |
| | T9 (1-16) | **998** 🔴 | 1,246 | 1,193 | 1,378 |
| **Pages/Session** | T7 | **9.12** 🔴 | 10.83 | **14.43** | 10.63 |
| | T8 | **7.66** 🔴🔴 | 10.23 | 12.25 | 9.30 |
| | T9 (1-16) | **8.13** 🔴 | 11.65 | 12.94 | 9.26 |

**Kết luận:** VN đứng **cuối bảng ở MỌI chỉ số engagement** — ít session nhất (2.1-2.3), session ngắn nhất (989-1,205s), ít page nhất (7.7-9.1). Gap rộng nhất với TW (pages/session: VN 7.66 vs TW 12.25 — chênh 60%).

### 2.2 Key Events VN (BigQuery)

| Event | T7 (users) | T8 (users) | T9 1-16 (users) | Ghi chú |
|-------|-----------|-----------|----------------|---------|
| session_start | 5,217 | 11,101 | 6,093 | T8 spike do mùa biết điểm |
| first_open | 1,380 | 3,219 | 1,689 | T9 quay về mức T7 |
| trial_exam_scr_view | 1,372 | 3,163 | 1,734 | Tính năng chính VN dùng |
| premium_scr_view | 1,366 | 3,345 | 1,614 | Paywall exposure cao |
| **theory_vocab_scr_view** | **79** | **169** | **103** | 🔴 Cực thấp — xem mục 2.3 |
| premium_payment_click | 28 | 85 | 40 | Phân tích sâu mục 4 |

### 2.3 VN = "Ôn thi only" — thiếu depth engagement

Trong T8, VN có 3,163 user xem Thi thử nhưng chỉ **169 user xem Lý thuyết Từ vựng** (5.3%). So sánh:
- **trial_exam_scr_view / session_start = 28,5%** → gần 1/3 user vào app là để thi thử
- **theory_vocab_scr_view / session_start = 1,5%** → gần như không ai dùng module học

Hành vi VN là **"vào → thi thử → ra"**, không dùng các tính năng depth (Lý thuyết, Từ vựng, Lộ trình). Điều này có implications cho Trục 1 (Học+Luyện) khi rollout sang JLPT — VN user có thể không adopt.

---

## 3. Platform Split — GA4 Data API

### 3.1 User distribution by platform (T8/2026)

| Market | iOS | % | Android | % | Web | % |
|--------|-----|---|---------|---|-----|---|
| 🇻🇳 **VN** | 7,424 | **26%** | 6,947 | 25% | **13,809** | **49%** 🔴 |
| 🇯🇵 JP | 41,843 | **53%** | 24,610 | 31% | 12,501 | 16% |
| 🇹🇼 TW | 9,037 | **49%** | 5,154 | 28% | 4,344 | 24% |
| 🇮🇩 ID | 7,638 | 10% | **50,523** | **68%** | 16,424 | 22% |

**VN có tỷ trọng Web cao nhất (49%)** — gấp 2-3x các thị trường khác. Gần 1/2 user base VN nằm trên web.

### 3.2 Revenue by platform — T8/2026 ($)

| Market | iOS Rev ($) | % | Android Rev ($) | % | Web Rev | Total ($) |
|--------|-----------|---|----------------|---|---------|-----------|
| 🇻🇳 **VN** | $23,027 | **99.9%** | **$30** 🔴🔴 | 0.1% | $0 | $23,058 |
| 🇯🇵 JP | $17,902 | 84.3% | $3,329 | **15.7%** | $0 | $21,232 |
| 🇹🇼 TW | $8,120 | 73.8% | $2,882 | **26.2%** | $0 | $11,003 |
| 🇮🇩 ID | $439 | 46.7% | $500 | **53.1%** | $0 | $939 |

### 3.3 Revenue per User by platform ($)

| Market | iOS $/User | Android $/User | Tỷ lệ iOS:AND |
|--------|-----------|----------------|---------------|
| 🇻🇳 **VN** | **$3.10** ✅ best | **$0.004** 🔴🔴 | **775:1** |
| 🇯🇵 JP | $0.43 | $0.14 | 3:1 |
| 🇹🇼 TW | $0.90 | $0.56 | 1.6:1 |
| 🇮🇩 ID | $0.058 | $0.010 | 6:1 |

**Key finding:** VN iOS ARPU cao nhất 4 thị trường ($3.10) → user iOS VN SẴN SÀNG trả giá cao. Vấn đề không phải willingness to pay mà là **reach** (chỉ 26% user base) và **conversion** (paywall click thấp).

### 3.4 "Addressable Revenue Base"

| Market | Users trên platform có monetize | % Total Users |
|--------|-------------------------------|---------------|
| 🇯🇵 JP | 66,453 (iOS + Android) | **84%** |
| 🇹🇼 TW | 14,191 (iOS + Android) | **77%** |
| 🇮🇩 ID | 58,161 (iOS + Android) | **78%** |
| 🇻🇳 **VN** | **7,424 (chỉ iOS)** | **26%** 🔴🔴 |

**VN chỉ monetize được 26% user base**, so với 77-84% các thị trường khác.

### 3.5 VN Platform Trend (T7→T8→T9)

| Platform | T7 Users | T8 Users | T9 (1-16) | T7 Rev ($) | T8 Rev ($) | T9 Rev ($) |
|----------|---------|---------|-----------|-----------|-----------|-----------|
| Web | 15,223 | 13,809 | 7,869 | $0 | $0 | $0 |
| iOS | 8,690 | 7,424 | 4,655 | $13,763 | **$23,027** | $3,805 |
| Android | 8,053 | 6,947 | 3,909 | $380 | **$30** 🔴 | $70 |

iOS VN revenue spike T8 ($23K) nhờ mùa biết điểm JLPT. T9 đã quay về mức thấp.
Android VN revenue T8 chỉ $30 — thấp hơn cả T7 ($380) — xu hướng xấu đi.

---

## 4. Paywall Funnel — BigQuery

### 4.1 Tổng hợp paywall funnel by country (T8/2026)

| Market | Paywall View (users) | Payment Click (users) | **View→Click %** |
|--------|---------------------|----------------------|-------------------|
| 🇻🇳 **VN** | 3,345 | 85 | **2.54%** 🔴 |
| 🇯🇵 JP | 15,704 | 1,078 | **6.87%** ✅ |
| 🇹🇼 TW | 4,163 | 203 | **4.88%** |
| 🇮🇩 ID | 11,959 | 314 | **2.63%** |

VN và ID có tỷ lệ thấp nhất. JP gấp **2.7x** VN.

### 4.2 Paywall funnel tách theo platform × country (T8/2026) ⭐

#### iOS

| Market | Paywall View | Payment Click | **View→Click %** | Click Events/User |
|--------|-------------|--------------|-------------------|-------------------|
| 🇻🇳 **VN** | 1,821 | 46 | **2.53%** 🔴 | 1.70 |
| 🇯🇵 JP | 10,676 | 617 | **5.78%** | 2.09 |
| 🇹🇼 TW | 2,443 | 133 | **5.45%** | 1.93 |
| 🇮🇩 ID | 2,206 | 56 | **2.54%** | 2.43 |

**VN iOS view→click (2.53%) thấp hơn JP (5.78%) và TW (5.45%) hơn 2x.** Đây là platform mang lại 99.9% revenue VN — gap này trực tiếp giải thích tại sao revenue VN suy giảm.

#### Android

| Market | Paywall View | Payment Click | **View→Click %** | Click Events/User |
|--------|-------------|--------------|-------------------|-------------------|
| 🇻🇳 **VN** | 1,135 | 37 | **3.26%** | **2.81** ⚠️ |
| 🇯🇵 JP | 4,258 | 434 | **10.19%** ✅ | 2.32 |
| 🇹🇼 TW | 977 | 58 | **5.94%** | 1.95 |
| 🇮🇩 ID | 8,849 | 239 | **2.70%** | 2.55 |

**Phát hiện quan trọng:** VN Android có 37 clicks nhưng chỉ $30 revenue (~$0.81/click). JP Android: 434 clicks, $3,329 (~$7.67/click). **Revenue per click VN Android thấp hơn JP gần 10x** → User VN Android CLICK thanh toán nhưng KHÔNG HOÀN THÀNH. 

Bằng chứng bổ sung: VN Android click events/user = **2.81** (cao nhất mọi market) — user đang retry nhiều lần → **payment completion failure trên Android VN**.

#### Web

| Market | Paywall View | Payment Click | **View→Click %** |
|--------|-------------|--------------|-------------------|
| 🇻🇳 **VN** | 389 | **2** | **0.51%** 🔴 |
| 🇯🇵 JP | 770 | 27 | **3.51%** |
| 🇹🇼 TW | 743 | 12 | **1.62%** |
| 🇮🇩 ID | 904 | 19 | **2.10%** |

VN Web paywall gần như không hoạt động — 2 clicks trong cả tháng.

### 4.3 Paywall trend VN 3 tháng (tách platform)

#### iOS VN

| Month | Paywall View | Payment Click | View→Click % | View Events/User |
|-------|-------------|--------------|---------------|-----------------|
| T7 | 756 | 12 | **1.59%** 🔴 | 1.85 |
| T8 | 1,821 | 46 | **2.53%** | 1.84 |
| T9 (1-16) | 893 | 27 | **3.02%** 🟢 | 1.81 |

🟢 iOS VN đang CẢI THIỆN — view→click từ 1.59% (T7) → 2.53% (T8) → 3.02% (T9). Tuy vẫn thấp hơn JP/TW nhưng đang đi đúng hướng.

#### Android VN

| Month | Paywall View | Payment Click | View→Click % | Click Events/User |
|-------|-------------|--------------|---------------|-------------------|
| T7 | 455 | 16 | **3.52%** | 2.13 |
| T8 | 1,135 | 37 | **3.26%** | 2.81 ⚠️ |
| T9 (1-16) | 517 | 12 | **2.32%** 🔴 | 1.50 |

🔴 Android VN click rate giảm dần, click events/user T8 = 2.81 (retry) nhưng revenue = $30 → **payment infrastructure issue**.

#### Web VN

| Month | Paywall View | Payment Click | View→Click % |
|-------|-------------|--------------|---------------|
| T7 | 155 | 0 | **0%** |
| T8 | 389 | 2 | **0.51%** |
| T9 (1-16) | 204 | 1 | **0.49%** |

Web VN không có conversion path đáng kể.

### 4.4 Paywall exposure rate (Paywall View / Total Active Users)

| Market | T8 Active Users | T8 Paywall View | **Exposure Rate** |
|--------|----------------|----------------|-------------------|
| 🇻🇳 VN | 28,184 | 3,345 | **11.9%** |
| 🇯🇵 JP | 78,537 | 15,704 | **20.0%** |
| 🇹🇼 TW | 18,452 | 4,163 | **22.6%** ✅ |
| 🇮🇩 ID | 74,686 | 11,959 | **16.0%** |

**VN user ít được expose paywall nhất** (11.9%) — JP gấp 1.7x, TW gấp 1.9x. Có 2 khả năng:
- (a) VN user dùng app nông (ít trigger paywall) — phù hợp với data engagement thấp
- (b) Paywall placement cho VN chưa tối ưu

---

## 5. CSAT — Tín hiệu sản phẩm

| Quốc gia | T1-T7 Avg | T8 Avg | T8 CSAT (≥4★) | Premium % |
|----------|----------|--------|--------------|-----------|
| 🇻🇳 VN | 4.39 | **4.43** ✅ | 86.5% | 18.1% |
| 🇹🇼 TW | 4.35 | 4.32 | 85.3% | 34.1% |
| 🇮🇩 ID | 4.31 | 4.30 | 91.2% | 11.7% |
| 🇯🇵 JP | — | 4.24 | 84.2% | — |
| 🇹🇭 TH | 4.40 | 4.48 | 89.2% | 10.8% |

**User VN rating cao nhất trong 4 market chính** (4.43/5) và đang CẢI THIỆN (T7: 4.39 → T8: 4.43). Suy giảm revenue KHÔNG phải do chất lượng sản phẩm.

---

## 6. Chẩn đoán tổng hợp — Tại sao JLPT VN suy giảm?

### 6.1 Loại trừ

| Hypothesis | Bằng chứng | Kết luận |
|------------|-----------|----------|
| Sản phẩm kém? | CSAT VN = 4.43 (cao nhất) | ❌ Loại |
| ME cắt mạnh? | ME VN giảm -12.3% YoY (moderate) | ❌ Không đủ giải thích -20% revenue |
| Mùa vụ? | Các market khác cùng calendar lại tăng | ❌ Loại |

### 6.2 Root causes xác nhận bằng data

| Root Cause | Bằng chứng GA4/BQ | Impact |
|-----------|-------------------|--------|
| **RC1: Paywall conversion thấp nhất** | iOS view→click 2.53% vs JP 5.78% (gap 3.25pp) | 🔴🔴 Critical — trực tiếp giảm đơn |
| **RC2: Android payment completion fail** | 37 clicks → $30 revenue; click events/user 2.81 (retry pattern) | 🔴 High — mất toàn bộ Android revenue |
| **RC3: 49% users trên Web không monetize** | 13,809 web users, $0 revenue, paywall click 0.51% | 🔴 High — structural leak |
| **RC4: Engagement nông nhất** | Session 989s (JP: 1,157), Pages 7.66 (TW: 12.25), theory_vocab 169 users | 🟡 Medium — ít trigger paywall (exposure 11.9% vs JP 20%) |
| **RC5: Áp lực đối thủ** | CR -13.4% YoY + ARPU -11.6% cùng giảm; Mazii/HeyJapan chưa verify SoV | 🟡 Medium — hypothesis, chưa xác nhận |

### 6.3 Chuỗi nhân quả

```
Engagement nông (RC4)
    → Ít user trigger paywall (exposure 11.9%)
        → Số paywall view thấp nhất (3,345 vs JP 15,704)
            → Paywall conversion cũng thấp nhất (2.54% vs JP 6.87%)
                → Ít click thanh toán
                    → Trên Android: click nhưng payment fail (RC2)
                    → Trên Web: không có conversion path (RC3)
                    → Trên iOS: convert tốt nhất nhưng chỉ 26% user base
                        → Revenue sụt giảm dù iOS ARPU cao nhất ($3.10)
```

---

## 7. Sizing cơ hội — Nếu fix từng vấn đề

| Lever | Hiện tại | Target (benchmark) | Δ đơn/tháng ước tính | Δ Revenue/tháng |
|-------|---------|-------------------|---------------------|-----------------|
| **Fix Android payment** | $30/tháng (37 clicks) | 50% efficiency JP ($3.84/click) | ~+37 đơn (đã click) | **+$142 (~3.6M VND)** |
| **Tăng iOS paywall click** | 2.53% | 4% (vẫn dưới JP 5.78%) | ~+27 đơn | **+$84 (~2.1M VND)** × ARPU thực |
| **Web-to-app bridge** | 0% conversion | 0.3% web CR | ~+41 đơn | Tuỳ ARPU |
| **Tăng paywall exposure** | 11.9% | 16% (mức ID) | +1,155 views → ~+29 clicks | **phụ thuộc click rate** |
| **Tổng potential** nếu fix tất cả | | | **+130-150 đơn/tháng** | **+$250-400/tháng (~6-10M VND)** |

> **Lưu ý:** Sizing trên dựa trên GA4 revenue (IAP only). Revenue thực tế qua báo cáo tài chính có thể khác do bao gồm Affiliate, chuyển khoản.

---

## 8. Action Plan

| # | Action | Owner | Metric đo | Deadline | Priority |
|---|--------|-------|-----------|----------|----------|
| 1 | **Audit Android VN payment flow** — 37 clicks/tháng, 2.81 retry/user, $30 revenue. Kiểm tra: payment method available? Google Play billing hoạt động? Local payment (MoMo, ZaloPay) có trên Android? | Product + Tech | Android revenue > $100/tháng | Tuần 3 T9 | 🔴 P0 |
| 2 | **A/B test paywall VN iOS** — view→click đang tăng (1.59%→3.02%) nhưng vẫn thấp hơn JP 2x. Test: pricing tier thấp hơn, trial period, layout khác | Product | iOS view→click ≥ 4% | T10 | 🔴 P0 |
| 3 | **Tăng paywall exposure rate** — VN 11.9% vs JP 20%. Review trigger points: thêm soft paywall sau thi thử (tính năng VN dùng nhiều nhất), sau X lần dùng | Product | Exposure rate ≥ 16% | T10 | 🟡 P1 |
| 4 | **Web paywall hoặc web-to-app bridge** — 13-14K web users/tháng, 0 conversion. Implement web payment hoặc smart banner app download | Product + Tech | Web CR > 0 hoặc web→app install tracking | T10-T11 | 🟡 P1 |
| 5 | **Phân tích SoV Mazii/HeyJapan** — verify hypothesis đối thủ. So sánh ASO ranking, reviews, pricing, feature set | Product + Marketing | Có competitive brief trước 30/9 | T9 | 🟡 P1 |
| 6 | **Validate VN behavior trước khi rollout Trục 1** — theory_vocab chỉ 169 users/tháng. Nếu Học+Luyện deploy mà VN không dùng → ROI thấp | Product | User research / survey VN | T10-T11 | 🟡 P2 |

---

## 9. Monitoring — Chỉ số theo dõi T9-T10

| Chỉ số | Nguồn | Hiện tại (T8) | Target T10 | Red line |
|--------|-------|--------------|-----------|----------|
| iOS view→click % | BQ | 2.53% | ≥ 4% | < 2% |
| Android revenue | GA4 | $30 | > $200 | $0 (payment broken) |
| Paywall exposure rate | BQ | 11.9% | ≥ 16% | < 10% |
| DAU/MAU VN | GA4 | 0.53 (T8) | ≥ 0.50 | < 0.40 |
| VN Revenue YoY | Marketing | -20.4% | ≥ -10% | < -25% |
| Web users (leading) | GA4 | 13,809 | Monitor | < 10,000 |

---

## Related Documents
- [[2026-08-marketing-migii-jlpt]] — Báo cáo marketing T8 (geo breakdown)
- [[2026-08-product-quarterly-report-q3-converted]] — Product Q3 metrics
- [[STRATEGY_4M_2026-2028]] — Chiến lược VN: "Optimize + IELTS push"
- [[migii-jlpt-csat-2026-t1-t7-converted]] — CSAT trend T1-T7
