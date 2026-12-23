# UA Health Review: Japan iOS — 2025 Full Year + Q1 2026

| | |
|---|---|
| **Report Date** | 08/04/2026 |
| **Period** | 01/2025 – 03/2026 (15 tháng) |
| **So sánh** | H1 vs H2 2025, Q1 2026 vs Q1 2025 (YoY), MoM |
| **Nguồn dữ liệu** | `Raw Data/Business Metrics/2025/MA_busMetrics_JP_iOS_2025.xlsx`, `Raw Data/UA/Paid Ads/2025/ua_paid_ads_jp_download.xlsx`, `Raw Data/UA/ASO/App Store Connect/` (12 files), `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_JP_iOS_2025.csv` |
| **Mode** | Mode 1: UA Health Review + Mode 3 elements (cannibalization check) |
| **Phân tích bởi** | UA Leader |
| **Yêu cầu bởi** | Anh (session identity) |

> **Data caveat:** BusMetrics chỉ có năm 2025 (không có Q1 2026). Phần Q1 2026 dùng Paid Ads data + App Store Connect data làm proxy. Hai nguồn có phương pháp đếm khác nhau (BusMetrics = Adjust SDK, ASC = Apple attribution) nên không trực tiếp so sánh được số tuyệt đối cross-source.

---

===================================================
## QUYẾT ĐỊNH — Sếp đọc 30 giây
===================================================

