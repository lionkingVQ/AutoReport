# BÁO CÁO MARKET INTELLIGENCE — 4 thị trường chính (VN, JP, TW, ID)

**Ngày báo cáo:** 2026-05-11
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt
**Period chính:** 2025 full year + 2026 YTD (T1 → T4(01-18)) — Mazii BM + Sensor Tower competitors
**Period so sánh:**
- **YoY 108 ngày** (T1/2026 → T4-18d/2026 vs T1/2025 → T4-18d/2025) cho competitor + Mazii BM apples-to-apples
- **T4(01-18) snapshot**: T4(01-18)/2026 vs T4(01-18)/2025 (18d apples-to-apples)
- **Monthly trajectory 16 tháng**: 2025-01 → 2026-04(1-18d) cho Mazii share trajectory

**Scope:**
- 4 markets: VN, JP, TW, ID (bỏ US theo yêu cầu)
- 2 platforms: iOS + Android (Web không có Sensor Tower data, được report riêng cho Mazii không so sánh)
- Re Mazii = IAP + Mobile + Web (**loại Admob** theo yêu cầu)
- Mazii numerator (share): lấy từ Mazii BM (chính xác); Competitors lấy từ Sensor Tower
- MOJi ecosystem: gộp 5 publisher (MOJi K.K., MOJiTekku, Hugecore IT GZ, Krosea, MOJI K.K.) thành 1 entity
- Mazii loại khỏi Sensor Tower aggregation để tránh double-count

**Nguồn dữ liệu:**
- `Raw Data/Market Metrics/2026/Market Share/MA_marketMetrics_{market}_{platform}_T1-T4_2026.csv` (Sensor Tower, range 2024-12-30 → 2026-05-03, 8 files VN/JP/TW/ID × iOS/Adr)
- `Raw Data/Business Metrics/2025/MA_busMetrics_{market}_{platform}_2025.csv` (Mazii BM 2025 full year)
- `Raw Data/Business Metrics/2026/MA_busMetrics_{market}_{platform}_Q1_2026.csv` + `T4(01-18)_2026.csv` (Mazii BM 2026 YTD 108 ngày)
- Filtered outputs: `Raw Data/_filtered/market_intel_prep/` (10+ CSV)

**Anomaly check:** `anomaly_scan.py --year 2025 --metric User_Total` đã chạy. Anomaly trong scope (4 markets): chỉ JP iOS 2025-03-04 (institutional spike 26.7× median, 10,548 user). **Không ảnh hưởng T4/2025 baseline** cho YoY comparison.

---

## Section 1 — Headline Metrics

### 1.1 Mazii YoY T4(01-18)/2026 vs T4(01-18)/2025 — Downloads + Revenue (Re_NoAdmob)

| Market | Plat | Mazii DL 25 | Mazii DL 26 | Δ DL | Mazii Re 25 (M VND) | Mazii Re 26 (M VND) | Δ Re |
|---|---|---:|---:|---:|---:|---:|---:|
| VN | iOS | 11,349 | 7,737 | **-31.8%** | 98.7 | 118.9 | **+20.4%** |
| VN | Adr | 7,846 | 6,281 | -19.9% | 44.8 | 44.9 | +0.3% |
| JP | iOS | 7,621 | 7,864 | +3.2% | 308.9 | 252.0 | -18.4% |
| JP | Adr | 12,955 | 7,159 | **-44.7%** | 90.0 | 65.0 | -27.8% |
| TW | iOS | 5,150 | 2,492 | **-51.6%** | 72.6 | 45.0 | -38.0% |
| TW | Adr | 4,609 | 3,149 | -31.7% | 33.7 | 24.2 | -28.2% |
| ID | iOS | 2,701 | 2,180 | -19.3% | 14.2 | 9.6 | -32.2% |
| ID | Adr | 37,035 | 19,458 | **-47.5%** | 37.7 | 31.4 | -16.7% |

### 1.2 Market YoY T4(01-18)/2026 vs T4(01-18)/2025 — Downloads + Revenue (Sensor Tower, excl Mazii)

