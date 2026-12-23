# Bản đồ tiền và hành vi người dùng — Artasy, 09/2025–08/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-28 (bản sửa lần 5)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** researcher + growth-strategist (Đợt 2; bản sửa lần 5 sau phản biện 29/09: rút câu "ẩn gói tuần không làm giảm chuyển đổi" và đọc ba lần đổi bằng một chuẩn; trần CPI theo thiết bị; quy tắc dừng áp cho mọi dòng chi 09/2026; thêm cổng trước khi khởi chạy; Comp giữ tắt; kiểm luồng thanh toán Android lên P2; phần dùng thử và paywall trả về R3)
**Period so sánh:** PoP 06–08/2026 vs 03–05/2026 (92 ngày mỗi kỳ) + cửa sổ 7 và 14 ngày quanh ba lần đổi gói tuần (12/05, 22/06, 24/07) + 5 đoạn cấu hình US iOS 06/04–24/09 + mọi dòng chi 01–27/09/2026 | YoY chỉ tham khảo (AA ra mắt 04/2025)
**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_*.csv (qua scripts/extract_bm_period.py); …/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv; …/Business Metrics/ASC Sales/{sales,subscription_event}/AA_asc_*_2026-04..09.csv (báo cáo Sales Apple, vendor ARTASY, từ 05/04/2026); …/Business Metrics/Play Sales/PlayGCS_{Sales,Earnings}_*.csv; …/Business Metrics/Price History/*.csv; products/AA/Raw Data/GA4/{_cache/slim_20260823..20260924.csv.gz, profile/ga4_profile_AA_20260514_20260917.csv, adhoc/*}; truy vấn GA4 một lần 29/09 (thiết bị × nền tảng × paywall, 2,02 GiB, q_device_pay.sql, Phụ lục B); products/AA/Raw Data/UA/Paid Ads/Cleaned/{paid_ads_AA_all_cleaned.csv (tới 27/09), asa_adgroup_daily_usd_AA_2025-06-01_2026-09-27.csv, asa_api_keywords_AA_2026-09-01_2026-09-30.csv}; …/UA/Paid Ads/TikTok/tiktok_platform_daily_AA_2026-09-15_2026-09-28.csv; …/UA/ASO/Play Console/GCS/PlayGCS_Installs_byCountry_Daily_2026-0[6-8].csv; …/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv; Raw Data/FX/{usdvnd,gbpusd,cadusd,audusd,eurusd}_daily.csv; sổ dữ kiện chung 28/09 (FB-, LF-, DNU-)
**Scope:** US, GB, CA, AU, VN, DE, FR, PH, ID, MX, SG × iOS + Android. Cắt lát BM: US, VN, DE, FR, ID, "Other" (GB/CA/AU/PH/MX/SG nằm trong Other; tách nước bằng báo cáo store). Re = IAP + Admob, VND; Me/Re_NoAdmob = ME tổng / IAP. Đơn mới = Order number − Renew User (salesPkgMix, tới 31/08) hoặc Units có Subscription = New (báo cáo Sales Apple, tới 24/09). Lượt tải đầu = 1F. Mọi trần hoà vốn tính ở mức nhận về 70%.
**Báo cáo đi kèm:** R2 `all_competitors_all_20260926_landscape-segment-map_2025-09_2026-09.md` (D1, D2) · R3 `all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md` (D3: giá, gói, paywall, dùng thử — gồm công tắc gói tuần) · R4 `all_research_all_20260926_voice-of-customer-reviews_2025-04_2026-09.md` · R5 `all_research_personas_20260926_artasy-personas-anti-personas_2026-05_2026-09.md` (D5) · R6 `all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md` (D4) · R7 `all_aso_all_20260926_keyword-brandterm-competitor_2026-08_2026-09.md` (D6). R1 sở hữu bản đồ tiền, luật dừng/tiếp tục chi UA, Comp ASA và lịch đo US iOS.

## 0. Chốt

- **Tình hình:** Re 12 tháng 845,2 triệu VND (US iOS 61,09%). IAP/ngày 06–08 +26,6% so 03–05; gói năm tạo 81,0 trên 85,0 triệu phần tăng (C1).
- **Nguyên nhân chính:** US iOS 06–08 âm 25,3 triệu tiền mặt vì ME tổng/ngày +77% (0,47 triệu là ASA High Diff/Discovery, ngừng từ 09/07) và phí 70%; theo lứa −55 đến +18 triệu (T4).
- **Cần quyết:**
  - Dừng trong 24 giờ 4 ô Meta 22/9 và UAC ID (đều trên trần); từ 01/10 mọi chiến dịch mới qua cổng khởi chạy (3.6).
  - Comp ASA giữ tắt tới 27/12 (0 chi từ 26/09); Product gắn AdServices để quyết lại 01/2027 (3.4).
  - Gói tuần: R1 rút câu "ẩn không làm giảm chuyển đổi"; đề nghị R3 cho xen kẽ 2 tuần bật/ẩn 05/10–29/11 (3.3).
- **Rủi ro lớn nhất:** chiến dịch mở không cổng: 05–09/2026, luật dừng theo ngày đã có thể chặn ≈127 triệu ròng (T4); mùa lễ dễ lặp lại.

## 1. Executive Summary

### US iOS (61,09% Re 12 tháng)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 09/2026: 7 dòng chi US iOS 83,4 triệu; mọi dòng có lượt cài đều có cận dưới 95% CPI trên trần 14.181 VND (Bảng 4) | Không có cổng trước khởi chạy: 05–09 mở 29 chiến dịch, trung vị sống 6 ngày; 6 dòng reach/non_install chi 16,1 triệu, 0 lượt cài (GT1, T2) | Cổng khởi chạy và luật dừng theo ngày (3.6), trần theo kênh × thiết bị (3.2) | Chi sau ngày luật dừng bật = 0 |
| P2 | Trần gộp 14.181 VND là bình quân một lượt tải (84,6% iPad); tính riêng: iPad 15.751, iPhone 3.990 (06–08, T1) | Meta và TikTok mang về chủ yếu iPhone (Meta 65–72% phần lượt tải tăng thêm, T4; TikTok 100%, T1) | Trần theo kênh: Meta 7,3–9,1 nghìn; TikTok 4,0–5,5; Google iOS 12,7–13,1; Comp ≤ 14,2 | CPI mỗi kênh ≤ trần kênh |
| P2 | Comp ASA 01–25/09: 21,05 triệu / 423 lượt cài, CPI 49.757 [cận dưới 45.234] = 3,2 lần trần; 0 chi từ 26/09 (T2) | Hoà vốn cần 6,5–8,7% đơn mới / lượt cài, gấp 2,5–4,3 lần trung bình; tỉ lệ thật chưa đo, app chưa gắn AdServices (T4) | Giữ tắt tới 27/12; Product gắn AdServices; quyết lại 01/2027 bằng luật chi phí mỗi đơn (3.4) | Chi Comp = 0 tới 27/12 |
| P2 | Gói tuần: ở cả 3 lần đổi, đơn mới / lượt tải đầu trong 7 ngày đổi cùng chiều "có gói tuần thì cao hơn": 3,83→1,64%; 1,62→2,56%; 2,89→1,17% (WK10, T1 đếm) | Độ lớn dài hạn chưa tách được khỏi yearly_offer (01/08) và việc thay gói năm (07/09): cả đoạn 24/07–06/09 −19% (bỏ offer) đến +3% (gộp offer) (WK11, T4) | Đề nghị R3 (chủ D3) cho xen kẽ 2 tuần bật / 2 tuần ẩn 05/10–29/11, luật đọc khai trước (3.3) | Giá trị đơn mới / lượt tải đầu; bật lại khi cận dưới 80% của chênh > 0 |

### Other iOS + Android (28,31% Re) và đợt quảng cáo 22/09, 17/09

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 4 ô Meta 22/9 (US, UK, CA, SG) vẫn ACTIVE 28/09, 0,95 triệu/ngày; CPI 25.359–32.226 [cận dưới 18.761–22.704] (Bảng 4) | Cận dưới vượt cả trần gộp (12.925–14.181) lẫn trần theo thiết bị (6,3–9,1 nghìn) (T1 trần, T2 CPI) | Dừng trong 24 giờ | 0 chi từ 30/09 |
| P1 | UAC ID Android 17–27/09: 2,24 triệu, 2.561 lượt cài; GA4 0/413 người bấm trả tiền; Google Play 1 đơn mới / 1.745 lượt cài (17–24/09) | Chuyển đổi ≤ 0,41 lần trung bình ID Android (9/1.163 = 0,77%, 06–08; T1) | Tạm dừng cùng lúc; chỉ mở lại khi #5 bác lỗi luồng, theo luật chi phí mỗi đơn | Chi phí gồm Thuế / đơn mới Play ≤ 175.358 VND |
| P2 | Android bấm → trả thấp hơn iOS ngay trong cùng loại thiết bị: điện thoại 9/872 (1,0%) so 18/223 (8,1%); tablet 25/634 (3,9%) so 270/1.563 (17,3%) (AN1, T2) | Chưa tách lỗi luồng thanh toán với cách ghi sự kiện bấm: Android có nhiều người bấm hơn (18–22% so với 11% người xem, gộp); store US Android 1,10% không thấp hơn iPhone 0,69% (AN3, T1) | #5: gắn sự kiện mở bảng thanh toán và mã lỗi Play Billing; mua thử trên máy tầm thấp ở ID, MM, PH, ES | Trần tác động ≈5,4 triệu/30 ngày nếu toàn bộ chênh là lỗi (T4) |

### Hành động hợp nhất (xếp theo lợi ích ròng kỳ vọng 90 ngày so với hiện trạng 29/09, lấy điểm giữa; 29/09–27/12/2026)

| # | Priority | Market × Platform | Action | Metric + Target | Lợi ích ròng 90 ngày (tầng) | Rủi ro nếu sai (khả năng) | Owner / hạn |
|---|:---:|---|---|---|---:|---|---|
| 1 | P1 | Mọi nước × iOS, Android trả phí | Cổng khởi chạy: khai trần theo nước × thiết bị, mục tiêu đo được lượt cài hoặc mua, ngân sách thử ≤ 1,5 triệu/dòng, luật dừng theo ngày (3.6) | Chi sau ngày luật dừng bật = 0; không chi UA cho reach/non_install | 16–128 triệu, giữa ≈80 nếu nhịp mở như 05–09 (GT3, T4) | Chặn nhầm dòng tốt: < 2,5% mỗi dòng khi cận dưới 95% đã vượt trần | TrungDT, DuongPA; LuongTD duyệt / từ 01/10 |
| 2 | P2 | Toàn cầu (đọc US iOS) | Gói tuần xen kẽ 2 tuần bật / 2 tuần ẩn 05/10–29/11 — R3 chủ quyết (D3) | Giá trị đơn mới / lượt tải đầu US iOS theo khối; bật lại khi cận dưới 80% của chênh > 0 | 9–67 triệu nếu bật tốt hơn; −2 đến −3 triệu nếu ẩn tốt hơn 3% (WK11, T4) | Công tắc toàn cầu chạm Other iOS, Android; MDE ≈42% nền | DucND (R3); LuongTD chốt trước 03/10 |
| 3 | P1 | US, UK, CA, SG iOS; ID Android | Dừng 4 ô Meta 22/9 và UAC ID | Chi = 0 từ 30/09 | ≈8 triệu nếu các ô còn chạy tới trung vị 15 ngày; ≤ 90 triệu nếu chạy hết 90 ngày (LV1, T4) | Mất ≤ 0,26 triệu/ngày giá trị lượt cài; khả năng CPI thật dưới trần < 2,5% mỗi ô | TrungDT / 30/09 |
| 4 | P2 | US iOS | Comp giữ tắt tới 27/12; Product gắn AdServices (gửi duyệt ≤ 10/10) để quyết lại 04/01/2027 | Chi Comp = 0; ≥ 1 lượt cài ASA gán được/ngày từ ngày bản mới lên | 0 so với hiện trạng; tránh 27–34 triệu so với kế hoạch bản 4 (CP4, T4) | Nếu Comp ≥ hoà vốn (4–9%, T4): mất (k − 1) × 0,918 triệu/ngày | TrungDT (ASA), DucND / 10/10 |
| 5 | P2 | Android, mọi nước | Kiểm luồng thanh toán: sự kiện mở bảng thanh toán, mã lỗi Play Billing, mua thử máy tầm thấp | Mở bảng / bấm ≥ 90% và lỗi ≤ 5% → bác lỗi luồng; < 70% hoặc lỗi ≥ 20% → sửa | 0 trực tiếp; trần ≈16 triệu nếu toàn bộ chênh cùng thiết bị là lỗi (AN2, T4); điều kiện mở lại UAC ID | ≈1 ngày công + mua thử | DucND / gắn 06/10, đọc 20/10 |
| 6 | P3 | — | Đưa phép tính cổng (trần, cận dưới, LTV, luật Comp, chỉ số gói tuần) vào scripts/ nhận `--product`; khai truy vấn GA4 vào config/bq_query_registry.json | Chạy lại được sau `git pull` | 0 trực tiếp | — | SanDK + DucND / 10/10 |

Thứ tự: #3 ngay (30/09); #1 từ 01/10; #5 gắn trước 06/10, đọc 20/10; #2 chỉ khi Leader chốt trước 03/10. Hoàn tiền UAC ID chỉ đề nghị Google khi #5 đã bác lỗi luồng. Lịch đo US iOS thay bản 4: không đo Comp trong 90 ngày; nếu #2 chạy thì 05/10–29/11 giữ nguyên giá và ưu đãi US iOS ngoài công tắc gói tuần (DucND ghi nhật ký); không khoá trang store, không khoá chiến dịch. Theo dõi, không phải hành động: GB/CA/AU 06–08 = 5,79% / 3,88% / 2,16% IAP toàn app (T1, C10). PH/ID/MX giá trị iOS mỗi lượt tải đầu ≈2.758 / 1.690 / 5.103 VND (T2); Meta PH iOS CPI 7.862 [6.523–9.566] trên trần 6.234 → giữ organic. VN (2,10% Re) — IAP / New User Tổng 03–07 3.045 ± 1.229 VND, 08 2.769, 01–20/09 3.863 (9 Số đơn), đều trong ±1 độ lệch chuẩn; gói năm VN iOS là yearly_offer 209.000 từ 21/08 (VN1). DE (1,96%) — Số đơn 13/14/13 → 5/5/7, ghi nhận đều −23% trong khi tiền mặt đi ngang (DE1). FR 13 → 17 Số đơn (n<30). US Android (4,16%) — đơn mới / New User Tổng 01–08 1,83% so iOS 2,75% (p ≈ 0,001; AP20); trên store, 18 đơn mới / 1.642 lượt cài 06–08 = 1,10%, cao hơn iPhone US 0,69% (AN3), nên phần lớn chênh là iPad.

## 2. Bảng số tổng

### Bảng 1 — Bản đồ tiền 09/2025–08/2026 (VND, BM; tỉ lệ = tổng / tổng)

| Thị trường | Nền tảng | Re | Tỉ trọng Re | Số đơn | User tổng (a) | User Ads | ARPPU | %CR_Tổng | ME tổng | Me/Re |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | iOS | 516.375.721 | 61,09% | 2.191 | 39.279 | 19.270 | 233.141 | 5,58% | 589.291.769 | 1,141 |
| US | Android | 35.154.740 | 4,16% | 142 | 4.607 | 1.088 | 242.911 | 3,08% | 32.537.956 | 0,926 |
| Other | iOS | 194.851.781 | 23,05% | 898 | 43.833 | 355 | 215.180 | 2,05% | 8.481.284 | 0,044 |
| Other | Android | 44.453.295 | 5,26% | 237 | 32.139 | 2.420 | 185.635 | 0,74% | 6.451.801 | 0,145 |
| VN | Cả hai | 17.783.677 | 2,10% | 260 | 9.037 | 67 | 67.785 | 2,88% | 879.500 | 0,049 |
| DE | Cả hai | 16.561.415 | 1,96% | 68 | 3.868 | 0 | 242.108 | 1,76% | 0 | 0 |
| FR | Cả hai | 9.881.534 | 1,17% | 40 | 2.691 | 0 | 245.513 | 1,49% | 0 | 0 |
| 7 mã còn lại (gồm ID) | Cả hai | 10.161.320 | 1,20% | 50 | 6.927 | 0 | 199.554 | 0,72% | 0 | 0 |
| **Tổng** | Cả hai | **845.223.483** | 100% | **3.886** | 142.381 | 23.200 | **215.239** | **2,73%** | 637.642.309 | **0,754** |

(a) User tổng Android = 0 từ dòng BM đầu tiên tới 26/12/2025, nên %CR_Tổng Android 12 tháng bị thổi lên (01–08/2026: US Adr 2,93%). ME tổng = quảng cáo + Thuế; chi quảng cáo BM 12 tháng 589.110.777 VND chưa Thuế (file quảng cáo chỉ phủ 505,7 triệu vì thiếu Meta trước 01/2026). Me/Re toàn app 0,754 · 0,819 khi thêm Booking + Branding · 1,010 khi tính đủ 7 khoản chi (M5). BM `IAP` = tiền nhận về sau phí store: US iOS khớp báo cáo Apple trong 0,2% mỗi tháng 05–08; thu nhập Google Play US cao hơn BM 0,70–1,16% (F1, T1).

### Bảng 2 — So kỳ 06–08/2026 với 03–05/2026 (trung bình ngày; tháng 08 làm mốc)

| Chỉ số | Toàn app 03–05 | 06–08 | US iOS 03–05 | 06–08 | 08/2026 | Tầng |
|---|---:|---:|---:|---:|---:|---|
| IAP tiền mặt/ngày (ghi nhận đều, triệu) | 3.476.372 (2,23–2,37) | 4.400.608 (2,85–2,94) | 2.118.092 (1,33–1,43) | 2.588.191 (1,70–1,79) | 2.512.774 | T2 (T4) |
| Đơn mới (kỳ) / Đơn mới / User tổng | — | — | 345 / 3,00% | 336 / 2,05% | 110 / 2,60% | T2 |
| ME tổng/ngày | 1.920.314 | 2.888.120 | 1.614.198 | 2.862.946 | 2.029.553 | T2 |
| Chi quảng cáo US iOS/ngày (file quảng cáo), triệu | — | — | 1,624 | 2,674 | 1,976 | T2 |
| ME tổng / đơn mới | — | — | 430.453 | 783.902 | 571.965 | T2 |
| Me/Re_NoAdmob tiền mặt (cùng mức phí 70%) | 0,552 | 0,656 | 0,762 (0,849–0,852) | 1,106 | 0,808 | T2 |

IAP 03–05 → 06–08 +85,0 triệu, trong đó gói năm +81,0 (95%); tỉ trọng gói năm trong đơn mới US iOS 18,2% (01) → 50,0% (06, 08) (C1). Ghi nhận đều: mỗi dòng salesPkgMix chia đều theo ngày từ ngày bán (RC1).

### Bảng 3 — Lãi lỗ US theo ba cách nhìn (VND; RC3, RC5)

| Kỳ | IAP tiền mặt | IAP ghi nhận đều | ME tổng | Net Profit tiền mặt | Net Profit ghi nhận đều | Theo lứa: đơn mới × LTV − ME tổng (T4) |
|---|---:|---:|---:|---:|---:|---:|
| US 06–08/2026 | 252.547.291 | 168,6–177,4 triệu | 264.857.904 | −12.310.612 | −96,2 đến −87,4 triệu | — |
| US iOS 06–08/2026 | 238.113.599 | — | 263.391.068 | −25.277.469 | −106,5 đến −98,8 triệu | 336 × 0,62–0,84 triệu − 263,4 = **−54,8 đến +17,5 triệu** |
| US 03–05/2026 | 208.974.398 | 131,0–143,0 triệu | 170.620.263 | +38.354.135 | −39,6 đến −27,6 triệu | — |
| US 09–12/2025 | 22.741.619 | — | 143.284.284 | −120.542.665 | — | — |

Ghi nhận đều chia gói năm cho 365 ngày còn chi quảng cáo tính ngay, nên kỳ gói năm tăng luôn trông lỗ hơn; US còn 179,4 triệu tiền gói năm đã thu cho dịch vụ sau 31/08 (RC2). Cách theo lứa gồm giả định gia hạn năm 2 của gói năm 0–40% (chưa quan sát, U-17), nên dấu chưa xác định.

### Bảng 4 — Mọi dòng chi 01–27/09/2026 (VND chưa Thuế; lượt cài do nền tảng tự báo; LN1, LN2)

| Dòng chi (kênh · nước · thiết bị) | Ngày có chi | Chi, triệu | Lượt cài | CPI [cận dưới 95%] | Trần gộp d = 1 / theo thiết bị | Trạng thái | Quyết |
|---|---|---:|---:|---|---|---|---|
| TikTok US_AA_ios_anhdm_16/9 (iPhone) | 16–21/09 | 36,05 | 261 | 138.112 [122.334] | 14.181 / 3.990–5.513 | ngừng chi từ 22/09; tắt (LF-03) | Giữ tắt; bài học ở 3.6 |
| ASA Comp (US_AA_brand_hienbt_13/1) | 01–25/09 | 21,05 | 423 | 49.757 [45.234] | 14.181 / 13.928–14.164 | 0 chi 26–27/09 (T2) | Giữ tắt (#4) |
| Meta US_AA_anhdm_8/9 (iOS) | 08–11/09 | 9,77 | 166 | 58.855 [50.553] | 14.181 / 7.283–9.096 | ngừng chi từ 12/09 | Giữ tắt |
| Google US_AA_ios_anhdm_17/8 (74% iPad) | 01–24/09 | 5,93 | 337 | 17.592 [15.811] | 14.181 / 12.717–13.110 | không có dòng chi sau 24/09 | Chỉ mở lại khi CPI 7 ngày ≤ 12.717 |
| TikTok US_AA_reach_anhdm_8/9 · Global_AA_anhdm_17/9 (non_install) | 11–13/09 · 19–22/09 | 5,84 · 1,63 | 0 | — | — | ngừng chi từ 14/09 · 23/09 | Không cấp ngân sách UA cho reach/non_install |
| TikTok 22/9 × 5 ô (US, UK, CA, AU, SG; iPhone) | 22–27/09 | 7,70 | 10 | 571.202–1.700.981 [56.742–305.293] | 12.925–14.181 / 3.184–5.513 | tắt 25/09 (AU), 28/09 (4 ô; LF-03) | Giữ tắt |
| Meta US_AA_anhdm_22/9 | 22–27/09 | 1,86 | 66 | 28.160 [22.134] | 14.181 / 7.283–9.096 | ACTIVE 28/09, 400.000/ngày | Dừng (#3) |
| Meta UK / CA / SG _anhdm_22/9 | 22–27/09 | 1,05 / 1,07 / 1,00 | 36 / 42 / 31 | 29.256 [21.132] / 25.359 [18.761] / 32.226 [22.704] | 12.925 / 6.266–8.196 | ACTIVE 28/09, 200.000/ngày mỗi ô | Dừng (#3) |
| Meta AU_AA_anhdm_22/9 | 22–25/09 | 0,63 | 10 | 63.123 [34.324] | 12.925 / 6.266–8.196 | không còn chạy (LF-03) | Giữ tắt |
| Google ID_AA_and_anhdm_17/9 #2 (UAC) | 17–27/09 | 2,24 | 2.561 | 874 [841] | luật người trả: 1 đơn Play / 1.745 lượt cài | ≈0,20 triệu/ngày tới 27/09 | Tạm dừng (#3) |
| **Tổng** | | **95,81** | | | | | |

Mọi dòng có lượt cài ở US, GB, CA, AU, SG đều có cận dưới 95% trên trần gộp (T2 CPI, T1 trần). Trần theo thiết bị ở 3.2. "Trạng thái" ghi quan sát chi (T2) hoặc cấu hình đọc qua MCP 28/09 (LF-03, T1).

## 3. Detail

### 3.1 Tiền: vì sao IAP tăng và vì sao US âm

- **IAP tăng (C1, T2):** gói năm +81,0 trên +85,0 triệu (95%); gói năm chiếm 46,09% IAP 01–08/2026. Ghi nhận đều cho mức tăng gần bằng tiền mặt (+24,4% đến +27,6% so với +26,6%; RC1).
- **US iOS âm 06–08 (US1, F3, F10; T2):** chi quảng cáo US iOS/ngày 1,624 → 2,674 triệu (+1,05), trong đó ASA 1,100 → 1,869; riêng High Diff + Discovery + cate 42,8 triệu (0,47 triệu/ngày trên 92 ngày) có impression cuối 09/07. Sau đó chi về 2,126 triệu/ngày (10/07–31/08) và 1,976 (08). Phí 85% → 70% từ 25–26/04 làm mất 68,57 triệu ở US iOS (25/04–31/08) và giải thích 37–49% mức xấu đi Me/Re_NoAdmob US. Tháng 08, Me/Re_NoAdmob tiền mặt US iOS 0,808, dưới mức 0,849–0,852 của 03–05 khi quy về cùng phí 70%.
- **Theo lứa (RC5, T4):** 336 đơn mới US iOS 06–08 × LTV 0,62–0,84 triệu = 208,6–280,9 triệu so với ME tổng 263,4 triệu → −54,8 đến +17,5 triệu. Dải LTV gồm đuôi gói tháng mới đo (LT5) và giả định gia hạn năm 2.

### 3.2 Trần CPI theo thiết bị (DEV2–DEV4; T1 trần, T4 cơ cấu kênh)

| Nhóm, 06–08/2026 | iPad | iPhone | Gộp mọi thiết bị |
|---|---:|---:|---:|
| US: tiền nhận về / lượt tải đầu (VND) | 17.169 | 4.349 | 15.457 |
| US: trần (/1,09) | **15.751** | **3.990** | 14.181 |
| US: đơn mới / lượt tải đầu | 2,43% (324/13.353) | 0,69% (14/2.031) | 2,19% |
| GB/CA/AU: trần | 14.193 | 3.184 (3 đơn mới) | 12.925 |
| GB/CA/AU: đơn mới / lượt tải đầu | 1,96% (52/2.655) | 0,88% (3/339); CA + AU 0/159 | — |

US 05/04–24/09: iPad 630/22.047 (2,86%) so iPhone 35/4.014 (0,87%); iPad cao hơn ở cả 5/5 đoạn cấu hình gói tuần (DEV3) và ở cả 7/7 thị trường (14/05–17/09: 2,34% so 0,77%, FB-121). Trần iPhone lấy dải từ tỉ lệ tiền (0,25 × trần iPad, đo) đến tỉ lệ chuyển đổi (0,35 ×, 45 đơn iPhone toàn iOS) vì mỗi nước chỉ có 3–14 đơn iPhone. Trần kênh = tỉ trọng iPhone × trần iPhone + phần còn lại × trần iPad:

| Kênh | Tỉ trọng iPhone (nguồn) | Trần US | Trần GB/CA/AU/SG |
|---|---|---:|---:|
| Meta | 65–72% phần lượt tải tăng thêm 22–26/09 so 08–21/09 (GB/CA/AU iPhone +15,7/ngày, iPad +6,2; DEV4, T4) | 7.283–9.096 | 6.266–8.196 |
| TikTok | 100% (file nền tảng, LF-01) | 3.990–5.513 | 3.184–4.968 |
| Google iOS | 25,8% (phân khúc thiết bị Google, 74,2% TABLET) | 12.717–13.110 | — |
| ASA / Comp | chưa đo; dùng cơ cấu nền US 15,5% | 13.928–14.164 | — |
| Ghi chú | Hệ số user tăng thêm gộp 0,16%–1,47% mỗi user (7–61% mức trung bình 2,40%; WK3b) nên mọi trần trên vẫn là cận trên | | |

### 3.3 Gói tuần: một chuẩn đọc cho cả ba lần đổi (WK10–WK12)

Chuẩn: 7 và 14 ngày trước/sau ngày đổi, báo cáo Sales Apple US (T1), đơn mới / lượt tải đầu, tiền lần thu đầu / lượt tải (T1), giá trị LTV / lượt tải (LTV bản 4 như SW1, gói tháng 0,48–0,52 triệu; T4); yearly_offer chưa có trong các cửa sổ 7 ngày (đơn US đầu tiên 01/08). p theo Poisson và theo độ dao động tuần trong đoạn (0,880 đơn/ngày, HP1).

| Lần đổi | 7 ngày trước → sau | Lượt tải đầu/ngày | Đơn mới | Đơn mới / lượt tải đầu | Tiền lần thu đầu / lượt tải (USD) | Giá trị LTV / lượt tải (VND) | p Poisson · p dao động tuần | Thay đổi cùng lúc |
|---|---|---:|---:|---:|---:|---:|---|---|
| 12/05 ẩn | 05–11/05 → 12–18/05 | 130,6 → 130,9 | 35 → 15 | 3,83% → 1,64% | 0,448 → 0,258 | 22.396–28.140 → 9.127–11.474 | 0,005 · 0,02 | gói tháng +30% (bán từ 13/05), bản 2.0.4 (15/05) |
| 22/06 bật | 15–21/06 → 22–28/06 | 211,9 → 217,7 | 24 → 39 | 1,62% → 2,56% | 0,275 → 0,451 | 9.454–12.259 → 16.214–21.798 | 0,08 · 0,09 | giá tuần 4,99 → 6,99 (cùng ngày, ngược chiều); 2.1.0 (17/06) nằm ở cửa sổ trước |
| 24/07 ẩn | 17–23/07 → 24–30/07 | 178,0 → 171,0 | 36 → 14 | 2,89% → 1,17% | 0,421 → 0,217 | 17.689–23.002 → 7.076–9.415 | 0,003 · 0,01 | không có mốc giá; 2.1.3 ngày 30/07 |
| 14 ngày, cùng ba lần | | | 57 → 49 · 36 → 70 · 62 → 34 (bỏ offer) | 3,72→2,23 · 1,22→2,51 · 2,63→1,55% | | | 0,010 · < 0,001 · 0,014 | |

| Đoạn US iOS (T1) | Gộp yearly_offer | Bỏ yearly_offer |
|---|---|---|
| 22/06–23/07 (bật) | 2,51% · 0,419 USD · 15.727–20.977 VND / lượt tải | như cột trái |
| 24/07–06/09 (ẩn) | 2,58% · 0,443 · 14.541–19.885 | 2,03% · 0,336 · 11.740–15.108 |
| 07–24/09 (ẩn, yearly_offer thay gói năm) | 3,04% · 0,508 · 15.415–23.586 | 0,94% · 0,096 · 4.701–5.310 |

- **Đọc:** ở US, cả 3 lần đổi đi cùng chiều trên cửa sổ 7 và 14 ngày; hai lần 22/06 và 24/07 không có thay đổi nào cùng lúc đẩy theo chiều đó. Ngoài US (chỉ đếm): 0,88→0,45% (p 0,13), 0,65→1,20% (p 0,08), 1,00→1,00% (24/07), tức 2/3 cùng chiều, yếu (WK12). Trên cả đoạn 24/07–06/09 mức rơi nằm giữa −19% (bỏ offer, cận dưới vì offer thay một phần gói năm) và +3% (gộp offer, cận trên vì offer đến sau ngày ẩn). Kết luận: câu "ẩn gói tuần không làm giảm chuyển đổi" bị rút; chiều có bằng chứng (T1 đếm), độ lớn dài hạn chưa quyết được (T4). Không có nhật ký cấu hình nên chưa loại được thay đổi paywall khác cùng ngày 24/07; sau 24/07, đơn gói tháng + gói năm trong 7 ngày cũng giảm (22 → 14).
- **Giá trị có thể mất khi giữ ẩn (T4):** 0,16–0,18 triệu/ngày (so với đoạn ẩn gộp offer) đến 0,60–0,88 (bỏ offer); hồi quy biến gói tuần +0,56 ± 0,19 đến +1,19 ± 0,30 triệu/ngày (WK4).
- **Bước rẻ nhất để quyết (R3 chủ D3):** xen kẽ 2 tuần bật / 2 tuần ẩn, bật 05–18/10, ẩn 19/10–01/11, bật 02–15/11, ẩn 16–29/11; loại 27–29/11 (Black Friday) khỏi phép đọc. Chỉ số chính: giá trị đơn mới / lượt tải đầu US iOS (LTV bản 4 đầu thấp); nền 07–20/09 14.809 VND; MDE 4+4 tuần 6.196 VND (≈42% nền; 1,07 điểm đơn mới / lượt tải) (SW1). Luật: bật lại khi cận dưới 80% của (bật − ẩn) > 0; sai dương 10% nếu hiệu ứng thật bằng 0; mức rơi 7 ngày quan sát ở 24/07 (10,6–13,6 nghìn VND / lượt tải) lớn hơn MDE. Phụ: đơn mới / lượt tải đầu iOS ngoài US theo khối. Nếu Leader giữ ẩn thì không có nhóm so sánh; ngưỡng theo lịch sử (≥ 15.727 VND / lượt tải, đoạn bật) đã đạt nhờ yearly_offer, nên không phép đọc nào bác được quyết định đó.
- **yearly_offer từ 07/09 (SEP1, SEP2; T1):** trên 1.000 lượt tải đầu, gói tháng 12,3 → 8,7, gói năm + offer 13,5 → 21,7, tổng 25,8 → 30,4: khách dịch từ gói tháng giải thích nhiều nhất 44% phần tăng gói năm, ít nhất 56% (+18% tổng) là đơn thêm. Tổng trên mọi thiết bị p ≈ 0,24, vì tỉ trọng iPhone trong lượt tải tăng 12,0% → 33,5% (Meta 8/9, TikTok 16/9); riêng iPad 2,82% → 4,03%, tỉ số 1,43 [1,08; 1,89]. Chưa tách được yearly_offer với sóng organic cùng kỳ (T4).

### 3.4 Comp ASA: tắt cho tới khi đo được (CP1–CP4)

Comp là 100% chi ASA US tháng 09 (Brand không hiển thị từ 09/07). Hoà vốn: 0,918 triệu/ngày gồm Thuế / LTV 0,62–0,84 triệu = 1,10–1,48 đơn/ngày = 6,5–8,7% trên 16,9 lượt cài/ngày, gấp 2,5–4,3 lần trung bình 2,05–2,60%. Hồi quy tuần cho Comp −0,2% ± 5,0% mỗi lượt cài, nên xác suất Comp ≥ hoà vốn ≈4–9% (T4, tiên nghiệm yếu). 73,5% lượt cài Comp đến từ hai từ khoá BROAD, ý định tìm đích danh app khác chưa loại được (FB-169).

| Phương án | Chi phí ròng ở tiên nghiệm (Comp = trung bình) | Được gì | Đúng khi |
|---|---|---|---|
| A. Giữ tắt tới 27/12, quyết lại 04/01/2027 khi AdServices đã chạy (khuyến nghị, độ tin trung bình) | 0 (hiện trạng) | tránh 0,55–0,70 triệu/ngày | xác suất Comp ≥ hoà vốn < ≈10–13% |
| B. Bật khi AdServices đã gán được, đo 19/10–15/11, đọc đơn tới 22/11, quyết 23/11 | 15,3–19,6 triệu (28 ngày) | tỉ lệ Comp thật; dừng nhầm 18% ở đúng hoà vốn | xác suất > ≈10–13% (giá trị 12 tháng nếu Comp gấp 1,5 lần hoà vốn ≈154 triệu) |
| C. Chạy từ 28/09 rồi đo như bản 4 | 26,9–34,3 triệu (49 ngày, 21 ngày đầu không đo) | như B | bị B trội |
| D. Chỉ giữ nhóm tên nhỏ khớp chính xác (R7 #5) | ≈0,06 triệu/ngày | hoà vốn 4,8–6,5% | 1,6 lượt cài/ngày, không đọc được trong 90 ngày; chủ quyết từ khoá là R7 |

Luật khai trước cho lần đo (dùng ở B hoặc 01/2027), tự chỉnh theo CPI thực tế: 28 ngày; chỉ tính đơn mới gán được qua AdServices trong 7 ngày sau lượt cài; dừng khi cận trên 80% một phía của số đơn < chi gồm Thuế / 0,62 triệu (ở 0,918 triệu/ngày: ≤ 35 đơn trong khi cần 41,5). Xác suất dừng: 100% nếu Comp ở mức trung bình, 18% ở đúng hoà vốn, ≈0% ở 1,5 lần hoà vốn (CP3). Điều kiện đọc: lượt cài gán được / lượt cài ASA báo ≥ 70%; giá và ưu đãi US iOS không đổi ngoài công tắc gói tuần đã khai.

### 3.5 Android và UAC ID (AN1–AN3, ID1–ID2)

| GA4 23/08–24/09, người xem paywall | Android điện thoại | iPhone | Android tablet | iPad |
|---|---:|---:|---:|---:|
| US: bấm → trả | 1/60 (1,7%) | 15/117 (12,8%) | 3/36 (8,3%) | 140/524 (26,7%) |
| US: xem → trả | 1/426 (0,23%) | 15/1.035 (1,45%) | 3/202 (1,49%) | 144/4.403 (3,27%) |
| Nước còn lại (ngoài US, GB, CA, AU): xem → trả | 8/3.466 (0,23%) | 3/872 (0,34%) | 19/3.105 (0,61%) | 94/8.532 (1,10%) |
| Mọi nước: bấm → trả · người bấm / người xem | 9/872 (1,0%) · 21,5% | 18/223 (8,1%) · 11,1% | 25/634 (3,9%) · 18,4% | 270/1.563 (17,3%) · 11,2% |

- **Đọc (T2):** chênh bấm → trả giữ nguyên trong cùng loại thiết bị (US điện thoại p = 0,013; tablet p = 0,016), nên không phải do cơ cấu iPad. Chênh xem → trả nhỏ hơn và ở điện thoại ngoài US gần như bằng nhau. Android có nhiều người bấm hơn, bấm lặp dưới 1 giây 33–52% ở ID/MM/PH/ES (iOS 0–8%), trung vị bấm → trả 2,96 phút (iOS 0,40). Trên store, US Android 18/1.642 = 1,10% (06–08) không thấp hơn iPhone US 14/2.031 = 0,69% (AN3, T1). Khả năng lỗi luồng toàn cầu thấp; lỗi cục bộ theo máy, vùng hoặc phiên bản chưa loại được, và số review không dùng làm căn cứ (file review kết thúc 16/09, trước cohort UAC ID).
- **Trần tác động (AN2, T4):** nếu Android đạt xem → trả của iOS cùng loại thiết bị và nhóm nước: ≈26,8 người trả/30 ngày ≈5,4 triệu/30 ngày (ARPPU lần thu đầu).
- **UAC ID:** 1 đơn mới Play / 1.745 lượt cài (17–24/09) so với trung bình ID Android 9/1.163 → chuyển đổi ≤ 0,41 lần trung bình (cận trên 95%); giá trị ≤ ≈700 VND/lượt cài so với CPI gồm Thuế ≈950. Mở lại chỉ khi #5 bác lỗi luồng, tối ưu theo sự kiện mua, luật: chi phí gồm Thuế / đơn mới Play 7 ngày ≤ 175.358 VND (ARPPU ID), đọc sau ≥ 10 đơn hoặc 3 triệu chi.

### 3.6 Cổng trước khi khởi chạy (GT1–GT3)

- **Luật:** trước ngày chạy, người mở khai và LuongTD duyệt: nước × thiết bị, trần CPI của kênh (3.2), mục tiêu tối ưu đo được lượt cài hoặc sự kiện mua, ngân sách thử ≤ 1,5 triệu VND/dòng (≈100 lượt cài ở trần) tới khi ≥ 30 lượt cài có CPI ≤ trần. Từ ngày thứ 2: cận dưới 95% (Poisson) của CPI cộng dồn > trần → dừng trong 24 giờ. Android: luật người trả như UAC ID. Không cấp ngân sách UA cho reach/non_install.
- **Phản chứng (T4, trần gộp d = 1, chưa tính trần ngân sách thử):** 05–09/2026 các dòng mới chi 218,6 triệu; luật ngày dừng được 150,9 triệu; trừ giá trị lượt cài bị mất còn 127,2 triệu ròng (≈26,5 triệu/tháng, 5,4–42,8 theo tháng). Riêng 09/2026: 45,0 triệu trên 66,6 triệu của các dòng mở trong tháng. Google US iOS 19/5 (CPI 12.091) không bị chặn.
- **Bài học TikTok US_AA_ios_anhdm_16/9:** khởi chạy ở 6,25 triệu/ngày không trần; CPI 138.112 = 9,7 lần trần gộp, 25–35 lần trần iPhone; luật ngày dừng ở 17/09, tránh 23,5 triệu; trần ngân sách thử giới hạn mức thiệt ở ≈1,5 triệu. Đây là lần thứ ba quảng cáo mạng xã hội mang về lượt tải iPhone (Meta 8/9, TikTok 16/9, Meta 22/9; LF-06).

### 3.7 Hành vi và paywall (T2)

- Onboarding CR1 thấp trên BI là lỗi dữ liệu BI (GA4 hoàn tất 94,5–98,0% ở 14/19 ngày đối chiếu được; OB1–OB2). GA4 đếm nhiều hơn store (23–31/08 iOS 77 so 63; PW11). Luồng onboarding cũ hỏi tuổi: under_13 312/2.050 (A17) — rủi ro đối tượng cho Product, không dùng làm persona.
- Paywall hiện trung vị 1,27 phút sau lần mở đầu, trước Free Mode cho 99,3% user mới. iOS cohort 23/08–17/09: 1,08% mua ở paywall đầu (một lần xem), 1,52% người vào Free Mode mua trong 7 ngày; hai cửa sổ khác nhau nên không cho biết lùi paywall giúp hay hại (PW8).
- App chưa cấp dùng thử cho user mới: 0 Free Trial mới 06/04–25/09; 142/142 lượt bắt đầu ưu đãi năm đầu là trả trước (110 trong 01–25/09); intro_eligible = 'false' trên 100% sự kiện có tham số này (≈85% sự kiện paywall; AB7). Ứng viên dùng thử và lùi paywall thuộc R3 (D3); R1 chuyển cho R3 hai điều: bật dùng thử trên SKU năm có thể đổi paywall của nhóm đang mua ưu đãi năm đầu; không chạy ứng viên nào trong 05/10–29/11 nếu #2 chạy.

### 3.8 Bản ghi đã triển khai (T1) và quan sát (T2)

| Action | Triển khai | Nguồn bản ghi | Kết quả đo được |
|---|---|---|---|
| Gói tháng tăng ở 6 nước trong file (US 9,99 → 12,99) | 12/05/2026 (bán từ 13/05) | Price History | trùng lần ẩn gói tuần 12/05 |
| Bản 2.0.4 "Polished the upgrade flow" | 15/05/2026 | Version History | trong cửa sổ 7 ngày sau 12/05 |
| Bản 2.1.0 (Home, Blank Canvas, Color Notes) | 17/06/2026 | Version History | trong cửa sổ 7 ngày trước 22/06 |
| Gói tuần US 4,99 → 6,99 (file ghi 7 nước) | 22/06/2026 | Price History | cùng ngày gói tuần hiện lại |
| Gói năm VN 299.000 → 390.000 | 04/08/2026 (1 đơn 19/08) | Price History + ASC | từ 21/08 đơn gói năm VN iOS là yearly_offer 209.000 |

**Quan sát từ số liệu, không phải hành động (T2):** gói năm US bán ở 39,99 từ ≈03/02 (file ghi 16/02); các bản 2.1.1–2.1.5 ra 26/06, 15/07, 30/07, 11/08, 03/09; gói tuần không bán cho user mới 12/05–21/06 và từ 24/07 ở mọi nước (hiện lại lệch ngày 22–27/06, FR 21/07); giá gói năm ngoài US hạ 04–09/08 (GB 54,99 → 29,99 GBP; DE 49,99 → 34,99 EUR; CA 59,99 → 55,99 CAD; AU 99,99 → 56,99 AUD), lịch sử giá không ghi; yearly_offer có đơn đầu 25/07 (Android), 31/07 (iOS, PH), 01/08 (US); từ ≈07/09 thay gói năm trên paywall US; phí iOS 85% → 70% từ 25–26/04; Meta US iOS có chi mọi tháng từ 01/01/2026; TikTok US iOS lần đầu và Google US iOS chạy lại 19/05; ASA Brand và High Diff impression cuối 09/07; Comp 0 chi từ 26/09; Google US iOS 17/8 không có chi sau 24/09.

### 3.9 Phương án cho từng quyết định

| Quyết định | Phương án | Ưu | Nhược | Kết luận |
|---|---|---|---|---|
| Dòng chi đang chạy trên trần | Dừng cả 5 / hạ ngân sách về trần theo thiết bị / giữ Meta CA thêm | Tránh ≈1,0 triệu/ngày / giữ phân phối / — | — / hạ ngân sách không kéo CPI về trần, cận dưới mọi dòng đã trên trần / cận dưới Meta CA 18.761 > 12.925 và 12.101 | Dừng cả 5 |
| Chiến dịch mới | Cổng + luật ngày + trần ngân sách thử / chỉ luật ngày / như hiện nay | Chặn trước khi chi / đơn giản / không tốn công | Thêm một bước duyệt / vẫn để lọt ngày đầu cỡ 6 triệu / 05–09 để lọt 127 triệu ròng | Cổng đủ ba phần |
| Thiết bị (dùng lệch iPad) | Trần theo kênh × thiết bị / thử một dòng Meta hoặc ASA chỉ iPad qua cổng, trần 15.751 / giữ trần gộp | Khớp giá trị thật của lượt cài / nhắm đúng nhóm trả 2,86% / đơn giản | Cần khai cơ cấu thiết bị mỗi kênh / chưa có bằng chứng lượt cài iPad trả phí chuyển đổi như iPad tự nhiên (U-26) / trần iPhone bị thổi 3–4 lần | Trần theo kênh; thử iPad chỉ qua cổng |
| Gói tuần (R3 chủ quyết) | Xen kẽ 2 tuần 05/10–29/11 / giữ ẩn / bật lại hẳn | Quyết được độ lớn ≥ 42% nền / không đổi cấu hình / lấy lại chiều đã thấy | Chạm Other iOS, Android; 4 tuần ở trạng thái kém hơn / không bác được / không đo được, hướng giá trị với yearly_offer chưa rõ | R1 đề nghị xen kẽ |
| Android và UAC ID | #5 rồi mới mở UAC / sửa luồng ngay / dừng hẳn UAC ID | ≈1 ngày công, quyết được / nhanh / đơn giản | Chậm 2 tuần / chưa biết lỗi ở đâu / mất ID nếu lỗi là luồng | #5; hoàn tiền chỉ sau #5 |

### 3.10 Next Steps — khai trước, bác bỏ được

| Priority | Action | Metric (mẫu số) | Baseline | Ngưỡng khai trước | Sai số / MDE | Owner / Timeline |
|:---:|---|---|---|---|---|---|
| P1 | #1 Cổng khởi chạy | Chi sau ngày luật dừng bật / tổng chi dòng mới | 05–09/2026: 150,9 / 218,6 triệu | 0 | Bác bỏ khi ≥ 2 dòng/tháng bị chặn ở CPI ≤ 1,2 × trần → tính lại trần kênh đó | TrungDT, DuongPA / từ 01/10 |
| P1 | #3 Dừng 5 dòng | Chi/ngày 4 ô Meta 22/9 + UAC ID | 1,15 triệu/ngày (23–27/09) | 0 từ 30/09 | — | TrungDT / 30/09 |
| P2 | #2 Gói tuần xen kẽ | Giá trị đơn mới / lượt tải đầu US iOS (LTV bản 4 đầu thấp, như SW1) theo khối 2 tuần | 14.809 VND (07–20/09, ẩn) | Bật lại khi cận dưới 80% của (bật − ẩn) > 0 | Sai dương 10%; MDE 6.196 VND (4+4 tuần) | DucND (R3) / 05/10–29/11, quyết 30/11 |
| P2 | #4 Comp | Chi Comp; lượt cài ASA gán được qua AdServices | 0 chi từ 26/09; 0 gán được | Chi 0 tới 27/12; ≥ 1 lượt gán/ngày trong 7 ngày đầu của bản mới | Luật đo 3.4: dừng nhầm 18% ở hoà vốn | TrungDT + DucND / gửi duyệt ≤ 10/10, quyết lại 04/01/2027 |
| P2 | #5 Luồng thanh toán Android | Người mở bảng thanh toán / người bấm; lỗi / người bấm | bấm → trả 1,0% (điện thoại), 3,9% (tablet) | ≥ 90% và lỗi ≤ 5% → bác lỗi luồng; < 70% hoặc lỗi ≥ 20% → sửa | cần ≥ 100 người bấm Android (≈3 ngày khi UAC ID đã dừng) | DucND / gắn 06/10, đọc 20/10 |
| P2 | UAC ID mở lại (sau #5) | Chi phí gồm Thuế / đơn mới Play 7 ngày | 1 đơn / 2,24 triệu | ≤ 175.358 VND | đọc sau ≥ 10 đơn hoặc 3 triệu chi | TrungDT / sau 20/10 |

## 4. Note

### Phương pháp phân tích (đã thực hiện)
- BM kiểm công thức cột, cộng rồi mới chia; `IAP` đối chiếu báo cáo Sales Apple và thu nhập Google Play. Dòng chi 09/2026 từ file quảng cáo gộp tới 27/09; TikTok coi là iPhone theo file nền tảng, Meta trống nền tảng coi là iOS. CPI: khoảng Poisson 95% chính xác, bỏ ngày khởi chạy; trần = tiền nhận về iOS 06–08 theo thiết bị / lượt tải đầu cùng thiết bị / 1,09.
- Gói tuần: một chuẩn cửa sổ 7/14 ngày cho cả ba lần đổi, p Poisson có điều kiện theo lượt tải và p theo dao động tuần. LTV = lần thu đầu ở 70% × số lần thu trên lứa Apple, đuôi theo giữ chân cuối quan sát (tuần 0,80–0,90; tháng 0,60–0,70). Truy vấn GA4 một lần 29/09 sau dry-run 2,02 GiB. Tự kiểm 7 nguyên tắc: Phụ lục D.

### Caveats
- Lỗi dữ liệu đã biết: Android User tổng = 0 tới 26/12/2025 và 15–20/09/2026; 27/06/2026 US iOS User tổng trống (bỏ khỏi mẫu số); 20/09/2026 trống ở mọi thị trường; salesPkgMix dừng 31/08; báo cáo Sales Apple vendor ARTASY chỉ có từ 05/04/2026.
- Không có nhật ký cấu hình paywall: ngày bật/tắt gói tuần, mốc yearly_offer và đợt hạ giá gói năm ngoài US là quan sát từ dữ liệu bán (T2); lịch sử giá lệch giá thực trả ở 6/7 nước nên dùng giá thực trả (C2). Giá trị người mua theo nhóm ASA chưa đo được (chưa gắn AdServices, không có MMP); lượt cài Meta/TikTok là số nền tảng tự báo.
- LTV gói tuần 6,99 chỉ 43 đơn; gia hạn năm 2 của gói năm chưa quan sát (U-17); trần iPhone GB/CA/AU dựa trên 3 đơn nên dùng dải. Phép tính cổng chạy bằng tệp gộp trong thư mục tạm của phiên, chưa có trong scripts/ (#6). Nguyên nhân mức 70% ngoài phạm vi theo quyết định Leader MKT ngày 26/09.

Tác động tới báo cáo khác: R3 #1 ("giữ nguyên cấu hình US tới 26/12") dựa trên câu R1 bản 4 đã rút; R7 #5 (tách từ khoá Comp trước 19/10) không còn hạn vì Comp giữ tắt; R5 các góc Meta US iOS phải qua cổng khởi chạy và trần Meta 7,3–9,1 nghìn. Phản hồi phản biện: Phụ lục D.

## Phụ lục A — Sổ bằng chứng

Tiền tố: M (bản đồ tiền), RC (ghi nhận doanh thu), F (tỉ lệ nhận về), US (chi US iOS), LT (LTV), WK (gói tuần), SW (xen kẽ), SEP (09/2026), DEV (thiết bị), LN (dòng chi), GT (cổng khởi chạy), LV (dòng đang chạy), CP (Comp), ID (UAC ID), AN, AP (Android), PW, AB, OB, A (hành vi), VN, DE, MK, K, BE, PR, S, HP.

| id | Claim | Value | File + lọc | Tier |
|---|---|---|---|---|
| M1, M4 | Re 12 tháng, Bảng 1 | 845.223.483 = IAP 836.418.558 + Admob 8.804.925 | BM `--all-markets --all-platforms --period 2025-09:2026-08` | T2 |
| M5 | Chi chung, Me/Re | Booking 52.442.580; Branding 1.904.000; Lương NS 161.939.080; 0,754 / 0,819 / 1,010; quảng cáo BM 589.110.777 | BM + Overhead | T2 |
| C1 | Cơ cấu gói 01–08 | Bảng C1; gói năm +81,0 / +85,0 triệu | SKU = BM | T2 |
| RC1 | IAP ghi nhận đều/ngày | toàn app 2,23–2,37 → 2,85–2,94 triệu; US iOS 1,33–1,43 → 1,70–1,79 | SKU + BM 2025 | T4 |
| RC2 | Gói năm US đã thu chưa ghi nhận | 179.380.052 (thu 242.705.272, ghi nhận 63.325.220) | SKU | T2 |
| RC3 | Lãi lỗ US | Bảng 3; US iOS 06–08 IAP 238.113.599, ME tổng 263.391.068, tiền mặt −25.277.469, ghi nhận −106,5 đến −98,8 triệu | SKU + BM | T2 / T4 |
| RC5 | Theo lứa US iOS 06–08 | 336 × 620.684–836.140 = 208,6–280,9 triệu − 263,4 triệu | SKU + LT6 + BM | T4 |
| F1 | BM `IAP` = tiền nhận về | US iOS 05–08 lệch +0,22 / −0,04 / +0,03 / +0,04%; Play US cao hơn BM 0,84 / 0,70 / 1,16% (06–08) | BM + ASCS + PLAYE + FX | T1 |
| F3, F10 | Mốc phí; phần mất do phí | 0,850 tới 24/04, 0,701 từ 26/04; US iOS 68.574.156 VND (25/04–31/08); 37–49% mức xấu đi Me/Re US | ASCS + BM | T1 / T2 |
| US1 | Chi US iOS/ngày theo kênh | 03–05 1,624 (ASA 1,100); 06–08 2,674 (ASA 1,869; Google 0,404; Meta 0,284; TikTok 0,117); High Diff + Discovery + cate 42,8 triệu = 0,465/ngày, cuối 09/07; 10/07–31/08 2,126; 08 1,976 | PAID, US, trừ Google Android | T2 |
| LT4 | Lứa Apple US | tuần 6,99: 43 đơn, 3,86 lần thu; tuần 4,99: 50 đơn, 5,92; tháng 9,99: 63 đơn, 2,17; 12,99: 69 đơn, 2,00 | ASCE | T1 |
| LT5 | Đuôi gói tháng | 12,99: 10/69 còn gia hạn trong 30 ngày cuối; 9,99: 8/63; giữ chân kỳ sau 0,56–0,68 → 2,2–2,5 lần thu → 0,52–0,60 triệu | ASCE Monthly, Renew + Renewal from Billing Retry theo Original Start Date | T1 / T4 |
| LT6 | LTV mỗi đơn mới US iOS, cơ cấu 06–08 | 0,62–0,84 triệu (125 tháng, 44 tuần, 147 năm, 20 offer) | SKU + C7 | T4 |
| WK3 | Hồi quy tuần/ngày | tuần n=26: `User tổng` 0,31% ± 0,47%, biến gói tuần +7,00 ± 2,82 đơn/tuần; ngày n=183: +0,92 ± 0,30 đến +1,72 ± 0,35 đơn/ngày | SKU + BM + PAID | T4 |
| WK3b | Hệ số user, sửa ngày 27/06 | tuần 0,16% ± 0,41% (Newey-West 3: ± 0,29%); ngày 1,47% ± 0,45%; trung bình 2,40% | SKU + BM | T4 |
| WK4 | Giá trị đơn mới theo đoạn | hồi quy giá trị +0,56 ± 0,19 đến +1,19 ± 0,30 triệu/ngày; Bảng C3 | SKU + C7 | T4 |
| WK6 | Đơn mới / lượt tải đầu theo đoạn | 4,02% / 1,61% / 2,51% / 2,58% / 3,04% | ASCS US | T1 |
| WK7, WK9 | Ngày bật/tắt | gia hạn gói tuần giảm dần 44 → 24/tuần, 33 → 24; phép thử giả −2,80 ± 2,30 đơn/tuần; công tắc ở mọi nước, hiện lại 22–27/06 (FR 21/07) | SKU + ASCS | T2 |
| WK10 | Cửa sổ 7/14 ngày US | bảng 3.3 | ASCS US, IAY New / 1F; Developer Proceeds | T1 / T4 |
| WK11 | Đoạn gộp / bỏ offer | bảng 3.3; giá trị / lượt tải đoạn bật 15.727–20.977, ẩn 14.541–19.885 (bỏ offer 11.740–15.108) | ASCS + C7 | T1 / T4 |
| WK12 | Ngoài US, 7 ngày | 12/05 0,88→0,45% (p 0,13); 22/06 0,65→1,20% (p 0,08); 24/07 1,00→1,00% | ASCS trừ US | T1 |
| SW1, HP1 | Xen kẽ; dao động tuần | độ lệch chuẩn tuần trong đoạn 0,880 đơn/ngày, 0,54 điểm, 3.129 VND; 4+4 tuần MDE 1,07 điểm / 6.196 VND (nền 14.809) | ASCS + C7 | T4 |
| SEP1 | 09/2026 US iOS | trên 1.000 lượt tải: tháng 12,3 → 8,7; năm + offer 13,5 → 21,7; tổng 25,8 → 30,4 (p ≈ 0,24); dịch từ gói tháng ≤ 44% | ASCS US ≤ 24/09 | T1 |
| SEP2 | iPad riêng | 149/5.280 (2,82%) → 74/1.835 (4,03%), tỉ số 1,43 [1,08; 1,89]; tỉ trọng iPhone 12,0% → 33,5% | ASCS US theo Device | T1 |
| DEV1 | Thiết bị US | iPad 84,6% lượt tải đầu, 94,7% đăng ký mới (05/04–24/09) | ASCS | T1 |
| DEV2 | Trần theo thiết bị 06–08 | US iPad 17.169 / iPhone 4.349 VND/1F → 15.751 / 3.990; GB/CA/AU 15.470 / 3.471 → 14.193 / 3.184 | ASCS IAY × FX ngày ÷ 1F theo Device | T1 |
| DEV3 | iPad vs iPhone theo đoạn US | 4,37/1,36 · 1,85/0,34 · 2,69/1,22 · 2,82/0,83 · 4,03/1,08%; 05/04–24/09 630/22.047 vs 35/4.014 | ASCS | T1 |
| DEV4 | Phần lượt tải tăng thêm đợt 22/09 | GB/CA/AU 22–26/09 so 08–21/09: iPhone +15,7/ngày, iPad +6,2 (72%); thêm SG 65% | ASCS 1F theo Device | T1 đếm / T4 gán kênh |
| LN1 | Mọi dòng chi 01–27/09 | Bảng 4; tổng 95.812.157 VND; Google 17/8 cả đời 17/08–24/09 10.102.639 / 609 = 16.589 [15.322] | PAID | T2 |
| LN2 | Trạng thái | Meta US/UK/CA/SG ACTIVE 28/09 (400.000 / 200.000 ×3); TikTok 22/9 tắt 25/09 (AU), 28/09; Comp 0 chi 26–27/09; Google 17/8 không có dòng sau 24/09 | LF-03 + ASAG + PAID | T1 / T2 |
| GT1 | Lịch sử mở chiến dịch | 29 chiến dịch mở 04/05–22/09, trung vị sống 6 ngày; 14 dòng sống ≥ 7 ngày có trung vị 15; 6 non_install 16.109.803 VND, 0 lượt cài | PAID | T2 |
| GT2 | Phản chứng 09/2026 | 16 dòng chi 93,57 triệu; luật ngày dừng được 69,51 triệu (75,8 gồm Thuế); giá trị lượt cài mất 16,2 → ròng 59,5 triệu; dòng mở trong tháng 45,0 / 66,6 | PAID, trần gộp | T4 |
| GT3 | Phản chứng 05–09/2026 | dòng mới chi 218,6 triệu; dừng được 150,9; ròng 127,2 (theo tháng 32,3 / 38,8 / 5,4 / 8,0 / 42,8) | PAID | T4 |
| LV1 | Dòng đang chạy 23–27/09 | 1.151.199 VND/ngày chưa Thuế (Meta 4 ô 0,95; UAC ID 0,20); Meta 33,6 lượt cài/ngày | PAID | T2 |
| CP1 | Kinh tế Comp | 32,37 USD/ngày × tỉ giá × 1,09 = 0,918 triệu; 16,92 lượt cài/ngày; hoà vốn 1,10–1,48 đơn/ngày = 6,5–8,7%; hồi quy −0,2% ± 5,0% | ASAG + LT6 | T4 |
| CP2 | Comp 09/2026 | 21.047.289 VND / 423 = 49.757 [45.234]; BROAD 73,5% lượt cài | PAID + asa_api_keywords | T1 / T2 |
| CP3 | Luật đo Comp | 28 ngày, cần 41,5 đơn (LTV 0,62); dừng khi ≤ 35; xác suất dừng 100% (trung bình), 17,8% (hoà vốn), 0,1% (1,5 lần) | Poisson | T4 |
| CP4 | Chi phí thông tin | lỗ ròng ở tiên nghiệm 0,548–0,701 triệu/ngày; B 28 ngày 15,3–19,6; C 49 ngày 26,9–34,3; xác suất Comp ≥ hoà vốn 4–9%; điểm hoà B ≈10–13% | CP1 + WK3 | T4 |
| ID1 | UAC ID | 17–27/09 2.239.444 VND / 2.561 lượt cài; GA4 cohort 1.842 user, 413 bấm, 0 trả | PAID + GA4C | T2 |
| ID2 | UAC ID trên Play | 1 đơn mới / 1.745 lượt cài (17–24/09); ID Android 06–08 9/1.163, 1.978.443 VND → 1.701 VND/lượt cài | PLAYS + PLAYE + PLAY | T1 |
| AN1 | Paywall theo thiết bị (GA4) | bảng 3.5 | GA4 BQ q_device_pay.sql, 23/08–24/09 | T2 |
| AN2 | Trần tác động Android | 29,5 người trả / 33 ngày → 26,8/30 ngày × ARPPU 242.911 (US), 185.635 (còn lại) ≈5,4 triệu/30 ngày | AN1 + BM | T4 |
| AN3 | Store, điện thoại | US Android 18 đơn mới / 1.642 lượt cài (06–08); US iPhone 14 / 2.031 | PLAYS + PLAY + ASCS | T1 |
| AP6–AP7 | Bấm lặp; bấm → trả | < 1 giây 33–52% (ID/MM/PH/ES) vs iOS 0–8%; 2,96 vs 0,40 phút | GA4C | T2 |
| AP20 | US Android vs iOS | 65/3.556 (1,83%) vs 833/30.299 (2,75%), p ≈ 0,001; thay đổi 01–04 → 05–08 p ≈ 0,25 | BM + SKU | T2 |
| PW8, PW11 | Paywall đầu; GA4 vs store | iOS 97/9.004, 114/7.501; 23–31/08 GA4 77 vs 63 | GA4C + SKU | T2 |
| AB7 | Dùng thử (Apple) | 06/04–25/09: 0 Free Trial mới; 142 ưu đãi năm đầu trả trước (110 trong 01–25/09) | ASCE | T1 |
| OB1–OB2, A17 | Onboarding; tuổi | 14 ngày 94,51–97,98%; under_13 312/2.050 | GA4 + PP; GA4P | T2 |
| VN1, DE1 | VN; DE | xem mục 1; yearly_offer VN 209.000 từ 21/08 | BM + ASCS | T2 / T1 |
| MK1, K3, BE3 | Tách nước; PH/ID/MX | Bảng C10; PH iOS ≈7,07 triệu (2.758/1F), MX ≈6,21 (5.103), ID ≈1,83 (1.690) theo tỉ giá Play; trần PH 6.234; Meta PH 864.788 / 110 = 7.862 [6.523–9.566] | ASCS + PLAYE + FX + PAID | T1 / T2 / T4 |
| PR1 | Giá thực trả | Bảng C2 | ASCS + PRICE | T1 |
| S4–S5, S10 | ASA gộp; Comp theo ngày | CPI 0,940 → 1,819 → 1,913 USD; cơ cấu +0,953, trong nhóm −0,074; CPI Comp theo ngày 06–08: thấp nhất 1,35, p5 1,56, p50 2,28 | ASAG | T1 |

## Phụ lục B — Ký hiệu, lệnh tính lại, số đã bỏ

**Ký hiệu:** BM = products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_*.csv · SKU = …/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv · ASCS / ASCE = …/ASC Sales/{sales, subscription_event}/ · PLAYE / PLAYS = …/Play Sales/PlayGCS_{Earnings,Sales}_*.csv · PLAY = products/AA/Raw Data/UA/ASO/Play Console/GCS/PlayGCS_Installs_byCountry_Daily_2026-0[6-8].csv · PRICE = …/Price History/*.csv · PAID = products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv (tới 27/09) · ASAG = …/Cleaned/asa_adgroup_daily_usd_AA_2025-06-01_2026-09-27.csv · GA4C = products/AA/Raw Data/GA4/_cache/slim_*.csv.gz · GA4P = …/GA4/profile/ga4_profile_AA_20260514_20260917.csv · FX = Raw Data/FX/*_daily.csv · SCR = C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad · R1V5 = &lt;SCR&gt;/conv/R1_v5

**Lệnh tính lại (PYTHONIOENCODING=utf-8):**
- Mọi số mới của bản 5 (WK10–WK12, DEV2–DEV4, SEP2, LN1, GT1–GT3, LT5–LT6, US1, CP3, LV1, AN1–AN2): `cd <R1V5> && python r1_gates.py` (gộp a1_switch, a2_device, a12_inc, a3_lines, a4_gate, a5_mtail, a6_blend, a7_usspend, a9_rules, a10_gatehist, a11_android). WK3b: `cd <SCR>/v4 && python ../conv/R1_v5/a8_reg.py`. AN1 truy vấn lại: `python scripts/ga4_bq_query.py --product AA --max-gb 30 --format csv --max-rows 200 --sql "$(cat <R1V5>/q_device_pay.sql)"` (dry-run trước).
- M1, M4: `python scripts/extract_bm_period.py --product AA --all-markets --all-platforms --period 2025-09:2026-08 --format csv --out <SCR>/bm_12m.csv`. RC1–RC4, C1: `cd <SCR>/v3` a6_recog, a13_profit, a1_sku. WK3, WK4, WK6–WK9, LT4, SW1, HP1, SEP1, DEV1, AB7, PR1, AP20, VN1, DE1, MK1: `cd <SCR>/v4` b2_reg, c7_val, b1_trans, c9_1f, evil_rc1, b5_coh, c6_cohort, d3_switch, b13_mde, c8_sep, d1_check, c1_trial, c11_intro, d2_price, d4_ps, b10_vn, b11_de, c3_split, c4_play, c5_mkt.
- Các tệp trên nằm trong thư mục tạm của phiên, chưa chạy được sau `git pull`; #6 đưa phép tính cổng vào scripts/.

**Số đã bỏ hoặc sửa ở bản 5:**
- "Ẩn gói tuần 24/07 không làm giảm chuyển đổi (2,51% → 2,58%)" và nhãn T1 ở Chốt → rút; chiều cùng hướng 3/3 trên cửa sổ 7/14 ngày, dài hạn −19% đến +3%, chưa quyết được. "Giữ ẩn" khỏi kế hoạch R1; phương án xen kẽ trở lại, chủ quyết R3.
- Trần CPI gộp làm ngưỡng dừng duy nhất → thêm trần theo thiết bị và theo kênh; "d ở từng nước chưa đo được" và "so sánh iPad 103/2.494 với 12/577 không còn ý nghĩa" → bỏ, thay bằng số Apple (DEV2–DEV3).
- Quy tắc dừng chỉ cho đợt 22/09 và 17/09 → mọi dòng chi 09/2026 (Bảng 4). "Meta CA chạy thêm 3–5 ngày" → dừng. "TikTok Android" cho 5 ô 22/9 → iPhone (LF-01); lý do "first_open Android không tăng" → bỏ. Giá trị lượt cài mất 307.050/ngày → theo trần thiết bị.
- #1 "≈205 triệu" → ≈8 triệu (trung vị sống) đến ≤ 90 triệu; bảng hành động xếp lại theo lợi ích kỳ vọng.
- Comp "đo qua AdServices 19/10–15/11, giữ chạy tới đó" → giữ tắt tới 27/12; hoà vốn 1,13–1,52 đơn/ngày, 6,7–9,0% → 1,10–1,48, 6,5–8,7% (đuôi gói tháng); ngưỡng tỉ lệ 6,7% → ngưỡng chi phí mỗi đơn; "P(stop) 99,8%" → luật mới ở CP3.
- UAC ID: ngưỡng 2,7% người trả / người bấm và CPI 915 → chi phí mỗi đơn Play ≤ 175.358 VND; CPI 874 (tới 27/09). Đề nghị hoàn tiền → chỉ khi #5 đã bác lỗi luồng.
- #4 (P3) "khả năng lỗi thấp (0/165 review)" → bỏ căn cứ review, lên P2; trần 2,6–15,8 triệu/30 ngày → ≈5,4 triệu theo thiết bị cùng loại.
- SEP1 "phần lớn là khách dịch từ gói tháng" → ≤ 44%, ≥ 56% là đơn thêm.
- Hệ số user chỉ 0,31% → 0,16%–1,47% (sửa 27/06). LTV gói tháng 0,48–0,52 → 0,52–0,60 triệu; mỗi đơn mới US iOS 0,60–0,81 → 0,62–0,84.
- Chốt bỏ cặp 1,08% / 1,52%; "US lỗ ở cả hai cách tính" → ba cách nhìn, theo lứa chưa rõ dấu.
- Dữ kiện sửa theo sổ chung: paywall_source "(not set) ≈79%" là lỗi bộ nhớ đệm, bỏ (DNU-01); "Meta US iOS bắt đầu chi 19/05" → chi mọi tháng từ 01/01 (DNU-37); Google iOS 74% → 74,2–75,1% TABLET; chi quảng cáo 12 tháng 505,7 triệu → BM 589,1 (DNU-47); dấu lệch Play/BM (DNU-48); 20/09 "Re 951" → trống (DNU-49); VN yearly_offer "từ 24/08" → 21/08, gói tháng 79.000 từ 23/05, "Play 55.000" là bảng giá (DNU-50); lịch sử giá lệch 6/7 nước, CA 41,99 và FR 29,99 là giá ưu đãi (DNU-51); trần PH 6.241 → 6.234, có ước T2 theo tỉ giá Play (DNU-52); lượt cài Android 06–08 theo file đủ tháng (DNU-22); "GB 5,78%, CA 15,70" → 5,79%, 15,71 và bỏ câu nguồn gốc đợt 22/09 (DNU-113); "cùng lúc 22/06 ở mọi nước" → lệch 22–27/06, FR 21/07 (DNU-35); p5 CPI Comp 1,35 → 1,56 (DNU-56); "≈94% organic giữ lại khi Brand ngừng" → bỏ khỏi R1 (DNU-42, R7 sở hữu).
- Bỏ khỏi R1 vì thuộc báo cáo khác: hành động #5 cũ (giá SKU dùng thử, ứng viên paywall) → R3; bảng tiếng nói user C6 → R4.

## Phụ lục C — Bảng hỗ trợ

### Bảng C1 — Cơ cấu gói 01–08/2026 (khớp BM từng đồng: IAP 813.169.952, 3.773 Số đơn)

| Thời hạn | IAP Revenue | Tỉ trọng | Order number | Renew Rev / IAP | Refund Rev | Number Refund |
|---|---:|---:|---:|---:|---:|---:|
| 1Y | 374.813.487 | 46,09% | 578 | 2,6% | −9.759.231 | 18 |
| 1M | 282.181.338 | 34,70% | 1.522 | 49,1% | −1.455.525 | 13 |
| 7D | 156.175.128 | 19,21% | 1.673 | 77,3% | −1.438.338 | 18 |
| **Tổng** | **813.169.952** | 100% | **3.773** | 33,1% | **−12.653.095** | **49** |

### Bảng C2 — Giá khách trả trên báo cáo Sales Apple (đăng ký mới 04–09/2026) và bảng giá Play (T1; PR1)

| Thị trường | Tuần iOS / Play | Tháng iOS / Play | Năm iOS · ưu đãi năm đầu / Play | Mốc thấy trên báo cáo Sales Apple |
|---|---|---|---|---|
| US (USD) | 6,99 (đơn mới cuối 23/07) / 4,99 | 12,99 / 12,99 | 39,99 · 27,99 / 39,99 | tuần 4,99 → 6,99 từ 22/06; tháng 9,99 → 12,99 từ 13/05 |
| GB (GBP) | 6,49 / 4,49 | 9,99 từ 20/08 (11,99 trong 15/05–02/08) / 9,99 | 29,99 từ 04/08 (54,99 trong 07/06–01/08) · 38,49 (13–17/09) → 15,99 từ 23/09 / 29,99 | — |
| CA (CAD) | 6,99 (04–05) / 6,99 | 17,99 / 17,99 | 55,99 từ 04/08 (59,99 trong 21/05–02/08) · 41,99 từ 27/08 → 28,99 ngày 26/09 / 55,99 | 1 đơn Affiliate 30% |
| AU (AUD) | 9,99 (1 đơn) / 6,99 | 18,99 / 18,99 | 56,99 từ 08/08 (99,99 ở 14/04, 27/05) · 28,99 từ 26/09 / 56,99 | — |
| DE (EUR) | 3,99 (1 đơn 19/04) / — | 10,99 (09; 11,99 trong 05–08) / 10,99 | 34,99 từ 09/08 (49,99 trong 11/05–03/08) · 34,99 (1 đơn) / 34,99 | — |
| FR (EUR) | 6,99 / 4,99 | 10,99 (09; 11,99 trong 05–07) / 10,99 | 34,99 (1 đơn 20/08); 29,99 ngày 15/09 là Affiliate / 34,99 | — |
| VN (VND) | 39.000 / 29.000 | 59.000 → 79.000 (23/05) → 130.000 (28/08) → 55.000 (≈24–25/09) / bảng giá 55.000, chưa có đơn ở mức này | 299.000 (tới 03/08), 1 đơn 390.000 (19/08) · 209.000 từ 21/08 / 390.000 | — |
| ID · PH · MM · MX (Play) | 59.000 IDR · 99 PHP · 10.000 MMK · 59,99 MXN | 54.000 (đơn thật ID 22/09 ở 90.000) · 299 · 27.000 · 139 | 270.000 · 899 · 84.000 · 439 | — |

Lịch sử giá (AA_iosPriceHistory) lệch giá thực trả ở 6/7 nước (trừ US) và không ghi đợt hạ giá gói năm ngoài US 04–09/08.

### Bảng C3 — US iOS theo đoạn cấu hình gói tuần (salesPkgMix + BM; WK1, WK4)

| Chỉ số | 01/03–11/05 | 12/05–21/06 | 22/06–23/07 | 24/07–31/08 | Tầng |
|---|---:|---:|---:|---:|---|
| Gói tuần mới đang bán | có (4,99) | không | có (6,99) | không | T2 |
| User tổng/ngày · lượt tải đầu/ngày (Apple) | 111,6 · — | 193,9 · 178,2 | 198,5 · 183,3 | 146,9 · 135,1 | T2 |
| Đơn mới/ngày (tuần / tháng / năm / offer) | 3,93 (1,26 / 1,71 / 0,96 / 0) | 2,95 (−0,02 / 1,49 / 1,49 / 0) | 4,59 (1,38 / 1,00 / 2,22 / 0) | 3,33 (0 / 1,64 / 1,18 / 0,51) | T2 |
| Giá trị đơn mới/ngày, triệu (LTV C7) | 2,26–2,75 | 1,79–2,39 | 2,88–3,85 | 1,91–2,59 | T4 |
| Giá trị / User tổng, VND | 20.238–24.649 | 9.213–12.306 | 14.531–19.379 | 12.998–17.632 | T4 |
| ME tổng/ngày, triệu · ME tổng / đơn mới | 1,47 · 373.916 | 2,75 · 932.497 | 3,44 · 747.701 | 2,14 · 641.036 | T2 |

27/06 bỏ khỏi mẫu số (User tổng trống). Cột giá trị dùng LTV bản 4 (gói tháng 0,48–0,52 triệu); với đuôi mới giá trị đoạn nhiều gói tháng tăng ≈2–4%.

### Bảng C4 — Thanh toán Android và iOS theo nhóm nước (GA4 23/08–24/09, nước = nước thấy đầu tiên, T2)

| Nhóm nước (loại cohort UAC ID) | Android bấm → trả | iOS bấm → trả | Android xem → trả | iOS xem → trả |
|---|---|---|---|---|
| US | 4/95 | 155/640 (24,2%) | 4/628 | 156/5.436 (2,87%) |
| GB/CA/AU | 3/32 | 36/104 (34,6%) | 3/289 | 36/1.162 (3,10%) |
| Thu nhập cao khác | 9/135 | 36/248 (14,5%) | 9/935 | 36/3.398 (1,06%) |
| Còn lại | 18/827 | 61/793 (7,7%) | 18/3.999 | 61/6.005 (1,02%) |
| Cohort UAC ID từ 17/09 | 0/413 | — | 0/1.610 | — |

### Bảng C7 — LTV mỗi đơn mới theo gói (VND, mức phí 70%; LT4–LT6)

| Gói | Lần thu đầu | Số lần thu | LTV | Căn cứ |
|---|---:|---|---:|---|
| Tuần 6,99 USD | 128.847 | 4,4–5,1 | 0,57–0,66 triệu | 43 đơn: 3,86 lần thu quan sát + đuôi giữ 0,80–0,90 (T1 / T4) |
| Tháng 12,99 USD | 238.237 | 2,2–2,5 | 0,52–0,60 triệu | 2,00–2,17 lần thu quan sát + đuôi giữ 0,60–0,70 (LT5) |
| Năm 39,99 USD | 733.600 | 1 + gia hạn năm 2 ở 85% với tỉ lệ 0–40% | 0,73–1,09 triệu | gia hạn chưa quan sát được (T4) |
| yearly_offer | 512.546 | như gói năm | 0,51–0,87 triệu | T4 |
| **Mỗi đơn mới US iOS, cơ cấu 06–08** | — | — | **0,62–0,84 triệu** | LT6 |

### Bảng C8 — ASA US theo nhóm quảng cáo (USD; installs = totalInstalls, gồm view-through; T1)

| Nhóm | 03–05 chi / lượt cài / CPI | 06–08 chi / lượt cài / CPI | 01–25/09 |
|---|---|---|---|
| Brand | 1.410,43 / 3.013 / 0,47 | 378,58 / 1.263 / 0,30 (impression cuối 09/07) | 0 |
| Comp (tên app khác) | 2.198,59 / 877 / 2,51 | 4.537,88 / 2.019 / 2,25 | 809,25 / 423 / 1,91 |
| Category/generic | 236,24 / 200 / 1,18 | 5,98 / 1 / — | 0 |
| High Diff · Discovery | — | 1.350,05 / 226 / 5,97 · 270,65 / 88 / 3,08 | 0 |
| **Tổng** | **3.845,26 / 4.090 / 0,940** | **6.543,15 / 3.597 / 1,819** | **809,25 / 423 / 1,913** |

Từ khoá Comp tháng 09: 'lake coloring book' BROAD 376,2 USD (46,5% chi), 156 lượt cài; colourful BROAD 215,1 / 155; iartbook EXACT 144,7 / 68.

### Bảng C10 — Tách nước 06–08/2026 theo báo cáo store (T1; MK1)

| Nước | iOS tiền nhận về (tiền gốc) | iOS, VND | iOS lượt tải đầu | iOS đơn mới | iOS VND / lượt tải đầu | Android thu ròng (USD) | Android, VND | Android lượt cài | Android đơn mới |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | 9.067,84 USD | 238.091.757 | 15.403 | 338 | 15.457 | 554,50 | 14.564.017 | 1.642 | 18 |
| GB | 631,31 GBP | 22.258.733 | 1.606 | 31 | 13.860 | 44,33 | 1.164.527 | 384 | 0 |
| CA | 601,04 CAD | 11.264.073 | 854 | 14 | 13.190 | 168,96 | 4.442.080 | 176 | 7 |
| AU | 471,91 AUD | 8.726.380 | 539 | 10 | 16.190 | 0 | 0 | 111 | 0 |
| DE | 202,87 EUR | 6.119.945 | 1.104 | 10 | 5.543 | 57,16 | 1.503.670 | 264 | 3 |
| FR | 81,58 EUR | 2.467.311 | 914 | 4 | 2.699 | 44,45 | 1.162.425 | 273 | 1 |
| VN | 5.879.824 VND | 5.879.824 | 1.563 | 35 | 3.762 | 32,90 | 864.834 | 301 | 6 |
| PH | 16.525,97 PHP | ≈7,07 triệu (T2) | 2.562 | 39 | ≈2.758 | 64,91 | 1.705.445 | 1.690 | 9 |
| MX | 4.080,49 MXN | ≈6,21 triệu (T2) | 1.218 | 14 | ≈5.103 | 16,88 | 442.138 | 843 | 2 |
| ID | 1.246.127 IDR | ≈1,83 triệu (T2) | 1.083 | 10 | ≈1.690 | 75,53 | 1.978.443 | 1.163 | 9 |

Quy đổi theo tỉ giá ngày trong Raw Data/FX (19/08 lấy ngày trước); PHP/MXN/IDR theo "Currency Conversion Rate" của Play Earnings (T2). iOS US/DE/FR/VN khớp BM cùng nước trong 0,13%. GB + CA + AU = 39,5% Other iOS BM 06–08 (106.843.612). Android lượt cài = Daily User Installs (file đủ tháng); Android đơn mới = mã đơn Google không có hậu tố gia hạn.

## Phụ lục D — Phản hồi phản biện

**Các vòng trước (tóm tắt).** Vòng 1 (25/09; 16 điểm: nhận 11, một phần 5), vòng 2 (26/09; 20 điểm: nhận 17, một phần 3), vòng 3 (26/09; 18 điểm: nhận 15, một phần 2, ngoài phạm vi 1 — Small Business Program theo quyết định Leader MKT 26/09) và phản biện chéo R2–R4 (28/09; 9 điểm: nhận 8, ghi nhận 1) đã dẫn tới: bỏ trần CPI ASA từ CPI gộp, bỏ dời chi sang Google iOS, ghi nhận đều theo ngày, trần từ báo cáo Apple, LTV đo trên lứa Apple, hạ gói tuần thành giả thuyết, A/B dùng thử xuống ứng viên. Riêng điểm X1 của phản biện chéo (chuẩn hoá theo lượt tải) đã được bản 4 dùng để lật sang "giữ ẩn" mà không áp cùng chuẩn cho ba lần đổi; bản 5 sửa lại ở dòng C1 dưới đây.

**Tự kiểm 7 nguyên tắc (bản 5).**

| Nguyên tắc | Kết quả | Căn cứ |
|---|---|---|
| Sequence | Đạt | Một chuẩn cửa sổ cho cả ba lần đổi; kết luận gói tuần là "chưa quyết được", bước quyết là phép xen kẽ khai trước; không chọn cửa sổ theo kết quả |
| Evidence chain | Đạt | Trần theo thiết bị từ báo cáo Apple (T1); chi phí thông tin của Comp cho A/B/C; bảng mọi dòng chi 09/2026 |
| Falsifiability | Đạt | Luật đọc khai trước cho #1, #2, #4, #5 và UAC ID; ngưỡng Comp và UAC ID theo chi phí mỗi đơn, tự chỉnh theo CPI |
| Mechanism | Đạt một phần | Cơ chế gói tuần (lối vào rẻ hay mồi giá) chưa kiểm; không quyết định nào dựa vào cơ chế |
| No labels | Đạt | Thị trường mô tả bằng số và khoảng tin cậy |
| Alternatives | Đạt | ≥ 3 phương án mỗi quyết định (3.4, 3.9) |
| Non-obvious | Đạt | Trần theo thiết bị dựa trên chênh iPad/iPhone (3,3 lần trên store) và phương án thử chỉ iPad qua cổng |

**Vòng 4 (phản biện bản 4, 29/09; 7 Critical, 4 Major, 4 Minor): nhận 12, một phần 3, bác 0.**

| # | Điểm được nêu (tóm tắt) | Kết luận | Đã xử lý thế nào | Bằng chứng |
|---|---|---|---|---|
| C1 | Câu Chốt "ẩn gói tuần không làm giảm chuyển đổi" không đứng: yearly_offer che mức rơi, d = 1 trái WK3, chuẩn hoài nghi không đều | Chấp nhận | Rút câu và nhãn T1; áp một chuẩn 7/14 ngày cho cả ba lần đổi (3/3 cùng chiều ở US); dài hạn −19% (bỏ offer, cận dưới) đến +3% (gộp); xen kẽ trở lại với luật khai trước; ghi rõ "giữ ẩn" không bác được. Sửa nhỏ: "bỏ offer" là cận dưới vì offer thay một phần gói năm | WK10–WK12, SW1 |
| C2 | Trần CPI bình quân mọi thiết bị, thổi lên 1,6–1,9 lần; Meta CA phải dừng | Chấp nhận | Trần iPad/iPhone từ báo cáo Apple; trần theo kênh; Meta CA dừng. Sửa: tỉ trọng iPhone phần tăng thêm là 65–72% (không phải 77%); CA + AU iPhone 0/159; trần iPhone GB/CA/AU dựa trên 3 đơn nên dùng dải | DEV2–DEV4 |
| C3 | Quy tắc dừng chỉ áp cho đợt mới; Google iOS 17/8, TikTok reach 8/9 bị bỏ | Chấp nhận | Bảng 4 cho mọi dòng chi 09/2026. Sửa: Google 17/8 không có chi sau 24/09 và reach 8/9 ngừng từ 14/09 (T2), nên không còn khoản 20–25 triệu chạy tiếp | LN1, LN2 |
| C4 | Comp giữ 0,918 triệu/ngày tới 15/11 để đo, 21 ngày đầu mù, chuỗi AdServices chưa khoá | Chấp nhận | So bốn phương án bằng chi phí thông tin; chọn giữ tắt tới 27/12 (Comp đã 0 chi từ 26/09); luật đo theo chi phí mỗi đơn, đọc đơn 7 ngày sau lượt cài cuối, điều kiện độ phủ ≥ 70% | CP1–CP4 |
| C5 | Không có cổng trước khởi chạy | Chấp nhận | Hành động #1 (P1) với trần ngân sách thử; phản chứng 05–09 và 09/2026; bài học TikTok 16/9. Sửa: 5 ô TikTok 22/9 là iPhone và đã tắt 28/09 | GT1–GT3 |
| C6 | "Nguyên nhân chính" lạc đề; "US lỗ ở cả hai cách tính" lệch về lỗ | Chấp nhận | Chốt viết theo phân rã tiền; Bảng 3 thêm cách theo lứa −54,8 đến +17,5 triệu (với đuôi gói tháng mới, khác mức −62 đến +9 của phản biện) | US1, RC5 |
| C7 | #4 xếp P3 dựa trên 0/165 review | Chấp nhận | Bỏ căn cứ review; P2; đo lại theo cùng loại thiết bị: chênh bấm → trả vẫn còn trong cùng thiết bị, trần ≈5,4 triệu/30 ngày | AN1–AN3 |
| M1 | Bảng không theo khoá xếp; #1 neo ≈205 triệu | Chấp nhận | Xếp theo lợi ích kỳ vọng điểm giữa; dừng dòng đang chạy ≈8 triệu (trung vị sống 15 ngày), ≤ 90 triệu | GT1, LV1 |
| M2 | SEP1 "phần lớn dịch gói" | Chấp nhận | ≤ 44% dịch, ≥ 56% đơn thêm; iPad riêng 2,82% → 4,03% | SEP1, SEP2 |
| M3 | ≈45 script trong thư mục tạm | Một phần | Gộp mọi phép tính cổng vào một lệnh r1_gates.py; chưa đưa vào scripts/ vì lượt sửa này không được sửa scripts — thành hành động #6 (SanDK + DucND, 10/10) | Phụ lục B |
| M4 | Ngưỡng tỉ lệ 2,7% và 6,7% chỉ đúng ở CPI hiện tại | Chấp nhận | Ngưỡng theo chi phí mỗi đơn: UAC ID ≤ 175.358 VND; Comp: số đơn gán được ≥ chi gồm Thuế / 0,62 triệu | CP3, ID2 |
| m1 | Chỉ nêu hệ số 0,31% | Chấp nhận | Nêu dải 0,16%–1,47% (7–61% trung bình). Sửa: bỏ ngày 27/06 làm hệ số tuần giảm (0,16%), không tăng như phản biện dự đoán | WK3b |
| m2 | LTV gói tháng cắt đuôi | Một phần | Cộng đuôi theo giữ chân cuối quan sát 0,60–0,70 (không phải 0,70–0,80): 0,52–0,60 triệu; hoà vốn Comp 6,5–8,7% | LT5, LT6 |
| m3 | Chốt đặt 1,08% cạnh 1,52% | Chấp nhận | Bỏ khỏi Chốt; 3.7 ghi rõ hai cửa sổ khác nhau | PW8 |
| m4 | "Rủi ro ≈0" của #5 và đề nghị hoàn tiền dựa tiền đề chưa chứng minh | Một phần | Hoàn tiền chỉ khi #5 đã bác lỗi luồng; #5 cũ (SKU dùng thử, ứng viên paywall) trả về R3 kèm lưu ý về nhóm đang mua ưu đãi năm đầu | AB7 |
