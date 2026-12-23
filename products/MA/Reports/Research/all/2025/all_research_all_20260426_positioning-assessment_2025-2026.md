# Đánh giá Định vị Thị trường Mazii — Multi-market Positioning Assessment 2025-2026

| Field | Value |
|-------|-------|
| Report Date | 26/04/2026 |
| Period | 2025 (full year) + Q1/2026, có so sánh xu hướng từ Q1/2024 |
| Markets | Vietnam (VN), Japan (JP), Taiwan (TW), Indonesia (ID), United States (US) |
| Nguồn dữ liệu | Raw Data/Research/Mazii - Nghiên cứu Định vị.csv (đánh giá định vị thị trường nội bộ) — tổng hợp Sensor Tower DL + Revenue, Business Metrics, Keyword volume, Retention, Benchmark đối thủ |
| Phân tích bởi | Researcher (multi-market positioning synthesis) |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Mục tiêu | Đánh giá vị thế Mazii trên 5 thị trường (DL share, Revenue share, Brand share, Retention, Unit Economics) → matrix định vị → giải pháp theo từng market |
| Frameworks áp dụng | Market Share × Brand Share matrix · Unit Economics (LTV/CAC, ME/RE) · Retention benchmark (D1/D7/D30) |

---

## LAYER 1 — Quyết định cho anh (đọc 60 giây)

### 6 insight có hành động ngay

**1. Chỉ Vietnam đạt brand dominance (>60%) — 4 thị trường còn lại Mazii là "một từ điển trong nhiều".** Brand keyword share: VN 72.4% / TW 1.0% / ID 4.4% / JP ~5-10% (ước tính) / US <1%. → **Therefore:** Vietnam là thị trường duy nhất đủ điều kiện chuyển định vị từ "từ điển" sang "nền tảng học". 4 thị trường còn lại cần brand building TỪ ĐẦU, không phải nâng cấp thông điệp.

**2. Mazii có RPD thấp nhất ($0.25) trong nhóm đối thủ Nhật ngữ.** Bunpo $1.77 / MOJi Dict $1.86 / renshuu $1.14 / Teuida $1.03 — gấp 4-7x Mazii. Ngay cả HeyJapan (cùng hệ sinh thái eUp) cũng $0.28 ≈ Mazii. → **Therefore:** vấn đề không phải "không có user", mà là "user không trả tiền". Pricing/packaging/paywall optimization là đòn bẩy ARPU lớn hơn UA spend.

**3. Japan đã từ "growth machine" chuyển sang "rủi ro defending" trong 24 tháng.** CPI Ads tăng từ ~59K VND (Q1/2024) lên ~155K VND (Q1/2026) = 2.6x. ROAS giảm từ ~13.5x xuống ~7x. JP vẫn là 61.1% tổng revenue Mazii nhưng momentum đã đảo chiều. → **Therefore:** ưu tiên defend retention (D1=29% iOS đã tốt) + nâng ARPPU + giảm dependency Admob (đang chiếm 49.7% revenue JP — single point of failure). Không scale UA spend tới khi unit economics phục hồi.
**Sản phẩm:** Mazii (MA)

**4. Indonesia có volume lớn nhất (577K DL) nhưng monetization gần zero — RPD $0.07, CR 0.64%, Android D30 chỉ 2.3%.** Volume play đang lỗ. → **Therefore:** PAUSE growth investment trên ID, FIX product (Android retention 2.3% là tín hiệu structural problem) + payment localization (rào cản chuyển khoản tài khoản cá nhân VN làm mất niềm tin) trước khi scale lại.

**5. Taiwan unit economics đỏ — ME/RE = 46.4%, LTV/CAC = 2.16, Retention thấp hơn VN 35-50% ở mọi metric.** Brand awareness 1%. → **Therefore:** quyết định binary — hoặc CUT/giảm spend xuống mức maintenance, hoặc commit invest sâu vào localization tiếng Trung phồn thể + content marketing để fix retention. KHÔNG nên duy trì state hiện tại (đốt tiền không thấy traction).

**6. US có user "sticky" nhất (D30 iOS 28.8%) + ARPPU cao nhất (684K VND) — nhưng đang lỗ ME/RE 54%, LTV/CAC 1.85, share <1%.** Retention chứng minh có PMF cho 1 segment hẹp. → **Therefore:** tạm dừng paid ads US, dồn lực vào ASO + organic + trust building (review/social proof) → quay lại scale khi có localized content cho Western audience.

