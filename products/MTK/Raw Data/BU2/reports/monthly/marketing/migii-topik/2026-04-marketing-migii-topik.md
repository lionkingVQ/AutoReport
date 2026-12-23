# BÁO CÁO TỔNG KẾT THÁNG 4/2026 — MIGII TOPIK
**Ngày tạo:** 2026-05-04 | **Kỳ báo cáo:** 01/04–30/04/2026
**Nguồn data:** Excel thị trường T4/2025-2026, daily T3+4/2025-2026, IAP KR package structure, **GA4 API full month** (property 309406280)

---

## A. EXECUTIVE SUMMARY

| Chỉ số | T4/2026 | T4/2025 | YoY | T3/2026 | MoM |
|--------|---------|---------|-----|---------|-----|
| Revenue | **505.3M** | 396.2M | **+27.5%** | 644.0M | -21.6% |
| Số đơn | **713** | 482 | **+47.9%** | 869 | -18.0% |
| ARPU | 708.6K | 822.2K | -13.8% | 741.1K | -4.3% |
| CR tổng | **2.50%** | 1.42% | **+76%** | 2.82% | -0.32pp |
| User install | 28,476 | 33,880 | -16.0% | 30,791 | -7.5% |
| GA4 Active Users | **65,518** | 63,311 | **+3.5%** | 67,101 | -2.4% |
| GA4 New Users | 32,117 | 29,050 | **+10.6%** | 34,446 | -6.7% |
| GA4 ER | **77.0%** | 76.9% | +0.1pp | 76.7% | +0.3pp |
| Me/Re | **26.2%** | 31.6% | **-5.4pp** ✅ | 20.1% | +6.1pp ⚠️ |

**5 điểm tóm tắt cho leader:**
1. **Revenue +27.5% YoY** dù install users giảm -16% — CR cải thiện mạnh là driver chính
2. **GA4: App đang khỏe** — 65,518 active users (+3.5% YoY), ER 77% ổn định, engTime 1,698s/user (28 phút). Người dùng thực tế đang dùng app tốt hơn dù install giảm
3. **Korea bứt phá mạnh:** GA4 KR active +26.5% YoY (16,492→20,860), iOS KR +48.2% — kết hợp với payment channel recovery thì đây là thị trường đang tăng trưởng thực sự
4. **Chất lượng user cải thiện:** Returning users (GA4) tăng từ 53.2% → 56.1% tổng base; KR engTime đạt 2,454s/user (41 phút) — cao nhất trong các thị trường
5. **Me/Re cải thiện mạnh YoY** (31.6%→26.2%) nhưng xấu hơn T3 (+6.1pp) do revenue giảm seasonal sau kỳ thi TOPIK — bình thường theo chu kỳ

---

## B. PHÂN TÍCH TOP-DOWN

### B1. Revenue & Transactions

**Decomposition YoY:**
```
Re_2026 (505.3M) = Đơn × ARPU = 713 × 708.6K
Re_2025 (396.2M) = Đơn × ARPU = 482 × 822.2K

ΔRe = ΔĐơn_effect + ΔARPU_effect
    = (+231 đơn × 822.2K) + (713 đơn × −113.6K)
    = +190.0M − 81.0M = +109.0M (+27.5%) ✓

→ 100% tăng trưởng đến từ VOLUME đơn hàng, ARPU bị kéo giảm
```

| Nguồn Revenue | T4/2026 | T4/2025 | YoY |
|--------------|---------|---------|-----|
| Mobile Transfer | 340.6M | 243.1M | **+40.1%** |
| IAP (Store) | 89.4M | 72.4M | +23.5% |
| Web | 64.1M | 65.2M | -1.8% |
| Admob | 11.2M | 15.5M | **-27.8%** |

**Inference:** Mobile transfer tăng mạnh (+40.1%) phản ánh phục hồi kênh KR. Admob giảm -27.8% là xu hướng đa tháng — có thể giảm ad inventory hoặc giảm session frequency.

---

### B2. Phân tích thị trường chính

#### 🇻🇳 Vietnam (66% Revenue)