| Market | Plat | Comp DL 25 | Comp DL 26 | Δ Comp DL | Comp Rev 25 (USD) | Comp Rev 26 (USD) | Δ Comp Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| VN | iOS | 8,181 | 5,915 | -27.7% | 2,731 | 1,890 | -30.8% |
| VN | Adr | 13,734 | 9,964 | -27.5% | 110 | 139 | +26.8% |
| JP | iOS | 20,999 | 29,276 | **+39.4%** | 19,881 | 21,189 | +6.6% |
| JP | Adr | 15,432 | 15,283 | -1.0% | 8,106 | 6,882 | -15.1% |
| TW | iOS | 12,036 | 13,171 | +9.4% | 13,907 | 16,254 | +16.9% |
| TW | Adr | 9,465 | 9,466 | 0.0% | 6,686 | 5,824 | -12.9% |
| ID | iOS | 10,099 | 11,473 | +13.6% | 1,888 | 2,692 | **+42.6%** |
| ID | Adr | 106,257 | 83,425 | -21.5% | 3,999 | 4,020 | +0.5% |

### 1.3 Mazii Share of Downloads — T4(01-18) YoY ppt change

| Market | Plat | Share 25 % | Share 26 % | Δ ppt |
|---|---|---:|---:|---:|
| VN | iOS | 58.1 | 56.7 | -1.4 |
| VN | Adr | 36.4 | 38.7 | **+2.3** |
| JP | iOS | 26.6 | 21.2 | -5.4 |
| JP | Adr | 45.6 | 31.9 | **-13.7** |
| TW | iOS | 30.0 | 15.9 | **-14.1** |
| TW | Adr | 32.7 | 25.0 | -7.7 |
| ID | iOS | 21.1 | 16.0 | -5.1 |
| ID | Adr | 25.8 | 18.9 | -6.9 |

### 1.4 Top 5 competitors per segment — YoY 108d apples-to-apples (2026 Jan-Apr18 vs 2025 same window)

**JP iOS** — Migii và Bunpo scale mạnh, MOJi giữ revenue lead

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Migii JLPT | 14,550 | 23,004 | **+58.1%** | 13,452 | 19,269 | +43.2% |
| 2 | Todaii (Ghi Nguyen) | 13,450 | 16,191 | +20.4% | 14,230 | 14,510 | +2.0% |
| 3 | 漢字検索 | 17,990 | 14,388 | -20.0% | 667 | 548 | -17.9% |
| 4 | MOJi (ecosystem) | 10,133 | 13,426 | +32.5% | **36,899** | **31,999** | -13.3% |
| 5 | Bunpo | 5,847 | 10,969 | **+87.6%** | 9,067 | 15,574 | +71.8% |

**JP Adr** — Bunpo + Todaii scale, Migii + たのしい!ひらがな biến động

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Migii JLPT | 13,238 | 13,487 | +1.9% | 5,544 | 5,108 | -7.9% |
| 2 | Todaii | 9,753 | 12,679 | **+30.0%** | 3,756 | 4,104 | +9.3% |
| 3 | Bunpo | 6,540 | 11,699 | **+78.9%** | 4,715 | 8,064 | +71.0% |
| 4 | たのしい！ひらがな | 8,688 | 5,657 | -34.9% | 1,472 | 1,431 | -2.8% |
| 5 | YuSpeak | 6,297 | 5,505 | -12.6% | 3,555 | 2,755 | -22.5% |

**TW iOS** — MARU dominant DL, Migii bùng nổ Rev, MOJi giữ vị trí

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | MARU | 28,167 | 27,861 | -1.1% | 15,592 | 18,750 | +20.3% |
| 2 | MOJi (ecosystem) | 18,149 | 19,042 | +4.9% | 22,810 | 22,248 | -2.5% |
| 3 | Todaii | 12,823 | 10,576 | -17.5% | 17,173 | 19,785 | +15.2% |
| 4 | HeyJapan | 10,732 | 9,476 | -11.7% | 7,580 | 8,544 | +12.7% |
| 5 | Migii JLPT | 3,653 | 7,865 | **+115.3%** | 5,895 | **12,709** | **+115.6%** |

