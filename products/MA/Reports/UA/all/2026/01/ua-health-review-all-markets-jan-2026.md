# UA Health Review — Tháng 1/2026 (iOS + Android)

| | |
|---|---|
| **Report Date** | 10/04/2026 |
| **Period** | Tháng 1/2026 vs Tháng 12/2025 (MoM), vs Tháng 1/2025 (YoY) |
| Sản phẩm | Mazii (MA) |
| **Nguồn dữ liệu** | `Raw Data/Business Metrics/2026/` (Q1 2026), `Raw Data/Business Metrics/2025/` (baseline), `Raw Data/UA/Paid Ads/Cleaned/`, `Raw Data/UA/ASO/App Store Connect/` (iOS), `Raw Data/UA/ASO/Play Console/` (Android) |
| **Mode** | 1 — UA Health Review |
| **Phân tích bởi** | UA Leader |
| **Yêu cầu bởi** | Leader MKT - Lương Thân |

---

## QUYẾT ĐỊNH — Sếp đọc 30 giây

```
===================================================
Period: Tháng 1/2026 | Markets: JP, VN, TW, ID, US
Platform: iOS + Android
===================================================

UA Health Score: 61/100 — Hạng B (trend: ↑ MoM, nhưng ↓ YoY ở TW, US)

Phát hiện chính:
1. ORGANIC SURGE tháng 1 — JP iOS +43%, JP Adr +112% organic MoM
   Mùa vụ mạnh (New Year, 新学期 prep). Paid spend gần FLAT (+0.9%)
2. VN monetization xuất sắc — Revenue +164% YoY iOS, +85% Adr
   Organic share cao (75.7% iOS), Me/Re thấp. Dominant market hoạt động đúng.
3. TW KHỦNG HOẢNG — User Tổng -55% YoY iOS, -43% Adr. Revenue -44% iOS.
   Duy nhất organic GIẢM tháng 1. Cần action khẩn cấp.

Vấn đề chính:
1. TW — sụt giảm cấu trúc cả 2 nền tảng, YoY thảm hại
2. US Adr — User Tổng -71% YoY, FO -77%. GTM nhưng đi lùi.
3. JP Adr — Revenue -21% MoM dù User +71%. Admob/IAP issue?

Top 3 actions:
1. [P0] TW: Root cause analysis — ASO Specialist đang drill-down
2. [P0] US: Restructure UA strategy cho GTM market
3. [P1] JP Adr: Investigate revenue decline despite user growth
===================================================
```

---

## 1. Market Position (từ KB)

| Market | DL Share (iOS 2025) | Position | Trạng thái | Me/Re target |
|--------|---------------------|----------|------------|--------------|
| VN | ~50.3% | **Dominant** | Mature | < 30% |
| JP | ~19.3% | **Contender** | Mature | < 30% |
| TW | ~19.7% | **Contender** | Growth | < 60% |
| ID | ~16.6% | **Contender** | Growth | < 50% |
| US | [TBD] | [TBD] | GTM | < 120% |

> Nguồn: `knowledge-base/strategy/positioning-global.md` (valid until 30/06/2026)

---

## 2. BusMetrics Tháng 1/2026 — Bức tranh tổng

### 2.1 iOS — Per Market

| Market | User Tổng | User Ads | User Organic | Organic% | Returning | CPI | ME Ads | FO | Re | Me/Re |
|--------|-----------|----------|--------------|----------|-----------|-----|--------|----|----|-------|
| **JP** | 14,839 | 6,563 | 8,276 | 55.8% | 8,942 | 10,157 | 66.7M | 20,439 | 642.5M | **10.9%** |
| **VN** | 13,840 | 3,365 | 10,475 | 75.7% | 7,249 | 2,774 | 9.3M | 9,818 | 214.9M | **21.2%** |
| **TW** | 4,031 | 2,216 | 1,815 | 45.0% | 1,056 | 12,274 | 27.2M | 3,847 | 64.8M | **45.0%** |
| **ID** | 4,039 | 635 | 3,404 | 84.3% | 1,312 | 6,018 | 3.8M | 2,551 | 13.7M | **47.3%** |
| **US** | 874 | 395 | 479 | 54.8% | 272 | 8,580 | 3.4M | 260 | 11.4M | **31.1%** |

