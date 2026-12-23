# Data Notes — Global

> **Cập nhật:** 04/2026 | **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026
> Ghi chép về chất lượng dữ liệu và các data gaps áp dụng chung toàn bộ thị trường. Đọc trước khi phân tích data.

---

## Chất lượng dữ liệu

### FO (First Open) — Website không đáng tin
- FO tại Web thường xuyên không chính xác do nhiều yếu tố (đối thủ DDoS, bot traffic...)
- **Chỉ tin cậy FO Android và iOS**
- Ví dụ: FO tháng 12/2025 = 1,993,077 (gấp 4 lần bình thường) — nguyên nhân từ Web
- **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026

### Dữ liệu Web nói chung
- Website dễ bị ảnh hưởng bởi DDoS → doanh thu Web và user Web có thể không phản ánh chính xác
- Web Re giảm 22% T7→T11 có thể do yếu tố kỹ thuật, không phải demand giảm

## Dữ liệu thiếu

| Dữ liệu | Tình trạng | Cần để làm gì |
|----------|-----------|---------------|
| Admob Impression/DAU | Không có | Phân biệt DAU giảm vs eCPM giảm |
| Admob eCPM | Không có | Đánh giá tác động giảm tần suất ads |
| ASO Ranking Store | Không có | Chẩn đoán User Organic giảm |
| Search Volume từ khóa | Không có | Đánh giá nhu cầu thị trường theo mùa |
| Chi tiết quốc gia trong "Other" | Không có | Quyết định cắt/giữ từng nước |

## Chi phí chung bị duplicate trong file per-market/platform

### Lương NS, ME Booking, ME Branding duplicate 3x trong Other
- **Phát hiện:** 07/04/2026
- **Vấn đề:** Các file `MA_busMetrics_Other_Adr/iOS/Web_2025.xlsx` mỗi file đều chứa **cùng** con số Lương NS, ME Booking, ME Branding. Khi cộng 3 file → giá trị bị x3.
- **File Total tính đúng:** `MA_busMetrics_Total_2025.xlsx` chỉ tính 1 lần → dùng file Total cho chi phí chung.
- **Quy tắc khi phân tích per-market:** Chi phí chung (Lương NS, ME Booking, ME Branding) **chỉ lấy từ 1 platform file hoặc file Total**, KHÔNG cộng 3 platform files. ME Ads Install phân bổ đúng theo platform — cộng được.
- **Nguồn:** Phân tích busMetrics T12/2025, phiên 07/04/2026

## Paid Ads Data (mới, từ 04/2026)

### File mới thay thế file cũ
- **Phát hiện:** 08/04/2026
- **File mới:** `Raw Data/UA/Paid Ads/*.csv` (asa1, fb_ads1, gg_ads1, tiktok_ads1)
- **File cũ:** `Raw Data/UA/Paid Ads/2025/*.xlsx` (ua_paid_ads_*_download.xlsx) — giữ lại để tham chiếu Total Rev/CPP/Me/Re
- **Lý do chuyển:** File mới có granularity campaign/adgroup/ad + country + platform (iOS/Android). File cũ chỉ có channel + date aggregated.
- **Script clean:** `scripts/clean_paid_ads.py` — loại zero-spend, tính CTR/CR, output vào `Raw Data/UA/Paid Ads/Cleaned/`
- **Nguồn:** Sếp xác nhận, phiên 08/04/2026

