# Paid Ads Analysis — Tháng 1/2026

| | |
|---|---|
| **Report Date** | 10/04/2026 |
| **Period** | Tháng 1/2026 vs Tháng 12/2025 |
| **Nguồn dữ liệu** | `paid_ads_all_cleaned.csv` (platform data), `MA_busMetrics_*_Adr/iOS_2025.xlsx` & `*_Q1_2026.xlsx` (BusMetrics) |
| **Phân tích bởi** | Paid Ads Specialist |
| **Yêu cầu bởi** | Leader MKT - Lương Thân |

---

## CẢNH BÁO DATA DISCREPANCY — ĐỌC TRƯỚC

> **PHÁT HIỆN NGHIÊM TRỌNG:** Dữ liệu Google Ads Android trong `paid_ads_all_cleaned.csv` tháng 12/2025 bị **PHỒNG ~7x** so với BusMetrics.
> Tháng 1/2026 hai nguồn **KHỚP NHAU** (ratio 0.98–1.00x). Vì vậy:
>
> - **Kết luận "Android spend giảm 83% MoM"** trong UA Health Review là **SAI** — dựa trên Dec data bị phồng.
> **Sản phẩm:** Mazii (MA)
> - Report này sử dụng **BusMetrics làm source of truth** cho December 2025 Android.
> - Bức tranh thực tế KHÁC HOÀN TOÀN: Android KHÔNG sụp, thực tế TĂNG ở đa số market.

### Bằng chứng Data Discrepancy

| Market | BusMetrics Dec Spend | paid_ads Dec Spend | Ratio | Jan Spend (cả 2 nguồn khớp) |
|--------|---------------------:|-------------------:|------:|-----------------------------:|
| JP Adr | 34,157,738 | 239,104,167 | **7.0x** | ~41,000,000 |
| ID Adr | 12,088,508 | 84,619,556 | **7.0x** | ~15,888,000 |
| US Adr | 11,837,806 | 82,864,641 | **7.0x** | ~7,134,000 |
| VN Adr | 3,039,034 | 21,273,240 | **7.0x** | ~3,040,000 |
| TW Adr | 23,939,270 | 84,774,756 | **3.5x** | ~23,147,000 |

**Nguyên nhân có thể:**
- Google Ads raw export (`gg_ads1.csv`) đã chứa giá trị bị phồng từ nguồn — không phải lỗi cleaning script.
- Hệ số 7.0x chính xác ở 4/5 market gợi ý lỗi hệ thống: có thể data export bao gồm cả attribution window dài (view-through conversions), hoặc bị nhân bản khi merge nhiều export period.
- TW ratio là 3.5x (không phải 7.0x) vì TW có thêm Facebook Ads spend mà paid_ads tính đúng, nhưng Google Ads phần vẫn bị phồng ~7x.

> **Khuyến nghị:** Re-export Google Ads data tháng 12/2025 từ Google Ads console. Verify export settings (conversion type, attribution model, date range).
> Cho đến khi fix, **dùng BusMetrics cho mọi so sánh liên quan đến Dec Android.**

---

## QUYẾT ĐỊNH — Sếp đọc 30 giây

```
===================================================
Period: Tháng 1/2026 vs Tháng 12/2025 (CORRECTED)
Markets: JP, TW, ID, US, VN | Platform: iOS + Android
===================================================

BỨC TRANH THỰC TẾ (dùng BusMetrics):
✅ JP Adr: Spend +21%, Installs +28%, CPI -5% — TĂNG TRƯỞNG
✅ ID Adr: Spend +31%, Installs +29%, CPI +2% — TĂNG TRƯỞNG
✅ VN Adr: Spend flat, Installs +5%, CPI -4% — ỔN ĐỊNH
⚠️ TW Adr: Spend -3%, Installs -3%, CPI -1% — GIẢM NHẸ (không nghiêm trọng)
⚠️ US Adr: Spend -40%, Installs -23%, CPI -21% — GIẢM nhưng CPI CẢI THIỆN
⚠️ US iOS: Spend +28%, Installs +2%, CPI +26% — SCALE ISSUE (CPI tăng mạnh)

KHÔNG CÓ DELIVERY CRISIS. Android KHÔNG sụp.
Dec data trong paid_ads_cleaned bị phồng 7x → tạo ảo giác "decline".

Top issues thực sự:
1. US Adr giảm 40% spend — có thể do giảm budget hoặc delivery thực
2. US iOS CPI tăng 26% khi scale spend — diminishing returns
3. VN iOS spend giảm 41% — ASA scale down sau Tết push?
4. ID iOS ASA mới launch — kết quả ban đầu tích cực
===================================================
```

