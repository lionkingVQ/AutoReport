# ASO Diagnostic — Đài Loan (TW) T3/2026

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 12/04/2026 |
| Period | T3/2026 |
| Sản phẩm | Mazii (MA) |
| So sánh với | T2/2026 (PoP), T3/2025 (YoY) |
| Nguồn dữ liệu | App Store Connect (iOS), Google Play Console (Android), Sensor Tower (Market Share), Internal KW Ranking |
| Phân tích bởi | ASO Specialist |
| Yêu cầu bởi | UA Leader - TrungDT |

---

## Executive Summary

Phân tích trả lời 4 câu hỏi từ UA Leader:

1. **iOS StoreSearch PPV Rate** tiếp tục giảm, T3/2026 = 5.56%. Tuy nhiên so PoP (T2 = 6.60%) giảm -1.0pp, so YoY (T3/2025 = 9.31%) giảm -3.75pp. Nguyên nhân chính: keyword ranking erosion trên generic Traditional Chinese keywords, listing metadata chưa optimize cho TW, và competitive pressure từ MOJi + MARU.

2. **Category change 26/03** (Education+Productivity -> Reference+Education): Browse Impression tăng 5x nhưng PPV Rate giảm còn 1.3% ở giai đoạn post-change. Category mới mang traffic không match intent. Recommendation: evaluate revert.

3. **Android keyword coverage**: Chỉ ~40 visitors/ngày từ keyword search. Generic Traditional Chinese keywords (日文, 日文字典, 日語) giảm 7-59% YoY. Branded keywords (mazii) cũng giảm 40%. Total keyword visitors = 1,288/tháng, giảm -5.6% PoP và ước tính -5% YoY.

4. **Competitor comparison**: MARU dẫn download 1.5x, MOJi辞書 native TW/CN market với pricing thấp ($7.99/năm) và ecosystem 6+ apps. Mazii listing chưa compete trên Traditional Chinese localization.

---

## 1. iOS Listing Assessment

### 1.1 Metadata hiện trạng (trong period T3/2026)

| Thành phần | Tình trạng | Nhận xét |
|------------|-----------|----------|
| **App Name** | "Mazii - Japanese Dictionary JLPT" (đổi 11/04, SAU period phân tích) | Trong T3: tên cũ, chưa chứa Traditional Chinese keyword |
| **Icon** | Logo cũ (đổi sang mascot 10/04, SAU period) | Trong T3: chưa cập nhật |
| **Subtitle** | Chưa có dữ liệu trực tiếp — từ report trước: chưa optimize Traditional Chinese | Cần verify |
| **Keyword Field** | Từ KW Ranking: nhiều generic TW keywords rank thấp hoặc mất rank | Thiếu coverage |
| **Category** | Education+Productivity (trước 26/03) -> Reference+Education (từ 26/03) | Xem mục 3 |

**Vấn đề metadata:**
- App name và subtitle trong T3/2026 không chứa Traditional Chinese keywords (日文字典, 日語學習, JLPT). Đây là bottleneck chính cho StoreSearch impressions tại TW.
- MOJi辞書 và MARU có title bằng tiếng Nhật + Traditional Chinese, phù hợp search behavior của user TW.

### 1.2 Keyword Ranking (iOS, snapshot từ data Sensor Tower)

| Keyword | Rank | Traffic Score | Difficulty | Status | Ghi chú |
|---------|------|--------------|------------|--------|---------|
| mazii | 1 | 3.8 | 7.09 | Safe | Branded |
| 日文字典 | 2 | 3.0 | 7.98 | Safe | Generic, difficulty cao |
| jlpt learn | 3 | 0.5 | 7.40 | — | Traffic thấp |
| migii jlpt | 4 | 3.4 | 6.57 | Threatened | Competitor/sibling |
| 日本語辞書 | 7 | 6.6 | 7.42 | Critical | Traffic cao, rank trung bình |
| 日本語 | 11 | 5.1 | 7.12 | Threatened | Nên ở top 5 |
| 日文學習 | 13 | 5.1 | 7.25 | Threatened | Nên ở top 5 |
| jlpt | 14 | 3.0 | 6.21 | Threatened | Core keyword, rank quá thấp |
| jlpt n3 | 42 | 0.5 | 5.42 | — | Không visible |
| jlpt n2 | 53 | 0.5 | 5.46 | — | Không visible |
| 辞書 | 147 | 7.9 | 7.52 | Critical | Traffic cao nhất, rank 147 |
| 字典 | 184 | 5.1 | 6.75 | Threatened | Không visible |
| jlpt n5 | 131 | 0.5 | 5.16 | — | Không visible |