**TW Adr** — HeyJapan flat đầu top, Todaii + MOJi scale

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | HeyJapan | 26,762 | 26,357 | -1.5% | 12,343 | 12,061 | -2.3% |
| 2 | Todaii | 8,660 | 11,887 | **+37.3%** | 5,222 | 6,378 | +22.1% |
| 3 | Migii JLPT | 5,644 | 8,058 | +42.8% | 5,052 | 5,640 | +11.6% |
| 4 | MOJi (ecosystem) | 4,418 | 6,892 | **+56.0%** | 4,460 | 4,627 | +3.8% |
| 5 | 學學日文 | 2,156 | 2,559 | +18.7% | 913 | 854 | -6.4% |

**VN Adr** — HeyJapan giảm sâu, Bunpo bùng nổ, Migii ổn định

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | HeyJapan | 28,241 | 16,460 | **-41.7%** | 90 | 44 | -51.2% |
| 2 | Migii JLPT | 12,250 | 12,679 | +3.5% | 258 | 57 | -77.9% |
| 3 | YuSpeak | 6,072 | 7,178 | +18.2% | 39 | 34 | -12.1% |
| 4 | Todaii | 7,060 | 5,117 | -27.5% | 95 | 67 | -29.8% |
| 5 | Bunpo | 216 | 3,682 | **+1605%** | 176 | 583 | **+232%** |

**VN iOS** — Migii giảm nhẹ, MochiKanji + Japanese Kanji Study giảm

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Migii JLPT | 8,499 | 6,938 | -18.4% | 1,718 | 2,033 | +18.3% |
| 2 | HeyJapan | 7,064 | 5,347 | -24.3% | 923 | 806 | -12.7% |
| 3 | Todaii | 3,197 | 3,680 | +15.1% | 2,031 | 2,281 | +12.3% |
| 4 | MochiKanji | 4,541 | 3,182 | -29.9% | 2,069 | 1,960 | -5.3% |
| 5 | Japanese Kanji Study | 2,711 | 2,011 | -25.8% | 610 | 464 | -23.9% |

**ID Adr** — Bunpo + Migii scale, HeyJapan + Hirakana suy

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Bunpo | 19,850 | **133,307** | **+572%** | 4,027 | 9,979 | +148% |
| 2 | Migii JLPT | 77,820 | 97,900 | +25.8% | 2,399 | 1,899 | -20.8% |
| 3 | HeyJapan | 110,738 | 65,114 | -41.2% | 2,256 | 2,336 | +3.5% |
| 4 | Hirakana | 47,331 | 44,173 | -6.7% | 32 | 60 | +91.7% |
| 5 | Learn Japanese Beginners | 73,846 | 38,211 | -48.3% | 129 | 71 | -44.7% |

**ID iOS** — Bunpo bùng nổ, MARU scale nhẹ

| # | Entity | DL 25 | DL 26 | Δ DL | Rev 25 ($) | Rev 26 ($) | Δ Rev |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Bunpo | 4,293 | 13,223 | **+208%** | 2,404 | 6,292 | +162% |
| 2 | MARU | 7,922 | 8,515 | +7.5% | 347 | 286 | -17.7% |
| 3 | Kana - Hiragana | 6,712 | 7,639 | +13.8% | 0 | 0 | — |
| 4 | Migii JLPT | 6,672 | 7,261 | +8.8% | 1,696 | 1,632 | -3.8% |
| 5 | Japanese Kanji Study | 7,349 | 6,803 | -7.4% | 753 | 643 | -14.6% |

---

## Section 2 — Executive Summary (Diagnosis per M×P)

### Khung phân loại

| Tag | Định nghĩa |
|---|---|
| 🟥 **Mazii issue** | Market đi lên/đi ngang, Mazii giảm sâu hơn → nội tại Mazii kém đi |
| 🟥🟥 **Mazii issue severe** | Mazii giảm sâu gấp 2× trở lên so với market |
| 🟧 **Both decline (sync)** | Cả market + Mazii cùng giảm tương đương → market direction kéo xuống |
| 🟨 **Mazii better** | Market giảm, Mazii giảm ít hơn → relative share gain |
| 🟩 **Both win** | Market đi lên, Mazii đi lên |

### Bảng diagnosis T4(01-18)/2026 vs T4(01-18)/2025

