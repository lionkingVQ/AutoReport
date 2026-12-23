# BÁO CÁO MARKET INTELLIGENCE — Global (VN, JP, TW, ID) — Skeleton

**Ngày báo cáo:** 2026-05-11
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt (skeleton phase)
**Period:** Mazii 2025 full year + 2026 Q1 (T1-T3) | Competitor 2025 full year (Sensor Tower)
**Period so sánh:** YoY 2026 Q1 vs 2025 Q1 (Mazii nội tại) | 2025 Q1→Q4 trajectory (Market vs Mazii)
**Scope:** 4 markets (VN, JP, TW, ID) × 2 platforms (iOS, Adr). Re = Transfer + Web + Admob (mặc định, chưa áp Re_NoAdmob vì user chưa yêu cầu).
**Status:** **DRAFT SKELETON** — chờ data Sensor Tower 2026 (Q1 + T4) export về để compare apples-to-apples T4/2026.
**Nguồn dữ liệu:**
- `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_{market}_{platform}_2025.csv` (Sensor Tower, range 2024-12-30 → 2026-01-04, 8 files × 4 markets × 2 platforms)
- `Raw Data/Business Metrics/2025/MA_busMetrics_{market}_{platform}_2025.csv` (Mazii BM, full year)
- `Raw Data/Business Metrics/2026/MA_busMetrics_{market}_{platform}_T4(01-18)_2026.csv` + Q1 files (Mazii BM, 90 days actual T1+T2+T3, T4(01-18) chưa được aggregate vào extract_bm_period)
- Filtered outputs trong `Raw Data/_filtered/market_intel_prep/` (5 file CSV)

---

## Section 1 — Bảng số tổng (Headline Metrics)

### 1.1 Mazii YoY Q1: Downloads + Revenue per Market × Platform

| Market | Platform | User tổng 25Q1 | User tổng 26Q1 | Δ Downloads | Re 25Q1 (M VND) | Re 26Q1 (M VND) | Δ Revenue |
|---|---|---:|---:|---:|---:|---:|---:|
| VN | iOS | 50,186 | 38,536 | **-23.2%** | 453.1 | 582.5 | **+28.5%** |
| VN | Adr | 37,031 | 31,161 | -15.9% | 231.8 | 272.7 | **+17.6%** |
| JP | iOS | 46,070 | 38,030 | -17.5% | 2,326.9 | 1,571.0 | -32.5% |
| JP | Adr | 58,557 | 46,613 | -20.4% | 864.7 | 519.1 | -40.0% |
| TW | iOS | 26,321 | 12,400 | **-52.9%** | 404.6 | 212.9 | -47.4% |
| TW | Adr | 26,736 | 17,025 | -36.3% | 196.2 | 130.0 | -33.7% |
| ID | iOS | 13,420 | 11,136 | -17.0% | 60.7 | 50.8 | -16.3% |
| ID | Adr | 134,089 | 94,054 | -29.9% | 155.2 | 160.6 | +3.5% |

### 1.2 Market direction 2025 (Q1→Q4): Total Tracked Apps Downloads — Sensor Tower

| Market | Platform | Market Q1 (3M sum) | Market Q4 (3M sum) | Δ Market | Mazii Δ | Mazii vs Market |
|---|---|---:|---:|---:|---:|:---:|
| VN | iOS | 40,401 | 42,405 | **+5.0%** | -18.6% | ⚠️ Mazii kém hơn market |
| VN | Adr | 75,964 | 57,861 | -23.8% | -11.9% | ✅ Mazii drop ít hơn |
| JP | iOS | 89,341 | 106,802 | **+19.5%** | -20.4% | ⚠️ Market tăng, Mazii giảm |
| JP | Adr | 91,263 | 94,466 | +3.5% | -25.1% | ⚠️ Market tăng, Mazii giảm |
| TW | iOS | 84,584 | 68,238 | -19.3% | **-47.1%** | ⚠️ Mazii drop sâu hơn 2× market |
| TW | Adr | 63,675 | 57,877 | -9.1% | -39.3% | ⚠️ Mazii drop sâu hơn 4× market |
| ID | iOS | 51,660 | 49,914 | -3.4% | -12.6% | ⚠️ Mazii drop sâu hơn |
| ID | Adr | 553,844 | 403,487 | -27.1% | -24.2% | ✅ Mazii drop ít hơn |

**Lưu ý**: "Market" ở đây = tổng download của ~25-57 top apps Sensor Tower track per market×platform, **không phải full market**. Tracked apps coverage là proxy macro direction.

### 1.3 Performance metrics Mazii (CR, ARPPU, Me/Re) YoY Q1