### Ma trận định vị (DL Share × RE Share)

```
                  DL Share cao              DL Share thấp
            ┌──────────────────────┬──────────────────────┐
RE Share    │     ★ VIETNAM        │     ★ JAPAN          │
cao         │  DL: 59.8% | RE:23%  │  DL: 42% | RE: 12%   │
            │  Brand: 72% DOMINANT │  RE = 61% tổng Mazii │
            │  → HARVEST & UPSELL  │  → DEFEND & OPTIMIZE │
            ├──────────────────────┼──────────────────────┤
RE Share    │     INDONESIA        │  TAIWAN  │   US      │
thấp        │  DL:25% | RE:11%     │  DL:29%  │  DL:5%    │
            │  RPD: $0.07          │  ME/RE   │  ME/RE    │
            │  Brand: 0.1%         │  46%     │  54%      │
            │  → FIX MONETIZATION  │  → CUT/  │  → PAUSE  │
            │                      │    FIX   │    & GTM  │
            └──────────────────────┴──────────────────────┘
```

### Data confidence tổng thể

| Claim | Confidence |
|-------|-----------|
| DL share + Revenue share per market | ✅ Verified (Sensor Tower 2025) |
| Brand keyword share | ✅ Verified (Keyword Planner 2025-2026, 5,000+ kw analyzed) |
| Retention D1/D7/D30 per market × platform | ✅ Verified (BM internal) |
| CPI / ME/RE / LTV/CAC | ✅ Verified (BM internal 2025) |
| RPD đối thủ (Bunpo/MOJi/renshuu...) | ✅ Verified (Sensor Tower 2025) |
| Brand share JP & US | 🟡 Estimated (chưa có Keyword Planner JP/US, ước tính từ proxy) |

---

## LAYER 2 — Chi tiết

---

## 1. Lượt tải & Ranking từ khóa chính

### 1.1 Lượt tải Mazii 2025 (full year)

| Thị trường | Mazii DL (2025) | Tổng thị trường DL | Market Share DL | Tăng trưởng YoY |
|---|---|---|---|---|
| Indonesia | 577,450 | 2,265,374 | **25.5%** | -17.5% |
| Japan | 379,025 | 893,090 | **42.4%** | -17.5% |
| Vietnam | 342,941 | 573,164 | **59.8%** | -17.2% |
| Taiwan | 154,442 | 535,576 | **28.8%** | -31.5% |
| US | 45,937 | 1,000,534 | **4.6%** | +9.6% |

**Nhận định:** VN là thị trường Mazii thống trị nhất về download share (59.8%). Indonesia có volume tuyệt đối lớn nhất nhưng share chỉ ~25%. US gần như không có hiện diện (<5%). Tăng trưởng YoY âm ở 4/5 thị trường — chỉ US +9.6%.

### 1.2 Ranking DL — Sensor Tower Jan-Sep 2025

| Thị trường | Mazii DL (9 tháng) | Tổng DL ngành | Share |
|---|---|---|---|
| Japan | 141,820 | 749,746 | 18.9% |
| Vietnam | 136,625 | 471,762 | 29.0% |
| Indonesia | 379,241 | 2,032,046 | 18.7% |
| Taiwan | 89,825 | 462,819 | 19.4% |
| US | 19,296 | 643,380 | 3.0% |

> Lưu ý: 2 nguồn (full year Mazii internal vs Sensor Tower 9 tháng) cho share khác nhau do scope thời gian + công thức peer benchmark. Sensor Tower share thường thấp hơn vì pool đối thủ rộng hơn.

---

## 2. Doanh thu, cấu trúc & so sánh đối thủ

### 2.1 Doanh thu Mazii 2025 (VND)

| Thị trường | Revenue 2025 (VND) | % Tổng RE | Tổng thị trường RE ($) | Mazii RE ($) | Thị phần RE |
|---|---|---|---|---|---|
| Japan | 13,565M | **61.1%** | $656,110 | ~$543K | ~12.0% |
| Vietnam | 3,933M | 17.7% | $60,924 (9mo) | ~$157K | ~23.4% |
| Taiwan | 2,075M | 9.3% | $520,008 | ~$83K | ~10.0% |
| Indonesia | 1,141M | 5.1% | $97,518 (9mo) | ~$46K | ~11.3% |
| US | 508M | 2.3% | $1,860,479 | ~$20K | ~0.7% |
| **Tổng** | **~22,200M** | **100%** | — | **~$888K** | — |