**Period:** 01/2025 – 03/2026 | **Market:** JP iOS | **Position:** Contender (#2, DL share 19.3%)
> **Sản phẩm:** Mazii (MA)

### UA Health Score: 43/100 — Hạng C ↓

| # | Dimension | Score | Trend |
|---|-----------|-------|-------|
| 1 | Install Volume vs Target | 9/20 | ↓ |
| 2 | CPI Efficiency | 7/15 | ↓ |
| 3 | Organic Health | 7/20 | ↓ |
| 4 | Channel Balance | 7/15 | → |
| 5 | Post-install Quality | 8/20 | ↓ |
| 6 | Cross-channel Synergy | 5/10 | → |

**Organic Share:** 58.1% full year → declining từ ~57% (Q1, hiệu chỉnh anomaly Mar 4) xuống 51.2% (Q4) — giảm ~6pp trong năm

### Vấn đề chính

1. **Organic suy yếu liên tục** — H2 organic -7.3% vs H1 (đã loại anomaly Mar 4). Q4 organic chỉ còn 18,798, thấp nhất năm. Root cause: ASO score 48/100, metadata lãng phí >70% quota, không có In-App Events, không có video.
2. **ASA CPI tăng +87% kể từ scale** — từ 6,104 (T3, bắt đầu scale) lên 11,437 (T12). Nếu tính từ introductory period (T1 CPI 4,594, budget cực thấp) thì +149%, nhưng T1-T2 chỉ chạy brand keywords ở budget nhỏ — không comparable. Budget ASA x2.4 (T3→T12) nhưng installs chỉ x1.3. Diminishing returns rõ rệt. Q1 2026 CPI giảm nhẹ (8,487 T3) nhờ budget optimization.
3. **Me/Re xấu đi nghiêm trọng** — từ 3.8% (T3) leo lên 10.5% (T12). Nếu loại Admob (ad revenue, không phải user-paid), Me/Re thực = ~20% ở T12. Paid scale không tạo thêm user-paid revenue tương ứng.
4. **FO count sụt H2** — Q2 peak 3,694 đơn → Q4 chỉ 2,140. CR giảm từ 10.6% xuống 5.7%. Monetization funnel đang leak sau acquisition.

### Cross-channel alert

- Correlation ME Ads ↔ Organic: **r = −0.478** (moderate negative). Khi paid spend tăng, organic giảm. **Chưa kết luận cannibalization** — seasonality (JLPT cycle) là confounding factor mạnh. Chi tiết xem Section 9.

### Top 3 actions (ưu tiên)

1. **P0 — ASO Overhaul** (đang Processing, deadline T4-T5/2026): Hoàn thành 6 actions đã approved. Expected organic lift +15-25%.
2. **P0 — Kill FB JP**: CPI 14,737–44,631, chỉ 375 installs/tháng. Chuyển budget sang ASA keywords mới hoặc hold.
3. **P1 — ASA keyword defense**: 37.7% keywords at risk. Tập trung bid defensive cho brand keywords + high-intent keywords bị competitor pressure.

===================================================

---

## 1. Market Position Assessment

**Source of truth:** `knowledge-base/strategy/market-position.md`

| Market | Mazii DL Share (iOS 2025) | Position | UA Strategy Implication |
|--------|--------------------------|----------|------------------------|
| JP | ~19.3% | **Contender** (#2) | Cần grow — optimize channel mix, focus hiệu quả. ASO là lever chính cho organic. |

**Competitive landscape (iOS JP, full 2025 Sensor Tower data):**

| Rank | App | Downloads | Revenue ($) | Đặc điểm |
|------|-----|-----------|-------------|-----------|
| 1 | **Migii JLPT** | 63,403 | $46,535 | Cùng eUp Group. JLPT seasonal peaks. Vượt Mazii từ T4. |
| 2 | **Mazii** | 61,110 | $56,937 | Stable 4-5.7K/mo, trending down slightly. Revenue #2 (IAP). |
| 3 | Kanji Search | 55,937 | $1,722 | Free utility, không cạnh tranh revenue. |
| 4 | Todaii | 43,003 | $39,301 | Cùng eUp Group. Reading-focused. |
| 5 | Kanji Study | 20,171 | $18,867 | Niche kanji learners. |
| 6 | **MOJi辞書** | 17,455 | **$104,406** | Revenue #1 — gấp 6x ARPU Mazii. Pricing $7.99/yr. |
| 7 | Bunpo | 13,916 | $25,432 | Grammar niche. 4.9★ rating. |
| 8 | JLPT Test AI Sensei | 13,938 | $0 | **New entrant scaling nhanh**: 33 (T1) → 2,035 (T11). Watch. |

**Key insight:** Migii JLPT (cùng eUp Group) là competitor #1 về downloads. MOJi辞書 là competitor #1 về revenue với ARPU vượt trội. JLPT Test AI Sensei đang grow aggressively — potential threat.

**Caveat:** Mazii data từ BusMetrics (chính xác). Competitor data từ Sensor Tower (ước lượng ±20%). Revenue comparison: Mazii Sensor Tower = IAP only ($56,937). Mazii BusMetrics IAP + Purchase Mobile = ~$191K (tỷ giá ~25,200). Nếu tính Purchase Mobile, Mazii revenue share cao hơn đáng kể (~34.7%).

---

## 2. Tổng quan bức tranh tổng — Monthly (BusMetrics iOS 2025)

### 2.1 Monthly Performance Table

| Tháng | User Tổng | User Ads | User Organic | Org% | Returning | ME Ads (M) | CPI Blend | FO count | Re (M) | Me/Re |
|-------|-----------|----------|-------------|------|-----------|-----------|-----------|----------|--------|-------|
| T1 | 11,952 | 5,098 | 6,854 | 57.3% | 5,409 | 67.4 | 13,221 | 462 | 572.6 | 11.8% |
| T2 | 12,527 | 5,186 | 7,341 | 58.6% | 5,363 | 50.9 | 9,821 | 791 | 785.8 | 6.5% |
| T3 | 21,591* | 4,782 | 16,809* | 77.9%* | 5,434 | 36.6 | 7,656 | 1,101 | 968.5 | 3.8% |
| T4 | 12,263 | 5,847 | 6,416 | 52.3% | 5,383 | 43.9 | 7,501 | 1,111 | 886.4 | 4.9% |
| T5 | 12,796 | 5,617 | 7,179 | 56.1% | 5,988 | 49.3 | 8,780 | 1,350 | 897.7 | 5.5% |
| T6 | 12,552 | 5,459 | 7,093 | 56.5% | 6,129 | 51.6 | 9,444 | 1,233 | 854.9 | 6.0% |
| T7 | 11,012 | 4,889 | 6,123 | 55.6% | 5,212 | 43.7 | 8,939 | 781 | 719.8 | 6.1% |
| T8 | 10,787 | 4,857 | 5,930 | 55.0% | 5,203 | 45.5 | 9,373 | 844 | 651.4 | 7.0% |
| T9 | 12,336 | 5,045 | 7,291 | 59.1% | 5,613 | 62.7 | 12,419 | 884 | 768.0 | 8.2% |
| T10 | 12,989 | 5,984 | 7,005 | 53.9% | 6,604 | 68.5 | 11,451 | 739 | 697.8 | 9.8% |
| T11 | 12,275 | 6,253 | 6,022 | 49.1% | 6,499 | 68.1 | 10,891 | 697 | 715.8 | 9.5% |
| T12 | 11,425 | 5,654 | 5,771 | 50.5% | 6,073 | 64.7 | 11,437 | 704 | 616.1 | 10.5% |

> *T3/2025: Anomaly ngày 04/03 — 10,389 organic users trong 1 ngày (bình thường ~220/ngày). Likely data tracking issue. Organic T3 đã loại anomaly: **~6,420**.

### 2.2 Quarterly Summary (đã hiệu chỉnh T3 anomaly)

| Quarter | User Tổng | User Ads | User Organic* | Org%* | ME Ads (M) | CPI Blend | FO count | Re (B) | Me/Re |
|---------|-----------|----------|--------------|-------|-----------|-----------|----------|--------|-------|
| **Q1 2025** | ~42,000* | 15,066 | ~20,615* | ~57%* | 154.9 | 10,284 | 2,354 | 2.33 | 6.7% |
| **Q2 2025** | 37,611 | 16,923 | 20,688 | 55.0% | 144.7 | 8,552 | 3,694 | 2.64 | 5.5% |
| **Q3 2025** | 34,135 | 14,791 | 19,344 | 56.7% | 151.9 | 10,268 | 2,509 | 2.14 | 7.1% |
| **Q4 2025** | 36,689 | 17,891 | 18,798 | 51.2% | 201.3 | 11,251 | 2,140 | 2.03 | 9.9% |

> *Q1 2025 đã hiệu chỉnh: loại ~10,389 anomaly organic từ 04/03 để phản ánh đúng baseline.

### 2.3 Full Year 2025 Summary

| Metric | Giá trị | Ghi chú |
|--------|---------|---------|
| **Revenue** | 9.13B VND | IAP: 1.71B, Admob: 4.36B, Purchase Mobile: 3.06B |
| **User Tổng** | 154,505 | ~12.9K/tháng trung bình |
| **User Ads** | 64,671 | Chủ yếu từ ASA (iOS) |
| **User Organic** | 89,834 (hiệu chỉnh: ~79,445) | Đã loại anomaly Mar 4 |
| **Organic Share** | 58.1% (hiệu chỉnh: ~55.1%) | Declining: 57% Q1 → 51% Q4 |
| **ME Ads Install** | 652.8M VND | Tăng dần: Q1 155M → Q4 201M |
| **CPI Blend (iOS)** | 10,095 VND avg | Tăng từ 7,656 → 13,221 range |
| **FO count** | 10,697 đơn | Peak Q2 (3,694), trough Q4 (2,140) |

---

## 3. Paid Ads Summary — JP iOS

### 3.1 Channel Landscape

JP iOS có **3 paid channels**, nhưng thực tế chỉ **ASA là channel chính**:

| Channel | Conv 2025 | Cost 2025 (M) | CPI avg | Status | iOS relevance |
|---------|-----------|---------------|---------|--------|---------------|
| **Apple Search Ads** | 61,299 | 545.9 | 8,908 | Active suốt năm | **100% iOS** |
| Facebook Ads | 3,150 | 101.3 | 32,159 | On/off, hiệu quả rất thấp | ~50% iOS (ước lượng) |
| Google Ads | 465,765 | 2,862.8 | 6,147 | Active suốt năm | **<5% iOS** (chủ yếu Android) |
| TikTok Ads | 416 | 5.4 | 13,019 | Gần như inactive | Negligible |

**Kết luận:** Với scope iOS, ASA chiếm ~95%+ paid installs. Google Ads contribution cho iOS là minimal (Google UAC chạy Android là chính cho JP).

### 3.2 ASA Performance Deep-dive

| Tháng | Conv | Cost (M) | CPI | Imp | CTR | Trend signal |
|-------|------|---------|-----|-----|-----|-------------|
| T1/25 | 3,871 | 17.8 | 4,594 | 7,955 | 48.2% | Baseline thấp |
| T2/25 | 3,950 | 16.9 | 4,271 | 9,573 | 41.7% | CPI tốt nhất năm |
| T3/25 | 4,467 | 27.3 | 6,104 | 19,000 | 25.2% | Scale bắt đầu, CPI +43% |
| T4/25 | 5,814 | 42.5 | 7,312 | 28,887 | 22.1% | Budget x2.5, conv +46% |
| T5/25 | 5,610 | 49.1 | 8,748 | 24,874 | 24.8% | CPI vượt 8K |
| T6/25 | 5,459 | 51.6 | 9,444 | 22,115 | 28.0% | Diminishing returns |
| T7/25 | 4,889 | 43.7 | 8,939 | 23,258 | 24.3% | Volume giảm |
| T8/25 | 4,661 | 41.3 | 8,862 | 23,319 | 22.8% | Stable nhưng CPI cao |
| T9/25 | 4,823 | 57.5 | 11,920 | 40,775 | 14.1% | **CPI peak, budget push** |
| T10/25 | 5,850 | 65.6 | 11,214 | 26,778 | 23.9% | Bid aggressive |
| T11/25 | 6,251 | 68.1 | 10,894 | 27,482 | 24.2% | Volume cao nhất năm |
| T12/25 | 5,654 | 64.7 | 11,437 | 27,900 | 22.1% | CPI cao, efficiency thấp |
| **T1/26** | **6,382** | **62.0** | **9,716** | 22,847 | 29.1% | **CPI giảm -15% vs T12** |
| **T2/26** | **5,295** | **47.7** | **8,999** | 23,036 | 20.4% | Tiếp tục cải thiện |
| **T3/26** | **6,204** | **52.7** | **8,487** | 25,367 | 21.3% | **CPI tốt nhất kể từ T7** |

**ASA Key findings:**
- **Diminishing returns rõ rệt 2025:** Budget ASA x3.6 (17.8M → 64.7M/tháng) nhưng conversions chỉ x1.6 (3,871 → 5,654). Mỗi đồng thêm mua ít install hơn.
- **Q1 2026 cải thiện:** Budget giảm nhẹ (avg 54M vs avg 55M Q4) nhưng CPI giảm đáng kể (8,487 vs 10,894-11,437). Có thể do keyword optimization hoặc giảm aggressive bidding.
- **CTR biến động lớn:** Từ 48% (T1) xuống 14% (T9) khi mở rộng impressions. Keyword mới có quality thấp hơn.

### 3.3 Facebook Ads JP — Recommendation: KILL

| Period | Conv | Cost (M) | CPI |
|--------|------|---------|-----|
| T1/25 | 1,058 | 47.2 | 44,631 |
| T2/25 | 1,352 | 32.3 | 23,858 |
| T3/25 | 210 | 9.1 | 43,500 |
| T4-T7/25 | 40 | 1.3 | ~41K |
| T8-T10/25 | 490 | 10.8 | ~22K |
| T1/26 | 252 | 2.6 | 10,242 |
| T2/26 | 889 | 11.2 | 12,574 |
| T3/26 | 375 | 5.5 | 14,737 |

FB JP CPI fluctuates wildly (10K–71K). Volume rất thấp (100-1,300/tháng), không consistent. T1-T2/2026 có dấu hiệu CPI cải thiện (10K-12K) nhưng volume chỉ 250-890.

**Verdict:** CPI trung bình >20K — gấp 2.5x ASA. Volume không đủ để meaningful. **Kill** FB JP và redirect budget sang ASA keyword expansion hoặc hold.

### 3.4 Q1 2026 Paid Summary (iOS only)

| Channel | Conv | Cost (M) | CPI |
|---------|------|---------|-----|
| ASA | 17,881 | 162.3 | 9,067 |
| FB | 1,516 | 19.3 | 12,518* |
| **Total iOS** | **~19,397** | **~181.6** | **~9,362** |

> *FB CPI improvement đáng chú ý nhưng sample size nhỏ.

---

## 4. Organic/ASO Summary — JP iOS

### 4.1 Organic Funnel per Traffic Source (App Store Connect)

#### Store Search (80-85% organic installs)

| Tháng | Impressions | PPV | Installs | PPV Rate | Ghi chú |
|-------|-------------|-----|----------|----------|---------|
| T1/25 | 80,608 | 3,849 | 9,638 | **4.8%** | Baseline |
| T2/25 | 84,002 | 4,173 | 9,860 | 5.0% | |
| T3/25 | 84,579 | 4,402 | 9,698 | 5.2% | |
| T4/25 | 110,330 | 4,896 | 10,871 | 4.4% | Imp tăng mạnh |
| T5/25 | 107,676 | 5,021 | 11,503 | 4.7% | **Install peak** |
| T6/25 | 102,622 | 4,899 | 11,403 | 4.8% | JLPT season |
| T7/25 | 95,334 | 4,510 | 9,975 | 4.7% | Post-exam dip |
| T8/25 | 89,561 | 4,426 | 9,465 | 4.9% | Trough |
| T9/25 | 101,788 | 5,073 | 10,305 | 5.0% | Recovery |
| T10/25 | 105,340 | 5,053 | 11,406 | 4.8% | JLPT Dec prep |
| T11/25 | 100,535 | 4,535 | 11,002 | 4.5% | |
| T12/25 | 94,083 | 4,328 | 10,041 | 4.6% | |
| **T1/26** | **105,966** | **6,382** | **13,330** | **6.0%** | **YoY: Imp +31%, Inst +38%** |
| **T2/26** | 98,762 | 4,618 | 9,323 | 4.7% | Back to normal |
| **T3/26** | 103,298 | 4,812 | 10,241 | 4.7% | YoY: Imp +22%, Inst +6% |

**Store Search findings:**
- **PPV Rate stable 4.5-5.2%** suốt 2025. Chỉ spike T1/2026 (6.0%) — có thể do category change (Education+Productivity → Reference+Education vào 26/03/2026) hoặc seasonal.
- **Impressions seasonality:** Peak T4-T6 (JLPT July prep) và T10-T11 (JLPT December prep). Trough T1-T2, T8.
- **Q1 2026 vs Q1 2025 (YoY):** Installs +12.7% (32,894 vs 29,196). **Organic đang recover YoY** — tín hiệu tích cực mà BusMetrics H1 vs H2 comparison che mất.

> **Note:** ASC Install counts total downloads (including redownloads), khác với BusMetrics "User Organic" (unique new users). Install/PPV >100% vì Apple đếm cả installs không qua Product Page.

#### Browse (high impressions, low conversion)

| Tháng | Impressions | PPV | Installs | PPV Rate | Install CR |
|-------|-------------|-----|----------|----------|-----------|
| Full 2025 avg | ~113K/mo | ~1,418/mo | ~465/mo | **1.25%** | ~33% |
| Q1 2026 avg | ~110K/mo | ~1,478/mo | ~477/mo | **1.34%** | ~32% |

**Browse diagnosis:** PPV Rate 1.25% rất thấp — user thấy app trong featured/category nhưng không tap. Root cause: **icon không nổi bật** trong competition, **thiếu App Preview Video** (có video sẽ autoplay trong Browse), **thiếu In-App Events** (xuất hiện trong Browse/Today).

Browse impressions lớn (113K/tháng) → PPV Rate cải thiện 1% = +1,130 PPV → ~370 thêm installs/tháng. Low-hanging fruit nếu có video + events.

#### App Referrer (declining)

| Period | Monthly avg Installs | Trend |
|--------|---------------------|-------|
| Q1 2025 | 1,437 | High baseline |
| Q2 2025 | 534 | **-63% drop** |
| Q3 2025 | 608 | Stable low |
| Q4 2025 | 476 | Declining |
| Q1 2026 | 656 | Slight recovery |

AppReferrer giảm -63% từ Q1 → Q2 2025 và chưa hồi phục. Có thể do cross-promotion từ Todaii/Migii thay đổi hoặc referral partner nào đó dừng.

### 4.2 ASO Health Summary

(Từ `Reports/ASO/aso-audit-mazii-appstore-playstore-jp-20260405.md`)

| Hạng mục | Score | Status |
|---------|-------|--------|
| **ASO Score tổng** | **48/100** | Below average |
| iOS Title | Thiếu katakana "マジー", thiếu "辞書" | Lãng phí |
| iOS Description | 29% quota used (1,162/4,000 chars) | Lãng phí nghiêm trọng |
| What's New | "Fix bugs" | Fail |
| In-App Events | Không có | Missed opportunity |
| App Preview Video | Không có | Missed opportunity |
| Rating | 4.31★ (7,871 ratings) | Below competitors |
| App Size | 334.4 MB (2x category avg) | Barrier to install |

**6 ASO actions đã approved** (05/04/2026), đang Processing — xem `knowledge-base/actions/jp/aso.md`.

---

## 5. Anomalies Flagged

| # | Anomaly | Period | Severity | Implication |
|---|---------|--------|----------|-------------|
| **A1** | Organic share giảm liên tục 4 quarters | Q1→Q4 2025 | 🔴 HIGH | 67% → 51%. Paid đang "chiếm chỗ" organic? → Check Mode 3 |
| **A2** | ASA CPI +149% trong năm | T1→T12/2025 | 🔴 HIGH | Diminishing returns. Budget x3.6, installs chỉ x1.6 |
| **A3** | Me/Re tăng gấp 3 | T3→T12/2025 | 🔴 HIGH | 3.8% → 10.5%. Paid scale không proportional revenue lift |
| **A4** | FO count giảm -42% H2 vs H1* | H1→H2 2025 | 🟡 MED | 7,149* → 4,649. Conversion funnel leak post-acquisition |
| **A5** | Mar 4 organic spike | 04/03/2025 | 🟡 MED | 10,389 users 1 ngày. Data tracking issue, cần verify |
| **A6** | AppReferrer drop -63% | Q1→Q2 2025 | 🟡 MED | Cross-app referral source mất. Cần investigate |
| **A7** | Migii JLPT vượt Mazii downloads | T4/2025+ | 🟡 MED | Competitor cùng group đang grow nhanh hơn |

> *FO count H1 gồm T3 anomaly. Đã hiệu chỉnh.

---

## 6. Cross-Channel Analysis (Mode 2 elements)

### 6.1 Paid → Organic Interaction

**Data:** Monthly BusMetrics 2025 (12 data points)

| Metric pair | Pearson r | Interpretation |
|-------------|-----------|---------------|
| ME Ads Install vs User Organic | **−0.478** | Moderate negative |
| User Ads vs User Organic | **−0.405** | Moderate negative |

**Ý nghĩa:** Khi paid spend tăng, organic giảm — VÀ ngược lại.

**NHƯNG — confounding factors:**

1. **JLPT seasonality** là confounding factor mạnh nhất:
   - Organic peaks T4-T6 (JLPT July prep) → đúng lúc paid ASA spend vẫn moderate
   - Organic troughs T7-T8 (post-exam) → đúng lúc paid budget bắt đầu scale lên
   - Negative correlation có thể là coincidence từ inverse seasonal patterns, KHÔNG phải causation

2. **Ad reduction (T8-9/2025):** In-app ad frequency giảm → CR tăng 84% → có thể boost organic quality metrics nhưng unrelated to paid UA spend

3. **Q1 2025 anomaly:** Nếu bao gồm Mar 4 spike, Q1 organic inflated → tạo illusion organic "giảm" mạnh hơn thực tế

**Kết luận:** [HYPOTHESIS — cần thêm data] Negative correlation tồn tại nhưng **không đủ evidence để kết luận cannibalization**. JLPT seasonality giải thích phần lớn. Cần test proper với weekly data + seasonal adjustment.

### 6.2 Cross-Channel Insights

**[CROSS-CHANNEL INSIGHT — Direction: Paid→ASO | P1]**
- **Source:** ASA keyword data
- **Signal:** ASA expanding keywords aggressively (impressions 8K → 28K), CTR giảm từ 48% → 22%
- **Recommended action cho ASO:** Kiểm tra keywords mà ASA đang bid → đảm bảo organic metadata cover các keywords này. Nếu ASA bid keyword "X" nhưng metadata không mention → organic ranking cho X sẽ yếu, forced to rely on paid.
- **Expected impact:** Organic ranking improvement cho paid keywords → giảm dependency on paid
- **Status:** PENDING

**[CROSS-CHANNEL INSIGHT — Direction: ASO→Paid | P1]**
- **Source:** ASO Audit
- **Signal:** ASO score 48/100, metadata lãng phí >70%. Listing chưa optimized → store CR cho paid traffic cũng bị ảnh hưởng.
- **Recommended action cho Paid:** Sau khi ASO overhaul hoàn thành → re-evaluate ASA CPI. Better listing = higher CR from paid clicks = lower effective CPI.
- **Expected impact:** ASA CPI giảm 5-15% sau ASO improvement (conservative)
- **Status:** PENDING (chờ ASO actions hoàn thành)

**[CROSS-CHANNEL INSIGHT — Direction: Shared | P0]**
- **Source:** Competitor analysis
- **Signal:** Migii JLPT đang scale downloads, JLPT Test AI Sensei mới nổi. JLPT exam season tạo peaks T4-T6, T10-T11.
- **Recommended action:** Cả ASO (In-App Events JLPT, seasonal metadata) VÀ Paid (seasonal budget boost) nên coordinate quanh 2 JLPT windows.
- **Expected impact:** Capture seasonal traffic hiệu quả hơn
- **Status:** ASO In-App Event JLPT đang Processing (deadline 01/05), Paid chưa plan seasonal

---

## 7. Attribution & Cannibalization Check (Mode 3 elements)

### 7.1 Incremental Lift Analysis — Preliminary

Phân tích sơ bộ dựa trên monthly data. **Minimum 12 tuần data ổn định** yêu cầu → cần weekly data để conclusive.

**Observation periods:**

| Period | ME Ads/tháng avg | Organic/tháng avg | Δ ME | Δ Organic |
|--------|-----------------|-------------------|------|-----------|
| T1-T3/25 (baseline) | 51.6M | ~6,872* | — | — |
| T4-T6/25 (ASA scale-up) | 48.3M | 6,896 | -6.5% | +0.3% |
| T7-T9/25 (high spend) | 50.6M | 6,448 | +4.7% | -6.5% |
| T10-T12/25 (peak spend) | 67.1M | 6,266 | +32.5% | -2.8% |

> *T3 organic hiệu chỉnh (loại anomaly)

**T10-T12 test:** ME Ads Install tăng +32.5% so với T7-T9, organic giảm -2.8%. Organic decline nhỏ, có thể do post-JLPT December exam season kết thúc (T12 = sau thi).

**Cannibalization ratio sơ bộ:**
- ΔOrganic_residual ≈ -182 users/tháng
- ΔPaid_installs (iOS) ≈ +860 users/tháng (ASA)
- Ratio ≈ 0.21 → **Moderate** (nếu thật, nhưng confidence thấp)

```
[CANNIBALIZATION ANALYSIS — Market: JP | Period: 2025 Full]
Data points: 12 tháng (monthly, KHÔNG phải weekly → confidence giảm)
Paid spend change: +192% cumulatively (T1→T12)
Organic response: -16% cumulatively (T1→T12, hiệu chỉnh)
Cannibalization ratio: 0.21 [Moderate — nhưng LOW confidence]
Confidence: THẤP
  - Chỉ 12 data points monthly (yêu cầu 12+ weekly)
  - JLPT seasonality CHƯA được control
  - Ad reduction (T8-9) là confounding event
  - Mar 4 anomaly gây noise
Confounding factors checked:
  ☑ Seasonality (JLPT cycle) — STRONG confounding effect
  ☑ App updates — ad frequency reduction T8-9
  ☑ Competitor campaigns — Migii scaling
  ☑ Rating changes — stable 4.31
  ☑ ASO changes — no major changes until 2026
  ☐ Weather/holidays — not checked
  ☐ Attribution window changes — not checked
Recommendation: KHÔNG action dựa trên kết quả này. Cần:
  1. Weekly data 26+ tuần để chạy proper analysis
  2. Seasonal adjustment model
  3. Control for JLPT exam cycle
Status: [HYPOTHESIS — cần thêm data]
```

### 7.2 ASA Brand Keyword Cannibalization Risk

ASA JP hiện tại — không có breakdown brand vs generic keywords trong data available. **Cần route `ua-paid-ads-specialist`** để check:
- % budget trên brand keywords (Mazii, マジー, mazii辞書)
- Brand keyword CPI vs generic keyword CPI
- Nếu brand keywords chiếm >30% ASA budget → high cannibalization risk

**[PENDING — cần data ASA keyword-level]**

### 7.3 Organic Dependency Safety Check

**Bắt buộc trước khi recommend giảm paid.** Kiểm tra: khi ME Ads giảm, organic phản ứng thế nào?

| Period | ME Ads MoM change | Organic MoM response |
|--------|-------------------|---------------------|
| T2→T3/25 | -28% (50.9→36.6M) | +8.7% (gồm anomaly, real: -12.5%) |
| T5→T6/25 | +4.7% | -1.2% |
| T6→T7/25 | -15.3% | -13.7% |
| T9→T10/25 | +9.3% | -3.9% |

**T6→T7:** ME giảm 15%, organic cũng giảm 14%. Đây là tháng post-JLPT (July exam) → organic giảm do seasonal, KHÔNG necessarily do paid cut. Nhưng không loại trừ mild dependency.

**Kết luận:** Không có evidence rõ ràng cho organic dependency on paid. Seasonal effects dominate. **An toàn để điều chỉnh paid budget** miễn là không cắt đột ngột >30%.

---

## 8. UA Health Scorecard — Chi tiết chấm điểm

### Dimension 1: Install Volume vs Target (9/20) ↓

| Criteria | Assessment |
|----------|-----------|
| User Tổng trend | ↓ Declining: ~14K/mo Q1* → ~12K/mo Q4 |
| vs Contender expectations | Under: Contender cần grow, đang shrink |
| Market share movement | Stable ~19% — not gaining vs Migii |
| Q1 2026 proxy signal | Organic ASC +12.7% YoY (positive) |

> Score thấp vì declining volume tại market cần grow. Partial credit cho Q1 2026 organic recovery signal.

### Dimension 2: CPI Efficiency (7/15) ↓

| Criteria | Assessment |
|----------|-----------|
| ASA CPI trend | ↓↓ +149% trong năm (4,594 → 11,437) |
| Q1 2026 improvement | ↑ 8,487 (T3/26) — improving |
| FB CPI | ✗ 20K-45K — unacceptable |
| Blended CPI iOS | 10,095 avg — mediocre |

> Dimishing returns rõ rệt. Q1 2026 cho thấy dấu hiệu optimization nhưng chưa bền vững. FB drag overall efficiency.

### Dimension 3: Organic Health (7/20) ↓

| Criteria | Assessment |
|----------|-----------|
| Organic volume trend | ↓ -7.3% H2 vs H1 (hiệu chỉnh) |
| ASO score | 48/100 — below average |
| Store Search PPV Rate | 4.5-5.2% — mediocre, stable |
| Browse PPV Rate | 1.25% — very low |
| Keyword ranking health | 37.7% keywords at risk |
| Rating | 4.31★ — below competitors |

> Organic là dimension yếu nhất. ASO score thấp là root cause rõ ràng nhất — metadata, video, events đều thiếu. Actions đã approved nhưng chưa implement.

### Dimension 4: Channel Balance (7/15) →

| Criteria | Assessment |
|----------|-----------|
| Organic/Paid ratio | 55%/45% (Contender target: 50-60%) — **OK** |
| Paid channel diversification | ✗ iOS = ASA only (single-channel dependency) |
| FB viability | ✗ CPI quá cao |
| Contender modifier | Cần thêm channels nhưng chưa có alternative viable |

> Organic share trong target range cho Contender. Nhưng paid phụ thuộc 100% ASA là rủi ro — nếu Apple thay đổi ASA pricing/algorithm, không có channel backup.

### Dimension 5: Post-install Quality (8/20) ↓

| Criteria | Assessment |
|----------|-----------|
| CR trend | ↓ 10.6% peak (T5) → 5.7% (Q4). Đáng lo ngại |
| FO count trend | ↓ Q2 peak (3,694) → Q4 trough (2,140) |
| Revenue/User | ~59K VND/user/year — stable |
| D1/D7 retention | ⚠ Không có data trong BusMetrics |
| Paid vs Organic quality | ⚠ Không tách được |

> CR drop significant. Cần investigate: product issue? onboarding? hay paid users chất lượng thấp hơn? **Thiếu retention data** khiến scoring bị penalize.

### Dimension 6: Cross-channel Synergy (5/10) →

| Criteria | Assessment |
|----------|-----------|
| Halo effect evidence | Inconclusive (r = -0.478, confounded by JLPT) |
| Cannibalization evidence | Low confidence, ratio 0.21 |
| Coordination protocol | Không có structured coordination |
| Cross-channel insights shared | 0 (trước report này) |

> Không có evidence cho synergy lẫn structured coordination. Neutral score.

---

## 9. Hypotheses

### Active Hypothesis

```
[UA HYPOTHESIS — Type: Cannibalization]
[Confidence: Thấp]
Market: JP iOS
Channels involved: ASA ↔ Organic StoreSearch
Observation: Khi ASA budget x3.6, organic share giảm từ 67% → 51%.
  Correlation r = -0.478 (monthly, 12 points)
Negative cases checked: T2→T3 ME giảm 28% nhưng organic cũng giảm (anomaly noise).
  T9→T10 ME tăng 9% nhưng organic giảm 4% (JLPT post-exam). Hit rate: 2/4 = 50%.
Logic: ASA bidding trên keywords mà organic cũng rank → paid "bắt" users lẽ ra install organic.
  Đặc biệt nếu brand keywords (Mazii, マジー) chiếm tỷ trọng lớn trong ASA.
Test design:
  - Action: Reduce ASA brand keyword bids 30% trong 4 tuần
  - Control: Giữ nguyên generic keyword bids
  - Metric: Organic StoreSearch installs, Total installs (paid + organic)
  - Duration: 4 tuần (ngoài JLPT season)
  - Success criteria: Organic tăng >15% VÀ total installs giảm <5%
Handoff: ua-paid-ads-specialist (kiểm tra keyword-level data trước khi test)
Status: PROPOSED — cần keyword-level data từ ASA trước
```

```
[UA HYPOTHESIS — Type: Halo]
[Confidence: Thấp]
Market: JP iOS
Channels involved: FB/Display Ads ↔ Store Search volume
Observation: FB JP ran sporadically. Khi FB active (T1-T2/25, T8-T10/25),
  organic không tăng tương ứng → halo effect unlikely cho JP.
Negative cases: T1-T2/25 FB spend ~80M → organic 14K. T4-T6/25 FB gần 0 → organic 20K.
  Ngược hướng dự đoán. Hit rate: 0/2 = 0%.
Logic: FB ads JP tạo awareness → user search trên store. Nhưng volume quá nhỏ.
Test design: Không recommend test. Volume FB JP quá nhỏ để có halo effect measurable.
Status: CONCLUDED — REJECTED (insufficient volume + no positive signal)
```

---

## 10. Action Plan tổng hợp

| # | Action | Source | Priority | Expected Impact | Metric | Handoff | Timeline |
|---|--------|--------|----------|-----------------|--------|---------|----------|
| 1 | **Hoàn thành 6 ASO actions** (metadata, rating, In-App Event) | Anomaly A1, Dim 3 | **P0** | Organic +15-25%, Browse PPV Rate +0.5% | StoreSearch installs, Browse installs | ASO Producer/Specialist | T4-T5/2026 (đang Processing) |
| 2 | **Kill FB JP** — chuyển budget sang ASA hoặc hold | Section 3.3 | **P0** | Save 5-20M/tháng waste, blended CPI giảm | CPI, waste eliminated | UA Leader | Immediate |
| 3 | **ASA keyword defense** — tăng bid 40 keywords at risk | Cross-channel P1 | **P1** | Protect organic rankings | Keyword positions, impression share | Paid Ads Specialist | T4/2026 |
| 4 | **Investigate ASA keyword-level**: brand vs generic split | Hypothesis | **P1** | Data cho cannibalization test | — | Paid Ads Specialist | T4/2026 |
| 5 | **JLPT seasonal coordination** — plan cho Jul & Dec 2026 | Cross-channel P0 | **P1** | Capture peak seasonal traffic | Installs during JLPT windows | UA Leader + ASO + Paid | T5/2026 (plan), T6 + T10 (execute) |
| 6 | **Investigate AppReferrer drop** — tìm referral source đã mất | Anomaly A6 | **P2** | Potential organic recovery +500-1,000/mo | AppReferrer installs | ASO Specialist | T4/2026 |
| 7 | **Request Q1 2026 BusMetrics export** | Data gap | **P2** | Enable proper Q1 2026 analysis | — | Data team | Immediate |
| 8 | **Request retention data** (D1/D7/D30, paid vs organic) | Dim 5 gap | **P2** | Enable post-install quality scoring | D7 retention, LTV comparison | Data/Product team | T4/2026 |
| 9 | **CR drop investigation** — tại sao CR 10.6% → 5.7%? | Anomaly A4 | **P1** | Monetization improvement | CR, FO count | Growth Strategist / Monetization | T4/2026 |
| 10 | **Paid channel diversification research** — alternative to ASA cho iOS | Dim 4 | **P2** | Reduce single-channel dependency | Channel count, blended CPI | UA Leader | Q2/2026 |

---

## 11. Câu hỏi cần xác nhận

1. **Mar 4 anomaly:** 10,389 organic users trong 1 ngày — anh có biết event gì xảy ra ngày đó không? Hay data tracking issue?
2. **FB JP:** Confirm kill? Hay muốn test thêm 1 tháng với budget thấp (5M)?
3. **ASA keyword data:** Anh có access ASA dashboard để export keyword-level performance không? (brand vs generic breakdown)
4. **BusMetrics Q1 2026:** File chưa export — anh có thể export để complete analysis không?
5. **Retention data:** Có D1/D7 retention chia theo acquisition source (paid vs organic) không?
6. **CR drop T7-T12:** Product team có thay đổi gì trong app giai đoạn này (paywall, pricing, onboarding) gây giảm CR?
7. **AppReferrer:** Trước T3/2025, Mazii có cross-promotion nào với app khác (Todaii? Migii?) bị dừng không?

---

## Caveats & Limitations

1. **BusMetrics chỉ có 2025** — Q1 2026 dùng proxy từ Paid Ads + ASC. Không có User Tổng, Revenue, FO count cho Q1 2026.
2. **Google Ads data trong Paid Ads file chứa cả Android** — không tách được iOS portion. Phân tích iOS paid focus ASA + partial FB.
3. **Correlation ≠ causation** — negative correlation ME vs Organic bị confounded bởi JLPT seasonality. KHÔNG action based on this alone.
4. **No retention data** — Post-install quality scoring bị limited. Dimension 5 score là estimate.
5. **ASC vs BusMetrics discrepancy** — Apple count total downloads, Adjust count unique new users. Số tuyệt đối không so sánh trực tiếp cross-source.
6. **Competitor data từ Sensor Tower** — ước lượng ±20%. Revenue comparison đặc biệt unreliable.
7. **Single market analysis** — kết luận áp dụng cho JP iOS only. KHÔNG extrapolate sang market khác.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — report cho leadership, quyết định budget và chiến lược UA JP | Góc phản biện: Logic & Data, Blind Spots, Pre-mortem | Bỏ qua: Feasibility (actions chưa đủ detail), Second-order (không phải pivot) | Ngày: 09/04/2026

### Tổng quan
- **Số lỗ hổng**: 2 Critical, 3 Major, 3 Minor
- **Đánh giá tổng thể**: Reasonable (6.5/10)
- **Tóm tắt 1 dòng**: Data foundation vững, attribution cẩn thận, nhưng executive summary dùng số chưa hiệu chỉnh tạo narrative nghiêm trọng hơn thực tế, và thiếu vài phân tích mà data đã sẵn sàng.

### Domain Checklist Results

**Data Hygiene:** ✅ Platform scope rõ ràng, file đúng, source per metric đầy đủ. Sensor Tower caveat present. Revenue components tách đúng (IAP + Purchase Mobile cho comparison).

**Comparison Rules:** ✅ Không vi phạm cross-market. Cross-channel comparison FB vs ASA CPI dùng trong context kill decision — chấp nhận được.

**Must-Have Sections:** ✅ Đủ 9/9 required sections. Keyword detail thiếu bảng chi tiết (MINOR).

**Domain Fallacies:** ✅ Attribution claims cẩn thận, không vội kết luận causation. ASA CR >100% có caveat. Organic decline xét multi-factor.

---

### Chi tiết phản biện

#### [CRITICAL] C1 — Executive Summary dùng Organic Share Q1 chưa hiệu chỉnh anomaly

- **Góc phản biện**: Logic & Data
- **Vấn đề**: Executive Summary (dòng 34) viết *"Organic Share declining từ 67.3% (Q1) xuống 51.2% (Q4)"*. Nhưng 67.3% là số **chưa hiệu chỉnh** — bao gồm anomaly Mar 4 (10,389 organic users giả trong 1 ngày). Section 2.2 Quarterly Summary hiệu chỉnh Q1 Org% = **~57%***. Vậy decline thực tế là **57% → 51%** (6pp), không phải 67% → 51% (16pp).
- **Tại sao nghiêm trọng**: Executive Summary là phần Sếp đọc 30 giây duy nhất. Narrative "16pp decline" gấp gần 3 lần severity so với thực tế "6pp decline". Sếp có thể ra quyết định khẩn cấp (reallocate budget, escalate) dựa trên mức độ nghiêm trọng bị phóng đại.
- **Gợi ý**: Thay `67.3% (Q1)` bằng `~57% (Q1, hiệu chỉnh)` trong Executive Summary. Ghi rõ: "Organic Share giảm ~6pp trong năm 2025 — moderate decline, không phải crisis."

#### [CRITICAL] C2 — Me/Re tính trên Total Revenue (gồm Admob) — che đậy mức độ thực

- **Góc phản biện**: Logic & Data
- **Vấn đề**: Me/Re = ME Ads Install / Re. Re gồm Admob (chiếm 47.7% revenue JP). Ví dụ T12: Me/Re reported = 10.5%. Nhưng loại Admob → Re = 317M → Me/Re thực = **20.4%** — gấp đôi.
  - Admob là ad revenue thụ động từ existing users. Khi đánh giá "paid acquisition có pay for itself không?", revenue so sánh phải là **user-paid revenue** (IAP + Purchase Mobile), không phải ad revenue.
- **Tại sao nghiêm trọng**: "Me/Re 10.5%" nghe manageable cho mature market. "Me/Re 20.4%" là red flag rõ ràng — paid spend chiếm 1/5 user-paid revenue. Hai narratives dẫn đến quyết định budget khác nhau.
- **Gợi ý**: Bổ sung cột **Me/Re (excl. Admob)** song song với Me/Re total. Hoặc ít nhất ghi caveat: "Me/Re total bao gồm Admob — nếu loại Admob, Me/Re ~20% ở T12."

#### [MAJOR] M1 — ASA CPI "+149%" anchored từ introductory period — phóng đại mức tăng

- **Góc phản biện**: Logic & Data (Anchoring Bias)
- **Vấn đề**: Report claims "ASA CPI tăng +149% trong năm (4,594 → 11,437)". Nhưng T1-T2/2025 là introductory period — ASA chạy chỉ 8-10K impressions, likely chỉ brand keywords, budget 17M. Đây là "low base" tất yếu CPI thấp. So sánh CPI lúc chạy 8K impressions với lúc chạy 28K impressions (4x scale) là **không apple-to-apple**.
  - So sánh fair hơn: T3 (bắt đầu scale, 19K imp) → T12: **6,104 → 11,437 = +87%**. Vẫn đáng lo nhưng bằng 60% con số được trình bày.
- **Tại sao nghiêm trọng**: "CPI +149%" xuất hiện trong Executive Summary — Sếp có thể kết luận ASA đang thất bại hoàn toàn, trong khi thực tế +87% khi scale 3x là mức diminishing returns bình thường (không tốt, nhưng không phải crisis).
- **Gợi ý**: Dùng cả hai frame: "ASA CPI từ baseline 4,271 (T2, pre-scale) lên 11,437 (T12, full scale). Khi so sánh cùng scale: từ 6,104 (T3, bắt đầu scale) lên 11,437 (T12) = +87%."

#### [MAJOR] M2 — BusMetrics vs ASC organic narrative mâu thuẫn, chưa reconcile

- **Góc phản biện**: Blind Spots
- **Vấn đề**: 
  - BusMetrics: Organic declining H2 vs H1 adjusted: -7.3%
  - ASC StoreSearch: Q1 2026 vs Q1 2025 = **+12.7% YoY installs**. Monthly range 9,465-13,330 — stable to growing.
  - Report ghi nhận cả hai (Section 4.1 note YoY positive), nhưng **narrative chung vẫn là "organic declining"** (Executive Summary, Anomaly A1, Dimension 3 scoring).
- **Tại sao nghiêm trọng**: Hai nguồn data kể câu chuyện khác nhau:
  - BusMetrics (Adjust SDK): unique new organic users declining → acquisition issue
  - ASC (Apple): total downloads stable/growing → brand awareness intact
  - Nếu ASC stable nhưng BusMetrics declining → reinstall/returning user rate có thể tăng, hoặc attribution methodology khác. Report không dig vào root cause của discrepancy này.
- **Gợi ý**: Thêm section reconcile: "BusMetrics organic vs ASC organic gap". Possible explanation: ASC đếm reinstalls, BusMetrics đếm unique new. Nếu reinstall tăng → organic acquisition thực sự giảm dù total downloads ổn. Hoặc: Adjust attribution window khác Apple → một số organic bị attribute nhầm thành paid khi ASA scale.

#### [MAJOR] M3 — Competitor Bid War Diagnosis không chạy mặc dù trigger đã đủ

- **Góc phản biện**: Blind Spots
- **Vấn đề**: ASA CPI tăng >15% MoM nhiều lần (T2→T3: +43%, T4→T5: +20%, T8→T9: +35%). Theo SKILL.md Mode 3B, "CPI tăng >15% MoM → Chạy diagnosis" để phân biệt Internal vs External cause.
  - Report gán CPI increase cho "diminishing returns" và "keyword expansion" (internal causes) mà **không check external signal**: CPM trend, impression share changes, competitor bidding activity.
  - Migii JLPT (cùng eUp Group) cũng chạy ASA? JLPT Test AI Sensei (new entrant scaling 33 → 2,035) có chạy ASA aggressive? Không ai kiểm tra.
- **Tại sao nghiêm trọng**: Nếu CPI tăng do competitor bidding → fix = defense/pivot strategy. Nếu do internal diminishing returns → fix = keyword optimization. Hai responses hoàn toàn khác. Report mặc định internal cause mà không eliminate external.
- **Gợi ý**: Chạy Mode 3B Competitor Bid War Diagnosis. Ít nhất: check ASA impression share trend (có trong ASA dashboard), check CPM trend (tính từ data hiện có: Cost / Impressions * 1000).

#### [MINOR] m1 — Browse gọi "low-hanging fruit" có thể overstate

- **Góc phản biện**: Logic & Data
- **Vấn đề**: Report ghi "PPV Rate cải thiện 1% = +1,130 PPV → ~370 thêm installs/tháng. Low-hanging fruit nếu có video + events." Nhưng:
  - Browse intent rất thấp (user đang lướt, không search)
  - Tạo App Preview Video = resource đáng kể (rejected do thiếu resource/budget — xem ASO actions)
  - "Low-hanging fruit" implies easy win — thực tế cần video production mà team không có budget
- **Gợi ý**: Đổi thành "potential opportunity nếu có video resource" thay vì "low-hanging fruit".

#### [MINOR] m2 — Migii JLPT nội bộ eUp Group — elephant in the room

- **Góc phản biện**: Blind Spots
- **Vấn đề**: Migii JLPT là competitor #1 về downloads VÀ cùng eUp Group. Report ghi nhận sự kiện nhưng không address:
  - Mazii và Migii có shared ASA keyword pool không? (cùng target "JLPT", "日本語")
  - Budget eUp có chia giữa 2 app? (Mazii budget bị limit vì Migii cũng cần budget?)
  - Có portfolio strategy nào? (Mazii focus dictionary/general, Migii focus JLPT exam?)
- **Gợi ý**: Flag cho leadership: "Cần clarity về portfolio strategy Mazii vs Migii — hiện tại phân tích Mazii isolated nhưng resource allocation có thể bị ảnh hưởng bởi sibling apps."

#### [MINOR] m3 — Google Ads iOS contribution "dưới 5%" là ước lượng không có basis

- **Góc phản biện**: Logic & Data
- **Vấn đề**: Report ghi Google Ads "chủ yếu Android, <5% iOS" nhưng không có data support. Google UAC chạy cross-platform; tỷ lệ iOS phụ thuộc campaign setup. Nếu 10% iOS → ~46K installs unaccounted.
- **Gợi ý**: Ghi rõ "ước lượng, cần verify từ Google Ads dashboard" và note potential impact nếu tỷ lệ khác.

---

### Pre-mortem: 3 kịch bản thất bại

**1. "ASO Overhaul hoàn thành nhưng organic không tăng"** (Xác suất: **Trung bình**)
- **Nguyên nhân:** Metadata được viết từ VN perspective — team không có native JP reviewer. 25% reviews trên Play Store JP bằng tiếng Nhật, 40% bằng tiếng Việt → listing có thể reflect audience VN ở JP hơn là native Japanese learners. ASO optimized cho keywords VN users search, không phải keywords JP market actually search. Kết quả: impressions không tăng dù metadata đầy hơn.
- **Dấu hiệu cảnh báo sớm:** Sau 4 tuần deploy → StoreSearch impressions JP không tăng >5%. PPV Rate không cải thiện. Keyword rankings cho target keywords không move.

**2. "Kill FB JP → mất learning opportunity đúng lúc CPI đang improve"** (Xác suất: **Thấp-Trung bình**)
- **Nguyên nhân:** FB JP T1-T2/2026 CPI giảm xuống 10-12K (từ 23-44K trước đó). Đây có thể là dấu hiệu creative/targeting mới hoạt động. Kill ngay = đóng cửa trước khi biết liệu improvement có bền vững. Nếu ASA hit hard ceiling (đã thấy diminishing returns), Mazii sẽ có 0 non-search channels cho iOS JP.
- **Dấu hiệu cảnh báo sớm:** ASA CPI tiếp tục tăng dù optimize → cần channel backup nhưng đã kill FB.

**3. "Organic thực sự giảm do competitor ASO, không phải Mazii ASO yếu"** (Xác suất: **Trung bình**)
- **Nguyên nhân:** JLPT Test AI Sensei scale từ 33 → 2,035 installs/tháng. Nếu app này optimize ASO aggressively (keyword-rich title, video, events), nó chiếm impression share từ Mazii. Mazii ASO overhaul cải thiện Mazii listing nhưng competitor đã chiếm vị trí → net effect là 0. Report không check competitor ASO activity.
- **Dấu hiệu cảnh báo sớm:** Sau ASO deploy, impressions Mazii không tăng nhưng competitor rankings cho target keywords cải thiện (visible trong ASA keyword intelligence hoặc Sensor Tower).

---

### Kill Question

> **Organic Share giảm từ ~57% xuống 51% — nhưng ASC StoreSearch installs ổn định (~10K/tháng suốt 2025) và tăng YoY Q1 2026. Vậy "organic decline" trong BusMetrics đến từ đâu — BusMetrics đếm ít organic hơn (attribution leakage sang paid khi ASA scale?), hay reinstall rate thay đổi, hay User Organic trong BusMetrics bao gồm component nào mà ASC không đếm? Nếu không trả lời được, toàn bộ "organic declining" narrative và Dimension 3 scoring cần xem lại.**
