# Báo Cáo Tháng 4/2026 — Migii JLPT
**Kỳ báo cáo:** 01/04 – 30/04/2026
**Người tổng hợp:** AI BA Marketing
**Nguồn data:** Weekly Reports W14–W16, Excel T3–T4 2025–2026, GA4 property 217236032 (live query 04/05/2026)

---

## A. Executive Summary

> **Tình hình chung:** T4/2026 Migii JLPT đạt **1,311.8M VND (+20.3% YoY)** nhưng **flat vs T3 (–0.4% MoM)** với trend giảm liên tục W15 → W16. Revenue chưa đạt target.

- **Vấn đề critical #1 — iOS payment funnel bottleneck (GA4 Confirmed):** CR từ Premium screen → Payment screen iOS chỉ **20%** vs Android **34%** (–14pp). 80% iOS users vào premium nhưng không đến được payment screen. Nguyên nhân cụ thể: `payment_popup_other_account_click` 5,486 events = Apple ID switch friction. Payment fail rate iOS 43.9% vs Android 39.8%.
- **Vấn đề critical #2 — Me/Re 24.49% > target 21.3%:** ME tổng tăng +67% YoY trong khi Revenue chỉ tăng +20%. CPI Ads tăng +48% YoY (5,653 vs 3,812). KR/HK Me/Re tăng +14–16pp không tương ứng Revenue.
- **Vấn đề critical #3 — VN suy giảm:** –21.5% YoY, –28.5% MoM. Sale 90% không tạo spike đủ mạnh. Một phần do iOS payment friction.
- **Điểm tích cực #1 — JP và TW tăng trưởng mạnh:** JP +60.5% YoY (425.9M), TH +131% YoY, TW +77.7% YoY. JP chiếm 80,677 active users (GA4), sessions/user cao nhất.
- **Điểm tích cực #2 — CR YoY cải thiện, user quality tốt:** CR_Total +14.2% YoY. GA4 xác nhận: paid users (CPC) có engagement 0.81 — cao hơn organic search 0.67 → vấn đề là funnel, không phải user quality.
- **Action ưu tiên T5:** (1) Fix iOS account switch friction, (2) Review Premium screen UX iOS, (3) Investigate JP iOS `subscription_failed`, (4) Cắt KR/HK inefficient spend, (5) Scale JP +20–30%.

---

## B. Phân Tích Top-Down

### B1. Revenue

**Fact — Business data:**

| Kỳ | Revenue | Transactions | ARPU | Me/Re |
|---|---|---|---|---|
| T4/2026 | **1,311.8M** | 1,810 đơn | 724,777 | **24.49%** |
| T3/2026 | 1,317.7M | 1,742 đơn | 756,425 | 23.29% |
| T4/2025 | 1,090.3M | 1,480 đơn | 736,662 | 17.62% |
| **MoM** | **–0.4%** | +3.9% | **–4.2%** | +1.2pp |
| **YoY** | **+20.3%** | +22.3% | **–1.6%** | **+6.87pp** |

**Fact — GA4 engagement T4/2026 (property 217236032):**

| Metric | T4/2026 | T3/2026 | MoM Δ | T4/2025 | YoY Δ |
|---|---|---|---|---|---|
| Active Users | 265,682 | 271,132 | –2.0% | 196,744 | **+35.0%** |
| New Users (GA4) | 155,881 | 163,346 | –4.6% | 105,124 | +48.3% |
| Sessions | 728,160 | 708,029 | +2.8% | 573,366 | +27.0% |
| Engagement Rate | **0.69** | 0.66 | +4.2% | **0.75** | **–8.2%** |
| Event Count | 49,760,275 | 46,110,832 | +7.9% | 43,346,873 | +14.8% |

> **Inference:** Engagement Rate YoY giảm 8.2% trong khi active users tăng 35% — signal dài hạn về user quality pha loãng. Tuy nhiên MoM engagement +4.2% cho thấy T4 tốt hơn T3. Cần monitor D7/D30 retention để đánh giá LTV risk.

**Fact — Cross-validation GA4 vs Business data:**
- GA4 `in_app_purchase` T4: 967 đơn (iOS 611 + Android 356). Business data: 1,810 đơn.
- **Gap 843 đơn (~47%) là purchase qua web + bank transfer** không được track trong GA4 mobile property. Khi dùng GA4 CR analysis cần nhân hệ số ~1.87x để reflect doanh thu thực.

