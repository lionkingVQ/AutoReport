# Persona và anti-persona — Artasy, 05–09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-28 (bản sửa lần 4)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** researcher (Đợt 2, bước 2.3; bản sửa lần 4 sau phản biện ngày 29/09/2026: rà pháp lý chuyển sang file có định danh user và các bước onboarding còn thu dữ liệu; bỏ luật "hook không nhắc iPad" và phép thử trang store riêng của R5, nhường lịch PPO cho R7 #6; khoanh chênh iPad/iPhone và DE/FR vào bước bấm → trả bằng phễu GA4 theo thiết bị; chuẩn hoá Android theo loại máy; bớt các kết luận không đủ lực)
**Phiên bản dẫn chiếu:** R1 bản sửa lần 4 (28/09 14:54): giữ nguyên Comp, paywall, giá US iOS 19/10–15/11, gói tuần giữ ẩn · R6 bản sửa lần 2 (28/09): trần US iPad 15.751, iPhone 3.990 VND/lượt tải đầu · R7 bản sửa lần 3 (28/09): #1 nộp 2.1.6 ≤ 02/10, #6 PPO US iOS 16/11–07/12
**Period so sánh:** không so kỳ — ảnh chụp: báo cáo bán Apple 14/05–17/09/2026; cohort user mới GA4 23/08–17/09/2026 (7 ngày); cache sự kiện GA4 23/08–24/09; hồ sơ GA4 14/05–17/09; review, Reddit, listing kéo 14–25/09; tra iTunes 29/09
**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-0[4-9].csv (vendor ARTASY, từ 05/04/2026); products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Sales_2026-0[5-9].csv; GA4 BigQuery export qua scripts/ga4_bq_query.py (29/09, hai truy vấn nhỏ, Phụ lục B); products/AA/Raw Data/GA4/{_cache/slim_20260823..20260924.csv.gz, profile/ga4_profile_AA_20260514_20260917.csv, adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv}; products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv; products/AA/Raw Data/UA/Paid Ads/TikTok/tiktok_geo_daily_AA_2026-09-15_2026-09-28.csv; products/AA/Raw Data/Reviews/asc_reviews_AA_2025-04-01_2026-09-25.csv; Raw Data/Market Metrics/art/2025/AppTweak/at_metadata_6744361460-1183717726_us-gb-ca_2025-09-01_2026-09-24.csv; Raw Data/Social Data/research_voice/art/art_coloring_voice_20260925/reddit_raw_posts_en.csv; products/AA/knowledge-base/product/event-tracking.md; git ls-files của repo; R1, R3, R4, R6, R7; sổ dữ kiện chung R1–R7 ngày 28/09 (mã FB-, LF-, D-, DNU-, U-)
**Scope:** US, GB, CA, AU, VN, DE, FR × iOS + Android. **Đơn mới** = báo cáo Sales của Apple, dòng IAY có `Subscription` = New (Units); **người mua GA4** = user mới có paywall_payment_complete hoặc in_app_purchase trong 7 ngày từ first_open; không dùng định nghĩa khác. Ô dưới 30 sự kiện chỉ đọc chiều. Ba phép so chính khai trước, hiệu chỉnh Holm: chênh iPad − iPhone trên báo cáo Apple; bấm → trả iPhone so với iPad; bấm → trả DE+FR so với GB/CA/AU. Phép so khác là khám phá, không làm căn cứ hành động. Mức tin: 🟡 Likely / ⚠️ Assumption. Tiền VND. Tầng: T1 bản ghi store/nền tảng · T2 BI, GA4, mã tay · T3 bên thứ ba, Reddit, pháp lý thứ cấp, quy định nền tảng · T4 suy luận của báo cáo.
**Báo cáo đi kèm (R5 chỉ dẫn, không quyết thay):** R1 (tiền, luật dừng chi, Comp, lịch đo US iOS); R3 (giá, paywall, ưu đãi); R4 (tiếng nói khách hàng); R6 (tầng thị trường, trần theo thiết bị); R7 (keyword, listing, lịch PPO).

## 0. Chốt

- **Tình hình:** 7 thị trường, báo cáo Apple: lượt tải đầu iPad thành đơn mới 2,34%, iPhone 0,77%; iPad mang 94,6% đơn mới.
- **Nguyên nhân chính:** chưa tách; trên GA4, iPhone bấm nâng cấp ngang iPad (11,4% so với 11,9%), nhưng bấm → trả chỉ 14,8% so với 30,7%.
- **Cần quyết:** (1) gỡ 3 file định danh user khỏi git, kể cả lịch sử? (2) bỏ luật cấm nhắc iPad; (3) quay luồng mua iPhone, de/fr ≤ 05/10.
- **Rủi ro lớn nhất:** 3 file có user_pseudo_id (9.894 dòng) đã commit; câu hỏi tuổi vẫn nhận câu trả lời của 560 user trong 01–24/09.

## 1. Executive Summary

### Persona (D5), 7 thị trường