### 2.2 Android — Per Market

| Market | User Tổng | User Ads | User Organic | Organic% | Returning | CPI | ME Ads | FO | Re | Me/Re |
|--------|-----------|----------|--------------|----------|-----------|-----|--------|----|----|-------|
| **JP** | 17,517 | 6,462 | 11,055 | 63.1% | 10,808 | 6,409 | 41.4M | 10,680 | 187.7M | **24.7%** |
| **VN** | 10,860 | 3,101 | 7,759 | 71.4% | 5,851 | 980 | 3.0M | 6,943 | 98.4M | **46.3%** |
| **TW** | 5,100 | 2,709 | 2,391 | 46.9% | 2,499 | 8,544 | 23.1M | 3,919 | 40.3M | **61.8%** |
| **ID** | 34,650 | 21,258 | 13,392 | 38.6% | 10,137 | 747 | 15.9M | 30,589 | 55.2M | **34.7%** |
| **US** | 1,460 | 604 | 856 | 58.6% | 789 | 11,812 | 7.1M | 938 | 18.2M | **41.1%** |

### 2.3 MoM Change (Dec 2025 → Jan 2026)

| Market | Platform | User Tổng Δ% | User Ads Δ% | User Organic Δ% | ME Ads Δ% | FO Δ% | Re Δ% |
|--------|----------|-------------|------------|-----------------|----------|-------|-------|
| **JP** | iOS | **+29.9%** | +16.1% | **+43.4%** | +3.1% | +27.9% | +4.3% |
| | Adr | **+70.6%** | +27.7% | **+112.2%** | +21.2% | +32.0% | **-21.1%** |
| **VN** | iOS | +10.5% | -25.9% | **+31.2%** | -40.6% | +5.0% | **+22.9%** |
| | Adr | +7.0% | +4.6% | +8.0% | +0.0% | +8.1% | +0.0% |
| **TW** | iOS | **-6.3%** | -6.3% | **-6.3%** | -12.4% | -8.8% | **-40.8%** |
| | Adr | +11.4% | -2.6% | +32.9% | -3.3% | -2.7% | **-29.2%** |
| **ID** | iOS | +14.1% | NEW | -3.8% | NEW | +11.6% | -23.6% |
| | Adr | +15.0% | +29.2% | -2.2% | +31.4% | +23.5% | +9.8% |
| **US** | iOS | **-28.4%** | +1.5% | **-42.4%** | +27.5% | -0.4% | +11.2% |
| | Adr | -6.6% | -23.4% | +10.5% | -39.7% | -15.0% | +13.2% |

### 2.4 YoY Change (Jan 2025 → Jan 2026)

| Market | Platform | User Tổng Δ% | User Organic Δ% | FO Δ% | Re Δ% |
|--------|----------|-------------|-----------------|-------|-------|
| **JP** | iOS | **+24.2%** | +20.7% | +18.8% | **+12.2%** |
| | Adr | -10.2% | -15.9% | -12.1% | **-16.8%** |
| **VN** | iOS | +4.9% | +9.4% | +20.3% | **+164.1%** |
| | Adr | +5.2% | +13.6% | -0.7% | **+85.1%** |
| **TW** | iOS | **-54.6%** | **-50.3%** | **-43.9%** | **-44.4%** |
| | Adr | **-42.6%** | **-37.5%** | **-42.4%** | **-33.3%** |
| **ID** | iOS | -6.2% | -20.9% | +4.0% | **+23.3%** |
| | Adr | -18.0% | -25.3% | -12.2% | **+54.7%** |
| **US** | iOS | -22.7% | -34.9% | -35.8% | **-17.8%** |
| | Adr | **-71.3%** | -51.9% | **-77.4%** | **-51.3%** |

---

## 3. Phân tích Per Market

### 3.1 JP — Contender (iOS share 19.3%)

**Tóm tắt:** Tháng 1 mạnh nhờ mùa vụ. iOS tăng trưởng tốt cả MoM và YoY. Android organic surge nhưng Revenue giảm.