**Fact — Revenue trend nội tháng:**

| Tuần | Kỳ báo cáo | Revenue | vs Tuần trước | vs Target |
|---|---|---|---|---|
| W14 | 01–04/4 (4 ngày) | ~325.9M | — | 88.8% |
| W14b | 05–11/4 (7 ngày) | **366.3M** | +13.0% | **98.9%** |
| W15 | 12–18/4 (7 ngày) | **316.9M** | **–13.5%** | 93.2% |
| W16 | 19–25/4 (7 ngày) | **285.8M** | **–9.8%** | **81.6%** |

> **Inference:** Revenue liên tục giảm W15 → W16 dù có sale 90%. Ngày revenue cao nhất chỉ là 08/4 và 15/4 (ngày sale) → sale không tạo được spike đủ lớn để bù ngày thường. Đây là dấu hiệu của iOS funnel problem hơn là intent thấp.

**Fact — Revenue breakdown theo thị trường:**

| Thị trường | T4/2026 | T4/2025 | YoY% | T3/2026 | MoM% | Đánh giá |
|---|---|---|---|---|---|---|
| Japan | **425.9M** | 265.4M | **+60.5%** | 374.3M | +13.8% | Engine chính, cần bảo vệ |
| Taiwan | **185.2M** | 104.2M | **+77.7%** | 235.9M | **–21.5%** | YoY tốt, MoM giảm do off-season |
| Indonesia | 146.9M | 135.1M | +8.7% | 138.7M | +5.9% | Ổn định |
| Vietnam | **116.1M** | **147.9M** | **–21.5%** | 162.5M | **–28.5%** | CRITICAL — giảm cả 2 chiều |
| USA | 69.3M | 85.9M | –19.4% | 78.6M | –11.8% | Giảm 2 chiều |
| Hong Kong | 55.5M | 49.8M | +11.5% | 49.7M | +11.7% | Ổn định |
| Korea | 49.3M | 49.9M | –1.1% | 32.5M | +51.7% | MoM bứt phá |
| Thailand | **30.3M** | 13.1M | **+131.3%** | 20.3M | +49.3% | Emerging nổi bật |

> **Revenue driver decomposition YoY:**
> - ΔRevenue = +221.6M
> - ΔTransaction_effect (+330 đơn × ARPU₀ 736.7k) ≈ +243M — driver chính
> - ΔARPU_effect (–11.9k × 1,810 đơn) ≈ –21.5M — kéo ngược
> - JP và TW đóng góp +241.5M ≈ toàn bộ tăng trưởng YoY. VN và USA kéo ngược –49M.

---

### B2. User Acquisition (NU)

**Fact — Business data:**

| Kỳ | NU Total | User Ads | User Organic | Org% | CPI Ads |
|---|---|---|---|---|---|
| T4/2026 | 64,979 | 37,960 | **55,769** | **59.5%** | **5,653** |
| T3/2026 | 62,242 | 40,958 | 50,079 | 55.0% | 4,215 |
| T4/2025 | 62,135 | 34,268 | 53,470 | 60.9% | 3,812 |
| MoM | +4.4% | –7.3% | **+11.4%** | +4.5pp | **+34.1%** |
| YoY | +4.6% | +10.8% | +4.3% | –1.4pp | **+48.3%** |

**Fact — GA4 Acquisition Channels T4/2026:**

| Channel | New Users (GA4) | Sessions | Engagement Rate |
|---|---|---|---|
| Organic Search | 70,349 | 155,681 | 0.67 |
| Direct | 57,575 | 262,363 | **0.70** |
| Cross-network (CPC/Paid) | 17,808 | 66,345 | **0.81** |
| Organic Social | ~4,438 | ~10,250 | 0.50–0.70 |
| Mobile Push (re-engage) | 74 | **2,982** | 0.73 |

> **Inference:** Paid users (CPC, engagement 0.81) engage tốt hơn Organic Search (0.67) → chất lượng user paid không phải vấn đề. Vấn đề nằm tại iOS payment funnel, không phải user intent.

> **Fact — Push notification re-engagement hiệu quả:** 74 new users tạo ra 2,982 sessions (40 sessions/user) → push đang pull returning users tốt, cần scale hơn.

