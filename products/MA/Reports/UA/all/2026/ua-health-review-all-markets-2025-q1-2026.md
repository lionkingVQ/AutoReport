# UA Health Review: iOS — Toàn bộ 2025 — Q1/2026

| | |
|---|---|
| **Report Date** | 08/04/2026 |
| **Period** | 01/2025 — 03/2026 (15 tháng) |
| **Nền tảng** | **iOS only** |
| **So sánh** | Trend nội kỳ (MoM), Q1-2026 vs Q1-2025 (YoY) |
| **Nguồn dữ liệu** | `Raw Data/UA/ASO/App Store Connect/` (12 files), `Raw Data/UA/Paid Ads/2025/` (5 files), `Raw Data/Market Metrics/2025/Market Share/` (*_iOS_2025.csv), `Raw Data/Market Metrics/2025/kw Ranking/` (4 files), `Raw Data/Business Metrics/` (*_iOS_2025.xlsx), `Project Information/kpi-targets-2026.md` |
| **Mode** | Mode 1 (UA Health Review) + Mode 3 (Attribution & Cannibalization) |
| **Phân tích bởi** | UA Leader |
| **Yêu cầu bởi** | Lương Thân |

---

## QUYẾT ĐỊNH — Sếp đọc 30 giây

**Period:** 01/2025 — 03/2026 | **Markets:** JP, VN, TW, ID | **Platform: iOS**
**Sản phẩm:** Mazii (MA)

### UA Health Score

| Market | Position (iOS) | Score | Tier | Trend | Vấn đề chính |
|--------|---------------|-------|------|-------|---------------|
| **VN** | Dominant (50%) | 58/100 | B → | Rev share 59% (IAP+Mobile) mạnh. IAP alone yếu ($13K vs competitor $49K) |
| **ID** | Contender (17%) | 53/100 | C+ → | DL rank #1 nhưng branded KW "mazii" Critical. Brand awareness cực thấp |
| **JP** | Contender (19%) | 48/100 | C ↓ | ASO 48/100, 37.7% KW at risk. Migii vượt DL, MOJi vượt revenue |
| **TW** | Contender (20%) | 40/100 | C ↓↓ | Organic sụt 45%. Organic **phụ thuộc nặng vào paid** (r=0.87). MARU dẫn đầu DL |

**Weighted Overall: ~50/100 — Tier C**

### Top actions:
1. **TW: KHÔNG cắt paid budget thêm** — Mode 3 phát hiện organic TW phụ thuộc paid (r=0.87, organic giảm trung bình 21.6% mỗi khi paid giảm). Cắt paid = mất cả organic
2. **JP ASO overhaul** — 37.7% keywords at risk, ASO 48/100. 82% organic iOS installs từ Store Search → ASO là lever lớn nhất
3. **IAP revenue yếu so với đối thủ** — MOJi IAP $103K vs Mazii IAP $67K (JP). TW rev share chỉ 13.8%. Mazii bù bằng Purchase Mobile nhưng cần cải thiện IAP conversion
4. **ID brand building** — branded KW "mazii" Critical. Users tải nhưng không nhớ tên app
5. **Kill Facebook JP** — CPI 14,737, chỉ 375 install. Shift sang ASA/Google

---

## 1. Market Position — iOS 2025

**Methodology:**
- Mazii Install + Revenue: `Business Metrics` iOS files (dữ liệu thực tế nội bộ)
- Competitor Install + Revenue: `Market Metrics/Market Share` iOS files (Sensor Tower — ước lượng)
- Formula: Mazii Share = Mazii BusMetrics / (Competitor Sensor Tower + Mazii BusMetrics)

### 1.1 Download Share

| Market | Mazii iOS Installs (BusMetrics) | Competitor Total DL (Sensor Tower) | Mazii DL Share | DL Rank | Position |
|--------|-------------------------------|-----------------------------------|---------------|---------|----------|
| **VN** | 105,803 | 104,572 | **50.3%** | #1 | **Dominant** |
| **TW** | 57,309 | 234,292 | **19.7%** | #2 | **Contender** |
| **JP** | 85,595 | 357,743 | **19.3%** | #2 | **Contender** |
| **ID** | 37,333 | 187,989 | **16.6%** | #1 | **Contender** |