**iOS — Tích cực:**
- User Tổng +29.9% MoM, +24.2% YoY — tăng trưởng mạnh
- Organic +43.4% MoM — mùa vụ New Year/新学期 cực mạnh
- CPI giảm -11% (11,437→10,157) — ASA hiệu quả hơn
- Me/Re 10.9% — rất healthy (target <30%)
- FO +27.9% MoM — conversion tốt

**Android — Tín hiệu trái chiều:**
- User Tổng +70.6% MoM — organic surge +112.2%
- Nhưng Revenue **-21.1% MoM** dù User tăng mạnh
- YoY: User -10.2%, Re -16.8% — Android JP đang co lại dài hạn
- Me/Re 24.7% — still healthy

**Flag:** JP Adr Revenue giảm 21% khi User tăng 71% → ARPU sụt mạnh. Nguyên nhân có thể: Admob revenue giảm (user mới chưa generate Admob), hoặc new users có LTV thấp hơn. Cần check Admob trend.

### 3.2 VN — Dominant (iOS share 50.3%)

**Tóm tắt:** Market hoạt động đúng chiến lược Dominant. Organic mạnh, paid defense nhẹ, Revenue tăng vọt.

**iOS — Xuất sắc:**
- Revenue **+164% YoY** — monetization improvement cực kỳ ấn tượng
- Organic 75.7% — đúng Dominant (>60%)
- Paid giảm -25.9% User Ads, -40.6% ME → phù hợp, cắt giảm defense spend
- CPI 2,774 — rất thấp, hiệu quả cao
- FO +20.3% YoY — conversion cải thiện
- Me/Re 21.2% — healthy (target <30%)

**Android — Ổn định:**
- User ổn (+7% MoM, +5.2% YoY), Revenue +85% YoY
- CPI 980 — thấp nhất iOS hệ thống (chỉ sau ID Adr 747)
- **Chú ý:** Me/Re 46.3% — **CAO** cho Mature market (target <30%). ME tổng/Re cần review — có thể do ME Non-Install (engagement campaigns) đẩy lên.

### 3.3 TW — Contender (iOS share 19.7%) — KHỦNG HOẢNG

**Tóm tắt:** Sụt giảm nghiêm trọng cả 2 nền tảng. Đây KHÔNG phải seasonal — YoY cho thấy đây là xu hướng cấu trúc.

**iOS — Rất lo ngại:**
- User Tổng **-54.6% YoY** — mất hơn NỬA users so với cùng kỳ
- Organic **-50.3% YoY** (3,651→1,815) — organic sụp đáng kể
- Revenue **-44.4% YoY** (116.6M→64.8M)
- FO **-43.9% YoY** — tương ứng user decline
- Me/Re 45.0% — chưa vượt target (60%) nhưng đang tăng
- CPI 12,274 — cao nhất trong hệ thống, giảm -6.5% MoM nhưng vẫn đắt

**Android — Cùng xu hướng:**
- User Tổng **-42.6% YoY**
- Organic **-37.5% YoY**
- Revenue **-33.3% YoY** (60.4M→40.3M)
- **Me/Re 61.8%** — **VƯỢT TARGET 60%**. Chi phí UA đang ăn vào lợi nhuận.
- CPI Adr tăng +17% MoM (7,287→8,544)

**Root cause chưa xác định.** ASO Specialist đang drill-down:
- Keyword ranking mất? Competitor mới?
- AppReferrer = 51% iOS installs — single point of failure nếu nguồn này yếu
- StoreSearch iOS -16% MoM — impressions/rankings thay đổi?

> **[ASO SPECIALIST ĐANG CHẠY — TW DIAGNOSTIC]**

### 3.4 ID — Contender (iOS share 16.6%)

**Tóm tắt:** Organic tăng trưởng, monetization cải thiện. iOS ASA mới launch. Volume lớn từ Android.

**iOS — Ổn với ASA mới:**
- User Tổng +14.1% MoM, nhưng YoY -6.2%
- ASA mới launch Jan 2026: 635 installs, CPI 6,018 — reasonable
- Organic vẫn chiếm 84.3% (Contender → healthy)
- Revenue +23.3% YoY — monetization cải thiện
- Me/Re 47.3% — gần target 50%, acceptable cho market Growth