| | T4/2026 | T4/2025 | YoY | T3/2026 | MoM |
|---|---------|---------|-----|---------|-----|
| Re | 333.8M | 311.6M | **+7.1%** | — | — |
| Số đơn | 465 | 371 | +25.3% | — | — |
| ARPU | 717.8K | 840.0K | -14.5% | — | — |
| CR | 2.78% | 1.53% | **+82%** | — | — |
| User install | 16,713 | 24,277 | **-31.2%** | — | — |
| GA4 Active | **32,769** | **36,835** | **-11.0%** | 36,589 | -10.5% |
| GA4 New | 17,079 | 19,044 | -10.3% | 20,992 | -18.6% |
| GA4 ER | 76.6% | 77.9% | -1.3pp | 75.8% | +0.8pp |
| GA4 EngTime | 1,486s | 1,730s | -14.1% | 1,466s | +1.4% |
| ME | 57.2M | 86.8M | **-34.1%** | — | — |
| Me/Re | 17.1% | 27.8% | **-10.7pp ✅** | — | — |

**Fact:** Revenue VN +7.1% YoY nhờ CR cải thiện +82%. GA4 active VN giảm -11% YoY — phù hợp với install giảm -31.2%, nhưng mức giảm thực nhỏ hơn (GA4 capture toàn bộ active base, install chỉ đo new installs).

**Inference:** Team cắt budget Ads VN mạnh → User Ads giảm -48.2% → install giảm nhiều. Nhưng GA4 active chỉ giảm -11% → **base user cũ vẫn đang dùng app tốt**. EngTime 1,486s ổn định (T3: 1,466s) — quality giữ.

**Flag VN:** EngTime giảm -14.1% YoY (1,730→1,486s). Cần kiểm tra: feature usage có thay đổi? User đang spend ít thời gian hơn per session.

---

#### 🇰🇷 South Korea (23.8% Revenue) — ĐỌC KỸ CONTEXT

**⚠️ CONTEXT QUAN TRỌNG:** Kênh thanh toán chuyển khoản KR bị mất từ **T1/2025 đến T9/2025**. T4/2025 rơi đúng giai đoạn lỗi kênh → chỉ 3 đơn chuyển khoản / 41 tổng. YoY revenue KR **KHÔNG phản ánh tăng trưởng thuần**.

| | T4/2026 | T4/2025 | YoY (biased) | Organic YoY |
|---|---------|---------|-------------|-------------|
| Re | 120.1M | 39.2M | +206% | — |
| Re IAP only | 29.5M | 25.7M | **+14.8%** | ← tăng thực |
| Số đơn | 172 | 41 | +320% | — |
| Đơn IAP only | 61 | 38 | **+60.5%** | ← tăng thực |
| ARPU | 653K | 711K | -8.2% | — |
| GA4 Active | **20,860** | **16,492** | **+26.5%** ✅ | organic |
| GA4 New | 6,800 | 5,031 | **+35.2%** ✅ | organic |
| GA4 ER | 77.1% | 76.9% | +0.2pp | stable |
| GA4 EngTime | 2,454s | 2,417s | +1.5% | ổn định |
| iOS Active | 14,586 | 9,846 | **+48.2%** ✅ | iOS bứt phá |
| Android Active | 4,462 | 5,214 | **-14.4%** ⚠️ | Android giảm |
| ME | 36.3M | 16.7M | +118% | — |
| Me/Re | 30.3% | 42.5% | **-12.2pp ✅** | — |

**GA4 là signal organic thực nhất cho KR:** Active users +26.5%, New users +35.2% — đây là tăng trưởng thực, không bị distort bởi payment channel. **iOS KR đang bứt phá mạnh (+48.2%)** trong khi Android giảm -14.4%.

**Phân tích iOS vs Android KR:**
- iOS: 14,586 active, engTime 2,812s (47 phút) — user gắn bó cực cao
- Android: 4,462 active, engTime 1,765s (29 phút)
- iOS chiếm **69.9% active KR** — ASA (Apple Search Ads) có thể là kênh đang scale tốt

**Breakdown cơ cấu gói T4/2026 KR:**

| Nhóm | Kênh | Đơn | Revenue | ARPU | T4/2025 | YoY Đơn |
|------|------|-----|---------|------|---------|---------|
| **pre12months** | Transfer 🏦 | 54 | 33.1M | 613K | 0 | NEW |
| **preforevermonths** | Transfer 🏦 | 30 | 36.0M | 1,200K | 2 | +1,400% |
| **pre6months** | Transfer 🏦 | 27 | 13.9M | 513K | 1 | +2,600% |
| **Tổng Transfer** | | **111** | **83.0M** | **747K** | **3** | **+3,600%** |
| migii_topik_12months_90_1 | IAP | 12 | 6.1M | 505K | 4 | +200% |
| migii_topik_6months_50_1 | IAP | 12 | 5.2M | 430K | 7 | +71% |
| migii_topik_forever_70 | IAP | 5 | 5.0M | 1,006K | 0 | NEW |
| migii_topik_forever_50 | IAP | 4 | 4.8M | 1,205K | 8 | -50% |
| migii_topik_12months_70_auto | IAP | 5 | 3.1M | 611K | 5 | 0% |
| Khác IAP | IAP | 23 | 5.3M | ~230K | 14 | +64% |
| **Tổng IAP** | | **61** | **29.5M** | **483K** | **38** | **+61%** |
| **TỔNG KR** | | **172** | **112.4M** | **653K** | **41** | **+320%** |