---

## 1. Tổng quan Paid Ads — Số liệu đã CORRECTED

### 1.1 Android — BusMetrics (Source of Truth)

| Market | Dec Spend | Jan Spend | Δ% | Dec Installs | Jan Installs | Δ% | Dec CPI | Jan CPI | Δ% |
|--------|----------:|----------:|---:|-----------:|-----------:|---:|--------:|--------:|---:|
| **JP** | 34,157,738 | 41,412,412 | **+21%** | 5,059 | 6,462 | **+28%** | 6,752 | 6,409 | **-5%** |
| **ID** | 12,088,508 | 15,887,982 | **+31%** | 16,448 | 21,258 | **+29%** | 735 | 747 | +2% |
| **TW** | 23,939,270 | 23,146,628 | -3% | 2,781 | 2,709 | -3% | 8,608 | 8,544 | -1% |
| **US** | 11,837,806 | 7,134,445 | **-40%** | 788 | 604 | **-23%** | 15,023 | 11,812 | **-21%** |
| **VN** | 3,039,034 | 3,039,638 | 0% | 2,965 | 3,101 | +5% | 1,025 | 980 | -4% |
| **Other** (KR+) | 9,915,391 | 6,077,745 | -39% | 1,160 | 670 | -42% | 8,548 | 9,071 | +6% |

> **Nhận xét:** JP và ID — 2 market lớn nhất Android — đều TĂNG mạnh cả spend lẫn installs, CPI kiểm soát tốt. TW và VN ổn định. US và Other (chủ yếu KR) giảm thực sự.

### 1.2 iOS — BusMetrics + paid_ads (data iOS reliable cả 2 nguồn)

| Market | Dec Spend | Jan Spend | Δ% | Dec Installs | Jan Installs | Δ% | Dec CPI | Jan CPI | Δ% |
|--------|----------:|----------:|---:|-----------:|-----------:|---:|--------:|--------:|---:|
| **JP** | 64,666,375 | 66,661,868 | +3% | 5,654 | 6,563 | **+16%** | 11,437 | 10,157 | **-11%** |
| **TW** | 31,046,137 | 27,198,452 | -12% | 2,364 | 2,216 | -6% | 13,133 | 12,274 | -7% |
| **VN** | 15,726,865 | 9,335,564 | **-41%** | 4,544 | 3,365 | -26% | 3,461 | 2,774 | **-20%** |
| **US** | 2,658,112 | 3,389,141 | **+28%** | 389 | 395 | +2% | 6,833 | 8,580 | **+26%** |
| **ID** | 0 | 3,821,154 | **NEW** | 0 | 635 | NEW | — | 6,018 | NEW |

### 1.3 Tổng hợp Paid Ads Install (Corrected)

| | Dec 2025 | Jan 2026 | MoM |
|---|--------:|--------:|----:|
| **Total Spend (Android)** | ~85,028,000 | ~96,699,000 | **+14%** |
| **Total Spend (iOS)** | ~114,097,000 | ~110,406,000 | -3% |
| **Total Spend (All)** | ~199,125,000 | ~207,105,000 | **+4%** |
| **Total Installs (Adr)** | ~29,201 | ~33,804 | **+16%** |
| **Total Installs (iOS)** | ~12,951 | ~13,174 | +2% |
| **Total Installs (All)** | ~42,152 | ~46,978 | **+11%** |

> **Kết luận chính:** Paid ads tháng 1/2026 thực tế **TĂNG** cả spend (+4%) và installs (+11%) so với tháng 12/2025. CPI trung bình GIẢM. Không có delivery crisis.

---

## 2. Phân tích theo Channel

### 2.1 Google Ads (Android) — Channel chính