### Ngày không có chi (spend = 0) = eUp gián đoạn thanh toán, KHÔNG phải lỗi dữ liệu
- **Type:** Observation | **Confidence:** ✅ Verified (LuongTD xác nhận, 21/08/2026)
- **Hiện tượng:** rải rác có ngày cả tài khoản quảng cáo chi ≈ 0 trong khi ngày liền kề chi bình thường. Ví dụ Apple Search Ads 06/07/2026: toàn tài khoản 0,51 USD / 8 lượt cài, so với 05/07 (180,39 USD / 487) và 07/07 (129,36 USD / 467). Cùng hiện tượng ở 22/06 và 23/06/2026.
- **Nguyên nhân:** **gián đoạn thanh toán phía eUp** (thẻ/hạn mức), nền tảng ngừng phân phối ngày đó. KHÔNG phải nền tảng ghi thiếu số, KHÔNG phải quyết định tắt campaign.
- **Quy tắc khi phân tích:** đếm **ngày hiệu lực** = ngày có chi ≥ 20% chi trung vị ngày của kỳ, rồi so **theo ngày**, không so tổng tuần. Không chuẩn hoá thì tuần có ngày dừng bị âm giả — ví dụ ASA JP tuần 06–12/07/2026: chi thô −44,2% nhưng theo ngày hiệu lực chỉ −34,9%; lượt cài thô −35,6% nhưng theo ngày −25,0%.
- **Cách ghi trong report:** xếp vào nhóm gián đoạn vận hành (cùng nhóm với tắt campaign), KHÔNG xếp vào "lỗi/thiếu dữ liệu".
- **Đã áp dụng:** tab Paid Ads của ASO/Paid Weekly Report tự đếm ngày hiệu lực và chuyển sang so theo ngày khi tuần nào thiếu ngày.

### GLOBAL trong Google Ads = campaign chạy global
- **Vấn đề:** `country_code = GLOBAL` trong gg_ads1.csv chiếm ~10% spend
- **Giải thích:** Đây là campaigns target toàn cầu, không target thị trường cụ thể — KHÔNG phải lỗi data
- **Quy tắc:** Khi tính spend per market, GLOBAL là category riêng. Không gộp vào bất kỳ market nào
- **Nguồn:** Sếp xác nhận, phiên 08/04/2026

### Google Ads spend chênh lệch giữa file cũ và mới
- File cũ (total) Jan 2025: 653M VND
- File mới (gg_ads1) Jan 2025: 915M VND (+40%)
- Nguyên nhân: File cũ chỉ có 4 market files (JP/VN/TW/ID), thiếu US/HK/KR/TH/GLOBAL/Other. File total cũ cũng có thể filter khác
- **Quy tắc:** Dùng file mới làm source of truth cho paid ads spend

## BusMetrics vs App Store Connect — methodology (UPDATED 13/04/2026 chiều)
> Phát hiện ban đầu: 09/04/2026 | Revised 13/04/2026 chiều | Source: Reconciliation test 3-way phiên Leader MKT - LuongTD

⚠️ **Lưu ý:** Note cũ ghi "ASC = total downloads gồm reinstall, BM = unique new users, ASA scale → attribution leakage" — diễn giải SAI. Bản đúng:

- **BusMetrics** (Adjust SDK): đếm **install events** (gồm cả first-install và re-install). Compute `User Organic = User Tổng − User Ads`. `User Ads` ≈ ASA conv (matching MMP↔ASA).
- **App Store Connect 4-source**: đếm **install events qua App Store** (gồm cả ASA paid traffic) — NOT organic-only. Apple đếm cả organic search và paid ASA chung trong source "Recherche dans l'App Store" (StoreSearch).
- **Reconciliation 3-way** (JP iOS, đã verify):
  - BM Tổng ≈ ASC 4-source + Institutional + Unavailable (gap ~3% tháng bình thường)
  - BM Organic ≈ (ASC 4-source − ASA) + Institutional + Unavailable
  - BM Ads ≈ ASA conv
- **Trend BM giảm trong khi ASC raw "tăng" KHÔNG phải attribution leakage** — đó chỉ là hiệu ứng ASA scale lên đẩy ASC tổng tăng, che lấp organic real giảm. Khi tách `ASC − ASA` thì 2 nguồn align.
- **Quy tắc:** Khi cần organic real từ ASC, luôn `ASC − ASA conv`. Cross-validate với BM Organic (đã loại institutional) — nếu lệch > 10% → có gap lớn từ Institutional/Unavailable, ghi rõ trong report.
- **Chi tiết methodology + bằng chứng test:** xem [`asc-data-methodology.md`](asc-data-methodology.md) Section 2.

## Dữ liệu thiếu — cập nhật

| Dữ liệu | Tình trạng | Cần để làm gì |
|----------|-----------|---------------|
| BusMetrics Q1 2026 | **ĐÃ CÓ** (cập nhật 10/04/2026) | UA Health Review Q1 2026 complete |
| D1/D7/D30 retention (paid vs organic) | Không có | Post-install quality scoring, paid vs organic user quality |
| ASA keyword-level data (brand vs generic) | Không export | Cannibalization test, brand keyword spend % |