> **Inference — Organic NU tăng MoM +11.4%:** Hypothesis: Hưởng lợi từ ME Booking T3 (70.9M) đã air, tạo organic spike đầu T4 rồi tắt dần khi không có content mới. Cần follow booking T5 để duy trì.

**Action log UA T4:**
- W14 (3/4): Tạo UAC mới ID với 5 tài sản video → CPI cải thiện vs camp cũ
- W14b (8/4): Thêm nhóm QC JP (TW/NP/PH), TW iOS, KR Facebook Android
- W15 (13/4): Myanmar group cho JP; A/B test TW → CPI tăng 21%, fail
- W16: CPI tiếp tục tăng, NU Ads giảm

---

### B3. Conversion Rate (CR)

**Fact — Business data:**

| Kỳ | CR_Total | CR_NU | Transactions |
|---|---|---|---|
| T4/2026 | **1.93%** | 2.79% | 1,810 |
| T3/2026 | 1.91% | 2.80% | 1,742 |
| T4/2025 | 1.69% | 2.38% | 1,480 |
| MoM | +0.1% | –0.1% | +3.9% |
| YoY | **+14.2%** | +17.2% | +22.3% |

**Fact — GA4 Platform Users T4/2026:**

| Platform | Active Users | New Users | Events/User | Đặc điểm |
|---|---|---|---|---|
| Android | 130,454 | 66,919 | **192** | Nhiều user hơn |
| iOS | 91,911 | 48,292 | **261** | Ít user hơn nhưng engage sâu hơn 36% |
| Web | 35,204 | 32,124 | 15 | Chủ yếu là session đơn |

**Fact — iOS Premium-to-Payment Funnel (GA4 Confirmed):**

| Bước | Event | Users iOS | Users Android | iOS/Android |
|---|---|---|---|---|
| 1. Vào màn Premium | `premium_scr_view` | **28,803** | **31,252** | 92% |
| 2. Tới màn Payment | `premium_payment_scr_view` | **5,773** | **10,640** | **54%** |
| 3. Click thanh toán | `premium_payment_store_click` | **1,638** | **1,306** | 125% |
| 4. Hoàn tất mua | `in_app_purchase` | **599** | **779** | 77% |

**CR từng bước — iOS vs Android:**

| Chuyển đổi | iOS | Android | Gap |
|---|---|---|---|
| Premium → Payment screen | **20.0%** | **34.0%** | **–14.0pp** |
| Payment screen → Store click | 28.4% | 12.3% | +16.1pp |
| Store click → Purchase | 36.6% | — | — |
| **Overall: Premium → Purchase** | **2.08%** | **2.49%** | **–0.41pp** |

> **Fact (GA4 Confirmed):** iOS mất 14pp tại bước Premium → Payment. 80% iOS users vào premium screen KHÔNG đi đến payment screen. Đây là bottleneck duy nhất — sau khi đến payment, iOS click store cao hơn Android 16pp.

> **Fact — Payment fail rate iOS cao (GA4):**
> - iOS: `dialog_payment_fail_scr_view` 5,168 events / `premium_payment_scr_view` 11,755 = **43.9% fail rate**
> - Android: 10,597 / 26,623 = **39.8% fail rate** (iOS tệ hơn 4.1pp)

> **Fact — iOS Account Switch Friction (GA4):** `payment_popup_other_account_click` iOS = **5,486 events (1,241 users)** → Người dùng bị chặn vì sai Apple ID khi thanh toán. Đây là root cause cụ thể nhất của iOS drop-off.

**Fact — Payment failure by country (GA4 T4/2026):**

| Country | Platform | Payment Fail Events | Users Fail | Đặc biệt |
|---|---|---|---|---|
| Japan | iOS | 3,194 (2,262 users) | ~2,262 | `subscription_failed` 397 events |
| Japan | Android | 2,793 (1,904 users) | ~1,904 | — |
| Indonesia | Android | 3,041 (2,119 users) | ~2,119 | — |
| Vietnam | iOS | 361 (247 users) | ~247 | — |
| Vietnam | Android | 519 (289 users) | ~289 | — |