> **Insight chính:** Japan đóng góp 61.1% revenue Mazii — single market dependency. Bất kỳ rủi ro nào ở JP (CPI tăng, ROAS giảm, Admob giảm) đều impact toàn bộ business.

### 2.2 Cấu trúc revenue theo phương thức thanh toán

| Thị trường | IAP | Admob | Purchase (Bank) | Web | RPD ($) |
|---|---|---|---|---|---|
| Japan | 16.8% | **49.7%** | 29.5% | 4.1% | $0.98 |
| Vietnam | 11.7% | 14.7% | **56.3%** | 17.3% | $0.43 |
| Taiwan | **85.3%** | 12.2% | 0.1% | 2.5% | $0.37 |
| Indonesia | 28.4% | 19.0% | **44.4%** | 8.1% | $0.07 |
| US | **90.9%** | 9.1% | 0% | 0% | $0.56 |

**Quan sát:**
- **JP phụ thuộc Admob (49.7%)** — single point of failure. Admob giảm = JP revenue giảm. Cần shift sang IAP/subscription.
- **VN phụ thuộc Bank transfer (56.3%)** — cấu trúc đặc thù VN do user không có thẻ quốc tế. Web cũng đáng kể (17.3%).
- **TW gần như chỉ IAP (85.3%)** — locked-in App Store ecosystem.
- **ID có Bank transfer 44.4%** — nhưng đây là rào cản (chuyển khoản tài khoản cá nhân VN, không phải company).
- **US 90.9% IAP** — chuẩn Western, không cần local payment.

### 2.3 Benchmark đối thủ (Toàn cầu, USD 2025)

| App | Downloads | Revenue | RPD | Notes |
|---|---|---|---|---|
| Teuida | 1,414,444 | $1,456,852 | $1.03 | High-monetization |
| **Bunpo** | 596,778 | $1,054,313 | **$1.77** | Premium pricing |
| HeyJapan (eUp) | 1,535,381 | $429,712 | $0.28 | Cùng hệ sinh thái — RPD tương đương Mazii |
| Migii JLPT (eUp) | 495,877 | $525,922 | $1.06 | Cùng hệ sinh thái nhưng RPD cao hơn 4x |
| Todaii (eUp) | 787,049 | $443,588 | $0.56 | Cùng hệ sinh thái — RPD 2x Mazii |
| **MOJi Dict** | 350,901 | $652,832 | **$1.86** | Highest RPD — đối thủ trực tiếp |
| **Mazii (eUp)** | **995,265** | **$250,156** | **$0.25** | LOWEST RPD trong group |
| renshuu | 416,149 | $474,007 | $1.14 | Subscription-first |

> **Cảnh báo nội bộ:** Mazii có RPD thấp nhất ($0.25) trong tất cả đối thủ. Bunpo ($1.77) và MOJi Dict ($1.86) monetize gấp 7x. Migii JLPT cùng hệ sinh thái eUp cũng đạt $1.06 — gấp 4x Mazii.
>
> **So What:** Vấn đề Mazii KHÔNG phải acquisition (DL volume cao nhất nhóm). Vấn đề là **monetization conversion + ARPPU**. Đòn bẩy: pricing review, paywall optimization, premium tier mới, bundle.

---

## 3. Volume từ khóa & Traffic Mazii

### 3.1 Vietnam (560 từ khóa, ~91,200/tháng tổng volume liên quan)

| Nhóm từ khóa | Volume/tháng | % Tổng |
|---|---|---|
| "mazii" + branded (mazii, mazii net, mazii dict, tu dien mazii) | ~66,020 | **72.4%** |
| Generic "từ điển tiếng nhật" | ~3,620 | 4.0% |
| Từ vựng, ngữ pháp, JLPT | ~5,580 | 6.1% |
| Khác | ~16,000 | 17.5% |

> **Mazii branded traffic / Tổng traffic = 72.4% > 60% → DOMINANT.**

### 3.2 Indonesia (1,505 từ khóa, ~82,030/tháng tổng volume liên quan)