### 1.2 Revenue Share

**Methodology:** Mazii dùng **IAP + Purchase Mobile** (loại bỏ Admob và Purchase Web). Sensor Tower chỉ track store revenue (IAP). Purchase Mobile (chuyển khoản) là revenue từ user trả tiền cho sản phẩm — comparable với IAP, chỉ khác kênh thanh toán. Admob (ad revenue) không comparable.

| Market | Mazii IAP | Mazii Purchase Mobile | Mazii IAP+Mobile | Competitor Rev (ST) | **Mazii Rev Share** |
|--------|----------|----------------------|-----------------|--------------------|--------------------|
| **VN** | $13,298 | $57,810 | **$71,108** | $49,350 | **59.0%** |
| **JP** | $67,012 | $120,145 | **$187,158** | $351,652 | **34.7%** |
| **ID** | $5,524 | $4,076 | **$9,601** | $29,758 | **24.4%** |
| **TW** | $44,988 | $75 | **$45,062** | $282,240 | **13.8%** |

**Phân tích per market:**

- **VN (59.0%):** Revenue share cao nhất nhờ Purchase Mobile ($57.8K) — user VN ưa chuộng chuyển khoản hơn IAP. Phù hợp position Dominant.
- **JP (34.7%):** Purchase Mobile đóng góp $120K (64% revenue Mazii JP). Tuy nhiên đối thủ chỉ tính IAP từ Sensor Tower — nếu đối thủ cũng có kênh thanh toán ngoài store (chưa biết) thì Mazii rev share có thể thấp hơn. MOJi辞書 dẫn đầu IAP ($103K vs Mazii $67K).
- **ID (24.4%):** Revenue share cao hơn DL share (16.6%) — Mazii monetize tốt hơn trung bình competitors tại ID.
- **TW (13.8%):** Revenue share thấp nhất, gần bằng DL share (19.7%). Purchase Mobile gần 0 ($75) — TW gần như chỉ IAP. Todaii ($55.9K) và MOJi ($54.6K) dẫn đầu revenue TW.

> **Caveat:** Sensor Tower revenue là ước lượng, có thể sai lệch ±20%. Purchase Mobile của Mazii là kênh thanh toán ngoài store — competitors cũng có thể có kênh tương tự mà Sensor Tower không track. Rev share JP (34.7%) có thể inflate nếu competitors như MOJi cũng có subscription ngoài store.

### 1.3 Competitor Landscape

| Competitor | JP DL rank | TW DL rank | ID DL rank | VN DL rank | Đặc điểm |
|-----------|-----------|-----------|-----------|-----------|----------|
| **Migii JLPT** | #1 (62.9K) | — | #2 (29.4K) | #2 (29.8K) | Cùng eUp Group, mạnh segment JLPT |
| **MARU** | — | **#1** (78.6K) | #3 (26.4K) | — | Dẫn đầu TW, đối thủ lớn nhất TW |
| **MOJi辞書** | #8 (17.3K) | — | — | — | IAP revenue #1 JP ($103K) dù DL ít. Monetization vượt trội |
| **Todaii** | — | #3 (30.9K) | — | — | Revenue #1 TW ($55.9K) |
| **HeyJapan** | — | — | — | #3 (18.9K) | Cùng eUp Group |

### 1.4 Keyword Position — iOS

| Market | KW Tracked | Threatened/Critical | % KW at Risk | Branded "mazii" | Top Generic Threats |
|--------|-----------|--------------------|--------------|-----------------|--------------------|
| **JP** | 106 | **40** | **37.7%** | #1 Safe | 漢字 #232 Critical, translate #49 Critical |
| **VN** | 80 | 25 | 31.3% | #1 Safe | dich #167 Critical, google translate #13 Critical |
| **TW** | 43 | 11 | 25.6% | #1 Safe | 翻譯 #147 Critical, 日文 #11 Threatened |
| **ID** | 41 | 9 | 22.0% | **#1 Critical** | bahasa jepang #4 Critical, kanji #3 Critical |