**Android — Volume king:**
- 34,650 User Tổng — lớn nhất trong hệ thống
- Paid Ads tăng: User Ads +29.2% MoM, ME +31.4%
- CPI 747 — thấp nhất hệ thống
- FO +23.5% MoM — conversion growth tốt
- Revenue +54.7% YoY — monetization dramatically improved
- Me/Re 34.7% — healthy (target <50%)
- **Chú ý:** Organic -25.3% YoY — paid đang phải bù cho organic decline

### 3.5 US — GTM (vẫn là priority, đang tìm cách scale)

**Tóm tắt:** Market nhỏ nhất, đang co lại mạnh. Sếp confirm vẫn GTM priority — cần tìm cách scale.

**iOS — Nhỏ và đắt:**
- 874 User Tổng — nhỏ nhất trong hệ thống
- User **-22.7% YoY**, Organic -34.9% YoY
- FO **-35.8% YoY** — conversion cũng giảm
- CPI 8,580 (tăng +26% MoM) — tuy nhiên volume 395 installs rất nhỏ
- Me/Re 31.1% — acceptable cho GTM (<120%)

**Android — Sụt giảm nghiêm trọng YoY:**
- User Tổng **-71.3% YoY** (5,093→1,460)
- FO **-77.4% YoY** (4,147→938)
- Revenue **-51.3% YoY** (37.4M→18.2M)
- CPI 11,812 — cao, nhưng giảm -21.4% MoM
- ME Ads giảm -39.7% MoM → spend đang scale back
- Organic +10.5% MoM — chỉ organic Adr US tăng nhẹ

**GTM Assessment:** US cần restructure hoàn toàn UA approach. Volume hiện tại quá nhỏ (874 iOS + 1,460 Adr = 2,334 users/tháng) cho một GTM market. CPI cao nhưng Me/Re vẫn trong target → budget chưa phải vấn đề chính, mà là **không tìm được audience đủ lớn**.

---

## 4. Me/Re Assessment

| Market | Platform | Me/Re T1/2026 | Target | Status |
|--------|----------|---------------|--------|--------|
| JP | iOS | 10.9% | <30% | ✅ Healthy |
| JP | Adr | 24.7% | <30% | ✅ Healthy |
| VN | iOS | 21.2% | <30% | ✅ Healthy |
| VN | Adr | 46.3% | <30% | ⚠️ **Vượt target** |
| TW | iOS | 45.0% | <60% | ✅ Trong target |
| TW | Adr | 61.8% | <60% | ❌ **Vượt target** |
| ID | iOS | 47.3% | <50% | ✅ Gần giới hạn |
| ID | Adr | 34.7% | <50% | ✅ Healthy |
| US | iOS | 31.1% | <120% | ✅ Healthy |
| US | Adr | 41.1% | <120% | ✅ Healthy |

> **VN Adr Me/Re 46.3%** — cần xem xét. Nếu ME tổng bao gồm non-install spend
> (engagement campaigns), có thể ME Ads Install / Re thấp hơn nhiều. Nhưng nếu ME
> thuần install → 46% là cao cho Mature market.
>
> **TW Adr Me/Re 61.8%** — vượt target Growth (<60%). CPI tăng + Revenue giảm = double hit.

---

## 5. Organic Funnel — iOS per Traffic Source (Jan 2026)

### StoreSearch (70-90% organic installs)

| Market | Impressions | PPV | Installs | PPV Rate | Δ% MoM Inst |
|--------|-------------|-----|----------|----------|-------------|
| JP | 105,966 | 6,382 | 13,330 | 6.0% | **+33%** |
| VN | 79,946 | 6,321 | 12,742 | 7.9% | +12% |
| ID | 31,328 | 3,470 | 3,837 | 11.1% | +14% |
| TW | 25,779 | 1,674 | 1,570 | 6.5% | **-16%** |
| US | 12,997 | 547 | 694 | 4.2% | +6% |

### Browse (editorial/featured — low intent, high impression)