| Market | Jan Spend | Jan Installs | Jan CPI | Ghi chú (so Dec BusMetrics corrected) |
|--------|----------:|------------:|--------:|---------------------------------------|
| JP | 40,738,736 | 6,324 | 6,442 | Spend +21%, installs +28%, CPI ổn |
| ID | 15,887,980 | 21,258 | 747 | CPI thấp nhất hệ thống, volume lớn nhất |
| TW | 10,173,296 | 1,382 | 7,361 | Stable, 2 campaign mới launch 9/1 |
| US | 7,134,443 | 604 | 11,812 | CPI cao nhất, giảm 21% so Dec (cải thiện!) |
| VN | 3,039,638 | 3,101 | 980 | Flat, hiệu quả cao |
| KR | 6,077,746 | 670 | 9,071 | Volume nhỏ, CPI tăng +6% |

**Google Ads iOS (mới Jan 2026):**
- JP iOS Google Ads: 2,747,965 spend, 67 installs, CPI 41,014 — **thử nghiệm**, CPI quá cao, không recommend scale.

### 2.2 Apple Search Ads (iOS) — Channel chính iOS

| Market | Jan Spend | Jan Installs | Jan CPI | MoM Installs | MoM CPI |
|--------|----------:|------------:|--------:|------------:|--------:|
| JP | 62,006,553 | 6,382 | 9,716 | +13% | **-15%** |
| VN | 9,335,562 | 3,365 | 2,774 | -26% | **-20%** |
| TW | 7,907,365 | 994 | 7,955 | -20% | **-30%** |
| US | 3,389,140 | 395 | 8,580 | +2% | +26% |
| ID | 3,821,154 | 635 | 6,018 | NEW | NEW |
| TH | 1,381,399 | 220 | 6,279 | -24% | +41% |
| HK | 141,371 | 37 | 3,821 | -18% | -4% |

> **JP ASA:** Hiệu suất tốt nhất — installs tăng 13%, CPI giảm 15%. Seasonal effect tháng 1 (New Year resolution, back to school) giúp tăng search volume.
>
> **VN ASA:** Giảm 26% installs — có thể là scale down sau push tháng 12 (Tết preparation). CPI giảm 20% là tín hiệu tích cực.
>
> **TW ASA:** CPI giảm mạnh 30% nhưng volume cũng giảm 20%. Spend giảm 44% có thể là budget reallocation sang Facebook.
>
> **US ASA:** CPI tăng 26% khi scale spend +28% — dấu hiệu diminishing returns. Cần optimize keyword bids.
>
> **TH ASA:** CPI tăng 41% — audience saturation hoặc bidding competition. Volume nhỏ (220/tháng), cần review ROI.

### 2.3 Facebook Ads — Multi-platform

**Install campaigns:**

| Market | Platform | Jan Spend | Jan Installs | Jan CPI | So với Dec |
|--------|----------|----------:|------------:|--------:|-----------|
| TW | iOS | 19,291,086 | 1,222 | 15,786 | Spend +14%, CPI +5% |
| TW | Android | 12,973,334 | 1,327 | 9,776 | Spend -6%, CPI -7% |
| JP | iOS | 1,907,351 | 114 | 16,731 | NEW (Dec không có install FB JP) |
| JP | Android | 673,679 | 138 | 4,882 | NEW |

> **TW Facebook:** Là channel chính cho TW. iOS CPI cao (15,786) nhưng đây là channel duy nhất scale iOS tại TW ngoài ASA. Android CPI cải thiện -7%.
>
> **JP Facebook install campaigns:** Mới launch tháng 1. CPI Android tốt (4,882) nhưng iOS CPI quá cao (16,731). Recommend: tập trung Android, pause iOS nếu CPI không giảm sau 2 tuần.

**Non-install campaigns (engagement/retention):**

| Market | Platform | Jan Spend | Type | Ghi chú |
|--------|----------|----------:|------|---------|
| JP | Android | 2,769,309 | Sale promotion | 5 campaigns tương tác sale khác nhau |
| VN | Android | 3,629,296 | Engagement/Frequency | Campaign giữ chân user |

### 2.4 TikTok Ads

| Market | Jan Spend | Jan Installs (non-install) | CPI |
|--------|----------:|---------------------------:|----:|
| VN | 2,643,577 | 48 (traffic campaign) | N/A |