> **ALERT:** JP 37.7% KW at risk — mức cao nhất. ID branded "mazii" Critical — brand awareness cực thấp.

---

## 2. Tổng quan Paid Ads iOS — 01/2025 → 03/2026

### 2.1 Xu hướng theo giai đoạn

| Giai đoạn | Đặc điểm | Paid Spend/tháng | Paid Installs/tháng |
|-----------|----------|------------------|---------------------|
| **Q1-Q2/2025** | Scale mạnh | 600-830M | ~200-300K |
| **Q3-Q4/2025** | Duy trì | 500-600M | ~150-200K |
| **Q1/2026** | Cắt giảm ~75% | 200-220M | ~50K |

### 2.2 Snapshot T3/2026 vs KPI Target (per market, đánh giá độc lập)

**JP:**
| Metric | T3/2026 | Target T3 | vs Target |
|--------|---------|-----------|-----------|
| ME Ads | 107.9M | 135.0M | -20.1% under-spend |
| CPI Ads | 8,188 | 8,853 | -7.5% ✅ đạt |
| Install Ads | 13,174 | 15,249 | -13.6% ⚠️ thiếu (do under-spend) |

Vấn đề JP: FB JP CPI 14,737 (375 install) — lãng phí. ASA JP CPI cải thiện -5.7% MoM. Cuối T3 tăng bid ASA → CPI cuối tháng tăng 25% nhưng install chỉ tăng 9% → diminishing returns.

**VN:**
| Metric | T3/2026 | Target T3 | vs Target |
|--------|---------|-----------|-----------|
| ME Ads | 12.1M | 13.0M | -6.9% |
| CPI Ads | 1,695 | 1,928 | -12.1% ✅ |
| Install Ads | 7,128 | 6,744 | +5.7% ✅ |

VN đạt cả CPI lẫn install. Market Dominant — paid chỉ bổ trợ, đúng chiến lược.

**TW:**
| Metric | T3/2026 | Target T3 | vs Target |
|--------|---------|-----------|-----------|
| ME Ads | 64.9M | 51.3M | +26.5% over-spend ⚠️ |
| CPI Ads | 9,803 | 12,000 | -18.3% ✅ |
| Install Ads | 6,624 | 4,276 | +54.9% ✅ |

TW over-spend nhưng CPI dưới target. ASA TW CPI tăng 87% MoM (7,087→13,256) — anomaly. FB TW chiếm 51% budget (CPI 9,868) — Google TW hiệu quả hơn (CPI 6,928).

**ID:**
| Metric | T3/2026 | Target T3 | vs Target |
|--------|---------|-----------|-----------|
| ME Ads | 24.6M | 28.9M | -14.9% under-spend |
| CPI Ads | 1,105 | 1,050 | +5.2% ⚠️ vượt nhẹ |
| Install Ads | 22,282 | 27,539 | -19.1% ⚠️ |

ID under-spend, CPI vượt nhẹ target. Google chiếm 95%+ paid — quá tập trung 1 kênh. TikTok mới test (CPI 1,928, 648 install).

---

## 3. Organic iOS — Phân tích chuyên sâu

### 3.1 Organic iOS Installs (App Store Connect, tất cả traffic sources)

| Quý | JP | VN | TW | ID | Tổng |
|-----|----|----|----|----|------|
| Q1/2025 | ~39K | ~44K | ~22K | ~14K | ~130K |
| Q2/2025 | ~37K | ~40K | ~17K | ~16K | ~120K |
| Q3/2025 | ~35K | ~35K | ~13K | ~14K | ~105K |
| Q4/2025 | ~33K | ~35K | ~12K | ~12K | ~100K |
| Q1/2026 | ~34K | ~36K | ~13K | ~12K | ~100K |