**Phát hiện:**
- **7/15 tracked keywords** ở trạng thái Threatened hoặc Critical.
- Keyword "辞書" (dictionary tiếng Nhật) có Traffic Score 7.9 (cao nhất) nhưng Mazii rank #147 — gần như invisible.
- "字典" (dictionary tiếng Trung) Traffic Score 5.1 nhưng rank #184.
- Tất cả JLPT level keywords (n1-n5) không có rank hoặc rank >40.
- **KW Downloads tập trung branded**: "mazii" = 65.6% tổng KW Downloads (6,424/9,795). Generic chỉ 34%.

### 1.3 Rating

Từ data đối thủ: MOJi辞書 iOS 4.8, Shirabe Jisho 4.9, Bunpo 4.9. Mazii cần maintain rating tương đương hoặc cao hơn 4.5 để cạnh tranh tại TW.

---

## 2. iOS Funnel Diagnosis — Per Traffic Source

### 2.1 Tổng quan T3/2026 vs T2/2026 (PoP) vs T3/2025 (YoY)

**T3/2026:**

| Source | Impressions | PPV | Installs | PPV Rate | Install CR | % Total Install |
|--------|------------|-----|----------|----------|------------|----------------|
| AppReferrer | 4,780 | 4,780 | 2,588 | 100% | 54.1% | 53.9% |
| StoreSearch | 37,171 | 2,068 | 1,884 | 5.56% | 91.1% | 39.2% |
| Browse | 42,709 | 1,240 | 228 | 2.90% | 18.4% | 4.7% |
| WebReferrer | 115 | 115 | 98 | 100% | 85.2% | 2.0% |
| **Tổng** | **84,775** | **8,203** | **4,798** | — | — | **100%** |

**T2/2026:**

| Source | Impressions | PPV | Installs | PPV Rate | Install CR | % Total Install |
|--------|------------|-----|----------|----------|------------|----------------|
| AppReferrer | 3,454 | 3,454 | 1,675 | 100% | 48.5% | 51.0% |
| StoreSearch | 22,381 | 1,476 | 1,334 | 6.60% | 90.4% | 40.6% |
| Browse | 55,868 | 1,088 | 195 | 1.95% | 17.9% | 5.9% |
| WebReferrer | 103 | 103 | 78 | 100% | 75.7% | 2.4% |
| **Tổng** | **81,806** | **6,121** | **3,282** | — | — | **100%** |

**T3/2025:**

| Source | Impressions | PPV | Installs | PPV Rate | Install CR | % Total Install |
|--------|------------|-----|----------|----------|------------|----------------|
| AppReferrer | 8,862 | 8,862 | 5,362 | 100% | 60.5% | 62.7% |
| StoreSearch | 26,913 | 2,505 | 2,756 | 9.31% | 110.0%* | 32.2% |
| Browse | 76,498 | 1,843 | 347 | 2.41% | 18.8% | 4.1% |
| WebReferrer | 197 | 197 | 61 | 100% | 31.0% | 0.7% |
| **Tổng** | **112,470** | **13,407** | **8,526** | — | — | **100%** |

> *Install/PPV > 100% là do user có thể install trực tiếp từ search results mà không qua Product Page (Apple report install từ search result riêng).

### 2.2 So sánh PoP và YoY