> VN TikTok đang chạy traffic/non-install campaign, không đo install trực tiếp. Spend giảm 36% từ Dec (4.1M→2.6M). Impressions tăng 3x (228K→722K) — có thể switch sang traffic optimization thay vì conversion.

---

## 3. Deep Dive: Vấn đề theo Market

### 3.1 TW Android — CPI thực sự KHÔNG tăng 17%

**Kết luận trước (sai):** CPI tăng +17% (7,287 → 8,544) dựa trên paid_ads_cleaned Dec data bị phồng.

**Kết luận đúng (BusMetrics):** CPI **GIẢM 1%** (8,608 → 8,544). Hoàn toàn ổn định.

Phân tích channel mix Jan:
- Google Ads: 10.2M spend (44%), 1,382 installs, CPI 7,361
- Facebook Ads: 13.0M spend (56%), 1,327 installs, CPI 9,776

Có 2 campaign Google Ads mới launch ngày 9/1:
- `TW_MA_Trungdt 9/1 (Học Hiragana)`: 4.2M spend, 561 installs, CPI 7,512
- `TW_MA_Trungdt 9/1 (Sổ tay từ vựng)`: 1.6M spend, 200 installs, CPI 7,810

Cả 2 campaign mới có CPI tốt, cao hơn nhẹ so với campaign chính (7,092) nhưng trong phạm vi chấp nhận được. Campaign chính `TW_MA_Trungdt_T4` vẫn chạy hiệu quả nhất (CPI 7,092).

Một campaign JLPT mới (`TW_MA_JLPT_Uyennp_31/1`) vừa launch cuối tháng — 36K spend, 6 installs — quá sớm để đánh giá.

**Đề xuất:** TW Android hoạt động tốt. Không cần can thiệp CPI. Tiếp tục scale 2 campaign mới nếu CPI giữ < 8,000.

### 3.2 US — GTM Priority nhưng Paid đang co lại

**Thực trạng (corrected):**

| Channel | Dec Spend | Jan Spend | Δ% | Dec Installs | Jan Installs | Δ% | Dec CPI | Jan CPI | Δ% |
|---------|----------:|----------:|---:|-----------:|-----------:|---:|--------:|--------:|---:|
| Google Ads Adr | 11,837,806 | 7,134,443 | **-40%** | 788 | 604 | -23% | 15,023 | 11,812 | **-21%** |
| ASA iOS | 2,658,112 | 3,389,141 | +28% | 389 | 395 | +2% | 6,833 | 8,580 | +26% |

**Chẩn đoán:**

1. **Google Ads Android (-40% spend):** CPI CẢI THIỆN từ 15,023 → 11,812 (-21%). Spend giảm có thể do:
   - Budget allocation shift (tháng 12 có end-of-year push)
   - Delivery decrease do audience pool nhỏ (US là market mới, brand awareness thấp)
   - CPI giảm 21% cho thấy những user còn lại có quality tốt hơn — giảm spend có thể do cắt low-quality traffic

2. **ASA iOS (+28% spend, chỉ +2% installs):** CPI tăng 26% khi scale — diminishing returns rõ ràng. ASA competition ở US cao, keyword pool hẹp cho niche "Japanese dictionary".

**Đề xuất scale US:**

| Action | Priority | Expected Impact |
|--------|---------|----------------|
| Mở rộng keyword portfolio ASA (broader match, competitor terms) | Cao | Tăng impression pool, giảm CPI |
| Test Facebook Ads iOS (US chưa có FB) | Cao | Kênh mới, diversify traffic |
| Google Ads: test creative mới (English-language assets) | Trung bình | Cải thiện CTR, giảm CPI tiếp |
| TikTok Ads test (US audience có affinity TikTok cao) | Thấp | Kênh bổ sung, awareness |

> **Lưu ý:** US CPI cao nhất hệ thống (11,812 Adr, 8,580 iOS). Với LTV cũng cao hơn các market khác, cần verify LTV/CAC ratio trước khi quyết định scale budget. BusMetrics cho thấy US Adr LTV/CAC ~2.4x (ngày 3/1) — chưa đủ high conviction.

### 3.3 ID iOS — ASA mới launch: Đánh giá ban đầu

**Context:** ID iOS Apple Search Ads launch ngày 20/1/2026. Trước đó ID iOS không có paid ads.

**Performance 12 ngày đầu (20/1–31/1):**