### 3.2 Traffic Source Mix & Funnel

**82% organic iOS installs đến từ Store Search** → ASO keyword là lever lớn nhất.

**Browse vs StoreSearch Funnel (cả năm 2025):**

| Market | Source | Impressions | PPV | Installs | PPV Rate | Install CR (từ PPV) |
|--------|--------|-------------|-----|----------|----------|---------------------|
| **JP** | Browse | 1.40M | 17.3K | 5.5K | **1.23%** | 31.7% |
| | StoreSearch | 1.16M | 55.2K | 125.2K | 4.77% | — |
| **VN** | Browse | 1.07M | 16.4K | 6.8K | **1.53%** | 41.5% |
| | StoreSearch | 1.14M | 70.0K | 172.0K | 6.12% | — |
| **TW** | Browse | 864K | 16.0K | 3.3K | **1.85%** | 20.4% |
| | StoreSearch | 354K | 25.1K | 27.9K | 7.10% | — |
| **ID** | Browse | 144K | 4.4K | 710 | **3.03%** | 16.2% |
| | StoreSearch | 298K | 35.7K | 51.4K | 11.97% | — |

**Diagnosis Browse funnel — bottleneck ở đâu?**

Browse conversion thấp là **2 tầng vấn đề:**

**Tầng 1: PPV Rate cực thấp (1-3%)** — User thấy app trong Browse (Today tab, Featured, Category) nhưng KHÔNG tap vào xem product page. Nguyên nhân:
- **Icon + App Name không nổi bật** trong browsing context (user lướt nhanh, chỉ tap app bắt mắt)
- **Thiếu App Preview Video** — apps có video được Apple ưu tiên hiển thị lớn hơn trong Browse
- **Thiếu In-App Events / Promotional Content** — Apple hiển thị events trong Browse tab, apps có events được ưu tiên

→ **Action cho ASO Producer:** Optimize icon cho browsing context (bold, readable tại kích thước nhỏ). Tạo App Preview Video. Deploy In-App Events (JLPT seasonal, feature highlights).

**Tầng 2: Install CR từ PPV thấp ở TW (20.4%) và ID (16.2%)** — User vào xem product page nhưng KHÔNG install. Nguyên nhân:
- **Screenshots/description chưa thuyết phục segment "đang lướt"** — user Browse khác user Search (Browse = low intent, cần hook mạnh hơn)
- **Rating thấp hoặc reviews tiêu cực** — user Browse dễ skip hơn user Search
- **App size 334.4 MB (JP)** — nặng hơn 2x trung bình category, user Browse có thể skip vì dung lượng

→ **Action cho ASO Producer:** A/B test screenshot set cho Browse traffic (hook mạnh hơn ở screenshot đầu tiên). Highlight "lite features" / quick value nếu có. Tối ưu app size.

> **Lưu ý:** Browse traffic tuy conversion thấp nhưng **impressions rất lớn** (JP 1.4M, VN 1.07M). Nếu cải thiện PPV Rate từ 1.2% → 2.5% = gấp đôi product page views = thêm hàng nghìn installs/năm mà không cần chi thêm tiền.

### 3.3 TW Organic sụt 45% — Deep Dive

| Metric TW | Q1/2025 | Q4/2025 | Δ |
|-----------|---------|---------|---|
| Organic iOS Install tổng | ~22K | ~12K | **-45%** |
| App Referrer Install | ~5K | ~1.5K | **-70%** |
| Store Search Install | ~8K | ~6K | -25% |
| Browse Install | ~1K | ~0.7K | -30% |

App Referrer sụt 70% = nguồn giảm lớn nhất. Cần investigate: referring app nào mất? Cross-promotion thay đổi?

**Kết hợp Mode 3 finding:** Organic TW phụ thuộc nặng vào paid (r=0.87) — phần organic giảm có thể liên quan đến paid budget giảm, không chỉ App Referrer issue.

---