| Market | Platform | CR 25Q1 | CR 26Q1 | ARPPU 25Q1 | ARPPU 26Q1 | Me/Re 25Q1 | Me/Re 26Q1 |
|---|---|---:|---:|---:|---:|---:|---:|
| VN | iOS | 1.99% | 3.06% | 364k | 458k | 17.5% | 14.5% |
| VN | Adr | 1.24% | 1.59% | 393k | 473k | 27.0% | 28.2% |
| JP | iOS | 5.11% | 5.27% | 448k | 475k | 11.4% | 11.7% |
| JP | Adr | 1.32% | 1.13% | 426k | 457k | 26.0% | 30.1% |
| TW | iOS | 3.06% | 3.23% | 457k | 491k | 49.5% | 45.7% |
| TW | Adr | 1.38% | 1.36% | 451k | 478k | 65.6% | 66.3% |
| ID | iOS | 1.97% | 1.57% | 214k | 265k | 7.9% | **81.4%** |
| ID | Adr | 0.34% | 0.48% | 255k | 300k | 42.7% | **61.5%** |

---

## Section 2 — Executive Summary (Diagnosis per Market × Platform)

### Khung diagnosis

**Quy ước phân loại:**
- 🟥 **Mazii issue** — market đi lên/đi ngang, Mazii giảm sâu → nội tại Mazii kém đi
- 🟧 **Market issue + Mazii ride** — market giảm, Mazii giảm tương đương → market direction kéo xuống
- 🟨 **Market issue, Mazii better** — market giảm, Mazii giảm ít hơn → Mazii performance tốt hơn ngành
- 🟩 **Both positive** — market đi lên, Mazii đi lên

### Bảng diagnosis per M×P

| Market | Platform | Phân loại | Mazii Δ Q1→Q4 (DL) | Market Δ Q1→Q4 (DL) | Hypothesis chính | Confidence |
|---|---|---|---:|---:|---|:---:|
| VN | iOS | 🟥 Mazii issue | -18.6% | +5.0% | Market tăng nhưng Mazii giảm → nội tại Mazii VN iOS có vấn đề (cần verify với T4/2026 data) | 🟡 Likely |
| VN | Adr | 🟨 Mazii better | -11.9% | -23.8% | Market shrinking, Mazii giảm ít hơn → relative share gain. Revenue +17.6% YoY → monetization OK | 🟡 Likely |
| JP | iOS | 🟥 Mazii issue | -20.4% | +19.5% | Market tăng mạnh nhưng Mazii giảm → JP iOS có competitive pressure (Migii, MOJi) hoặc nội tại | 🟡 Likely |
| JP | Adr | 🟥 Mazii issue | -25.1% | +3.5% | Tương tự JP iOS — market đi ngang/lên, Mazii giảm sâu | 🟡 Likely |
| TW | iOS | 🟥 Mazii issue (severe) | -47.1% | -19.3% | Cả market + Mazii đều giảm, nhưng Mazii drop sâu **gấp 2.4×** market → nội tại Mazii TW iOS nặng | 🟡 Likely |
| TW | Adr | 🟥 Mazii issue (severe) | -39.3% | -9.1% | Market gần phẳng, Mazii drop gấp **4.3×** market → nội tại Mazii TW Adr nặng nhất | 🟡 Likely |
| ID | iOS | 🟧 Both decline | -12.6% | -3.4% | Cả 2 đều giảm, Mazii drop hơn nhẹ. Mixed signal | ⚠️ Assumption |
| ID | Adr | 🟨 Mazii better | -24.2% | -27.1% | Market shrinking mạnh, Mazii drop ít hơn 3 ppt. Re Q1 26 +3.5% YoY → resilience tốt | 🟡 Likely |

### Tóm tắt diagnosis macro

- **5/8 segments là 🟥 Mazii issue** (VN iOS, JP iOS, JP Adr, TW iOS, TW Adr) → nội tại Mazii kém đi trên 5 segment quan trọng
- **2/8 segments là 🟨 Mazii better** (VN Adr, ID Adr) → relative share gain trong market đang shrink
- **1/8 segments 🟧 mixed** (ID iOS)
- **0/8 là 🟩 win both** — không có segment nào Mazii + market cùng tăng

**Pattern nổi bật:**
- **JP nói chung là vấn đề lớn nhất** (cả 2 platform là 🟥, market đang tăng mà Mazii giảm)
- **TW là vấn đề nội tại nặng nhất** (drop sâu hơn market nhiều lần)
- **VN + ID là điểm sáng tương đối** (relative share gain trong market shrinking)

---

## Section 3 — Detail Report

### 3.1 Top competitors per Market × Platform (Top 10 theo Downloads + Revenue 2025)

**[PLACEHOLDER — shortlist đã save tại `Raw Data/_filtered/market_intel_prep/competitor_shortlist_2025.csv`]**

Mỗi M×P sẽ có bảng:
| Rank | App | Publisher | Downloads 2025 | Revenue 2025 ($) | Mazii relative |
|---|---|---|---:|---:|---|

Sample (JP iOS, illustrative):
| #1 | Migii JLPT | Linh Nguyen | 62,923 | 45,907 | Mazii #2 DL |
| #2 | Mazii | Ghi Nguyen | 60,521 | 56,483 | (self) |
| #3 | 漢字検索 | telethon | 55,076 | 1,696 | low ARPDAU |
| #4 | Todaii | Ghi Nguyen | 42,556 | 38,568 | (Mazii sister) |
| #5 | MOJi辞書 | Krosea | 17,323 | **103,423** | Revenue #1 dù DL #6 |