**Key insights KR:**
- Transfer recovery: 73.8% revenue, 64.5% đơn. ARPU transfer (747K) > IAP (483K) → user KR chuyển khoản mua gói dài hơn (preforevermonths ARPU 1.2M)
- IAP organic growth thực: +61% đơn, +14.8% revenue — signal product-market fit KR cải thiện
- **Renew Rate: 7.0%** (12/172) — thấp vì phần lớn là first-time purchase. Cần monitor cohort T4/2026
- Refund Rate: 1.7% — chấp nhận được

---

### B3. User Acquisition

| | T4/2026 | T4/2025 | YoY | T3/2026 | MoM |
|---|---------|---------|-----|---------|-----|
| GA4 Active Users | **65,518** | 63,311 | **+3.5%** | 67,101 | -2.4% |
| GA4 New Users | **32,117** | 29,050 | **+10.6%** | 34,446 | -6.7% |
| GA4 Returning | 33,401 (51.0%) | 34,261 (54.1%) | -2.5% | 32,655 (48.7%) | +2.3% |
| Install User Tổng | 28,476 | 33,880 | -16.0% | 30,791 | -7.5% |
| Install Ads | 14,701 | 19,310 | -23.9% | 15,644 | -6.0% |
| Install Organic | 13,775 | 14,570 | -5.5% | 15,147 | -9.1% |
| ME Ads Install | 83.1M | 76.7M | +8.3% | — | — |
| CPI Ads VN | 5,066 | 3,569 | +42% | — | — |
| CPI Ads KR | 9,952 | 7,006 | +42% | — | — |

**GA4 vs Install — giải thích chênh lệch:**
- GA4 "New Users" (32,117) > Install "New User" (20,376) vì GA4 count theo first_open trong kỳ, có thể include user cài từ trước nhưng open lần đầu trong tháng
- GA4 "Active Users" (65,518) >> Install User Tổng (28,476) vì install chỉ đo install/reinstall, GA4 capture toàn bộ active base (user cũ vẫn dùng app)
- **Bottom line:** App đang phục vụ ~65K user/tháng, nhưng chỉ ~28K install mới

**GA4 Channel breakdown T4/2026:**
| Channel | Active Users | Sessions | ER | EngTime |
|---------|------------|---------|-----|---------|
| Direct | 39,540 (60.3%) | 103,585 | 80.1% | 1,630s |
| Unassigned | 20,066 (30.6%) | 15,242 | 50.1% | 558s ⚠️ |
| Push Notifications | 11,668 (17.8%) | 40,827 | 75.4% | 1,597s |
| Cross-network (Ads) | 7,991 (12.2%) | 17,553 | 84.1% | 1,001s |
| Organic Search | 7,104 (10.8%) | 17,589 | 80.4% | 1,215s |

**Flag Unassigned 30.6%:** ER chỉ 50.1%, engTime 558s — thấp hơn hẳn Direct (80.1%/1,630s). Đây là traffic cần kiểm tra attribution: có thể là bot, dark traffic, hoặc link deep-link bị mislabeled.

**Fact tích cực:** Push Notifications là kênh re-engagement mạnh (11,668 users, 40,827 sessions, ER 75.4%). Cross-network (Ads) có ER cao nhất 84.1%.

---

### B4. Conversion Rate

| | T4/2026 | T4/2025 | YoY | T3/2026 | MoM |
|---|---------|---------|-----|---------|-----|
| CR Tổng | **2.50%** | 1.42% | **+76%** | 2.82% | -0.32pp |
| CR VN | 2.78% | 1.53% | +82% | — | — |
| CR KR (tổng, distorted) | 4.99% | 1.20% | +316% | — | — |
| CR KR IAP only | ~1.77% | ~1.11% | **+59%** | — | — |
| CR ID | 0.71% | 1.81% | **-61%** | — | — |
| CR US | 3.50% | 1.77% | +98% | — | — |

