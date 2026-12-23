# Đề xuất Chiến lược Q2/2026 — Tất cả thị trường

| | |
|---|---|
| **Report Date** | 12/04/2026 |
| **Period** | Q2/2026 (T4–T6/2026) |
| **So sánh với** | Q1/2026 actual vs KPI target (gap analysis), Q1/2025 (YoY) |
| **Nguồn dữ liệu** | BusMetrics iOS+Adr Q1/2026 + 2025 (tất cả market), Paid Ads cleaned + filtered, ASC iOS, Play Console, Market Metrics 2025, KPI targets 2026, KB (strategy + insights + actions + product) |
| **Phân tích bởi** | Strategic Consultant |
| **Yêu cầu bởi** | Leader MKT - LuongTD |

> **Lưu ý:** Tất cả đơn vị tiền tệ trong report là **VNĐ**. Số liệu Re/ME/CPI lấy từ BusMetrics (iOS + Android), chưa bao gồm Web revenue. Web chiếm ~4% (JP), ~15% (VN), ~3% (TW), ~5% (ID) tổng doanh thu.
> **Sản phẩm:** Mazii (MA)

---

## MỤC LỤC

1. [Tổng quan — 30 giây](#1-tổng-quan--30-giây)
2. [Gap Analysis: Q1/2026 Actual vs KPI Target](#2-gap-analysis-q12026-actual-vs-kpi-target)
3. [JP — Phân tích chi tiết & Đề xuất Q2](#3-jp--57-revenue)
4. [VN — Phân tích chi tiết & Đề xuất Q2](#4-vn--17-revenue)
5. [TW — Phân tích chi tiết & Đề xuất Q2](#5-tw--85-revenue)
6. [ID — Phân tích chi tiết & Đề xuất Q2](#6-id--8-revenue)
7. [US — Tổng quan & Đề xuất Q2](#7-us--2-revenue)
8. [Product Roadmap × Marketing Alignment](#8-product-roadmap--marketing-alignment)
9. [Cross-market: Sequencing & Timeline Q2](#9-cross-market-sequencing--timeline-q2)
10. [Risks & Mitigation](#10-risks--mitigation)
11. [Quality Gate](#11-quality-gate)

---

## 1. TỔNG QUAN — 30 giây

| | |
|---|---|
| **Context** | Q2 = mùa JLPT T7 prep (T4–T6). KPI 2026 đặt mục tiêu Re +23% YoY, Me/Re cải thiện 22.73% → 20.61%. |
| **Phát hiện #1** | **Q1/2026 revenue tất cả market đều dưới KPI target.** JP gap lớn nhất: Re actual 2,090M vs target 3,407M (iOS+Adr, chưa Web). Root cause chính: Admob sụt -50% YoY do chính sách giảm tần suất ads (T8-9/2025). KPI target 2026 có thể được lập trước khi ảnh hưởng Admob hiện rõ. |
| **Phát hiện #2** | Android organic JP sụt -48% YoY nhưng ASO đã deploy 09/04 (Title + Short Desc + Long Desc). Impact bắt đầu đo được từ T5. JLPT season (T4–T6) tạo demand tự nhiên — timing phù hợp. |
| **Phát hiện #3** | VN và TW có tín hiệu recovery T3. VN Transfer +35%, TW MoM positive 2 tháng liên tiếp. ID bị Ramadan distort T2–T3, T4 mới có clean data. |
| **Direction** | **"Bù đắp Admob gap bằng subscription revenue + tận dụng JLPT season."** Cụ thể: (1) Tối ưu organic acquisition ở JP + TW qua ASO đã deploy, (2) Tận dụng JLPT prep season T4–T6 cho cả paid lẫn in-app conversion, (3) Cắt kênh lãng phí (FB JP), (4) Đánh giá lại KPI target Admob. |
| **Top 3 actions** | 1. Kill FB JP → reallocate 7,3M/tháng sang Google Ads + ASA JLPT. 2. Localize metadata TW (Traditional Chinese) — bottleneck organic. 3. Coordinate JLPT season campaign tất cả market (paid + in-app + social). |
| **Risk chính** | KPI Re 2026 có structural gap ~30–40% nếu Admob không phục hồi. Cần Leadership quyết định: revise target hay tìm lever bù đắp. |

---

## 2. GAP ANALYSIS: Q1/2026 ACTUAL VS KPI TARGET

### 2.1 Revenue gap (iOS + Android, chưa bao gồm Web)

| Market | T1 Actual | T1 KPI | Gap | T2 Actual | T2 KPI | Gap | T3 Actual | T3 KPI | Gap | Q1 Actual | Q1 KPI | Gap |
|--------|-----------|--------|-----|-----------|--------|-----|-----------|--------|-----|-----------|--------|-----|
| **JP** | 830M | 1,084M | -23% | 617M | 912M | -32% | 643M | 1,411M | -54% | 2,090M | 3,407M | **-39%** |
| **VN** | 313M | 366M | -14% | 257M | 258M | 0% | 285M | 400M | -29% | 855M | 1,024M | **-17%** |
| **TW** | 105M | 163M | -36% | 108M | 137M | -21% | 130M | 200M | -35% | 343M | 500M | **-31%** |
| **ID** | 69M | 78M | -12% | 57M | 131M | -56% | 85M | 147M | -42% | 211M | 356M | **-41%** |
| **US** | 30M | 25M | +20% | 23M | 29M | -21% | 25M | 34M | -26% | 77M | 88M | **-13%** |
| **Tổng** | 1,347M | 1,716M | -22% | 1,061M | 1,467M | -28% | 1,168M | 2,192M | -47% | 3,576M | 5,375M | **-33%** |

> **Caveat VN T2:** Tết rơi T2/2026 → Re thấp expected. T2 KPI 258M vs Actual 257M — gần đúng target.
> **Caveat ID T2–T3:** Ramadan bắt đầu 18/02 → T2+T3 bị impact. T4 mới là clean month.
> **Caveat JP T3/2025:** Ngày 04/03/2025 có anomaly 10,389 organic users → T3/2025 Re có thể inflated.

### 2.2 Root cause decomposition — Tại sao gap?

**JP (gap -39%, chiếm 73% tổng gap):**

| Nguồn Re | Q1/2025 | Q1/2026 | Thay đổi | % Gap contribution |
|----------|---------|---------|----------|-------------------|
| Admob | 1,807M | 898M | **-909M** (-50%) | **69% tổng JP gap** |
| Mobile (Transfer) | 821M | 703M | -118M (-14%) | 9% |
| IAP | 564M | 489M | -75M (-13%) | 6% |
| Web | (chưa extract) | — | — | ~16% ước tính |

**Admob sụt là nguyên nhân #1.** Chính sách giảm tần suất ads (T8-9/2025) khiến Admob giảm ~50% YoY. Đây là quyết định có chủ đích (cải thiện UX → tăng CR subscription), nhưng subscription chưa bù đủ:
- CR tăng từ ~6.2% → ~6.5% (Q1/2025 → Q1/2026) = tăng nhẹ
- Nhưng User tổng cũng giảm: Q1/2025 104,627 → Q1/2026 84,643 (-19%)
- Kết quả: FO (số đơn) Q1 gần tương đương (87,171 vs 80,729) nhưng KHÔNG tăng đủ để bù Admob

**VN (gap -17%):** User giảm -20% YoY (organic shrinking), nhưng Transfer +35% và CR gấp đôi giữ revenue. Gap nhỏ nhất.

**TW (gap -31%):** User giảm -40% YoY. Google Ads cắt -96% (cố ý). Revenue phụ thuộc 100% IAP, chưa có Transfer.

**ID (gap -41%):** Ramadan distort T2–T3. Spend tăng +140% nhưng Re giảm -32%. T4 data sẽ cho bức tranh thật.

### 2.3 Q2 KPI target (đã chốt)

| Market | T4 Re | T5 Re | T6 Re | Q2 Re | T4 ME | T5 ME | T6 ME | Q2 ME |
|--------|-------|-------|-------|-------|-------|-------|-------|-------|
| JP | 1,463M | 1,652M | 1,670M | 4,785M | 235M | 235M | 240M | 710M |
| VN | 410M | 429M | 454M | 1,293M | 64M | 69M | 89M | 222M |
| TW | 212M | 222M | 224M | 658M | 87M | 90M | 88M | 265M |
| ID | 197M | 211M | 248M | 656M | 63M | 64M | 90M | 217M |
| US | 40M | 57M | 55M | 152M | 23M | 33M | 35M | 91M |

**Câu hỏi chiến lược:** Với Q1 run-rate hiện tại, Q2 target có khả thi không?

| Market | Q1 run-rate/tháng | Q2 target/tháng | Gap | Cần gì để hit target |
|--------|-------------------|-----------------|-----|---------------------|
| JP | 697M | 1,595M | -56% | Admob phục hồi HOẶC subscription tăng 2.3x. Không khả thi trong Q2 |
| VN | 285M | 431M | -34% | User recovery + CR duy trì. Khả thi nếu JLPT season + partnership |
| TW | 114M | 219M | -48% | Transfer launch + organic recovery. Khó trong Q2 |
| ID | 70M | 219M | -68% | Post-Ramadan bounce + price increase. Cần T4 data verify |
| US | 26M | 51M | -49% | Scale paid + organic. US đang GTM, gap expected |

> **Nhận định:** JP target Q2 gần như không khả thi với run-rate hiện tại. Admob KPI target (~574M/tháng) vs actual (~299M/tháng) tạo structural gap ~275M/tháng mà marketing actions không thể bù. **Recommend:** Leadership review KPI Admob component — giảm Admob target, tăng subscription target tương ứng, hoặc revise Re tổng.

---

## 3. JP — 57% REVENUE

### 3.1 Hiện trạng T3/2026

| Metric | T3/2026 | T2/2026 | PoP | T3/2025 | YoY |
|--------|---------|---------|-----|---------|-----|
| Re tổng (iOS+Adr) | 643,1M | 616,8M | +4,3% | 1.344,1M | -52,2% |
| — Admob | 264,3M | 265,7M | -0,5% | 699,8M | -62,2% |
| — IAP | 147,9M | 147,5M | +0,3% | 213,8M | -30,8% |
| — Mobile (Transfer) | 230,9M | 203,6M | +13,4% | 430,5M | -46,4% |
| User Tổng | 25.442 | 26.845 | -5,2% | 41.667 | -38,9% |
| — User Ads | 13.176 | 12.434 | +6,0% | 11.697 | +12,6% |
| — User Organic | 12.266 | 14.411 | -14,9% | 29.970 | -59,1% |
| Organic Share | 48,2% | 53,7% | -5,5pp | 71,9% | -23,7pp |
| FO (số đơn) | 25.055 | 24.555 | +2,0% | 29.023 | -13,7% |
| CR (FO/User) | 98,5%* | 91,5%* | — | 69,7%* | — |
| ME Tổng | 115,1M | 108,5M | +6,1% | 261,5M | -56,0% |
| ME Ads Install | 107,9M | 101,8M | +6,0% | 77,6M | +39,0% |
| CPI Ads | 8.187 | 8.188 | 0% | 6.637 | +23,4% |
| Me/Re | 17,9% | 17,6% | +0,3pp | 19,5% | -1,6pp |

> *CR = FO/User > 100% vì FO tính tổng đơn (1 user có thể mua nhiều đơn), User tính unique users. Nên dùng FO tuyệt đối để so sánh.

**Caveat T3/2025:** Ngày 04/03/2025 có anomaly 10.389 organic users (48x mức thường). Adjusted T3/2025: User Organic ≈ 19.781 → YoY adjusted = -37,9% (vẫn giảm nhưng nhẹ hơn -59%).

### 3.2 Phân tích chi tiết JP

#### A. Admob — Structural decline, không phải seasonal

| Kỳ | Admob JP (iOS+Adr) | YoY |
|----|---------------------|-----|
| Q1/2025 avg | 602M/tháng | — |
| Q2/2025 avg | 572M/tháng | — |
| Q4/2025 avg | 542M/tháng | — |
| Q1/2026 avg | 299M/tháng | **-50%** |

**Tại sao Admob sụt:** Quyết định giảm tần suất ads T8-9/2025 (cải thiện UX). Admob phụ thuộc impressions × eCPM. Giảm tần suất → giảm impressions → giảm Admob. eCPM Q1 thường thấp hơn Q4 (advertiser seasonality) → compound effect.

**Tại sao quan trọng:** JP Admob chiếm 41% Re JP (was 47%). KPI Admob target 2026 = 6.885M/năm = 574M/tháng. Actual Q1: 299M/tháng. **Gap Admob = -275M/tháng = -48%.** Đây là structural gap — không có marketing action nào fix được. Cần product/leadership quyết định.

**Options:**
- Option A: Chấp nhận Admob thấp hơn, revise KPI Admob → tăng subscription target bù
- Option B: Tăng lại tần suất ads (reverse decision) — nhưng KB ghi nhận Leadership đã reject proposal giảm ads thêm, và lý do giảm ads là để tăng CR. Tăng ads lại có thể giảm CR.
- **Recommendation:** Option A — accept Admob decline, focus marketing effort vào subscription conversion (FO tăng). Report này tập trung vào lever marketing có thể làm = tối ưu acquisition + conversion.

#### B. Organic — iOS stable, Android declining

**iOS organic:** ASC StoreSearch installs T3/2026 = 10.241 (+5,6% YoY, +9,8% PoP). Organic iOS KHÔNG giảm thực sự. BusMetrics ghi nhận giảm do attribution leakage — khi ASA scale, Adjust re-attribute organic installs sang paid. Gap ASC vs BusMetrics tăng từ 25% (đầu 2025) lên 47% (T3/2026).

| Tháng | ASC StoreSearch Install | BusMetrics User Organic | Gap % |
|-------|------------------------|------------------------|-------|
| 2025-01 | 9.638 | 6.854 | 28,9% |
| 2025-06 | 11.403 | 7.093 | 37,8% |
| 2025-12 | 10.041 | 5.771 | 42,5% |
| 2026-03 | 10.241 | 5.419 | **47,1%** |

**Tại sao iOS organic stable:** App Store search demand cho Mazii ổn định. StoreSearch impressions tăng +22% YoY. Brand awareness qua social VN (40% reach đến JP) + ASO listing duy trì.

**Android organic:** Play Store installs giảm -18,1% YoY. Generic keywords mất 80–96% traffic. Title chỉ dùng 58% ký tự, Short Desc 44%, Long Desc 18%.

**Tại sao Android organic sụt:**
1. Metadata chưa optimize → mất visibility trên generic keywords (辞書, japanese dictionary, 手書き漢字)
2. Đối thủ (MARU, MOJi) có metadata đầy đủ Japanese → cạnh tranh tốt hơn trên search results
3. Possible: Play Console thay đổi cách đếm installs từ 13/03/2026 (filter spam) → một phần decline có thể là data correction

**Status ASO JP (cập nhật 12/04):**
- ✅ Title JP (35/50 chars, +翻訳 +オフライン対応) — Done 09/04
- ✅ Short Desc JP (51/80 chars, lead 100万語) — Done 09/04
- ✅ Long Desc JP (2.700 chars, PASTOR+FAB) — Done 09/04
- ✅ iOS Description JP (+1.400 chars, social proof) — Done 09/04
- ✅ Rating improvement plan (SKStoreReviewController) — Done 09/04
- ⏸️ In-App Event JLPT — On Hold, submit đầu T6 (Apple giới hạn 30 ngày)

**Impact timeline ASO:** Metadata đã deploy 09/04. Google Play thường mất 2–4 tuần để re-index keywords. Impact bắt đầu đo được từ đầu T5. Nếu generic keyword visibility recover → organic installs Android có thể tăng 20–40%.

#### C. Paid Ads — Channel efficiency

| Channel | T3/2026 Spend | Conv | CPI | % Budget |
|---------|--------------|------|-----|----------|
| ASA (iOS) | 52,7M | 6.204 | 8.487 | 48% |
| Google Ads (chủ yếu Adr) | 49,7M | 6.595 | 7.534 | 45% |
| Facebook (cross-platform) | 7,3M | 489 | 14.871 | 7% |
| **Tổng** | **109,6M** | **13.288** | **8.249** | **100%** |

**ASA (48% budget):** CPI trend Q1 cải thiện 10.157 → 9.669 → 8.487. Keyword optimization đang có tác dụng. Tuy nhiên, Brand keywords chiếm 47% ASA budget (CPI 6.255) với cannibalization risk cao — bidding trên tên app bắt user đã biết app.

**Google Ads (45%):** CPI 7.534, +9,6% PoP. Spend +15,6% nhưng conversions chỉ +5,5% → diminishing returns bắt đầu xuất hiện.

**Facebook (7%):** CPI 14.871 trung bình. iOS CPI 32.486 (chỉ 70 installs). Android CPI 10.663 (297 installs). Budget quá thấp cho Facebook algorithm optimize (minimum ~50 conversions/tuần recommended). Engagement campaigns 1,7M thêm spend nhưng không đo được install impact.

#### D. FO decline — chưa xác định root cause

| Kỳ | FO JP (iOS+Adr) | User Tổng | CR (FO/User) |
|----|-----------------|-----------|-------------|
| Q2/2025 avg | 30.563 | 33.873 | 90,2% |
| Q4/2025 avg | 29.730 | 26.859 | 110,7% |
| Q1/2026 avg | 26.910 | 28.214 | 95,4% |
| T3/2026 | 25.055 | 25.442 | 98,5% |

FO absolute giảm 18% từ Q2/2025 peak. Nhưng CR (FO/User) tương đối ổn định — FO giảm chủ yếu vì User giảm, không phải conversion problem. Tuy nhiên, FO cần TĂNG (không chỉ giữ) để bù Admob gap.

### 3.3 Đề xuất Q2 — JP

#### Đề xuất JP-1: Kill Facebook JP, reallocate 7,3M/tháng

| | |
|---|---|
| **Tại sao làm** | FB JP đang chi 7,3M/tháng cho 489 installs (CPI 14.871). iOS CPI 32.486 cho chỉ 70 installs — budget quá thấp để FB algorithm optimize (cần ~50 conv/tuần = 200 conv/tháng minimum, iOS chỉ đạt 70). Android CPI 10.663 cũng cao hơn Google Ads 41%. Đây là kênh kém hiệu quả nhất trong JP portfolio. |
| **Không làm thì sao** | Mỗi tháng tiếp tục mất 7,3M cho ~489 installs chất lượng chưa rõ. CPI blended JP bị đẩy lên. Budget lẽ ra có thể mua ~970 installs qua Google Ads (CPI 7.534) hoặc ~860 installs qua ASA (CPI 8.487). |
| **Làm gì cụ thể** | Dừng toàn bộ FB campaigns JP. Chuyển +4M vào Google Ads JP (estimate +530 installs/tháng). Chuyển +3M vào ASA JLPT keywords (estimate +330 installs/tháng). Giữ engagement spend nếu có tracking attribution. |
| **Khi nào** | T4/2026 — thực hiện ngay |
| **Ai làm** | UA Team (TrungDT) |
| **Đo lường** | CPI blended JP giảm. Tổng installs JP tăng hoặc giữ nguyên dù bỏ FB. |
| **Nếu sai thì sao** | Nếu sau kill FB, tổng installs JP giảm >5% (net) sau 2 tuần → FB có halo effect chưa đo được. Test: restart FB ở mức 3M/tháng kiểm chứng. |
| **Confidence** | Cao — CPI evidence rõ ràng, volume FB quá nhỏ để có significant impact |

#### Đề xuất JP-2: Tăng ASA JLPT campaign budget từ 20% → 35% ASA budget

| | |
|---|---|
| **Tại sao làm** | JLPT T7/2026 thi ngày 06/07. Mùa prep = T4–T6 — đây là window of opportunity lớn nhất trong năm cho acquisition. ASA JLPT campaigns T3/2026: CPI 9.014, 1.157 conversions, chiếm 20% ASA budget. CPI JLPT thấp hơn Category (17.965) 50% nhưng budget chỉ bằng 2/3. JLPT keyword search volume tăng T4–T6 mỗi năm (Q2/2025 StoreSearch peak 11.259 installs/tháng vs Q1 9.732). |
| **Không làm thì sao** | Miss JLPT seasonal demand. Đối thủ Migii JLPT có title chứa "JLPT" 2 lần + subtitle seasonal "7月のJLPTに向けて" → đang compete trên cùng keywords. Nếu không tăng bid, Migii có thể chiếm impressions. |
| **Làm gì cụ thể** | Tăng JLPT campaigns từ ~10,4M → ~18M/tháng (35% of ASA budget ~52M). Giảm Category campaigns (CPI 17.965, kém hiệu quả nhất) tương ứng. Thêm keywords mới: "JLPT 7月", "模擬試験", "日本語能力試験". |
| **Khi nào** | T4/2026 — trước khi JLPT search demand peak T5 |
| **Ai làm** | UA Team |
| **Đo lường** | JLPT campaign installs tăng >40% (1.157 → 1.600+). CPI JLPT giữ dưới 12.000. |
| **Nếu sai thì sao** | Nếu CPI JLPT vượt 12.000 sustained 2 tuần → keyword saturation, giảm về mức cũ. |
| **Confidence** | Cao — seasonal demand pattern verified QoQ 2025, CPI hiện tại hợp lý |

#### Đề xuất JP-3: Audit ASA Brand keywords — tách defense vs over-bidding

| | |
|---|---|
| **Tại sao làm** | Brand campaigns = 47% ASA budget (24,9M), CPI 6.255, 3.975 conversions. CPI thấp nhất nhưng cannibalization risk cao nhất: user search "mazii" đã có intent install → bidding trên brand keyword = trả tiền cho user lẽ ra đến miễn phí. Attribution leakage từ ASA brand → BusMetrics → organic "trông như" giảm (gap ASC-BusMetrics tăng 25% → 47%). Nếu 30% Brand conversions là cannibalized = 1.193 installs × 6.255 = 7,5M/tháng lãng phí. |
| **Không làm thì sao** | Tiếp tục chi 24,9M/tháng mà không biết bao nhiêu % là incremental. Attribution leakage tiếp tục khiến organic "trông" giảm → có thể dẫn đến quyết định sai (VD: tăng paid budget vì organic "giảm" trong khi thực tế organic stable). |
| **Làm gì cụ thể** | (1) List tất cả Brand keywords đang bid. (2) Tách thành: a) "mazii" exact → defense, cần giữ (đối thủ có thể bid trên tên Mazii). b) "mazii dictionary", "マジー" variants → test tắt 2 tuần, đo organic installs có tăng tương ứng không. (3) Nếu organic tăng khi tắt → Brand overbidding confirmed → giảm budget. |
| **Khi nào** | T4 audit → T5 test (2 tuần off) → T5 quyết định |
| **Ai làm** | UA Team |
| **Đo lường** | So sánh ASC organic installs trước/sau tắt Brand variants. Nếu organic tăng >80% số Brand conv bị tắt → cannibalization confirmed. |
| **Nếu sai thì sao** | Nếu tắt Brand variants mà đối thủ chiếm vị trí #1 trên "mazii" search → restore ngay. Monitor competitor ads daily trong 2 tuần test. |
| **Confidence** | Trung bình — evidence gián tiếp (attribution gap tăng), chưa có per-keyword data |

#### Đề xuất JP-4: Monitor ASO impact + iOS In-App Event JLPT

| | |
|---|---|
| **Tại sao làm** | ASO Play Store JP đã deploy 09/04. Cần đo impact trước khi quyết định bước tiếp theo. Đồng thời, In-App Event JLPT (đã approved, On Hold) cần submit đầu T6 (Apple 30-day limit, JLPT thi 06/07). Mazii chưa từng dùng In-App Events, đối thủ Migii cũng chưa → first-mover advantage. |
| **Không làm thì sao** | Bỏ lỡ JLPT seasonal traffic. In-App Events miễn phí nhưng tạo thêm impression surface trên App Store → not exploiting a free acquisition lever. |
| **Làm gì cụ thể** | (1) Monitor Play Store JP: visitors, installs, CR, keyword visibility — weekly từ tuần 3 T4. (2) Chuẩn bị media cho In-App Event: screenshot JLPT mock test + Maziiko mascot. (3) Submit In-App Event đầu T6/2026 (event period: ~06/06 → 06/07). |
| **Khi nào** | Monitor: từ tuần 3 T4 (2 tuần sau deploy = re-index window). In-App Event: chuẩn bị T5, submit đầu T6 |
| **Ai làm** | UA Team (monitor) + Dev (media preparation) |
| **Đo lường** | Play Store: visitors/ngày > 800 (hiện 748), installs/ngày > 190 (hiện 172), generic keyword visitors tăng. In-App Event: event impressions, install attribution. |
| **Confidence** | ASO impact: Trung bình-Cao (metadata change có track record). In-App Event: Thấp (chưa có benchmark) |

#### Đề xuất JP-5: Điều tra FO decline → Monetization / Growth Strategist

| | |
|---|---|
| **Tại sao làm** | FO absolute giảm 18% từ Q2/2025 peak. Mặc dù CR tương đối ổn (FO giảm chủ yếu vì User giảm), nhưng để bù Admob gap, cần FO TĂNG, không chỉ giữ. KPI CR target JP: 6,62% (năm) → T5-T6 target 7,30%. Hiện tại FO/User ~98% (vì 1 user mua nhiều đơn). Cần hiểu: user nào convert? Organic vs Paid CR khác nhau bao nhiêu? Onboarding funnel rò rỉ ở đâu? |
| **Không làm thì sao** | Không biết leverage point nào để tăng conversion. Tiếp tục đổ budget vào acquisition mà không tối ưu conversion = inefficient. |
| **Làm gì cụ thể** | (1) Growth Strategist: phân tích funnel Install → Active → Paid per acquisition source. (2) Monetization Specialist: audit paywall CR, timing sale campaigns trước JLPT. (3) In-App Marketing: plan JLPT-themed push notification T5-T6. |
| **Khi nào** | T4 (analysis) → T5 (action based on findings) |
| **Ai làm** | Growth Strategist + Monetization Specialist + In-App Marketing Specialist |
| **Đo lường** | Identify top 3 funnel leaks + implement fixes. FO T5 tăng vs T4. |
| **Confidence** | — (research task, chưa phải recommendation) |

#### Đề xuất JP-6: Escalate KPI Admob gap cho Leadership

| | |
|---|---|
| **Tại sao làm** | KPI Admob JP 2026 = ~574M/tháng. Actual Q1 avg = 299M/tháng (-48%). Đây là structural gap do chính sách giảm ads. Marketing actions không thể fix Admob revenue — đây là product/business decision. Nếu không revise KPI, tất cả market reports sẽ liên tục miss target → misleading. |
| **Không làm thì sao** | Team tiếp tục chase KPI không khả thi → mất morale + decisions bị distort (VD: tăng ads lại chỉ để hit KPI). |
| **Làm gì cụ thể** | Trình bày Q1 data cho Leadership: Admob actual vs KPI, subscription growth rate, net revenue impact. Đề xuất 2 options: (A) Revise Admob target, tăng subscription target bù, giữ Re tổng realistic. (B) Giữ nguyên KPI, accept miss Admob, đo achievement trên subscription metrics thay thế. |
| **Khi nào** | T4/2026 — càng sớm càng tốt để Q2 planning realistic |
| **Ai làm** | Leader MKT → Leadership |
| **Confidence** | Cao — data Q1 rõ ràng, gap structural không phải execution issue |

### 3.4 Tổng hợp JP Q2

| # | Action | Priority | Timeline | Impact lever |
|---|--------|----------|----------|-------------|
| JP-1 | Kill FB JP → reallocate | P0 | Ngay T4 | Efficiency: +860 installs/tháng cùng budget |
| JP-2 | Tăng ASA JLPT 20→35% | P1 | T4 | Volume: +400-500 JLPT installs |
| JP-3 | Audit ASA Brand | P1 | T4 audit → T5 test | Efficiency: tiết kiệm 5-8M/tháng nếu cannib confirmed |
| JP-4 | Monitor ASO + In-App Event | P1 | Ongoing + T6 submit | Organic: recovery tracking + free impression lever |
| JP-5 | FO investigation | P2 | T4 analysis → T5 action | Conversion: identify leaks to increase FO |
| JP-6 | Escalate KPI Admob gap | P0 | T4 | Strategy: realistic planning |

---

## 4. VN — 17% REVENUE

### 4.1 Hiện trạng T3/2026

| Metric | T3/2026 | T2/2026 | PoP | T3/2025 | YoY |
|--------|---------|---------|-----|---------|-----|
| Re tổng (iOS+Adr) | 285,1M | 256,7M | +11,1% | 325,3M | -12,4% |
| — Admob | 31,5M | 15,3M | +105,6% | 59,0M | -46,6% |
| — IAP | 24,2M | 21,3M | +14,0% | 51,0M | -52,5% |
| — Mobile (Transfer) | 229,4M | 220,2M | +4,2% | 215,3M | **+6,6%** |
| User Tổng | 26.470 | 18.527 | +42,9% | 33.736 | -21,5% |
| — User Ads | 7.128 | 6.016 | +18,5% | 10.156 | -29,8% |
| — User Organic | 19.342 | 12.511 | +54,6% | 23.580 | -18,0% |
| Organic Share | 73,1% | 67,5% | +5,6pp | 69,9% | +3,2pp |
| FO (số đơn) | 18.494 | 12.138 | +52,4% | 24.506 | -24,5% |
| CR (FO/User) | 69,9% | 65,5% | +4,4pp | 72,6% | -2,7pp |
| ME Tổng | 37,3M | 33,1M | +12,7% | 87,2M | -57,2% |
| ME Ads Install | 12,1M | 11,0M | +10,3% | 25,4M | -52,4% |
| CPI Ads | 1.695 | 1.821 | -6,9% | 2.504 | -32,3% |
| Me/Re | 13,1% | 12,9% | +0,2pp | 26,8% | -13,7pp |

### 4.2 Phân tích chi tiết VN

#### A. Transfer — Engine tăng trưởng duy nhất

Transfer (Mobile payment) = 229,4M = **80,5% Re VN** (T3/2026). YoY: Transfer **+6,6%** trong khi tất cả nguồn khác giảm (Admob -47%, IAP -53%).

**Tại sao Transfer tăng:**
- CR T3/2026 = 69,9% (ổn định so với T3/2025 = 72,6%). CR T2 thấp hơn (65,5%) do Tết → **surviving user bias KHÔNG confirmed** vì T3 CR phục hồi gần mức bình thường.
- User chuyển từ IAP sang Transfer: IAP -53% nhưng Transfer +6,6%. Payment preference shift, không phải demand giảm.
- University partnership drive high-CR users (KB: CR +61%, Revenue +47% từ T7→T11/2025)

**Insight:** VN revenue resilient NHỜ Transfer adoption + university partnership. Lever Q2: scale những gì đang hoạt động.

#### B. User recovery T3 vs T2

T3/2026 User Tổng 26.470 (+42,9% vs T2). Đây là post-Tết bounce — T2 (Tết) = tháng thấp nhất, T3 phục hồi. So YoY: -21,5% — vẫn giảm nhưng nhẹ hơn nhiều so với T2 YoY (-38%).

User Organic 19.342 (+54,6% PoP) — organic recover mạnh post-Tết. Organic share 73,1% — cao nhất cross-market.

**KPI User target T4-T6:** 26.744 → 27.142 → 28.684. T3 actual = 26.470 → gần đúng T4 target. Nếu JLPT seasonal demand tương tự 2025 (Q2 user tăng ~10% vs Q1), VN user target khả thi.

#### C. Admob VN — nhỏ, không quan trọng

Admob chỉ chiếm 11% Re VN (31,5M). Giảm -47% YoY nhưng impact nhỏ. VN không phụ thuộc Admob như JP.

#### D. Me/Re VN — tốt nhất cross-market

Me/Re T3 = 13,1%. KPI target Me/Re VN 2026 = 18,62%. Actual đang tốt hơn target. ME Tổng Q1 = 161M vs KPI 239M — underspending (-33%). Đây có thể là cơ hội hoặc vấn đề:
- Nếu underspending vì planned budget shift sang H2 → OK
- Nếu underspending vì không có campaign để chi → đang miss cơ hội acquire user

#### E. Social VN — 7 proposals đang Pending

KB ghi nhận 7 strategic proposals cho VN Social Media đang chờ duyệt:
1. Tăng Engage pillar 7% → 20-25% (hiện chỉ 7,3% bài)
2. Rebalance Fun pillar (tăng Animals, giảm Troll self + Trend VN)
3. JLPT Content Strategy T7/2026 (tăng 3-4 bài/tuần vs hiện 5-6/tháng)
4. Pillar Evergreen "Companion" (Daily Japanese, Inspire, Challenge = 30-35%)
5. Test Posting Time (sáng 10h vs tối 19-20h)
6. A/B Test "Quirky Things + Learning Angle"
7. Giảm Sale pillar xuống 5%

**Tại sao 7 proposals này quan trọng cho Q2:** Social VN reach 40% đến JP users (KB insight). VN social performance gián tiếp ảnh hưởng brand awareness JP. ER giảm từ 2,62% (Q3/2025) → 1,45% (Q1/2026) sau writer change — chưa phục hồi. Nếu approve + execute proposals Q2 → ER có thể improve → organic installs VN + JP spillover.

### 4.3 Đề xuất Q2 — VN

#### Đề xuất VN-1: Duyệt + execute Social Media proposals (ưu tiên Engage + JLPT)

| | |
|---|---|
| **Tại sao làm** | ER VN page sụt 45% (2,62% → 1,45%) sau writer change T9/2025 và chưa phục hồi dù revert. 7 proposals đã phân tích kỹ, đang chờ approval. Engage pillar có ER 3,2x cao hơn Fun nhưng chỉ chiếm 7,3% bài. JLPT content strategy cần bắt đầu T4 để kịp JLPT T7. Social VN reach 40% đến JP users → cải thiện social VN có spillover effect. |
| **Không làm thì sao** | ER tiếp tục thấp ~1,45%. Mục tiêu social VN (25% Engagement) không đạt. Organic installs VN + JP spillover không được nurture. |
| **Làm gì cụ thể** | **Ngay T4:** (1) Approve proposal Tăng Engage pillar + JLPT Content Strategy. (2) Approve Giảm Sale pillar 10,5% → 5%. **T5:** (3) Approve Pillar Evergreen Companion. (4) Test Posting Time. **T6:** Review results, adjust. |
| **Khi nào** | T4 approve → T4-T6 execute |
| **Ai làm** | Leader MKT approve → Social Media Leader (CuongDQ) execute |
| **Đo lường** | ER tăng từ 1,45% → >2,0% trong 2 tháng. Engage bài chiếm >15% total posts. JLPT content output: 3-4 bài/tuần. |
| **Nếu sai thì sao** | Nếu ER không cải thiện sau 2 tháng dù tăng Engage → content quality issue, không phải pillar mix issue. Cần review writer/creative quality. |
| **Confidence** | Trung bình — pillar analysis có evidence, nhưng ER recovery phụ thuộc nhiều vào execution quality |

#### Đề xuất VN-2: JLPT season sale campaign + push notification (T5-T6)

| | |
|---|---|
| **Tại sao làm** | JLPT T7 prep season = T4-T6. VN có 5 user segments đã defined (KB VN insights): Expat, JLPT takers, Job seekers, Sinh viên, Du học sinh. Segment 2 (JLPT takers) có conversion window tự nhiên trước kỳ thi. Product roadmap: Đề kiểm tra từ vựng JLPT dự kiến cuối T5 — nếu launch kịp, đây là perfect timing cho sale campaign kèm feature mới. |
| **Không làm thì sao** | Bỏ lỡ conversion window tự nhiên. User đang trong giai đoạn highest intent (2-4 tuần trước thi) nhưng không được tiếp cận offer phù hợp. |
| **Làm gì cụ thể** | (1) Monetization: plan Sale Marketing campaign timing T5-T6 (Sale Set up -50% đến -60%). (2) In-App Marketing: push notification JLPT-themed → segment users đã dùng JLPT features. (3) Nếu "Đề kiểm tra từ vựng JLPT" launch cuối T5 → bundle sale campaign với feature launch announcement. (4) Copywriter: creative cho push/banner dùng Segment 2 angle đã test ("2 tuần nữa thi N3 mà mở sách ra quên sạch"). |
| **Khi nào** | T5 chuẩn bị → T6 peak (2-4 tuần trước JLPT 06/07) |
| **Ai làm** | Monetization Specialist + In-App Marketing Specialist + Copywriter |
| **Đo lường** | FO VN T5-T6 tăng >15% vs T3-T4. Transfer revenue T6 > T5. |
| **Nếu sai thì sao** | Nếu FO không tăng dù campaign → JLPT timing không phải driver VN (VN user có thể đa dạng motivation hơn, không chỉ JLPT). Cần segment-level analysis. |
| **Confidence** | Trung bình — seasonal pattern 2025 cho thấy Q2 revenue tăng (T5: 325M vs T3: 325M = stable, T6: 262M giảm), nhưng JLPT effect ở VN không rõ bằng JP |

#### Đề xuất VN-3: Explore scale university partnership

| | |
|---|---|
| **Tại sao làm** | Partnership ĐH Hà Nội cho results ấn tượng: Revenue +47%, CR +61%, Transfer +93% (T7→T11/2025). Users từ partnership có intent cao (sinh viên khoa Nhật ngữ), CR rất cao. Hiện mới có Hà Nội — tiềm năng mở rộng HCM, Đà Nẵng. |
| **Không làm thì sao** | Tiếp tục phụ thuộc Hà Nội only. Risk nếu partnership Hà Nội gặp vấn đề → mất nguồn user chất lượng cao. Các ĐH khác = untapped potential. |
| **Làm gì cụ thể** | Q2 = research phase: (1) List ĐH có khoa tiếng Nhật tại HCM + Đà Nẵng. (2) Đánh giá quy mô (số SV/năm). (3) Test approach 1-2 ĐH (workshop giống Bách Khoa HN). Budget ước tính: 25M/workshop (benchmark từ workshop T12/2025). |
| **Khi nào** | T4-T5 research → T6 pilot 1 ĐH (nếu timeline cho phép) |
| **Ai làm** | Leadership + UA Team |
| **Đo lường** | Số ĐH tiếp cận, response rate. Pilot: installs + CR từ ĐH mới vs ĐH Hà Nội benchmark. |
| **Confidence** | Trung bình — Hà Nội success chưa chắc replicate (mỗi ĐH có culture riêng) |

### 4.4 Tổng hợp VN Q2

| # | Action | Priority | Timeline | Impact lever |
|---|--------|----------|----------|-------------|
| VN-1 | Duyệt Social proposals (Engage + JLPT) | P1 | T4 approve | Engagement: ER +50% |
| VN-2 | JLPT sale campaign + push | P1 | T5-T6 | Conversion: FO +15% |
| VN-3 | Explore ĐH partnership scale | P2 | T4-T5 research | Acquisition: high-CR users |

---

## 5. TW — 8,5% REVENUE

### 5.1 Hiện trạng T3/2026

| Metric | T3/2026 | T2/2026 | PoP | T3/2025 | YoY |
|--------|---------|---------|-----|---------|-----|
| Re tổng (iOS+Adr) | 129,6M | 108,2M | +19,9% | 206,8M | -37,3% |
| — Admob | 13,6M | 9,3M | +46,5% | 26,7M | -49,0% |
| — IAP | 115,7M | 98,8M | +17,0% | 179,2M | -35,5% |
| — Mobile (Transfer) | 0,4M | 0 | — | 1,0M | -64,6% |
| User Tổng | 10.773 | 9.521 | +13,1% | 17.012 | -36,7% |
| — User Ads | 6.625 | 6.385 | +3,8% | 9.583 | -30,9% |
| — User Organic | 4.148 | 3.136 | +32,3% | 7.429 | -44,2% |
| Organic Share | 38,5% | 32,9% | +5,6pp | 43,7% | -5,2pp |
| FO (số đơn) | 9.255 | 8.274 | +11,9% | 13.518 | -31,5% |
| CR (FO/User) | 85,9% | 86,9% | -1,0pp | 79,5% | +6,4pp |
| ME Tổng | 69,6M | 59,7M | +16,6% | 134,2M | -48,1% |
| ME Ads Install | 64,9M | 54,5M | +19,0% | 109,1M | -40,5% |
| CPI Ads | 9.802 | 8.541 | +14,8% | 11.385 | -13,9% |
| Me/Re | 53,7% | 55,2% | -1,5pp | 64,9% | -11,2pp |

### 5.2 Phân tích chi tiết TW

#### A. Recovery signal — 3 tháng positive liên tiếp

| Metric | T1→T2 | T2→T3 | Trend |
|--------|-------|-------|-------|
| Re | -2,8% (daily avg) | +19,9% | Recovery |
| User Tổng | -9,2% (daily avg) | +13,1% | Recovery |
| User Organic | -25,5% (daily avg) | +32,3% | Recovery |
| FO | -6,4% (daily avg) | +11,9% | Recovery |

T3 tất cả metrics PoP positive. User Organic recovery mạnh nhất (+32,3%). Đây là tín hiệu bottoming out.

**Tại sao recovery:** (1) Facebook CPI cải thiện -37% YoY → more efficient acquisition. (2) Seasonal Q1 recovery (post-holiday). (3) ASA Discovery campaign T12 có CPI thấp (6.268 historical) trước khi bị Max Conv replace T3.

**Caveat:** YoY vẫn -37% (Re). Recovery từ đáy, chưa phải growth. T4 data sẽ confirm xu hướng.

#### B. AppReferrer = 54% organic iOS — social là kênh organic #1

ASC data T3/2026 TW:
| Source | Installs | % Total |
|--------|----------|---------|
| AppReferrer | 2.588 | 53,9% |
| StoreSearch | 1.884 | 39,3% |
| Browse | 228 | 4,8% |
| WebReferrer | 98 | 2,0% |

**AppReferrer source đã xác nhận: YouTube, Facebook, Instagram** (Sếp confirm 12/04).

**Tại sao quan trọng:** Social media content TW không chỉ branding — nó là kênh acquisition #1 trên iOS. AppReferrer từng giảm -63% H2 vs H1/2025. Nếu social TW output/quality cải thiện → organic iOS có thể tăng proportionally. Đây là lever miễn phí (organic) mà chỉ cần coordinate với Social Media Leader.

#### C. Metadata chưa localize — bottleneck StoreSearch

StoreSearch PPV Rate: 9,31% (T3/2025) → 5,56% (T3/2026) = giảm -3,75pp. Impressions tăng +38% nhưng installs giảm -32% → user thấy Mazii trong search results nhưng không click vì listing tiếng Anh, không relevant cho user TW.

**Evidence:**
- App Name T3/2026: "Mazii - Japanese Dictionary JLPT" (tiếng Anh)
- 7/15 tracked keywords ở trạng thái Threatened/Critical
- "辞書" (dictionary JP, Traffic Score 7,9 — cao nhất) → rank #147
- "字典" (dictionary TW, Traffic Score 5,1) → rank #184
- Đối thủ MARU và MOJi có title bằng Traditional Chinese + Japanese

**Note:** App Name đã đổi 11/04/2026 (SAU period phân tích) thành "Mazii - Japanese Dictionary JLPT". Tuy nhiên, đây vẫn là tiếng Anh. **Cần localize sang Traditional Chinese** cho TW market.

#### D. ASA Max Conversions — CPI quá cao

ASA Max Conversions campaign (từ 05/03): CPI 23.444, chiếm 81% ASA budget. Discovery campaign trước đó (T3/2025) CPI 6.268. Max Conv automated bidding quá aggressive.

#### E. Transfer chưa triển khai — cơ hội lớn

TW 100% IAP, 0% Transfer. VN case: Transfer = 80,5% Re. TW IAP = 115,7M/tháng. Nếu Transfer capture 20% Re TW → +26M/tháng. Nếu 40% (như VN) → +52M/tháng.

**Caveat:** User behavior TW có thể khác VN. VN sinh viên quen chuyển khoản. TW có thể prefer IAP/credit card. Cần test trước khi assume.

### 5.3 Đề xuất Q2 — TW

#### Đề xuất TW-1: Localize metadata iOS + Android TW bằng Traditional Chinese

| | |
|---|---|
| **Tại sao làm** | StoreSearch PPV Rate giảm từ 9,31% → 5,56% YoY. Root cause: metadata tiếng Anh trong khi user TW search bằng Traditional Chinese (日文字典, 日語學習, 辞書). 7/15 keywords Threatened/Critical. Keyword "辞書" có Traffic Score cao nhất (7,9) nhưng Mazii rank #147. Đối thủ MARU (#1) và MOJi (#2) có title Traditional Chinese + Japanese. Nếu PPV Rate recover về 8% (giữa mức T3/2025 9,31% và hiện tại 5,56%), với T3 impression level → StoreSearch installs tăng ~44% (1.884 → ~2.700). |
| **Không làm thì sao** | Tiếp tục mất ~800 installs/tháng trên StoreSearch so với potential. Đối thủ tiếp tục chiếm organic share vì listing phù hợp hơn. PPV Rate có thể giảm tiếp khi đối thủ optimize thêm. |
| **Làm gì cụ thể** | **iOS:** Localize subtitle + keyword field → thêm "日文字典", "日語學習", "JLPT", "漢字". Cân nhắc App Name: "Mazii — 日文字典・日語學習 JLPT" (cần native TW review). **Android:** Tạo Custom Store Listing cho TW market. Title: thêm "日文字典" hoặc "日語". Short Desc: dịch sang Traditional Chinese. Long Desc: viết bản TW dựa trên structure bản JP đã deploy. |
| **Khi nào** | T4/2026 — ngay sau khi draft qua native TW review |
| **Ai làm** | UA Team (ASO) + Native TW reviewer |
| **Đo lường** | PPV Rate tăng >1pp sau 4 tuần. StoreSearch installs tăng >20%. Keyword ranking cải thiện (辞書 từ #147 → <50). |
| **Nếu sai thì sao** | Nếu PPV Rate không cải thiện >1pp sau 4 tuần → competitive pressure quá lớn (MARU + MOJi có brand TW mạnh hơn), cần creative/screenshot differentiation thay vì chỉ metadata. |
| **Confidence** | Cao — metadata localization là proven lever, evidence clear (đối thủ đã làm, PPV Rate correlation rõ) |

#### Đề xuất TW-2: Giảm ASA Max Conversions 50%, restore Discovery campaign

| | |
|---|---|
| **Tại sao làm** | Max Conv CPI 23.444 chiếm 81% ASA budget. Discovery (T3/2025) CPI 6.268 — rẻ hơn 3,7x. Max Conv automated bidding overbid trên generic keywords. Tuần 2 T3 CPI đỉnh 65.617/ngày. Cuối tháng CPI giảm dần nhưng vẫn 9.475–27.682. |
| **Không làm thì sao** | ASA CPI trung bình tiếp tục ~13.422 — cao gấp đôi Discovery. Budget ~19M/tháng nhưng chỉ 1.440 installs. Nếu toàn bộ chạy Discovery CPI ~6.268 → cùng budget mua ~3.000 installs (gấp đôi). |
| **Làm gì cụ thể** | (1) Giảm Max Conv budget 50% (16M → 8M). (2) Restore Discovery campaign 4M/tháng. (3) Giữ Brand campaign (CPI 4.589, hiệu quả). (4) Mở rộng JLPT campaigns (CPI 2.643, volume nhỏ nhưng hiệu quả nhất). Target ASA CPI blended: <10.000. |
| **Khi nào** | T4/2026 |
| **Ai làm** | UA Team |
| **Đo lường** | ASA CPI blended giảm từ 13.422 → <10.000. Tổng ASA installs tăng hoặc giữ nguyên. |
| **Nếu sai thì sao** | Nếu giảm Max Conv mà tổng ASA installs giảm >30% → Max Conv đang reach audience mà Discovery không reach. Tăng lại từ từ và monitor. |
| **Confidence** | Cao — CPI data rõ ràng, Discovery CPI có historical benchmark |

#### Đề xuất TW-3: Coordinate Social Media Leader TW — social = acquisition channel

| | |
|---|---|
| **Tại sao làm** | AppReferrer = 54% organic iOS installs TW. Source = YouTube, FB, IG (social). Social content TW không chỉ là branding — nó trực tiếp drive installs. AppReferrer T3 tăng +54,5% PoP → khi social active, organic installs tăng. AppReferrer YoY giảm -51,7% → khi social output giảm, organic sụt tương ứng. |
| **Không làm thì sao** | UA Team và Social Team tiếp tục hoạt động tách biệt. UA không biết social drive 54% organic. Social không biết mỗi bài post có thể = installs thật. Miss opportunity to optimize cả 2 cùng hướng. |
| **Làm gì cụ thể** | (1) Meeting alignment UA Leader + Social Media Leader: share data AppReferrer = social → establish social TW as official acquisition channel. (2) Social TW tăng output/quality → track AppReferrer installs as KPI social. (3) Social TW content có CTA install/review app → đo click-through. (4) UTM tagging cho social links TW → track attribution chính xác hơn. |
| **Khi nào** | T4 alignment meeting → T5-T6 execution |
| **Ai làm** | UA Leader (TrungDT) + Social Media Leader (CuongDQ) |
| **Đo lường** | AppReferrer installs tăng >20% MoM trong T5-T6. Social output TW: số bài/tuần, engagement rate. |
| **Nếu sai thì sao** | Nếu social output tăng 20% nhưng AppReferrer không tăng >5% sau 2 tháng → mechanism social→install yếu hơn assumed (có thể correlation, không phải causation). Cần deeper analysis. |
| **Confidence** | Trung bình — correlation rõ (AppReferrer ↑↓ cùng social), nhưng causation chưa prove |

#### Đề xuất TW-4: Push Transfer payment development — target trước JLPT T7

| | |
|---|---|
| **Tại sao làm** | TW 100% IAP, 0% Transfer. VN Transfer = 80,5% Re → kênh payment alternative tạo incremental revenue. KPI TW 2026 Re target = 2.438M nhưng Q1 actual = 343M (run-rate 1.372M/năm, -44% gap). Transfer là lever bổ sung có thể narrow gap. IAP conversion rate ổn (CR ~86%), nhưng thêm payment option = lower friction cho users prefer không dùng credit card/App Store payment. |
| **Không làm thì sao** | Tiếp tục miss revenue potential từ users prefer Transfer. Gap vs KPI tiếp tục. |
| **Làm gì cụ thể** | Escalate lên Product/Leadership: timeline development Transfer TW. Target: launch trước T7 (JLPT season = conversion window). Nếu development không kịp T7 → target T9 (trước JLPT T12). |
| **Khi nào** | T4 escalate → T5-T6 development (nếu feasible) |
| **Ai làm** | Leader MKT → Product/Development |
| **Đo lường** | Development timeline confirmed. Launch date. Post-launch: Transfer % Re TW (target >10% sau 3 tháng). |
| **Nếu sai thì sao** | Nếu Transfer TW sau 3 tháng launch <5% Re → TW user behavior khác VN (prefer IAP/credit card). Accept và focus on IAP optimization. |
| **Confidence** | Trung bình — VN success chưa chắc replicate ở TW (khác culture thanh toán) |

#### Đề xuất TW-5: Refresh creative Facebook TW — localize Traditional Chinese

| | |
|---|---|
| **Tại sao làm** | FB = 51% paid budget TW. Creative chính: "aya" (từ T12/2024) + "video booking" (T11/2024) — 15-16 tháng tuổi. Chưa localize Traditional Chinese. Creative cũ → CTR giảm dần → CPI tăng. |
| **Làm gì cụ thể** | (1) Copywriter: viết ad copy bằng Traditional Chinese cho 3 creative concepts. (2) Test localized creative vs current → measure CPI + CTR. |
| **Khi nào** | T5/2026 (sau metadata localize xong T4 → ensure consistency messaging) |
| **Ai làm** | UA Team + Copywriter |
| **Đo lường** | CPI giảm >10% với localized creative. CTR tăng >15%. |
| **Confidence** | Trung bình — localized creative thường outperform non-localized, nhưng chưa có A/B data cho TW |

### 5.4 Tổng hợp TW Q2

| # | Action | Priority | Timeline | Impact lever |
|---|--------|----------|----------|-------------|
| TW-1 | Localize metadata TW | P0 | T4 | Organic: StoreSearch installs +20-44% |
| TW-2 | Giảm Max Conv, restore Discovery | P1 | T4 | Efficiency: ASA CPI giảm ~30% |
| TW-3 | Social coordination (AppReferrer) | P1 | T4 align → T5-T6 | Organic: AppReferrer installs +20% |
| TW-4 | Push Transfer development | P2 | T4 escalate | Revenue: potential +10-40% Re |
| TW-5 | Refresh creative FB TW | P2 | T5 | Efficiency: CPI giảm >10% |

---

## 6. ID — 8% REVENUE

### 6.1 Hiện trạng T3/2026

| Metric | T3/2026 | T2/2026 | PoP | T3/2025 | YoY |
|--------|---------|---------|-----|---------|-----|
| Re tổng (iOS+Adr) | 85,4M | 57,1M | +49,6% | 98,2M | -13,1% |
| — Admob | 9,0M | 9,8M | -8,2% | 14,6M | -38,4% |
| — IAP | 27,2M | 15,2M | +78,9% | 32,7M | -16,8% |
| — Mobile (Transfer) | 49,2M | 32,1M | +53,3% | 50,9M | **-3,3%** |
| User Tổng | 32.376 | 34.125 | -5,1% | 53.370 | -39,3% |
| — User Ads | 22.289 | 23.108 | -3,5% | 28.780 | -22,5% |
| — User Organic | 10.087 | 11.017 | -8,4% | 24.590 | -59,0% |
| Organic Share | 31,2% | 32,3% | -1,1pp | 46,1% | -14,9pp |
| FO (số đơn) | 29.152 | 28.359 | +2,8% | 42.535 | -31,5% |
| ME Tổng | 76,0M | 38,6M | +96,9% | 29,2M | +160,3% |
| ME Ads Install | 24,6M | 29,5M | -16,6% | 21,4M | +15,0% |
| CPI Ads | 1.104 | 1.277 | -13,5% | 744 | +48,4% |
| Me/Re | 88,9% | 67,6% | +21,3pp | 29,7% | +59,2pp |

### 6.2 Phân tích chi tiết ID

#### A. Ramadan distortion — T2+T3 không đáng tin

Ramadan 2026: ~18/02 → ~19/03. T2 có ~10 ngày Ramadan, T3 có ~19 ngày. T4 = first clean month. User giảm, Re giảm trong Ramadan là expected (education app: nghỉ = AU giảm, KB insight).

**T3 PoP recovery:** Re +49,6%, IAP +78,9%, Transfer +53,3% vs T2. Đây là partial Ramadan recovery (T3 có 12 ngày post-Ramadan vs T2 chỉ Ramadan onset). Chưa phải real trend.

#### B. Organic sụt -59% YoY — cần investigate

Organic ID giảm từ 24.590 → 10.087 (-59% YoY). Organic share từ 46,1% → 31,2%. Đây là decline lớn nhất cross-market.

**Possible causes:**
1. Google Ads halo effect mất: nếu paid budget tăng nhưng không tạo brand awareness → organic không benefit
2. ASO Android chưa optimize cho bahasa Indonesia
3. Competitive pressure: Migii JLPT #2 (29,4K DL), MARU #3 (26,4K DL) — cạnh tranh tăng
4. Seasonal: ID school year (Juli–Juni) → T3 gần cuối năm học, student motivation giảm

**Evidence missing:** Chưa có ASO audit ID, chưa có social media analysis ID, chưa có keyword data ID. KB ghi nhận: "No pending proposals, no actions folder for ID."

#### C. CPI tăng +48% YoY

CPI Ads 1.104 (T3/2026) vs 744 (T3/2025) = +48%. Mặc dù CPI ID vẫn thấp nhất cross-market, trend tăng nhanh.

**Possible causes:** Scale paid budget (ME +160% YoY) → diminishing returns. Broader keywords. Ramadan competition tăng.

#### D. Me/Re = 88,9% — warning signal

Me/Re T3 = 88,9%. KPI Me/Re ID 2026 = 41,22%. Actual gần gấp đôi target. ME tổng T3 = 76M vs Re = 85M → gần breakeven.

**Caveat:** ME Tổng trong BusMetrics có thể bao gồm nhiều hạng mục ngoài ads (booking, branding, lương). ME Ads Install = 24,6M → Me(Ads)/Re = 28,8% — hợp lý hơn. Cần verify ME Tổng components.

#### E. Price increase 20% — planned, chưa execute

KB ghi nhận: kế hoạch tăng giá ID 20% (tính đến 04/2026, chưa triển khai). ID pricing hiện tại thấp nhất: Vĩnh viễn Rp599.000 (~940K VNĐ) vs VN ₫999.000, JP ¥7.700 (~1,3M VNĐ).

### 6.3 Đề xuất Q2 — ID

#### Đề xuất ID-1: Wait T4 clean data trước mọi decision

| | |
|---|---|
| **Tại sao làm** | T2-T3 data bị Ramadan distort. CPI, Me/Re, Re, User đều bị ảnh hưởng. Quyết định budget/pricing dựa trên T2-T3 = quyết định sai vì data không đại diện. T4 = first clean month (Ramadan kết thúc ~19/03). |
| **Không làm thì sao** | Risk scale budget dựa T3 data (đã improve vs T2 nhưng vẫn distorted) → overspend nếu T4 thực tế kém hơn expected. |
| **Làm gì cụ thể** | (1) Giữ paid budget T4 ở mức KPI đã chốt (63M). Không tăng/giảm. (2) Cuối T4: review toàn bộ metrics T4 — CPI, Re, Me/Re, organic. (3) Mid-T5: quyết định scale up/down T5-T6 dựa T4 data. |
| **Khi nào** | T4 monitor → cuối T4 review → T5 decision |
| **Ai làm** | UA Leader |
| **Đo lường** | CPI Ads T4: nếu <1.000 → healthy, proceed. Nếu >1.100 → investigate. Re T4: so với T4/2025 (94,5M) — nếu gap <20% → recovery. |
| **Confidence** | Cao — waiting for clean data là prudent approach |

#### Đề xuất ID-2: Evaluate price increase 20% dựa T4 data

| | |
|---|---|
| **Tại sao làm** | KPI ARPPU ID target 315.169 (+26% vs 2025). Giá hiện tại thấp nhất cross-market. Kế hoạch tăng 20% đã lên nhưng chưa execute. ID user price-sensitive (CR 0,47-0,77%). Tăng giá có risk giảm CR → cần time clean data đánh giá baseline CR trước khi thay đổi. |
| **Không làm thì sao** | Delay revenue growth từ pricing. ARPPU tiếp tục thấp. Nhưng tăng giá sai timing (ngay post-Ramadan khi user quay lại) có thể giảm CR quá mức. |
| **Làm gì cụ thể** | (1) T4: establish CR baseline (clean month). (2) T5: so sánh T4 CR vs historical (T4/2025: 80,8%). (3) Nếu CR T4 ≥ 75%: proceed tăng giá T6. Nếu CR <70%: defer, investigate. (4) Tăng giá phased: +10% trước, monitor 2 tuần, rồi +10% tiếp nếu CR stable. |
| **Khi nào** | T4 baseline → T5 evaluate → T6 execute (nếu OK) |
| **Ai làm** | Monetization Specialist + Leadership |
| **Đo lường** | Post-price-increase: CR giảm <15% → acceptable. Revenue tăng net positive (ARPPU × new CR > old revenue). |
| **Nếu sai thì sao** | Nếu CR giảm >20% sau tăng giá → rollback về giá cũ. Phased approach cho phép rollback nhanh. |
| **Confidence** | Trung bình — price sensitivity cao, cần careful execution |

#### Đề xuất ID-3: ASO + Social audit — build strategic foundation

| | |
|---|---|
| **Tại sao làm** | ID organic sụt -59% YoY nhưng chưa có bất kỳ analysis nào. Không có ASO audit, không có social strategy, không có actions folder. Đây là market lớn thứ 2 về volume (32K users/tháng) nhưng ít strategic attention nhất. Không có data → không thể optimize. |
| **Không làm thì sao** | Organic tiếp tục decline không biết nguyên nhân. Paid budget tăng nhưng không hiệu quả (CPI +48%). Blind spending. |
| **Làm gì cụ thể** | (1) ASO Specialist: audit ID Play Store + App Store (metadata tiếng Indonesia? keyword coverage? competitor listing?). (2) Social Media: audit Instagram ID (380 posts existing, chưa analyzed). (3) Researcher: ID user behavior deep-dive (leverage report đã có: `Reports/Research/researcher-user-insight-indonesia`). |
| **Khi nào** | T4 (ASO + social audit parallel) → T5 (actions from findings) |
| **Ai làm** | ASO Specialist + Social Media Auditer + Researcher |
| **Đo lường** | Deliverables: ASO score ID, social audit report, strategic proposals. |
| **Confidence** | — (research task) |

### 6.4 Tổng hợp ID Q2

| # | Action | Priority | Timeline | Impact lever |
|---|--------|----------|----------|-------------|
| ID-1 | Wait T4 clean data | P0 | T4 monitor | Risk reduction: avoid bad decisions |
| ID-2 | Evaluate + execute price increase | P1 | T5 eval → T6 execute | Revenue: ARPPU +10-20% |
| ID-3 | ASO + Social audit | P1 | T4 audit | Foundation: understand organic decline |

---

## 7. US — 2% REVENUE

| Metric | T3/2026 | T3/2025 | YoY |
|--------|---------|---------|-----|
| Re | 24,6M | 38,9M | -36,7% |
| User Tổng | 2.422 | 4.064 | -40,4% |
| CPI Ads | 10.343 | 9.769 | +5,9% |
| Me/Re | 42,3% | 35,0% | +7,3pp |

US = GTM phase, 2% revenue. Q1 actual Re = 77M vs KPI 88M (-13%) — gap nhỏ nhất. Me/Re = 42,3% vs KPI target 53,27% — actually better than target.

**Đề xuất US Q2:** Maintain. Không tăng budget. Theo dõi CPI trend — nếu CPI giảm dưới 8.000 → reconsider scale. Budget theo KPI: T4 23M, T5 33M, T6 35M.

---

## 8. PRODUCT ROADMAP × MARKETING ALIGNMENT

| Tháng | Product Launch | Marketing Action |
|-------|---------------|-----------------|
| **T4** | **SRS system launching** | Push notification cho existing users: "Hệ thống ôn tập thông minh đã lên — nhớ từ vựng không cần cố gắng". In-app banner highlight SRS cho free users → paywall trigger. ASO: nếu SRS là unique feature, thêm vào keyword field (iOS) và description (Android). |
| **T4** | AI improvements (minor per leadership) | Không cần marketing action cho minor improvements. |
| **T5 cuối** | **Đề kiểm tra từ vựng JLPT** (chưa chắc chắn) | NẾU launch kịp: bundle với JLPT sale campaign T6. Copy angle: "Thi thử JLPT ngay trong Mazii — 500 đề miễn phí, Premium unlock full". Push notification → JLPT user segment. NẾU delay: JLPT campaign vẫn chạy nhưng feature khác (luyện đề hiện có). |

**Lưu ý:** "Đề kiểm tra từ vựng JLPT" launch cuối T5 (chưa chắc chắn) trùng JLPT prep peak. Nếu launch đúng hạn → đây là perfect product-marketing alignment. Recommend: Marketing team chuẩn bị 2 bản plan (có feature / không có feature) để không bị block bởi product timeline.

---

## 9. CROSS-MARKET: SEQUENCING & TIMELINE Q2

### Tuần 1–2 T4 (12–25/04): Tháo bottleneck + foundations

| Action | Market | Ai | Priority |
|--------|--------|----|----------|
| Kill FB JP → reallocate sang Google Ads + ASA JLPT | JP | UA Team | P0 |
| Draft metadata TW (Traditional Chinese) → native review | TW | UA Team (ASO) + TW reviewer | P0 |
| Approve Social VN proposals (Engage + JLPT + Sale giảm) | VN | Leader MKT | P1 |
| Giảm ASA Max Conv TW 50%, restore Discovery | TW | UA Team | P1 |
| Escalate KPI Admob gap cho Leadership | JP | Leader MKT | P0 |

### Tuần 3–4 T4 (26/04–09/05): JLPT prep + audits

| Action | Market | Ai | Priority |
|--------|--------|----|----------|
| Tăng ASA JLPT budget JP 20→35% | JP | UA Team | P1 |
| Deploy metadata TW localized (sau native review) | TW | UA Team | P0 |
| ASO audit ID (Play Store + App Store) | ID | ASO Specialist | P1 |
| Social audit ID (Instagram 380 posts) | ID | Social Media Auditer | P1 |
| Monitor ASO JP impact (tuần 2–3 post-deploy) | JP | UA Leader | P1 |
| Meeting alignment UA + Social cho TW AppReferrer | TW | UA Leader + Social Leader | P1 |
| Cuối T4: Review ID T4 data (first clean month) | ID | UA Leader | P0 |

### T5/2026: Ride the JLPT wave

| Action | Market | Ai | Priority |
|--------|--------|----|----------|
| ASA Brand audit JP: test tắt Brand variants 2 tuần | JP | UA Team | P1 |
| JLPT sale campaign VN chuẩn bị (push + banner + copy) | VN | Monetization + In-App MKT + Copywriter | P1 |
| Refresh creative FB TW (localized Traditional Chinese) | TW | UA Team + Copywriter | P2 |
| ID: evaluate price increase dựa T4 data | ID | Monetization + Leadership | P1 |
| Explore university partnership VN (research HCM + ĐN) | VN | Leadership | P2 |
| Chuẩn bị In-App Event JLPT JP (media, copy) | JP | UA Team + Dev | P1 |
| Social TW tăng output (sau alignment meeting) | TW | Social Media Leader | P1 |
| Nếu "Đề kiểm tra từ vựng JLPT" launch → bundle campaign | All | Monetization + In-App MKT | P1 |

### T6/2026: Peak JLPT + optimize

| Action | Market | Ai | Priority |
|--------|--------|----|----------|
| Submit In-App Event JLPT iOS JP (event 06/06→06/07) | JP | UA Team | P1 |
| JLPT sale campaign VN + push peak (2–4 tuần trước thi) | VN | Monetization + In-App MKT | P1 |
| JLPT ASA keywords JP peak spend | JP | UA Team | P1 |
| ID: execute price increase (nếu T4-T5 data OK) | ID | Product + Leadership | P1 |
| Social TW: đánh giá AppReferrer impact sau 2 tháng | TW | UA Leader + Social Leader | P2 |
| Transfer TW development status check | TW | Leader MKT → Product | P2 |
| Q2 Strategic Review — prepare Q3 direction | All | Strategic Consultant | P2 |

---

## 10. RISKS & MITIGATION

| # | Risk | Probability | Impact | Mitigation |
|---|------|------------|--------|-----------|
| 1 | **KPI Re 2026 không đạt do Admob structural gap** | Cao | Cao — JP target gap -39% | Escalate T4, revise KPI hoặc tìm lever bù (subscription growth) |
| 2 | **ASO JP deploy không cải thiện organic** | Thấp-TB | TB — Android organic tiếp tục decline | Monitor 4 tuần. Nếu không cải thiện → investigate deeper (screenshots, app size 334MB, reviews) |
| 3 | **TW recovery chỉ là noise** | TB | TB — TW budget Q2 265M không hiệu quả | Monitor T4. Nếu T4 MoM negative → giảm TW spend Q3 |
| 4 | **ID price increase giảm CR quá mức** | TB | TB — revenue giảm thay vì tăng | Phased +10% → monitor → +10%. Rollback nếu CR giảm >20% |
| 5 | **JLPT quiz feature delay (cuối T5 chưa chắc)** | TB | Thấp — campaign JLPT vẫn chạy được với features hiện có | Chuẩn bị 2 plan: có feature / không có feature |
| 6 | **Creative fatigue toàn hệ thống** | Cao | TB — CPI tăng dần tất cả market | Ưu tiên TW creative refresh T5. JP + VN: plan creative sprint Q3 |

---

## 11. QUALITY GATE — Anti-rationalization Self-check

| # | Nguyên tắc | Status | Ghi chú |
|---|-----------|--------|---------|
| 1 | **Sequence Rule** (Signal → Analyze → Conclude → Recommend) | ✅ | Data extraction → Gap analysis → Root cause → Actions. Không có action nào được quyết định trước khi có data. |
| 2 | **Evidence Chain Rule** (Signal → Mechanism → Outcome → Measurement) | ✅ | Mỗi đề xuất có bảng "Tại sao làm / Không làm thì sao / Làm gì / Đo lường / Nếu sai" |
| 3 | **Falsifiability Rule** | ✅ | Mỗi đề xuất có "Nếu sai thì sao" với condition cụ thể + đo được |
| 4 | **Mechanism Rule** | ✅ | Mỗi đề xuất giải thích HOW action dẫn đến outcome. Không dùng "best practice" |
| 5 | **Label Prohibition** | ✅ | Không dùng Dominant/Contender → market assessment bằng số + trend + gap vs KPI |
| 6 | **Alternative Paths Rule** | ✅ | JP-6 có 2 options cho Admob KPI. ID-2 có phased approach. TW-4 có fallback |

**Evidence gaps ghi nhận:**
- Web revenue chưa extract (ảnh hưởng ~4-15% Re tùy market)
- Retention data per acquisition source: không có → FO investigation JP cần data này
- Per-keyword ASA data: chưa có → Brand audit JP dựa trên estimate
- TW social content data: chưa audit → Social coordination dựa trên ASC AppReferrer proxy
- ID: chưa có ASO audit, social audit → cần build foundation Q2

---

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — report chiến lược Q2 cho Leadership, drive resource allocation tất cả market | Góc phản biện: **Logic & Data, Blind Spots, Pre-mortem** | Bỏ qua: Feasibility (report đã address rollback plans), Second-order Effects (actions chủ yếu tactical) | Ngày: 12/04/2026

### Tổng quan
- **Số lỗ hổng**: 1 Critical, 3 Major, 3 Minor
- **Đánh giá tổng thể**: **Reasonable (7/10)**
- **Tóm tắt 1 dòng**: Report có structure tốt, evidence chain đầy đủ, nhưng gap analysis bị phóng đại do thiếu Web revenue — đặc biệt VN gap thực tế có thể chỉ ~2-5% thay vì 17% được trình bày.

### Chi tiết phản biện

#### [CRITICAL] Gap analysis so sánh iOS+Adr actual vs TOTAL KPI target (bao gồm Web)
- **Góc phản biện**: Logic & Data
- **Vấn đề**: Bảng 2.1 so sánh Re actual (iOS + Android only) vs KPI target (bao gồm tất cả nguồn: IAP + Admob + Transfer + **Web**). Report ghi rõ "chưa bao gồm Web" ở header nhưng vẫn tính gap % trên số chưa đủ. Impact lớn nhất ở **VN** (Web = 15% Re): VN Q1 actual iOS+Adr = 855M, nhưng nếu include Web ≈ 855M / 0.85 ≈ **1.006M** vs KPI 1.024M → gap thực tế chỉ **-1,8%** — không phải -17% như report ghi. JP (Web = 4%) gap thay đổi từ -39% → ~-36%. TW (3%) và ID (5%) thay đổi nhỏ.
- **Tại sao nghiêm trọng**: Narrative "tất cả market đều dưới KPI" là đúng cho JP nhưng có thể SAI cho VN. Nếu VN gần đúng target → 3 đề xuất VN (Social proposals, JLPT campaign, partnership) vẫn hợp lý nhưng **urgency thay đổi**. VN có thể là "market đang on-track, cần maintain" thay vì "market cần fix gap -17%."
- **Gợi ý**: (1) Extract Web revenue hoặc ước tính từ tỷ trọng KPI. (2) Thêm cột "Estimated Total (incl Web)" và "Adjusted Gap" vào bảng 2.1. (3) Nếu VN adjusted gap <5% → recalibrate VN section từ "fix gap" sang "protect momentum."

#### [MAJOR] CR definition không nhất quán giữa report và KB
- **Góc phản biện**: Logic & Data
- **Vấn đề**: Report dùng **CR = FO/User tổng** (số đơn / unique users) — giá trị có thể >100% vì 1 user mua nhiều đơn. Nhưng KB dùng **%CR = paid subscribers / total users** (luôn <100%). Ví dụ: VN T3/2026 report ghi CR = 69,9% (FO/User), trong khi KPI file ghi CR target VN T3 = 3,00% (subscriber conversion). Report kết luận "surviving user bias KHÔNG confirmed" dựa trên FO/User metric, nhưng hypothesis gốc trong KB dùng %CR (subscriber rate). Hai metric khác nhau, kết luận có thể khác nhau.
- **Tại sao nghiêm trọng**: Nếu %CR (subscriber) T3 VN = 2,3% (giảm từ T2 = 3,94%) thì surviving user bias CÓ THỂ confirmed. Ngược lại nếu %CR = 3,5% thì bias rejected. Report dùng sai metric nên kết luận chưa valid.
- **Gợi ý**: Tính lại %CR per-market theo đúng definition KPI (%CR = số đơn unique / user tổng, hoặc dùng column "Số đơn IAP" nếu có). Clarify definition trước khi kết luận VN bias.

#### [MAJOR] Creative fatigue 11+ tháng — chỉ address TW, bỏ lỡ JP + VN
- **Góc phản biện**: Blind Spots
- **Vấn đề**: KB Action #2 (global) ghi rõ: creative chưa refresh 11 tháng, cùng 1 bộ cho tất cả market, CTR đang giảm. Report chỉ address creative refresh cho **TW** (TW-5, P2, T5). JP Google Ads đang có CPI +9,6% PoP với spend +15,6% nhưng conversions chỉ +5,5% — đây có thể là dấu hiệu creative fatigue chứ không chỉ diminishing returns. VN paid ads tuy budget nhỏ nhưng cũng dùng creative cũ.
- **Tại sao nghiêm trọng**: Nếu CPI tăng do creative fatigue → tất cả đề xuất paid ads (JP-1 reallocate, JP-2 tăng JLPT) sẽ bị ảnh hưởng vì creative mới ≠ CPI cũ. Chuyển budget từ FB sang Google/ASA nhưng dùng creative cũ → CPI Google/ASA cũng sẽ tăng dần.
- **Gợi ý**: Thêm đề xuất cross-market: "Creative refresh JP + VN" ở mức P1, T5. Hoặc ít nhất flag: "JP-1 và JP-2 effectiveness phụ thuộc vào creative quality — nếu CPI tăng sau reallocate → creative fatigue là root cause, không phải channel."

#### [MAJOR] JP Golden Week (cuối T4 – đầu T5) không được nhắc đến
- **Góc phản biện**: Blind Spots
- **Vấn đề**: KB ghi nhận JP Golden Week cuối T4 – đầu T5. Education app có hành vi nghịch mùa: nghỉ lễ = AU giảm. Report plan "Tăng ASA JLPT budget" vào T4 và "Monitor ASO impact tuần 3–4 T4" — đúng lúc Golden Week. Nếu AU giảm do holiday → ASO monitoring sẽ cho kết quả misleading (organic dường như không recover → kết luận sai ASO không hiệu quả). ASA JLPT CPI cũng có thể tăng nếu search volume giảm mà budget giữ nguyên.
- **Tại sao nghiêm trọng**: Quyết định "ASO có hiệu quả không?" dựa trên data tuần 3–4 T4 (Golden Week) có thể dẫn đến false negative.
- **Gợi ý**: Shift ASO impact measurement sang tuần 1–2 T5 (post-Golden Week). Ghi caveat: "T4 tuần cuối = Golden Week JP → metrics JP depressed, không đánh giá ASO/campaign performance dựa trên tuần này."

#### [MINOR] Thiếu Signal Pool Table formal (Mode A requirement)
- **Góc phản biện**: Domain Checklist 4.1
- **Vấn đề**: Bản v2 bỏ Signal Pool Table (bản v1 có 24 signals). Mode A workflow yêu cầu Signal Pool trước analysis. Report v2 đi thẳng vào Gap Analysis — data vẫn present nhưng không structured as signals.
- **Gợi ý**: Không cần thêm lại nếu Leadership không cần — Gap Analysis thay thế được. Nhưng ghi nhận violation.

#### [MINOR] Cross-market Channel Role Matrix không có
- **Góc phản biện**: Domain Checklist 4.10
- **Vấn đề**: Mode C yêu cầu Channel Role Matrix per market. Report có per-market channel analysis nhưng không consolidated thành matrix format. Khó so sánh channel roles across markets.
- **Gợi ý**: Thêm 1 bảng tổng hợp: Market × Channel × Role × Evidence (1 line mỗi cell).

#### [MINOR] TW-4 (Transfer) confidence overestimate khi cite VN case
- **Góc phản biện**: Logic & Data
- **Vấn đề**: Report dùng VN Transfer adoption (80,5% Re) làm evidence cho TW potential. Nhưng VN case rất đặc thù: sinh viên Việt Nam quen chuyển khoản ngân hàng, partner ĐH promote Transfer. TW user profile khác (IAP-dominant market, credit card culture). Report ghi caveat nhưng vẫn estimate "Transfer capture 20-40% Re TW" — range quá rộng, phần trên (40%) gần như không có evidence.
- **Gợi ý**: Estimate nên là 5-15% cho TW (conservative). 20%+ cần evidence từ TW-specific user research.

### Pre-mortem: 3 kịch bản thất bại

**1. "ASO JP đã deploy nhưng organic không recover — vì decline là data correction, không phải visibility problem"** (Xác suất: Trung bình)
- **Nguyên nhân:** Play Console thay đổi cách đếm installs từ 13/03/2026 (filter spam, multi-device). Decline -18,1% YoY có thể phản ánh REAL baseline chứ không phải lost visibility. Nếu đúng, metadata optimize sẽ cải thiện ranking nhưng KHÔNG tăng installs vì demand không thay đổi — chỉ cách đếm thay đổi.
- **Dấu hiệu cảnh báo sớm:** Tuần 2 T5 (3-4 tuần post-deploy): nếu keyword rankings cải thiện (辞書, japanese dictionary lên top 10) NHƯNG store visitors vẫn ~750/ngày → visibility tăng mà traffic không tăng = demand issue, không phải listing issue. So sánh: nếu visitors tăng >850/ngày → ASO working.

**2. "JLPT campaign VN không tạo lift — vì JLPT không phải primary motivation ở VN"** (Xác suất: Trung bình)
- **Nguyên nhân:** Q2/2025 VN revenue KHÔNG cao hơn Q1/2025 (T5: 325M ≈ T3: 325M, T6: 262M thấp hơn). Nếu JLPT seasonality drive JP nhưng không drive VN, campaign JLPT sẽ đổ resource vào segment sai. VN users chủ yếu là expats + job seekers (daily tool), không phải exam takers.
- **Dấu hiệu cảnh báo sớm:** Push notification open rate cho JLPT-themed content < 2% (vs regular push ~5%). Hoặc: JLPT feature usage trước campaign < 15% MAU → audience base cho JLPT nhỏ hơn tưởng.

**3. "KPI escalation tạo friction với Leadership thay vì alignment"** (Xác suất: Thấp-Trung bình)
- **Nguyên nhân:** Report recommend "revise KPI Admob" nhưng không quantify: subscription cần tăng bao nhiêu FO/tháng để bù 275M Admob gap? Nếu ARPPU subscription JP ~478K → cần ~575 FO thêm/tháng. Hiện FO JP ~26K/tháng → cần +2,2% — không lớn. Nếu trình kèm con số cụ thể "chỉ cần thêm ~575 đơn/tháng subscription = bù Admob" → conversation productive hơn. Thiếu con số → Leadership có thể thấy "team đang tìm lý do miss target."
- **Dấu hiệu cảnh báo sớm:** Leadership phản ứng defensively khi nghe "KPI không khả thi" → reframe: "Admob structural shift → cần redirect subscription target lên +2,2% FO, đây là achievable."

### Kill Question

> **Nếu include Web revenue, VN gap thực tế là bao nhiêu? Nếu VN gần đúng KPI (gap <5%), thì resource allocation cho VN Q2 có cần điều chỉnh không — hay nên shift sang market có gap thực sự lớn (JP -36%, TW -30%)?**