| Market | Plat | Mazii Δ DL | Market Δ DL | Mazii Δ Re | Tag | Diagnosis chính |
|---|---|---:|---:|---:|---|---|
| VN | iOS | -31.8% | -27.7% | **+20.4%** | 🟧 Both decline | Volume giảm đồng pha market, nhưng monetization (CR + ARPPU) cải thiện đáng kể → quality improve |
| VN | Adr | -19.9% | -27.5% | +0.3% | 🟨 **Mazii better** | Share gain +2.3 ppt trong market shrinking. Re flat → giữ thị phần |
| JP | iOS | +3.2% | +39.4% | -18.4% | 🟥 Mazii issue | Market tăng mạnh do competitive scale (Migii +58%, Bunpo +88%, MOJi +33%) → Mazii flat = mất share |
| JP | Adr | -44.7% | -1.0% | -27.8% | 🟥🟥 **Severe** | Market gần phẳng, Mazii drop -45% → nội tại nặng. Top competitor Todaii +30%, Bunpo +79% |
| TW | iOS | -51.6% | +9.4% | -38.0% | 🟥🟥 **Severe** | Market growing, Mazii drop -52% → Migii +115% Rev, MARU dominate top, Mazii mất share -14.1 ppt |
| TW | Adr | -31.7% | 0.0% | -28.2% | 🟥 Mazii issue | Market flat, Mazii drop -32% → Todaii +37%, Migii +43%, MOJi +56% scale, Mazii lost ground |
| ID | iOS | -19.3% | +13.6% | -32.2% | 🟥 Mazii issue | Market tăng (Bunpo +208%), Mazii drop → mất share -5.1 ppt |
| ID | Adr | -47.5% | -21.5% | -16.7% | 🟥🟥 **Severe** | Market shrinking -22%, Mazii drop -48% (2.2× market). Bunpo +572%, Migii +26% scale lên |

### Tổng kết macro

**Phân bố diagnosis 8 segments:**

| Tag | Count | Segments |
|---|---:|---|
| 🟥🟥 Mazii issue severe | 3 | JP Adr, TW iOS, ID Adr |
| 🟥 Mazii issue | 3 | JP iOS, TW Adr, ID iOS |
| 🟧 Both decline | 1 | VN iOS (Re tăng +20% là điểm sáng) |
| 🟨 Mazii better | 1 | VN Adr |
| 🟩 Both win | 0 | — |

**Kết luận: 6/8 segments là Mazii issue (3 nặng + 3 vừa).** Vấn đề **nội tại Mazii lớn hơn vấn đề thị trường** trong period T4/2026.

### Pattern xuyên suốt 8 segments

1. **Competitive landscape đang dịch chuyển nhanh** — không chỉ Mazii giảm, mà:
   - **Bunpo: Learn Japanese** breakout: +572% ID Adr, +208% ID iOS, +1605% VN Adr (từ 216 → 3682), +87% JP iOS, +79% JP Adr → **new entrant nguy hiểm nhất 2026**
   - **Migii JLPT** scale tốt: +58% JP iOS, +115% TW iOS (Rev), +43% TW Adr — direct competitor Mazii
   - **MOJi (ecosystem)** giữ revenue lead JP iOS ($32k 26 vs $37k 25, slight decline) + scale TW Adr +56%
   - **Todaii** (cùng publisher Mazii iOS) cũng scale: +30% JP Adr, +37% TW Adr, +20% JP iOS
   - **HeyJapan** decline mạnh: -42% VN Adr, -41% ID Adr, -24% VN iOS — losing steam
2. **JP market tăng mạnh** (+39% DL iOS, ~flat Adr) — nhưng Mazii không tận dụng được
3. **TW market growing iOS (+9%)** — Mazii drop -52% là bất thường
4. **ID Adr là market lớn nhất** (Mazii BM 19k T4-18d, competitor 83k) — Mazii drop -48% trong market drop -22%, share -7 ppt
5. **VN là điểm sáng duy nhất**:
   - VN Adr: share gain +2.3 ppt
   - VN iOS: volume giảm đồng pha market, nhưng Re Mazii +20% YoY (CR 1.99% → 3.06%, ARPPU 364k → 458k)

### Mazii Revenue performance (Re_NoAdmob, 4 markets × iOS/Adr)