| Campaign | Spend | Installs | CPI | CTR | CR |
|----------|------:|--------:|----:|----:|---:|
| ID_MA_Discovery KW 20/1 | 3,016,854 | 569 | 5,302 | 19% | 78% |
| ID_MA_JLPT_Uyennp_29/1 | 804,300 | 66 | 12,186 | 12% | 59% |
| **Tổng** | **3,821,154** | **635** | **6,018** | **17%** | **76%** |

**Đánh giá:**

- **CPI 6,018:** Tốt cho thị trường iOS ID. So sánh: ID Android CPI chỉ 747 (khác biệt iOS/Android lớn do ID là Android-dominant market).
- **Discovery KW campaign:** Hiệu suất tốt — CTR 19%, CR 78%, CPI 5,302. Đây là Search Match/Discovery nên target rộng.
- **JLPT campaign (launch 29/1):** CPI cao hơn (12,186) nhưng mới 3 ngày, cần thêm thời gian optimize.
- **Volume ramp:** Avg 53 installs/ngày, tăng dần từ ~41 (tuần 1) lên ~75 (tuần cuối) — healthy growth.

**Đề xuất:**
1. Tiếp tục scale Discovery KW campaign — CPI tốt, volume còn headroom
2. JLPT campaign: monitor thêm 2 tuần, pause nếu CPI > 8,000
3. Target: 1,500+ installs/tháng (ramp lên từ 635 hiện tại)

### 3.4 JP — Market lớn nhất, hoạt động tốt

**Android (Google Ads):**
- Spend +21%, Installs +28%, CPI -5% — tất cả metrics cải thiện
- Campaign chính `JP_MA_Trungdt_T4 (English)` chạy ổn định 31/31 ngày
- Daily spend tăng dần: 715K (1/1) → 1.9M (31/1) — healthy ramp
- Seasonal boost từ tháng 1 (New Year resolution, 日本語勉強)

**iOS (ASA):**
- Spend +3%, Installs +16%, CPI -11% — hiệu suất tuyệt vời
- CTR tăng từ 22% → 29% — keyword relevance và creative cải thiện
- CR ổn định 92% → 96%

**Facebook (mới launch Jan):**
- Android install: 674K spend, 138 installs, CPI 4,882 — **tốt hơn Google Ads!**
- iOS install: 1.9M spend, 114 installs, CPI 16,731 — quá cao
- Non-install (sale promotion): 2.8M spend — hỗ trợ retention/monetization

**Đề xuất:** Scale Facebook Android install campaign. Pause Facebook iOS install.

### 3.5 VN — Market trưởng thành

- **Android (GG):** Flat spend, +5% installs, CPI 980 — hiệu quả nhất hệ thống
- **iOS (ASA):** Spend -41%, installs -26% — scale down sau push cuối năm. CPI giảm 20% (3,461→2,774)
- **Facebook Adr (engagement):** 3.6M/tháng cho retention — convert 3,837 events
- **TikTok (traffic):** 2.6M/tháng, 722K impressions nhưng chỉ 48 conversions — chi phí awareness, không phải acquisition

> VN là market dominant, paid ads chủ yếu để duy trì visibility. Organic chiếm phần lớn installs. Không cần tăng paid budget.

---

## 4. Cross-channel Observations

### 4.1 Channel Efficiency Ranking (Jan 2026, CPI thấp → cao)

| Rank | Channel × Market | CPI | Volume |
|------|-----------------|----:|-------:|
| 1 | Google Ads × ID Adr | 747 | 21,258 |
| 2 | Google Ads × VN Adr | 980 | 3,101 |
| 3 | ASA × VN iOS | 2,774 | 3,365 |
| 4 | ASA × HK iOS | 3,821 | 37 |
| 5 | FB × JP Adr | 4,882 | 138 |
| 6 | ASA × ID iOS | 6,018 | 635 |
| 7 | ASA × TH iOS | 6,279 | 220 |
| 8 | Google Ads × JP Adr | 6,442 | 6,324 |
| 9 | Google Ads × TW Adr | 7,361 | 1,382 |
| 10 | ASA × TW iOS | 7,955 | 994 |
| 11 | ASA × US iOS | 8,580 | 395 |
| 12 | Google Ads × KR Adr | 9,071 | 670 |
| 13 | FB × TW Adr | 9,776 | 1,327 |
| 14 | ASA × JP iOS | 9,716 | 6,382 |
| 15 | Google Ads × US Adr | 11,812 | 604 |
| 16 | FB × TW iOS | 15,786 | 1,222 |
| 17 | FB × JP iOS | 16,731 | 114 |
| 18 | Google Ads × JP iOS | 41,014 | 67 |