| Metric | T3/2026 | T2/2026 | PoP % | T3/2025 | YoY % |
|--------|---------|---------|-------|---------|-------|
| **Total Install** | 4,798 | 3,282 | **+46.1%** | 8,526 | **-43.7%** |
| **StoreSearch Imp** | 37,171 | 22,381 | **+66.1%** | 26,913 | **+38.1%** |
| **StoreSearch PPV** | 2,068 | 1,476 | +40.1% | 2,505 | -17.5% |
| **StoreSearch Install** | 1,884 | 1,334 | **+41.2%** | 2,756 | **-31.6%** |
| **StoreSearch PPV Rate** | 5.56% | 6.60% | **-1.04pp** | 9.31% | **-3.75pp** |
| **StoreSearch Install CR** | 91.1% | 90.4% | +0.7pp | 110.0%* | — |
| **Browse Imp** | 42,709 | 55,868 | -23.6% | 76,498 | -44.2% |
| **Browse PPV Rate** | 2.90% | 1.95% | +0.95pp | 2.41% | +0.49pp |
| **AppReferrer Install** | 2,588 | 1,675 | **+54.5%** | 5,362 | **-51.7%** |

**Phân tích:**

**PoP (vs T2):** Total install tăng +46.1%. Tất cả sources đều tăng. Đây là tín hiệu positive: StoreSearch Impression tăng +66% (có thể seasonal hoặc do tăng search volume cuối Q1). Tuy nhiên PPV Rate StoreSearch giảm -1.04pp — nhiều impressions hơn nhưng tỷ lệ click vào listing thấp hơn.

**YoY (vs T3/2025):** Total install giảm -43.7%. AppReferrer giảm -51.7% (mất hơn nửa). StoreSearch Install giảm -31.6% dù Impression tăng +38.1% — nghĩa là PPV Rate giảm từ 9.31% xuống 5.56% là nguyên nhân trực tiếp khiến nhiều impressions hơn nhưng ít installs hơn.

### 2.3 Focus: StoreSearch PPV Rate Decline (Question 1)

**PPV Rate trend:**
- T3/2025: 9.31%
- T1/2026: 6.31% (từ report trước)
- T2/2026: 6.60%
- T3/2026: 5.56%

**Giảm -3.75pp YoY (từ 9.31% xuống 5.56%).** Giảm -1.04pp PoP (từ 6.60% xuống 5.56%).

**Nguyên nhân (dựa trên evidence):**

| # | Nguyên nhân | Evidence | Confidence |
|---|-----------|----------|------------|
| 1 | **Keyword ranking erosion trên generic TW keywords** | 7/15 tracked keywords Threatened/Critical; 辞書 rank #147, 字典 rank #184 — user search generic keywords nhưng Mazii không xuất hiện ở top positions, dẫn đến impression nhưng listing hiển thị ở vị trí thấp → ít click | Verified |
| 2 | **Metadata chưa optimize Traditional Chinese** | Title bằng tiếng Anh "Mazii - Japanese Dictionary JLPT", không chứa 日文字典 hoặc 日語. Khi xuất hiện trong search results, user TW không nhận ra app này relevant | Likely |
| 3 | **StoreSearch Impression tăng +66% PoP nhưng từ long-tail keywords** | Nhiều impressions mới có thể từ less-relevant searches → PPV Rate bị diluted. Impression tăng nhiều hơn PPV tăng (+40.1% vs +66.1%) | Likely |
| 4 | **Icon cũ (logo) ít thu hút trên search results** | Browse PPV Rate cũng thấp (2.90%). Icon là element đầu tiên user thấy trong search results và browse. Đối thủ có icon nhận dạng tốt hơn | Assumption |

**Lưu ý:** Install CR từ PPV rất cao (91.1%) — product page convert tốt. Bottleneck nằm ở bước Impression -> PPV (user thấy listing trong search results nhưng không click vào).

### 2.4 Phân tích daily pattern T3/2026 — Pre vs Post Category Change

Ngày đổi category: 26/03/2026.

**Pre-change (01-25/03): Browse Impression**
- Tổng Browse Impression: 19,962 (25 ngày)
- Trung bình/ngày: 799
- Browse PPV: 948
- Browse PPV Rate: 948/19,962 = 4.75%
- Browse Install: 194

**Post-change (26-31/03): Browse Impression**
- Tổng Browse Impression: 22,713 (6 ngày)
- Trung bình/ngày: 3,786 — tăng **4.7x**
- Browse PPV: 299
- Browse PPV Rate: 299/22,713 = 1.32%
- Browse Install: 39

**Tổng hợp impact:**

