# Xếp tầng 7 thị trường (Mở rộng / Thử / Giữ) — Artasy, Q4/2026–Q1/2027

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-28 (bản sửa lần 2)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** strategic-consultant + ua-leader (Đợt 2, bước 2.6, quyết định D4; bản sửa lần 2 sau phản biện bản 1: một luật trả phí cho mọi ô, đủ các ô tháng 09, ngưỡng tầng suy từ chi phí phép thử, gộp GB/CA/AU nhất quán)
**Period so sánh:** tiền và đơn vị 06–08/2026 (báo cáo bán Apple + Google Play; Apple chỉ có từ 05/04/2026) · từng tháng 05–08/2026 · các ô quảng cáo 08–26/09/2026 so với nền 26/08–07/09 (US) và 25/08–21/09 (GB/CA/AU), chỉnh theo nhóm nước không chi · 12 tháng 09/2025–08/2026 chỉ cho US/VN/DE/FR (BM) · PoP liền kỳ không dùng để xếp tầng (chỉ một phép trước/sau: 01/06–03/08 so 09/08–21/09, H3) · YoY không dùng (AA ra mắt 04/2025)
**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-04..09.csv (tới 26/09); products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Earnings_*.csv; products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_* (qua scripts/extract_bm_period.py); Raw Data/FX/{usdvnd,gbpusd,cadusd,audusd,eurusd}_daily.csv; products/AA/Raw Data/UA/Paid Ads/Cleaned/{paid_ads_AA_all_cleaned.csv (tới 27/09), asa_adgroup_daily_usd_AA_2025-06-01_2026-09-27.csv}; products/AA/Raw Data/UA/Paid Ads/Google Ads/google_ads_change_history_7046230935_AA_2026-08-30_2026-09-27.csv; products/AA/Raw Data/UA/ASO/App Store Connect/Impression/Impression_iOS_StoreSearch_api_ongoing_2026-06-23_latest.csv; products/AA/Raw Data/GA4/adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv; products/AA/Finalized/aso/_logs/*_20260925.json; Raw Data/Market Metrics/art/2026/AppTweak/at_kw_volume_bulk_*; Raw Data/Social Data/google_trends/gt_interest_over_time.csv; sổ dữ kiện chung 28/09 (mã FB, LF, U); R1 bản 4, R3 bản 2, R5 bản 2, R7 bản 2
**Scope:** US, GB, CA, AU, VN, DE, FR × iOS + Android; PH/MX/ID chỉ tham khảo. VND. Tiền theo nước = tiền nhận về sau phí store: Apple Σ `Units` × `Developer Proceeds` (dòng IAY), Google Σ `Amount (Merchant Currency)`; quy đổi theo tỉ giá ngày (19/08 lấy ngày trước). Mẫu số tỉ trọng = BM `IAP` 06–08 (404.855.943; `Admob` không tách nước). Đơn mới = `Units` IAY có `Subscription` = New; lượt tải đầu = 1F. Tầng bằng chứng: T1 bản ghi store/cấu hình · T2 quan sát từ chỉ số (BM, GA4, file chi gộp) · T3 bên thứ ba · T4 suy luận/mô hình. Ô dưới 30 sự kiện ghi số tuyệt đối.
**Báo cáo đi kèm:** R1 `products/AA/Reports/Research/all/2026/09/all_research_all_20260925_user-behavior-money-map_2025-09_2026-08.md` (bản 4; sở hữu luật dừng chi, Comp, lịch đo US iOS) · R3 `…/Competitors/all/2026/09/all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md` (giá, paywall) · R5 `…/Research/all/2026/09/all_research_personas_20260926_artasy-personas-anti-personas_2026-05_2026-09.md` · R7 `…/UA/all/2026/09/all_aso_all_20260926_keyword-brandterm-competitor_2026-08_2026-09.md` (từ khoá, trang, lịch 2.1.6).

## 0. Chốt

- **Tầng (D4):** Mở rộng chưa có; Thử: US, GB+CA+AU; Giữ: VN, DE, FR. Tầng không cấp, không miễn chi trả phí.
- **Tình hình:** IAP 06–08 (T1): US 62,41%; GB+CA+AU 11,82%, không chi trả phí từ 13/05; DE 1,88%; VN 1,67%; FR 0,90%.
- **Nguyên nhân chính:** quảng cáo mạng xã hội tháng 09 mua lượt tải iPhone: 29–91 nghìn/lượt tăng thêm, trần iPhone ≈4 nghìn.
- **Cần quyết:** (1) duyệt tầng; (2) trần nước × thiết bị cho mọi ô trả phí; (3) có thử iPad 5 triệu không (khuyến nghị: không).
- **Rủi ro lớn nhất:** ô ngắn ngoài luật lặp lại: 08–27/09 chi 66,6 triệu, phần tăng thêm trị giá ≈4,6 triệu.

## 1. Executive Summary

**Luật xếp tầng (khai trước khi chấm, áp như nhau cho mọi đơn vị):**

| Tiêu chí | Đo bằng | Ngưỡng | Căn cứ |
|---|---|---|---|
| V — đủ lớn để một phép thử hoàn vốn | tiền nhận về 06–08 của đơn vị (Apple + Google Play, T1) | ≥ 32,1 triệu/quý | phép thử trả phí đọc được cần ≈4,0 triệu chưa Thuế, làm tròn lên 5 triệu (R2); hoàn vốn trong một quý ở mức tăng +17%, cận trên của tiền / lượt tải đầu sau lần đổi paywall 07/09 (P2), tức giả định có lợi cho phép thử. Mọi ngưỡng trong 7,6–47,9 triệu cho cùng kết quả |
| M — đọc được trong quý | đơn mới iOS 06–08 của đơn vị (T1) | ≥ 30 | luật n ≥ 30 |
| L — đòn bẩy đã chứng minh | kênh trả phí: cận trên 95% CPI trên lượt tải đầu tăng thêm ≤ trần đúng nước × thiết bị (Bảng 2), ở ≥ 100 lượt · sản phẩm, giá, trang: ≥ 2 lần đổi cùng chiều trên tiền / lượt tải đầu, tách được khỏi thay đổi chung toàn app | có / chưa | chặn mở rộng chỉ theo tỉ trọng doanh thu hoặc CPI nền tảng tự báo |

**Đơn vị** = nhóm nước nhận cùng một bộ việc: GB, CA, AU nhận chung 2.1.6 (en-GB/en-CA/en-AU), promo text 25/09 và đợt 22/09 nên là một đơn vị; VN, DE, FR khác ngôn ngữ trang nên tách. **Mở rộng** = V + M + L: thêm tiền và người ở đúng đòn bẩy đã chứng minh. **Thử** = V + M, chưa L: được mở phép thử trả phí có trần ≤ 5 triệu, luật dừng khai trước. **Giữ** = thiếu V hoặc M: không mở phép thử trả phí; việc gần 0 đồng (từ khoá, bản địa hoá, sửa giá) vẫn làm theo R7, R3. **Không tầng nào cấp hay miễn chi trả phí:** mọi ô, mới hay đang chạy, ở mọi nước, theo luật dừng R1 #1 với trần Bảng 2.

| Đơn vị | Tầng | Tiền 06–08, triệu (% IAP) | Đơn mới iOS | L | Mức tăng để phép thử 5 triệu hoàn vốn trong quý | Q4 được làm |
|---|---|---:|---:|---|---:|---|
| US | **Thử** | 252,66 (62,41%) | 338 | chưa: ẩn gói tuần không đổi đơn mới / lượt tải đầu (X2); đổi paywall 07/09 chưa tách khỏi nền (P2); Comp chưa đo (X4) | 2,2% | R1 #3 đo Comp 19/10–15/11; ô khác theo R1 #1 + Bảng 2 |
| GB+CA+AU | **Thử** | 47,86 (11,82%) | 55 | chưa: ba đợt quảng cáo tháng 09 đều trên trần (Bảng 3); tăng chuyển đổi sau hạ giá 08 không tách khỏi US (P1) | 11,4% | 2.1.6 (R7 #1); trang ưu tiên iPad (#4); phép thử iPad chỉ khi Leader duyệt (#5) |
| DE | Giữ | 7,62 (1,88%) | 10 | chưa | 71,5% | R7 #1, #7; không phép thử trả phí |
| VN | Giữ | 6,74 (1,67%) | 35 | chưa | 80,8% | R7 #1, #7; giá theo R3 |
| FR | Giữ | 3,63 (0,90%) | 4 | chưa | 150% | R7 #1 |

Độ vững: (a) tách GB, CA, AU thì 23,42 / 15,71 / 8,73 triệu đều < 32,1, cả ba về Giữ và US là đơn vị Thử duy nhất; không cách chấm nhất quán nào cho "GB+CA Thử, AU Giữ" như bản 1. (b) Theo từng tháng 05–08, nhịp quý của GB+CA+AU 36,3–58,5 triệu, của DE, VN, FR ≤ 9,0 triệu. (c) Hoàn vốn trong một quý: tầng giữ nguyên với mọi mức tăng giả định trên 11,4% đến 71,5%; ở mức +17%: giữ nguyên với thời gian hoàn vốn 1–4 quý. PH, MX, ID (tham khảo): 2.758 · 5.103 · 1.689 VND/lượt tải đầu iOS (X10) → Giữ.

| Priority | Market × Platform | Vấn đề | Root cause (tầng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|---|
| P1 | US, GB, CA, AU × iOS (Meta, TikTok) | 08–27/09 các ô mạng xã hội chi 66,6 triệu; phần tăng thêm store thấy trị giá ≈4,6 triệu ở d = 1 (Bảng 3) | Quảng cáo mang về lượt tải iPhone: 71–100% phần tăng thêm (T1 đếm, T4 gán); lượt tải iPhone trả phí chuyển đổi ≈1,0% [0,25–2,24%] so với iPad 2,43% (E6) | Cổng mở ô: brief ghi trần nước × thiết bị và luật R1 #1, trần chi ngày đặt trên tài khoản (#1); tắt 4 ô Meta 22/9 còn chạy (#2) | 0 ô mới thiếu brief; chi ô mạng xã hội US/Anglo = 0 khi chưa qua cổng |
| P2 | GB, CA, AU × iOS | 11,82% IAP, không chi trả phí 13/05–21/09; iPad 89% lượt tải đầu, 97% tiền nhận về (Bảng 2) | Tiền đến từ iPad organic; tác động trang và từ khoá lên lượt tải chưa đo được: MDE 4 tuần ≈38% (N1) | 2.1.6 (R7 #1); trang ưu tiên iPad cho en-GB/en-CA/en-AU (#4) | R7 đọc hạng từ khoá; R6 đọc tiền theo quý (3.7) |
| P2 | US × iOS | 62,41% IAP; lỗ 06–08 ở cả hai cách tính (X9) | Chưa đòn bẩy nào qua L (bảng tầng) | Theo R1 #3; gắn nguồn AdServices trước 12/10 (#3) | ≥ 414 lượt cài Comp có nguồn trong 19/10–15/11 |
| P3 | DE, FR × iOS | 1,88% · 0,90%; đơn mới / lượt tải đầu DE+FR 0,84% so với 2,23% nhóm còn lại (X6) | Chưa quyết được: sau hạ giá 09/08, DE 0,92% → 1,05% (5/477; H4) | R7 #1 (gỡ tên đối thủ, duyệt bản ngữ), R7 #7 (Play DE); không phép thử trả phí | tiền quý ≥ 32,1 triệu và ≥ 30 đơn mới → xét Thử |
| P3 | VN × iOS + Android | 1,67%; chuyển đổi ngang GB+CA+AU (1,99% so với 2,06%; X6) nhưng 3.762 VND/lượt tải đầu | Giá VN bằng 16–38% giá US (R3); trần iPad VN 4.018 < CPI Meta VN 05/2026 10.321 (C1) | R7 #1 (vi), R7 #7 (Play VN); giá theo R3 | như DE |

### Hành động hợp nhất (xếp theo tiền; không cộng các dòng)

| # | Priority | Market × Platform | Action | Metric + ngưỡng | Tác động (tầng) | Owner | Thời điểm |
|---|:---:|---|---|---|---|---|---|
| 1 | P1 | 7 nước × mọi kênh trả phí | Cổng mở ô: brief ghi trần nước × thiết bị (Bảng 2) và luật R1 #1; trần chi ngày đặt trên tài khoản quảng cáo; thiếu brief thì không mở. Đề nghị R1 #1 đổi trần bình quân sang trần theo thiết bị | 0 ô thiếu brief; cảnh báo khi có ô mạng xã hội US/Anglo mới hoặc chi US ngoài Comp > 0 | Chưa ước được: phụ thuộc số ô định mở. Mốc: 08–27/09 các ô không qua cổng chi 66,6 triệu cho ≈4,6 triệu giá trị (T2 chi, T4 giá trị) | User Acquisition - DuongPA; Leader MKT - LuongTD duyệt | từ 29/09 |
| 2 | P1 | US, GB, CA (+ SG) × Meta iOS | Tắt 4 ô Meta 22/9 còn ACTIVE ngày 28/09 (US, UK, CA, SG) theo luật R1 #1: cả 4 có cận dưới 95% CPI 22–27/09 trên trần (S4) | Chi = 0 | ≈1,09 triệu/ngày gồm Thuế tránh được; giá trị mất ≤ 0,15 triệu/ngày (Bảng 3, E5) | User Acquisition - DuongPA | 29/09 |
| 3 | P2 | US × iOS | Gắn token AdServices vào giao dịch cho R1 #3; chưa gắn được thì R1 dừng Comp 16/11 theo tiên nghiệm | ≥ 414 lượt cài Comp có nguồn (≈88% của 473) → dừng nhầm ≤ 10,7% (X4) | 0 trong R6; Comp +23 đến +29 triệu theo R1 (T4) | Product Owner - DucND (R1 #3: UA + Product) | ≤ 12/10 |
| 4 | P2 | GB, CA, AU × iOS | Trang ưu tiên iPad: ảnh iPad đứng đầu và CPP 'iPad + Apple Pencil' cho en-GB/en-CA/en-AU (mở rộng R7 #6; không chạm trang US) | Tỉ lệ cài / lượt hiển thị CPP so với trang mặc định theo luật R7 #6; ≈262 lượt hiển thị tìm kiếm/ngày (N2) → ≈7 tuần cho 6.500 lượt mỗi nhánh | Chưa ước được: trên đĩa không có số nối trang với lượt tải của AA (T4) | Product Marketing Manager - TamKTM | nháp 10/2026; lên sau 2.1.6 |
| 5 | P2 | GB, CA, AU × Meta iOS | Cần quyết 3: phương án C, thử nhắm iPad 5 triệu/28 ngày. Khuyến nghị không chạy trong Q4 | Nếu chạy: dừng khi cận dưới 95% CPI trên lượt tải iPad tăng thêm > 14.193; đạt khi cận trên ≤ 14.193 | −4,9 triệu nếu bác (khả năng cao, T4); ≈0 hoặc dương nếu đạt | Leader MKT - LuongTD quyết; User Acquisition - DuongPA chạy | nếu duyệt: 2.1.6 lên + 14 ngày, xong trước 23/11 |

#2 và #3 là thực thi luật của R1, không phải quyết định mới của R6. Việc P3 (DE, VN, FR) thuộc R7, R3 và không cần quyết thêm.

## 2. Bảng số

### Bảng 1 — Tiền theo đơn vị (triệu VND; T1 báo cáo store trừ khi ghi khác)

| Đơn vị | 06–08 iOS / Android | % IAP 06–08 | % IAP theo tháng 05 · 06 · 07 · 08 | Re 12 tháng 09/2025–08/2026 (BM, T2) | Lượt tải đầu iOS · đơn mới 06–08 | Tiền / lượt tải đầu iOS (VND) |
|---|---|---:|---|---|---|---:|
| US | 238,09 / 14,56 | 62,41% | 68,11 · 64,55 · 65,33 · 57,76 | 551,53 (65,25%) | 15.403 · 338 | 15.457 |
| GB | 22,26 / 1,16 | 5,79% | 3,76 · 6,53 · 4,43 · 6,42 | không đo được trước 05/04 (U-29) | 1.606 · 31 | 13.860 |
| CA | 11,26 / 4,44 | 3,88% | 3,42 · 3,93 · 4,02 · 3,70 | như GB | 854 · 14 | 13.190 |
| AU | 8,73 / 0 | 2,16% | 3,60 · 1,12 · 1,71 · 3,48 | như GB | 539 · 10 | 16.190 |
| **GB+CA+AU** | 42,25 / 5,61 | **11,82%** | 10,78 · 11,58 · 10,16 · 13,60 | — | 2.999 · 55 | 14.088 |
| DE | 6,12 / 1,50 | 1,88% | 2,56 · 1,34 · 2,16 · 2,10 | 16,56 (1,96%) | 1.104 · 10 | 5.543 |
| VN | 5,88 / 0,86 | 1,67% | 1,39 · 2,40 · 1,66 · 1,03 | 17,78 (2,10%) | 1.563 · 35 | 3.762 |
| FR | 2,47 / 1,16 | 0,90% | 0,47 · 0,59 · 0,76 · 1,29 | 9,88 (1,17%) | 914 · 4 | 2.699 |
| **7 nước** | 294,81 / 23,70 | 78,67% | — | — | — | — |

Mẫu số: BM `IAP` theo tháng 112,11 · 125,42 · 136,03 · 143,41 triệu (V1). BM US iOS `IAP` khớp báo cáo Apple trong 0,2% mỗi tháng (X1). Power BI trong config (12 tháng tới 08/09): GB 5,1%, CA 3,4%, AU 2,3% (T2, ghi chú khai thị trường 25/09). Tiền / lượt tải đầu là tỉ lệ dòng chảy (gồm gia hạn), không phải cohort.

### Bảng 2 — Theo nước × thiết bị, 06–08/2026 (báo cáo bán Apple; đếm T1, trần T4)

| Đơn vị | Lượt tải đầu iPad · iPhone | Đơn mới iPad · iPhone (tỉ lệ [95%]) | Tiền / lượt tải đầu iPad · iPhone (VND) | Trần d = 1 iPad · iPhone (VND) |
|---|---|---|---|---|
| US | 13.353 · 2.031 | 324 (2,43% [2,18–2,70]) · 14 (0,69% [0,41–1,15]) | 17.169 · 4.349 | 15.751 · 3.990 (n<30; ≈2.400–6.700) |
| GB+CA+AU | 2.655 · 339 | 52 (1,96% [1,50–2,56]) · 3 | 15.470 · 3.471 | 14.193 · n<30 |
| … GB · CA · AU, iPad | 1.423 · 744 · 488 | 28 · 14 · 10 | 14.922 · 14.936 · 17.882 | 13.690 · 13.703 · 16.405 (n<30) |
| VN | 1.157 · 405 | 31 (2,68% [1,89–3,78]) · 4 | 4.380 · 2.006 | 4.018 · n<30 |
| DE | 1.030 · 73 | 10 · 0 | 5.942 · 0 | 5.451 (n<30) · — |
| FR | 771 · 143 | 4 · 0 | 3.200 · 0 | 2.936 (n<30) · — |

Trần = tiền nhận về / lượt tải đầu / 1,09 (Thuế), công thức R1 MK1; d = 1 là cận trên (mọi lượt tăng thêm có giá trị như lượt organic cùng thiết bị). Cách dùng cho cổng #1: ô có nước × thiết bị dưới 30 đơn mới dùng đơn vị gộp; ô mang về iPhone dùng trần iPhone US 3.990 làm cận trên. 7 nước: iPad chiếm 86,4% lượt tải đầu, 95,2% đơn mới và 96,3% tiền nhận về iOS (U3). Giữ chân iOS không qua UAC, US+GB+CA+AU (GA4, T2): D1 iPhone 17,9% so với iPad 24,8% (0,72 lần), D7 3,1% so với 4,1% (0,74 lần), trong khi chuyển đổi iPhone chỉ bằng 0,31 lần iPad (U4).

### Bảng 3 — Các ô quảng cáo mạng xã hội tháng 09: chi, lượt cài tự báo, lượt tải đầu tăng thêm theo store

| Ô (ngày đọc) | Chi chưa Thuế trong cửa sổ, VND (T2) | Lượt cài tự báo | Tăng thêm iPhone · iPad (±95%) | Tổng [95%] | CPI trên lượt tải đầu tăng thêm [95%] | Giá trị ở d = 1 / chi gồm Thuế |
|---|---:|---:|---|---|---|---|
| E1 Meta `US_AA_anhdm_8/9` (08–11/09) | 9.769.946 | 166 | +274 ± 36 · +59 ± 48 | +332 [273; 392] | 29.403 [24.926–35.840] | 2,20 triệu / 21% |
| E2 TikTok `US_AA_reach_anhdm_8/9` (12–13/09; mục tiêu reach) | 2.888.733 (5.839.987 cả ô) | 0 | −10 ± 11 · +23 ± 33 | +13 [−22; +48] | không phân biệt được với 0 | — |
| E3 TikTok `US_AA_ios_anhdm_16/9` (16–21/09) | 36.047.140 | 261 | +394 ± 45 · +0 ± 56 | +394 [323; 466] | 91.416 [77.333–111.769] | 1,72 triệu / 4% |
| E5a đợt 22/9 GB+CA+AU, Meta + TikTok iOS (22–26/09) | 6.145.593 (7.346.299 tới 27/09) | 67 | +73 ± 19 · +30 ± 25 | +103 [72; 134] | 59.519 [45.724–85.234] | 0,72 triệu / 11% |
| E5b đợt 22/9 US, Meta + TikTok iOS (22–26/09) | 3.589.931 (4.752.082 tới 27/09) | 49 | −6 ± 23 · −22 ± 48 | −28 [−81; +25] | ≥ 140.942 | ≈0 |
| **Tổng 08–27/09** (gồm `Global_AA_anhdm_17/9` 1.633.141 và SG 22/9 1.208.329) | 66.596.924 | — | — | — | — | ≈4,64 triệu (E1 + E3 + E5a) ≈ 6% |

Tăng thêm = thực − nền × hệ số của nhóm nước không có chi tháng 09 (cùng thiết bị, cùng cửa sổ); nền US 26/08–07/09 (trước đổi paywall 07/09, không ảnh hưởng lượt tải đầu), nền GB/CA/AU 25/08–21/09 (không chi từ 13/05). Giá trị = lượt tăng thêm × tiền / lượt tải đầu cùng thiết bị (Bảng 2). Gán phần tăng thêm cho ô là T4 (trùng ngày chi). Ô US khác tháng 09: ASA chỉ còn nhóm Comp (thuộc R1 #3), ngừng chi 26–27/09 (S2); Google iOS `US_AA_ios_anhdm_17/8` chi 5,93 triệu tới 24/09, chuyển PAUSED 24/09 (S3).

### Bảng 4 — Dư địa (T3; đầu vào thứ tự việc của R7, không vào luật tầng)

| Nước | Trends: 52 tuần gần nhất so 52 tuần trước · chỉ số tháng 12 | Từ bản địa, độ phổ biến AppTweak iOS (5–100) | Hiện diện AA (R7) |
|---|---|---|---|
| US | 'coloring book' +2,9% · 1,45 | 'coloring' 61 | vắng 'coloring', 'coloring book' |
| GB | +4,5% · 1,69 | 'colouring' 57 | 'colouring' vắng |
| CA | +5,5% · 1,64 | 'colouring' 51 | 'colouring' #180 |
| AU | −1,0% · 1,42 | 'colouring' 51, 'colour by number' 63 | 'colouring' #122 |
| DE | 'malbuch' −4,8% · 1,49 | 'malen nach zahlen' 64, 'ausmalen' 52 | 'malbuch' #95 dù có trong tên |
| FR | 'coloriage' +2,6% · 1,23 | 'coloriage' 67 | 'coloriage' vắng dù có trong tên |
| VN | 'tô màu' −12,6% · 1,10 | 'tô màu' 63 | 'tô màu' ngoài top 10 |

Trends đo nhu cầu web; mùa lễ phía store chưa kiểm (U-19). Dư địa không vào luật tầng vì việc từ khoá gần 0 đồng đã mở cho mọi nước qua R7 #1; dư địa chỉ quyết thứ tự việc trong R7.

## 3. Detail

### 3.1 Chấm luật — đọc thế nào

- **US vào Thử, không vào Mở rộng.** V, M đạt xa ngưỡng. L chưa: ẩn gói tuần 24/07 không làm giảm đơn mới / lượt tải đầu (2,51% → 2,58%; X2); đổi paywall 07/09 (yearly_offer thay gói năm) đưa đơn mới / 1.000 lượt tải đầu 25,8 → 30,4 nhưng tổng chưa khác nền (p ≈ 0,24) và dấu giá trị ròng chưa rõ (−12,9% đến +7,6%; P2); Comp chưa đo (X4). "Thử" ở US không có nghĩa giữ mức chi: 26–27/09 US không còn chi ngoài đợt 22/9 (S2, S3).
- **GB+CA+AU vào Thử như một đơn vị.** 11,82% IAP, không chi trả phí 13/05–21/09, 55 đơn mới/quý. Chưa L: ba đợt tháng 09 đều trên trần (Bảng 3); đơn mới / lượt tải đầu tăng 1,41% → 3,17% sau đợt hạ giá gói năm 04–09/08, nhưng US cùng kỳ cũng tăng 1,97% → 3,04%, phần riêng của nhóm OR 1,47 [0,88–2,47], p = 0,14 (P1).
- **DE, VN, FR vào Giữ vì V:** một phép thử 5 triệu chỉ hoàn vốn trong quý nếu tiền tăng 71,5% (DE), 80,8% (VN), 150% (FR). VN đạt M (35) và chuyển đổi ngang GB+CA+AU, nhưng giá VN chỉ 16–38% giá US nên mỗi lượt tải mang 3.762 VND.
- **Giữ không khoá việc gần 0 đồng:** gỡ tên đối thủ và từ bản địa de-DE/fr-FR/vi (R7 #1), Play VN/DE (R7 #7), sửa giá (R3) vẫn làm; điều kiện lên tầng ở 3.7.

### 3.2 Tháng 09: quảng cáo mạng xã hội mua gì

- **Tín hiệu (T1 đếm):** ba lần đo được phần tăng thêm đều nghiêng về iPhone: 82% (E1), 100% (E3), 71% (E5a). Ô US của đợt 22/9 không thấy tăng (−28 [−81; +25]).
- **Cơ chế:** lượt tải iPhone mang 4.349 VND (US), 3.471 (GB+CA+AU) vì chuyển đổi bằng ≈0,3 lần iPad (Bảng 2). CPI trên lượt tải tăng thêm 29–91 nghìn gấp 7–23 lần trần iPhone US; kể cả coi mọi lượt tăng thêm là iPad, E3 vẫn gấp 5,8 lần trần iPad US 15.751 và E5a gấp 4,2 lần trần iPad gộp 14.193.
- **Đo trực tiếp, không qua giả định giá trị (E6):** US 08–26/09 có 9 đơn mới trên iPhone, kỳ vọng 2,5 nếu không có quảng cáo (tỉ lệ 06–08 × 1,18 theo đổi paywall), tức +6,5 [1,7; 14,6] cho ≈652 lượt tải iPhone tăng thêm: ≈1,0% [0,25–2,24%]. Mỗi đơn mới tăng thêm tốn 8,7 triệu [3,9–34,3] gồm Thuế so với giá trị 0,60–0,81 triệu (X5): thua ≥ 4,8 lần ngay ở cận có lợi nhất. n = 9 đơn nên chỉ dùng cận.
- **Rò sang iPad:** lượt tải lại iPad (3F) sau chỉnh đối chứng +3 ± 21 (E1), +11 ± 25 (E3): không thấy. Lượt tải đầu iPad tăng ở E1 (+59) và E5a (+30) đã tính vào giá trị.
- **Ô US đang chạy:** mức 06–08 (ASA 171,9 triệu gồm Brand, High Diff, Discovery) không còn chạy: ASA US chỉ còn nhóm Comp từ 26/07 và ngừng chi 26–27/09 (S2); Google iOS 17/8 chuyển PAUSED 24/09 (S3, T1). Ô US còn chi 26–27/09 là Meta và TikTok 22/9 (#2).
- **Hệ quả cho tầng:** chưa kênh trả phí nào của AA qua L ở nước nào. Kể cả khi iPhone chuyển đổi lên ngang mức giữ chân (0,72 lần iPad), trần iPhone US ≈9.500 vẫn dưới CPI thấp nhất tháng 09 (29.403).

### 3.3 Phương án danh mục (mốc so = kế hoạch R1 bản 4 + R7 bản 2 + trạng thái 28/09, mọi ô 22/9 tắt theo R1 #1)

| # | Phương án | Ưu | Nhược, rủi ro | Tác động 90 ngày so với mốc (tầng) | Chi phí | Bác bỏ khi |
|---|---|---|---|---|---|---|
| A | Chỉ theo kế hoạch R1, R7; R6 thêm cổng mở ô (#1) | Đơn giản; chặn lặp tháng 09 | Không dùng tín hiệu iPad; không học gì về Anglo | 0 (là mốc) | 0 | Có ô qua trần Bảng 2 ở ≥ 100 lượt |
| **B** | **A + trang ưu tiên iPad cho GB+CA+AU (#4)** | Dùng dữ kiện bất đối xứng: iPad 89% lượt tải đầu, 97% tiền Anglo; ≈0 tiền; không chạm US | Tác động chưa đọc được bằng lượt tải (MDE 38%); phụ thuộc lịch R7 | Chưa ước được: không có số nối trang với lượt tải của AA (T4) | ≈1–2 ngày công thiết kế | R7 #6: CPP không hơn trang mặc định |
| C | B + thử Meta iOS nhắm iPad ở GB+CA+AU, 5 triệu/28 ngày (H2) | Kiểm trực tiếp U-26; bác rõ khi CPI ≥ 4 lần trần | Tháng 09 Anglo 59.519/lượt tăng thêm (4,2 lần trần iPad); mùa lễ đẩy giá; trùng 2.1.6 | −4,9 triệu nếu bác (khả năng cao, T4); ≈0 hoặc dương nếu đạt | 5,45 triệu gồm Thuế + 1 ngày công | Cận dưới 95% CPI trên lượt tải iPad tăng thêm > 14.193 |
| D | A + đẩy DE/FR ngoài R7 (ảnh bản địa, Play DE/FR) | Giao diện Đức, Pháp có từ 1.2.6 | DE+FR 11,25 triệu/quý, 14 đơn mới/quý: không đọc được bằng tiền; chuyển đổi thấp chưa rõ vì giá hay ngôn ngữ (H4) | Chưa ước được (T4) | Dịch, thiết kế: chưa có báo giá | R7 D+28: từ bản địa không vào Top 50 |
| E | A + VN làm phòng thử creative/onboarding (Meta VN 3–5 triệu) | CPI Meta VN 10.321, thấp nhất nhóm | Giá trị ở d = 1 chỉ ≈39% chi gồm Thuế kể cả toàn iPad; khó chuyển kết quả sang US | −2,0 đến −3,3 triệu (T4); giá trị học chưa ước được | 3–5 triệu | Không có cửa sổ US để lặp lại trước 01/2027 |
| F | A + sản phẩm: tăng chuyển đổi iPhone ở paywall (chủ: R3) | Khoảng hụt iPhone nằm ở bước trả tiền (H5) | Kể cả đạt, trần iPhone US ≈9.500 < 29.403: không mở lại quảng cáo mạng xã hội | ≤ +13,7 triệu/quý nếu iPhone US + Anglo lên ngang giữ chân (cận trên, T4) | Công Product, chưa ước | R3 đo không thấy khoảng hụt ở bước trả tiền |
| G | A + Android GB/CA/AU sau khi R1 #4 bác lỗi luồng thanh toán | Lake, Pigment, Infinity chỉ có iOS; 30/107 bài tìm app trên Reddit nhắc Android (X7, T3) | Android Anglo 06–08 chỉ 5,61 triệu; bấm → trả Android 2,83% so với iOS 18,66% (X8) | Chưa ước được | 0 tới khi R1 #4 có kết quả | R1 #4 thấy lỗi luồng → sửa trước |

**Khuyến nghị: B** (độ tin trung bình về hướng, thấp về độ lớn). Chênh tiền 90 ngày giữa A, B, D, F, G chưa ước được, nên lý do chọn không tính bằng tiền: B là phương án duy nhất dùng đúng dữ kiện tiền Anglo nằm ở iPad organic mà không chi tiền và không chạm lịch US. **Không chạy C trong Q4** (độ tin trung bình): ba đợt tháng 09 cùng chiều, C chỉ bác chắc được (dừng 87% khi CPI thật gấp 4 lần trần) còn muốn "đạt" phải có CPI ≤ 0,68 lần trần (H2). F chuyển R3 làm đầu vào. Giả định: (1) lượt tải iPhone trả phí chuyển đổi ≈1% (E6, T1 đếm / T4 gán, 9 đơn); (2) 2.1.6 lên ≈03–07/10 (R7); (3) lịch đo US của R1 chạy đúng. Sai (1) theo hướng ≥ 2,24% → xét lại C; sai (2) → #4 dời theo ngày 2.1.6 lên.

### 3.4 Giả thuyết và phép thử (chỉ giữ phép thử bác được trên nền hiện tại)

| # | Giả thuyết | Nền và chỉ số (mẫu số) | Ngưỡng khai trước · lực | Cửa sổ | Kết luận hiện tại |
|---|---|---|---|---|---|
| H1 | 2.1.6 tăng lượt tải organic GB+CA+AU | Lượt tải đầu iOS / 4 tuần 777–1.027 (06/04–20/09), chỉnh theo nhóm nước không chi | MDE ≈ +38% (4 tuần so 4 tuần, 80% lực, 5% hai phía; SD log 0,115 trên 17 cửa sổ; N1) | D0 = ngày 2.1.6 lên | Chưa quyết được bằng lượt tải nếu tác động < 38%. Bước rẻ nhất: hạng từ khoá của R7 (D+28). R6 không dùng H1 để đổi tầng |
| H2 | Lượt cài Meta nhắm iPad có giá trị như iPad organic (U-26) | Lượt tải đầu iPad GB+CA+AU ≈808/4 tuần, SD ≈93 | Dừng: cận dưới 95% CPI trên lượt tải iPad tăng thêm > 14.193 (tăng thêm < 202). Đạt: cận trên ≤ 14.193 (tăng thêm ≥ 566). CPI thật = trần: dừng nhầm 2,5%; gấp 4 lần trần: dừng 87% | 28 ngày từ 2.1.6 lên + 14 ngày, trước 23/11; không chạm US | Chỉ chạy nếu Leader duyệt C; giá trị bằng đơn mới không đọc được (≈8–11 đơn kỳ vọng < 30) |
| H3 | Anglo phản ứng với giá riêng, ngoài thay đổi chung | Đơn mới / lượt tải đầu 01/06–03/08 so 09/08–21/09: GB+CA+AU 1,41% → 3,17%, US 1,97% → 3,04% | Phần riêng OR 1,47 [0,88–2,47]; lần đổi thứ 2 (ưu đãi GB 15,99 từ 23/09, CA/AU 28,99 từ 26/09; P3) chỉ thấy được nếu ≥ ×1,9 trong 8 tuần | 27/09–21/11, trước BFCM | Chưa quyết được; cấu hình giá thuộc R3, R6 chỉ đọc cho L |
| H4 | DE/FR chuyển đổi thấp vì giá | DE sau hạ gói năm 49,99 → 34,99 EUR (09/08): 8/866 → 5/477 (p = 0,78; P4) | Cần ≥ 30 đơn mới mỗi phía: ở nhịp ≈10/quý là ≈9 tháng | — | Không quyết được trong 90 ngày. Bước rẻ nhất: ghi ngôn ngữ giao diện trong app để tách giả thuyết ngôn ngữ (U-14) |
| H5 | iPhone hụt ở bước trả tiền, không ở giữ chân | D1, D7 iPhone 0,72–0,74 lần iPad; chuyển đổi 0,31 lần (U4) | Thuộc R3 (paywall) | — | Nếu đúng và sửa hết: trần iPhone US ≈9.500, vẫn dưới mọi CPI tháng 09 |

### 3.5 Bản ghi đã triển khai (T1) và quan sát

| Action | Triển khai | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|
| Google iOS `US_AA_ios_anhdm_17/8`: ENABLED → PAUSED | 24/09/2026 09:36 | lịch sử thay đổi Google Ads (google_ads_change_history_…_2026-08-30_2026-09-27.csv) | Chi 0 từ 25/09 | 5,93 triệu tới 24/09 |
| 5 ô TikTok 22/9 tắt (4 ô 28/09 07:43, AU 25/09); Meta AU không chạy; Meta US/UK/CA/SG ACTIVE, ngân sách 400/200/200/200 nghìn/ngày | 25–28/09 | trạng thái cấu hình đọc 28/09 (LF-03) | Bảng 3 | #2 |
| Promo text en-GB/en-CA/en-AU/fr-CA trên 2.1.5 | 25/09/2026 03:01 UTC | products/AA/Finalized/aso/_logs/ios-promo-2.1.5_*_20260925.json | Chưa đo | — |
| Tên, subtitle, ô keyword, mô tả 4 locale ghi vào 2.1.6 | 25/09/2026 | …/_logs/ios-version-2.1.6_*_20260925.json | Chưa lên store (28/09 vẫn 2.1.5) | R7 #1: nộp ≤ 02/10 |

**Quan sát, không phải hành động (T2):** ASA US chỉ còn nhóm Comp từ 26/07, ngừng chi 26–27/09; giá gói năm ngoài US hạ 04–09/08 (GB 54,99 → 29,99 GBP, AU 99,99 → 56,99 AUD, DE 49,99 → 34,99 EUR, CA 59,99 → 55,99 CAD; P5); ưu đãi năm đầu GB 15,99 GBP từ 23/09, CA/AU 28,99 từ 26/09 (P3). Đối chiếu ô Δ ≥ 15% (H3): trùng hạ giá 04–09/08 và yearly_offer; US cùng kỳ có đổi paywall 07/09; không có thao tác nào khác ghi nhận.

### 3.6 Lịch và phụ thuộc

| Mốc | Việc | Báo cáo sở hữu | Ràng buộc |
|---|---|---|---|
| 29/09 | #1 cổng mở ô; #2 tắt 4 ô Meta 22/9 | R6 / R1 #1 | — |
| ≤ 02/10 → ≈ 03–07/10 | Nộp và lên 2.1.6 | R7 #1 | en-US (nếu có) lên trước 19/10 |
| ≤ 12/10 | #3 gắn AdServices | R1 #3 | Chưa gắn → R1 dừng Comp 16/11 theo tiên nghiệm |
| 19/10–15/11 | Đo Comp; Comp, paywall, giá US iOS giữ nguyên | R1 #3 | R6 không thêm phép thử US iOS |
| 2.1.6 + 14 ngày → + 28 ngày | C, nếu duyệt | R6 | Chỉ GB/CA/AU; xong trước 23/11 |
| 27–30/11 | Black Friday · Cyber Monday | — | Không đọc phép thử nào qua tuần này |
| sau 15/11 | Ứng viên paywall | R1 #5, R3 | Kết quả sớm nhất ≈ 02/2027 |
| 01/2027 | Xem lại tầng | R6 | Luật §1 trên tiền T1 10–12/2026 |

### 3.7 Điều kiện đổi tầng (khai trước)

| Đơn vị | Tầng | Lên khi | Xuống khi | Xem lại |
|---|---|---|---|---|
| US | Thử | Một đòn bẩy qua L: Comp ≥ hoà vốn (R1 #3), hoặc ứng viên paywall sau 15/11 (R1 #5) | — (V, M đạt xa) | 15/11; 01/2027 |
| GB+CA+AU | Thử | L: C đạt, hoặc lần đổi giá/trang thứ 2 cùng chiều tách được khỏi US (H3) | Tiền quý < 32,1 triệu hoặc đơn mới < 30 | 01/2027 |
| DE, VN, FR | Giữ | Tiền quý ≥ 32,1 triệu và ≥ 30 đơn mới iOS (DE cần ×4,2; VN ×4,8; FR ×8,8) | — | theo quý |

Lên tầng khó với DE, VN, FR là đúng chủ ý: ở mức tiền hiện tại một phép thử 5 triệu không hoàn vốn; việc gần 0 đồng vẫn chạy qua R7.

## 4. Note

### Phương pháp (đã thực hiện)
- Tiền theo nước: báo cáo bán Apple + Google Play, tỉ giá ngày; khớp sổ dữ kiện chung.
- Đơn mới, lượt tải đầu theo cột `Device`; cộng rồi mới chia.
- Tăng thêm: thực − nền × hệ số nhóm nước không chi, cùng thiết bị.
- Khoảng: Poisson cho đếm và CPI, Wilson cho tỉ lệ, Fisher cho bảng 2×2.
- Nhiễu 4 tuần: SD log (Anglo / đối chứng), 17 cửa sổ 06/04–20/09.
- Luật tầng khai trước khi chấm; độ nhạy ngưỡng, cách gộp, từng tháng ghi ở §1.
- Tự kiểm 7 nguyên tắc chống suy luận ngược: Phụ lục D.

### Caveats
- Báo cáo bán Apple (vendor ARTASY) chỉ từ 05/04/2026: tỉ trọng 12 tháng GB/CA/AU không đo được (U-29).
- `Device` là thiết bị giao dịch; gán phần tăng thêm cho ô là T4 (trùng ngày chi, cả ba lần cùng chiều).
- Nền US trước đổi paywall 07/09: đúng cho lượt tải đầu; đơn mới đã chỉnh ×1,18 (E6).
- n<30: đơn mới CA, AU, DE, FR, iPhone mọi nước; E6 dựa trên 9 đơn nên chỉ dùng cận.
- Lượt hiển thị tìm kiếm theo nước chỉ có 4 ngày 19–22/09, có ngưỡng riêng tư (N2).
- Trends (T3) là web, chưa hiệu chuẩn với store (U-19). SG thuộc đợt 22/09 nhưng ngoài 7 nước.

### Chỗ khác với báo cáo đi kèm
- **R1 bản 4 #1** "Meta CA thêm 3–5 ngày", "TikTok Android": theo chính luật R1 trên 22–27/09 Meta CA đã vượt trần (S4); ô TikTok là iOS (LF-01). R6 không quyết lại, chỉ thực thi (#2).
- **R1 bản 4 trần bình quân** 12.925 (GB/CA/AU) · 14.181 (US): đề nghị cổng #1 dùng trần nước × thiết bị (Bảng 2); đổi này không tốn tiền và không chạm lịch đo US.
- **R5 #3** (Meta US iOS, trần 22.400, đạt 17.050): trần iPhone US 3.990, iPad 15.751 → cần qua cổng #1 (FB-099).
- **R7 bản 2** ghi GB/CA/AU ≈10,8% Re (Power BI, T3): T1 06–08 = 11,82% IAP. R7 #1 đã gồm de-DE, fr-FR, vi; R6 chỉ đề nghị mở rộng R7 #6 sang en-GB/en-CA/en-AU (#4).
- **R0 D4 nháp:** AU "Thử, ngân sách nhỏ" → Thử cùng GB, CA nhưng không có ngân sách trả phí trừ khi duyệt C.

### Phụ lục
Sổ bằng chứng: Phụ lục A. Lệnh tính lại: Phụ lục B. Bảng hỗ trợ: Phụ lục C. Trả lời phản biện và tự kiểm: Phụ lục D.

## Phụ lục A — Sổ bằng chứng

Ký hiệu: ASCS = products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-04..09.csv · PLAYE = products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Earnings_*.csv · BM = products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_* qua scripts/extract_bm_period.py · FX = Raw Data/FX/*_daily.csv · PAID = products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv (tới 27/09) · ASAG = …/Cleaned/asa_adgroup_daily_usd_AA_2025-06-01_2026-09-27.csv · GCH = products/AA/Raw Data/UA/Paid Ads/Google Ads/google_ads_change_history_7046230935_AA_2026-08-30_2026-09-27.csv · RET = products/AA/Raw Data/GA4/adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv · IMP = products/AA/Raw Data/UA/ASO/App Store Connect/Impression/Impression_iOS_StoreSearch_api_ongoing_2026-06-23_latest.csv · FB/LF/U = mã trong sổ dữ kiện chung 28/09.

| id | Claim | Value | File + bộ lọc | Tier |
|---|---|---|---|---|
| V1 | BM `IAP` | 06–08 404.855.943 (Re 406.776.980); tháng 05–08: 112.114.105 · 125.420.150 · 136.029.807 · 143.405.986 | BM `--all-markets --all-platforms --period` từng tháng, bỏ dòng chi phí | T2 |
| V2 | Tiền nhận về iOS 06–08 | US 238.091.757; GB 22.258.733; CA 11.264.073; AU 8.726.380; VN 5.879.824; DE 6.119.945; FR 2.467.311 (= FB-090, FB-200, FB-204) | ASCS, IAY, Σ Units × Developer Proceeds × FX ngày | T1 |
| V3 | Tiền nhận về Android 06–08 | US 14.564.017; GB 1.164.527; CA 4.442.080; AU 0; VN 864.834; DE 1.503.670; FR 1.162.425 | PLAYE, Transaction Date 01/06–31/08, × USD/VND ngày | T1 |
| V4 | Tỉ trọng 06–08 | US 62,41; GB 5,79; CA 3,88; AU 2,16; GB+CA+AU 11,82; VN 1,67; DE 1,88; FR 0,90; 7 nước 78,67 (%) | (V2 + V3) / V1 | T1 / T2 |
| V5 | Tỉ trọng theo tháng 05–08 | Bảng 1; nhịp quý GB+CA+AU 36,3 · 43,6 · 41,5 · 58,5 triệu; DE, VN, FR tối đa 8,6 · 9,0 · 5,5 | (ASCS + PLAYE) theo tháng / V1 tháng × 3 | T1 / T2 |
| V6 | Re 12 tháng BM | US 551.530.462 (65,25%); VN 17.783.677; DE 16.561.415; FR 9.881.534 | FB-039, FB-201 | T2 |
| U1 | Lượt tải đầu, đơn mới 06–08 | US 15.403 / 338; GB 1.606 / 31; CA 854 / 14; AU 539 / 10; VN 1.563 / 35; DE 1.104 / 10; FR 914 / 4 | ASCS 1F; IAY New | T1 |
| U2 | Theo nước × thiết bị | Bảng 2 | ASCS, cột Device, 01/06–31/08 | T1 đếm / T4 trần |
| U3 | Tỉ trọng iPad 7 nước 06–08 | lượt tải đầu 18.966 / 21.957 = 86,4%; đơn mới 421 / 442 = 95,2%; tiền 283,99 / 294,81 triệu = 96,3% | ASCS, iPad so với iPad + iPhone | T1 |
| U4 | Giữ chân và chuyển đổi iPhone / iPad | D1 17,94% / 24,77%; D7 3,08% / 4,14% (US+GB+CA+AU, iOS, không UAC); chuyển đổi 17/2.370 so với 376/16.008 = 0,305 | RET; U2 | T2 / T1 |
| R1 | Ngưỡng V | 5.000.000 × 1,09 / 17% = 32,06 triệu/quý; mức tăng hoàn vốn: US 2,2%; GB+CA+AU 11,4%; DE 71,5%; VN 80,8%; FR 150% | V4, R2, P2 | T4 |
| R2 | Phép thử nhỏ nhất đọc được | MDE 4 tuần 38% × ≈808 lượt tải iPad GB+CA+AU = 307; ở trần 14.193 cần 4,36 triệu gồm Thuế; 5 triệu chưa Thuế cho 384 lượt ở trần | N1, U2 | T4 |
| N1 | Nhiễu 4 tuần GB+CA+AU | SD của thay đổi log(Anglo / đối chứng) 0,1151 (n = 17); khối 4 tuần: lượt tải đầu 779 · 869 · 1.027 · 844 · 876 · 777; đơn mới 18 · 18 · 15 · 7 · 24 · 28 | ASCS 1F theo tuần 06/04–20/09; đối chứng = nước ngoài US, GB, CA, AU, SG | T1 đếm / T4 |
| N2 | Lượt hiển thị tìm kiếm | 19–22/09: GB 99, CA 115, AU 48 trung bình/ngày (≈262) | IMP | T1 |
| E1–E5 | Ô tháng 09 | Bảng 3 | PAID (chi, lượt cài tự báo) + ASCS 1F, 3F theo Device | T2 / T1 / T4 |
| E6 | Chuyển đổi lượt tải iPhone trả phí, US | 08–26/09: 954 lượt tải iPhone, 9 đơn mới; nền 14/2.031 × 1,178 = 0,81%; tăng thêm 6,5 [1,7; 14,6] / 652 = 1,00% [0,25–2,24%]; 57,0 triệu gồm Thuế / 6,5 = 8,7 triệu [3,9–34,3] | ASCS US iPhone; Bảng 3; FB-010 | T1 đếm / T4 gán |
| E7 | Lượt tải lại iPad | 3F chỉnh đối chứng: E1 +2,9 (SE 10,8); E3 +10,6 (SE 12,7) | ASCS 3F iPad | T1 / T4 |
| E8 | Tổng ô tháng 09 | Chi 66.596.924 = 9.769.946 + 5.839.987 + 36.047.140 + 1.633.141 + 13.306.710 (mọi ô 22/9, 22–27/09); giá trị E1 + E3 + E5a = 4.640.275 | PAID; Bảng 3 | T2 / T4 |
| S1 | Trạng thái 28/09 | TikTok 22/9 tắt; Meta AU không chạy; Meta US/UK/CA/SG ACTIVE 400/200/200/200 nghìn/ngày | LF-03 | T1 |
| S2 | ASA US từ 07/2026 | Brand 106,24 USD và High Diff 535,72 USD tới 25/07; Comp tới 27/09, 0 chi 26–27/09 | ASAG theo adGroupName | T2 |
| S3 | Google iOS 17/8 | status ENABLED → PAUSED 24/09 09:36 | GCH | T1 |
| S4 | Luật R1 trên 22–27/09 | Meta: US 28.160 [cận dưới 22.134]; UK 29.256 [21.132]; CA 25.359 [18.761]; SG 32.226 [22.704]; AU 63.123 [34.324]; đều > 12.925 / 14.181 | FB-091, LF-02 | T2 |
| P1 | Chuyển đổi trước/sau hạ giá 08 | GB+CA+AU 30/2.133 → 40/1.263 (p = 0,0007); US 236/11.989 → 183/6.026; OR phần riêng 1,47 [0,88–2,47], p = 0,14 | ASCS, 01/06–03/08 so 09/08–21/09 | T1 đếm / T4 |
| P2 | Đổi paywall US 07/09 | đơn mới / 1.000 lượt tải đầu 25,8 → 30,4 (tổng p ≈ 0,24); tiền lần thu đầu / lượt tải 0,443 → 0,508 USD; giá trị ròng −12,9% đến +7,6%; tiền / lượt tải +0,4% đến +17% | FB-022, FB-023, FB-024 | T1 / T4 |
| P3 | Ưu đãi năm đầu đặt lại | GB 15,99 từ 23/09; CA, AU 28,99 ngày 26/09 | FB-055 | T1 |
| P4 | DE trước/sau 09/08 | 8/866 → 5/477 (p = 0,78) | ASCS DE, cùng cửa sổ P1 | T1 |
| P5 | Giá gói năm ngoài US | hạ 04–09/08 (Bảng 3.5) | FB-051 | T1 |
| X1 | BM khớp báo cáo store | US iOS ≤ 0,2%/tháng 05–08 | FB-233 | T1 |
| X2 | Gói tuần theo lượt tải | 2,51% → 2,58% (R1 WK6) | FB-010 | T1 |
| X4 | Kế hoạch Comp | 473 lượt cài 19/10–15/11; ở 414 lượt dừng nhầm 10,7%; chưa biết app gọi AdServices (U-11) | FB-044 | T4 |
| X5 | Giá trị một đơn mới US | 0,603–0,810 triệu | FB-037 | T4 |
| X6 | Nhóm chuyển đổi | 14/05–17/09: US+GB+CA+AU+VN 2,23%; DE+FR 0,84%; VN 1,99%; GB+CA+AU 2,06% | FB-214 | T1 |
| X7 | Đối thủ chỉ iOS | Lake, Pigment, Infinity; 30/107 bài tìm app nhắc Android | FB-198 | T3 |
| X8 | Bấm → trả 7 ngày | Android 23/814 (2,83%); iOS 211/1.131 (18,66%) | FB-030 | T2 |
| X9 | Lãi lỗ US 06–08 | tiền mặt −12.310.612; ghi nhận −96,2 đến −87,4 triệu | FB-040 | T2 / T4 |
| X10 | PH, MX, ID | 2.758 · 5.103–5.108 · 1.689–1.692 VND/lượt tải đầu iOS | FB-205 | T2 |
| H1 | Trends, AppTweak, hiện diện | Bảng 4 | gt_interest_over_time.csv (5 năm, bỏ tuần chưa đủ); at_kw_volume_bulk_6744361460_*_2026-09-25.csv; R7 §2.1–2.5 | T3 |
| C1 | Ô trả phí ngoài US lịch sử | Phụ lục C1 | PAID | T2 |

## Phụ lục B — Lệnh tính lại

`<V2>` = C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad/conv/R6_v2. Chạy trong `<V2>` với `PYTHONIOENCODING=utf-8`; script đọc thẳng file gốc ở products/AA và Raw Data.

- V1: `python scripts/extract_bm_period.py --product AA --all-markets --all-platforms --period 2026-06:2026-08 --format csv --no-overhead` (gốc repo; tương tự cho từng tháng 05–08), cộng cột IAP, bỏ dòng "chi phí".
- V2, U1, U2: `python v2_money_device.py` (ghi money_ios_0608.csv, device_country_0608.csv). V3, V4: `python v2_android.py`. V5: `python v2_monthly.py`.
- N1: `python v2_noise.py`. N2: đọc IMP cột GB, CA, AU, 19–22/09.
- E1–E5, E8: `python v2_table3.py` (ghi table3.csv); chi tiết 1F/3F theo thiết bị: `python v2_episodes.py`. E6: `python v2_iphone_conv.py`. E7: cột 3F trong v2_episodes.py.
- P1, P4: `python v2_pricecut.py`; OR phần riêng và U4: `python v2_interaction_retention.py`.
- R1: 5.000.000 × 1,09 / 0,17; mức tăng hoàn vốn = 5,45 triệu / tiền quý (V4). R2: exp(2,8 × 0,1151) − 1 = 38,0%; 0,380 × 2.655 / 92 × 28 = 307; 307 × 14.193 = 4,36 triệu.
- H3: đơn mới GB+CA+AU kỳ vọng trong 8 tuần ≈ 55 × 8/13 = 34; SE log tỉ lệ = √(1/34 + 1/40) = 0,233; exp(2,8 × 0,233) = 1,92.
- H2: SD tăng thêm 4 tuần ≈ 0,115 × 808 = 93; dừng khi tăng thêm < 384 − 1,96 × 93 = 202; đạt khi ≥ 384 + 1,96 × 93 = 566; xác suất dừng khi CPI = 4 lần trần: Φ((202 − 96) / 93) = 87%.
- Khác sổ dữ kiện chung: FB-200 ghi tổng GB+CA+AU 11,76% (chia Re 406,78 triệu) trong khi từng nước chia `IAP`; R6 chia `IAP` cho cả tổng: 47.855.793 / 404.855.943 = 11,82%. Tiền / lượt tải đầu GB+CA+AU 14.088 (tỉ giá ngày) so với 14.079 ở bản 1 (tỉ giá tháng).

## Phụ lục C — Bảng hỗ trợ

### C1 — Ô trả phí ngoài US trước tháng 09 (PAID; CPI tự báo VND, khoảng Poisson 95%)

| Ô | Kỳ | Chi (VND) | Lượt cài | CPI [95%] |
|---|---|---:|---:|---|
| Meta CA `Global_AA_ios_biling_huyentt_8/1` | 08–16/01/2026 | 742.667 | 58 | 12.805 [9.905–16.863] |
| Meta GB `Global_AA_ios_eng_huyentt_8/1` | 08–13/01/2026 | 643.118 | 28 | 22.968 [15.892–34.565] |
| Meta CA `US/CA_AA_ios_huyentt_16/1` | 16–23/01/2026 | 860.969 | 28 | 30.749 [21.275–46.274] |
| Meta AU `Global_AA_ios_eng_huyentt_8/1` | 08–13/01/2026 | 363.256 | 7 | 51.894 |
| Meta GB `UK_AA_ios_hienbt_8/5` | 08–12/05/2026 | 1.120.710 | 4 | 280.178 |
| Meta VN `VN_AA_ios_anhdm_13/5` | 13–17/05/2026 | 639.874 | 62 | 10.321 [8.051–13.461] |
| ASA GB `UK_AA_exact_huyentt_06/05_copy` | 09–20/05/2025 | 4.543.006 | 42 | 108.167 |

Mọi ô Meta iOS Anglo có CPI tự báo (mọi thiết bị) ≥ 12.805; chưa ô nào nhắm riêng iPad. Chưa ô nào có số lượt tải tăng thêm theo store trước tháng 09.

## Phụ lục D — Trả lời phản biện và tự kiểm

**Các vòng trước:** R0 D4 nháp (Đợt 1) → R6 bản 1 (26/09, hoàn tất 28/09) → The Evil (Sharp) chấm Weak 4/10: 8 Critical, 5 Major, 2 Minor. Bản này là vòng hội tụ 1; trả lời từng mục dưới đây.

| # | Mục phản biện | Kết luận | Bằng chứng | Sửa ở |
|---|---|---|---|---|
| C1 | Hai chuẩn cho tầng Thử; chi US đang chạy ≈245 triệu/quý được miễn | Một phần: bỏ "Thử ở US = giữ mức chi", mọi ô theo một luật; nhưng 26–27/09 US không còn chi ngoài đợt 22/9 (ASA chỉ Comp, ngừng chi; Google iOS PAUSED 24/09) | S2, S3, S1 | §1 định nghĩa tầng; 3.2; #1 |
| C2 | Bỏ sót TikTok iOS US 16/9 và các ô tháng 09 | Chấp nhận: Bảng 3 đủ 5 ô + Global 17/9 + SG | E1–E8 | Bảng 3; 3.2 |
| C3 | AdServices chưa ai nhận; #6 thiếu cơ chế; xung đột lịch en-US | Một phần: bỏ #6; thêm #3 có owner, hạn 12/10. Bác "quy tắc ≥ 4 tuần": R1 bản 4 chỉ giữ nguyên Comp, paywall, giá US iOS (R1 dòng 58); 2.1.6 lên ≈03–07/10, trước 19/10 | X4, R1 dòng 58 | #3; 3.6 |
| C4 | Phép đọc organic GB/CA +15% không bác được | Chấp nhận: MDE 4 tuần ≈38%; R6 không dùng lượt tải sau 2.1.6 để đổi tầng; R7 đọc bằng hạng từ khoá | N1 | H1; 3.7 |
| C5 | Giả định (1) và trần iPhone gắn T1 sai | Chấp nhận: hạ T4; đã đo trực tiếp (≈1,0% [0,25–2,24%]; mỗi đơn tăng thêm 8,7 triệu [3,9–34,3]); rò iPad không thấy; trần iPhone ghi n<30 và khoảng | E6, E7, U2 | Bảng 2; 3.2 |
| C6 | Nhãn Giữ tự khoá AU, DE/FR/VN | Chấp nhận: AU vào đơn vị GB+CA+AU; Giữ không khoá việc gần 0 đồng. Giữ ý "lên tầng khó" có căn cứ: phép thử 5 triệu cần +71,5–150% để hoàn vốn | R1, V4 | §1; 3.1; 3.7 |
| C7 | CA vào Thử nhờ tổ hợp lai; ngưỡng V 3% không suy ra được | Chấp nhận: một cách chấm nhất quán (đơn vị gộp theo bộ việc), công bố cả cách tách; V suy từ chi phí phép thử; mọi ngưỡng 7,6–47,9 triệu cho cùng kết quả | R1, R2, V5 | §1 độ vững |
| C8 | +192 đến +215 triệu so với kịch bản không ai đề xuất | Chấp nhận: bỏ; quyết định dừng là của R1; ghi chi thực 66,6 triệu so với giá trị ≈4,6 triệu; phương án so với mốc thực | E8 | Bảng 3; 3.3 |
| M1 | Đổi paywall US 07/09 chưa xét | Chấp nhận: chưa là L (tổng p ≈ 0,24, dấu giá trị chưa rõ); trần US dao động 12.352–15.259, không đổi kết luận nào (CPI 29–91 nghìn) | P2 | 3.1; 3.2 |
| M2 | Trần iPad/iPhone gộp áp cho 7 nước (Simpson) | Chấp nhận: trần theo nước × thiết bị kèm cờ n<30 | U2 | Bảng 2; #1 |
| M3 | Quyết định dừng dựa trên 2 ngày | Chấp nhận: dùng 22–26/09 (store) và 22–27/09 (CPI); trạng thái 28/09 | S1, S4, E5 | Bảng 3; #2 |
| M4 | Không đối chứng; iPad −4,0 là nhiễu | Chấp nhận: chỉnh theo nhóm nước không chi; iPad +30 ± 25, iPhone 71%; bỏ "toàn là iPhone" và "Meta CA khai quá" | E5 | Bảng 3 |
| M5 | Promo mùa lễ không có cơ chế | Chấp nhận: bỏ khỏi R6 (trang thuộc R7; không có lượt xem trang theo nước trước 19/09) | N2 | — |
| m1 | So organic Anglo với US gồm trả phí | Chấp nhận: bỏ câu "ngang US" và tỉ số lượt tìm / lượt tải | — | Bảng 4 |
| m2 | Tín hiệu iPad chưa dùng để tăng trưởng | Chấp nhận: B (trang ưu tiên iPad), C (nhắm iPad), H5 | U2, U3 | 3.3; #4 |

**Tự kiểm 7 nguyên tắc:**

| Nguyên tắc | Tự chấm | Căn cứ |
|---|:---:|---|
| Sequence | Đạt | Luật V, M, L và đơn vị khai trước khi chấm; ngưỡng V suy từ chi phí phép thử và mức tăng đã thấy; độ nhạy công bố (§1) |
| Evidence chain | Đạt | Tín hiệu (lượt tải iPhone tăng thêm) → cơ chế (iPhone chuyển đổi 0,3 lần) → kết quả đo trực tiếp (E6) → luật đo (#1, Bảng 2) |
| Falsifiability | Đạt | H1–H5 có nền, mẫu số, ngưỡng, lực; chỗ không đo được ghi "chưa quyết được" kèm bước rẻ nhất |
| Mechanism | Đạt | Thiết bị: iPad mang 96,3% tiền iOS 7 nước; quảng cáo mạng xã hội mang về iPhone |
| No labels | Đạt | Tầng không cấp, không miễn chi; mỗi đơn vị có việc và lý do riêng (bảng tầng, 3.1) |
| ≥ 2 hướng có bằng chứng | Đạt | A–G; C là hướng ngược khuyến nghị, có thiết kế bác được |
| Non-obvious | Đạt | B, C dùng tỉ trọng iPad; G dùng đối thủ chỉ có iOS; F cho thấy sửa iPhone vẫn không cứu quảng cáo mạng xã hội |