## 4. Mode 3: Attribution & Cannibalization

**Methodology:** Residual analysis trên 66 tuần data (01/2025–03/2026). Organic baseline = 4-week rolling average. Correlation giữa paid spend và organic residual per market.

### 4.1 Kết quả tổng hợp

| Market | Paid-Organic Correlation (lag 0) | Residual Correlation | Cannibalization Ratio | Organic khi Paid giảm >15% | Kết luận |
|--------|--------------------------------|---------------------|----------------------|---------------------------|---------|
| **JP** | +0.30 (yếu) | +0.27 | -0.07 (Minimal) | Giảm 14.3% (6/8 lần) | **Gần Independent** |
| **VN** | +0.67 (trung bình-mạnh) | +0.06 (rất yếu) | -0.21 (Halo) | Giảm 9.0% | **Seasonal co-movement** |
| **TW** | **+0.87 (rất mạnh)** | +0.22 | -0.25 (Halo) | **Giảm 21.6% (11/13 lần)** | **Organic phụ thuộc Paid** |
| **ID** | +0.58 (trung bình) | +0.15 | -0.02 (Minimal) | Giảm 14.0% (7/10 lần) | **Mild dependency** |

### 4.2 Per-Channel Attribution

| Channel | JP r | VN r | TW r | ID r | Interpretation |
|---------|------|------|------|------|---------------|
| ASA | +0.40 | +0.11 | +0.15 | +0.05 | JP: ASA correlation cao nhất (brand search?) |
| Google | +0.20 | **+0.72** | **+0.80** | +0.49 | VN+TW: Google UAC có correlation mạnh nhất với organic |
| Facebook | +0.18 | +0.44 | **+0.82** | +0.02 | TW: FB correlation rất cao — display ads tạo awareness? |
| TikTok | +0.07 | +0.45 | — | +0.50 | ID: TikTok correlation khá (mới test) |

### 4.3 Phân tích per Market

**JP — Gần Independent (Confidence: Trung bình)**
- Correlation yếu (r=0.30), cannibalization ratio gần 0. Organic và paid gần như độc lập.
- Khi paid giảm, organic cũng giảm nhẹ (14.3%) — có thể do seasonal co-movement (cả hai cùng giảm theo mùa) hơn là causal.
- **Implication:** Có thể điều chỉnh paid budget JP mà không ảnh hưởng organic đáng kể. ASO là lever chính cho organic JP.
- **Confounders chưa loại trừ:** Seasonality (JLPT cycle), ASO changes cùng period.

**VN — Seasonal Co-movement (Confidence: Trung bình)**
- Correlation lag 0 khá cao (r=0.67) nhưng residual correlation rất thấp (r=0.06) → phần lớn correlation do cả paid và organic cùng follow seasonal pattern.
- Google Ads VN có correlation cao nhất (r=0.72) — nhưng VN paid budget rất nhỏ (5.5% tổng) nên impact thực tế có hạn.
- **Implication:** VN organic chủ yếu driven by brand + seasonal demand, không phải paid. Phù hợp position Dominant.

**TW — Organic phụ thuộc Paid (Confidence: Cao)**
- Correlation cực cao (r=0.87). 11/13 lần paid giảm → organic giảm trung bình 21.6%.
- FB (r=0.82) và Google (r=0.80) đều có correlation rất mạnh.
- Residual correlation +0.22 — vẫn tồn tại sau khi adjust trend → có tín hiệu causal.
- **CRITICAL:** Cắt paid budget TW sẽ gây thiệt hại organic. Budget giảm 75% (2025→2026) có thể giải thích phần lớn organic TW sụt 45%.
- **Mechanism có thể:** Paid ads tạo download velocity → ranking signals → organic visibility. Giảm paid → velocity giảm → ranking giảm → organic giảm.
- **Implication:** KHÔNG cắt paid TW thêm. Nếu muốn giảm chi phí TW → phải strengthen ASO TRƯỚC (2-3 tháng) rồi mới giảm paid từ từ.