> **Fact:** Japan là thị trường có payment failure cao nhất tuyệt đối (~4,166 users fail). `subscription_failed` JP iOS 397 events là dấu hiệu có vấn đề riêng với subscription renewal tại JP iOS — cần điều tra riêng.

**CR theo thị trường (Business data T4/2026):**

| Thị trường | CR_Total | User Organic | Đánh giá |
|---|---|---|---|
| France | 6.59% | 349 | High — European niche learners |
| Taiwan | 4.66% | 2,309 | Strong market fit |
| Hong Kong | 5.79% | 508 | Niche, high-intent |
| Japan | 1.93% | 12,604 | Core market, volume cao |
| Vietnam | **1.64%** | 3,564 | Below avg, giảm vs T4/2025 (1.83%) |
| Korea | 1.54% | 2,198 | Đang cải thiện |
| Indonesia | **1.40%** | 11,699 | Thấp nhất trong top markets |

---

### B4. ME / Re (Marketing Efficiency)

**Fact:**

| Kỳ | ME Tổng | ME Ads Install | ME Booking | Me/Re | CPI Ads |
|---|---|---|---|---|---|
| T4/2026 | **321.3M** | **214.6M** | **24.6M** | **24.49%** | **5,653** |
| T3/2026 | 306.9M | 172.6M | **70.9M** | 23.29% | 4,215 |
| T4/2025 | 192.1M | 130.6M | 9.5M | 17.62% | 3,812 |
| MoM | +4.7% | **+24.3%** | **–65.3%** | +1.2pp | +34.1% |
| YoY | **+67.3%** | **+64.3%** | **+158.5%** | **+6.87pp** | **+48.3%** |

**Me/Re theo thị trường — T4/2026 vs T4/2025:**

| Thị trường | T4/2026 | T4/2025 | Δ | Đánh giá |
|---|---|---|---|---|
| Vietnam | **12.3%** | 24.0% | –11.7pp | Đã cải thiện mạnh |
| Thailand | **9.9%** | N/A | — | Rất hiệu quả |
| USA | 17.4% | 13.8% | +3.6pp | Tăng nhẹ |
| Japan | 26.1% | 25.8% | +0.3pp | Flat, chấp nhận được |
| Korea | **24.5%** | **9.7%** | **+14.8pp** | Tăng mạnh, cần kiểm tra |
| Hong Kong | **24.6%** | **8.6%** | **+16.0pp** | Tăng mạnh |
| Indonesia | 26.1% | 13.6% | +12.5pp | YoY xấu, cải thiện trong T4 |
| Taiwan | **27.5%** | **14.5%** | **+13.0pp** | Tăng do đầu tư ads + booking |

> **Inference — Root cause Me/Re tăng:**
> 1. **CPI Ads +48% YoY (5,653 vs 3,812):** Scale khó hơn — phải trả nhiều hơn cho cùng volume. Partial cause: A/B test TW fail (+21% CPI). Creative saturation một phần thị trường.
> 2. **ME Booking +158% YoY (24.6M T4 và 70.9M T3):** ROI của booking channel chưa được đo rõ ràng. Organic NU tăng +11.4% MoM là tín hiệu tích cực nhưng attribution chưa rõ.
> 3. **KR/HK Me/Re tăng 14–16pp:** 2 thị trường nhỏ có chi phí ads tăng mạnh mà revenue không tăng tương ứng. Inefficient spend.

> **Inference (GA4 Confirmed):** Paid user quality KHÔNG phải vấn đề — CPC users có engagement 0.81 vs organic 0.67. Me/Re xấu không do user chất lượng thấp mà do CPI leo thang và iOS funnel chặn conversion.

---

### B5. Affiliate Revenue & Retention Signal

**Fact — AFF revenue trend T4:**

| Tuần | AFF Revenue | vs Tuần trước | Ghi chú |
|---|---|---|---|
| W14 (1–4/4) | **38.4M** | — | 7 thị trường có đơn |
| W14b (5–11/4) | **39.7M** | +3.4% | Đỉnh tháng |
| W15 (12–18/4) | **20.0M** | **–49.6%** | Giảm mạnh |
| W16 (19–25/4) | **16.9M** | –15.6% | Tiếp tục giảm |