### 4.2 Budget Allocation Efficiency

Top 5 channels theo volume × efficiency (CPI < 10,000):
1. **ID Google Ads Adr** — 21K installs, CPI 747. Scale headroom lớn.
2. **JP Google Ads Adr** — 6.3K installs, CPI 6,442. Core channel.
3. **JP ASA iOS** — 6.4K installs, CPI 9,716. Core channel.
4. **VN ASA iOS** — 3.4K installs, CPI 2,774. Hiệu quả nhất iOS.
5. **VN Google Ads Adr** — 3.1K installs, CPI 980. Hiệu quả nhất Adr.

### 4.3 New Channel Assessment

| Channel | Launch | Volume | CPI | Verdict |
|---------|--------|-------:|----:|---------|
| ID ASA iOS | 20/1 | 635 | 6,018 | ✅ Tiếp tục scale |
| JP FB Adr install | Jan | 138 | 4,882 | ✅ Scale — CPI tốt hơn GG! |
| JP FB iOS install | Jan | 114 | 16,731 | ❌ CPI quá cao, pause |
| JP GG iOS | Jan | 67 | 41,014 | ❌ Không hiệu quả |
| TW GG Adr (2 camps mới) | 9/1 | 761 | 7,596 | ✅ CPI chấp nhận được |
| TW JLPT GG | 31/1 | 6 | 5,933 | ⏳ Quá sớm |

---

## 5. Action Items

### Ưu tiên cao (tuần này)

| # | Action | Owner | Deadline |
|---|--------|-------|----------|
| 1 | **Re-export Google Ads data tháng 12/2025** — verify conversion settings, attribution model. Fix paid_ads_all_cleaned.csv | Data team | ASAP |
| 2 | **Scale JP FB Android install** — tăng budget gấp 2, target CPI < 5,500 | Media buyer | Tuần sau |
| 3 | **Scale ID ASA iOS** — tăng budget Discovery KW, target 1,500 installs/tháng | Media buyer | Tuần sau |

### Ưu tiên trung bình (tháng này)

| # | Action | Owner | Deadline |
|---|--------|-------|----------|
| 4 | **US: Test Facebook Ads iOS** — kênh mới cho GTM market | Media buyer | Giữa tháng 4 |
| 5 | **US: Mở rộng ASA keyword portfolio** — broader match, competitor terms | ASO + Media buyer | Giữa tháng 4 |
| 6 | **Pause JP FB iOS install + JP GG iOS** — CPI quá cao, reallocate budget | Media buyer | Ngay |
| 7 | **TH ASA: Review ROI** — CPI tăng 41%, volume nhỏ | Media buyer | Cuối tháng 4 |

### Monitoring

| Metric | Target | Frequency |
|--------|--------|-----------|
| JP FB Adr CPI | < 5,500 | Weekly |
| ID ASA volume | > 50/ngày | Weekly |
| US ASA CPI | < 8,000 | Weekly |
| TW campaign mới CPI | < 8,000 | Bi-weekly |

---

## 6. Tổng kết

### Trước report này (nhận định sai):
- "Android spend sụp 83%"
- "Delivery crisis toàn hệ thống"
- "TW CPI tăng 17%"

### Sau report này (đã correct):
- **Android paid TĂNG** ở JP (+28% installs) và ID (+29% installs) — 2 market lớn nhất
- **Không có delivery crisis** — December data bị phồng 7x trong paid_ads export
- **TW CPI ổn định** (-1%) — Dec baseline sai
- **US giảm thực 23% installs** nhưng CPI cải thiện 21% — cần strategy scale mới
- **Channel mới hứa hẹn:** ID ASA iOS, JP FB Android

> **Bài học:** Luôn cross-check paid_ads platform data với BusMetrics trước khi kết luận. Khi 2 nguồn chênh > 10%, investigate data quality trước khi diagnose business issues.