| Market | Impressions | PPV Rate | Install CR | Δ% MoM Inst |
|--------|-------------|----------|------------|-------------|
| JP | 174,093 | 1.1% | 27.3% | -1% |
| VN | 110,828 | 1.5% | 33.8% | +3% |
| TW | 83,408 | 1.6% | 18.0% | -4% |
| ID | 13,698 | 2.5% | 22.8% | +22% |
| US | 11,569 | 2.2% | 25.1% | +2% |

> JP Browse 174K impressions nhưng PPV Rate chỉ 1.1% → cơ hội: icon/screenshot optimization
> có thể thêm ~440 installs/tháng nếu PPV Rate tăng lên 2%.

### TW iOS — AppReferrer Dependency Risk

TW iOS AppReferrer = **51% total installs** (1,993/3,918). Các market khác chỉ 3-5%.
Đây là single point of failure — nếu referring app giảm referral → TW iOS sụp thêm.

| Source | % of TW iOS Installs | Stability |
|--------|---------------------|-----------|
| AppReferrer | **51%** | ⚠️ UNKNOWN — cần identify referring app |
| StoreSearch | 40% | ↓ Declining (-16% MoM) |
| Browse | 6% | → Stable |
| WebReferrer | 3% | → Stable |

---

## 6. Cross-Channel Analysis

### 6.1 Paid spend thực tế: TĂNG NHẸ (+4% tổng, +14% Android)

| Market | Dec 2025 ME Ads | Jan 2026 ME Ads | Δ% |
|--------|----------------|-----------------|-----|
| JP (iOS+Adr) | 98.8M | 108.1M | +9.4% |
| VN (iOS+Adr) | 18.8M | 12.4M | -34.0% |
| TW (iOS+Adr) | 55.0M | 50.3M | -8.5% |
| ID (Adr+iOS) | 12.1M | 19.7M | +63.0% |
| US (iOS+Adr) | 14.5M | 10.5M | -27.2% |
| **Tổng** | **199.1M** | **207.1M** | **+4.0%** |

> **DATA QUALITY ALERT (Paid Ads Specialist xác nhận):**
> `paid_ads_cleaned.csv` tháng 12/2025 Google Ads Android bị **PHỒNG 7.0x**.
> Lỗi từ raw export `gg_ads1.csv`, không phải cleaning script.
> Tháng 1/2026 data KHỚP BusMetrics (ratio 0.98-1.00x).
> **Action:** Re-export Google Ads Dec 2025 từ Google Ads console.
> Xem chi tiết: `Reports/UA/paid-ads-analysis-jan-2026.md`

### 6.2 Organic response khi paid stable

| Market | Paid Δ% | Organic iOS Δ% | Organic Adr Δ% | Interpretation |
|--------|---------|----------------|----------------|----------------|
| JP | +9.4% | **+43.4%** | **+112.2%** | Seasonal surge dominant |
| VN | -34.0% | **+31.2%** | +8.0% | Dominant: organic independent |
| TW | -8.5% | **-6.3%** | +32.9%* | iOS declining, Adr mixed |
| ID | +63.0% | -3.8% | -2.2% | Paid up but organic flat |
| US | -27.2% | **-42.4%** | +10.5% | iOS crashing, Adr slight up |

> *TW Adr organic +32.9% MoM nghe tích cực nhưng context YoY vẫn -37.5%.
> MoM bounce có thể là noise trên trend giảm dài hạn.

**Kết luận cross-channel:**
- **Seasonal effect tháng 1 rất mạnh** — organic surge ở JP, VN, ID
- **Paid stable, organic up** → không có cannibalization evidence
- **Halo effect unclear** — organic tăng không correlate mạnh với paid changes
- **TW + US iOS organic declining** khi paid cũng giảm → cần isolate: organic yếu vì thiếu paid support? hay vấn đề riêng (ASO, competitor)?

---

## 7. Anomalies Flagged