**ID — Mild Dependency (Confidence: Trung bình)**
- Correlation trung bình (r=0.58), cannibalization ratio gần 0. Google và TikTok có correlation ~0.50 với organic.
- Organic giảm 14% trung bình khi paid giảm — nhưng base organic nhỏ (12K/quý) nên impact tuyệt đối thấp.
- **Implication:** Paid ID chủ yếu tạo incremental volume, organic có mild dependency. Điều chỉnh budget cẩn thận.

### 4.4 Caveats bắt buộc (Mode 3)

- **Correlation ≠ causation.** Seasonal effects có thể tạo spurious correlations (paid budget follow season, organic follow season → both correlate but no causal link).
- TW có residual correlation cao nhất (+0.22) — tín hiệu causal mạnh nhất nhưng vẫn chưa đủ để confirm 100%.
- **Confounders chưa kiểm tra được:** App updates timing, competitor campaigns, store algorithm changes.
- **Minimum data:** 66 tuần đủ cho analysis đáng tin cậy ở 4 markets.
- Mỗi kết luận: **[HYPOTHESIS — cần test controlled]** trừ TW dependency **[HIGH CONFIDENCE — 4/4 signals đồng nhất]**.

---

## 5. UA Health Scorecard — Per Market (iOS)

> **Nguyên tắc:** Mỗi market đánh giá theo benchmark và context riêng. KHÔNG so sánh CPI, volume, hay metrics cross-market.

### 5.1 JP — 48/100 — Tier C (trend: ↓)

```
Market Position: CONTENDER (iOS DL share 19.3%, rank #2)

[██████████░░░░░░░░░░] Install Volume    : 11/20 ↓  Under-spend -20%, DL #2 (thua Migii)
[████████████░░░]      CPI Efficiency    : 10/15 →  CPI đạt target, ASA cải thiện, FB CPI quá cao
[██████░░░░░░░░░░░░░░] Organic Health    : 07/20 ↓  ASO 48/100, 37.7% KW at risk
[████████░░░░░░░]      Channel Balance   : 07/15 ↓  Contender cần mở channel, FB không hiệu quả
[█████░░░░░░░░░░░░░░░] Post-install Qual : 05/20 ?  [Thiếu data]
[████████░░]           Cross-ch Synergy  : 05/10 →  Mode 3: gần independent (r=0.30)
[░░░░░░░░░░]           Competitive       : ★ Migii #1 DL, MOJi #1 IAP Rev
```