| Metric | Pre-change (25 ngày) | Post-change (6 ngày) | Thay đổi (daily avg) |
|--------|---------------------|---------------------|---------------------|
| Browse Imp/ngày | 799 | 3,786 | **+374%** |
| Browse PPV Rate | 4.75% | 1.32% | **-3.43pp** |
| Browse Install/ngày | 7.8 | 6.5 | -16.4% |
| StoreSearch Imp/ngày | 1,177 | 1,301 | +10.5% |

**Nhận xét:** Category mới (Reference+Education) đưa app vào danh mục có nhiều traffic browse hơn, nhưng user trong category Reference không match intent với app học tiếng Nhật. Kết quả: impressions tăng nhiều nhưng install thực tế giảm. Browse Install/ngày giảm từ 7.8 xuống 6.5 dù impressions tăng gần 5x.

---

## 3. iOS Category Change Impact Assessment (Question 2)

### 3.1 Trước và sau đổi category

| Metric | Education+Productivity (pre-26/03) | Reference+Education (post-26/03) |
|--------|-----------------------------------|--------------------------------|
| Browse Imp/ngày | 799 | 3,786 |
| Browse PPV Rate | 4.75% | 1.32% |
| Browse Install/ngày | 7.8 | 6.5 |
| Browse PPV/ngày | 37.9 | 49.8 |

### 3.2 Đánh giá

**Argument cho category mới (Reference+Education):**
- PPV tuyệt đối tăng: 37.9 → 49.8 PPV/ngày (+31%)
- Dictionary app thuộc Reference về bản chất
- Nếu optimize listing cho category này (icon, subtitle rõ hơn "dictionary"), PPV Rate có thể cải thiện

**Argument chống category mới:**
- Install/ngày giảm 7.8 → 6.5 (-16.4%) dù impressions tăng 5x
- PPV Rate collapse từ 4.75% xuống 1.32% — user browse Reference category không recognize app
- Traffic mới chất lượng thấp: Install CR từ PPV cũng giảm (194/948 = 20.5% pre vs 39/299 = 13.0% post)
- Category "Education" trước đây phù hợp hơn cho user intent "học tiếng Nhật"

### 3.3 Kết luận

> **Type:** Observation + Recommendation | **Confidence:** Likely

Category mới tạo thêm impressions nhưng không tạo thêm installs. PPV Rate 1.32% cho thấy user browse Reference không nhận ra Mazii là app phù hợp. Trong ngắn hạn, category cũ (Education+Productivity) phù hợp hơn cho conversion. Trong dài hạn, nếu giữ Reference, cần optimize listing elements (icon, subtitle, screenshots) để communicate "dictionary" rõ hơn.

**Recommendation:** Nếu mục tiêu là maximize installs ngắn hạn, evaluate revert về Education+Productivity. Nếu giữ Reference, cần redesign icon + subtitle cho rõ "日文字典" identity.

---

## 4. Android Listing Assessment

### 4.1 Store Visitors & Installs — T3/2026

**Android Store TW T3/2026** (tính từ daily data):

| Metric | T3/2026 | T2/2026 | PoP % | T3/2025 | YoY % |
|--------|---------|---------|-------|---------|-------|
| **Store Visitors** | 10,906 | 11,179 | -2.4% | 12,806 | **-14.8%** |
| **Store Installs** | 3,257 | 3,821 | -14.8% | 4,919 | **-33.8%** |
| **Store CR** | 29.9% | 34.2% | -4.3pp | 38.4% | -8.5pp |

> Lưu ý: Giá trị từ daily data, đã parse theo VN locale (không có dấu . thousands separator trong daily numbers vì giá trị < 1,000/ngày).

**Peer benchmark (từ Store Total file, toàn kỳ):**

| Metric | Mazii TW | Peer P25 | Peer P50 | Peer P75 |
|--------|----------|----------|----------|----------|
| Store CR | 30.57% | 25% | 42.86% | 66.67% |

Mazii TW Store CR nằm giữa P25 và P50 — nửa dưới so với peer, nhưng trên P25.

**So sánh với report trước (T1/2026):** Store CR T1 = 31.4%, T3 = 29.9% — giảm nhẹ. Visitors T1 = 8,341 (31 ngày) → daily avg = 269. T3 = 10,906 (31 ngày) → daily avg = 352. PoP tăng visitors so với T1.

### 4.2 Store CR trend ngày — phát hiện improvement cuối tháng