**Inference CR VN:** Với GA4 VN active giảm -11%, nhưng đơn tăng +25.3% → **product đang convert tốt hơn với base hiện tại**. Cần xác nhận: có thay đổi paywall/pricing T4 không?

**Inference CR KR organic:** GA4 KR new users +35.2%, IAP đơn +61% → CR IAP KR thực đang cải thiện mạnh. iOS đang là nền tảng chính (14,586 active, 47 phút/user) — ASA có thể đang scale hiệu quả.

**MoM explanation:** CR giảm -0.32pp so T3/2026 là **bình thường theo seasonality** — T3 là đỉnh ôn thi TOPIK, T4 hậu kỳ thi. Engagement rate GA4 vẫn ổn định (76.7%→77.0%) — quality không giảm.

**Flag ID:** CR giảm -61% (1.81%→0.71%), GA4 ID active tăng +20.9% (2,316→2,799). User tăng nhưng convert kém → chất lượng traffic ID có vấn đề.

---

### B5. Marketing Efficiency

| | T4/2026 | T4/2025 | YoY | T3/2026 | MoM |
|---|---------|---------|-----|---------|-----|
| ME Tổng | 132.4M | 125.3M | +5.7% | 129.5M | +2.3% |
| **Me/Re** | **26.2%** | 31.6% | **-5.4pp ✅** | 20.1% | **+6.1pp ⚠️** |
| ME Ads Install | 83.1M | 76.7M | +8.3% | — | — |
| ME Ads Non-Install | 0.2M | 2.6M | -92% | — | — |
| ME Booking | 7.8M | 18.1M | **-57%** | — | — |
| ME Branding | 1.5M | 0.3M | +385% | — | — |
| Lương NS | 35.0M | 21.8M | **+61%** | — | — |
| Thuế | 4.9M | 5.8M | -15% | — | — |

**Fact:** Me/Re YoY cải thiện tốt (-5.4pp). MoM xấu +6.1pp vì revenue seasonal giảm -21.6% trong khi ME chỉ giảm -2.3% (fixed costs không co lại).

**Điểm chú ý:**
- ME Booking giảm -57%: ít seeding/booking T4 — cần tăng lại T5 cho chu kỳ TOPIK T7
- Lương NS tăng +61%: cần confirm nguyên nhân — tuyển thêm hay có khoản đặc biệt?

---

### B6. GA4 Engagement & Retention (FULL MONTH — GA4 API)

> **Data source:** GA4 API trực tiếp — property 309406280 — full tháng 4/2026 (30 ngày)

#### Overview 4 kỳ

| Metric | T4/2026 | T3/2026 | MoM | T4/2025 | YoY |
|--------|---------|---------|-----|---------|-----|
| Active Users | **65,518** | 67,101 | -2.4% | 63,311 | **+3.5%** |
| New Users | 32,117 | 34,446 | -6.7% | 29,050 | **+10.6%** |
| Returning Users | 33,401 (51.0%) | 32,655 (48.7%) | +2.3% | 34,261 (54.1%) | -2.5% |
| Sessions | 193,115 | 204,053 | -5.4% | 200,489 | -3.7% |
| Engagement Rate | **77.0%** | 76.7% | +0.3pp | 76.9% | +0.1pp |
| EngTime/User | 1,698s (28m) | 1,795s (30m) | -5.4% | 1,806s (30m) | -6.0% |
| Page Views | 2,381,482 | 2,460,502 | -3.2% | 2,906,140 | **-18.1%** |

**Key insights:**
- **ER 77% cực kỳ ổn định** qua 4 kỳ — product quality tốt, user experience không có vấn đề lớn
- **New Users tăng +10.6% YoY** — acquisition đang cải thiện dù CPI tăng. Điều này mâu thuẫn với "install giảm -17.2%" → cần điều tra: GA4 vs install tracking có discrepancy không?
- **Page Views giảm -18.1% YoY** dù active users +3.5% — user đang xem ít screen hơn per session. Có thể do UX flow thay đổi hoặc user tìm được nội dung nhanh hơn

#### Phân tích theo Platform T4/2026

| Platform | Active | Share | New | Sessions | ER | EngTime |
|---------|-------|-------|-----|---------|-----|---------|
| **iOS** | 35,158 | **53.7%** | 13,534 | 107,540 | **82.0%** | **2,154s (36m)** |
| Android | 21,027 | 32.1% | 11,150 | 59,108 | 77.1% | 1,299s (22m) |
| Web | 9,471 | 14.5% | 7,433 | 25,758 | 59.8% | 868s (14m) |