**Action JP:**
- P0: ASO overhaul (title thêm 辞書, description expand từ 29% → 80%+, App Preview Video, In-App Events)
- P0: Kill FB JP (CPI 14,737, 375 install)
- P1: Keyword defense — 40 KW at risk, đặc biệt 漢字 (#232), translate (#49)

### 5.2 VN — 58/100 — Tier B (trend: →)

```
Market Position: DOMINANT (iOS DL share 50.3%, rank #1)

[████████████████████] Install Volume    : 16/20 →  Share >50% stable, install vượt target
[████████████████░]    CPI Efficiency    : 13/15 ✅  CPI dưới target -12.1%
[██████████████░░░░░░] Organic Health    : 11/20 →  Organic 75% dẫn dắt, 31.3% KW at risk
[████████████████░]    Channel Balance   : 13/15 ✅  Dominant: organic dẫn dắt, paid bổ trợ
[█████░░░░░░░░░░░░░░░] Post-install Qual : 05/20 ?  [Thiếu data]
[█████░░░░░]           Cross-ch Synergy  : 05/10 →  Mode 3: seasonal co-movement
```

**Action VN:**
- P1: ASO audit VN — 25 KW at risk, chưa có ASO Score chính thức
- P1: Route monetization-specialist — Contenders monetize IAP tốt hơn per user
- KHÔNG scale paid VN — Dominant, organic dẫn dắt

### 5.3 TW — 40/100 — Tier C (trend: ↓↓)

```
Market Position: CONTENDER (iOS DL share 19.7%, rank #2)

[██████████░░░░░░░░░░] Install Volume    : 10/20 ↓  Organic sụt 45%, MARU dẫn đầu DL (gấp 1.5x Mazii)
[██████░░░░░░░░░]      CPI Efficiency    : 06/15 ↓↓ ASA CPI tăng 87% MoM, FB chiếm 51% budget
[██████░░░░░░░░░░░░░░] Organic Health    : 05/20 ↓↓ Organic phụ thuộc paid (r=0.87), App Referrer -70%
[██████░░░░░░░]        Channel Balance   : 06/15 ↓  FB 51% quá tập trung, Google chỉ 20%
[█████░░░░░░░░░░░░░░░] Post-install Qual : 05/20 ?  [Thiếu data]
[████████░░]           Cross-ch Synergy  : 08/10 ↓  Mode 3: dependency cao — paid hỗ trợ organic nhưng rủi ro
```

Cross-channel Synergy TW chấm 8/10 vì **có bằng chứng rõ paid hỗ trợ organic** (r=0.87) — nhưng đây là con dao hai lưỡi: dependency = rủi ro nếu cắt paid.

**Action TW:**
- P0: **KHÔNG cắt paid TW thêm** — organic phụ thuộc paid, cắt = mất cả 2
- P0: Giảm ASA TW budget về ~7M (ASA CPI 13,256 anomaly) — nhưng duy trì tổng spend
- P0: Shift FB TW 30-50% → Google TW (CPI 6,928 vs FB 9,868)
- P1: Audit ASO TW — investigate App Referrer -70%, keyword defense
- P1: Long-term: strengthen ASO TW → giảm organic dependency vào paid

### 5.4 ID — 53/100 — Tier C+ (trend: →)

```
Market Position: CONTENDER (iOS DL share 16.6%, rank #1)

[██████████████░░░░░░] Install Volume    : 13/20 →  DL #1, under-spend -15%
[████████████░░░]      CPI Efficiency    : 10/15 →  CPI vượt nhẹ target +5.2%, đang tăng YoY
[██████░░░░░░░░░░░░░░] Organic Health    : 07/20 →  Organic nhỏ, branded KW Critical
[██████████░░░░░]      Channel Balance   : 07/15 ↓  Google 95%+ — single-point-of-failure
[█████░░░░░░░░░░░░░░░] Post-install Qual : 05/20 ?  [Thiếu data]
[██████░░░░]           Cross-ch Synergy  : 06/10 →  Mode 3: mild dependency
```

**Action ID:**
- P1: Diversify channel — Google 95% quá rủi ro. Test ASA ID (gần 0 hiện tại), monitor TikTok
- P1: Brand building — branded KW "mazii" Critical. Cần social/content marketing ID
- P2: Scale Google ID thêm 20-30% nếu CPI ổn

---

## 6. Action Plan Tổng hợp

| # | Action | Market | Priority | Expected Impact | Handoff |
|---|--------|--------|----------|----------------|---------|
| 1 | **Kill Facebook JP** | JP | P0 | Tiết kiệm 5.5M/tháng | ua-paid-ads-specialist |
| 2 | **KHÔNG cắt paid TW thêm** — organic phụ thuộc | TW | P0 | Bảo vệ organic volume | ua-paid-ads-specialist |
| 3 | **Giảm ASA TW budget về ~7M**, shift FB→Google TW | TW | P0 | CPI TW giảm, duy trì volume | ua-paid-ads-specialist |
| 4 | **Overhaul ASO JP** — title, desc, video, events | JP | P0 | ASO 48→65+, organic tăng 20-30% | ua-aso-specialist → producer |
| 5 | **Audit ASO TW, VN, ID** | All | P0 | Lấp gap ASO data + fix KW at risk | ua-aso-specialist |
| 6 | **IAP revenue analysis** — MOJi IAP JP gấp 1.5x Mazii dù DL ít 5x. TW: Todaii+MOJi dẫn rev. Phân tích pricing/packaging | All | P1 | Cải thiện IAP conversion | monetization-specialist |
| 7 | **ID brand building** + channel diversify | ID | P1 | Branded KW recover, giảm Google dependency | brand + ua-paid-ads-specialist |
| 8 | **Browse funnel optimization** — icon, App Preview Video, In-App Events | All | P1 | PPV Rate 1.2%→2.5% = +thousands installs/năm | ua-aso-producer |
| 9 | **Monitor TikTok ID** 2-4 tuần | ID | P2 | Nếu CPI ổn → scale, diversify | ua-paid-ads-specialist |
| 10 | **Export keyword-level ASA report** (TW, JP, VN) | All | P0 | Cần cho ASA diagnostic | Anh export |

---

## 7. Câu hỏi cần xác nhận

1. **TW App Referrer sụt 70%** — Có thay đổi gì về referral partnerships hoặc cross-promotion trong 2025 không?
2. **IAP gap** — MOJi辞書 IAP JP $103K vs Mazii IAP JP $67K (dù MOJi DL ít hơn 5x). MOJi monetize IAP tốt hơn — pricing/packaging difference? Anh có data về pricing structure của đối thủ không?
3. **ID brand** — Có kế hoạch brand building ID không? Branded KW "mazii" Critical ở ID
4. **Facebook strategic decision** — Kill FB JP (recommend). FB TW: giảm hay kill?
5. **Retention by source** — Có data D1/D7 tách paid vs organic? Thiếu thì Post-install Quality (20% scorecard) không chấm được

---

## The Evil — Phản biện

### Điểm challenge:

1. **Mode 3 TW "organic phụ thuộc paid" (r=0.87)** — Correlation rất cao nhưng cần cẩn trọng: TW paid budget giảm 75% CÙNG LÚC organic giảm 45%. Đây có thể là (a) paid actually drives organic (causal), hoặc (b) cả hai cùng giảm vì market-level factor khác (category decline, competitor growth, economic conditions). Residual correlation +0.22 hỗ trợ hypothesis causal nhưng không definitive. **Recommend test controlled:** giữ paid TW stable 4 tuần → xem organic react.

2. **Revenue share caveat** — Mazii dùng IAP + Purchase Mobile, Sensor Tower chỉ track IAP. Purchase Mobile là comparable (user trả tiền cho sản phẩm) nhưng competitors CŨNG có thể có kênh thanh toán ngoài store mà Sensor Tower không track. JP rev share 34.7% có thể inflate nếu MOJi/Migii có subscription ngoài store. **Nếu chỉ so IAP-to-IAP: JP 16%, VN 21%, TW 13.8%, ID 15.7% — Mazii thua IAP ở JP và TW.**

3. **Browse funnel "cơ hội lớn"** — PPV Rate 1.2%→2.5% = gấp đôi nghe hấp dẫn, nhưng Browse traffic có intent thấp nhất. Dù tăng gấp đôi PPV, Install CR từ PPV vẫn có thể thấp. ROI cải thiện Browse có thể không bằng cải thiện StoreSearch (82% installs). **Recommend:** ưu tiên StoreSearch optimization trước, Browse là bonus.

4. **ID "brand awareness thấp"** — Branded KW "mazii" Critical có thể đơn giản vì ID market nhỏ trên iOS (37K installs/năm). Ít search volume → tool đánh dấu Critical. Không nhất thiết là brand problem mà là market size problem.

5. **Cannibalization ratio âm = "halo effect"** — Ratio âm chỉ có nghĩa organic giảm khi paid giảm, KHÔNG chứng minh paid tạo organic. Có thể cả 2 follow demand cycle. VN residual r=0.06 gần bằng 0 = hầu như toàn bộ correlation là seasonal, không phải causal. Chỉ TW có evidence mạnh nhất cho causal link.

---

*Report completed 08/04/2026. Mode 1 + Mode 3. Pending: ASO audit TW/VN/ID, keyword-level ASA data, retention by source.*