Từ daily data T3/2026, CR có xu hướng tăng cuối tháng:

| Giai đoạn | Avg Daily Visitors | Avg Daily Installs | CR trung bình |
|-----------|-------------------|-------------------|--------------|
| 01-12/03 | 351 | 99 | 28.3% |
| 13-25/03 | 358 | 101 | 28.3% |
| 26-31/03 | 371 | 135 | **36.4%** |

Giai đoạn 26-31/03 có CR tăng đáng kể lên 36.4%. Có thể liên quan đến release 6.8.0/6.8.1/6.8.2 trong giai đoạn này, hoặc seasonal. Google Play cũng note "cập nhật chỉ số thu nạp" từ 13/03 — có thể ảnh hưởng methodology đếm.

---

## 5. Android Keyword Analysis (Question 3)

### 5.1 Keyword Visitors T3/2026

**Android Keyword TW T3/2026** (tính từ daily data):

| Metric | T3/2026 | T2/2026 | PoP % | T3/2025 | YoY % |
|--------|---------|---------|-------|---------|-------|
| **KW Visitors** | 1,288 | 1,164 | +10.6% | 1,359 | **-5.2%** |
| **KW Installs** | 332 | 282 | +17.7% | 464 | **-28.4%** |
| **KW CR** | 25.8% | 24.2% | +1.6pp | 34.1% | -8.3pp |
| **KW Visitors/ngày** | 41.5 | 41.6 | -0.1% | 43.8 | -5.2% |

> T2/2026 có 28 ngày, T3/2026 có 31 ngày. Daily avg so sánh chính xác hơn totals.

**Nhận xét:** Keyword visitors/ngày ổn định PoP (~41-42/ngày) nhưng giảm -5.2% YoY (từ ~44/ngày). CR giảm -8.3pp YoY — listing conversion từ keyword search kém hơn năm trước.

### 5.2 Top Keywords (Android, Play Console Total file — toàn kỳ 2025-Q1/2026)

| Keyword | Visitors | vs Kỳ trước | Installs | CR | Nhóm |
|---------|----------|------------|----------|-----|------|
| mazii | 6,898 | -40.2% | 2,036 | 29.5% | Branded |
| Khác | 5,249 | -93.5% | 1,909 | 36.4% | Long-tail |
| 日文 | 1,313 | -7.0% | 441 | 33.6% | Generic TW |
| mazii app | 933 | -40.8% | 216 | 23.2% | Branded |
| 日文字典 | 594 | -59.0% | 300 | 50.5% | Generic TW |
| 日語 | 386 | -50.3% | 123 | 31.9% | Generic TW |
| mazzi/mazil/mazi | 907 | ~-40% | 266 | 29.3% | Brand misspelling |
| 日語词典/日本語 | ~47 | -80%+ | ~14 | ~30% | Generic TW |
| jlpt | 23 | -68.1% | 6 | 26.1% | Generic EN |

**Phát hiện:**

1. **Branded keywords (mazii + variants) chiếm ~52% visitors** (8,838/17,170). Giảm đồng loạt ~40% — brand awareness TW đang suy giảm.

2. **Generic TW keywords coverage hẹp:** Chỉ 3 keywords Traditional Chinese có > 100 visitors: 日文 (1,313), 日文字典 (594), 日語 (386). Tổng = 2,293 visitors.

3. **Keywords đang thiếu hoặc visitor cực thấp:**
   - 日本語辞書 — không nằm trong top
   - 日文學習 — không nằm trong top
   - 日文翻譯 — không tracking
   - JLPT n1-n5 — chỉ 23 visitors cho "jlpt"
   - 漢字, 辞書, 字典 — 29-34 visitors mỗi keyword

4. **"Khác" giảm -93.5%** — Long-tail keywords mất visibility. Có thể do Play Console algorithm thay đổi cách phân loại, hoặc thực sự mất organic discoverability trên long-tail.

5. **日文字典 có CR cao nhất (50.5%)** — user tìm "日文字典" (Japanese dictionary tiếng Trung) convert tốt. Đây là keyword cần đẩy visibility.

### 5.3 Android Play Store Title/Short Description Assessment