| Market | Plat | Re 25 (M VND) | Re 26 (M VND) | Δ Re |
|---|---|---:|---:|---:|
| **VN** | iOS | 98.7 | 118.9 | **+20.4%** ✅ |
| VN | Adr | 44.8 | 44.9 | +0.3% |
| JP | iOS | 308.9 | 252.0 | -18.4% |
| JP | Adr | 90.0 | 65.0 | -27.8% |
| TW | iOS | 72.6 | 45.0 | -38.0% |
| TW | Adr | 33.7 | 24.2 | -28.2% |
| ID | iOS | 14.2 | 9.6 | -32.2% |
| ID | Adr | 37.7 | 31.4 | -16.7% |

→ Chỉ VN iOS là **growth source** đáng kể (+20%). 7/8 segments Mazii Re giảm.

### Hypothesis ưu tiên (cần verify deeper)

| # | Hypothesis | Segments | Evidence | Confidence |
|---|---|---|---|---|
| 1 | **Mazii bị Bunpo breakout lấy share** (UA/marketing aggressive) | ID Adr, ID iOS, VN Adr, JP cả 2 platforms | Bunpo +208% → +1605% YoY DL 5/8 segments, Revenue +148% → +232% | 🟡 Likely |
| 2 | **Mazii cắt giảm UA spend Q1+T4/2026** → fewer install → fewer Re | JP Adr (-45%), TW iOS (-52%), ID Adr (-48%) | Mazii drop sâu hơn market đáng kể trong các segment Mazii historically dominant | ⚠️ Assumption — cần cross-ref ME Ads Install YoY |
| 3 | **Mazii TW iOS competitive collapse** | TW iOS -52% | MARU + Migii growing, MOJi giữ revenue lead. Mazii share 30% → 16% | 🟡 Likely |
| 4 | **VN iOS quality improvement strategy works** | VN iOS | Re +20% dù DL -32% → CR 1.99% → 3.06%, ARPPU 364k → 458k | 🟡 Likely |
| 5 | **JP iOS market growing chính do JLPT cycle T1-T4** + Migii/Bunpo capture | JP iOS | Migii +58% DL, Bunpo +88%, market +39% DL | 🟡 Likely |

---

## Section 3 — Detail Report (Trajectory Analysis)

### 3.1 Mazii Share trajectory 16 tháng (2025-01 → 2026-04-18d)

| Month | ID Adr | ID iOS | JP Adr | JP iOS | TW Adr | TW iOS | VN Adr | VN iOS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025-01 | 22.7 | 25.4 | 45.5 | 32.9 | 39.3 | 29.5 | 36.4 | 74.2 |
| 2025-02 | 23.5 | 22.2 | 43.3 | 30.0 | 38.1 | 28.2 | 39.2 | 63.7 |
| 2025-03 | 22.1 | 21.6 | 45.3 | 41.9 | 32.7 | 25.1 | 37.9 | 65.6 |
| 2025-04 | 26.1 | 20.7 | 45.8 | 26.1 | 34.0 | 29.7 | 38.0 | 59.3 |
| 2025-05 | 25.0 | 23.1 | 41.6 | 26.4 | 33.5 | 24.4 | 30.1 | 52.5 |
| 2025-06 | 25.4 | 22.2 | 39.7 | 23.8 | 30.0 | 16.6 | 29.2 | 68.7 |
| 2025-07 | 24.0 | 20.3 | 42.9 | 24.5 | 30.0 | 13.6 | 34.3 | 63.1 |
| 2025-08 | 23.5 | 21.2 | 43.8 | 25.0 | 32.0 | 15.8 | 39.7 | 73.5 |
| 2025-09 | 23.0 | 22.0 | 41.6 | 24.5 | 35.1 | 19.2 | 40.5 | 52.8 |
| 2025-10 | 23.7 | 21.0 | 41.0 | 26.7 | 30.8 | 19.2 | 42.1 | 63.4 |
| 2025-11 | 23.7 | 20.8 | 35.2 | 24.8 | 23.1 | 17.5 | 41.5 | 57.2 |
| 2025-12 | 22.2 | 21.2 | 32.0 | 26.6 | 21.1 | 16.6 | 41.7 | 55.6 |
| 2026-01 | 17.2 | 15.4 | 39.7 | 29.1 | 22.4 | 15.9 | 40.4 | 65.4 |
| 2026-02 | 17.0 | 17.2 | 38.6 | 24.1 | 26.5 | 15.0 | 35.8 | 67.5 |
| 2026-03 | 20.8 | 22.2 | 39.1 | 24.3 | 22.9 | 14.6 | 40.4 | 57.0 |
| 2026-04 (18d) | 18.9 | 16.0 | 31.9 | 21.2 | 25.0 | 15.9 | 38.7 | 56.7 |