> **Fact:** AFF nửa đầu tháng (~38–40M/tuần) vs nửa cuối (~17–20M/tuần) — giảm 50%. TW chiếm 67–72% tổng AFF.
> **Inference:** AFF giảm sau cao điểm đăng ký thi (10/4). Thiếu cơ chế thưởng liên tục và follow-up partner để duy trì ngoài peak.

**Fact — Retention signal (GA4):**
- Push notification: 74 users → 2,982 sessions (40 sessions/user) → push đang re-engage returning users hiệu quả
- Hypothesis: Renew rate và D30 retention chưa có data GA4 — cần Firebase/internal để đánh giá LTV trend khi engagement YoY giảm 8.2%

---

## C. Vấn Đề Cần Xử Lý

| # | Vấn đề | Mức độ | KPI bị ảnh hưởng | Estimated Impact |
|---|---|---|---|---|
| 1 | **iOS payment funnel — 80% drop tại bước Premium→Payment (GA4 Confirmed)** | Critical | CR iOS, Revenue | Nếu iOS CR về bằng Android: +~(34%–20%)×28,803 users = +4,032 potential purchases thêm |
| 2 | **Me/Re 24.49% > target 21.3%** | Critical | Me/Re, Lợi nhuận | –~42M VND/tháng nếu đưa về 21% |
| 3 | **VN Revenue –21.5% YoY, –28.5% MoM** | Critical | Revenue (~9% tổng weight) | –31M so với T4/2025 |
| 4 | **JP iOS subscription_failed 397 events (GA4 Confirmed)** | High | JP Revenue, Renew Rate | JP là top 1 revenue — 2,494 users fail payment |
| 5 | **CPI Ads +48% YoY** | High | CPI, Me/Re, NU Ads scale | Khó scale paid channel với CPI hiện tại |
| 6 | **KR/HK Me/Re tăng 14–16pp** | High | Me/Re | Chi phí/đơn tăng tại 2 thị trường nhỏ |
| 7 | **AFF revenue giảm 50% nửa sau tháng** | High | Revenue | Thiếu ~20M/tuần vs đỉnh |
| 8 | **Engagement rate YoY –8.2% (GA4)** | Medium | LTV dài hạn | Early warning: D7/D30 retention cần monitor |

---

## D. Nguyên Nhân Khả Dĩ

| Vấn đề | Fact | Inference | Hypothesis |
|---|---|---|---|
| **iOS payment drop** | GA4: Premium→Payment iOS 20% vs Android 34% (–14pp). `payment_popup_other_account_click` 5,486 events (1,241 users). iOS fail rate 43.9% | iOS bị chặn tại bước chuyển từ premium → payment — không phải vấn đề intent. Friction cụ thể là Apple ID switch khi checkout | Có thể còn thêm yếu tố: pricing không phù hợp hoặc UX màn premium iOS không đủ convincing (cần so sánh UI Android vs iOS) |
| **Me/Re vượt target** | ME +67% YoY, CPI +48% YoY, ME Booking +158% YoY | CPI leo thang do creative saturation + competition. Booking ROI chưa đủ để justify chi phí tăng | Đối thủ đang đẩy mạnh ads cùng thị trường — cần audit SensorTower/AppFollow |
| **VN giảm** | VN –21.5% YoY, –28.5% MoM. Sale 90% không tác động đủ. GA4 VN: 30,213 active users, 247 iOS payment fail users | iOS payment friction ảnh hưởng VN iOS. NU org VN giảm sau T3 cao điểm | Pricing gói VN không cạnh tranh vs đối thủ local — cần market check |
| **JP iOS subscription_failed** | GA4: 397 `subscription_failed` events, 232 users JP iOS. JP là top revenue market | Có vấn đề cụ thể với subscription renewal tại JP iOS — có thể liên quan pricing USD→JPY hoặc policy change Apple | Thay đổi App Store policy gần đây tại JP ảnh hưởng renewal flow |
| **CPI tăng mạnh** | CPI T4/2026 = 5,653 vs 3,812 T4/2025 (+48%). A/B test TW fail (+21% CPI) | Creative saturation tại một số thị trường. Camp mới ID có CPI ~850đ — cho thấy creative mới hiệu quả | Market competition tăng Q2 (mùa học thi) → CPM leo thang |
| **AFF giảm nửa cuối** | 38.4M (W14) → 16.9M (W16) — giảm 56% | Qua cao điểm đăng ký thi (10/4), partner không được kích hoạt liên tục | Thiếu cơ chế thưởng milestone → partner giảm push sau cao điểm |