**Hiện trạng (trong T3/2026):**
- Title: "Mazii - Japanese Dictionary JLPT" (tiếng Anh)
- Short description: Không có dữ liệu trực tiếp, nhưng từ keyword ranking data, app không rank cho nhiều Generic TW keywords

**Vấn đề:**
- Title hoàn toàn bằng tiếng Anh — không chứa Traditional Chinese keywords
- User TW search bằng Traditional Chinese (日文字典, 日語, 日文) nhưng title không match
- Short description (nếu cũng bằng tiếng Anh) sẽ miss indexing cho TW keywords

**Recommendation:** Thêm Traditional Chinese vào title hoặc short description:
- Ví dụ title: "Mazii - 日文字典・日語學習・JLPT" (30 ký tự)
- Hoặc: "Mazii 日文字典 - Japanese Dictionary JLPT" (nếu giữ EN)

---

## 6. Competitor ASO Comparison (Question 4)

### 6.1 iOS App Store TW

| Thành phần | Mazii | MARU | MOJi辞書 |
|------------|-------|------|---------|
| **DL (iOS 2025)** | ~52K (#2) | ~79.5K (#1) | Revenue #2 |
| **Title language** | Tiếng Anh | Tiếng Nhật + TW | Tiếng Nhật + CN/TW |
| **TW keywords trong title** | Không | Có | Có |
| **Icon** | Logo text (T3/2026) | Character/mascot | Distinctive blue |
| **Screenshots TW** | Chưa verify | Chưa verify | Traditional Chinese native |
| **Rating** | Cần verify | Cần verify | iOS 4.8 |
| **Pricing** | Higher tier | Cần verify | $7.99/năm |
| **Ecosystem** | Standalone + Todaii/Migii | Standalone | 6+ apps (MOJiTest, MOJiKaiwa, MOJi Reading...) |

### 6.2 Android Play Store TW

| Thành phần | Mazii | MARU | MOJi辞書 |
|------------|-------|------|---------|
| **Store CR TW** | 30.6% (giữa P25-P50) | Không có data | Android 3.9 rating |
| **Title TW keywords** | Không | Cần verify | Có |
| **Short desc TW** | Cần verify | Cần verify | Traditional Chinese |

### 6.3 Competitive Gaps chính

| Gap | Mô tả | Impact |
|-----|--------|--------|
| **Title localization** | Mazii title tiếng Anh, đối thủ có Traditional Chinese | Mất visibility trên TW keyword search |
| **Ecosystem cross-refer** | MOJi có 6+ apps → cross-refer traffic. Mazii có Todaii/Migii nhưng chưa leverage đủ | AppReferrer ~54% install cho thấy cross-refer quan trọng |
| **Pricing** | MOJi $7.99/năm — thấp hơn Mazii | Ảnh hưởng conversion sau install |
| **TW market native** | MOJi root market = CN/TW. MARU focus JP+TW. Mazii root market = VN | Content, UX, marketing language chưa native TW |

---

## 7. Recommendations

### 7.1 Ưu tiên CAO — Trong 2 tuần

| # | Action | Metric Target | Rationale |
|---|--------|--------------|-----------|
| A1 | **Thêm Traditional Chinese keywords vào iOS subtitle** | StoreSearch PPV Rate target 7%+ (hiện 5.56%) | Subtitle hiển thị trên search results → ảnh hưởng trực tiếp PPV Rate |
| A2 | **Rà soát iOS keyword field** — thêm: 辞書, 字典, 日文學習, 日文翻譯, JLPT N1-N5 | Rank mới cho 辞書 (hiện #147), 字典 (#184) | Hai keywords có Traffic Score 7.9 và 5.1 nhưng gần như invisible |
| A3 | **Android title localize** — thêm "日文字典" hoặc "日語" vào title | KW visitors target +20% (50/ngày vs hiện 42/ngày) | Title là field có weight cao nhất cho Play Store indexing |

### 7.2 Ưu tiên CAO — Trong 1 tháng

| # | Action | Metric Target | Rationale |
|---|--------|--------------|-----------|
| B1 | **Evaluate category revert** (Reference+Education → Education+Productivity) | Browse Install/ngày target 8+ (hiện 6.5 post-change) | Browse PPV Rate 1.32% post-change vs 4.75% pre-change |
| B2 | **Screenshot redesign cho TW** — Traditional Chinese text, highlight "字典" USP | Browse PPV Rate target 4%+ | Icon + screenshot là primary browse conversion elements |
| B3 | **Xác định AppReferrer source** — check branch.io / Firebase Deep Link | Giảm dependency risk | AppReferrer = 54% install, source chưa biết |

### 7.3 Ưu tiên TRUNG BÌNH — Trong 1 quý

| # | Action | Metric Target | Rationale |
|---|--------|--------------|-----------|
| C1 | **Android short description optimize TW** | Store CR target 35% (hiện 30%) | Short description ảnh hưởng cả indexing và conversion |
| C2 | **In-app review prompt cho TW users** | Rating maintain 4.5+ | Social proof cần cho competitive market |
| C3 | **Explore Apple Search Ads TW** — bid trên 日文字典, 日語, JLPT | Recover StoreSearch share | Paid search bổ trợ organic ranking |

### 7.4 Metrics theo dõi

| KPI | Baseline T3/2026 | Target T5/2026 | Nguồn |
|-----|-------------------|----------------|-------|
| iOS StoreSearch PPV Rate | 5.56% | 7.0% | ASC |
| iOS StoreSearch Install/tháng | 1,884 | 2,200 | ASC |
| iOS Browse PPV Rate | 2.90% (4.75% pre-change) | 4.0% | ASC |
| Android KW Visitors/ngày | 42 | 50 | Play Console |
| Android Store CR TW | 30% | 35% | Play Console |
| iOS keyword 辞書 rank | #147 | Top 20 | Sensor Tower |
| iOS keyword 字典 rank | #184 | Top 30 | Sensor Tower |

---

## 8. Data Gaps

| # | Data thiếu | Cần để | Cách lấy |
|---|-----------|--------|----------|
| 1 | **Mazii current metadata (iOS subtitle, keyword field, Play Store short description) — exact text** | Verify localization status, plan optimization | Export từ ASC và Play Console |
| 2 | **MARU và MOJi辞書 listing metadata** | Competitive comparison chi tiết | Sensor Tower hoặc manual App Store/Play Store check |
| 3 | **AppReferrer source breakdown** | Xác định nguồn 54% installs | Branch.io / Firebase Deep Link analytics |
| 4 | **iOS rating hiện tại Mazii TW** | So sánh vs đối thủ | ASC hoặc App Store |
| 5 | **Keyword search volume TW 2026** | Verify keyword traffic thay đổi | Sensor Tower update |
| 6 | **Screenshot set hiện tại cho TW** | Audit visual competitiveness | Manual check |

---

## 9. So sánh với report trước (T10/2025-T1/2026)

Report trước (`tw_aso_all_20260410_diagnostic_2025-10_2026-01.md`) đã chẩn đoán 5 root causes. Cập nhật status T3/2026:

| Root Cause (report trước) | Status T3/2026 |
|--------------------------|----------------|
| 1. Keyword ranking erosion | **Tiếp tục** — 7/15 keywords vẫn Threatened/Critical. StoreSearch PPV Rate tiếp tục giảm (5.56% vs 6.31% T1) |
| 2. Brand halo effect mất (paid ads cắt) | **Tiếp tục** — Android branded KW vẫn giảm 40% |
| 3. Listing competitiveness | **Chưa cải thiện** — Store CR Android 30%, iOS Browse PPV Rate 2.9% |
| 4. AppReferrer dependency | **Tăng** — từ 51% T1 lên 54% T3. Source vẫn chưa xác định |
| 5. MOJi competitive pressure | **Tiếp tục** — MOJi native TW, pricing thấp |

**Mới trong T3:** Category change 26/03 tạo thêm 1 yếu tố ảnh hưởng Browse channel. AppReferrer tăng tuyệt đối (+54.5% PoP) phần nào bù đắp trend giảm YoY.

**Tín hiệu positive T3 vs T1:**
- Total iOS installs: 4,798 T3 vs 3,846 T1 (+24.7%)
- StoreSearch Impression tăng mạnh +66% PoP
- Android Store CR cuối tháng 3 cải thiện lên 36%+

---

*Báo cáo này cần qua phản biện (The Evil) trước khi trình Leadership.*