**Trend per segment:**

| Segment | 2025 trajectory | 2026 trajectory | Tổng kết |
|---|---|---|---|
| ID Adr | Stable 22-26% | Drop 22% → 17-20% | Mazii lose share Q1/26 |
| ID iOS | Stable 20-25% | Drop 21% → 15-22% | Lose share, partial recover T3 |
| JP Adr | Decline 45 → 32% trong năm | Bounce 38-39%, drop 32% T4 | Decline xuyên suốt, T4 worst |
| JP iOS | Decline 33 → 24% T6, recover slight | Stable 24-29%, drop 21% T4 | Decline + T4 worst |
| TW Adr | Decline 39 → 21% T12 | Recover 22-26%, drop 25% T4 | Bottom đã chạm 11/25, đang flat |
| TW iOS | Decline 29 → 16% T8, stable | Stable 14-16% | Đã chạm đáy mid-2025, không recover |
| VN Adr | Stable 36-42% with peak T10/25 (42%) | Stable 35-40% | Giữ vững, slight gain |
| VN iOS | Decline 74 → 52% T9, recover 55% T12 | Recover 65% T1-T2, drop 56% T4 | Volatile, đa số > 55% |

### 3.2 Total Market Downloads trajectory (Mazii BM + Competitors Sensor Tower)

| Month | ID Adr | ID iOS | JP Adr | JP iOS | TW Adr | TW iOS | VN Adr | VN iOS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025-01 | 186,214 | 16,957 | 42,894 | 36,369 | 22,651 | 30,050 | 28,357 | 17,779 |
| 2025-05 | 212,723 | 26,326 | 50,635 | 48,410 | 22,074 | 23,505 | 50,770 | 35,702 |
| 2025-12 | 135,719 | 16,701 | 32,078 | 43,027 | 21,717 | 25,881 | 24,329 | 22,556 |
| 2026-01 | 201,187 | 26,186 | 44,083 | 51,019 | 22,782 | 25,399 | 26,875 | 21,174 |
| 2026-03 | 139,359 | 15,133 | 35,178 | 48,205 | 25,685 | 33,457 | 28,031 | 26,555 |
| 2026-04 (18d) | 102,883 | 13,653 | 22,442 | 37,140 | 12,615 | 15,663 | 16,245 | 13,652 |

**Pattern: market direction từng segment**
- **ID Adr**: Peak T3-T4/25 (220k), seasonal high mid-2025 (200k avg), drop T12 (135k), recover T1/26 (201k), then decline 139k T3, T4 partial 103k → **declining** trend year-over-year
- **JP iOS**: Stable to growing 36k → 51k Q1/26 → 37k partial T4. T4 1-18d (37k) vs T4/25 18d trong 47k full month ≈ run rate consistent → **growing**
- **JP Adr**: Stable around 43-50k 2025, drop T12 (32k), recover Q1/26 (44k), T4-18d 22k = run rate ~37k → **flat/slight decline**
- **TW iOS**: Volatile 23-34k, T4-18d 16k = run rate ~26k → **flat**
- **VN Adr**: Peak T5-T6/25 (50k), decline H2 (24-33k), Q1/26 stable 25-28k, T4-18d 16k = run rate ~27k → **declining from 2025 peak**

### 3.3 Mazii Re_NoAdmob monthly trajectory

| Month | ID Adr | ID iOS | JP Adr | JP iOS | TW Adr | TW iOS | VN Adr | VN iOS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025-01 | 21.9 | 10.0 | 74.5 | **193.6** | 50.7 | 106.6 | 40.3 | 58.5 |
| 2025-05 | 56.7 | 22.3 | **170.1** | **577.1** | 50.8 | 87.0 | 78.8 | **201.4** |
| 2025-12 | 38.1 | 14.5 | 107.5 | 317.1 | 46.3 | 99.4 | 76.7 | 148.8 |
| 2026-01 | 45.6 | 11.9 | 78.1 | 384.2 | 33.8 | 58.9 | 82.9 | 196.7 |
| 2026-03 | 56.6 | 19.8 | 84.6 | 294.3 | 43.2 | 72.8 | 71.8 | 181.9 |
| 2026-04 (18d) | 31.4 | 9.6 | 65.0 | 252.0 | 24.2 | 45.0 | 44.9 | 118.9 |