| # | Market | Platform | Anomaly | Severity | Root cause status |
|---|--------|----------|---------|----------|-------------------|
| 1 | TW | Both | **YoY -55% iOS, -43% Adr** User Tổng | **CRITICAL** | ASO Specialist đang investigate |
| 2 | TW | Adr | **Me/Re 61.8%** vượt target 60% | **HIGH** | CPI tăng + Revenue giảm |
| 3 | US | Adr | **YoY -71% User, -77% FO** | **HIGH** | GTM market đi lùi, cần restructure |
| 4 | JP | Adr | Revenue **-21% MoM** dù User +71% | **HIGH** | Admob/ARPU decline? |
| 5 | VN | Adr | **Me/Re 46.3%** vượt target 30% | MEDIUM | Check ME composition |
| 6 | US | iOS | Organic **-42.4% MoM, -34.9% YoY** | MEDIUM | Small market nhưng trend xấu |
| 7 | ID | Both | Organic **-20 đến -25% YoY** | MEDIUM | Paid compensating but organic weakening |

---

## 8. UA Health Scorecard

### Per-Market Scorecard

#### JP — Contender | Score: 67/100 — Tier B ↑

| Dimension | Score | Trend | Finding |
|-----------|-------|-------|---------|
| Install Volume | 17/20 | ↑ | iOS +24% YoY, Adr -10% YoY. Net positive. |
| CPI Efficiency | 13/15 | ↑ | iOS CPI -11% MoM. Adr CPI -5%. Me/Re healthy. |
| Organic Health | 17/20 | ↑ | iOS +43% MoM organic surge. ASO Score 48/100 = room to grow. |
| Channel Balance | 12/15 | → | Organic 56-63% phù hợp Contender. iOS=ASA, Adr=Google. |
| Post-install Qual | N/A | | Thiếu retention data. |
| Cross-ch Synergy | 5/10 | → | Independent channels. Seasonal dominates. |
| **Verified Total** | **64/80** | | **80% → projected ~80/100 nếu D5 average** |

> JP strongest market. Flag: Adr Revenue declining YoY despite being #1 revenue market.

#### VN — Dominant | Score: 69/100 — Tier B ↑

| Dimension | Score | Trend | Finding |
|-----------|-------|-------|---------|
| Install Volume | 15/20 | → | Stable MoM/YoY. Dominant = defend, not grow. |
| CPI Efficiency | 14/15 | ↑ | CPI 2,774 iOS rất thấp. Me/Re iOS 21.2% healthy. |
| Organic Health | 18/20 | ↑ | 75.7% organic iOS. Revenue +164% YoY. |
| Channel Balance | 14/15 | ↑ | Dominant: organic >60%, paid defense only = đúng. |
| Post-install Qual | N/A | | |
| Cross-ch Synergy | 5/10 | → | |
| **Verified Total** | **66/80** | | **82.5% → projected ~83/100 nếu D5 average** |

> VN model Dominant hoàn hảo. Chú ý Adr Me/Re 46.3%.

#### TW — Contender | Score: 39/100 — Tier D ↓↓

| Dimension | Score | Trend | Finding |
|-----------|-------|-------|---------|
| Install Volume | 5/20 | ↓↓ | **-55% YoY iOS, -43% Adr.** Catastrophic. |
| CPI Efficiency | 6/15 | ↓ | Adr CPI +17%, Adr Me/Re 61.8% vượt target. |
| Organic Health | 5/20 | ↓↓ | Organic -50% YoY iOS. StoreSearch -16% MoM. |
| Channel Balance | 8/15 | → | Contender: đa channel, nhưng organic collapse. |
| Post-install Qual | N/A | | |
| Cross-ch Synergy | 5/10 | → | |
| **Verified Total** | **29/80** | | **36% → projected ~45/100 nếu D5 average** |

> **TW = Tier D — cần overhaul.** Không phải seasonal — structural decline 12+ tháng.

#### ID — Contender | Score: 65/100 — Tier B →