| Persona | Định nghĩa đo được | Quy mô (14/05–17/09) | Chuyển đổi | Vai trò | Mức tin |
|---|---|---|---|---|---|
| P1 Người tô trên iPad | iOS, thiết bị iPad | 25.345/29.763 lượt tải đầu iPad + iPhone (85,2%); 592/626 đơn mới (94,6%) (T1) | 2,34% so với iPhone 0,77%: +1,57 điểm [1,25; 1,88]; cùng chiều ở mọi cắt của Bảng 1 | Đối tượng mặc định của creative và listing; chi theo trần thiết bị của R6 | 🟡 Likely (T1, người tự chọn thiết bị) · ⚠️ cơ chế |
| P2 Người tô trên Android | Android, điện thoại và máy tính bảng | 3.784 user (hồ sơ GA4); máy tính bảng 37,7% của 4.037 user mới (RET) (T2) | Thấp hơn iOS cùng loại máy: Mantel–Haenszel OR 0,55; 7 thị trường chỉ 11 người mua GA4 (Bảng 2) | Organic; khung Play chờ R1 #4 | ⚠️ chưa kết luận về mức, chỉ đọc chiều |
| Nhóm theo dõi: người dùng iPhone | iOS, thiết bị iPhone | 4.418 lượt tải đầu (14,8%); 34 đơn mới, 26 ở US | 0,77%; bấm như iPad, hụt ở bấm → trả | Sửa bước bấm → trả trước khi bàn trần mới (#3) | 🟡 Likely (T1) · ⚠️ vì sao |

Cùng chiều trên Android: máy tính bảng 18/1.810 người mua GA4 (0,99%) so với điện thoại 7/2.170 (0,32%), p = 0,008, mọi thị trường; Google Play ghi 25–28/47 đơn mới 7 thị trường trên máy tính bảng, trong khi máy tính bảng chỉ là 37,7% user mới Android (phân loại theo mã máy, T4). Trục là màn hình lớn, không riêng thiết bị Apple; mọi ô Android dưới 30 sự kiện nên chỉ đọc chiều.

### Anti-persona (D5)

| Anti-persona | Định nghĩa đo được | Bằng chứng (tầng) | Hệ quả | Mức tin |
|---|---|---|---|---|
| AP1 Người chỉ muốn tô miễn phí | User chê phải trả tiền hoặc bị khoá | 16/22 review iOS 1–3★ của AA nhắc trả tiền, khoá (T2, lọc từ khoá); ít tranh miễn phí là nhánh lớn nhất trong 63 review PAYWALL (29–30, R4); Reddit tìm app phần lớn xin app miễn phí (T3) | Luật chữ 3.6; không khung "thư viện lớn" | 🟡 về sự hiện diện · ⚠️ quy mô chưa đo |
| AP2 Người dưới 18 tuổi | Câu trả lời tuổi under_13, 13_18 | 835/2.050 người trả lời tuổi (luồng cũ, không đại diện), 1/835 người mua; câu hỏi tuổi vẫn được trả lời trong 01–24/09: 183 user iOS, 377 Android (T2) | Không nhắm, không hình và lời hướng tới người dưới 18; quảng cáo nhắm ≥ 18; dữ liệu qua #1 | 🟡 về sự hiện diện |

AP2 của bản 3 ("cần bộ công cụ vẽ chuyên sâu") bỏ: tín hiệu Procreate trên Reddit chủ yếu là người tô trên iPad, 9/3.611 thread có từ khoá nghề (X1).

### Vấn đề theo phạm vi

| Scope | Priority | Vấn đề | Root cause (tầng) | Giải pháp đề xuất | Cải thiện metric |
|---|:---:|---|---|---|---|
| Toàn app | P1 | 3 file có user_pseudo_id trong git (user máy tính bảng US/CA 20/08–23/09); câu hỏi tuổi còn chạy; bước ký tên 5.453 user iOS, 2.279 Android; đăng bài cộng đồng 356 user iOS (01–24/09) | Bản 3 chỉ rà file tổng hợp vô danh (T1 git, T2 GA4; luật T3) | Rà pháp lý theo bề mặt dữ liệu (#1) | Bản ghi kết luận: mức rủi ro, việc phải sửa, hạn chót |
| 7 thị trường | P1 | Luật "hook không nhắc iPad" của bản 3 không có bằng chứng và chặn ảnh iPad của R7 #6 | M1–M4 lẫn thời điểm; chưa có phép so có/không "iPad" (T2) | Bỏ luật (#2); "iPad" là giả thuyết mở, đo trên listing bằng R7 #6 | 0 luật chữ thiếu căn cứ |
| iOS iPhone | P2 | Bấm → trả 12/81 so với iPad 141/459 (GA4, 7 thị trường) | Chưa tách: luồng mua trên iPhone, người dùng khác, mua chéo máy (T2; T4) | Quay luồng mua, sửa nếu thấy lỗi (#3) | Xem → trả iPhone, nền 17/708 |
| DE, FR iOS | P2 | Xem → trả 0,68% so với GB/CA/AU 3,10%; hai phần ba khoảng hụt nằm sau cú bấm; EEA ngoài DE/FR cũng thấp (1,13%) | Chưa tách: "ưu đãi" DE bằng giá thường, thanh toán ở EU, chuỗi paywall; app đã khai tiếng Đức, Pháp (T1/T2) | Như #3 | Xem → trả DE+FR, nền 6/888 |
| Android | P3 | Bấm → trả 25/814 (3,1%) so với iOS 211/1.131 (18,7%) | Lỗi luồng hay user chưa tách (U-12) | Theo R1 #4 | Theo R1 #4 |

### Hành động hợp nhất (P1/P2 của R5)

| # | Priority | Market × Platform | Action | Metric + Target | Tác động kỳ vọng (tầng) | Owner | Thời điểm |
|---|:---:|---|---|---|---|---|---|
| 1 | P1 | Toàn app | Giảm rủi ro dữ liệu người dưới 18 và dữ liệu cá nhân: pháp lý rà 3 file user-level trong git (commit c306f023), bảng export GA4 BigQuery (từng user, tham số age), câu hỏi tuổi còn chạy, bước ký tên (app lưu gì, ở đâu), đăng bài cộng đồng, Admob toàn app; theo danh mục luật ở 3.7. Gỡ file khỏi git kể cả lịch sử chỉ làm khi Leader xác nhận (khó đảo ngược); khuyến nghị gỡ ngay khi pháp lý đã ghi nhận nội dung file | Bản ghi kết luận có mức rủi ro từng mục, việc phải sửa, hạn chót; chưa có kết luận thì cổng 3.8 đóng | Không quy ra tiền. Nếu phải tắt quảng cáo: mất ≤ Admob 8,8 triệu/12 tháng (T2); nếu không làm: phạt dân sự COPPA tính theo từng vi phạm, trên 50.000 USD mỗi vi phạm (T3) | Product Owner - DucND; Project Manager - SanDK (nối pháp lý); Leader MKT - LuongTD duyệt gỡ file | từ 29/09; kết luận ≤ 09/10 |
| 2 | P1 | Mọi thị trường | Luật chữ và hình cho quảng cáo và listing (3.6): giữ các luật dựa trên dữ kiện sản phẩm và AP1, AP2; bỏ luật "hook không nhắc iPad" | 0 creative, listing vi phạm (brand-auditor gác); R7 #6 chạy theo lịch R7 | Chưa ước được: luật chặn lời hứa trái với app (T1), không sinh doanh thu đo được | Product Marketing Manager - TamKTM | từ 29/09 |
| 3 | P2 | iOS iPhone 7 thị trường; DE, FR iOS | Sửa bước bấm → trả: quay màn hình luồng bấm nâng cấp → chọn gói → bảng thanh toán Apple trên iPhone (storefront US) và trên máy đặt tiếng Đức, tiếng Pháp. Thấy lỗi hiển thị, sai giá hoặc "ưu đãi" không giảm (DE yearly_offer 34,99 = giá thường) thì R3 sửa và đo; không thấy lỗi thì hạ giải thích (d) ở 3.1 | Xem → trả (người mua / người xem paywall, GA4): iPhone 7 thị trường 17/708 (2,4%), DE+FR 6/888 (0,68%); R3 đặt ngưỡng; bản sửa cho US iOS chỉ lên sau 15/11 (lịch R1) | 0 đến ≈ +15 đơn mới/tháng từ iPhone và 0 đến ≈ +19 từ DE+FR; cận trên = đạt mức của iPad, của GB/CA/AU (T4) | Product Owner - DucND (quay, sửa); Product Marketing Manager - TamKTM (R3, ngưỡng đo) | quay ≤ 05/10 |

Thứ tự: #1, #2 trước vì sai thì khó đảo ngược; #3 tốn một ngày và cùng lúc khoanh hai nhóm thấp. Không cộng các dòng. Bỏ ở bản 4: #4 cũ (PPO khung F1 trên trang en-US; trùng trang và cửa sổ với R7 #6, và PPO không đổi được tên, subtitle), câu "không thấy luật Texas làm giảm đơn mới", khuyến nghị hoãn chi GB/CA/AU theo ô gia hạn 4/20. R5 không đổi gì chạm Comp, paywall hay giá US iOS trong 19/10–15/11.

## 2. Bảng số tổng

### Bảng 1 — Thiết bị × thị trường, báo cáo bán Apple 14/05–17/09/2026 (đơn mới / lượt tải đầu; D1)

| Thị trường | iPad | iPhone | iPad + iPhone | iPad trong đơn mới |
|---|---:|---:|---:|---:|
| US | 450/17.636 (2,55%) | 26/3.155 | 476/20.791 (2,29%) | 94,5% |
| GB | 38/1.926 (1,97%) | 3/224 | 41/2.150 (1,91%) | 92,7% |
| CA | 24/1.005 | 0/138 | 24/1.143 | 24/24 |
| AU | 18/648 | 0/73 | 18/721 | 18/18 |
| VN | 40/1.663 (2,41%) | 4/544 | 44/2.207 (1,99%) | 90,9% |
| DE | 14/1.423 | 0/99 | 14/1.522 | 14/14 |
| FR | 8/1.044 | 1/185 | 9/1.229 | 8/9 |
| **7 thị trường** | 592/25.345 (2,34%) | 34/4.418 (0,77%) | 626/29.763 (2,10%) | 94,6% |
| Ngoài 7 thị trường (tham khảo) | 213/21.205 (1,00%) | 11/2.936 (0,37%) | 224/24.141 | 95,1% |

| Cắt (iPad − iPhone, 7 thị trường trừ khi ghi khác) | iPad | iPhone | Chênh, điểm [95%] | Tỉ số |
|---|---:|---:|---|---:|
| Toàn cửa sổ | 592/25.345 | 34/4.418 | +1,57 [1,25; 1,88] | 3,0 |
| Bỏ ngày có đợt quảng cáo mạng xã hội (08–12/09, 16–17/09) | 551/24.200 | 30/3.892 | +1,51 [1,17; 1,84] | 2,9 |
| 14/05–21/06 (gói tuần US ẩn) | 150/8.571 | 6/1.636 | +1,38 [0,98; 1,79] | 4,8 |
| 22/06–23/07 (gói tuần US 6,99) | 175/7.199 | 11/1.057 | +1,39 [0,68; 2,10] | 2,3 |
| 24/07–06/09 (gói tuần US ẩn) | 196/7.798 | 10/1.115 | +1,62 [0,96; 2,27] | 2,8 |
| 07–17/09 (US chỉ còn yearly_offer) | 71/1.777 | 7/610 | +2,85 [1,61; 4,09] | 3,5 |
| 6 thị trường trừ US | 142/7.709 | 8/1.263 | +1,21 [0,68; 1,74] | 2,9 |
| GB+CA+AU (0 chi 14/05–18/09) | 80/3.579 | 3/435 | +1,55 [0,63; 2,46] | 3,2 |

Ngoài 7 thị trường: +0,63 [0,37; 0,89], tỉ số 2,7. Mantel–Haenszel theo nước × tháng: OR 3,28, chênh 1,67 điểm (D1b). Nhánh iPhone dưới 30 sự kiện ở mọi hàng trừ hai hàng đầu, nên các hàng còn lại chỉ đọc chiều: cả 8 hàng cùng chiều. Cả chênh tuyệt đối (+1,38 đến +2,85) lẫn tỉ số (2,3–4,8) đổi theo kỳ, nên báo cả hai. Trong cùng iPad, nước cũng chênh (US 2,55%, 6 nước còn lại 1,84%, ngoài 7 nước 1,00%); R5 không so trục nào mạnh hơn, tiền theo thị trường là việc của R6. Tỉ lệ dòng chảy trong cùng cửa sổ, không phải cohort.

### Bảng 2 — Phễu paywall theo thiết bị, user mới GA4 23/08–17/09, 7 ngày (BigQuery 29/09; D5)

| Nhóm | User mới | Xem paywall | Xem → bấm nâng cấp | Bấm → trả | User → người mua |
|---|---:|---:|---:|---:|---:|
| iOS iPhone, 7 thị trường | 766 | 708 | 81 (11,4%) | 12/81 (14,8%) | 17 (2,2%) |
| iOS iPad, 7 thị trường | 3.945 | 3.851 | 459 (11,9%) | 141/459 (30,7%) | 143 (3,6%) |
| … trong đó US: iPhone · iPad | 577 · 2.494 | 533 · 2.426 | 60 · 309 | 12/60 · 103/309 | 17 · 103 |
| Android điện thoại, mọi thị trường | 2.170 | 1.902 | 445 | 7/445 | 7 (0,32%) |
| Android máy tính bảng, mọi thị trường | 1.810 | 1.736 | 369 | 18/369 | 18 (0,99%) |

iPhone so với iPad, 7 thị trường: xem → bấm p = 0,75; bấm → trả p = 0,003 (Holm 0,006), cùng chiều ở US (12/60 so với 103/309) và 6 nước còn lại (0/21 so với 38/150); nhánh iPhone 12 sự kiện nên chỉ đọc chiều. 5 người mua iPhone US chỉ có in_app_purchase, không có bấm (mua ngoài paywall hoặc khôi phục). Android dùng mọi thị trường vì 7 thị trường chỉ có 11 người mua. GA4 so với Apple cùng cửa sổ, US: user iPhone 577 / lượt tải đầu 775 (74%), iPad 2.494 / 2.737 (91%).

### Bảng 3 — Paywall iOS theo nhóm nước (cache GA4 23/08–24/09; mọi user; nước = nước thấy đầu tiên; D2)

| Nhóm | Xem paywall | Xem → bấm | Bấm → trả | Xem → trả |
|---|---:|---:|---:|---:|
| US | 5.435 | 640 (11,8%) | 155/640 (24,2%) | 2,87% |
| GB/CA/AU | 1.162 | 104 (9,0%) | 36/104 (34,6%) | 3,10% |
| VN | 730 | 114 (15,6%) | 10/114 (8,8%) | 1,37% |
| DE + FR | 888 | 48 (5,4%) | 6/48 (12,5%) | 0,68% |
| EEA không nói tiếng Anh, trừ DE/FR | 2.028 | 132 (6,5%) | 23/132 (17,4%) | 1,13% |
| Ý (app không khai tiếng Ý) | 460 | 18 (3,9%) | 2/18 | 0,43% |
| Mexico | 451 | 70 (15,5%) | 6/70 | 1,33% |

DE+FR so với GB/CA/AU: bấm → trả p = 0,006 (Holm 0,006), DE+FR 6 sự kiện nên chỉ đọc chiều; tách log khoảng xem → trả: xem → bấm −0,50, bấm → trả −1,02. Store cùng cửa sổ ghi 7 đơn mới DE+FR, GA4 ghi 6: không phải lỗi đếm. Xem → bấm không đi cùng việc trả: VN, Mexico bấm nhiều mà trả ít.

### Bảng 4 — Khung thông điệp: nguồn nào đỡ được gì

| Nguồn | Thấy gì | n | Tầng | Hạn chế | Dùng cho |
|---|---|---:|---|---|---|
| Review 4–5★ của AA, mã tay (R4) | thư viện/phong cách 21 > thư giãn 15 > công cụ 11 | 107 | T2 | Chỉ người đã ở lại | Ứng viên, không phải bằng chứng mua (FB-145) |
| Review 1–3★ của AA iOS | 16/22 nhắc trả tiền, khoá; US 29/06: "only 13 unlocked… clearly ai generated" | 22 | T2, lọc từ khoá | n nhỏ | Chặn khung "thư viện lớn" và vế "vẽ tay" (D10) |
| Chủ đề chọn ở onboarding | 'cute' 64,9–68,8% user mới iOS US/GB/CA/AU | 13.417 (US) | T2 | Phụ thuộc cách bày lựa chọn | Hình, không phải lý do mua |
| Reddit ngoài 4 truy vấn động cơ | tự hào 7,4% dẫn đầu | 1.501 | T3 | 666/1.826 thread (36,5%) mang flair khoe tranh | Chưa đủ bằng chứng (D12) |
| Listing US của ba đối thủ chỉ có iOS (mô tả AppTweak 25/09; subtitle iTunes 28/09) | Mô tả: Pigment "10,000+ PAGES", "largest artwork collection", "hand-drawn… independent artists"; Lake "hand-drawn illustrations by independent artists"; Infinity "cozy illustrations", "cute animals", "kids, teens, and adults". Subtitle: cả ba "Color Therapy"; AA US "Calm Color Therapy & Cute Art" | 3 app | T2/T3 | Chỉ chữ, chưa so ảnh | F1 không khác đối thủ; "thư giãn" là điểm ngang bằng (D11, FB-166) |

## 3. Detail

### 3.1 P1 — Người tô trên iPad (🟡 Likely về chuyển đổi · ⚠️ về cơ chế)

| Mục | Nội dung | Bằng chứng (tầng) |
|---|---|---|
| Định nghĩa · quy mô | iOS, iPad, 7 thị trường: 85,2% lượt tải đầu iPad + iPhone, 94,6% đơn mới. Số toàn iOS (86,4%, 94,7%) gồm cả 44,8% lượt tải ngoài 7 thị trường nên không dùng làm số tiêu đề | D1 (T1) |
| Độ vững | Cùng chiều ở mọi cắt của Bảng 1; 26/34 đơn mới iPhone ở US; iPhone 0 đơn ở CA, AU, DE trong khi kỳ vọng theo tỉ lệ iPad chỉ 3,3 · 2,0 · 1,0 đơn, nên ba ô này không phải bằng chứng riêng | D1, D1b (T1) |
| Bước khác nhau | Xem paywall, bấm nâng cấp như nhau; khác ở bấm → trả (Bảng 2). Mức dùng chênh ít hơn: D1 iPad 25,3% so với iPhone 19,1% (tỉ số 1,32), D7 4,14% so với 3,20%, rời ngày 0 56,7% so với 65,3%; bỏ US, D1 25,4% so với 20,2% | D5 (T2); RET (T2) |
| Giải thích | (a) màn hình lớn hợp việc tô: khớp mức dùng cao hơn và chiều lặp lại trên Android, nhưng mức dùng chỉ chênh ≈1,3 lần so với chuyển đổi 3 lần. (b) người dùng iPad khác (thu nhập, máy dùng chung có tài khoản người lớn): chưa đo. (c) kênh: bỏ ngày quảng cáo mạng xã hội vẫn +1,51; ngày có đợt, iPhone 4/526 ngang ngày thường 30/3.892. (d) luồng mua trên iPhone lỗi hiển thị hoặc bố cục: khớp chỗ hụt, sửa được, #3 kiểm. (e) mua chéo máy: Apple ghi lượt tải đầu theo máy tải đầu, đơn mới theo máy mua; 7 thị trường có 2.734 lượt tải lại trên iPad, 1.006 trên iPhone; ≈59 đơn iPad (10%) thật ra của người tải đầu trên iPhone là đủ xoá chênh, hướng lệch ròng chưa biết | D1, D4, D5, D6; T4 |
| Cùng user, cùng cửa sổ | US 23/08–17/09: Apple theo lượt tải cho iPhone bằng 0,40 lần iPad (15/775 so với 131/2.737); GA4 theo user cho 0,50–0,71 lần (12–17/577 so với 103/2.494). Một phần chênh của Apple là lượt tải iPhone không mở app | D4 (T1/T2) |
| Người mua khác người không mua (iPad, 7 thị trường, cùng cohort) | Vào Free Mode ≤ 24 giờ 96,5% so với 79,6%; mở cộng đồng ≤ 24 giờ 46,2% so với 26,3%. Hồ sơ GA4 iOS 7 thị trường: vào paywall từ app_bar 142/1.698 (8,4%) người mua so với từ onboarding 429/18.837 (2,3%); cho phép thông báo 165/5.553 (3,0%) so với không 274/13.402 (2,0%). Tương quan cùng lúc; phép mốc thời gian không thấy cộng đồng đi trước việc mua (FB-211) | D5, GA4P (T2) |
| JTBD | Chưa có bằng chứng theo người mua: không có khảo sát; review chỉ có người đã ở lại | — |
| Persona đổi quyết định nào | (1) Listing: ảnh iPad + Apple Pencil (R7 #6, R6 #4) khớp P1 và không bị luật chữ chặn. (2) Chi: trần theo thiết bị của R6; trần iPhone US 3.990 là ước lượng theo kỳ 06–08 (tỉ số iPhone/iPad theo đoạn giá 0,18–0,45), R6 đã ghi khoảng 2.400–6.700; không dùng để chặn lượt cài iPhone có ý định cao như ASA trước khi #3 xong. (3) Chữ: AP1, AP2 (3.6). (4) Khung thông điệp: chưa quyết được (3.4) | T4 |

### 3.2 P2 — Người tô trên Android (⚠️ chưa kết luận về mức)

| Mục | Nội dung | Bằng chứng (tầng) |
|---|---|---|
| Định nghĩa · quy mô | 3.784 user Android 7 thị trường (hồ sơ GA4 14/05–17/09); 4.037 user mới Android 7 thị trường, 1.520 máy tính bảng (RET 14/05–16/09). Chi trả phí Android thật ≈0,2 triệu nên user Android gần như organic | GA4P, RET (T2); FB-096, FB-097 (T1) |
| Tiền, sau chuẩn hoá loại máy | Máy tính bảng Android 18/1.810 so với iPad 201/8.073; điện thoại Android 7/2.170 so với iPhone 17/1.225; OR 0,53 theo loại máy × nhóm nước, 0,55 ở 7 thị trường (11 người mua). Mức US 01–08 1,83% so với 2,75% (BI) chưa chuẩn hoá loại máy (máy tính bảng 28,1% user mới Android US so với 85,5% iOS) nên không dùng | D5 (T2); FB-124 |
| Bước hụt | Bấm → trả 25/814 (3,1%) so với iOS 211/1.131 (18,7%); bấm nhiều hơn iOS (23,4% người xem trên điện thoại Android bấm). Lỗi luồng hay đặc tính user chưa tách | D5; U-12 |
| Giữ chân | Không cao hơn iOS; có ý nghĩa hay không tuỳ định nghĩa D7 (D-01). Số 9,6% của hồ sơ không dùng: phần dôi là sự kiện tự động chỉ Android có | FB-123 (T2) |
| Đối thủ vắng Play | Lake, Pigment, Infinity không có trên Google Play. Hai cách đọc: khoảng trống cầu, hoặc app iPad-first bỏ Android vì Android trả kém. GB/CA/AU (0 chi): Android 6/819 (0,73%) so với iOS 67/2.866 (2,34%) khớp cách đọc thứ hai nhưng chưa chuẩn hoá loại máy | K5, GA4P (T1/T2) |
| Rào cản | Điểm Play en-US 3,3★ so với iOS US 4,7★; BUG 12/96 review Android | FB-125, FB-126 |
| Góc · KHÔNG nói | Khung Play chờ R1 #4 đọc luồng thanh toán. Không "bản Android của Lake/Pigment"; không "giống hệt bản iPad" | T4 |

### 3.3 DE/FR — chẩn đoán trước khi coi là nhóm thấp

| Mục | Nội dung | Tầng |
|---|---|---|
| Quan sát | Báo cáo Apple 23/2.752 (0,84%) so với 603/27.044 (2,23%) ở US/GB/CA/AU/VN; riêng iPad 22/2.467 so với 570/22.878. DE, FR ≈90% iPad nên cơ cấu thiết bị không giải thích | D1 (T1) |
| Bước hụt | Hai phần ba khoảng hụt xem → trả nằm sau cú bấm (Bảng 3) | D2 (T2) |
| Không riêng DE/FR | EEA không nói tiếng Anh trừ DE/FR cũng thấp: xem → trả 1,13%, bấm → trả 23/132 so với GB/CA/AU 36/104 (p = 0,004, khám phá) | D2 (T2) |
| Ngôn ngữ | App 2.1.5 khai AR, EN, FR, DE, HI, PL, PT, ES, VI (tra iTunes storefront DE ngày 29/09). Chuỗi paywall có dịch hay không vẫn chưa có bản ghi; VN có tiếng Việt mà bấm → trả cũng thấp (10/114), nên "chưa dịch" không cần để giải thích bấm → trả thấp. Ý (không khai tiếng Ý) thấp nhất ở xem → bấm | D9 (T1); D2 |
| Giá trong cửa sổ | Gói năm DE, FR 34,99 EUR gồm VAT (≈40 USD) so với US 39,99 USD chưa thuế: gần ngang. DE yearly_offer 34,99 = giá thường, tức "ưu đãi" không giảm (T1); FR offer 41,99 cao hơn giá thường 34,99 (T3, AppTweak) | FB-050, FB-055, FB-056 |
| Giải thích còn mở | (a) màn ưu đãi hiện giá không giảm hoặc cao hơn giá thường; (b) thói quen, phương thức thanh toán ở EU; (c) chuỗi paywall chưa dịch; (d) luồng xin đồng ý dữ liệu EU: GB 9,2% ngang CA+AU 8,7% ở xem → bấm, nhưng GB có hiện luồng đó không thì chưa biết | T4 |
| Bước rẻ nhất | #3 (một ngày). Đo bản sửa (R3): DE+FR 6 tuần chỉ thấy được mức tăng xem → trả ≥ 1,25 điểm (lên ≥ 1,9%); nhóm đối chứng phải là nước không có chi và không đọc locale mà 2.1.6 đổi | D2; E1 |

### 3.4 Khung thông điệp (D5)

Không khung nào có bằng chứng nối với người mua. PPO của Apple chỉ đổi icon, ảnh chụp, video xem trước; tên và subtitle giữ ở mọi nhánh (T3), nên phép thử "khung" trên trang store thực chất là phép thử bộ ảnh. R5 không chạy phép thử riêng trong Q4.

| Khung | Bằng chứng | Ngược chiều | Đề xuất (mức tin) |
|---|---|---|---|
| F1 Thư viện, phong cách cozy/cute | 21/107 review 4–5★ | Chỉ người ở lại; ít tranh miễn phí là lời chê lớn nhất (AP1); Pigment, Lake, Infinity đã dùng cả ba vế; thư viện AA 2,000+ so với Pigment 10,000+; "cute" chờ #1 | Không đưa vào Q4; bỏ vế "vẽ tay"; vế "phong cách cozy" xét lại sau R7 #6 và sau kết luận #1 (thấp) |
| F2 Thư giãn, "therapy" (hiện tại) | Mặc định ngành; subtitle US | Ngang bằng ba đối thủ | Giữ, vì không đổi là mặc định rẻ nhất |
| F3 Tự hào khi xong tranh | Reddit ngoài truy vấn động cơ | 36,5% thread mang flair khoe tranh, người bỏ dở không đăng | Chưa đủ bằng chứng |
| F4 Tô mọi lúc mọi nơi | Reddit: mang theo ≥ 10–11 thread; ngại bày bút 2 thread (FB-149) | T3 | Hàng chờ |
| Ảnh iPad + Apple Pencil | 94,6% đơn mới trên iPad (T1) | Chưa có số nào về ảnh iPad của AA | Đo bằng R7 #6; R5 không cấm |

Phương án cho F1 nếu Leader muốn thử (lịch thuộc R7): (A) thêm nhánh thứ ba vào R7 #6: đủ 11.720 lượt hiển thị/nhánh sau ≈18,7 ngày trong cửa sổ 22 ngày, nhưng MDE của R7 ở ngày 21 lên từ ≈ +14,7% thành ≈ +18,0%; (B) sau 07/12, chữ trên ảnh theo khung "phong cách cozy" đặt trên bộ ảnh thắng của R7 #6, ≈12,4 ngày cho +20%, rơi vào mùa lễ; (C) không thử trong Q4. **Khuyến nghị C** (độ tin trung bình): bằng chứng F1 yếu, vế "cute" bị cổng #1 giữ, và R7 #6 đã là phép đo duy nhất cho thông điệp trong Q4. Rào chắn R5 đề nghị R7 đọc kèm R7 #6 (không làm luật nhận vì Apple không cho người mua theo nhánh): đơn mới / lượt tải đầu US iPad cả trang, tỉ trọng review PAYWALL US, rating iOS US. Nền 3,53% của R7 gồm lượt hiển thị ASA; ASA có hiện nhánh PPO hay không là quy định nền tảng chưa kiểm (T3), R7 kiểm.

### 3.5 Phương án chiến lược và ý tưởng đã lọc

Kỹ thuật sinh ý tưởng: quét bất đối xứng trong số của chính báo cáo (thiết bị trên hai nền tảng, đối thủ chỉ có iOS, nước không chi, bước hụt chung), đảo mặc định ngành ("therapy"). 8 ý thô → 2 chọn, 2 dẫn sang báo cáo khác; persona theo tuổi loại từ đầu (người dưới 18 là AP2).

| # | Ý thô | Bất đối xứng dùng | Lọc | Kết quả |
|---|---|---|---|---|
| 1 | Persona theo màn hình lớn | iPad 2,34% so với iPhone 0,77% (T1); máy tính bảng Android 0,99% so với điện thoại 0,32% | Qua ngưỡng trên T1 ở 7 thị trường | Chọn (P1) |
| 2 | Sửa bước bấm → trả chung cho iPhone và DE/FR | Cùng một bước hụt ở hai nhóm thấp (Bảng 2, 3) | Rẻ, đảo ngược được | Chọn (#3) |
| 3 | ASA chỉ nhắm iPad sau 15/11 | Mạng xã hội mang iPhone; ASA cho chọn thiết bị (T3) | Đã có ở R7 #7 với trần | Dẫn R7 #7, R1 |
| 4 | Meta/TikTok có/không chữ "iPad" trong hook | — | Đo bằng đơn mới / lượt cài cần ≈3.040 lượt cài mỗi nhánh cho MDE +50% (≈140 triệu VND ở CPI 23.020); mọi ô Meta 22/9 trên trần (LF-05) | Loại trong Q4 |
| 5 | Android vào khoảng trống của đối thủ chỉ có iOS | Ba đối thủ vắng Play; máy tính bảng Android cũng trả nhiều hơn điện thoại | Hai cách đọc (3.2); Android thấp hơn iOS cùng loại máy (chiều) | Chưa quyết được; phép thử nhỏ chỉ sau R1 #4 |
| 6 | GB/CA/AU organic qua listing | 0 chi, ≈90% iPad | Thuộc R6, R7 | Dẫn R6 #4, R7 #1 |
| 7 | Khung "thư viện" thay "therapy" | Ba đối thủ cùng "Color Therapy" | F1 không khác đối thủ, va AP1 | Loại trong Q4 |
| 8 | Cộng đồng làm trụ thông điệp | 46,2% người mua iPad mở cộng đồng ≤ 24 giờ so với 26,3% | Tương quan cùng lúc; mốc thời gian chưa đủ lực (FB-211) | Chưa quyết được |

### 3.6 Anti-persona và luật chữ (#2; áp cho quảng cáo, listing, promo text)

| Luật | Căn cứ (tầng) |
|---|---|
| Không "no ads", "100% free", "free", không khung "thư viện lớn nhất"; được viết "free to start, Premium optional" | App có quảng cáo có thưởng (ad_reward 317 lượt 14/05–27/09), Admob 1,04% Re; paywall; AP1; Pigment 10,000+ (T1/T2/T3) |
| Không "no AI", "100% hand-drawn", "vẽ tay" khi chưa có bản ghi nguồn gốc tranh | Listing tự khai "2,000+ hand-crafted artworks"; một review US tố tranh "ai generated"; ai_* chỉ bắn 5 lần trên bản Android cũ (FB-083) (T1/T2) |
| Không giấc ngủ, lời hứa y khoa ("therapeutic" chỉ trong trích dẫn user); mandala nếu dùng chỉ là hoa văn thị giác, không mang nghĩa tâm linh | Brand safety toàn cục |
| Không tên đối thủ | Quy định 2.3.7 (R7 #1, T3) |
| Không hình, lời hướng tới người dưới 18; quảng cáo nhắm ≥ 18 | AP2; xếp hạng 4+ là xếp hạng nội dung, không phải đối tượng, nhưng pháp lý xét nó trong #1 (T1/T3) |

Bỏ ở bản 4: "hook mặc định không nhắc iPad". Căn cứ duy nhất là M1–M4 ('Gấu tím' có iPad trong hook, CPI 59.435, 19 lượt cài; 'GT1', 'CZ2' không nhắc thiết bị), lẫn thời điểm và chiến dịch; CPI cũng là thước đo sai cho một hook có thể tự lọc thiết bị. AI Studio hoặc Gems ra mắt → xét lại luật "no AI". D1 "AA không phải là gì" thuộc R2; R5 chuyển hai dữ kiện ngược chiều (AA có quảng cáo có thưởng; AA có chế độ tô theo số, 2,6% user tô dùng; FB-199).

### 3.7 Dữ liệu tuổi, dữ liệu cá nhân và pháp lý (cho Product, pháp lý; không phải persona)

- **Bề mặt dữ liệu (D7, D8):** (1) 3 file từng user trong git, commit c306f023: us_ca_tablet_peruser (5.971 dòng: nước, user_pseudo_id, số sự kiện, ngày dùng, is_purchaser), us_ca_tablet_newuser_day0 (3.860 dòng), ca_peruser_behavior (63 dòng), tổng 9.894 dòng; user máy tính bảng US/CA 20/08–23/09; không có cột tuổi, nhưng user_pseudo_id nối được với bảng export. (2) Bảng export GA4 BigQuery: từng user, tham số age trên obd_age_click. (3) Câu hỏi tuổi còn chạy: obd_age_click 01–24/09 có 560 user (183 iOS, 377 Android). (4) Ký tên: obd_sign_click 5.453 user iOS, 2.279 Android; GA4 chỉ nhận tham số chuẩn, app lưu gì chưa biết. Nhập tên: obd_name_click 2 lượt, không có tham số chứa tên. (5) Cộng đồng: community_publish_click 356 user iOS, 119 Android; 27,4% user mới iOS mở màn cộng đồng ngày đầu. (6) Admob chạy toàn app; quảng cáo tới từng user dưới 13 tuổi không đo được vì không có ad_impression (U-07). (7) File tổng hợp ga4_profile_AA_20260514_20260917.csv (commit 1ad0f400) chỉ có số đếm gộp: rủi ro thấp.
- **Mẫu tuổi:** 2.050 người trả lời (3,6% của 57.694 user mới), luồng onboarding cũ, 56,4% Android, ≈81% ngoài 7 thị trường: under_13 312, 13_18 523, 19_24 774, 24_34 268, 34_44 63, over_44 110; người mua 8. Mẫu không đại diện: chỉ dùng cho sự hiện diện dữ liệu, không dùng cho JTBD hay tỉ trọng rủi ro (FB-210, FB-217; Bảng C1). Không đặt target tỉ lệ trả lời tuổi; theo dõi hoàn tiền App Store, Google Play và review nhắc "my kid" trong tháng 12.
- **Danh mục luật cần rà (T3, pháp lý tự kiểm hiệu lực):** COPPA, gồm bản sửa có hạn tuân thủ 22/04/2026; nội dung do trẻ dưới 13 tuổi đăng là một dạng thu thập. GDPR-K. UK Children's Code (người dưới 18, có chuẩn về kỹ thuật thúc đẩy; paywall hiện trung vị 1,44 giây sau onboarding, FB-041). Texas SB 2420 (hiệu lực 06/2026, ngày toà cho thi hành lệch giữa các nguồn, D-04) và luật cùng loại ở Utah, Louisiana. Families Policy của Google Play; quy định dữ liệu trẻ em của Apple. Tỉ trọng Texas trong đơn mới không đo được tác động của SB 2420 (luật chỉ chạm người dưới 18, báo cáo Apple không có tuổi), nên R5 bỏ phép kiểm này và không nói gì về nghĩa vụ tuân thủ.
- **Giả thuyết B (giải thích cạnh tranh cho chênh iPad; không nhắm, không dựng góc):** một phần iPad là máy dùng chung trong nhà, trẻ dùng, người lớn trả. Tín hiệu yếu: 4/107 bài Reddit là cha mẹ tìm app cho con (T3). Bước rẻ nhất: tín hiệu tuổi của store (Declared Age Range của Apple, Age Signals của Google Play; T3).

### 3.8 Next Steps — mục tiêu bác bỏ được

| Priority | Action | Metric (mẫu số) | Nền (cửa sổ) | Ngưỡng khai trước · sai số | Owner / Timeline |
|:---:|---|---|---|---|---|
| P1 | #1 Rà pháp lý | Bản ghi kết luận: mức rủi ro từng mục, việc phải sửa, hạn chót | Chưa có | Chưa có kết luận → không mở ô trả phí mới, không đổi listing theo hướng "cute" hoặc hình hướng tới trẻ. Kết luận "cao" ở mục nào → việc sửa có hạn trước mọi thay đổi đó | DucND, SanDK / kết luận ≤ 09/10 |
| P1 | Độ bền P1 | Chênh tuyệt đối đơn mới / lượt tải đầu, iPad − iPhone, 7 thị trường, bỏ ngày có đợt quảng cáo mạng xã hội (báo cáo Apple) | +1,51 [1,17; 1,84] (14/05–17/09) | Kỳ 19/10–15/11, một đoạn giá US theo lịch R1: cận dưới 95% > 0 → giữ P1; cận trên 95% < 0,5 điểm (một phần ba chênh hiện tại) → bỏ trục thiết bị; còn lại chưa quyết được. Khoảng ≈ ±0,68 điểm; iPhone ≈7,5 sự kiện nên chỉ đọc chiều. Đọc kèm Bảng 2 cùng kỳ (Extractor khai truy vấn vào sổ định kỳ) | Product Marketing - TrangTTQ / đọc 18/11 |
| P2 | #3 Bấm → trả | Xem → trả, người mua / người xem paywall (GA4) | iPhone 7 thị trường 17/708 (cohort 23/08–17/09); DE+FR 6/888 (23/08–24/09) | Quay xong ≤ 05/10; thấy lỗi → R3 đặt ngưỡng cho bản sửa, nhóm đối chứng không chi và không đọc locale 2.1.6 đổi; không thấy lỗi → hạ (d) | DucND; TamKTM (R3) / ≤ 05/10 |
| P3 | Khung sau R7 #6 | CR lượt cài / lượt hiển thị theo nhánh (Apple) | Theo R7 | Chỉ mở khi #1 có kết luận và R7 #6 đã đọc; ≥ 11.720 lượt/nhánh cho +20% | TrangTTQ / quyết 08/12 |
| P3 | Gia hạn GB/CA/AU | Gia hạn gói tháng lần 1 / thuê bao gói tháng | US 45/97 · GB/CA/AU 4/20 (bắt đầu 14/05–31/07) | Chỉ theo dõi; đọc khi GB/CA/AU ≥ 30 sự kiện, không gắn hành động trước đó | TrangTTQ / hằng tháng |
| P3 | Android; đối thủ ra Android; AA ra AI Studio, Gems | Theo R1 #4; bản Android của Lake/Pigment/Infinity; sự kiện ai_*, gem trên bản 2.x | Theo R1 #4 · 0 / 0 | Khung Play chỉ mở khi R1 #4 bác lỗi luồng; đối thủ hoặc AA ra tính năng → xét lại P2 và luật chữ | DucND; TrangTTQ / theo R1, hằng tháng |

## 4. Note

### Phương pháp phân tích
- Trục persona: báo cáo bán Apple, lượt tải đầu 1F và đơn mới theo `Country Code` × `Device`, report_date 14/05–17/09, chỉ iPad và iPhone; cắt theo đoạn giá US và bỏ ngày có đợt quảng cáo mạng xã hội; Mantel–Haenszel theo nước × tháng.
- Phễu theo thiết bị: user có first_open 23/08–17/09 (event_date), device.category của first_open, sự kiện trong 7 ngày; hai truy vấn BigQuery 29/09 (2,3 GiB mỗi truy vấn), chạy thử trước.
- Paywall theo nước: user iOS trong cache GA4 23/08–24/09, nước = nước thấy đầu tiên. Máy Android của đơn Google Play phân loại theo mã model (gt*, TB*, *wifi, *cheets = máy tính bảng; 3 mã chưa rõ). Ngưỡng: khoảng 95% không chứa 0 và mỗi nhóm ≥ 30 sự kiện; ô dưới 30 chỉ đọc chiều. MDE: hai phía 5%, lực 80%, xấp xỉ chuẩn.

### Caveats
- Chênh iPad là quan sát trên người tự chọn thiết bị; lượt cài iPad mua bằng quảng cáo có chuyển đổi như iPad organic hay không chưa đo (U-26).
- GA4 và Apple đếm khác đơn vị (user theo máy so với Apple ID); Bảng 2 dùng để khoanh bước, không dùng để thay số Apple.
- Mọi thứ hạng keyword trên đĩa là iPhone (FB-160) trong khi 94,6% đơn mới trên iPad; hồ sơ GA4 trùng kỳ nghỉ hè nên áp P1 cho 11–12 là ngoại suy theo mùa; Reddit và review tự chọn người viết, chỉ dùng thứ tự.

### Tự soát 7 nguyên tắc chống suy luận ngược

| Nguyên tắc | Kết quả |
|---|---|
| Sequence | Bảng 1–4 dựng trước persona; ba phép so chính khai trước và hiệu chỉnh Holm |
| Evidence chain | Tín hiệu (D1) → bước hụt (Bảng 2) → hành động sửa bước đó (#3) → đo bằng xem → trả; persona → thông điệp chưa có mắt xích nên ghi "chưa quyết được" |
| Falsifiability | Mỗi dòng 3.8 có nền, mẫu số, ngưỡng, sai số, hoặc ghi "chưa quyết được" |
| Mechanism | Năm giải thích cho chênh iPad, khoanh bước bấm → trả; DE/FR bốn giải thích, thêm mẫu hình EEA |
| No labels | Persona theo thiết bị đo được; anti-persona theo review và câu trả lời tuổi; không nhãn "nói tiếng Anh", "người lớn" |
| Alternatives | 8 ý thô, 5 khung, 3 phương án cho F1 kèm chi phí |
| Non-obvious | Chiều máy tính bảng lặp lại trên Android; iPhone và DE/FR hụt cùng một bước |

## Phụ lục A — Sổ bằng chứng

| id | Claim | Value | File + filter | Tier |
|---|---|---|---|---|
| D1 | Đơn mới / lượt tải đầu theo thiết bị × nước | Bảng 1; 7 thị trường iPad 592/25.345, iPhone 34/4.418; ngoài 7 thị trường 213/21.205 và 11/2.936; 6 nước trừ US 142/7.709 và 8/1.263 | ASCS, report_date 14/05–17/09, Device là iPad hoặc iPhone; 1F Units; IAY `Subscription` = New Units; theo `Country Code` | T1 |
| D1b | Độ vững | bỏ ngày 08–12/09, 16–17/09: 551/24.200 và 30/3.892; 4 đoạn giá (Bảng 1); MH OR nước × tháng 3,28, chênh 1,67 điểm; iPhone ngày có đợt 4/526 | ASCS như D1; ngày có đợt từ PAID (Meta, TikTok US > 1 triệu/ngày) | T1 |
| D2 | Paywall iOS theo nhóm nước | Bảng 3; DE+FR 888 / 48 / 6; GB/CA/AU 1.162 / 104 / 36; EEA không nói tiếng Anh trừ DE/FR 2.028 / 132 / 23; Fisher bấm → trả DE+FR so với GB/CA/AU p = 0,0058 | GA4C, platform = ios, user có paywall_scr_view; nước = nước của sự kiện sớm nhất; EEA = 27 nước EU/EEA/CH không nói tiếng Anh | T2 |
| D4 | Mua chéo máy; GA4 so với Apple | 3F 7 thị trường iPad 2.734, iPhone 1.006; ≈59 đơn iPad chuyển nhóm xoá chênh, ≈31 đơn hạ tỉ số về 1,5; US 23/08–17/09: 1F iPhone 775, iPad 2.737; đơn mới 23/08–24/09 15 và 131 | ASCS 3F, 1F, IAY New theo Device; D5 | T1 / T4 |
| D5 | Phễu theo thiết bị, user mới | Bảng 2; iPad 7 thị trường: người mua 143, Free Mode ≤ 24 giờ 96,5% so với 79,6%, cộng đồng ≤ 24 giờ 46,2% so với 26,3%; Android OR theo loại máy × nhóm nước 0,53 | GA4 BigQuery 29/09: first_open 20260823–20260917, device.category, geo.country, sự kiện ≤ 7 ngày (paywall_scr_view, paywall_upgrade_click, paywall_payment_complete, in_app_purchase; color_fm_scr_view, community_scr_view ≤ 24 giờ) | T2 |
| D6 | Đơn Google Play theo loại máy | 7 thị trường 47 đơn mới 14/05–17/09: máy tính bảng 25, điện thoại 19, chưa rõ 3; US 17 · 9 · 1 | PlayGCS_Sales_2026-05..09, Financial Status = Charged, Subscription, Order Number không có '..', `Device Model` | T1 (phân loại T4) |
| D7 | Tham số sự kiện onboarding, cộng đồng | 01–24/09: obd_age_click 183 iOS / 377 Android user (tham số age 6 giá trị); obd_sign_click 5.453 / 2.279; obd_name_click 2 lượt; community_publish_click 356 / 119; không tham số nào chứa tên | GA4 BigQuery 29/09, UNNEST(event_params), chỉ đếm khoá, không đọc giá trị | T1 (bản ghi export) |
| D8 | File từng user trong git | us_ca_tablet_peruser 5.971 dòng; us_ca_tablet_newuser_day0 3.860; ca_peruser_behavior 63; cột user_pseudo_id; commit c306f023 | git ls-files products/AA/Raw Data + dòng đầu từng file; _cache không theo dõi (.gitignore dòng 23) | T1 |
| D9 | Ngôn ngữ, xếp hạng app | 2.1.5: AR, EN, FR, DE, HI, PL, PT, ES, VI; 4+ | itunes.apple.com/lookup?id=6744361460&country=de và us, 29/09 | T1 (lời khai) |
| D10 | Review iOS 1–3★ của AA | 16/22 khớp free/pay/paid/locked/unlock/subscri/premium/money/price/expensive/cost; US 29/06 "213 only 13 free… ai generated" | asc_reviews_AA_2025-04-01_2026-09-25.csv, rating ≤ 3 | T2 |
| D11 | Mô tả đối thủ US | Pigment, Lake, Infinity như Bảng 4 | ATMETA, country = us, description | T3 |
| D12 | Flair khoe tranh | 666/1.826 thread ngoài 4 truy vấn động cơ (36,5%) mang DIGITAL COLORING, COMPLETED, My Artwork, WIP | RDT, thread không có truy vấn hobby/stress/relaxing/anxiety | T3 |
| RET | Giữ chân theo thiết bị | iOS 7 thị trường D1 tablet 25,28%, mobile 19,08%; D7 4,14%, 3,20%; rời ngày 0 56,74%, 65,27%; trừ US D1 25,42%, 20,16%; Android tablet 1.520/4.037 | RET, cộng nhóm UAC và không UAC | T2 |
| GA4P | Hồ sơ | Android 7 thị trường 3.784 user; GB/CA/AU Android 6/819, iOS 67/2.866; iOS 7 thị trường theo paywall_source, noti_permission (3.1) | GA4P, dim = _all, paywall_source, noti_permission | T2 |
| E1 | Tính toán | Độ bền 28 ngày: iPad ≈5.588, iPhone ≈974 lượt tải, iPhone ≈7,5 sự kiện, ±0,68 điểm; PPO 1.883 lượt hiển thị/ngày: 2 nhánh MDE +14,7%, 3 nhánh +18,0% ở ngày 21, 11.720/nhánh sau 18,7 ngày; phép thử quảng cáo 3.038 lượt cài/nhánh (nền 2,5% đơn mới / lượt cài, MDE +50%, 2 × 3.038 × 23.020 ≈ 140 triệu); cận trên #3: iPhone 93,5 người bấm/30 ngày × 15,9 điểm ≈ 14,9; DE+FR 26,9 người xem/ngày × 30 × 2,42 điểm ≈ 19,6; MDE xem → trả DE+FR 1,25 điểm; Holm 3 phép so chính | calc_v4.py (Phụ lục B) | T4 |
| FB-121, FB-122 | Tiền theo thiết bị; tablet | US 06–08 iPad 17.169, iPhone 4.349 VND/lượt tải đầu; tablet user mới iOS US 85,5%, GB/CA/AU 89,8–90,4% | ASC Sales × FX; RET | T1 / T2 |
| FB-050, FB-055, FB-056, FB-070 | Giá DE/FR | Gói năm 34,99 EUR từ 09/08 (49,99 trước đó ở DE); DE offer 34,99 = giá thường; FR offer 41,99 (AppTweak) | ASC Sales New; AppTweak at_iaps | T1 / T3 |
| FB-124, FB-128, FB-123, D-01 | Android | US 01–08 65/3.556 so với 833/30.299 (BI); bấm → trả US 4/95 so với 155/640; D7 giao diện 142/3.998 so với 404/9.276 | salesPkgMix ÷ BM NUT; GA4C | T2 |
| FB-125, FB-126, K5 | Android: điểm, lỗi, đối thủ | Play en-US 3,298★, iOS US 4,70★; BUG 12/96; Lake, Pigment, Infinity chỉ có iOS | AppTweak; corpus_coded.csv; COMP | T1 / T2 / T3 |
| FB-145, FB-139, FB-041 | Review, paywall | thư viện/phong cách 21/107; PAYWALL 63, ít tranh miễn phí 29–30; paywall trung vị 1,44 giây sau obd_complete_click | R4; GA4C | T2 |
| FB-146, FB-147, FB-148, FB-149, X1 | Reddit | Bảng 4; 36/36 bài nhắc iPad từ truy vấn 'ipad'; Procreate 326/3.611, nghề 9 | RDT | T3 |
| FB-166, K4 | Subtitle, listing AA | "Color Therapy" ở ba đối thủ; AA "2,000+ hand-crafted artworks" | iTunes lookup 28/09; ATMETA | T1 / T3 |
| FB-164 | Nền CR trang store US | 466/13.183 = 3,53% (20–26/09), gồm lượt hiển thị ASA | ASC Impression/Install StoreSearch US | T2 |
| FB-210, FB-217, FB-211 | Tuổi; chủ đề; cộng đồng | 3.7; 'cute' US 8.712/13.417; cộng đồng ngày đầu 2.543/9.298 | GA4P dim = age, theme; GA4C | T2 |
| FB-219, D-04 | SB 2420 | hiệu lực 06/2026; ngày cho thi hành lệch giữa nguồn | báo pháp lý thứ cấp | T3 |
| FB-038 | Gia hạn gói tháng | US 45/97, GB/CA/AU 4/20 (p = 0,045) | ASCE, Renew + Renewal from Billing Retry | T1 |
| FB-082, FB-083, FB-035, FB-199 | Quảng cáo, AI | ad_reward 317 lượt; ai_* 5 lượt; Admob 8.804.925 = 1,04% Re; tô theo số 2,6% | GA4 BQ; BM | T2 |
| LF-05, M1–M4 | CPI | Mọi ô Meta 22/9 CPI 25.359–63.123; 'GT1' 19.283 (49), 'CZ2' 20.530 (592), 'Gấu tím' 59.435 (19) | file gộp paid ads; META §4, §9.2 | T2 |
| R6-B2, R7-6 | Trần, PPO | R6: US iPad 15.751, iPhone 3.990 (khoảng 2.400–6.700); R7 #6 PPO 16/11–07/12, nhận ≥ +10% với độ tin Apple ≥ 90%, +20% cần 11.720/nhánh | R6 Bảng 2; R7 dòng 54, 197, KW63 | T1 / T4 |
| D3 | Tỉ trọng Texas (không dùng) | 19/227 → 59/435 | ASCE, State = TX | T1 đếm |

## Phụ lục B — Ký hiệu đường dẫn và lệnh tính lại

**Ký hiệu:** ASCS = products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-0[4-9].csv · ASCE = …/ASC Sales/subscription_event/AA_asc_subscription_event_2026-*.csv · GA4P = products/AA/Raw Data/GA4/profile/ga4_profile_AA_20260514_20260917.csv · GA4C = products/AA/Raw Data/GA4/_cache/slim_20260823..20260924.csv.gz · RET = products/AA/Raw Data/GA4/adhoc/market_device_retention_AA_2026-05-14_2026-09-16.csv · PAID = products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv · ATMETA = Raw Data/Market Metrics/art/2025/AppTweak/at_metadata_6744361460-1183717726_us-gb-ca_2025-09-01_2026-09-24.csv · RDT = Raw Data/Social Data/research_voice/art/art_coloring_voice_20260925/reddit_raw_posts_en.csv · COMP = knowledge-base/vertical/art/competitors.md · META = products/AA/Reports/UA/all_ua_facebook_20260914_meta-creative-effectiveness_2026-01_2026-09.md · SCR = thư mục làm việc của phiên (C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad) · sổ dữ kiện chung = SCR/factbase/aa_factbase.md · bản 3 sao lưu = SCR/conv/R5_v4/R5_v3_backup.md

**Lệnh tính lại (PYTHONIOENCODING=utf-8, chạy ở gốc repo):**
- D1, D1b, D4: `python SCR/conv/R5_v4/asc_v4.py` (Bảng 1, 4 đoạn giá, bỏ ngày có đợt, MH nước × tháng, 3F, lượt tải iPhone US theo ngày).
- D2: `python SCR/conv/R5_v4/paywall_v4.py` (Bảng 3, Fisher, tách log).
- D5: `python scripts/ga4_bq_query.py --product AA --max-gb 30 --dry-run --sql "$(cat SCR/conv/R5_v4/bq_device_funnel_both.sql)"` rồi chạy lại không có `--dry-run` (2,3 GiB); bảng người mua với Free Mode, cộng đồng: SCR/conv/R5_v4/bq_device_funnel.sql. Kết quả lưu cạnh file SQL (.csv). Cohort `first_open` 20260823–20260917 theo `user_pseudo_id` × `platform`, `ANY_VALUE(device.category)`, `ANY_VALUE(geo.country)`; sự kiện cùng user, cùng platform, trong 7 × 86.400.000.000 micro giây.
- D7: cùng lệnh với SCR/conv/R5_v4/bq_obd_params.sql (5,6 GiB; chỉ đếm khoá tham số và số giá trị khác nhau, không đọc giá trị).
- D6: đọc PlayGCS_Sales theo bộ lọc D6, phân loại `Device Model` theo luật ở §4.
- D8: `git ls-files "products/AA/Raw Data"` rồi đọc dòng đầu từng file CSV tìm `user_pseudo_id`.
- D10, D11, D12, RET, GA4P: pandas theo bộ lọc Phụ lục A. E1: `python SCR/conv/R5_v4/calc_v4.py`.
- Mã FB-, LF-, D-, DNU-, U-: dòng cùng mã trong sổ dữ kiện chung (nguồn, bộ lọc, kết quả của hai lần tính độc lập). Mọi số dùng trong phần chính đã ghi file và bộ lọc ở Phụ lục A để tính lại từ dữ liệu trong repo.

## Phụ lục C — Bảng hỗ trợ

### Bảng C1 — under_13 theo ô (hồ sơ GA4 14/05–17/09; luồng onboarding cũ)

| Thị trường | iOS under_13 / người trả lời | Android under_13 / người trả lời |
|---|---|---|
| US | 29/172 | 7/44 |
| GB | 1/22 | 4/9 |
| CA | 2/13 | 2/10 |
| AU | 1/6 | 0 người trả lời |
| DE | 0/11 | 2/9 |
| FR | 1/25 | 1/9 |
| VN | 5/39 | 2/14 |
| Ngoài 7 thị trường | 50/605 | 205/1.062 |
| **Tổng** | **89/893** | **223/1.157** |

Chỉ dùng để khoanh nơi dữ liệu đã lưu cho pháp lý (3.7), không dùng làm tỉ trọng rủi ro.

## Phụ lục D — Phản hồi góp ý vòng 29/09/2026

Vòng 29/09/2026 (12 Critical, 6 Major, 3 Minor): chấp nhận 15, chấp nhận một phần 6, bác 0. **Các vòng trước:** vòng 26/09 (9 Critical, 5 Major, 7 Minor): chấp nhận 15, một phần 6 — đổi mục tiêu CPI theo trần R1, bỏ loại trừ nhắm chọn suy từ nhãn, tính lại giữ chân chỉ đếm event giao diện, đưa cổng tuổi lên đầu. Vòng 28/09 (15 Critical, 6 Major, 4 Minor): chấp nhận 9, một phần 16 — dựng lại trục persona theo thiết bị trên báo cáo Apple, bỏ nhãn "nói tiếng Anh", đồng bộ R1 bản 4, bỏ phép thử Meta và trang tuỳ chỉnh Comp, hạ thứ tự động cơ xuống T3.

| # | Điểm được nêu (tóm tắt) | Kết luận | Đã xử lý thế nào | Bằng chứng |
|---|---|---|---|---|
| C1 | PPO #4 không đo được khung (tên, subtitle giữ nguyên), nền một tuần, MDE +22% không có nền, ngày quyết rơi vào BFCM | Chấp nhận | Bỏ #4; F1 không vào Q4; ba phương án kèm chi phí trên lịch R7 (3.4); ghi nền 3,53% gồm ASA và việc kiểm quy định ASA với PPO là của R7. Không dời vào 29/09–18/10 vì vế "cute" chờ #1 | E1, FB-164, R7-6 |
| C2 | F1 chọn từ người đã ở lại, chốt chỉ bằng CR lượt cài | Chấp nhận | Thêm review 1–3★ (16/22 nhắc trả tiền, khoá); khung "thư viện lớn" vào luật chữ; bỏ vế "vẽ tay"; rào chắn đọc kèm cho R7 #6 | D10, FB-139 |
| C3 | #4 trùng trang, cửa sổ với R7 #6; luật #2 chặn R7 #6 | Chấp nhận | Bỏ #4; bỏ luật "hook không nhắc iPad"; luật chữ ghi rõ áp cho quảng cáo, listing, promo text và không chặn ảnh iPad + Apple Pencil | R7-6 |
| C4 | Chẩn đoán DE/FR sai bước; chỉ số bấm thay vì trả | Chấp nhận | 3.3 viết lại theo bấm → trả (p = 0,006, tách log −0,50/−1,02); thêm mẫu hình EEA, VN, Ý, Mexico; sửa U-14 theo tra iTunes (app khai de, fr); chỉ số đích là xem → trả; tác động thành khoảng 0 đến ≈ +19 | D2, D9, E1 |
| C5 | Phép so trước–sau của #3 nhiễu từ thiết kế (2.1.6, BFCM, đối chứng có chi) | Chấp nhận | R5 bỏ phép so trước–sau; #3 là sửa sau khi quay luồng, R3 đo; ghi điều kiện đối chứng (không chi, không đọc locale 2.1.6 đổi), MDE 1,25 điểm. Đã kiểm: TikTok reach Global 17/9 có chi ở GB, CA, AU 19–22/09 | D2, E1, TikTok geo |
| C6 | "Rủi ro lớn nhất" chỉ vào file tổng hợp vô danh; file có định danh user nằm trong git | Chấp nhận | Chốt và #1 chuyển sang file từng user: 3 file, không phải 2 (thêm us_ca_tablet_newuser_day0, 3.860 dòng); thêm bảng export BigQuery, câu hỏi tuổi còn chạy, bước ký tên; gỡ khỏi git kể cả lịch sử cần Leader xác nhận. Bước nhập tên chỉ còn 2 lượt và không gửi tên lên GA4 | D7, D8 |
| C7 | Rà pháp lý thiếu luật, thiếu bề mặt; cổng 3.8 mở khi có bất kỳ bản ghi nào | Chấp nhận | Thêm UK Children's Code, cộng đồng, Families Policy, quy định Apple, luật bang cùng loại, COPPA bản sửa (T3); metric là bản ghi kết luận; cổng mở theo kết luận và áp cho listing "cute"; ghi chi phí khi không làm | D7, 3.7 |
| C8 | Luật "hook không nhắc iPad" không bằng chứng, không đường bác | Một phần | Bỏ luật. Không lên lịch phép so trên Meta/TikTok: đo bằng đơn mới / lượt cài cần ≈3.040 lượt cài mỗi nhánh (≈140 triệu) cho MDE +50%, và mọi ô Meta 22/9 đã trên trần; phép đo thông điệp iPad trong Q4 là R7 #6 | E1, LF-05, M1–M4 |
| C9 | Cơ chế chênh iPad/iPhone tách được một phần bằng file có sẵn | Chấp nhận | Ghi RET (D1 tỉ số 1,32); thêm phễu theo thiết bị trên BigQuery: xem, bấm như nhau, hụt ở bấm → trả; thêm (d) luồng mua trên iPhone, (e) mua chéo máy; iPhone vào #3 cùng chuẩn với DE/FR | RET, D5, D4 |
| C10 | P2 "Android trả thấp" là nghịch lý Simpson | Một phần | Chuẩn hoá loại máy trên cùng cohort GA4: Android vẫn thấp hơn iOS cùng loại máy (OR 0,53; máy tính bảng 18/1.810 so với 201/8.073), nên vế "trong cùng loại máy chiều có thể đảo" không đứng; nhưng 7 thị trường chỉ 11 người mua nên P2 hạ xuống chỉ đọc chiều, bỏ số US 1,83%/2,75%, gỡ khỏi lý do treo 3.5 #5 | D5, GA4P |
| C11 | "Trục thiết bị mạnh hơn trục thị trường" đứng trên một cách chia, đổi thước đo | Chấp nhận | Bỏ câu so hai trục; khoanh P1 trong 7 thị trường (85,2%, 94,6%); ghi chênh trong cùng iPad theo nước và hàng ngoài 7 thị trường (+0,63; tỉ số 2,7); "ngang" thành "chưa phân biệt được" | D1 |
| C12 | Tỉ số iPad/iPhone chưa vững: cỡ mẫu, nhiễu kênh, mua chéo máy, chế độ giá | Một phần | Thêm 4 đoạn giá, bỏ ngày có đợt (+1,51), MH nước × tháng (OR 3,28), báo cả chênh và tỉ số; bỏ mệnh đề "(c) bị loại một phần"; ngưỡng mua chéo máy ≈59 đơn; trần iPhone ghi là ước lượng theo kỳ. Không nhận "tỉ số ổn định hơn nếu báo chênh": chênh cũng đổi từ +1,38 đến +2,85 | D1b, D4 |
| M1 | Persona chỉ là phân khúc thiết bị, không so người mua với người không mua, anti-persona là nhãn | Một phần | Thêm so người mua với người không mua trên iPad (D5, GA4P); AP2 cũ bỏ, AP1 dựa trên review 1–3★ của AA, AP2 mới là người dưới 18 đo được; liệt kê quyết định persona đổi (3.1). JTBD vẫn "chưa có bằng chứng": không có khảo sát | D5, D10 |
| M2 | Mã bằng chứng và lệnh tính lại nằm trong thư mục tạm | Một phần | Mọi số phần chính có file và bộ lọc trong repo ở Phụ lục A để tính lại. Chuyển sổ dữ kiện chung (dùng chung R1–R7) và script vào repo không thuộc phạm vi sửa của R5 vòng này; đã chuyển cho bước nghiệm thu | Phụ lục A, B |
| M3 | Hơn 16 phép so không hiệu chỉnh; hoãn chi GB/CA/AU theo ô 4/20 | Chấp nhận | Khai trước ba phép so chính, Holm (đều < 0,01); các phép khác là khám phá; gia hạn GB/CA/AU chỉ theo dõi | E1, FB-038 |
| M4 | F1 "khác đối thủ" chỉ nhờ so title, subtitle | Chấp nhận | So mô tả: Pigment, Lake, Infinity đã dùng cả ba vế; bỏ câu "khác đối thủ" | D11 |
| M5 | Phép kiểm Texas không có lực nhưng đọc như lời trấn an | Chấp nhận | Bỏ kết luận; ghi phép kiểm không nói gì về tác động lên người dưới 18 hay nghĩa vụ tuân thủ; một định nghĩa đơn mới ở Scope | 3.7, D3 |
| M6 | F3 là hệ quả của việc ai đăng bài | Chấp nhận | 666/1.826 thread (36,5%) mang flair khoe tranh (phản biện đếm 700/1.905 trên tập rộng hơn); F3 thành "chưa đủ bằng chứng" | D12 |
| m1 | Không ý nghĩa thống kê bị đọc thành không hiệu ứng | Chấp nhận | "Chưa đủ lực" cho cộng đồng, chủ đề 'cute'; luật độ bền: giữ khi cận dưới > 0, bỏ trục chỉ khi cận trên < 0,5 điểm, không theo "khoảng chứa 0" | 3.5, 3.8 |
| m2 | Nhãn, mẫu số, tên file không nhất quán | Một phần | Ghi nguồn 3.784 (hồ sơ) và 4.037 (RET); một định nghĩa đơn mới và người mua GA4 ở Scope. Giữ tên file ngày 20260926 vì R1–R7 và sổ dữ kiện chung dẫn đường dẫn này | 3.2, Scope |
| m3 | Đối thủ vắng Play chỉ đọc một chiều | Chấp nhận | 3.2 và 3.5 #5 nêu hai cách đọc, số GB/CA/AU, và điều kiện phép thử nhỏ sau R1 #4 | GA4P, K5 |

**Số bị loại ở bản 4:** "Rủi ro pháp lý lớn nhất là ga4_profile" → 3 file từng user; "hook mặc định không nhắc iPad" → bỏ; "#4 PPO F1 16–26/11" → bỏ; "F1 khác đối thủ" → mô tả đối thủ đã dùng cả ba vế; "trục thiết bị mạnh hơn trục thị trường" và "VN ngang GB+CA+AU" → không so trục, "chưa phân biệt được"; "(a) và (b) không tách được", "(c) bị loại một phần" → Bảng 2, 3.1; "Android trả thấp hơn iOS có ý nghĩa ở US" → chiều sau chuẩn hoá loại máy; "không thấy luật Texas làm giảm đơn mới" → bỏ; "xem → bấm DE+FR ≥ 8,3%" → xem → trả; "0 đến +4 đơn mới/tháng" → cận trên +19; "ngôn ngữ paywall de/fr không có bản ghi" → app khai de, fr; "0 chi GB/CA/AU 14/05–21/09" → 14/05–18/09 (TikTok reach 19–22/09); trần R6 3.697 · 15.503 → 3.990 · 15.751; "cộng đồng: không phát hiện chênh", "cute không phải lý do mua" → chưa đủ lực. Số bỏ ở bản 1–3: bản 3 sao lưu (Phụ lục B).

**Kill Question:** #1 không đóng bằng file tổng hợp. Đối tượng rà chính là 3 file từng user trong git (5.971 + 3.860 + 63 dòng, user máy tính bảng US/CA), bảng export BigQuery có tham số age, câu hỏi tuổi còn nhận câu trả lời trong 09/2026, bước ký tên và đăng bài cộng đồng; DucND, SanDK chịu trách nhiệm, Leader xác nhận việc gỡ khỏi git kể cả lịch sử. Cổng 3.8 mở theo kết luận của bản ghi: chưa có kết luận thì không mở ô trả phí mới và không đổi listing theo hướng "cute"; R5 không đưa khung cute lên trang mặc định trong Q4.