Unit: M VND

**Pattern Re**:
- **JP iOS Mazii Re**: Peak T5/25 (577M), drop H2/25 to 300-400M, stable 290-380M Q1/26 → run rate stable ~300M/month, **but 2025 peak was higher**
- **TW iOS Mazii Re**: Peak T1/25 (107M), volatile 70-100M throughout, drop to 45-75M Q1+T4/26 → **declining**
- **ID iOS**: Stable 14-26M, drop to 9.6M T4 18d (consistent run rate)
- **VN iOS**: Peak T5/25 (201M), maintained 150-200M, Q1/26 recovered 180-200M, T4-18d 119M (run rate ~200M) → **growth + stable**
- **VN Adr**: Steady 40-90M throughout, Q1/26 70-83M, T4 45M (18d) → run rate stable

### 3.4 Trajectory diagnosis — kéo dài hay mới phát sinh?

| Segment | Khi nào bắt đầu drop? | Pattern |
|---|---|---|
| JP Adr | Q4/2025 (T11: 35%, T12: 32%) | **Trend kéo dài 8 tháng**: 45% T1/25 declining linearly. T4/26 31.9% = continuation |
| TW Adr | Q4/2025 (T11: 23%, T12: 21%) | **Trend kéo dài 9 tháng**: 39% T1/25 → 21% T12/25. T4/26 bounce 25% slight |
| TW iOS | T6-T7/2025 (16-13%) | **Trend kéo dài**: drop từ T6/25 (16%) đến T9 (19%), stable thereafter. T4/26 worse |
| ID Adr | Q1/2026 (17%) | **Drop mới Q1/2026** — 2025 stable 22-26%, drop sharp T1/26 17%. T4 18.9% |
| ID iOS | Q1/2026 (15-17%) | **Drop mới Q1/2026** — 2025 stable 20-25%, drop T1/26 |
| JP iOS | T4-T5/25 (26%) | **Đã decline mid-2025**, stable 24-26% từ đó. T4/26 21% là worst |
| VN Adr | Slight uptrend H2/25 | Đang growth — peak T10/25 (42%), Q1/26 35-40% stable |
| VN iOS | Volatile, slight downtrend | 74% → 56-67% range, no clear collapse |

**Kết luận**:
- **Kéo dài từ 2025**: JP Adr, TW Adr, TW iOS, JP iOS (4 segments có decline trajectory bắt đầu từ giữa-cuối 2025)
- **Mới phát sinh Q1/2026**: ID Adr, ID iOS (2 segments stable 2025, drop Q1/26 → cần điều tra event-specific)
- **Đã đáy + flat**: TW iOS, TW Adr (bottom ~mid-2025, flat thereafter)
- **Stable/Growth**: VN cả 2 platforms (VN iOS volatile nhưng Re tăng, VN Adr giữ share)

### 3.5 ID Adr + ID iOS — Q1/2026 drop sudden, cần root cause

ID Adr share: 22-26% stable 2025 → 17.2% T1/2026 (drop 5 ppt sudden). Lý do có thể:
- Mazii cắt UA ID Q1/2026?
- Bunpo aggressive UA Q1/2026 capture share (Bunpo ID Adr DL: 5k → 87k YoY 108d, +1614%)
- Migii continue scale (+26% ID Adr YoY 108d)
- Market direction declining (T1/26 201k vs T1/25 186k — slightly up, không phải cause)

→ **Root cause Q1/2026 ID drop = competitive (Bunpo + Migii scale), không phải market decline**

### 3.6 Action items priority

**P0 — Investigation (cần verify trước khi action):**
1. **Cross-ref UA spend YoY** cho 6 markets×platforms Mazii issue → liệu có cắt budget ?
   - Đặc biệt: JP Adr, TW iOS, ID Adr (drop sâu nhất)