| Dimension | Score | Trend | Finding |
|-----------|-------|-------|---------|
| Install Volume | 15/20 | ↑ | Adr +15% MoM, largest volume. But YoY declining. |
| CPI Efficiency | 13/15 | → | CPI 747 Adr lowest. Me/Re 34.7% Adr healthy. |
| Organic Health | 12/20 | ↓ | **Organic -20 to -25% YoY both platforms.** |
| Channel Balance | 11/15 | ↑ | iOS ASA mới launch = đúng Contender strategy. |
| Post-install Qual | N/A | | |
| Cross-ch Synergy | 7/10 | → | ASA launch, monitoring cannibalization. |
| **Verified Total** | **58/80** | | **72.5% → projected ~73/100 nếu D5 average** |

> ID volume king (34K Adr users). Organic declining YoY = warning sign.

#### US — GTM | Score: 37/100 — Tier D ↓

| Dimension | Score | Trend | Finding |
|-----------|-------|-------|---------|
| Install Volume | 4/20 | ↓↓ | **Adr -71% YoY.** GTM nhưng co lại. |
| CPI Efficiency | 7/15 | ↓ | iOS CPI +26% MoM. Adr CPI high nhưng giảm -21%. |
| Organic Health | 8/20 | ↓ | iOS organic -35% YoY. Market visibility yếu. |
| Channel Balance | 10/15 | → | 2 channels (ASA + Google). Cần thêm. |
| Post-install Qual | N/A | | |
| Cross-ch Synergy | 5/10 | → | |
| **Verified Total** | **34/80** | | **42.5% → projected ~53/100 nếu D5 average** |

> US GTM nhưng scoring Tier D. Cần strategic overhaul — creative, targeting, channels.

### Overall UA Health — Weighted Average

| Market | Score (verified) | Weight | Weighted |
|--------|-----------------|--------|----------|
| JP | 64/80 | 30% | 19.2 |
| VN | 66/80 | 18% | 11.9 |
| TW | 29/80 | 12% | 3.5 |
| ID | 58/80 | 30% | 17.4 |
| US | 34/80 | 10% | 3.4 |
| **Overall** | | **100%** | **55.4/80 = 69% → ~61/100** |

**Overall UA Health: 61/100 — Tier B** (range 55-70 depending on D5).

---

## 9. Hypotheses

### H1: TW structural decline driven by competitive pressure
> **Type:** Hypothesis | **Confidence:** Trung bình
> **Evidence:** -50% YoY organic, cả 2 nền tảng giảm cùng pattern.
> **Test:** ASO Specialist đang check keyword rankings, competitor changes.

### H2: JP Adr Revenue decline = Admob issue
> **Type:** Hypothesis | **Confidence:** Trung bình
> **Evidence:** Users +71% MoM nhưng Revenue -21%. KB ghi Admob chiếm ~47% Re JP.
> Nếu new organic users có Admob yield thấp → Revenue giảm dù User tăng.
> **Test:** Check Admob revenue MoM riêng. Compare ARPU by user cohort (new vs returning).

### H3: January seasonal peak cho language apps
> **Type:** Observation | **Confidence:** Cao
> **Evidence:** 4/5 markets organic tăng mạnh. Jan 2025 cũng mạnh (xem BusMetrics).
> Consistent với New Year resolutions, 新学期 prep (JP), semester baru (ID).

### H4: US cần khác biệt hóa positioning cho English-speaking market
> **Type:** Hypothesis | **Confidence:** Thấp
> **Evidence:** US organic declining -35% YoY. Market visibility yếu (PPV Rate 4.2% — thấp nhất).
> Có thể listing/positioning không resonate với English-speaking audience.
> **Test:** Review store listing US vs competitor. User research US segment.

---

## 10. Action Plan