## Google Ads December 2025 data inflated ~7x (CRITICAL)
> Phát hiện: 10/04/2026 | Type: Observation | Confidence: Verified
> Source: Cross-check paid_ads_all_cleaned.csv vs BusMetrics Q1 2026 + 2025

- **Vấn đề:** Google Ads data trong `gg_ads1.csv` (và do đó `paid_ads_all_cleaned.csv`) tháng 12/2025 bị **PHỒNG ~7.0x** cho Android ở JP, ID, US, VN. TW bị phồng ~3.5x (vì có thêm FB spend cùng tính).
- **Tháng 1/2026 KHỚP:** Cùng file source, data Jan 2026 khớp BusMetrics (ratio 0.98–1.00x).
- **Hệ quả:** Mọi phân tích MoM Dec→Jan dùng paid_ads_cleaned cho Android sẽ thấy "giảm 80-90%" — hoàn toàn sai.
- **BusMetrics (source of truth) cho thấy:** JP Adr +21% spend, ID Adr +31%, VN flat, TW -3%, US -40%.
- **Nguyên nhân:** Chưa xác định. Hệ số 7.0x chính xác gợi ý lỗi hệ thống trong export (có thể attribution window, double-count, hoặc merge nhiều export period).
- **Khuyến nghị:** Re-export Google Ads Dec 2025 từ Google Ads console. Verify settings.
- **Quy tắc tạm:** Khi phân tích paid ads có liên quan Dec 2025 Android, **dùng BusMetrics** thay vì paid_ads_cleaned. iOS data KHÔNG bị ảnh hưởng (iOS channels là ASA + FB, không qua Google Ads export).
- **Report liên quan:** `Reports/UA/paid-ads-analysis-jan-2026.md`

## Cột `conversion` kênh Meta trong paid_ads_MA_all_cleaned.csv lệch bất thường
> Type: Observation | Confidence: ✅ | Source: UA Leader Mode 3 attribution analysis, 21/10/2026

- Tổng `conversion` kênh Meta (JP, 90 tuần) = 942.328 — gấp ~3,5x tổng BM User Ads cả 4 kênh cộng lại (268.652). Tổng 4 kênh (ASA+Meta+Google+TikTok) = 1.306.427, gấp ~4,86x BM User Ads — vượt xa ngưỡng cảnh báo 5% ở Step 4 `pre-analysis-checklist.md`.
- CR tính từ cột này ra tới 5.280% ở giai đoạn 2025 — không thể là install CR thật.
- **Quy tắc tạm:** loại cột `conversion`/`conv` khỏi mọi phép tính ratio/True-CPI định lượng channel-level, chỉ dùng cột `spend` (đáng tin hơn) cho correlation. Cần Paid Ads/Growth xác nhận lại định nghĩa cột theo campaign objective trước khi dùng lại.

### Play Console crosstab theo quốc gia × nguồn traffic chỉ có từ 2026-04 — không có baseline 2025
> Type: Observation | Confidence: ✅ | Source: UA Leader Mode 3 attribution analysis, 21/10/2026

- File `Raw Data/UA/ASO/Play Console/Crosstab/PPV+Install_Adr_Crosstab_{Ads,Explore,Search}_byCountry_Total_*.csv` chỉ có kỳ từ 2026-04 trở đi, KHÔNG có dữ liệu 2025.
- Giới hạn mọi phân tích organic-by-country YoY cần dimension này trước mốc 2026-04 — đặc biệt ảnh hưởng Hàn Quốc/Hong Kong/Thái Lan (3 thị trường không có pipeline ASO riêng vì không nằm trong `registry.project('MA').markets`, nên không có nguồn organic nào khác để đối chiếu).
- Nếu cần xác nhận organic cho 3 thị trường này → phải Extractor pull thêm kỳ 2025 cho dimension này trước.