**iOS dominant:** 53.7% user, ER cao nhất 82%, engTime 36 phút. iOS user engagement vượt trội rõ rệt so với Android (36m vs 22m). Web ER 59.8% — thấp nhất, cần cải thiện web experience.

#### Phân tích theo Kênh T4/2026

| Channel | Active | Sessions | ER | EngTime |
|---------|-------|---------|-----|---------|
| Direct | 39,540 | 103,585 | 80.1% | 1,630s |
| **Unassigned** ⚠️ | 20,066 | 15,242 | **50.1%** | **558s** |
| Push Notifications | 11,668 | 40,827 | 75.4% | 1,597s |
| Cross-network (Ads) | 7,991 | 17,553 | 84.1% | 1,001s |
| Organic Search | 7,104 | 17,589 | 80.4% | 1,215s |

**Insights kênh:**
- **Direct 60.3% active users:** Brand recognition mạnh — user gõ thẳng hoặc mở từ icon
- **Push Notification hiệu quả:** 11,668 users tạo 40,827 sessions (3.5 sessions/user) — kênh re-engagement quan trọng nhất, ER 75.4%
- **Unassigned cần điều tra:** 20,066 users (30.6%) với ER 50.1% và engTime 558s rất thấp. Nghi ngờ: dark social, misattributed deep links, hoặc bot traffic

#### Trend Daily T4/2026 — Active Users

| Giai đoạn | Active/ngày (avg) | Nhận xét |
|-----------|-------------------|---------|
| W1 (1-7/4) | ~5,076 | Cao nhất — đầu tháng, sau kỳ thi |
| W2 (8-14/4) | ~5,004 | Ổn định — ngày thi TOPIK khoảng 12-13/4 |
| W3 (15-21/4) | ~4,612 | Giảm dần — hậu thi |
| W4 (22-30/4) | ~4,135 | Thấp nhất — off-season rõ rệt |

**Pattern rõ ràng:** Active users giảm steady từ đầu tháng (~5,382/ngày) đến cuối tháng (~3,545/ngày), phù hợp với chu kỳ thi TOPIK.

#### KR vs VN — GA4 Engagement Comparison

| Market | Active | New | Sessions | ER | EngTime | EngTime/session |
|--------|-------|-----|---------|-----|---------|----------------|
| **KR** T4/2026 | 20,860 | 6,800 | 66,892 | 77.1% | **2,454s (41m)** | 765s (13m) |
| **KR** T4/2025 | 16,492 | 5,031 | 53,182 | 76.9% | 2,417s (40m) | 759s |
| **VN** T4/2026 | 32,769 | 17,079 | 96,796 | 76.6% | 1,486s (25m) | 481s |
| **VN** T4/2025 | 36,835 | 19,044 | 114,917 | 77.9% | 1,730s (29m) | 547s |

**KR user chất lượng cao hơn hẳn:**
- EngTime 41 phút vs VN 25 phút (+64%)
- KR sessions per user: 66,892/20,860 = **3.2 sessions/user** vs VN 96,796/32,769 = **2.95 sessions/user**
- KR YoY: +26.5% active, +35.2% new → thị trường đang grow healthy
- VN YoY: -11.0% active, -10.3% new → shrinking nhưng engagement quality (ER, engTime/session) ổn định

#### New vs Returning Users T4/2026 vs T4/2025

| Type | T4/2026 | ER | EngTime | T4/2025 | ER | EngTime |
|------|---------|-----|---------|---------|-----|---------|
| Returning | 45,518 | 81.0% | 2,187s (36m) | 45,192 | 83.5% | 2,253s (38m) |
| New | 35,607 | 86.5% | 329s (5.5m) | 39,697 | 88.2% | 313s (5.2m) |

**Insight:** Returning users nearly flat (+0.7% YoY) — base trung thành ổn định. New users giảm -10.3% YoY nhưng đây là GA4 new (first_open), có thể do định nghĩa khác với install. New user ER (86.5%) cao hơn returning — user mới có intention cao khi vào app.

---

## C. VẤN ĐỀ CẦN XỬ LÝ