| Nhóm từ khóa | Volume/tháng | % Tổng |
|---|---|---|
| Từ điển tiếng Nhật (kamus bahasa jepang, kamus jepang...) | ~36,720 | 44.8% |
| Từ vựng tiếng Nhật (kosakata bahasa jepang...) | ~41,430 | **50.5%** |
| Mazii branded (mazii, mazii apk, mazii chrome...) | ~3,640 | **4.4%** |
| Khác (translate jepang...) | ~240 | 0.3% |

> **Brand Share thực tế:** Tổng kw từ điển + từ vựng tiếng Nhật ~78,150/tháng vs Mazii branded chỉ 3,640/tháng → Brand Share = **4.4%**. Volume search lớn nhưng không gắn với brand.

### 3.3 Taiwan (1,419 từ khóa, ~134,310/tháng tổng volume liên quan)

| Nhóm từ khóa | Volume/tháng | % Tổng |
|---|---|---|
| 日文/日語 generic (học phí, kiểm định, 50 âm) | ~57,800 | 43.0% |
| Mazii branded | ~1,300 | **1.0%** |
| Từ điển tiếng Nhật (日文字典) | ~1,000 | 0.7% |
| Khác | ~74,210 | 55.3% |

> **Mazii branded / Tổng = 1.0% — gần như không tồn tại.**

### 3.4 Tổng hợp Brand Dominance

| Thị trường | Mazii Brand Volume | Tổng Volume | Brand Share | Đánh giá |
|---|---|---|---|---|
| Vietnam | 66,020 | 91,200 | **72.4%** | 🟢 DOMINANT (>60%) |
| Taiwan | 1,300 | 134,310 | 1.0% | 🔴 Rất yếu |
| Indonesia | 3,640 | ~3,648,780 (tổng kw search) | 0.1% | 🔴 Không tồn tại |
| Japan | N/A | ~200K+ ước tính | ~5-10% | 🟡 Yếu |
| US | N/A | ~500K+ ước tính | <1% | 🔴 Không tồn tại |

> **Kết luận quan trọng:** Chỉ có Vietnam đạt brand dominance >60%. Tất cả thị trường khác Mazii vẫn là "một từ điển trong nhiều" — chưa phải brand category. Implication: chiến lược truyền thông + ASO 4 thị trường ngoài VN cần focus brand awareness, KHÔNG phải feature differentiation.

---

## 4. Benchmark chỉ số ứng dụng (VN làm gốc)

### 4.1 Time on Screen (Avg Engagement Time)

| Screen | iOS (giây) | Android (giây) |
|---|---|---|
| Search (tra từ) | 1,492s (~25 phút) | 1,656s (~28 phút) |
| JLPT Test | 1,618s (~27 phút) | 1,169s (~19 phút) |
| Flashcard | 1,514s (~25 phút) | 1,026s (~17 phút) |
| Quick Search | — | 1,272s (~21 phút) |

> **Toàn app:** Avg session ~6.27 phút/ngày, 1.87 sessions/ngày. Search và JLPT Test là 2 màn engage cao nhất.

### 4.2 Retention D1, D7, D30 (VN = gốc, so sánh % chênh)

| Thị trường | Platform | D1 | vs VN | D7 | vs VN | D30 | vs VN |
|---|---|---|---|---|---|---|---|
| **VN** | iOS | 25.0% | Gốc | 13.6% | Gốc | 10.5% | Gốc |
| **VN** | Android | 21.3% | Gốc | 10.3% | Gốc | 8.8% | Gốc |
| Japan | iOS | 29.2% | +16.5% | 19.7% | +44.6% | **15.7%** | **+49.8%** |
| Japan | Android | 20.6% | -3.5% | 12.4% | +20.7% | 11.9% | +34.5% |
| Taiwan | iOS | 16.4% | -34.5% | 7.9% | -41.8% | 5.2% | -50.8% |
| Taiwan | Android | 14.1% | -33.6% | 6.2% | -40.1% | 4.8% | -45.1% |
| Indonesia | iOS | 25.0% | -0.2% | 10.7% | -21.5% | 6.8% | -35.6% |
| Indonesia | Android | 16.8% | -21.4% | 4.9% | -52.5% | **2.3%** | **-74.5%** |

### 4.3 Heatmap Retention

```
                D1            D7            D30
JP iOS  :   ████████▓▓    ████████▓▓    ████████▓     29.2% | 19.7% | 15.7%   ★ BEST D7-D30
US iOS  :   ████████      ████████▓▓▓   ████████▓▓▓   24.0% | 21.6% | 28.8%   ★ BEST D30 absolute
VN iOS  :   ████████      ██████▓       █████▓        25.0% | 13.6% | 10.5%   ← GỐC
VN Adr  :   ███████       █████         ████▓         21.3% | 10.3% |  8.8%   ← GỐC
ID iOS  :   ████████      █████         ███▓          25.0% | 10.7% |  6.8%
JP Adr  :   ███████       ██████        █████▓        20.6% | 12.4% | 11.9%
TW iOS  :   ██████▓       ████          ██▓           16.4% |  7.9% |  5.2%
ID Adr  :   ██████        ██▓           █             16.8% |  4.9% |  2.3%   ⚠ WORST
TW Adr  :   █████▓        ███           ██▓           14.1% |  6.2% |  4.8%
US Adr  :   █████▓        ████          ████          14.1% |  8.1% |  7.9%
```

### 4.4 Phát hiện retention quan trọng

1. **Japan iOS có retention tốt nhất** ở D1 + D7 + D30 → Product-Market Fit JP iOS mạnh, đây là asset cần defend.
2. **US iOS D30 = 28.8%** — cao nhất tuyệt đối. User US ít nhưng "sticky" cao. Volume <2K user khó scale insight này, nhưng chỉ ra có 1 segment Western đang fit.
3. **Indonesia Android D30 = 2.3%** — gần như mất hết user sau 30 ngày. Đây là tín hiệu structural product issue (không phải UA issue).
4. **Taiwan retention thấp hơn VN 35-50%** ở mọi metric, mọi platform — product fit yếu, không phải fluctuation.
5. **VN baseline retention** đứng giữa pack — không xuất sắc cũng không tệ. Vì là "gốc" so sánh, VN performance là benchmark "đủ tốt".

---

## 5. Chỉ số marketing

### 5.1 CAC theo thị trường (2025)

| Thị trường | CPI Ads (VND) | CPI Total (VND) | CAC (VND) | ME/RE | LTV/CAC |
|---|---|---|---|---|---|
| VN | 2,297 | 1,950 | 74,046 | 17.0% | **5.88** |
| Japan | 7,748 | 4,003 | 97,399 | 11.2% | **8.94** |
| Taiwan | 10,466 | 6,233 | 250,881 | **46.4%** | 2.16 |
| Indonesia | 768 | 551 | 85,775 | 27.9% | 3.58 |
| US | 12,848 | 5,965 | 406,580 | **54.0%** | **1.85** |

**Quan sát:**
- **JP có LTV/CAC cao nhất (8.94)** — nhưng đang giảm (xem 5.2). VN đứng thứ 2 (5.88).
- **TW + US đỏ:** ME/RE >45%, LTV/CAC <2.5 → đang lỗ nếu tính full attribution.
- **ID:** CPI rất rẻ (768 VND) nhưng LTV/CAC chỉ 3.58 do CR + ARPPU thấp.

### 5.2 Xu hướng CAC / ROAS — Japan (thị trường chính)

| Giai đoạn | CPI Ads (VND) | ME/RE | ROAS ước tính |
|---|---|---|---|
| Q1/2024 | ~59,000 | 7.4% | ~13.5x |
| Q4/2024 | ~58,000 | 8.9% | ~11.2x |
| Q1/2025 | ~44,000 | 12.2% | ~8.2x |
| Q4/2025 | ~136,000 | 12.1% | ~8.3x |
| Q1/2026 | ~127,000-155,000 | 12.5-15.7% | ~6.4-8.0x |

> **Cảnh báo:** CPI Ads tại Japan tăng gấp **2.6x** từ Q1/2024 đến Q1/2026 (59K → 155K VND). ROAS giảm từ 13.5x xuống ~7x (-48%). Đây là tín hiệu market saturation + competition cao.
>
> **So What:** Không thể tiếp tục growth-by-spend ở JP. Phải fix retention + ARPPU + diversify channel (test ASA, content, organic).

### 5.3 Tỷ lệ Organic User (2025)

| Thị trường | User Organic | User Ads | % Organic |
|---|---|---|---|
| Vietnam | 237,224 | 105,717 | **69.2%** |
| Japan | 220,904 | 158,121 | 58.3% |
| US | 25,806 | 20,131 | 56.2% |
| Indonesia | 267,908 | 309,542 | 46.4% |
| Taiwan | 70,827 | 83,615 | 45.9% |

> VN có % organic cao nhất (69.2%) → tận dụng được brand traffic, giảm dependency UA spend. ID + TW nửa-nửa, ads-driven.

### 5.4 CR (Conversion Rate) 2025

| Thị trường | CR Total | CR New User | ARPPU (VND) |
|---|---|---|---|
| Japan | **4.11%** | **8.15%** | 438,287 |
| VN | 2.63% | 4.95% | 371,539 |
| Taiwan | 2.48% | 3.76% | 475,050 |
| US | 1.47% | 2.29% | **684,702** |
| Indonesia | **0.64%** | **0.94%** | 249,006 |

**Insight:**
- **JP CR cao nhất (4.11%, NU 8.15%)** — willingness to pay cao nhất. Có thể test tăng giá.
- **US ARPPU cao nhất (684K)** — segment hẹp nhưng giá trị cao. Khi acquire được, doanh thu/user lớn nhất.
- **ID CR thấp nhất (0.64%, NU 0.94%)** — price sensitivity cực cao + payment rào cản.

---

## 6. Tổng hợp & Giải pháp theo thị trường

### 6.1 Ma trận định vị + Quy tắc Dominance (1)+(2) > 60%

| Tiêu chí | VN | JP | TW | ID |
|---|---|---|---|---|
| DL Share | 59.8% | 42.4% | 28.8% | 25.5% |
| RE Share thị trường | 23.4% | 12.0% | 10.0% | 11.3% |
| Brand KW Share | **72.4%** | ~5-10% | 1.0% | 4.4% |
| Retention D30 (iOS) | 10.5% | **15.7%** | 5.2% | 6.8% |
| CR Total | 2.63% | **4.11%** | 2.48% | 0.64% |
| LTV/CAC | 5.88 | **8.94** | 2.16 | 3.58 |
| Organic % | **69.2%** | 58.3% | 45.9% | 46.4% |
| ME/RE | 17.0% | 11.2% | **46.4%** | 27.9% |

### 6.2 Tagline & định vị tổng

- **"Mazii: Học tiếng Nhật, JLPT"** → cho Việt Nam + nhóm Việt ở Nhật
- **"Mazii Japanese Dictionary JLPT"** → cho người nước ngoài tại Nhật, TW, Indonesia, US...

**Strategic principle xuyên suốt:**
- Phễu đầu lớn — volume tải cao nhưng brand recall yếu ở 4/5 thị trường (trừ VN) → cần đẩy mạnh truyền thông thương hiệu, focus hoạt động mang tính TƯƠNG TÁC (community, UGC, peer voice)
- Đẩy chỉ số sản phẩm so với đối thủ để bảo vệ active user health (retention + ARPPU)

### 6.3 Hành động per market

#### 🇻🇳 VIETNAM — "Dominant Dictionary → Learning Platform"

**Hành động chính:** Chuyển định vị từ "từ điển" sang "nền tảng học tiếng Nhật toàn diện".

- Brand traffic 72.4% → user đã biết Mazii → upsell giá trị cao hơn (luyện thi JLPT, luyện đọc, flashcard, sổ tay theo lộ trình)
- Tận dụng organic 69% → giảm ads spend, tăng content marketing (TikTok, YouTube long-form)
- Đẩy mạnh Bank transfer flow (đã chiếm 56% revenue) → fix luồng PreOrder drop, tối ưu paywall
- **Target CR:** 3.2% → 4.0% qua paywall optimization
- **Defend brand keyword "mazii"** — kill ASA Brand cannibalization, chuyển budget sang generic kw

#### 🇯🇵 JAPAN — "Defend & Monetize"

**Vấn đề:** CPI tăng 2.6x, ROAS giảm 48% trong 24 tháng. Q1/2026 revenue giảm 42% YoY (theo data BM).

**Hành động:**
- **Tối ưu retention** (D1 iOS 29% đã top — không nên skew sang acquire mới)
- **Tăng ARPPU** ($0.98 RPD vẫn thấp so với MOJi $1.86) — pricing review + premium tier mới
- **Xem xét tăng giá** — CR NU 8.15% cho thấy willingness to pay cao
- **Giảm dependency Admob** (49.7% RE) — chuyển sang subscription/IAP, fix kế toán cấu trúc thu
- **Đa dạng kênh UA:** Google Ads saturate → test Apple Search Ads (CRV 14-48%) + Meta Ads + organic content tiếng Nhật

#### 🇹🇼 TAIWAN — "Cut Losses or Fix Unit Economics"

**Vấn đề:** ME/RE = 46.4%, LTV/CAC = 2.16. Retention thấp hơn VN 35-50%. Brand awareness 1%.

**Hành động ngắn hạn:**
- Tối ưu ads + giảm budget xuống mức maintenance
- Stop scale UA tới khi unit economics phục hồi

**Hành động dài hạn:**
- Localize sâu hơn (UI/content tiếng Trung phồn thể, không chỉ tiếng Trung giản thể)
- Fix retention trước khi scale lại (pinpoint drop từ D1→D7→D30)
- Brand awareness 1% → cần content marketing có hệ thống bằng tiếng Trung phồn thể

#### 🇮🇩 INDONESIA — "Fix Product Before Scaling"

**Vấn đề:** RPD = $0.07 (thấp nhất), CR = 0.64%, Android D30 = 2.3% (gần zero), Brand 0.1%.

**Hành động:**
- **Fix Android retention** (D30 2.3% = product có vấn đề structural — UI hard-to-use? bug? notification bị tắt?)
- **Tăng CR** từ 0.64% → 1.5% qua pricing localization (price tiers IDR thấp hơn, payment local channels OVO/GoPay/DANA)
- **Brand awareness 0.1%** → leverage IG Indo (đã 71K followers — biggest organic asset)
- **CPI rất rẻ (768 VND)** → khi fix product, scale sẽ hiệu quả
- **Fix payment trust** — tài khoản chuyển khoản phải là company account, không cá nhân VN
- **Localize tiếng Indonesia** — competitor app đa số không hỗ trợ → đây là moat tiềm năng

#### 🇺🇸 US — "Pause & Prepare"

**Vấn đề:** ME/RE = 54%, LTV/CAC = 1.85 (lỗ), DL share = 4.6%, brand <1%.

**Tín hiệu tích cực:** US iOS D30 = 28.8% (top tuyệt đối) + ARPPU = 684K VND (cao nhất) → user ít nhưng rất chất lượng.

**Đối thủ mạnh tại US:** renshuu (31% share), Teuida (35%), Bunpo (13%) vs Mazii (0%).

**Hành động:**
- **Tạm dừng paid ads US** (đang đốt tiền với ME/RE 54%)
- **Focus organic + trust building:** App Store reviews, social proof, ASO English
- **Quay lại scale khi:** có localized content cho Western audience + UX matched expectation US user (Mazii hiện optimize cho VN/JP user — UI có thể lạ với Western)
- **Câu hỏi mở:** Phương án scale như thế nào để giữ Performance D30 28.8%? Đây là risk — scale có thể dilute quality.

---

## 7. Câu hỏi mở cho Leader MKT

1. **JP single market dependency 61.1%** — có chấp nhận rủi ro này hay diversify? Nếu diversify, market nào ưu tiên (VN dominant, ID volume, US sticky)?
2. **Mazii RPD $0.25 vs Migii $1.06 (cùng eUp)** — gap 4x là về pricing/packaging hay về user segment? Migii làm gì khác về monetization mà Mazii có thể học?
3. **TW: Cut hay Fix?** Nếu cut, save bao nhiêu budget? Nếu fix, đầu tư localization sâu cần roadmap mấy quý?
4. **ID Android D30 = 2.3%** — root cause là product hay platform (ROM cũ + thiết bị low-end)? Cần product team deep dive.
5. **US D30 28.8% nhưng vol <2K user/tháng** — segment hẹp này là ai? Có scalable không hay là niche cứng?

---

*Báo cáo này tổng hợp data nội bộ Mazii (Sensor Tower, BM, Keyword Planner, Retention) + benchmark đối thủ. Đề xuất action cần được dept leaders (UA, Product, Performance) review trước khi triển khai.*