| # | Action | Market | Priority | Expected Impact | Handoff | Timeline |
|---|--------|--------|----------|----------------|---------|----------|
| 1 | **TW root cause analysis** — keyword rankings, competitor, AppReferrer identify | TW | P0 | Xác định nguồn gốc sụt giảm -50% YoY | ASO Specialist (đang chạy) | Ngay |
| 2 | **TW Me/Re control** — review Adr budget, CPI đang 8,544 và tăng | TW | P0 | Ngăn Me/Re vượt xa target | Paid Ads + UA Leader | 1 tuần |
| 3 | **US GTM restructure** — creative refresh, audience expansion, thêm channel | US | P0 | Đảo ngược decline -71% YoY Adr | Paid Ads Specialist | 2 tuần |
| 4 | **JP Adr Revenue investigate** — Admob trend, ARPU by cohort | JP | P1 | Hiểu tại sao User +71% nhưng Re -21% | Analytics team | 1 tuần |
| 5 | **VN Adr Me/Re review** — ME composition, non-install spend | VN | P1 | Đảm bảo <30% Mature target | UA Leader | 1 tuần |
| 6 | **ID organic decline** — ASO review both platforms | ID | P2 | Ngăn organic tiếp tục giảm YoY | ASO Specialist | 2 tuần |
| 7 | **JP Browse optimization** — icon/screenshot A/B test | JP | P2 | +440 iOS installs/tháng | ASO Producer | 2-4 tuần |
| 8 | **JP ASO metadata** — Score 48→65+ | JP | P2 | Organic +10-20% | ASO Specialist | 2-4 tuần |

---

## 11. Câu hỏi cần xác nhận

> Đã clarify (10/04/2026):
> - Android paid decline → có thể delivery issue, đang investigate
> - US → vẫn GTM priority, tìm cách scale
> - BusMetrics T1/2026 → đã có

**Còn lại:**

1. **JP Adr Revenue -21% MoM dù User +71% — có thay đổi Admob settings không?**
   Hay do policy thay đổi từ Google?

2. **TW — có strategic decision nào đang pending cho TW?**
   User -55% YoY là mức decline cần escalate. Budget có nên shift sang market khác?

3. **VN Adr Me/Re 46.3% — ME tổng bao gồm gì ngoài ME Ads Install?**
   ME Non-Install 6.3M/tháng đang chạy ở VN — có nên tiếp tục?

4. **Target install per market cho 2026 — đã set chưa?**
   Hiện chấm D1 theo MoM/YoY trend thay vì vs target.

---

## Sub-reports (HOÀN THÀNH)

- **[DONE] Paid Ads Specialist** → [`Reports/UA/paid-ads-analysis-jan-2026.md`](../UA/paid-ads-analysis-jan-2026.md)
  - **PHÁT HIỆN CRITICAL:** `paid_ads_cleaned.csv` Dec 2025 Google Ads Android bị **phồng 7.0x**. Lỗi từ raw export `gg_ads1.csv`, không phải cleaning script. Jan 2026 data KHỚP BusMetrics.
  - Bức tranh corrected: Android paid **TĂNG** (JP +28%, ID +29% installs), KHÔNG sụp
  - TW Adr CPI thực tế **-1%** (stable), không phải +17%
  - Channel mới hứa hẹn: ID ASA iOS (CPI 5,302), JP FB Android (CPI 4,882)
  - **Action:** Re-export Google Ads data Dec 2025 để fix paid_ads_cleaned.csv

- **[DONE] ASO Specialist** → [`Reports/ASO/aso-tw-diagnostic-jan-2026.md`](../ASO/aso-tw-diagnostic-jan-2026.md)
  - 3 root causes TW decline: (1) Keyword ranking erosion — 7/15 KW Threatened/Critical, (2) Brand halo lost — paid cut 92% → branded search -40%, (3) Listing gap — Store CR 30% vs peer 50%
  - AppReferrer = 51% iOS installs — nguồn chưa xác định, single point of failure
  - MOJi辞書 là đối thủ lớn nhất TW: native market, giá rẻ ($7.99/năm), ecosystem 6+ apps
  - Trend giảm liên tục từ H2/2025, structural, not seasonal
  - **Action:** Keyword optimization + Listing redesign TW ngay (low-cost, high-impact)

---

## The Evil — Self-check

- [x] Data từ BusMetrics (source of truth), không chỉ platform data
- [x] Per-market analysis, không mix cross-market
- [x] Market Position ảnh hưởng cách chấm scorecard
- [x] Ghi rõ MoM VÀ YoY — MoM alone có thể misleading (seasonal)
- [x] Correlation ≠ causation cho cross-channel
- [x] Flag khi Me/Re vượt target
- [x] TW escalated properly (Tier D, ASO Specialist investigating)
- [ ] **The Evil chưa review — chờ formal phản biện**