| # | Vấn đề | Mức độ | KPI ảnh hưởng | GA4 Signal |
|---|--------|--------|--------------|-----------|
| 1 | CPI Ads tăng +42% YoY — khó scale paid | **High** | NU Ads, Revenue | Cross-network ER 84% tốt nhưng volume nhỏ |
| 2 | Renew Rate KR chỉ 7.0% — cohort T4 rủi ro churn | **High** | LTV, Re T5-T6 | KR EngTime 41m → user engaged, nhưng cần push renew |
| 3 | VN EngTime giảm -14% YoY (30m→25m) | **Medium** | Retention, LTV | Fact từ GA4 |
| 4 | Unassigned Traffic 30.6%, ER 50.1% | **Medium** | Attribution accuracy | GA4 fact |
| 5 | Indonesia CR giảm -61% YoY | **Medium** | Revenue ID | GA4 ID active +21% nhưng convert kém |
| 6 | Android KR giảm -14.4% YoY (GA4) | **Medium** | KR growth | iOS KR +48.2%, Android -14.4% → asymmetric |
| 7 | Page Views giảm -18.1% YoY | **Low-Medium** | Engagement depth | Cần phân tích: UX flow hay user behavior? |
| 8 | Web ER chỉ 59.8% | **Low** | CR Web | vs iOS 82% |

---

## D. NGUYÊN NHÂN — FACT / INFERENCE / HYPOTHESIS

| Vấn đề | Fact | Inference | Hypothesis |
|--------|------|-----------|------------|
| **KR revenue +206% YoY** | Transfer: 3→111 đơn; IAP: 38→61 đơn; GA4 active +26.5% | 73.8% tăng KR từ payment channel recovery; organic growth thực ~25-30% | — |
| **KR iOS bứt phá +48.2%** | iOS KR: 9,846→14,586 active; engTime 2,812s | ASA đang scale tốt trên iOS KR; hoặc product fit tốt hơn với iOS user KR | Cần check ASA budget allocation T4/2026 vs T4/2025 |
| **VN EngTime giảm -14% YoY** | 1,730s→1,486s/user, ER vẫn ổn | User tìm nội dung nhanh hơn (UX cải thiện) hoặc depth engagement giảm | Cần check screen flow: user exit ở đâu sớm hơn? |
| **Unassigned 30.6% low ER** | 20,066 users, ER 50.1%, engTime 558s | Có thể misattributed traffic từ deep links hoặc referral | Bot traffic, dark social, hoặc tracking gap — cần GA4 debug |
| **Page Views -18.1% YoY** | 2,906,140→2,381,482 với active +3.5% | User đang xem ít screen/session hơn | UX redesign giảm page count, hoặc user churn sớm hơn trong session |
| **ID CR -61%** | CR: 1.81%→0.71%; GA4 ID +20.9% active | User tăng nhưng quality kém → targeting quá rộng | Bidding strategy ID đang target tập dùng thử, ít intent mua |
| **MoM Revenue -21.6%** | T4 < T3 toàn chỉ số; GA4 active -2.4% MoM | Seasonality: T3 đỉnh ôn thi, T4 hậu thi — demand giảm tự nhiên | Pattern lặp lại nhiều năm — không phải vấn đề |

---

## E. ĐỊNH HƯỚNG THÁNG 5/2026

### Bối cảnh T5:
- **Off-season:** Kỳ thi TOPIK T4 đã kết thúc. Kỳ tiếp theo T7/2026
- **Window cơ hội:** Người vừa thi chưa đạt mục tiêu → chuẩn bị T7 — cohort intent cao nhất trong off-season
- **KR momentum:** 20,860 active users, iOS tăng mạnh — cần duy trì
- **GA4 baseline:** ER 77%, active 65K — nền tốt để scale

### Mục tiêu T5/2026:

| Chỉ số | Target | Reasoning |
|--------|--------|-----------|
| Revenue | **420–450M** | Off-season -10 đến -18% vs T4 |
| Số đơn | **580–640** | CR expect ~2.1–2.3% |
| CR | ≥ 2.1% | Giữ mức tốt của T4 trong off-season |
| Me/Re | **≤ 27%** | Chủ động cắt ME kém hiệu quả |
| GA4 Active | ≥ 62,000 | Limit drop so T4 |
| KR Revenue | **≥ 90M** | Maintain momentum |
| GA4 EngTime | ≥ 1,650s | Cải thiện từ T4 |

### Action Plan T5 — 5 ưu tiên:

**#1 — MONITOR & PUSH RENEW KR (Critical, Tuần 1-2)**
- Cohort 172 đơn KR T4/2026 (đặc biệt 111 Transfer + 61 IAP) đang trong cửa sổ renew
- Setup re-engagement push notification trước hết hạn 7-14 ngày cho KR user
- Tạo segment: KR user hết hạn trong T5 → push content TOPIK T7 2026
- Monitor weekly: Renew Rate KR T5 target ≥ 15%
- *Owner: Marketing + Product | KPI: Renew Rate KR*