## Ghi chú format dữ liệu
- Đơn vị tiền tệ: VND
- Dữ liệu raw: 19 file Excel daily, theo thị trường × nền tảng
- File tổng: `MA_busMetrics_Total_2025.xlsx`
- Các file có 2 dòng cuối (NaN + filter description) cần bỏ khi đọc
- Thị trường: VN, JP, TW, US, ID, Other
- Nền tảng: Adr (Android), iOS, Web

---

## File cần đọc trước khi phân tích UA/User/install (phát hiện 13/04/2026)

Ngoài file này, **BẮT BUỘC** đọc:
1. [`metric-definitions.md`](metric-definitions.md) — Định nghĩa BM cột User Ads/Organic/NU/RU (tránh lỗi "User Organic = DAU")
2. [`asc-data-methodology.md`](asc-data-methodology.md) — ASC 4-source chuẩn "Pháp cũ" BAO GỒM ASA (phải trừ ASA mới ra organic); chuẩn "API mới" đã organic-only (KHÔNG trừ). Institutional Purchase xử lý riêng
3. [`pre-analysis-checklist.md`](pre-analysis-checklist.md) — 7-step checklist bắt buộc (anomaly scan, period normalization, etc.)
4. [`analytical-discipline.md`](analytical-discipline.md) — Các pattern lỗi đã xảy ra và cách tránh

## Institutional Purchase spike — anomaly đã biết

> Phát hiện: 13/04/2026 | Source: Leader MKT LuongTD review + daily scan

**JP iOS 2025-03-04: BM User Organic = 10.389 (48× median 213/day)** = Apple Business Manager / VPP bulk download dump. Ngày đó ASC 4-source chỉ có ~407 install → 9.982 install institutional qua source KHÔNG có trong 4 file ASC export.

**Hệ quả cho YoY analysis:**
- T3/2025 JP iOS BM User Organic raw = 16.809
- Clean (trừ institutional) = **~6.633**
- YoY vs T3/2026 (5.419) = **−18,3%** (không phải −67,8% như tính raw)

**Markets khác T3/2025 iOS clean (không institutional trong T3):**
- US iOS 2025-03-31: spike nhỏ 174 (8,7× median), trừ ~154 adj
- US Adr 2025-03-31: spike 316 (7,2× median), trừ ~272 adj
- TW/VN/ID 2025: không có spike trong T3

**Bảng anomaly đầy đủ 2025 (phát hiện bởi `scripts/anomaly_scan.py`):**

| Market × Platform | Date | Value | Ratio | Suggest Adj |
|---|---|---:|---:|---:|
| **JP iOS** | **2025-03-04** | **10.389** | **48,8×** | **−10.176** (lớn nhất) |
| US iOS | 2025-03-31 | 174 | 8,7× | −154 |
| US iOS | 2025-04-01 | 123 | 6,2× | −103 |
| US iOS | 2025-04-28 | 102 | 5,1× | −82 |
| US iOS | 2025-12-31 | 397 | 19,8× | −377 |
| US Adr | 2025-03-31 | 316 | 7,2× | −272 |

**Quy tắc:** Trước mọi YoY analysis, **BẮT BUỘC** chạy:
```bash
python scripts/anomaly_scan.py --year 2025 --metric User_Organic
```
Sau đó subtract SuggestAdj khỏi baseline khi market+platform+period overlap. Xem `pre-analysis-checklist.md` Step 3.

## Store Listing — Device Language = Audience Language

> **Cập nhật:** 14/04/2026 | **Nguồn:** Leader MKT xác nhận

- App Store / Play Store cho phép **custom store listing per device language**. User device đặt tiếng Việt → thấy VN listing, device tiếng Anh → thấy EN listing, v.v.
- **EN listing là catch-all:** Nhiều expats (Vietnamese, Nepalese, Filipino, Indonesian) đặt device language = English vì EN phổ biến toàn cầu. EN listing KHÔNG chỉ cho "English speakers" mà là listing phần lớn expats thấy.
- **JP listing = coverage:** Cho device đặt JP — expats đã giỏi tiếng hoặc native JP. Đây là listing đầy đủ, không phải kênh target chính cho expats.
- **Implication cho messaging:** Message per listing phải match audience thực tế của listing đó, không phải ngôn ngữ listing đó. EN listing message cần work cho non-native English speakers.
