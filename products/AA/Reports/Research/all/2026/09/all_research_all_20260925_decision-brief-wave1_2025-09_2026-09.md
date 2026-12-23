# Bản chốt Đợt 1 — Artasy: onboarding/paywall, keyword, tầng thị trường (09/2025–09/2026)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-25
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** researcher + growth-strategist (Đợt 1, workflow aa-wave1-analysis)
**Period so sánh:** PoP 06–08/2026 vs 03–05/2026 (mỗi kỳ 92 ngày, so theo trung bình ngày) | YoY chỉ tham khảo (AA ra mắt 04/2025)
**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_*_{iOS,Adr}_Q*_*.csv; …/Business Metrics/202[56]/AA_busMetrics_Overhead_*.csv; …/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv; …/Business Metrics/Price History/AA_iosPriceHistory_US-GB-CA-AU-DE-FR-VN_20260925.csv; products/AA/Raw Data/Product Performance Metrics/2026/AA_productPerf_{monthly,daily}_2026.csv; products/AA/Raw Data/GA4/_cache/slim_20260823..20260924.csv.gz; products/AA/Raw Data/GA4/profile/ga4_profile_AA_20260514_20260917.csv; products/AA/Raw Data/GA4/adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv; products/AA/Raw Data/GA4/adhoc/uac_window7_AA.csv; products/AA/Raw Data/UA/Paid Ads/Cleaned/{paid_ads_AA_all_cleaned.csv, asa_api_keywords_AA_2026-09-01_2026-09-30.csv, asa_campaign_daily_usd_AA_2025-01-01_2026-09-25.csv, asa_impression_share_AA_US_weekly_last4w_2026-09-25.csv}; products/AA/Raw Data/UA/Paid Ads/Google Ads/google_ads_device_daily_7046230935_AA_2025-01-01_2026-09-25.csv; products/AA/Raw Data/UA/ASO/App Store Connect/Keywords_iOS_ASC_2026-09-18.csv; products/AA/Raw Data/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv; products/AA/Finalized/aso/_logs/ios-version-2.1.6_{en-GB,en-AU,en-CA,fr-CA}_20260925.json; products/AA/Raw Data/UA/ASO/Keyword Rank/KeywordRank_iOS_*_2026-09-{14,24}*.csv; products/AA/Raw Data/UA/ASO/Store Listing/StoreListing_iOS_AA+4rivals_49markets_2026-09-14.csv; products/AA/Raw Data/UA/ASO/Reviews/play_reviews_2025-04-01_2026-09-16.csv; products/AA/Raw Data/Reviews/asc_reviews_AA_2025-04-01_2026-09-25.csv; Raw Data/Market Metrics/art/2026/AppTweak/_raw/metadata__*_{us,gb,ca,au,de,fr,vn}.json; Raw Data/Market Metrics/art/2026/AppTweak/at_exact_searches_6744361460_*_2026-09-14.csv; Raw Data/Market Metrics/art/2026/Reviews/*.csv; Raw Data/FX/usdvnd_daily.csv; config/projects.json (projects.AA._note_markets)
**Scope:** 7 thị trường US, GB, CA, AU, VN, DE, FR × iOS + Android. Mọi cắt lát từ Business Metrics, Product Performance và cơ cấu gói chỉ có US, VN, DE, FR và "Other" (GB/CA/AU nằm trong Other). Re = All (IAP + Admob), VND. Me/Re mặc định = Me/Re_NoAdmob = ME tổng / IAP. Chi ASA giữ USD khi đọc từ file ASA gốc.
**Báo cáo đi kèm:** R1 `all_research_all_20260925_user-behavior-money-map_2025-09_2026-08.md` (bản đồ tiền + hành vi, cùng thư mục).
**Trạng thái:** Đã được thay thế ngày 29/09/2026 bởi bản tổng hợp nghiên cứu `products/AA/Reports/Research/all/2026/09/all_research_all_20260929_competitor-user-research-findings_2025-09_2026-09.md`. Giữ lại làm lịch sử; không dùng số hay đề xuất của bản này.

## 0. Chốt

- **Tình hình:** Re/ngày 06–08/2026 +26,7% so 03–05, Số đơn chỉ +2,1%; 82–85% phần tăng ARPPU đến từ cơ cấu gói.
- **Nguyên nhân chính:** Onboarding CR 70,3% trùng lỗi dữ liệu BI; chỗ rơi thật là paywall: 14,6% bấm nâng cấp, Android 23/814 trả tiền.
- **Cần quyết:** (1) duyệt A/B paywall và sửa thanh toán Android; (2) nộp bản 2.1.6, thêm de-DE/es-ES/vi; (3) gật tầng thị trường Likely.
- **Chưa quyết được:** D1, D2, D3, D5 chờ Đợt 2 (giá đối thủ tại chỗ, review mã hoá tay, doanh thu GB/CA/AU theo nước).
- **Rủi ro lớn nhất:** Me/Re_NoAdmob US 06–08/2026 là 1,049; CPI ASA US 24.746 → 47.791 VND.

## 1. Executive Summary

### Toàn app (iOS + Android)

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 85% user mới thấy paywall không bấm lần nào; 14,6% bấm, 1,8% trả tiền trong 7 ngày (A9) | Likely: paywall hiện 1,4 giây sau onboarding, trước tranh đầu tiên (A8); 0/14 SKU tuần có dùng thử (C2); 33/44 review 1–2★ nói nội dung bị khoá (V2) | A/B 3 nhánh ở paywall cuối onboarding: (a) gói tuần có dùng thử; (b) bảng màu khởi đầu đủ dải + mở khoá dần theo tranh; (c) lùi paywall tới sau tranh đầu tiên | Bấm nâng cấp 7 ngày iOS 12,2% ↑; trả tiền 7 ngày 1,8% ↑; IAP/ngày không thấp hơn nhóm gốc sau 14 ngày |
| P2 | Onboarding CR1 tháng 08 là 70,33% (−23,0% so tháng 07) (A1) | Trùng 7 ngày số 0,8–8,8% + 7 ngày trống trong bảng BI; GA4 cùng ngày đo 93,4–98,0% (A2, A4) | BI sửa 19 ngày lỗi + 12 ngày trống; Product dùng tỉ lệ obd_complete_click / obd_scr_view của GA4 tới khi sửa xong | Onboarding CR1 tháng khớp GA4 trong ±2 điểm |
| P2 | Re/ngày +26,7% nhưng Số đơn +2,1% (M6) | 82–85% phần tăng ARPPU là do cơ cấu gói; gói năm 199 → 329 đơn (M8) | Giữ gói năm làm lựa chọn mặc định trong mọi nhánh A/B; tách theo dõi hoàn tiền gói năm (9,76 triệu / 18 lượt 01–08/2026, M11) | Số đơn/ngày ↑ khi ARPPU giữ ≥ 230.000 |

### US iOS

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | CPI ASA US 24.746 → 47.791 VND, chi 101,2 → 171,9 triệu; %CR_Tổng US 7,10% → 5,39%; Me/Re_NoAdmob US 0,816 → 1,049 (M19, M6, M7) | Likely: chi ASA dồn vào từ khoá tên app khác (tháng 09: 449,46/809,25 USD), 0 USD cho 'artasy' (C16, K3). Trùng lần tăng giá gói tuần 22/06 (C3), chưa tách được | Đặt trần CPI 24.746 VND (mức 03–05) cho nhóm từ khoá tên app khác; phần vượt trần chuyển sang Google iOS (CPI 12.375 ở 06–08, M19) | Me/Re_NoAdmob US ≤ 0,82 trong 8 tuần; CPI ASA ≤ 30.000 VND |
| P1 | 3.071 user mới: 369 bấm nâng cấp, 115 trả tiền (3,7%) trong 7 ngày (A10) | Như dòng P1 toàn app | Chạy nhánh A/B paywall ở US iOS trước (mẫu 3.071 user / 26 ngày đủ đọc trong 4 tuần) | Trả tiền 7 ngày US iOS 3,7% ↑ |

### US Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 65 user bấm nâng cấp, 3 trả tiền; xong onboarding ngày đầu 84,9% (US iOS 95,1%) (A10) | Likely: luồng thanh toán Google Play. Toàn Android: 814 bấm → 23 trả tiền; BM Android 44 Số đơn vs GA4 28 lượt (23/08–19/09) nên không chỉ là GA4 đếm thiếu (A9, A12) | Product sửa luồng thanh toán Play (màn thanh toán mở được, giá hiển thị, phương thức trả tiền) và rút ngắn onboarding Android | Android bấm → trả tiền tiến tới 18,7% (mức iOS); xong onboarding US Android ≥ 90% |

### Other (gồm GB/CA/AU) iOS + Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Re 12 tháng 239,3 triệu (28,31%) với ME tổng 14,9 triệu; GB/CA/AU chưa tách được trong BM (M4, G1) | Chi quảng cáo tập trung ở US (98,1%); GB/CA/AU mỗi nước dưới 3,2 triệu trong 12 tháng (M17) | Ô thử tiếng Anh GB > CA > AU trên Meta, chạy ≥14 ngày hoặc tới ≥30 lượt cài/nước; dừng TikTok install Android ở 3 nước (1–2 lượt cài / ~1,1 triệu mỗi nước, G10) | CPI Meta mỗi nước ≤ CPI Meta iOS US cùng kỳ (đọc khi US ≥30 lượt cài); ≥30 người mua GA4 cộng dồn/nước |

### VN iOS + Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Bỏ 11 ngày tăng 03/2026: Số đơn/ngày 1,26 → 0,86; Re/ngày 71.427 → 73.882; ARPPU 59.798 → 85.363 (M22) | Trùng các lần tăng giá gói tuần 22/06 và gói năm 03/06, 04/08 (T1, M13); gói tháng 55.000 VND chưa từng đổi (M14) | Giữ organic + ASO (vi còn 'lake' trong ô keyword, K1); bài giá gói tháng VN đưa vào Đợt 2 cùng giá đối thủ tại chỗ | Re/ngày VN ≥ 73.882 |

### DE, FR iOS + Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | DE 40 → 17 Số đơn, FR 13 → 17 (n<30, chỉ số tuyệt đối) (M6) | Mẫu nhỏ; DE iOS có đợt tăng organic 21–23/03 nằm trong kỳ nền (M25) | Giữ; thay 'lake', 'coco wyo' trong ô keyword de-DE (K1) | Số đơn tuyệt đối theo quý |

### Hành động hợp nhất (xếp theo tiền)

| # | Priority | Market × Platform | Action | Metric + Target | Money at stake | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | Toàn app, chạy trước ở US iOS | A/B 3 nhánh paywall cuối onboarding (dùng thử gói tuần · bảng màu đủ dải + mở khoá dần · lùi paywall sau tranh đầu) | Bấm nâng cấp iOS 12,2% ↑; trả tiền 7 ngày 1,8% ↑ | IAP 06–08/2026 404,9 triệu; 94,9% user mới đi qua màn này | Product + Monetization |
| 2 | P1 | US iOS | Trần CPI 24.746 VND cho từ khoá ASA tên app khác; phần vượt chuyển sang Google iOS | Me/Re_NoAdmob US ≤ 0,82; CPI ASA ≤ 30.000 | Chi ASA US 06–08: 171,9 triệu | UA Paid |
| 3 | P2 | GB, CA, AU | Ô thử Meta tiếng Anh ≥14 ngày / ≥30 lượt cài mỗi nước; dừng TikTok install Android | CPI ≤ CPI Meta iOS US cùng kỳ | Re 12 tháng ≈95,1 triệu (T3, Power BI) | UA Paid |
| 4 | P1 | Android (US + Other) | Sửa luồng thanh toán Google Play; rút ngắn onboarding Android | Bấm → trả tiền tiến tới 18,7% | Re Android 12 tháng 90,8 triệu; ước +25,5 triệu / 26 ngày nếu đạt 18,7% (T4) | Product |
| 5 | P2 | VN | Bài giá gói tháng 55.000 VND ở Đợt 2 | Re/ngày VN ≥ 73.882 | Re VN 12 tháng 17,8 triệu | Monetization |
| 6 | P1 | iOS en-GB/AU/CA, fr-CA, de-DE, es-ES, vi | Thêm keyword mới cho de-DE, es-ES, vi vào bản 2.1.6 rồi nộp | 0 token tên app khác trong ô keyword | Rủi ro Apple từ chối bản; không quy ra tiền | ASO |
| 7 | P2 | Toàn app | BI sửa 19 ngày lỗi + 12 ngày trống của Onboarding CR1 | Khớp GA4 ±2 điểm | — | BI |

### Trạng thái quyết định D1–D7

| Mã | Trạng thái Đợt 1 | Đầu vào đã có | Còn thiếu để chốt | Người quyết |
|---|---|---|---|---|
| D1 Định vị | ⚠️ Chưa quyết được | Giả thuyết "tô cozy, dễ ra tranh đẹp, giúp thư giãn": LIB 28, TOOL 20, RELAX 17 / 165 review (V5). Cộng đồng không đi cùng mua muộn: 12/3.528 vs 35/9.563 (A14) | Review đối thủ mã hoá tay, bản đồ nhận thức (Đợt 2–3) | Leader MKT |
| D2 Nhóm đối thủ | ⚠️ Chưa quyết được | Tô theo số khai Games, tô tự do khai Lifestyle/Entertainment (C6, T1). Happy Color, Pixel Art cũng bán thuê bao | Grossing chart + metadata tầng C (Đợt 2) | Leader MKT |
| D3 Giá, dùng thử, paywall | ⚠️ Chưa quyết được | 0/14 SKU tuần có dùng thử, gói năm US có dùng thử 3 ngày (C2); gói tuần tăng 22/06 ở 7 nước (C3); ARPPU VN/US 3,46× do giá (M12) | Giá đối thủ tại từng nước, bảng giá Android, kết quả A/B #1 | Leader MKT + Product |
| D4 Tầng thị trường | 🟡 Likely (§3.3) | Re BM US/VN/DE/FR; GA4 người mua, retention; chi quảng cáo | Doanh thu GB/CA/AU theo nước từng tháng; CPI Meta ≥30 lượt cài/nước | Leader MKT |
| D5 Persona | ⚠️ Chưa quyết được | iPad 74–92% user mới iOS (A16); under_13 312/2.050 ở luồng cũ (A17) — chỉ ghi rủi ro | Câu trả lời onboarding, hồ sơ người mua (Đợt 2) | UA |
| D6 Keyword | ✅ Việc gấp quyết được | Bản nháp 2.1.6 đã ghi keyword mới cho 4 locale (K2, T1); 3 locale còn tên app khác (K1) | Chiến lược keyword + bid tên mình/tên đối thủ (Đợt 2) | ASO |
| D7 Sản phẩm | ✅ Phần onboarding/paywall quyết được | §3.1 | Tính năng user xin thêm (Đợt 2) | Leader MKT + Product |

## 2. Bảng số tổng

### 2.1 So kỳ 06–08/2026 với 03–05/2026 (trung bình ngày, 92 ngày mỗi kỳ)

| Chỉ số | Toàn app 03–05 | Toàn app 06–08 | Δ PoP | US 03–05 | US 06–08 | Δ PoP | YoY tham khảo: toàn app 06–08/2025 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Re/ngày | 3.491.026 | 4.421.489 | +26,7% | 2.277.373 | 2.752.419 | +20,9% | 273.465 |
| Số đơn (cả kỳ) | 1.667 | 1.702 | +2,1% | 952 | 989 | +3,9% | 68 |
| ARPPU (IAP/Số đơn) | 191.857 | 237.870 | +24,0% | 219.510 | 255.356 | +16,3% | — |
| %CR_Tổng | 3,06% | 2,76% | −0,30 đđ | 7,10% | 5,39% | −1,71 đđ | — |
| ME tổng/ngày | 1.920.314 | 2.888.120 | +50,4% | 1.854.568 | 2.878.890 | +55,2% | — |
| Me/Re_NoAdmob | 0,552 | 0,656 | +0,104 | 0,816 | 1,049 | +0,233 | — |
| Net Profit/ngày (IAP − ME tổng) | 1.556.058 | 1.512.488 | −2,8% | 416.892 | −133.811 | — | — |
| LTV proxy (IAP / User tổng) | 5.872 | 6.576 | +12,0% | 15.593 | 13.755 | −11,8% | — |

Khung 3 chiều (M7): toàn app Me/Re_NoAdmob ↑ + Net Profit ↓ + LTV proxy ↑ — chi tăng nhanh hơn lãi gộp, giá trị mỗi user tăng nhờ ARPPU. US: Me/Re_NoAdmob ↑ + Net Profit chuyển âm + LTV proxy ↓. Net Profit ở đây chưa trừ ME Booking, ME Branding, Lương NS.

### 2.2 Phễu user mới 23/08–17/09/2026 (GA4, theo dõi đủ 7 ngày)

| Nhóm | n user mới | Thấy paywall 24 giờ đầu | Bấm nâng cấp 7 ngày | Trả tiền 7 ngày | Bấm → trả tiền |
|---|---:|---:|---:|---:|---:|
| Tất cả | 13.278 | 94,9% | 1.945 (14,6%) | 234 (1,8%) | 234/1.945 |
| iOS | 9.298 | 96,8% | 1.131 (12,2%) | 211 (2,3%) | 18,7% |
| Android | 3.980 | 90,5% | 814 (20,5%) | 23 user | 23/814 |
| US iOS | 3.071 | 95,7% | 369 (12,0%) | 115 (3,7%) | 31,2% |
| US Android | 456 | 84,6% | 65 user | 3 user | 3/65 |

### 2.3 Đầu vào xếp tầng thị trường

| Thị trường | Re 12 tháng 09/2025–08/2026 | Người mua GA4 / first_open (23/08–24/09) | D1 / D7 GA4 (14/05–16/09) | D7 iOS | Chi QC 12 tháng | Tầng nháp |
|---|---:|---:|---:|---:|---:|---|
| US | 551,5 triệu (65,25%, BM) | 163 / 4.702 | 23,9% / 4,5% | 3,9% | 495,9 triệu | Mở rộng có điều kiện |
| GB | ≈44,9 triệu (5,1%, T3) | 21 / 575 | 25,4% / 5,4% | 3,3% | 3,18 triệu | Thử, ưu tiên 1 |
| CA | ≈30,0 triệu (3,4%, T3) | 11 / 397 | 24,2% / 6,1% | 5,3% | 1,60 triệu | Thử, ưu tiên 2 |
| AU | ≈20,3 triệu (2,3%, T3) | 8 / 172 | 22,8% / 7,6% | 5,7% | 1,67 triệu | Thử, ngân sách nhỏ |
| VN | 17,8 triệu (2,10%, BM) | 13 / 612 | 29,8% / 6,6% | 5,4% | 0,78 triệu | Giữ |
| DE | 16,6 triệu (1,96%, BM) | 4 / 499 | 22,9% / 4,9% | 3,1% | 0,38 triệu | Giữ |
| FR | 9,9 triệu (1,17%, BM) | 4 / 386 | 24,2% / 6,2% | 3,1% | 0,48 triệu | Giữ |

Người mua GA4 ngoài US đều dưới 30 nên chỉ ghi số tuyệt đối. Nguồn: M4, G1, G5, G7, A16, M17.

## 3. Detail

### 3.1 D7 — Onboarding và paywall

| Tháng 2026 | Onboarding CR1 tháng (Total, App) | Ngày lỗi <20% / ngày trống | Trung vị ngày bình thường | Bản iOS trong tháng (T1) |
|---|---:|---:|---:|---|
| 03 | 96,13% | 0 / 0 | 96,43% | 2.0.0, 2.0.1 |
| 04 | 92,85% | 1 / 0 | 95,21% | 2.0.2, 2.0.3 (23/04) |
| 05 | 80,52% | 5 / 0 | 94,25% | 2.0.4 (15/05), 2.0.5 |
| 06 | 80,49% | 5 / 3 | 93,79% | 2.0.6, 2.1.0 (17/06), 2.1.1 |
| 07 | 91,35% | 1 / 0 | 94,18% | 2.1.2, 2.1.3 |
| 08 | 70,33% | 7 / 7 | 94,08% | 2.1.4 (11/08) |

- 19 ngày lỗi rơi cùng ngày ở mọi lát đã kiểm (US iOS, US Android, VN iOS, DE iOS, Total iOS, Total Android); chỉ 2/19 ngày trùng ngày phát hành iOS (15/05, 11/08), và Android cũng lỗi cùng ngày (A2, A6). Mức −23,0% không khớp lần phát hành nào; nó trùng với lỗi dữ liệu BI. Cơ chế lỗi phía BI là suy luận (T4).
- Onboarding thấp thật chỉ ở US Android: 84,9% xong trong ngày đầu, US iOS 95,1% (A10).
- 44,4% người mua (104/234) trả tiền trước lần đầu vào Free Mode; 42,7% trả trong 10 phút đầu (A13). Suy từ đó (T4): với gần nửa người mua, quyết định mua xảy ra trước khi dùng sản phẩm, nên lời hứa ở cửa hàng, quảng cáo và onboarding phải khớp nhau.
- Người mua muộn (chưa mua ngày đầu, mua ở ngày 1–7) chỉ có 47/13.091 user, nên chỉ ghi số tuyệt đối: vào Free Mode ≥6 lần ngày đầu 11/844 vs 36/12.247; mở màn cộng đồng 12/3.528 vs 35/9.563 (A14). Đây là tương quan, chưa tách được yếu tố "user vốn đã hứng thú".

**5 việc D7 (bản Đợt 1, phần onboarding/paywall):**

| # | Việc | Căn cứ | Metric | Dept |
|---|---|---|---|---|
| 1 | A/B 3 nhánh paywall cuối onboarding (§1) | A8, A9, C2, V2 | Bấm nâng cấp 7 ngày iOS 12,2% ↑ | Product + Monetization |
| 2 | Sửa luồng thanh toán Google Play | A9, A12 | Android bấm → trả tiền (23/814) ↑ | Product |
| 3 | Bảng màu khởi đầu đủ dải cơ bản | 9 review nói bảng màu bị khoá (V6) | Tỉ lệ vào Free Mode ngày đầu ↑ | Product |
| 4 | Đưa user vào tranh thứ 2–3 ngay trong ngày đầu (gợi ý tranh tiếp theo khi lưu tranh đầu) | A14 (tương quan, mẫu nhỏ) | Số lần vào Free Mode ngày đầu ↑; mua ở ngày 1–7 ↑ | Product |
| 5 | Giữ tiến trình tô, giảm crash Android | 18/165 review BUG, Android 13/96 (V4) | Crash rate Play (kéo ở Đợt 2) ↓ | Product |

### 3.2 D6 — Keyword iOS và từ khoá thương hiệu

**Bản ghi đã triển khai (T1):**

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| Ghi keyword mới cho en-GB, en-AU, en-CA, fr-CA vào bản 2.1.6 (bỏ lake, coco wyo, bobbies goods, pop, colordor) | 25/09/2026 03:01Z | Bản 2.1.6 PREPARE_FOR_SUBMISSION | products/AA/Finalized/aso/_logs/ios-version-2.1.6_*_20260925.json | Chưa có hiệu lực: bản chưa nộp | K2 |
| Promotional text bản 2.1.5 cho en-GB/AU/CA, fr-CA | 25/09/2026 03:01Z | Bản đang bán | products/AA/Finalized/aso/_logs/ios-promo-2.1.5_*_20260925.json | Timeline đo sau 2 tuần | K2 |
| Tăng giá gói tuần ở 7 nước (US 4,99 → 6,99 USD; VN 29.000 → 39.000 VND) | 22/06/2026 | — | Price History csv | Xem R1 | C3 |

**Ô keyword theo locale (bản 2.1.5 đang bán, ASC 18/09, T1):**

| Locale | Token tên app khác trong ô keyword | Bản nháp 2.1.6 | Việc còn lại |
|---|---|---|---|
| en-GB, en-AU, en-CA | lake, coco wyo, bobbies goods | Đã thay (98/100, 91/100, 100/100 ký tự) | Nộp 2.1.6 |
| fr-CA | pop, colordor (chưa xác định là tên app, T3) | Đã thay | Nộp 2.1.6 |
| de-DE | lake, coco wyo; colorify (chưa xác định) | Chưa có bản ghi | Thay trước khi nộp |
| es-ES | lake, coco wyo | Chưa có bản ghi | Thay trước khi nộp |
| vi | lake | Chưa có bản ghi | Thay trước khi nộp |
| fr-FR | pop, colordor (T3) | Chưa có bản ghi | Thay cùng đợt |
| en-US | không có | — | — |

**Quan sát từ số liệu — KHÔNG phải hành động:** ASA tháng 09/2026 chi 809,25 USD; 449,46 USD (200/423 lượt cài) vào từ khoá tên app đã nhận diện (lake coloring book, lake, bloom coloring, coco wyo coloring, infini), 215,09 USD vào 'colourful', 144,69 USD vào 'iartbook', 0 USD vào 'artasy' (C16). Tỉ lệ hiển thị ASA US 4 tuần: 0/137 dòng là từ 'artasy' (K3). 'artasy' tự nhiên hạng 1 ở us/gb/ca/au; ở sg/vn/de/fr chỉ có 2 kết quả nên hạng 1 không nói gì về cạnh tranh (C12).

### 3.3 D4 — Tầng thị trường (🟡 Likely)

| Thị trường | Tầng | Lý do (≥2 tiêu chí) | Điều gì làm đổi tầng |
|---|---|---|---|
| US | Mở rộng có điều kiện | 65,25% Re; %CR_Tổng 12 tháng 5,32% cao nhất; Me/Re_NoAdmob 12 tháng 1,140 và 06–08 1,049 (M4, M7) | Mở rộng khi Me/Re_NoAdmob ≤ 0,82 hai tháng liền; tháng 08 riêng lẻ Re/ME Ads 1,40 (C19) |
| GB | Thử, ưu tiên 1 | 5,1% Re (T3); 21 người mua GA4 / 33 ngày; lượt tìm tô tự do 41.566/tháng, gấp 2,5 lần CA (G1, G5, G11) | Lên mở rộng nếu Power BI theo tháng cho GB ≥8% Re và CPI Meta ≤ US |
| CA | Thử, ưu tiên 2 | 3,4% Re (T3); 11 người mua; CPI Meta chiến dịch Global 01/2026 ≈12.805 VND / 58 lượt cài (G9) | Hạ nếu CPI Meta 14 ngày > 2 lần CPI Meta iOS US |
| AU | Thử, ngân sách nhỏ | 2,3% Re (T3); 8 người mua; D1 22,8%, thấp hơn US 23,9% (G7) | Hạ xuống giữ nếu CPI Meta 14 ngày > 2 lần CA |
| VN | Giữ (organic + ASO) | ARPPU 67.785, bằng 1/3,46 US; D1 29,8% cao nhất (M12, G7) | Mở lại sau bài giá tại chỗ (Đợt 2) |
| DE | Giữ | 68 Số đơn / 12 tháng; 4 người mua GA4 / 33 ngày (M4, G5) | Lên thử nếu lượt tìm 'ausmalen'/'malbuch' ≥ mức CA và AA vào top 10 grid tiếng Đức |
| FR | Giữ | 40 Số đơn / 12 tháng; 4 người mua GA4 (M4, G5) | Như DE, với 'coloriage' |

Trong chiến dịch Meta chung US/CA_AA_ios_huyentt_16/1 (01/2026), CA ≈30.749 VND/lượt cài (28 lượt), US ≈19.287 (95 lượt); nên không kết luận CA rẻ hơn US (G9).

### 3.4 Sổ giả thuyết H1–H13 (kiểm lại bản 14/09 và bản UAC 18/09)

| Mã | Giả thuyết cũ | Số tính lại | Trạng thái |
|---|---|---|---|
| H1 | Tô tự do bán thuê bao / tô theo số sống bằng quảng cáo | Danh mục tách đúng (T1); Happy Color, Pixel Art cũng có thuê bao (C6) | Xác nhận một phần |
| H2 | Giá vào cửa US: AA 6,99 / Lake 2,99 / Pigment 1,99 / Color Pop 0,99 / Infinity 4,99 USD | AA, Lake, Infinity khớp; Pigment 1,99 là gói cũ (đang bán 3,99–4,99); Color Pop 0,99 là gói xu (thuê bao từ 3,99); AA có Lifetime 99,99 (C1, C4) | Xác nhận một phần |
| H3 | Thang giá AA dựng ngược ở mọi thị trường | VN: gói tuần AA 39.000 VND rẻ nhất nhóm; US: Color Pop, Infinity có gói tuần 7,99 > 6,99 (C1, C5) | Bác (phạm vi) |
| H4 | AA trả lời review gấp 12 lần đối thủ | AA Android 72/90 = 80,0%; Color Pop Play 844/1.655 = 51,0% (C7, C8) | Bác (mức chênh) |
| H5 | Phàn nàn số 1 là giá; Color Pop 26% review 1–2★ nhắc quảng cáo | Regex thô: Color Pop Play 1–2★ nhắc quảng cáo 346/667; Pigment iOS 1–2★ nhắc giá/khoá 273/433; Lake 187/267 (C9) | Xác nhận một phần (chưa mã hoá tay) |
| H6 | AA vô hình trên 'coloring book' | 'coloring book' 0/10 top-100; 'colouring book' 7/10; 'adult colouring book' 9/10; 'cozy coloring' 10/10 (C11) | Xác nhận một phần (chỉ cách viết kiểu Mỹ) |
| H7 | Tên bản địa AA 9/49 vs Color Pop 19/49 | AA 9/49 (14/09), VN đổi tên sau đó; Color Pop chỉ kiểm được 8/8 cửa hàng chung (C13) | Xác nhận một phần |
| H8 | ASA = 0 chiến dịch; 66,9% chi chưa gắn nhãn | ASA 304,7 triệu VND 01/10/2025–13/09/2026, kênh lớn nhất; gắn nhãn 88,5% (C14, C15) | Bác |
| H9 | US giữ chân kém nhất | D7 iOS US 3,88% > DE 3,11%, GB 3,32%, FR 3,11%; D1 AU 22,85% < US 23,88% (G8, G7); có dòng R30 > R7 (C17) | Bác (phép so) |
| H10 | Quảng cáo US lỗ (ROAS gộp 1,01) | Re/ME Ads US 10/2025–13/09/2026 1,0207; 06–08/2026 1,0371; riêng 08/2026 1,4002; CPI 22.597 → 38.589 VND (C19, C20) | Xác nhận một phần |
| H11 | iPad chiếm 74% lượt cài UAC | 2.654/3.575 = 74,2% (C21) | Xác nhận |
| H12 | iPad UAC bỏ app ngày cài 49,5% → 68,9% | 93/188 → 31/45 (tháng 09 tới 10/09) (C22) | Xác nhận (phạm vi iPad UAC US iOS) |
| H13 | GA4 gán nguồn UAC cho ~37% lượt cài | 1.330/3.575 = 37,2% (C23) | Xác nhận |

Tổng: 3 xác nhận, 6 xác nhận một phần, 4 bác, 0 chưa kiểm được.

### 3.5 Độ phủ dữ liệu và phần Đợt 2 bổ sung

| Nguồn | Kỳ phủ trên đĩa | Dùng cho | Lỗ hổng đã biết | Đợt 2 bổ sung |
|---|---|---|---|---|
| Business Metrics | 04/2025–20/09/2026 | Bản đồ tiền, so kỳ | GB/CA/AU trong Other; Android User tổng = 0 từ 09/04 đến 26/12/2025 và 15–20/09/2026; FO trống 04/09 | Power BI doanh thu theo nước (chưa có trong danh sách kéo) |
| Cơ cấu gói | 01–08/2026 | Mix gói, gia hạn, hoàn tiền | Freetrial trống 100% | — |
| Product Performance | đến 05/09/2026 | Onboarding CR, R1/R7/R30 | 19 ngày lỗi + 12 ngày trống; R30 > R7 ở một số dòng | BI sửa |
| GA4 cache | 23/08–24/09/2026 (12 sự kiện) | Phễu user mới, người mua | Không có color_fm_palette_color_save, paywall_source | Phễu thanh toán, nguồn dẫn tới paywall, hồ sơ người mua |
| GA4 profile / adhoc | 14/05–17/09/2026 | Retention, luồng onboarding | Thiếu 15 ngày GA4; chưa có D30 theo nước | Câu trả lời onboarding có ngày |
| Quảng cáo trả phí | 05/2025–25/09/2026 | Chi, CPI | 09–12/2025 thiếu 75,5 triệu so BM | Tỉ lệ hiển thị ASA theo nước |
| Giá iOS AA | 25/09/2026 | D3 | Cột currency trống | Bảng giá Android |
| Review AA | Android 04/2025–09/2026 (96 có nội dung), iOS 69 | VOC | Không có cột phản hồi ở iOS | — |
| Review đối thủ | 8 app iOS × 7 nước + Play Color Pop/Bloom (đã có trên đĩa) | H4, H5 | Chưa mã hoá tay; cột reply iOS rỗng | Mã hoá tay, lại 20% mẫu |
| AppTweak | metadata 25/09; keyword GB/CA/AU | Giá đối thủ, lượt tìm | Không có monthly_searches cho US/DE/FR/VN; metadata AA GB cũ | Tầng A–D 7 nước, grossing/free, keyword bản địa |
| Grid keyword | 14/09, 24/09 | D6, H6 | DE/FR/VN đo bằng từ tiếng Anh | Lượt 2 (xu hướng) |

## 4. Note

### Phương pháp phân tích (đã thực hiện)
- Cộng rồi mới chia; không cộng tỉ lệ qua dòng; Product Performance chỉ dùng một lát Total/App.
- PoP chuẩn hoá trung bình ngày; hai kỳ đều 92 ngày.
- Tách ARPPU mix × giá theo SubDuration, cả hai thứ tự tách (82–85%).
- Đối chiếu Onboarding CR1 với GA4 obd_complete_click/obd_scr_view theo ngày, và với ngày phát hành iOS.
- Chia Re rổ Other theo tỉ trọng người mua GA4 (không chia đều); kết quả ghi T4.
- Tỉ giá chỉ dùng để đọc giá niêm yết: 26.012,33 VND/USD ngày 24/09/2026 (currency-api-jsdelivr, Raw Data/FX/usdvnd_daily.csv).
- Mọi số được một agent độc lập tính lại; các số lệch đã sửa hoặc bỏ (danh sách ở Phụ lục).

### Caveats
- Ô bị loại khỏi cắt lát từ BM: GB, CA, AU (nằm trong Other). Số GB/CA/AU theo nước chỉ có từ GA4, store, AppTweak và quảng cáo; tỉ trọng doanh thu 5,1/3,4/2,3% là T3 (Power BI ngày 10/09, không có trên đĩa).
- Quảng cáo ghi cả UK và GB; đã gộp về GB.
- Mẫu dưới 30 chỉ ghi số tuyệt đối (người mua GA4 ngoài US, DE/FR Số đơn theo kỳ, VN Android, người mua muộn).
- "Tháng 12 tháng" thực chất có 96,8% Re ở 01–08/2026 (M3).
- Tương quan không phải nhân quả: CR US giảm, CPI ASA tăng và tăng giá 22/06 chỉ trùng thời điểm.
- ME tổng trong BM ghi 0 cho DE/FR dù Meta có chi 0,38/0,48 triệu ở hai nước, nên Me/Re theo nước từ BM có sai số quy nguồn.

### Sổ bằng chứng
- Mỗi số trong báo cáo mang một mã (M, A, G, C, K, V, W). Bảng đầy đủ id | claim | value | file | tier nằm ở Phụ lục A vì vượt ngân sách 250 dòng; lệnh tính lại ở Phụ lục B.

## Phụ lục A — Sổ bằng chứng

| id | Claim | Value | File | Tier |
|---|---|---|---|---|
| M3 | Re theo nửa kỳ 12 tháng | 09–12/2025 27.102.914; 01–08/2026 818.120.569 (96,8%) | BM | T2 |
| M4 | Re 12 tháng theo thị trường | US 551.530.462; Other 239.305.076 (ME tổng 14.933.085); VN 17.783.677; DE 16.561.415 (68 đơn); FR 9.881.534 (40 đơn); Android toàn app 90.792.979; %CR_Tổng US 5,32% | BM | T2 |
| W1 | Ước tiền nếu Android đạt bấm → trả tiền của iOS | 814 × 18,7% ≈ 152 − 23 = 129 người mua × ARPPU Android 12 tháng 197.297 ≈ 25,5 triệu / 26 ngày | suy từ A9 + M4 | T4 |
| M6 | So kỳ Re/ngày, Số đơn, ARPPU, %CR_Tổng, ME tổng/ngày | bảng 2.1; DE 40 → 17, FR 13 → 17 Số đơn | BM | T2 |
| M7 | Khung 3 chiều | Me/Re_NoAdmob, Net Profit/ngày, IAP/User tổng ở bảng 2.1; US 12 tháng 1,140; IAP 06–08 toàn app 404.855.943 | BM | T2 |
| M8 | Tách ARPPU | mix +38.889 (85%) hoặc +37.687 (82%) trên +46.013; gói năm 199 → 329 đơn | SKU | T2 |
| M11 | Hoàn tiền gói năm 01–08/2026 | −9.759.231 VND / 18 lượt | SKU | T2 |
| M12 | ARPPU VN vs US 01–08/2026 | 67.785 vs 234.860 (3,46×); mix VN × giá US 286.245 | SKU | T2 |
| M13 | Giá niêm yết iOS VN | tuần 29.000 → 39.000 (22/06); năm → 390.000 (04/08); tháng 55.000 | PRICE | T1 |
| M14 | Bội số tăng gói tháng từ 01/2026 | DE/FR 1,83×; GB 2,0×; AU 2,38×; CA 2,57×; US 2,60×; VN 1,0× | PRICE | T1 |
| M17 | Chi quảng cáo 12 tháng theo nước | US 495.938.701 (98,1%); GB 3.183.966; AU 1.667.787; CA 1.604.431; VN 777.414; FR 480.980; DE 379.717 | PAID | T2 |
| M19 | So kỳ chi US | ASA 101.209.739 / CPI 24.746 → 171.906.013 / 47.791; Google iOS CPI 12.919 → 12.375 | PAID | T2 |
| M22 | VN bỏ 11 ngày tăng | Re 5.785.598 / 81 ngày = 71.427; 102 đơn → 79 đơn / 92 ngày (73.882/ngày); ARPPU 59.798 → 85.363 | BM | T2 |
| M25 | anomaly_scan User_Organic 2026 | 44 ngày; VN 09–10/03, 22–31/03; DE iOS 21–23/03 | BM | T2 |
| M26 | YoY tham khảo | 06–08/2025 Re/ngày 273.465, 68 đơn | BM | T2 |
| A1 | Onboarding CR1 tháng | 07: 91,35% → 08: 70,33% (−23,0%) | PP monthly | T2 |
| A2 | Ngày lỗi / trống | 19 ngày 0,8–8,8%; 12 ngày trống; trùng 19/19 ở 6 lát | PP daily | T2 |
| A4 | GA4 obd_complete / obd_scr_view | 93,4–98,0%/ngày 23/08–24/09; 25/08 96,9% | GA4C | T2 |
| A6 | Ngày phát hành iOS | 2.0.3 23/04; 2.0.4 15/05; 2.1.4 11/08 | VER | T1 |
| A8 | Paywall ngày đầu và thời điểm | 94,9%; trung vị 1,4 giây sau obd_complete_click | GA4C | T2 |
| A9 | Phễu 7 ngày theo nền tảng | bảng 2.2 | GA4C | T2 |
| A10 | US iOS / US Android | 3.071: 369 bấm, 115 trả; 456: xong onboarding 84,9%, 65 bấm, 3 trả | GA4C | T2 |
| A12 | GA4 vs BM 23/08–19/09 | iOS 272 lượt / 487 Số đơn; Android 28 / 44 | GA4C + BM | T2 |
| A13 | Thời điểm trả tiền | 234 người mua; ≤10 phút 100; trước Free Mode 104 | GA4C | T2 |
| A14 | Người mua muộn | 47/13.091; Free Mode ≥6: 11/844 vs 36/12.247; cộng đồng 12/3.528 vs 35/9.563 | GA4C | T2 |
| A16 | iPad và D7 iOS theo nước | iPad 74,0–92,1%; D7 iOS US 3,9 · GB 3,3 · CA 5,3 · AU 5,7 · DE 3,1 · FR 3,1 · VN 5,4 | RET | T2 |
| A17 | Luồng onboarding, tuổi | Ver2 37.773 iOS; under_13 312/2.050 (luồng cũ) | GA4P | T2 |
| G1 | Tỉ trọng Power BI | UK 5,1 · CA 3,4 · AU 2,3% trên 880.918.522 (≈44,9 / 30,0 / 20,3 triệu, cộng ≈95,1 triệu) | CFG | T3 |
| G5 | Người mua / first_open | bảng 2.3 | GA4C | T2 |
| G7 | D1/D7 theo nước | bảng 2.3; AU D1 22,85% (146/639) < US 23,88% | RET | T2 |
| G8 | D7 iOS | US 3,88% (14.426); DE 3,11; GB 3,32; FR 3,11; CA 5,27; AU 5,69 | RET | T2 |
| G9 | Meta 01/2026 theo chiến dịch | CA Global 742.667 / 58; US/CA_16/1: CA 860.969 / 28, US 1.832.310 / 95 | PAID | T2 |
| G10 | Thử 22–25/09 | Meta GB 576.477/10, CA 599.129/25, AU 620.212/10; TikTok ~1,1 triệu/nước, 1–2 cài | PAID | T2 |
| G11 | Lượt tìm/tháng iPhone | GB 41.566 (gồm 'colour' 8.382 + 'color' 2.393); CA 16.677; AU 13.806 | ATK | T2 |
| C1 | IAP rẻ nhất US | AA 6,99 tuần; Lake 2,99; Pigment 1,99 Legacy; Color Pop 0,99 xu; Infinity 4,99 | ATM | T1 |
| C2 | SKU tuần có dùng thử | AA 0/14; Lake 24/24; Pigment 40/40; Color Pop 31/39; Infinity 12/22; AA năm US có P3D | ATM | T1 |
| C3 | Tăng giá gói tuần | 22/06/2026 ở 7 nước | PRICE | T1 |
| C4 | Lifetime | artasy_iap_lifetime 99,99 USD | PRICE | T1 |
| C5 | Gói tuần VN | AA 39.000; Pigment 42.000; Lake 67.000; Color Pop từ 99.000 | ATM | T1 |
| C6 | Danh mục store | Happy Color Board 55 lần; Pigment Lifestyle 22 | AppTweak exact_searches | T1 |
| C7 | AA trả lời review Android | 72/90 = 80,0% | REVP | T2 |
| C8 | Color Pop trả lời review Play | 844/1.655 = 51,0% | REVC | T2 |
| C9 | Chủ đề 1–2★ đối thủ (regex thô) | Color Pop Play quảng cáo 346/667; iOS 209/554; Pigment giá 273/433; Lake 187/267 | REVC | T2 |
| C11 | Hạng keyword 14/09 | coloring book 0/10; colouring book 7/10; adult colouring book 9/10; cozy coloring 10/10 | GRID | T2 |
| C12 | 'artasy' | hạng 1 ở 8/8; sg/vn/de/fr n_results = 2 | GRID brand | T2 |
| C13 | Tên bản địa | AA 9/49; VN 'Artasy – Tô Màu Thư Giãn' 25/09 | LIST, ATM | T1 |
| C14 | File ASA | bản 11/09 0 dòng; bản 25/09 813 dòng, 13.666,75 USD | ASAD | T2 |
| C15 | Chi gắn nhãn 01/10/2025–13/09/2026 | 525.347.921 / 593.501.691 = 88,5%; ASA 304.662.213 | PAID + BM | T2 |
| C16 | ASA tháng 09 theo từ khoá | 809,25 USD; tên app 449,46 (200/423 cài); colourful 215,09; iartbook 144,69; artasy 0 | ASAK | T2 |
| C17 | R30 | 08/2026 0,867%; R30 > R7 ở MX, DE, TH, Other; US 01/2026 sát bằng | PP monthly | T2 |
| C19 | Re/ME Ads US | 10/2025–13/09/2026 1,0207; 06–08 1,0371; 08/2026 1,4002 | BM | T2 |
| C20 | CPI Ads US | 22.597 (03/2026) → 38.589 (08/2026) VND | BM | T2 |
| C21 | Tablet trong lượt cài UAC US iOS | 2.654/3.575 = 74,2% | GADS | T2 |
| C22 | iPad bỏ app ngày cài | 93/188 → 75/130 → 55/95 → 85/133 → 31/45 | UAC7 | T2 |
| C23 | Độ phủ UAC trong GA4 | 1.330/3.575 = 37,2% | GA4 adhoc + GADS | T2 |
| K1 | Token tên app trong ô keyword 2.1.5 | bảng 3.2 | KWASC | T1 |
| K2 | Bản ghi đẩy keyword 2.1.6 | 25/09 03:01Z, 4 locale | PUSH | T1 |
| K3 | ASA impression share US 4 tuần | 0/137 dòng 'artasy' | ASAIS | T2 |
| V2 | Review PAYWALL | 63/165; 1–2★ 33/44 | REVP + REVI | T2 |
| V4 | Review BUG | 18/165; Android 13/96 | REVP + REVI | T2 |
| V5 | Review tích cực | LIB 28, TOOL 20, RELAX 17 | REVP + REVI | T2 |
| V6 | Bảng màu bị khoá | 9 bài | REVP + REVI | T2 |

## Phụ lục B — Ký hiệu đường dẫn và lệnh tính lại

**Ký hiệu:** BM = products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_*_{iOS,Adr}_Q*_*.csv · SKU = …/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv · PRICE = …/Price History/AA_iosPriceHistory_US-GB-CA-AU-DE-FR-VN_20260925.csv · PP = products/AA/Raw Data/Product Performance Metrics/2026/AA_productPerf_{monthly,daily}_2026.csv · GA4C = products/AA/Raw Data/GA4/_cache/slim_*.csv.gz · GA4P = …/GA4/profile/ga4_profile_AA_20260514_20260917.csv · RET = …/GA4/adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv · UAC7 = …/GA4/adhoc/uac_window7_AA.csv · PAID = products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv · ASAK / ASAD / ASAIS = cùng thư mục, asa_api_keywords_…, asa_campaign_daily_usd_…, asa_impression_share_… · GADS = …/Paid Ads/Google Ads/google_ads_device_daily_7046230935_AA_2025-01-01_2026-09-25.csv · VER = …/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv · KWASC = …/ASO/App Store Connect/Keywords_iOS_ASC_2026-09-18.csv · PUSH = products/AA/Finalized/aso/_logs/ios-version-2.1.6_*_20260925.json · GRID = …/ASO/Keyword Rank/KeywordRank_iOS_AA+4rivals_2026-09-14.csv, brand grid 24/09 · LIST = …/ASO/Store Listing/StoreListing_iOS_AA+4rivals_49markets_2026-09-14.csv · ATM = Raw Data/Market Metrics/art/2026/AppTweak/_raw/metadata__<app>_<cc>.json · ATK = …/AppTweak/at_keywords_6744361460_gb-ca-au_2026-09-19_2026-09-25.csv · REVP = products/AA/Raw Data/UA/ASO/Reviews/play_reviews_2025-04-01_2026-09-16.csv · REVI = products/AA/Raw Data/Reviews/asc_reviews_AA_2025-04-01_2026-09-25.csv · REVC = Raw Data/Market Metrics/art/2026/Reviews/ · CFG = config/projects.json → projects.AA._note_markets · SCR = C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad/wave1

**Lệnh tính lại (chạy từ gốc repo, PYTHONIOENCODING=utf-8):**
- M3, M4, M26: `python scripts/extract_bm_period.py --product AA --all-markets --all-platforms --period 2025-09:2026-08 --format csv --out <SCR>/bm_12m.csv` rồi cộng theo `_market` và tháng.
- M6, M7, M22: `cd <SCR>/money && python pop.py` (kỳ B = 2026-03-01..05-31, C = 2026-06-01..08-31; tổng/92).
- M8, M11, M12: `cd <SCR>/money && python sku.py && python vn_gap.py` (groupby SubDuration trên SKU).
- M13, M14, C3, C4: `python -c "import pandas as pd;d=pd.read_csv('<PRICE>',encoding='utf-8-sig');print(d[['market','product_id','start_date','customer_price']])"`.
- M17, M19, G9, G10: `python -c "import pandas as pd;d=pd.read_csv('<PAID>');d['cc']=d.country_code.replace({'UK':'GB'});print(d[d.date.between('2025-09-01','2026-08-31')].groupby('cc').spend.sum())"`; G9 thêm `groupby(['campaign_name','cc'])`.
- M25: `python scripts/anomaly_scan.py --product AA --year 2026 --metric User_Organic`.
- A1–A3: `python -c "import pandas as pd;m=pd.read_csv('<PP monthly>');print(m[m.Market=='Total'].pivot(index='Month',columns='Platform',values='Onboarding CR1'))"`.
- A4, A7–A14, G5: `python <SCR>/cohort_funnel.py 20260823 20260917`; `python <SCR>/timing.py`; `python <SCR>/late.py`.
- A12: cộng `Số đơn` của BM `*_Adr_Q3_2026.csv` và `*_iOS_Q3_2026.csv` với Date 2026-08-23..2026-09-19.
- A16, G7, G8: `python -c "import pandas as pd;d=pd.read_csv('<RET>');g=d.groupby(['country','platform'])[['d1_users','coh_d1','d7_users','coh_d7']].sum();print(g.d7_users/g.coh_d7)"`.
- A17: `python -c "import pandas as pd;d=pd.read_csv('<GA4P>');print(d[d.dim.isin(['onboarding_flow','age'])].groupby(['dim','value']).users.sum())"`.
- G11: `python -c "import pandas as pd;k=pd.read_csv('<ATK>',encoding='utf-8-sig');f=k[k.keyword.str.contains('colo')&~k.keyword.str.contains('number')];print(f.groupby('country').monthly_searches.sum())"`.
- C1, C2, C5, C13: `python <SCR>/iaps.py us v` (đổi mã nước).
- C7, C8: đếm `has_developer_reply=='true'` trên REVP (dòng có text); đếm `reply_content` khác rỗng trên REVC/play_reviews_com.mwm.procolor_*.csv sau khi bỏ trùng review_id.
- C15, C19, C20: `python <SCR>/bm.py US 2025-10-01 2026-09-13` (đổi kỳ); `python <SCR>/bm.py ALL 2025-10-01 2026-09-13`.
- C16: `python -c "import pandas as pd;a=pd.read_csv('<ASAK>',encoding='utf-8-sig');print(a.groupby('keyword')[['spend','installs']].sum())"`.
- C21, C23: groupby `segments.device` trên GADS, 2026-05-14..2026-09-16, camp_country US.
- C22: `churn_d0_users / cohort` với device_cat = tablet trên UAC7.
- K1: tách `keywords` theo dấu phẩy trên KWASC, version 2.1.5. K2: đọc `locales.*.changes.keywords` trong PUSH. K3: lọc `searchTerm` chứa 'artasy' trên ASAIS.
- V2–V6: `python -c "import pandas as pd;d=pd.read_csv('<SCR>/voc/corpus_coded.csv');print(d.codes.str.contains('PAYWALL').sum(),d[d.rating<=2].codes.str.contains('PAYWALL').sum())"` (mã hoá trên 165 review có nội dung của REVP + REVI).

**Số đã bỏ hoặc sửa theo agent tính lại:** TikTok non_install 17,5 → 18,78 triệu; Số đơn BM Android 23/08–19/09 46 → 44 và bỏ tỉ lệ 61%; "VN không còn giảm" → tách Số đơn/ngày và ARPPU; "gói tháng tăng 2–3 lần" → 1,83–2,60×; mix ARPPU 85% → 82–85%; bỏ % và bội số trên người mua muộn; "CA rẻ nhất" → tách theo chiến dịch; "không nước nào giữ chân kém hơn US" → AU D1 thấp hơn; VN 84,6% → 11/13; tỉ trọng Power BI hạ xuống T3; "trả lời review gấp 12 lần" → 80,0% vs 51,0%; "ASA 100% vào tên đối thủ" → 449,46/809,25 USD; "không có dùng thử" → chỉ gói tuần.