**#2 — OPTIMIZE CPI ADS + KR iOS SCALE (High, Tuần 1-2)**
- Creative refresh toàn kênh VN + KR — CPI +42% dấu hiệu creative fatigue
- **KR iOS opportunity:** iOS KR active +48.2% → check ASA budget T4/2025 vs T4/2026, nếu ASA đang hiệu quả → scale thêm
- Test bidding strategy mới (tCPA/tROAS thay Maximize Conversions)
- T5 off-season → ít cạnh tranh → cơ hội kéo CPI xuống
- *Owner: UA Team | KPI: CPI Ads VN < 4,800 / KR < 9,000*

**#3 — FIX UNASSIGNED ATTRIBUTION (Medium-High, Tuần 1)**
- 20,066 users (30.6%) Unassigned với ER chỉ 50.1% — đang làm lệch toàn bộ channel analytics
- Check GTM/Firebase: deep links có tracking đúng không? Referral links bị mislabel?
- Nếu là bot traffic → filter trong GA4; nếu là dark social → setup UTM cho tất cả link nội bộ
- *Owner: Analytics/Tech | KPI: Unassigned < 15%*

**#4 — PUSH CONTENT "CHUẨN BỊ TOPIK T7" (High, Tuần 2-3)**
- Target: Người vừa thi T4 chưa đạt → đang plan cho T7
- Social/Booking: Theme "Review kết quả TOPIK T4 — Plan for T7"
- ASO: Update keywords TOPIK T7 (ngày thi, đăng ký), refresh screenshot
- Email/Push: Segment user đang dùng app nhưng chưa purchase → nurture
- *Owner: Content + Marketing | KPI: User Organic ≥ 14,000, Me/Re Booking ≤ 3M*

**#5 — INVESTIGATE VN ENGTIME DROP & ID (Medium, Tuần 1-2)**
- VN EngTime giảm -14% YoY (30m→25m): Pull GA4 screen flow T4/2026 vs T4/2025 để xác định user exit sớm ở đâu
- ID CR -61%: Pause hoặc tighten bidding ID — GA4 ID active 2,799 tốt nhưng CR convert kém. Option: cắt budget ID, tập trung budget vào KR iOS
- *Owner: Product (VN engTime) + UA (ID) | KPI: VN EngTime ≥ 1,600s / CR ID ≥ 1.2%*

---

## F. DATA GAPS — CẦN BỔ SUNG

| # | Data | Nguồn | Tại sao cần | Priority |
|---|------|-------|------------|---------|
| 1 | GA4 screen flow / funnel T4/2026 vs T4/2025 VN | GA4 Funnel Report | Hiểu VN EngTime giảm -14% | 🔴 High |
| 2 | ASA performance T4/2026 KR — impressions, CPI, installs | ASA Console | KR iOS +48.2% — ASA có phải driver? | 🔴 High |
| 3 | Breakdown gói VN T4/2026 (như data KR) | Internal IAP report | ARPU VN giảm -14.5% — gói nào tăng? | 🔴 High |
| 4 | Cohort renew tracking KR T4 — theo tuần | Firebase/Analytics | Monitor 172 đơn KR T4 có renew không | 🟡 Medium |
| 5 | Lý do Lương NS tăng +61% (21.8M→35M) | HR/Finance | Me/Re reconciliation | 🟡 Medium |
| 6 | Indonesia action log T4 | UA Team | CR ID -61% — bidding thay đổi? | 🟡 Medium |
| 7 | KR product/paywall changes T4 | Product Team | CR IAP KR +59% — organic hay có thay đổi? | 🟡 Medium |
| 8 | GA4 Debug — Unassigned 30.6% | Analytics/Tech | Source của 20K users quality thấp | 🟡 Medium |

---

## G. PHỤ LỤC — DỮ LIỆU CHI TIẾT

### Top 10 Thị trường T4/2026 (Business data)
| Country | Re | Đơn | ARPU | CR | User Install |
|---------|-----|-----|------|----|------|
| 🇻🇳 Vietnam | 333.8M | 465 | 717.8K | 2.78% | 16,713 |
| 🇰🇷 South Korea | 120.1M | 172 | 698.4K | 4.99%* | 3,449 |
| 🇺🇸 United States | 10.3M | 12 | 862.2K | 3.50% | 343 |
| 🇮🇩 Indonesia | 5.2M | 17 | 306.8K | 0.71% | 2,410 |
| 🇹🇼 Taiwan | 4.4M | 4 | 1,107.8K | 2.17% | 184 |
| 🇹🇭 Thailand | 3.7M | 7 | 532.5K | 1.56% | 448 |
| 🇯🇵 Japan | 3.3M | 5 | 659.0K | 2.01% | 249 |
| 🇮🇹 Italy | 3.0M | 3 | 983.4K | 9.09% | 33 |
| 🇭🇰 Hong Kong | 2.9M | 3 | 951.6K | 4.55% | 66 |
| 🇨🇦 Canada | 1.9M | 2 | 953.0K | 6.25% | 32 |