### 3.2 Per-app monthly trajectory 2025 (Downloads + Revenue)

**[PLACEHOLDER — data saved tại `Raw Data/_filtered/market_intel_prep/all_apps_monthly_2025.csv` (3,259 rows)]**

Mỗi M×P sẽ có bảng monthly per top app cho 2025 → identify:
- App nào tăng mạnh? (vd: MARU TW iOS tăng sao? Aoi Speak TW iOS từ đâu)
- App nào giảm? (giống Mazii hay không)
- New entrant Q4/2025?

### 3.3 Mazii vs Top 3 competitor trajectory per M×P (Downloads)

**[PLACEHOLDER — sẽ vẽ chart line chart per M×P: 12 tháng 2025]**

### 3.4 Mazii share trajectory 2025 (% of tracked market)

**[Already computed — saved tại `Raw Data/_filtered/market_intel_prep/mazii_share_trajectory_2025.csv`]**

Quick stats:
- ID Adr: share 23-28% suốt 2025 (stable)
- JP Adr: share 66% T1 → 42% T12 (lose share)
- JP iOS: share 44% T1 → 36% T12 (lose share)
- TW Adr: 45% T1 → 23% T12 (**lose 22 ppt share**)
- TW iOS: 33% T1 → 19% T12 (**lose 14 ppt share**)
- VN iOS: 158% T1 → 81% T12 (data quality: Mazii > total Sensor Tower tracked, **flag để check**)

### 3.5 Action items per M×P

**[Sẽ fill sau khi Sếp export data Sensor Tower T4/2026]**

---

## Section 4 — Note (Methodology / Caveats / Data Gap)

### Methodology

1. **Mazii BM YoY Q1**: dùng `scripts/extract_bm_period.py --period 2025-01:2025-03` vs `--period 2026-01:2026-03` (apples-to-apples 90 days). T4(01-18)/2026 **chưa được include** trong extract aggregate — file pattern `T4(01-18)_2026.csv` có vẻ không được `extract_bm_period.py` recognize. Cần verify script handling.
2. **Market direction 2025**: aggregate Sensor Tower Market Share data, sum daily → monthly → quarter per M×P. Range data 2024-12-30 → 2026-01-04.
3. **Diagnosis Q1→Q4**: trajectory **trong 2025** (Q1 vs Q4 2025), KHÔNG phải direct compare với 2026 Q1 Mazii. Vì market data 2026 chưa có.
4. **Apps tracked ≠ full market**: Sensor Tower chỉ track top apps (25-57 per M×P). "Market total" là proxy macro trend.

### Data gap

- ❌ Competitor data 2026 Q1 + T4/2026 (Sensor Tower) — **đang chờ Sếp export**
- ⚠️ Mazii BM T4(01-18)/2026 chưa được include trong extract aggregate (file naming issue) — cần verify
- ⚠️ Mazii VN iOS share >100% (158-206% T1-T8/2025): có khả năng Sensor Tower không track Mazii dưới Unified Name khác, hoặc tracked subset của VN iOS không đầy đủ. **Cần verify**.

### Confidence calibration

- **🟡 Likely** cho 5/8 segments Mazii issue diagnosis (4+ data points support: YoY drop Downloads + Market direction divergent + share trajectory)
- **⚠️ Assumption** cho ID iOS (mixed signal, data insufficient)
- **Không có** ⛔ Verified cho diagnosis nào — sẽ upgrade lên Verified khi có data T4/2026 cho competitor apples-to-apples

### Caveats

- VN iOS data quality issue (share >100%) — phải verify trước khi diagnose chính thức
- Mazii share TW iOS Q1=33% → Q4=19% (-14 ppt) có thể bị méo bởi data anomaly trong BM (chưa scan anomaly_scan.py cho TW 2025) — cần check baseline anomalies
- "Re YoY" Mazii VN iOS +28.5% và VN Adr +17.6% là signal mạnh **trong context Downloads giảm** — cần verify CR + ARPPU drive (đã tăng đúng theo bảng 1.3)

---

## Next steps (khi data 2026 competitor về)

1. Re-compute Section 1.2 với 2026 Q1 + T4 actual (thay vì 2025 Q1→Q4 trajectory)
2. Re-rank Section 3.1 với 2026 Q1 data → check competitor mới nổi
3. Lock diagnosis upgrade từ 🟡 Likely → 🟢 Verified (nếu evidence support)
4. Build HTML dashboard interactive (visualizer skill)
5. Fix VN iOS data quality issue (verify Sensor Tower coverage)
6. Run `anomaly_scan.py` cho 2025 BM Mazii baseline trước YoY compare chính thức

---

**Status:** Skeleton ready. Awaiting Sensor Tower export 2026.