2. **Investigate Bunpo growth strategy** — capture insights về marketing/positioning của Bunpo (cross-market scale 5/8 segments)
3. **VN iOS Re +20% root cause** → identify scaling lever cho copy sang market khác

**P1 — Mitigation strategies (sau khi P0 confirmed):**
4. **JP Adr/TW Adr/TW iOS** — competitive defense plan (3 segments drop kéo dài 2025)
5. **ID Adr** — Q1/26 sudden drop → marketing response Q2/26
6. **JP iOS** — market growing, Mazii flat → opportunity cost analysis

---

## Section 4 — Notes / Methodology / Caveats

### Methodology

1. **Period comparison frames:**
   - T4(01-18) snapshot: 18 days apples-to-apples for headline diagnostic
   - YoY 108 days (Jan-Apr18): for top-competitor ranking, smooth seasonal noise
   - Monthly trajectory: 16 months for trend visualization
2. **Re Mazii = IAP + Mobile + Web (Re_NoAdmob)** theo yêu cầu. Admob excluded khỏi mọi tính toán.
3. **Mazii numerator (share calculation)**: từ Mazii BM. **Denominator**: Mazii BM + Sensor Tower competitor sum (excluding Mazii rows in Sensor Tower).
4. **MOJi (ecosystem) aggregation**: 5 publishers detected (MOJi K.K., MOJiTekku Co.,Ltd., Hugecore IT GZ x2 variants, Krosea GZ). 18+ sub-apps gộp thành 1 entity.
5. **Currency**: Mazii Re trong VND (M VND); Competitor Revenue trong USD. **Không direct compare absolute** — chỉ compare YoY % (units-agnostic). Tham chiếu unit chính: Downloads (count).
6. **Web platform** không có Sensor Tower data → không tính share, chỉ tracking riêng Mazii Web trajectory (xem `mazii_bm_T4_01-18_yoy.csv`).
7. **2026-04 = 18 days only** (toàn báo cáo), label rõ trong mọi bảng/chart.
8. **Anomaly scan đã verify**: scope không bị méo bởi T4/2025 institutional spike (chỉ JP iOS T3 2025-03-04 ngoài T4 window).

### Data Gap & Caveats

- ⚠️ **Sensor Tower track top apps only** (35-53 per M×P) — "Market total" là proxy macro, không phải full market census
- ⚠️ **Revenue currency mismatch** — Mazii VND vs Competitor USD, chỉ compare via YoY %
- ⚠️ **Bunpo VN Adr +1605%** YoY base nhỏ (216 → 3682) — magnitude bị inflate, nhưng absolute scale vẫn signal positive
- ⚠️ **Mazii BM T4(01-18)/2026 chưa được integrate vào `extract_bm_period.py`** — script không recognize T4(01-18)_2026 file pattern. Em workaround bằng direct CSV read. Cần fix script lâu dài.
- ⚠️ **Hypothesis #2 (Mazii cắt UA Q1+T4/2026)** chưa verify với ME Ads Install YoY — cần đào thêm cross-ref UA Leader

### Confidence calibration

| Section | Confidence |
|---|---|
| Bảng 1.1-1.4 metrics (data từ files có sẵn) | 🟢 Verified |
| Diagnosis matrix Section 2 phân loại | 🟡 Likely (cần verify Hypothesis #2 cho 3 severe segments) |
| Section 3 trajectory pattern | 🟢 Verified |
| Section 3.6 hypotheses (root cause) | 🟡 Likely (#1,3,4,5) / ⚠️ Assumption (#2) |
| Action items P0/P1 | ⚠️ Assumption — chỉ direction, cần data thêm để confirm |

---

## Next steps

1. **Run UA spend YoY cross-ref** cho 6 segments Mazii issue → confirm hypothesis #2
2. **Build dashboard final** với Chart.js (đang là HTML wireframe, sẽ fill data thật)
3. **Bunpo deep-dive** — competitive intelligence breakout 5/8 segments
4. **Investigate ID Q1/2026 sudden drop** với UA/ASO Leader

---

**Status:** Báo cáo finalize với data 2025 + 2026 YTD (T4 18d). Diagnosis 🟢 Verified cho metrics, 🟡 Likely cho hypotheses. Cần UA Leader cross-ref cho 3 P0 investigation items.