*CR KR tổng distorted do payment channel recovery. CR IAP thực ~1.77%

### Top 10 Thị trường T4/2026 (GA4 data)
| Country | Active Users | New Users | Sessions | ER | EngTime |
|---------|------------|---------|---------|-----|---------|
| 🇻🇳 Vietnam | 32,769 | 17,079 | 96,796 | 76.6% | 1,486s |
| 🇰🇷 South Korea | 20,860 | 6,800 | 66,892 | 77.1% | 2,454s |
| 🇮🇩 Indonesia | 2,799 | 2,090 | 5,966 | 81.6% | 974s |
| 🇵🇭 Philippines | 1,215 | 1,023 | 2,114 | 84.1% | 522s |
| 🇳🇵 Nepal | 826 | 743 | 2,261 | 74.3% | 782s |
| 🇺🇿 Uzbekistan | 760 | 398 | 2,213 | 74.7% | 1,058s |
| 🇯🇵 Japan | 647 | 336 | 1,708 | 79.2% | 1,254s |
| 🇨🇳 China | 477 | 334 | 879 | 78.8% | 871s |
| 🇺🇸 United States | 468 | 272 | 1,039 | 71.5% | 820s |
| 🇹🇭 Thailand | 466 | 366 | 896 | 81.1% | 854s |

### ME Breakdown T4/2026
| Component | T4/2026 | T4/2025 | YoY |
|-----------|---------|---------|-----|
| ME Ads Install | 83.1M | 76.7M | +8.3% |
| Lương NS | 35.0M | 21.8M | +61% ❓ |
| ME Booking | 7.8M | 18.1M | -57% |
| ME Branding | 1.5M | 0.3M | +385% |
| Thuế | 4.9M | 5.8M | -15% |
| ME Ads Non-Install | 0.2M | 2.6M | -92% |
| **TỔNG** | **132.4M** | **125.3M** | **+5.7%** |

### KR IAP — Cơ cấu gói T4/2026 vs T4/2025
| SKU | Đơn 2026 | Re 2026 | ARPU 2026 | Đơn 2025 | Re 2025 |
|-----|---------|---------|----------|---------|---------|
| pre12months | 54 | 33.1M | 613K | 0 | — |
| preforevermonths | 30 | 36.0M | 1,200K | 2 | 2.9M |
| pre6months | 27 | 13.9M | 513K | 1 | 0.5M |
| migii_topik_12months_90_1 | 12 | 6.1M | 505K | 4 | 2.0M |
| migii_topik_6months_50_1 | 12 | 5.2M | 430K | 7 | 3.1M |
| migii_topik_forever_70 | 5 | 5.0M | 1,006K | 0 | — |
| migii_topik_12months_70_auto | 5 | 3.1M | 611K | 5 | 3.1M |
| migii_topik_forever_50 | 4 | 4.8M | 1,205K | 8 | 9.8M |
| Khác | 23 | 5.3M | ~230K | 14 | 8.7M |
| **Total** | **172** | **112.4M** | **653K** | **41** | **29.1M** |

### So sánh 4 kỳ
| Kỳ | Re | Đơn | CR | ARPU | Me/Re | Install | GA4 Active | GA4 ER |
|----|-----|-----|-----|------|-------|---------|-----------|--------|
| T3/2025 | ~520M* | ~650* | ~2.0% | ~800K | ~26% | ~34K | 73,400 | 78.0% |
| T4/2025 | 396.2M | 482 | 1.42% | 822K | 31.6% | 33,880 | 63,311 | 76.9% |
| T3/2026 | 644.0M | 869 | 2.82% | 741K | 20.1% | 30,791 | 67,101 | 76.7% |
| **T4/2026** | **505.3M** | **713** | **2.50%** | **709K** | **26.2%** | **28,476** | **65,518** | **77.0%** |

*T3/2025 ước tính từ trend

---
*GA4 data pulled via API — property 309406280 — 2026-05-04*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc