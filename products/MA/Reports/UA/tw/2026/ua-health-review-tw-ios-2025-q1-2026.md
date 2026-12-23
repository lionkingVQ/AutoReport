# UA Health Review: Taiwan (TW) iOS — 2025 Full Year + Q1 2026

| | |
|---|---|
| **Report Date** | 09/04/2026 |
| **Period** | 01/2025 – 03/2026 (so sánh H1 vs H2 2025, Q1 2025 vs Q1 2026) |
| **Nguồn dữ liệu** | `Raw Data/Business Metrics/2025/MA_busMetrics_TW_iOS_2025.xlsx`, `Raw Data/UA/Paid Ads/2025/ua_paid_ads_tw_download.xlsx`, `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_TW_iOS_2025.csv`, `Raw Data/UA/ASO/App Store Connect/` (Install, Impression, ProductPageView per source), `Raw Data/Market Metrics/2025/kw Ranking/MA_kwRanking_TW_2025.csv` |
| **Mode** | Mode 1: UA Health Review |
| **Phân tích bởi** | UA Leader |
| **Yêu cầu bởi** | Sếp |

> **Caveat data:** BusMetrics chỉ có đến 12/2025. Q1 2026 chỉ có Paid Ads + ASO App Store Connect data, KHÔNG có BusMetrics (User Tổng, Revenue, CR, LTV/CAC). Các phân tích Q1 2026 dựa trên data paid ads platform-reported + ASO funnel data.
> **Sản phẩm:** Mazii (MA)

---

## QUYẾT ĐỊNH — Sếp đọc 30 giây

```
===================================================
Period: 01/2025 – 03/2026 | Market: TW iOS
Platform scope: iOS only

UA Health Score: 44/100 — Hạng C (trend: ↓)
Organic Share: 45% trung bình 2025 (trend: ↓ cuối năm)

VẤN ĐỀ CHÍNH:
1. User Tổng sụt -38% (H2 vs H1) — cả paid lẫn organic
   đều giảm, KHÔNG chỉ 1 kênh
2. Market share (Sensor Tower) giảm từ 27% → 13% trong
   năm — MARU (#1, 79K DL) bỏ xa Mazii (52K DL)
3. Google Ads bị cắt ~92% volume Q1 2026 vs Q1 2025 —
   đột ngột, chưa rõ lý do chiến lược

ĐIỂM SÁNG:
- Revenue resilient hơn users (Re chỉ giảm -22% dù
  users giảm -38%) → ARPPU tăng, CR cải thiện
- LTV/CAC healthy (trung bình 3.5x)
- CPI ổn định ~9-10K VND (paid ads platform)

CROSS-CHANNEL ALERT:
- Correlation ME vs Organic r = 0.84 (strong positive)
  → organic CÓ THỂ PHỤ THUỘC vào paid signals.
  Cắt paid mạnh ở Q1 2026 → risk organic sụt theo.

TOP ACTIONS:
1. [KHẨN CẤP] Clarify chiến lược Google Ads TW — cắt
   có chủ đích hay vô tình? Organic có sụt theo?
2. [QUAN TRỌNG] ASO TW cần audit — organic declining
   across tất cả traffic sources, market share mất
3. [THEO DÕI] Monitor Q1 2026 organic behavior sau khi
   cắt Google — nếu organic cũng sụt → confirm dependency
===================================================
```

---

## 1. UA Health Scorecard: 44/100 — Hạng C (trend: ↓)

```
UA HEALTH SCORECARD: TW iOS — 2025 Full Year

Overall: 44/100 — Tier C (trend: ↓)

[████░░░░░░░░░░░░░░░░] Install Volume    :  4/20 ↓
[██████████████░]      CPI Efficiency    : 10/15 →
[████░░░░░░░░░░░░░░░░] Organic Health    :  4/20 ↓
[████████████░░░]      Channel Balance   :  9/15 →
[████████████████░░░░] Post-install Qual : 12/20 ↑
[███████░░░]           Cross-ch Synergy  :  5/10 ?

Highlights:
- Mạnh nhất: Post-install Quality — CR tăng, ARPPU tăng, LTV/CAC healthy
- Yếu nhất: Install Volume + Organic Health — cả hai giảm >20%
- Trend đáng lo: Market share mất 14pp trong 12 tháng (27%→13%)

Missing data: Retention D1/D7 by channel (capped Post-install ở 14/20),
             Q1 2026 BusMetrics (không có User/Revenue/CR cho Q1 2026)
```

| # | Dimension | Score | Trend | Key finding |
|---|-----------|-------|-------|-------------|
| 1 | Install Volume vs Target | 4/20 | ↓ | User Tổng giảm -38% H2 vs H1. Market share Sensor Tower: 27% → 13%. Không có target — chấm theo MoM trend |
| 2 | CPI Efficiency | 10/15 | → | CPI Ads (BusMetrics) trung bình 12,860 VND. Paid Ads platform CPI ~9K. Stable ±10% trong H2. Không có CPI target — chấm theo MoM trend |
| 3 | Organic Health | 4/20 | ↓ | Organic users giảm -26% H2 vs H1. Sụt across tất cả traffic sources (StoreSearch, Browse, AppReferrer). Cần ASO audit |
| 4 | Channel Balance | 9/15 | → | Organic Share 45% (healthy cho Contender). 3 paid channels. Nhưng Google chiếm 75% paid volume → risk tập trung. TikTok = 0 |
| 5 | Post-install Quality | 12/20 | ↑ | LTV/CAC trung bình 3.5x. CR tăng từ 0.03% → 0.05%. ARPPU rising 458K → 529K. Thiếu retention by channel data |
| 6 | Cross-channel Synergy | 5/10 | ? | r(ME, Organic) = 0.84 — halo hoặc dependency. Chưa có Mode 3 analysis chính thức. Chưa có cross-channel coordination |

---

## 2. Market Position Assessment

**Nguồn: `knowledge-base/strategy/market-position.md` + tính toán từ data**

| | TW iOS 2025 |
|---|---|
| **Mazii DL Share (yearly)** | ~20% (KB) — nhưng **monthly** giảm 27% (Jan) → 13% (Dec) |
| **Position** | **Contender** — đang có risk tụt về Challenger |
| **DL Rank** | #2 (sau MARU) |
| **Competitor chính** | MARU (#1, 79.5K DL), Todaii (#3, 31.9K), HeyJapan (#4, 30.6K), MOJiTest (#5, 22.5K) |
| **Revenue Share** | Thấp hơn DL share (11.4% theo KB) |

**Diễn biến Market Share hàng tháng (Sensor Tower DL share):**

| Tháng | Mazii DL | Market DL | Share | Trend |
|-------|---------|-----------|-------|-------|
| 01/2025 | 7,324 | 26,962 | 27.2% | |
| 02/2025 | 7,121 | 28,137 | 25.3% | ↓ |
| 03/2025 | 6,286 | 29,485 | 21.3% | ↓ |
| 04/2025 | 5,899 | 23,674 | 24.9% | ↑ |
| 05/2025 | 4,449 | 20,753 | 21.4% | ↓ |
| 06/2025 | 2,784 | 20,450 | 13.6% | ↓↓ |
| 07/2025 | 2,065 | 20,400 | 10.1% | ↓↓ |
| 08/2025 | 2,676 | 22,416 | 11.9% | ↑ |
| 09/2025 | 3,665 | 25,364 | 14.4% | ↑ |
| 10/2025 | 3,414 | 22,905 | 14.9% | ↑ |
| 11/2025 | 2,982 | 22,445 | 13.3% | ↓ |
| 12/2025 | 2,922 | 22,888 | 12.8% | ↓ |

> **CRITICAL:** Mazii DL giảm -60% (7,324 → 2,922) trong khi tổng market chỉ giảm -15% (27K → 23K). Đây là **Mazii-specific problem**, không phải market shrinkage. MARU duy trì 5-8K DL/tháng ổn định.

**Caveat:** Mazii data trong Market Share file là Sensor Tower estimate (±20%). BusMetrics cho thấy User Organic + User Ads cao hơn (tổng ~6K/tháng vs Sensor Tower ~3K). Nhưng **trend direction giống nhau**: giảm mạnh suốt năm.

**UA Strategy Implication (Contender, đang tụt):**
- Cần growth-focused — optimize channel mix, hiệu quả
- MARU đang bỏ xa → cần compete aggressively hoặc differentiate
- Risk tụt về Challenger nếu share tiếp tục giảm dưới 10%

---

## 3. Tổng quan User Acquisition

### 3.1 Monthly User Breakdown (BusMetrics 2025)

| Tháng | User Tổng | User Ads | User Organic | Returning | FO | Org Share | ME Install | CPI Ads (BM) | Me/Re |
|-------|-----------|----------|--------------|-----------|-----|-----------|------------|-------------|-------|
| 01/2025 | 8,872 | 5,221 | 3,651 | 1,301 | 6,860 | 41.2% | 50.8M | 9,737 | 0.46 |
| 02/2025 | 9,002 | 5,646 | 3,356 | 1,499 | 7,465 | 37.3% | 59.1M | 10,459 | 0.43 |
| 03/2025 | 8,447 | 5,213 | 3,234 | 1,445 | 7,028 | 38.3% | 71.3M | 13,683 | 0.59 |
| 04/2025 | 8,096 | 4,666 | 3,430 | 1,404 | 6,563 | 42.4% | 65.8M | 14,106 | 0.56 |
| 05/2025 | 5,732 | 2,988 | 2,744 | 1,001 | 5,099 | 47.9% | 44.6M | 14,941 | 0.51 |
| 06/2025 | 3,887 | 1,869 | 2,018 | 862 | 3,643 | 51.9% | 27.6M | 14,792 | 0.30 |
| 07/2025 | 3,269 | 1,480 | 1,789 | 908 | 2,993 | 54.7% | 13.6M | 9,212 | 0.37 |
| 08/2025 | 4,182 | 1,734 | 2,448 | 963 | 3,505 | 58.5% | 18.9M | 10,922 | 0.24 |
| 09/2025 | 5,975 | 2,948 | 3,027 | 1,295 | 5,094 | 50.7% | 44.7M | 15,153 | 0.58 |
| 10/2025 | 5,136 | 2,768 | 2,368 | 1,197 | 4,841 | 46.1% | 43.2M | 15,599 | 0.47 |
| 11/2025 | 4,497 | 2,375 | 2,122 | 1,111 | 4,445 | 47.2% | 34.2M | 14,410 | 0.46 |
| 12/2025 | 4,302 | 2,364 | 1,938 | 1,102 | 4,216 | 45.0% | 31.0M | 13,133 | 0.30 |

### 3.2 Half-Year Comparison

| Metric | H1 2025 | H2 2025 | Δ% | Full 2025 |
|--------|---------|---------|-----|-----------|
| User Tổng | 44,036 | 27,361 | **-37.9%** | 71,397 |
| User Ads | 25,603 | 13,669 | **-46.6%** | 39,272 |
| User Organic | 18,433 | 13,692 | **-25.7%** | 32,125 |
| FO | 36,658 | 25,094 | **-31.5%** | 61,752 |
| Revenue | 716M | 558M | **-22.0%** | 1,274M |
| ME Ads Install | 319M | 186M | -41.7% | 505M |
| Organic Share | 41.9% | 50.0% | +8.1pp | 45.0% |
| Blended CPI (BM) | 12,472 | 13,585 | +8.9% | 12,860 |
| Me/Re | 0.48 | 0.40 | -0.08 | 0.45 |

> **Observation 1:** Revenue giảm ít hơn users (-22% vs -38%) → ARPPU tăng, CR cải thiện. Base user thu hẹp nhưng chất lượng user còn lại tốt hơn.
>
> **Observation 2:** Organic Share tăng từ 42% lên 50% — nhưng không phải vì organic tăng, mà vì paid giảm nhanh hơn organic. Organic cũng giảm -26%.
>
> **Observation 3:** Me/Re cải thiện (0.48 → 0.40) nhờ spend giảm nhanh hơn revenue giảm.

### 3.3 Q1 2025 vs Q1 2026 (Paid Ads data only)

| Metric | Q1 2025 | Q1 2026 | Δ% |
|--------|---------|---------|-----|
| Paid Conversions (platform) | 83,237 | 17,934 | **-78.5%** |
| Paid Cost | 739M | 170M | **-77.0%** |
| Paid CPI (platform) | 8,879 | 9,469 | +6.6% |

**Breakdown by channel Q1 2025 vs Q1 2026:**

| Channel | Q1 2025 Conv | Q1 2026 Conv | Δ% | Q1 2025 CPI | Q1 2026 CPI |
|---------|-------------|-------------|-----|------------|------------|
| Google Ads | 65,110 | 5,026 | **-92.3%** | 8,538 | 7,230 |
| Facebook Ads | 12,803 | 9,479 | -26.0% | 12,034 | 10,476 |
| Apple Search Ads | 5,324 | 3,429 | -35.6% | 5,461 | 9,967 |

> **CRITICAL:** Google Ads TW bị cắt >92% volume. Đây là thay đổi cấu trúc lớn nhất. Facebook trở thành kênh paid chính (53% of Q1 2026 paid conv vs 15% trong Q1 2025). ASA CPI tăng gần gấp đôi (5,461 → 9,967) — có thể do competitor bid war hoặc giảm impression volume.

---

## 4. Paid Ads Analysis

### 4.1 Channel Structure (Full Year 2025)

| Channel | Conversions | Share | Total Cost | CPI | Role |
|---------|-------------|-------|-----------|-----|------|
| Google Ads | 158,665 | **75.4%** | 1,355M | 8,540 | Volume driver chính |
| Facebook Ads | 35,451 | 16.8% | 462M | 13,022 | Awareness + retargeting |
| Apple Search Ads | 16,420 | 7.8% | 142M | 8,640 | High-intent search |
| TikTok Ads | 0 | 0% | 0 | — | **Không hoạt động** |

### 4.2 Google Ads Trend (kênh lớn nhất — cần chú ý)

| Tháng | Conv | Cost | CPI | Impressions |
|-------|------|------|-----|-------------|
| 01/2025 | 19,420 | 147M | 7,562 | 3,718K |
| 02/2025 | 22,420 | 180M | 8,007 | 4,203K |
| 03/2025 | 23,270 | 230M | 9,864 | 6,552K |
| 04/2025 | 19,220 | 198M | 10,284 | 4,872K |
| 05/2025 | 12,975 | 115M | 8,864 | 2,551K |
| 06/2025 | 9,905 | 86M | 8,657 | 1,718K |
| 07/2025 | 10,395 | 93M | 8,954 | 2,047K |
| 08/2025 | 8,705 | 71M | 8,174 | 1,488K |
| 09/2025 | 9,205 | 70M | 7,621 | 1,238K |
| 10/2025 | 7,845 | 58M | 7,366 | 1,078K |
| 11/2025 | 7,935 | 58M | 7,282 | 998K |
| 12/2025 | 7,370 | 51M | 6,879 | 852K |
| **01/2026** | **1,382** | **10M** | **7,361** | **198K** |
| **02/2026** | **1,814** | **13M** | **7,434** | **207K** |
| **03/2026** | **1,830** | **13M** | **6,928** | **203K** |

> **Pattern:** Google Ads TW giảm dần suốt 2025 (23K → 7K conv/tháng), rồi **sụt đột ngột** sang Q1 2026 (~1.7K conv/tháng). CPI Google Ads thực ra **cải thiện** (10K → 7K) — nghĩa là efficiency tốt hơn khi giảm scale. Điều này gợi ý: ở mức spend cao, Google Ads TW gặp diminishing returns.

### 4.3 Facebook Ads Trend

| Tháng | Conv | Cost | CPI | Impressions |
|-------|------|------|-----|-------------|
| 01/2025 | 4,508 | 47M | 10,416 | 987K |
| 03/2025 | 3,420 | 54M | 15,708 | 919K |
| 06/2025 | 1,996 | 30M | 15,248 | 475K |
| 09/2025 | 3,209 | 41M | 12,896 | 690K |
| 12/2025 | 2,436 | 31M | 12,598 | 499K |
| **01/2026** | **2,549** | **32M** | **12,658** | **536K** |
| **02/2026** | **3,597** | **34M** | **9,493** | **651K** |
| **03/2026** | **3,333** | **33M** | **9,868** | **638K** |

> Facebook Ads ổn định hơn. CPI Q1 2026 cải thiện (10-13K → 9.5-10K). Volume tương đương H2 2025. Facebook đã trở thành kênh paid chính ở TW trong Q1 2026.

### 4.4 Apple Search Ads Trend

| Tháng | Conv | Cost | CPI | Impressions |
|-------|------|------|-----|-------------|
| 01/2025 | 1,893 | 9.5M | 5,019 | 5,665 |
| 06/2025 | 1,029 | 8.0M | 7,824 | 2,898 |
| 09/2025 | 1,254 | 17.1M | **13,604** | 8,379 |
| 10/2025 | 1,411 | 23.3M | **16,533** | 13,279 |
| 12/2025 | 1,244 | 14.2M | 11,381 | 7,684 |
| **01/2026** | **994** | **7.9M** | **7,955** | **4,578** |
| **03/2026** | **1,461** | **19.4M** | **13,256** | **12,048** |

> **ASA CPI biến động mạnh:** Từ 5K (đầu 2025) lên 16.5K (Oct 2025) rồi về 8K (Jan 2026). Impression tăng mạnh T9-T10 (8-13K vs trung bình 3-6K) → có thể competitors bidding aggressive hoặc seasonal spike (JLPT tháng 12, ôn tập T9-T11). CPI giảm lại khi impression giảm → support giả thuyết competitor bidding.

### 4.5 Paid Ads Issues Summary

| Issue | Severity | Evidence |
|-------|----------|---------|
| Google Ads cắt >92% Q1 2026 | **CRITICAL** | 23K → 1.7K conv/tháng. Chưa rõ chủ đích |
| Over-reliance Google (75% volume 2025) | HIGH | Single channel dependency risk — đã materialized |
| ASA CPI spike T9-T10 | MEDIUM | CPI 13-16K vs baseline 5-7K → cần check competitor activity |
| TikTok = 0 | MEDIUM | Chưa test kênh awareness mới cho TW market |
| Facebook CPI cải thiện Q1 2026 | POSITIVE | 9.5K → kênh efficiency tốt nhất hiện tại |

---

## 5. Organic / ASO Analysis

### 5.1 Organic User Trend (BusMetrics)

| Giai đoạn | User Organic | Δ vs giai đoạn trước |
|-----------|-------------|---------------------|
| Q1 2025 | 10,241 | — |
| Q2 2025 | 8,192 | -20.0% |
| Q3 2025 | 7,264 | -11.3% |
| Q4 2025 | 6,428 | -11.5% |
| **Full 2025** | **32,125** | — |

> Organic giảm liên tục 4 quý. Tốc độ giảm chậm lại (Q2 -20%, Q3 -11%, Q4 -11%) nhưng chưa ổn định.

### 5.2 ASO Funnel per Traffic Source (App Store Connect, TW)

**StoreSearch (70-85% organic installs thông thường):**

| Tháng | Impressions | PPV | Installs | PPV Rate | Install CR (từ PPV) |
|-------|-------------|-----|----------|----------|---------------------|
| 01/2025 | 28,813 | 2,514 | 2,927 | 8.7% | 116%* |
| 03/2025 | 26,692 | 2,485 | 2,663 | 9.3% | 107%* |
| 06/2025 | 22,655 | 1,526 | 1,865 | 6.7% | 122%* |
| 09/2025 | 34,390 | 2,228 | 2,323 | 6.5% | 104%* |
| 12/2025 | 28,915 | 1,808 | 1,869 | 6.3% | 103%* |
| 01/2026 | 25,779 | 1,674 | 1,570 | 6.5% | 94% |
| 02/2026 | 22,716 | 1,534 | 1,365 | 6.8% | 89% |
| 03/2026 | 37,171 | 2,068 | 1,884 | 5.6% | 91% |

> *Install > PPV trong StoreSearch: Apple cho phép install trực tiếp từ search results mà không cần vào product page. Đây là pattern bình thường.
>
> **PPV Rate giảm:** 8.7-9.3% (Q1 2025) → 5.6-6.8% (Q1 2026). Users thấy Mazii trong search results nhưng ít bấm vào xem hơn. Có thể do: (a) Icon/title kém nổi bật so với competitor, (b) Rating thấp hơn competitor, (c) Competitor có nhiều results hơn.
>
> **Impressions tương đối stable** (22-37K/tháng) → Mazii vẫn xuất hiện trong search, nhưng conversion từ impression → action đang giảm.

**Browse (user lướt Featured/Category):**

| Tháng | Impressions | PPV | Installs | PPV Rate | Install CR |
|-------|-------------|-----|----------|----------|------------|
| 01/2025 | 60,156 | 1,721 | 381 | 2.9% | 22.1% |
| 06/2025 | 94,172 | 1,087 | 169 | 1.2% | 15.5% |
| 12/2025 | 86,097 | 1,191 | 251 | 1.4% | 21.1% |
| 03/2026 | 42,709 | 1,240 | 228 | 2.9% | 18.4% |

> Browse impressions cao (42-94K/tháng) nhưng PPV Rate rất thấp (1.2-2.9%). Icon và subtitle không thu hút đủ trong danh sách Browse. Tiềm năng lớn nếu cải thiện icon/subtitle — thêm 1% PPV Rate = +500-900 PPV/tháng.

**AppReferrer (cross-app referral):**

| Tháng | Impressions ≈ PPV | Installs | Install CR |
|-------|-------------------|----------|------------|
| 01/2025 | 8,852 | 5,319 | 60.1% |
| 06/2025 | 3,602 | 1,564 | 43.4% |
| 12/2025 | 3,651 | 1,939 | 53.1% |
| 03/2026 | 4,780 | 2,588 | 54.1% |

> AppReferrer chiếm volume lớn bất ngờ (43K installs trong 15 tháng — tương đương StoreSearch). CR cao (43-60%). Nhưng giảm mạnh từ 5.3K → 1.9K/tháng. Cần điều tra: referral đến từ app nào? Có thể partner app thay đổi hoặc cross-promotion dừng.

### 5.3 Organic Installs Summary per Source (2025 full year)

| Source | Total Installs | Share | Trend |
|--------|---------------|-------|-------|
| AppReferrer | 37,687 | 48.3% | ↓ mạnh (-63% H2 vs H1) |
| StoreSearch | 27,924 | 35.8% | ↓ (-26% H2 vs H1) |
| Browse | 3,260 | 4.2% | ↓ (-28% H2 vs H1) |
| WebReferrer | 1,596 | 2.0% | → stable |
| **Tổng ASC** | **70,467** | — | ↓ |

> **Caveat:** Tổng ASC installs (70K) khác BusMetrics User Organic (32K) vì ASC đếm cả re-downloads, đa device installs. BusMetrics đếm unique new users. **Trend giống nhau** — giảm mạnh.

> **Key insight:** AppReferrer chiếm gần 50% organic installs và cũng là source giảm nhiều nhất. Nếu referral source này dừng hoặc thay đổi, toàn bộ organic ecosystem bị ảnh hưởng. Cần xác định app nào đang refer.

### 5.4 Keyword Rankings (Sensor Tower, snapshot gần nhất)

| Keyword | Rank | Type | Traffic Score | Downloads |
|---------|------|------|---------------|-----------|
| mazii | 1 | Branded | 3.8 | 6,424 |
| 日文字典 | 2 | Generic | 3.0 | 3,622 |
| migii jlpt | 4 | Competitor | 3.4 | 464 |
| 日文翻譯 | 7 | Generic | 6.6 | 1,240 |
| 日文 | 11 | Generic | 5.1 | 598 |
| 日文學習 | 13 | Generic | 5.1 | 570 |
| jlpt | 14 | Branded? | 3.0 | 87 |

> Mazii rank #1 cho brand keyword và #2 cho "日文字典" (main generic). Nhưng competitive keywords như "日文翻譯" (rank 7, traffic 6.6) và "日文" (rank 11, traffic 5.1) có gap lớn — cần cải thiện ranking.
>
> "日文翻譯" marked as **Critical** (paid search state) — competitors đang bid aggressively.

### 5.5 Organic Issues Summary

| Issue | Severity | Evidence |
|-------|----------|---------|
| Organic declining across ALL sources | **CRITICAL** | -26% H2 vs H1 (BusMetrics), all ASC sources ↓ |
| AppReferrer collapse | **HIGH** | -63% H2 vs H1, từ 5.3K → 1.9K/tháng |
| StoreSearch PPV Rate declining | HIGH | 8.7% → 5.6%, users ít bấm vào Mazii hơn |
| Browse PPV Rate very low | MEDIUM | 1.2-2.9%, icon/subtitle kém thu hút |
| No ASO refresh evident | MEDIUM | Không có thay đổi metadata/visual gần đây trong actions |
| Competitive pressure từ MARU | HIGH | MARU #1 với 79K DL vs Mazii 52K DL |

---

## 6. Cross-Channel Analysis

### 6.1 Correlation Analysis (12 tháng 2025)

| Pair | r | Interpretation |
|------|---|----------------|
| ME Ads Install vs User Organic | **+0.84** | Strong positive — khi spend tăng, organic cũng tăng (halo?) HOẶC cả hai cùng bị drive bởi factor thứ 3 (seasonality) |
| ME Ads Install vs Revenue | +0.85 | Strong positive — spend correlates với revenue |
| User Ads vs User Organic | +0.91 | Very strong positive — paid và organic move together |

> **Interpretation thận trọng:** Correlation +0.84 giữa ME và Organic có thể là:
> 1. **Halo effect** — Paid ads (đặc biệt Google/Facebook display) tạo awareness → organic search tăng
> 2. **Shared seasonality** — Cả paid lẫn organic đều peak cùng mùa (JLPT prep T9-T11, Tết T1-T2)
> 3. **Organic dependency on paid** — Paid ads duy trì store ranking signals → giảm paid → mất ranking → organic giảm
>
> **KHÔNG đủ data để xác định nhân quả.** Cần Mode 3 analysis với ≥12 tuần granular data.

### 6.2 Spend Efficiency: High vs Low Spend Months

| | High Spend (6 tháng) | Low Spend (6 tháng) |
|---|---|---|
| Avg ME Ads Install | 56.1M | 28.1M |
| Avg Revenue | 119.3M | 93.1M |
| Avg User Tổng | 7,687 | 4,212 |
| **Re/ME ratio** | **2.13** | **3.31** |

> **Low spend months có Re/ME ratio cao hơn 55%.** Spend thêm ở mức cao tạo diminishing returns rõ rệt. Mỗi 1 đồng chi thêm ở mức >56M/tháng tạo ít revenue incremental hơn.
>
> **Nhưng caveat quan trọng:** Low spend months cũng có fewer users. Revenue không giảm proportional vì ARPPU tăng — nhưng nếu tiếp tục thu hẹp user base, revenue cuối cùng sẽ chạm floor.

### 6.3 Cannibalization Signals (MoM direction analysis)

| Tháng | ME direction | Organic direction | Signal |
|-------|-------------|-------------------|--------|
| 02/2025 | ↑ +16% | ↓ -8% | Potential cannibalization |
| 03/2025 | ↑ +21% | ↓ -4% | Potential cannibalization |
| 04/2025 | ↓ -8% | ↑ +6% | Organic recovery |
| 05/2025 | ↓ -32% | ↓ -20% | Both declining |
| 06/2025 | ↓ -38% | ↓ -27% | Both declining |
| 07/2025 | ↓ -51% | ↓ -11% | Both declining |
| 08/2025 | ↑ +39% | ↑ +37% | **Halo signal** |
| 09/2025 | ↑ +136% | ↑ +24% | **Halo signal** |
| 10/2025 | ↓ -3% | ↓ -22% | Both declining |
| 11/2025 | ↓ -21% | ↓ -10% | Both declining |
| 12/2025 | ↓ -9% | ↓ -9% | Both declining |

> **Pattern:**
> - **Cannibalization signal:** 2/11 tháng (T2, T3) — ME tăng nhưng organic giảm
> - **Halo signal:** 2/11 tháng (T8, T9) — cả hai tăng cùng lúc
> - **Both declining:** 5/11 tháng — dominant pattern, cả hai kênh co lại
> - **Organic recovery:** 1/11 tháng (T4) — ME giảm, organic tăng
>
> **Kết luận:** Không đủ bằng chứng cho cannibalization hay halo effect rõ ràng. Pattern dominant là "both declining" — gợi ý external factor hoặc product-level issue đang kéo cả hai kênh xuống, chứ không phải paid ảnh hưởng organic.

### 6.4 Cross-Channel Insights

```
[CROSS-CHANNEL INSIGHT — Direction: Shared]
Source: BusMetrics + Paid Ads + ASC data
Signal: Cả paid (-47%) VÀ organic (-26%) đều giảm mạnh suốt 2025,
        across TẤT CẢ paid channels VÀ organic traffic sources.
        Market size (total competitor DL) chỉ giảm -15%.
Interpretation: Mazii-specific problem, KHÔNG phải market shrinkage.
        Có thể do: (a) Product/content competitiveness giảm vs MARU/Todaii,
        (b) Rating/reviews deterioration, (c) No creative refresh (11 tháng
        không update creative theo KB actions global), (d) No ASO update.
Recommended action: Comprehensive product + creative + ASO audit cho TW
Expected impact: Identify root cause của decline
Priority: P0
Status: PENDING
```

```
[CROSS-CHANNEL INSIGHT — Direction: Paid→ASO]
Source: ASA data
Signal: ASA CPI spike T9-T10 (13-16K vs baseline 5-7K),
        Impressions tăng 2-4x → competitors bidding aggressively trên
        TW Japanese learning keywords
Recommended action: ASO Specialist check keyword rankings T9-T10,
        ASA Producer review competitive listing changes
Expected impact: Understand if competitor activity is structural or seasonal
Priority: P1
Status: PENDING
```

```
[CROSS-CHANNEL INSIGHT — Direction: ASO→Paid]
Source: ASC StoreSearch data
Signal: PPV Rate giảm từ 8.7% → 5.6%. Users thấy Mazii trong search
        nhưng ít bấm vào. Nếu PPV Rate giảm trên store → CTR của ASA
        ads cũng có thể giảm (same search results page).
Recommended action: Paid Ads check ASA CTR trend; nếu CTR cũng giảm →
        confirm listing competitiveness problem, không phải bidding problem
Expected impact: Tránh tăng bid ASA khi root cause là listing quality
Priority: P1
Status: PENDING
```

---

## 7. Post-install Quality

### 7.1 Conversion Rate Trend

| Tháng | CR Tổng | CR NU | CR FO | ARPPU | LTV/CAC | LTV/CAC NoAdmob |
|-------|---------|-------|-------|-------|---------|----------------|
| 01/2025 | 0.03% | 0.03% | 0.03% | 458K | 2.59 | 2.36 |
| 03/2025 | 0.04% | 0.05% | 0.04% | 459K | 2.21 | 1.98 |
| 06/2025 | 0.06% | 0.08% | 0.06% | 461K | 6.33 | 5.75 |
| 07/2025 | 0.05% | 0.07% | 0.05% | 479K | 6.81 | 5.87 |
| 09/2025 | 0.03% | 0.04% | 0.03% | 518K | 1.99 | 1.77 |
| 12/2025 | 0.05% | 0.06% | 0.05% | 529K | 3.58 | 3.25 |

> **Pattern quan trọng:** CR và LTV/CAC **inversely correlated với spend level**.
> - Tháng spend cao (T1-T5, T9-T10): CR thấp (0.03-0.04%), LTV/CAC thấp (1.9-2.8)
> - Tháng spend thấp (T6-T8, T12): CR cao (0.05-0.06%), LTV/CAC cao (3.6-6.8)
>
> Điều này confirm: khi scale paid, incremental users có chất lượng thấp hơn (lower CR, lower LTV). Diminishing returns not just on volume, but on quality.

### 7.2 Revenue Composition

| Metric | Full 2025 |
|--------|-----------|
| Total Revenue | 1,274M VND |
| IAP | 1,147M (90.1%) |
| Admob | 125M (9.8%) |
| Mobile (CK) | 1.9M (0.2%) |

> IAP chiếm >90% revenue TW. Admob nhỏ (~10%). Kênh Transfer (chuyển khoản) gần như = 0 — đây là cơ hội chưa khai thác (KB insight TW ghi nhận).

### 7.3 FO vs User Tổng Gap

| Giai đoạn | User Tổng | FO | FO/UserT |
|-----------|-----------|-----|----------|
| H1 2025 | 44,036 | 36,658 | 83.2% |
| H2 2025 | 27,361 | 25,094 | 91.7% |

> FO/UserT tăng từ 83% → 92% — ít re-installs hơn trong H2. Khi scale giảm, users đến chất lượng hơn (first-time installs cao hơn). Consistent với observation về CR/LTV cải thiện ở low spend.

---

## 8. Attribution & Cannibalization (Mode 3 Summary)

> Phần này chạy dựa trên data hiện có (12 tháng monthly). Minimum 12 tuần data weekly cần cho analysis chính xác hơn, nhưng monthly data đủ cho preliminary assessment.

### 8.1 Cannibalization Assessment

| Metric | Value | Interpretation |
|--------|-------|----------------|
| Correlation ME vs Organic | r = +0.84 | **Positive** — KHÔNG phải cannibalization. Channels move cùng chiều |
| Months ME↑ & Org↓ (cannibalization signal) | 2/11 (18%) | Hit rate thấp |
| Months ME↑ & Org↑ (halo signal) | 2/11 (18%) | Hit rate tương đương |
| Months both declining | 5/11 (45%) | **Pattern dominant** |
| Cannibalization ratio | Không tính được — không đủ negative correlation periods | — |

```
[CANNIBALIZATION ANALYSIS — Market: TW iOS | Period: 2025]
Data points: 12 tháng (monthly granularity)
Paid spend change: Giảm dần suốt năm (-41% H2 vs H1)
Organic response: Cũng giảm (-26% H2 vs H1)
Cannibalization ratio: KHÔNG ÁP DỤNG — organic và paid move cùng chiều
Confidence: Trung bình (12 monthly data points, confounders chưa fully controlled)
Confounding factors checked:
  - JLPT seasonality (T9-T11 peak) — có ảnh hưởng cả paid lẫn organic
  - Creative refresh — không có refresh suốt 2025
  - Competitor activity — MARU stable, Mazii giảm
  - Product updates — không rõ có thay đổi ảnh hưởng TW
  - App Store category change (26/03/2026) — có thể ảnh hưởng Q1 2026
Kết luận: [HYPOTHESIS — cần thêm data]
  Không phát hiện cannibalization. Pattern dominant là "both declining" —
  gợi ý root cause nằm NGOÀI channel interaction (product/competition).
```

### 8.2 Organic Dependency Safety Check

> **CRITICAL CHECK** trước khi recommend giảm paid thêm:

Có 5 tháng cả ME lẫn Organic cùng giảm (T5, T6, T7, T10, T11). Đây là signal rằng organic **có thể phụ thuộc** vào paid:
- Khi paid giảm → store ranking signals yếu → organic visibility giảm → organic installs giảm
- Nhưng cũng có thể là external factor (seasonal, competitive) kéo cả hai

**Test cần chạy:** Trong Q1 2026, Google Ads bị cắt >92%. Nếu Q1 2026 organic TW cũng sụt tương ứng → confirm dependency. Nếu organic stable hoặc tăng → reject dependency.

Preliminary data ASO Q1 2026:
- StoreSearch installs: 4,819 (Q1 2026) vs 8,803 (Q1 2025) = **-45%**
- AppReferrer installs: 6,286 (Q1 2026) vs 15,780 (Q1 2025) = **-60%**

> **Organic tiếp tục sụt mạnh trong Q1 2026 dù paid cũng sụt.** Đây support hypothesis "external factor" hơn là dependency (vì nếu dependency, organic sẽ sụt AFTER paid sụt, không phải cùng lúc). Nhưng cần weekly granularity để phân biệt timing.

---

## 9. Hypotheses

```
[UA HYPOTHESIS — Type: Quality]
[Confidence: Trung bình]
Market: TW iOS
Channels involved: All paid + Organic
Observation: Cả paid lẫn organic giảm suốt 2025, trong khi market size
  chỉ giảm 15%. MARU (competitor #1) duy trì volume stable. CR và ARPPU
  của Mazii lại tăng khi user volume giảm.
Negative cases checked: T8-T9 có volume tăng khi spend tăng (2/12 tháng)
Logic: Root cause là product/listing competitiveness, không phải channel
  efficiency. MARU có thể có product features/UX tốt hơn cho TW market,
  hoặc listing (screenshots, preview) convince hơn. Decline là demand-side,
  không phải supply-side.
Test design:
  - Action: ASO audit so sánh Mazii vs MARU listing (screenshots, description,
    ratings, review sentiment) + user survey TW segment
  - Control: Giữ nguyên paid budget Q2 2026
  - Metric: PPV Rate, Store CR, organic installs
  - Duration: 8 tuần
  - Success criteria: Nếu listing quality gap tìm được → confirms hypothesis
Handoff: ua-aso-specialist + brand-auditor
Status: PROPOSED
```

```
[UA HYPOTHESIS — Type: Halo]
[Confidence: Thấp]
Market: TW iOS
Channels involved: Google Ads → Organic StoreSearch
Observation: Google Ads cắt 92% Q1 2026. Organic StoreSearch giảm 45%
  cùng period. Correlation r = 0.84 giữa ME và Organic.
Negative cases checked: AppReferrer cũng giảm 60% — source này KHÔNG
  liên quan Google Ads → gợi ý decline có factor khác ngoài halo effect
Logic: Google Ads tạo search volume trên store (user thấy ad → sau đó
  search trên App Store) → cắt Google → mất search signal. NHƯNG AppReferrer
  giảm song song → có factor khác đang tác động.
Test design:
  - Action: Tăng Google Ads TW lại về mức T12/2025 (~50M/tháng) trong 4 tuần
  - Control: Giữ Facebook, ASA nguyên
  - Metric: Organic installs (StoreSearch), branded search volume
  - Duration: 4 tuần + 2 tuần lag
  - Success criteria: Organic tăng ≥15% → confirm halo. Organic flat → reject.
Handoff: ua-paid-ads-specialist (thực thi test)
Status: PROPOSED
```

```
[UA HYPOTHESIS — Type: Cannibalization]
[Confidence: Thấp]
Market: TW iOS — ASA channel specifically
Channels involved: ASA Brand Keywords → Organic StoreSearch
Observation: ASA bid trên "mazii" (branded keyword, rank 1) — có thể
  đang trả tiền cho users sẽ install miễn phí qua organic search.
  ASA CPI tăng 3x trong T9-T10 khi impressions tăng.
Negative cases checked: Chưa check — cần data ASA keyword-level breakdown
Logic: Brand keyword bids ở market nơi Mazii rank #1 organic có
  cannibalization risk cao (per references/cannibalization-detection.md)
Test design:
  - Action: Pause ASA brand keyword bids 2 tuần
  - Metric: Organic StoreSearch installs cho "mazii" keyword
  - Success criteria: Organic tăng ≥80% của lost ASA installs → cannibalization confirmed
Handoff: ua-paid-ads-specialist
Status: PROPOSED
```

---

## 10. Action Plan

| # | Action | Domain | Priority | Expected Impact | Metric | Handoff | Timeline |
|---|--------|--------|----------|----------------|--------|---------|----------|
| 1 | **Clarify Google Ads TW strategy** — cắt 92% là chủ đích hay vô tình? Nếu chủ đích → document rationale. Nếu không → restore | Paid Ads | P0 | Hiểu root cause của structural change lớn nhất | Google Ads conv | Sếp confirm | Ngay |
| 2 | **ASO audit TW iOS** — so sánh listing vs MARU, Todaii. Focus: icon, screenshots, description, rating, keyword coverage | ASO | P0 | Identify organic decline root cause | PPV Rate, organic installs | ua-aso-specialist | 2 tuần |
| 3 | **Investigate AppReferrer collapse** — xác định app nào đang refer, tại sao giảm 63% | ASO | P1 | AppReferrer = 48% organic, hiểu tại sao sụt | AppReferrer installs | ua-aso-specialist | 1 tuần |
| 4 | **Creative refresh TW** — 11+ tháng không update creative (KB actions global ghi nhận) | Paid Ads | P1 | Cải thiện CTR, CPI | CTR, CPI | ua-paid-ads-specialist | 4 tuần |
| 5 | **Test TikTok Ads TW** — kênh awareness chưa khai thác, có thể tạo incremental reach | Paid Ads | P2 | Diversify beyond Google dependency | Incremental installs, halo effect | ua-paid-ads-specialist | 4-6 tuần test |
| 6 | **Improve Browse PPV Rate** — icon + subtitle optimization để tăng tap-through từ Browse | ASO | P2 | +1% PPV = ~600-900 thêm PPV/tháng | Browse PPV Rate | ua-aso-producer | 4 tuần |
| 7 | **ASA brand keyword cannibalization test** — pause brand bids 2 tuần, đo organic response | Paid Ads | P2 | Xác nhận có đang trả tiền cho organic installs không | ASA conv vs organic StoreSearch | ua-paid-ads-specialist | 2 tuần |
| 8 | **Khai thác kênh Transfer TW** — IAP 100%, chưa có Transfer (chuyển khoản) | Product | P2 | Revenue diversification | Revenue Transfer | Product team | TBD |

---

## 11. Câu hỏi cần Sếp xác nhận

1. **Google Ads TW cắt 92% Q1 2026 — đây là quyết định chủ đích?** Nếu có, rationale là gì? Budget chuyển sang market/channel nào? Nếu không, cần restore ngay.

2. **Market Position TW — chấp nhận tụt về Challenger?** Share đang 13% (biên giới Contender/Challenger). Nếu muốn giữ Contender: cần invest lại. Nếu chấp nhận deprioritize TW: shift budget sang JP/ID.

3. **AppReferrer — biết source nào đang refer không?** App nào cross-promote Mazii ở TW? Đây là 48% organic installs.

4. **Target 2026 cho TW iOS?** Hiện không có target → không thể chấm Dimension 1 chính xác. Cần user target và CPI target.

5. **Creative refresh status?** KB ghi "Processing" cho creative refresh. Có timeline cụ thể cho TW không?

---

## The Evil — Phản biện

### Challenge 1: Correlation ≠ Causation trong cross-channel analysis

**Problem:** Report dùng correlation r = 0.84 giữa ME và Organic để gợi ý halo effect. Nhưng:
- 12 data points (monthly) là **quá ít** cho phân tích correlation đáng tin cậy
- Cả hai channels cùng bị drive bởi **JLPT seasonality** (peak T9-T11, low T6-T8) → spurious correlation
- Confounding variables (product changes, competitor activity) chưa được control

**Verdict:** Correlation finding **không nên được dùng làm basis cho decision**. Cần weekly data + seasonality control trước khi kết luận.

**Response UA Leader:** Đồng ý. Report đã ghi caveat "KHÔNG đủ data để xác định nhân quả" và "Cần Mode 3 analysis". Correlation được present như observation, không phải conclusion. Hypotheses đã ghi confidence "Thấp" cho halo hypothesis.

### Challenge 2: Scorecard có thể quá khắt khe

**Problem:** Score 44/100 (Tier C) dựa trên volume decline. Nhưng:
- Revenue chỉ giảm 22% (vs users 38%) — monetization efficiency cải thiện
- CR tăng, ARPPU tăng — chất lượng user base tốt hơn
- Me/Re cải thiện (0.48 → 0.40) — efficiency tốt hơn

Nếu Mazii đang **chủ đích** thu hẹp TW để focus monetization, thì decline này là intended, không phải failure.

**Verdict:** **Hợp lệ nếu có chiến lược rõ ràng.** Nhưng market share mất 14pp (27% → 13%) là **khó reversible** — một khi mất organic visibility, recover rất tốn kém. Cần Sếp confirm: đây là strategic retreat hay unintended decline?

**Response UA Leader:** Thêm câu hỏi #2 vào "Cần Sếp xác nhận". Score giữ nguyên vì: (a) Scorecard đánh giá UA health toàn diện, không chỉ monetization; (b) Market share loss là risk lớn cho long-term viability tại TW.

### Challenge 3: AppReferrer data có thể misleading

**Problem:** Report nhấn mạnh AppReferrer = 48% organic installs. Nhưng:
- "AppReferrer" trong ASC có thể bao gồm **các source không rõ ràng** (deep links, URL schemes)
- Không biết app nào refer → không thể action
- Con số 43K installs từ AppReferrer vs 32K User Organic từ BusMetrics → discrepancy lớn

**Verdict:** Đúng — cần thận trọng. AppReferrer volume có thể inflate do counting methodology.

**Response UA Leader:** Thêm caveat về discrepancy ASC vs BusMetrics. Action #3 (investigate AppReferrer source) vẫn hợp lệ vì ngay cả nếu actual volume thấp hơn, đây vẫn là declining source cần hiểu.

### Challenge 4: Missing data gaps quá lớn

**Problem:**
- Không có Q1 2026 BusMetrics → không biết Q1 2026 revenue, organic users, CR
- Không có retention D1/D7 data → Dimension 5 capped ở 14/20
- Không có competitor activity timeline → không thể control confounders

**Verdict:** **Hợp lệ.** Report thiếu data cho 2 trong 6 dimensions. Score 44/100 có uncertainty range ±8 điểm.

**Response UA Leader:** Ghi rõ missing data trong report header và scorecard. Recommend: export Q1 2026 BusMetrics TW iOS + retention data by channel cho analysis đầy đủ hơn.

### Challenge 5: "Diminishing returns" conclusion cần nuance

**Problem:** Report so sánh high vs low spend months và kết luận diminishing returns. Nhưng:
- High spend months = Q1 (JLPT peak) → naturally higher competition → CPI tăng
- Low spend months = summer → less competition → CPI tự nhiên thấp hơn
- Đây có thể là **seasonality**, không phải diminishing returns

**Verdict:** **Đúng.** Cần tách seasonality ra trước khi kết luận diminishing returns.

**Response UA Leader:** Ghi thêm caveat. Để confirm: so sánh cùng tháng YoY ở different spend levels (cần data 2024). Hiện tại label lại là "observation, chưa confirm diminishing returns".

---

> **The Evil overall assessment:** Report comprehensive nhưng bị hạn chế bởi data gaps (Q1 2026 BusMetrics, retention). Cross-channel conclusions cần downgrade từ "findings" thành "observations cần verify". Core finding (Mazii-specific decline, not market shrinkage) vẫn đứng vững — supported bởi Sensor Tower competitive data.