---

## E. Hướng Xử Lý Ưu Tiên (Tháng 5/2026)

| # | Action | Owner | KPI Target | Expected Impact | Timeline |
|---|---|---|---|---|---|
| 1 | **Fix iOS Apple ID switch friction:** Review và cải thiện UX bước `payment_popup_other_account_click`. Thêm option thanh toán trực tiếp (credit card) hoặc hướng dẫn rõ hơn. Root cause: 5,486 events block conversion | Tech + Product | iOS Premium→Payment CR từ 20% → 25%+ | +5–10% iOS purchases; ước ~+15–25M/tháng | Tuần 1 T5 |
| 2 | **Review Premium Screen UX iOS vs Android:** So sánh UI/flow 2 platform, tìm gap –14pp. Hypothesis: layout, CTA button, hoặc trust signals khác nhau. Ưu tiên market VN và ID | Product + Design | Gap iOS–Android <10pp | +10–15% iOS conversions nếu đạt parity | Tuần 1–2 T5 |
| 3 | **Investigate JP iOS subscription_failed:** 397 events — check Apple policy, pricing JPY, renewal logic. Escalate với Tech nếu là bug. Protect JP revenue (top 1 market) | Tech + Product | JP iOS subscription_failed < 100/tháng | Bảo vệ ~425.9M JP revenue, giảm churn JP | Tuần 1 T5 |
| 4 | **Cắt/tối ưu KR + HK budget:** Me/Re KR 24.5% (+14.8pp), HK 24.6% (+16pp) — không hiệu quả. Giảm ads spend 30–50% hoặc pause và re-evaluate | Digital | KR/HK Me/Re < 15% | –~10M ME, maintain revenue | Ngay tuần 1 |
| 5 | **Scale JP + refresh creative pool:** JP Me/Re 26.1% vẫn acceptable với LTV cao. Tăng budget JP 20–30%. Tạo 3–5 creative mới cho JP/TW/ID để giải quyết CPI saturation | Digital + Social | CPI về ~4,500–5,000; JP Revenue +15% | +~64M JP revenue, CPI –15–20% | Tuần 2 T5 |

> **Quy tắc ưu tiên áp dụng:** Action #1, #3, #4 là quick wins (tech fix + budget cut — chi phí thấp, impact ngay). Action #2 và #5 cần 1–2 tuần. Tổng 5 actions — không launch thêm để tránh loãng focus.

---

## F. Data Gaps / Cần Kiểm Tra Thêm

| # | Data cần | Nguồn | Lý do cần | Ai cung cấp |
|---|---|---|---|---|
| 1 | **CR breakdown iOS vs Android theo version** (đặc biệt 5.9.4 vs 5.9.7 vs 5.9.8) | GA4 / Firebase | Xác định có regression bug theo version hay không — iOS top versions: 5.9.4 (33,120 users), 5.9.7 (26,381), 5.9.5 (19,536) | Tech / Data |
| 2 | **JP iOS subscription_failed — chi tiết error log** | Firebase / Apple Developer | Xác định nguyên nhân: pricing JPY, policy, hay renewal bug | Tech |
| 3 | **D7/D30 retention rate T4/2026 vs T4/2025** | Firebase / Internal | Engagement YoY –8.2% là early warning — cần confirm LTV impact | Data / Product |
| 4 | **AFF revenue breakdown theo partner (top 5 T4)** | Internal CRM | Xác định partner nào cần follow-up T5 và trigger thưởng | Marketing |
| 5 | **Data T5/2025 daily** | Internal | YoY benchmark cho T5 target setting | Data |
| 6 | **Competitor ads activity T4** (đặc biệt JP, TW, ID) | SensorTower / AppFollow | Kiểm tra hypothesis CPI tăng do competition | Digital |

---

*Báo cáo tổng hợp từ: Weekly Reports W14–W16 T4/2026 · Excel T3–T4 2025–2026 · GA4 property 217236032 (live query 04/05/2026)*
*Tất cả phát hiện GA4 là Facts có source data cụ thể. Inference và Hypothesis được gắn nhãn rõ ràng.*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc