# Tiếng nói khách hàng — Artasy, 9 app đối thủ và cộng đồng Reddit, 04/2025–09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-28 (bản sửa lần 4)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** researcher + brand-auditor Mode E (Đợt 2, bước 2.2; bản sửa lần 4 sau phản biện The Evil bản 3 ngày 29/09/2026: thêm một truy vấn GA4 theo loại máy, số kinh doanh theo tháng, sự kiện thuê bao của Apple, lịch phát hành, lượt cài theo kênh)
**Period so sánh:** không so kỳ. Review AA 18/04/2025–21/09/2026; review đối thủ 25/09/2024–24/09/2026, độ nhạy 12 tháng; Reddit tới 24/09/2026; cohort user mới GA4 14/05–17/09/2026 (sự kiện tới 24/09); bán hàng và sự kiện thuê bao Apple 05/04–27/09/2026; BM 09/2025–08/2026
**Nguồn dữ liệu:** review AA (REVP, REVI), review đối thủ (REVC, 64 file), Reddit (RDT), GA4 BigQuery (GA4Q, GA4D), GA4 profile (PRF), báo cáo Sales và sự kiện thuê bao của Apple (ASC, ASCE), Play Sales (PLS), lịch phát hành iOS (VH), quảng cáo (PAD), danh mục giá (PRICE, PPC), AppTweak (ATK, ATV, ATI), log đẩy store (LOGA, LOGV), BM, sổ dữ kiện chung (FBK). Đường dẫn ở Phụ lục B
**Scope:** US, GB, CA, AU, VN, DE, FR × iOS + Android. Review AA iOS có kho (22 kho); review Android và review Play của đối thủ chỉ có ngôn ngữ; Reddit không có nước. Số theo chủ đề là tỉ lệ trong review có chữ, không phải tỉ lệ user. Mọi phép so Android–iOS tách theo loại máy và thị trường. "Khác" = Fisher hai phía p < 0,05 sau hiệu chỉnh Bonferroni trong cùng họ phép so; còn lại ghi "chưa phân biệt được" kèm MDE hoặc lực. Mọi phép so theo thời gian bỏ VN, trừ chỗ ghi "có VN"
**Vai trò bản này:** bằng chứng tiếng nói khách hàng và giả thuyết, không có quyết định chi tiêu. Chủ trì quyết định: R1 bản đồ tiền, quy tắc dừng UA, Comp, lịch đo US iOS; R2 D1 ứng viên khác biệt, D2; R3 D3 giá, paywall, dùng thử, gói; R5 D5 persona; R6 D4 tầng thị trường; R7 D6 từ khoá, listing
**Báo cáo đi kèm:** R1 `all_research_all_20260925_user-behavior-money-map_2025-09_2026-08.md` (bản sửa lần 4) · R2 `all_competitors_all_20260926_landscape-segment-map_2025-09_2026-09.md` · R3 `all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md` · R5 `all_research_personas_20260926_artasy-personas-anti-personas_2026-05_2026-09.md` · R6 `all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md` · R7 `all_aso_all_20260926_keyword-brandterm-competitor_2026-08_2026-09.md`

## 0. Chốt

- **Tình hình:** 33/44 review 1–2★ của AA chê nội dung bị khoá; lời chê có ≥4 nhánh, tranh chỉ chiếm 29–30/63 bài (VA3, VA26).
- **Nguyên nhân chính:** chưa quyết được. Năm thay đổi cùng dồn vào 11/2025–03/2026 (iPad, giá, kênh, quảng cáo co lại, cơ cấu review); review không tách được nhánh nào (§3.1).
- **Android:** tách loại máy thì chênh trả tiền US từ 0,40 lần còn 0,67 lần, không ô nào khác có ý nghĩa; Android chỉ 6,1% `IAP` US (VA51, VA55).
- **Cần quyết:** (1) R2 giữ "có trên Android" ở mức chưa quyết được, đọc lại khi R1 #4 tách loại máy; (2) Product xác nhận trước 12/10 ba cấu hình: lời mời chấm sao Android, Lifetime có hiện không, phần miễn phí theo bản; (3) R3 cân lại phương án D bằng số `Admob` đã sửa.
- **Rủi ro lớn nhất:** một người mã hoá, review tự chọn; phép so điểm sao giữa các app vướng lời mời chấm sao chưa kiểm.

## 1. Executive Summary

### AA iOS (69 review có chữ; điểm US 4,70★ trên 340 lượt chấm)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | PAYWALL 31/69 review; 1–2★ 13/15 (VA3) | Lời chê ≥4 nhánh: tranh bị khoá, màu và cọ bị khoá, "phải trả" chung, mời mua dồn dập (VA26, T2). Mức chê 2026 chưa tách được giữa năm thay đổi cùng mốc (§3.1) | Không đổi phần miễn phí US iOS trước 15/11 (lịch R1). Phương án A là mặc định do chưa có thước đo, không phải khuyến nghị; có ngưỡng bác (§3.7) | ≥14 review 1–2★ PAYWALL trong 22/09–16/11 (bỏ VN; nền 6,8) hoặc điểm iOS US < 4,5★ → R3 đưa B, C lên sớm ngoài US iOS |
| P2 | iPhone: lượt tải đầu → đơn mới 0,77% so với iPad 2,34% ở 7 thị trường (T1); khi đã bấm nâng cấp, iPhone trả 7,5% so với iPad 20,5% (VA41, VA53) | Review không cho giả thuyết: 0/165 bài nhắc thiết bị. App thêm chế độ ngang và bút cho iPad ở 1.1.17, 1.2.4 (VA58); nối điều đó với chênh là T4 | H7: Product so paywall iPhone với iPad; R1 tách chỉ số US iOS theo loại máy | Trần ≈3,5 triệu VND/30 ngày nếu iPhone đạt tỉ lệ iPad (T4, VA66) |
| P3 | Khen: COZY 6/47 so với Lake 14/306, p=0,036, sau hiệu chỉnh ×5 là 0,18; gộp hai nền tảng 8/107, p=0,32 (VA45) | Chưa phân biệt được. 'cute' là chủ đề được chọn nhiều nhất ở onboarding (58,4% user mới iOS) nhưng tỉ lệ mua gần như không đổi theo chủ đề (VA64, T2) | Đầu vào chữ listing của R7; không phải khác biệt có tiền cho D1 (H5) | — |

### AA Android (96 review có chữ; Play en-US 3,30★ trên 211 lượt chấm)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | `IAP` Android US 01–08/2026 31,9 triệu VND = 6,1% `IAP` US. `Số đơn` mới / New User Tổng US 01–08: 1,83% so với 2,75% (p≈0,001), số gộp chưa tách loại máy; GA4 user mới US trả trong 7 ngày 0,99% so với 2,46% (VA28, VA51, VA55) | Cơ cấu máy (H2d, T2): máy tính bảng 28,6% user mới Android US so với 85,3% ở iOS; tách loại máy còn 0,67 lần. Phần còn lại nằm ở máy tính bảng, bước bấm → trả: 7 thị trường OR 0,36, p=0,0006 sau hiệu chỉnh; điện thoại Android ngang iPhone (VA52) | R1 #4 đọc tách máy tính bảng và điện thoại; R2 chưa hạ ứng viên (H2) | Ngưỡng R1 #4 cho từng loại máy; trần ≈1,2 triệu VND/30 ngày nếu máy tính bảng Android 7 thị trường đạt tỉ lệ iPad (T4, VA66) |
| P3 | Play en-US 3,30★; 1–2★ US 42/115 (T3). Review Android 1–2★: PAYWALL 20/29, BUG 7/29 (VA27, VA60) | Lời chê có chữ chủ yếu là paywall. BUG trong nội bộ AA: Android 13/96, iOS 5/69, p=0,31. So với app Play vướng lời mời chấm sao chưa kiểm (U-28) | Product xác nhận bản Android có gọi lời mời chấm sao; bật Play Developer Reporting API để kiểm hồi quy theo bản (build 325: 50/52 crash tháng 9; VA61) | Crash rate 28 ngày theo bản khi API bật; tác động lên tiền chưa ước được |

### Đối thủ (9 app, 6.687 review trong 24 tháng)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Nhóm thuê bao: 612/861 review 1–2★ (71,1%) nhắc chuyện tiền; PAYWALL trong 1–2★ trải 29,8% (Colorfy) tới 64,6% (Bloom) (VB4, Bảng 4) | Lời chê tiền đi cùng mô hình thuê bao (T2; so chéo app, lẫn giá và cửa sổ) | Không dùng để cân phương án B: tỉ trọng trong 1–2★ không thấy tổng lời chê giảm (§3.7) | — |
| P3 | Mua một lần: 11/6.687 review (0,16%); 7 bài muốn mở toàn bộ, 3 bài muốn bỏ quảng cáo; bộ mã bắt ≈53–61% (VB27, VB28) | Chưa đo được nhu cầu: kho chỉ gồm người ở lại viết review (T3) | Đầu vào R3 (H3) | — |
| P3 | 920/1.496 review 1–2★ của Happy Color, Color Pop nhắc quảng cáo; AA 3/44, không khác nhóm thuê bao 98/861 (p=0,47) (VB6, VA7) | Quảng cáo không phải nguồn chê của AA hiện nay (T2) | Không dùng "bỏ quảng cáo" làm đòn bẩy | — |

### Giả thuyết và bước quyết định hợp nhất (xếp theo quy mô tiền bị chạm)

| # | Quyết định (chủ trì) | Giả thuyết | Bằng chứng | Phép thử khai trước, hoặc bước rẻ nhất | Tác động kỳ vọng | Owner, ngày |
|---|---|---|---|---|---|---|
| H1 | D3 phần miễn phí (R3) | Nới phần miễn phí làm giảm lời chê bao nhiêu mà không làm giảm tiền / user mới | VA26, VA42, VA63 | Chưa quyết được. Nền: người trả trong 7 ngày / user mới iOS 2,27% (211/9.298, 23/08–17/09). Không-kém-hơn biên 5% cần ≈213.000 user mỗi nhánh; biên 20% cần 13.310 (≈74 ngày toàn bộ user mới iOS), trùng khoá US iOS 19/10–15/11 của R1. Bước rẻ nhất: đọc nhánh lời chê trong ứng viên "lùi paywall tới sau tranh đầu" của R1 #5 | Chưa ước được. Tiền bị chạm: `IAP` 12 tháng 836,4 triệu VND; sụt 5% ≈ 41,8 triệu/năm (T4). Chi phí giữ nguyên chưa ước được: chưa có mô hình điểm cửa hàng → tỉ lệ chuyển đổi (R7) | DucND + LuongTD, từ 16/11/2026 |
| H7 | Paywall iPhone (R1, R5) | Người dùng iPhone trả khi đã bấm thấp hơn iPad vì màn paywall hoặc trải nghiệm khác, không vì loại người dùng | VA41, VA53, VA58 | Bước rẻ nhất: Product so màn paywall và gói hiển thị trên iPhone với iPad. Khác bố cục hoặc gói → đưa bố cục iPhone vào ứng viên R1 #5 từ 16/11; giống hệt → chênh là loại người dùng, không có hành động | Trần ≈3,5 triệu VND/30 ngày (T4) | DucND, 12/10/2026 |
| H2 | D1 (R2) + R1 #4 | Chênh còn lại ở máy tính bảng Android, bước bấm → trả, là lỗi luồng (H2b), khác người dùng theo loại máy (H2c) hay ổn định (H2a) | VA51–VA54, VA60, VA61, VA63 | R1 #4 đọc tách loại máy. Máy tính bảng Android: billing_sheet_open / bấm < 70% hoặc lỗi ≥ 20% → giữ H2b, sửa luồng, R2 giữ ứng viên; ≥ 90% và lỗi ≤ 5% → bác H2b, còn H2c hoặc H2a, R2 hạ ứng viên. ≈160 người bấm máy tính bảng Android toàn thị trường / 2 tuần | 0 nếu H2c; trần ≈1,2 triệu VND/30 ngày ở 7 thị trường (T4) | DucND + BI theo lịch R1 #4 |
| H3 | D3 gói một lần (R3) | Gói Lifetime (US 99,99 USD) bán được cho người không muốn thuê bao | VB28, VA33, VA44, VA62 | Bước rẻ nhất: Product xác nhận Lifetime có hiện trên màn nào không (0/15.087 lượt bấm gói; 0 đơn Apple). Người đã trả: 79/491 lượt tắt gia hạn rơi vào ngày đăng ký, gói tuần 35/152 (T1; đọc là "không muốn gia hạn" là T4). Nếu R3 muốn đo: từ 16/11, cùng lịch R1 #5 | Chưa ước được: gói chưa từng được chào | DucND, 12/10/2026 |
| H4 | D3 SKU bỏ quảng cáo (R3) | SKU Remove Ads bán được cho người vào paywall từ nút remove_ads mà không lấy đơn thuê bao | VA34, VA43, VA49 | Chỉ chạy khi R1 #4 bác lỗi luồng Android; nếu không, ngưỡng "bỏ" không đọc được. Android 8 tuần: ≥8/≈248 người vào từ remove_ads mua → giữ; ≤2/248 → bỏ (sai số tính với luồng không mất người). Giữ nguyên mật độ quảng cáo trong lúc thử; theo dõi hoàn tiền SKU | 0,35–1,73 triệu VND/30 ngày (T4). Rủi ro: động cơ tăng quảng cáo cho SKU có giá trị; hoàn tiền; nhóm dưới 13 tuổi. Không ưu tiên (tin cậy trung bình) | DucND nếu R3 chọn làm |
| H5 | D6 chữ listing (R7) + D1 (R2) | 'Cozy', 'cute' là làn AA còn giữ riêng khi Lake, Pigment, Infinity cùng dùng 'Color Therapy' | VA45, VA64, VB33, VB34 | Chưa quyết được; cùng dữ kiện đọc được hai chiều (làn còn trống, hoặc không đáng giữ). Bỏ bước kéo volume: 1.006/1.008 cụm US ở mức sàn và volume không nối được với lượt cài, nên không kết quả nào đổi được quyết định. R7 quyết theo lịch R7 | Chưa ước được | TrungDT, theo lịch R7 |
| H6 | D5 (R5) | Lớp động cơ và anti-persona của R5 | VC16, VC19 | R5 dùng chung kho này nên khớp không phải xác nhận độc lập; lớp độc lập là hành vi GA4 của R5 | — | TamKTM, theo lịch R5 |
| — | Tuân thủ (R5 §3.6) | 312/2.050 câu trả lời tuổi là dưới 13; ở Android 49,1% người trả lời dưới 19 tuổi, 0 người mua | VA48, VA63 | Mọi biến thể nới phần miễn phí (B), quảng cáo có thưởng (D) hoặc SKU bỏ quảng cáo (H4) phải qua rà nhóm tuổi và chính sách quảng cáo trẻ em trước | — | DucND + pháp lý, trước mọi thay đổi |

Không cộng tác động giữa các dòng: H1, H3, H4, H7 cùng chạm paywall. Không dòng nào đổi paywall, giá hay Comp của US iOS trong 19/10–15/11.

## 2. Bảng số tổng

### Bảng 1 — Ba kho tiếng nói

| Nguồn | Phạm vi | Số bài | Lệch cần biết |
|---|---|---:|---|
| Review AA Android | 18/04/2025–21/09/2026; có ngôn ngữ, không có nước | 96 có chữ | Play cắt ở 500 ký tự; 4–5★ trung vị 6 từ (AA iOS 15, Lake 29); 2026 chỉ 24/72 bài tiếng Anh |
| Review AA iOS | 25/04/2025–19/09/2026; 22 kho | 69 | 7 thị trường mục tiêu có 48/69 bài; VN 14 bài 4,93★; không có trường thiết bị |
| Review đối thủ | 9 app (10 bộ app × cửa hàng), 64 file; RSS iOS ≈500 bài gần nhất mỗi kho | 6.687 trong 24 tháng | Chỉ 7 kho mục tiêu; review Play chỉ có Bloom, Color Pop |
| Reddit | 4.472 dòng → 3.003 bài tiếng nói user; 107 người tìm app | 3.003 | 1.502 bài kéo bằng từ động cơ; không có nước |

### Bảng 2 — Cùng cửa hàng và trong nội bộ AA

| Chỉ số | AA iOS | App iOS | AA Android | App Play | Nguồn |
|---|---|---|---|---|---|
| 1–2★ / lượt chấm US | 12/340 (3,5%) | Lake 5,1%, Pigment 5,2% | 42/115 (36,5%) | Color Pop 9,8%, Bloom 16,0% | VA27 (T3) |
| Lượt chấm không kèm chữ | ≈92,6% (US) | — | ≈54–57% | — | VA27 |
| BUG / review có chữ (trong 1–2★) | 5/69 (2/15) | Pigment 6/138 ở 1–2★ | 13/96 (7/29) | Color Pop 31/1.187, Bloom 7/246 | VA60, VB26 |
| PAYWALL / 1–2★ (kho mục tiêu, 5 ngôn ngữ, mã máy) | 7/7 | Lake 86/152, Pigment 61/137, Recolor 98/171 | không so | Bloom 113/169 | VB29 |
| COZY / 4–5★ | 6/47 | Lake 14/306 (p=0,036; ×5: 0,18) | 2/60 | Color Pop 4/568 | VA45 |
| COMMUNITY / 4–5★ | 0/47 | Pigment 16/245 (p=0,084) | 0/60 | Color Pop 4/568 | VA47 |

Trong nội bộ AA, BUG ở Android và iOS chưa phân biệt được (p=0,31; 1–2★ p=0,70). Lời mời chấm sao là cấu hình của từng app; chưa rõ bản Android của AA có gọi hay không (U-28), nên phép so điểm sao và BUG với app Play chỉ đọc hướng, không đọc độ lớn. Ô AA iOS 7/7 có n=7; chỉ phép so với Pigment qua hiệu chỉnh ×4 (p=0,016); Lake, Recolor p=0,17 sau hiệu chỉnh.

### Bảng 3 — Lời chê paywall của AA: nhánh và các phép cắt (mã tay; VA26, VA36–VA39, VA59)

| Phép cắt | Kết quả | p | Đọc |
|---|---|---:|---|
| Nhánh, 63 bài đọc lại toàn văn | tranh, trang 29–30 · màu, bảng màu, cọ 10–11 (4 bài chỉ màu) · "phải trả" chung 25–26 · mời mua dồn dập 2 · chỉ giá 2 | — | ≥4 nhánh; tranh chưa tới nửa |
| Theo năm | 2025: 3/14 (21,4%) · 2026: 59/121 (48,8%); có VN: 3/33 → 60/132 | 0,087 | Bước nhảy chưa xác lập |
| Theo năm, riêng Android | 2/12 → 29/68 | 0,12 | Chưa phân biệt được; iOS 2025 chỉ 2 bài |
| iOS so với Android, 2026 | 30/53 (56,6%) so với 29/68 (42,6%) | 0,15 | Chưa phân biệt được; iOS trong review 2/14 → 53/121 |
| 01/01–22/04 so với 23/04–21/09/2026 | 20/33 so với 39/88 | 0,15 | Chưa phân biệt được |
| Tiếng Anh lõi so với nước khác, 2026 | 26/54 so với 33/67 | 1,0 | Chưa phân biệt được; MDE ≈25,6 điểm |
| Trước, sau quà tặng tranh (01/02–04/08 so với 05/08–21/09/2026) | 41/81 so với 16/37; có VN 42/89 so với 16/37 | 0,55 | Chưa phân biệt được; MDE ≈27,8 điểm |
| Lời chê giá (PRICE, bỏ lời khen giá), có VN | 2025: 0/33 · 2026: 11/132 | 0,12 | Chưa phân biệt được |
| PAYWALL 1–2★ ngoài 7 thị trường mục tiêu | 19/33 | — | Phần lớn ngoài thị trường mục tiêu |

### Bảng 4 — Đối thủ: tỉ lệ mã trong review 1–2★ và 4–5★, 24 tháng (%; VB5, VB8)

| App (cửa hàng) | n 1–2★ | PAYWALL | PRICE | SUB | ADS | BUG | n 4–5★ | RELAX | TOOL | LIB | COZY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lake (iOS) | 157 | 54,8 | 28,7 | 30,6 | 1,3 | 14,0 | 306 | 30,7 | 20,3 | 11,8 | 4,6 |
| Pigment (iOS) | 138 | 44,2 | 32,6 | 26,8 | 2,2 | 4,3 | 245 | 21,2 | 17,6 | 9,8 | 0,8 |
| Recolor (iOS) | 172 | 57,6 | 52,9 | 39,5 | 22,1 | 11,0 | 74 | 21,6 | 10,8 | 9,5 | 0 |
| Colorfy (iOS) | 171 | 29,8 | 25,1 | 24,6 | 20,5 | 14,0 | 140 | 12,9 | 3,6 | 5,7 | 2,1 |
| Color Pop (iOS) | 521 | 31,5 | 22,5 | 14,8 | 59,7 | 6,1 | 800 | 17,4 | 8,1 | 2,5 | 1,8 |
| Happy Color (iOS) | 484 | 2,7 | 5,6 | 2,7 | 66,7 | 7,6 | 1.308 | 28,4 | 1,7 | 13,4 | 0,7 |
| Bloom (Play) | 178 | 64,6 | 21,9 | 25,8 | 9,0 | 3,4 | 58 | 13,8 | 5,2 | 0 | 3,4 |
| Color Pop (Play) | 491 | 21,2 | 15,7 | 11,4 | 58,2 | 4,1 | 568 | 11,3 | 3,9 | 0,4 | 0,7 |

Infinity (26 / 11 bài) và Colouring Book for Me (19 / 20 bài) có n<30 nên không vào bảng. Gộp nhóm (cộng số bài rồi mới chia): nhóm thuê bao 612/861 (71,1%) chuyện tiền, 98/861 quảng cáo; Happy Color + Color Pop 920/1.496 (61,5%) nhắc quảng cáo. Độ nhạy 12 tháng không đổi hướng (VB25).

### Bảng 5 — Android so với iOS theo loại máy (GA4, user mới 14/05–17/09/2026, người trả trong 7 ngày; VA51–VA53)

| Phép so | Android | iOS | Kết quả | Đọc |
|---|---|---|---|---|
| US, máy tính bảng | 10/547 (1,83%) | 298/10.925 (2,73%) | p=0,28; MDE ≈2,0 điểm | Chưa phân biệt được |
| US, điện thoại | 9/1.366 (0,66%) | 17/1.879 (0,90%) | p=0,55 | Chưa phân biệt được |
| US gộp; chuẩn hoá theo cơ cấu máy iOS | 19/1.913 (0,99%); tỉ lệ máy tính bảng 28,6% | 315/12.804 (2,46%); 85,3% | 0,40 lần → 0,67 lần | ≈56% chênh (tính theo log) là cơ cấu máy |
| 7 thị trường, máy tính bảng, trả / user mới (MH theo nước) | 16/1.393 (1,15%) | 392/16.300 (2,40%) | OR 0,55 [0,33; 0,91]; p=0,02, sau ×4: 0,09 | Chưa phân biệt được |
| 7 thị trường, máy tính bảng, bấm → trả | 16/191 (8,4%); bấm 13,7% user | 392/1.911 (20,5%); bấm 11,7% | OR 0,36 [0,21; 0,62]; sau ×4: p=0,0006 | Khác |
| 7 thị trường, điện thoại: trả / user mới; bấm → trả | 17/2.254; 17/267 (6,4%) | 25/2.804; 24/322 (7,5%) | OR 0,97; 0,93 | Không khác |
| 7 thị trường, iOS: iPhone so với iPad, bấm → trả | — | 24/322 (7,5%) so với 392/1.911 (20,5%) | p<0,001 | iPhone cùng mẫu hình với máy Android |

Cờ bấm và trả tính theo user, nên lượt bấm lặp trong 1 giây không làm lệch tỉ lệ. Độ phủ GA4 so với cửa hàng lệch ngược nhau (Android ≈89%, iOS ≈108%; FB-030) nên chênh thật hẹp hơn một chút. Theo nước × loại máy, 7 thị trường: 0,41 lần → 0,62 lần.

## 3. Detail

### 3.1 Lời chê paywall của AA và năm thay đổi cùng mốc (VA26, VA32, VA36–VA40, VA56–VA59, VA67)

- **Lời kể về số tranh miễn phí (T3):** 13 tranh ở #145 (29/06) và #159 (09/09, "If you want more than 13 pictures it costs 12 dollars"); 2–4 tranh ở #31, #41, #153. Không có bản ghi cấu hình số tranh miễn phí theo bản (U-18). #164 kể mở khoá dần (Q21); #156 xin được xem quảng cáo để mở.
- **Tần suất paywall (T2):** 4,58 lượt / user trong 30 ngày (93.314 / 20.383, 10/08–08/09); trung vị 3, p90 10; 10% user xem nhiều nhất chiếm 37% lượt xem. 79,5% user iOS không mua vẫn vào Free Mode trong 24 giờ, nhưng người đã bấm nâng cấp vào Free Mode nhiều hơn (87,2% so với 78,8%), nên số này không cân được việc nới phần miễn phí (R1 PW8).
- **Giá:** user trích đúng mức giá mới (#121 DE "acht Euro im Monat", #159 US "costs 12 dollars", #153 AU "$20 a month"; T3). Sáu đoạn giữa các mốc đổi giá 2026: 4/8, 11/17, 8/14, 11/26, 8/16, 17/40; cặp liền kề p=0,51–0,77. Phép so `Số đơn` / New User Tổng US iOS quanh 07/01 không đọc được tác động giá: user mới tăng từ 27,6 lên 80,0 mỗi ngày, số đơn tăng từ 1,89 lên 3,92 mỗi ngày và gồm cả gia hạn; đơn mới trước 07/01 không có trên đĩa (VA40, VA67).

| Nhánh cùng mốc 11/2025–03/2026 | Dữ kiện (tầng) | Kiểm trên dữ liệu đã có | Trạng thái |
|---|---|---|---|
| (i) Đường miễn phí có quảng cáo co lại | `Admob` / `User tổng` iOS 527 → 33 VND (10–12/2025 so với 03–08/2026); `Admob` 14,3% → 0,4% `Re` iOS; Q25 "TOO MANY ADS" 11/2025 (T2) | 8 review ADS; vị trí quảng cáo theo bản không có bản ghi (U-13). `IAP` + `Admob` / `New User Tổng` iOS 4.255 → 8.597 VND nhưng trùng giá gấp đôi và cơ cấu iPad | Chưa phân biệt được |
| (ii) Cơ cấu thiết bị | 1.1.17 (24/11/2025) chế độ ngang iPad; 1.2.4 (21/12/2025) bút và cử chỉ máy tính bảng (T1); 94,7% đơn mới US trên iPad | Review iOS không có trường thiết bị | Không kiểm được bằng review |
| (iii) Kênh UA | Lượt cài nền tảng báo: Google Ads iOS 1.069 (11/2025) → 0 (01/2026); ASA 0 → 285 / 709 / 1.311 (01–03/2026); Meta iOS 0 → 661 (01/2026) (T2). Cú tăng `User Organic` toàn iOS 49 → 281 ngày 06/01, nguồn chưa rõ (U-06) | Review không gắn nguồn cài | Không kiểm được bằng review |
| (iv) Cơ cấu review | iOS 2/14 (2025) → 53/121 (2026); PAYWALL 2026 iOS 56,6%, Android 42,6% (T2) | Riêng Android 2/12 → 29/68, p=0,12; tỉ lệ 2025 theo cơ cấu nền tảng 2026 là 31,3% so với 21,4% (iOS 2025 n=2) | Chưa phân biệt được |
| (v) Bản và giá | 1.2.5 (01/01); giá gói tháng, tuần US gấp đôi (07/01); 1.2.6 thêm tiếng Pháp, Đức, Ba Lan, Ả Rập (19/01) (T1) | Sáu đoạn giá: review quá ít để thấy theo chiều nào (cặp liền kề p=0,51–0,77); tiếng Anh lõi so với nước khác p=1,0, MDE 25,6 điểm | Chưa phân biệt được |

Review không tách được nhánh nào. Bước rẻ nhất: Product gửi nhật ký cấu hình phần miễn phí và vị trí quảng cáo theo bản (U-30, U-13). Nếu nhật ký cho thấy tranh hoặc màu từng mở bằng quảng cáo rồi khoá cứng quanh 12/2025–01/2026, phương án D của §3.7 được R3 cân như phương án đảo lại thay đổi đó.

### 3.2 Android và iPhone theo loại máy (VA51–VA54, VA60, VA61, VA63)

| Nhánh | Thuận | Nghịch | Phép thử phân biệt |
|---|---|---|---|
| H2d — Cơ cấu máy | Máy tính bảng 28,6% user mới Android US so với 85,3% iOS; tách loại máy chênh US 0,40 → 0,67 lần | Không giải thích phần còn lại ở máy tính bảng | Đã đo (Bảng 5) |
| H2b — Lỗi luồng thanh toán Android | Máy tính bảng Android bấm nhiều hơn iPad (13,7% so với 11,7%, p=0,03 chưa hiệu chỉnh) nhưng trả khi đã bấm ít hơn (OR 0,36); lượt bấm lặp trong 1 giây 33–52% ở MM, ES, PH, ID | iPhone dùng luồng Apple mà cũng chỉ trả 7,5% khi đã bấm; điện thoại Android ngang iPhone; 0/96 review Play nhắc lỗi thanh toán | R1 #4 tách loại máy (H2) |
| H2c — Người dùng khác theo loại máy | iPad trả khi đã bấm ≈20%, mọi nhóm máy khác 6–8%; ở Android 49,1% người trả lời câu tuổi dưới 19 và 0 người mua (luồng onboarding cũ, 3,6% user mới) | Chưa có cách đo riêng | Phần còn lại khi bác H2b |
| H2a — Ổn định trên máy tính bảng | Q24 "it leaves immediately I color"; ở bước bấm → trả, hụt riêng máy tính bảng (tương tác p=0,03 chưa hiệu chỉnh) | Ở trả / user mới, tỉ số máy tính bảng so với điện thoại: Android 2,8 lần, iOS 3,0 lần (US, p=0,86) | Crash rate theo loại máy và theo bản khi API bật |

- **Mẫu hình:** iPad là nhóm duy nhất trả khi đã bấm ở mức ≈20%; iPhone, điện thoại Android và máy tính bảng Android đều ở 6–8% (7 thị trường). Mẫu hình này nghiêng về H2c hơn một lỗi luồng riêng Android, vì iPhone không dùng luồng Play; chưa tách được cho tới R1 #4 (T2).
- **Hồi quy theo bản:** đợt build 299 (25/06–15/07) chỉ có 4 review Android, nên 0 bài BUG không loại được nhánh này (xác suất thấy 0 bài là 56% ở tỉ lệ nền 13,5%, 12% nếu tỉ lệ gấp ba). Tháng 9: 50/52 crash từ build 325 (tháng 8, build 314 và 321 có 12 crash); 3/12 review Android tháng 9 mã BUG, cả 3 trên 2.1.5 (#90, #91, #94). Crash chưa chuẩn hoá theo số máy đang dùng từng build; bản sao crash chỉ nằm ở SCR (U-34).
- **D7 (VA30):** chỉ đếm event giao diện, Android 24/914 (2,6%) so với iOS 201/4.701 (4,3%), p=0,021; theo khối 24 giờ p=0,23. Android không giữ chân tốt hơn ở cả hai định nghĩa.
- **Điểm Play:** 3,30★ khớp phân bố sao US (3,35★); file review 3,87★ bị 27 review VN 4,96★ kéo lên. Biểu đồ sao "US" 115 lượt của AppTweak chưa rõ là nhóm user nào khi Google hiện cùng tổng 211 cho mọi locale (VA27).

### 3.3 Quảng cáo, nút remove_ads và gói một lần (VA7, VA12, VA19, VA32–VA35, VA44, VA49, VB28)

- **AA gần như không bị chê vì quảng cáo:** 2/8 bài ADS thật sự chê việc có quảng cáo (Q25 #21, Android 1★ 18/11/2025, bản 1.1.16; #131 AU 5★). #70 chê lời mời lên Premium (Q26); #72 là lỗi nhận thưởng; #15, #156 muốn được xem quảng cáo; #132, #154 kể không thấy quảng cáo lúc tô.
- **Quảng cáo đang chạy (T2):** ad_reward 317 lượt (iOS 219, Android 98) trong 14/05–27/09; quảng cáo xen chỉ có 7 lượt ad_show của 1 user ngày 24/09. `Admob` bằng 0,245% `Re` tháng 08 và 0,10% tháng 09. Câu "The free version … shows ads" chỉ có trong 4 bản nháp 2.1.6 chưa gửi duyệt (R7 cân nhắc khi gửi).
- **Nút remove_ads (T2):** 01/08–27/09 có 353 user iOS và 257 user Android vào paywall từ remove_ads; màn này chỉ chào gói tháng, tuần, năm; ≤4 user iOS và 1 user Android bấm nâng cấp. SKU "Remove Ads Forever" có ở iOS (US 5,99 USD) nhưng MISSING_METADATA và khai CONSUMABLE; danh mục Play chỉ có 19 SKU thuê bao.
- **Lifetime (T1 + T2):** US 99,99 USD APPROVED, 0 đơn trên báo cáo Apple 05/04–26/09. Trong 15.087 lượt bấm gói 01/08–27/09, tham số package chỉ có Monthly, Weekly, Yearly. Gói chưa từng được chào trên các màn có gắn đo, nên "0 đơn" không nói gì về nhu cầu.

### 3.4 Người đã trả tiền (sự kiện thuê bao Apple 06/04–27/09/2026, T1; VA62)

- 1.001 lượt đăng ký, 161 lượt bắt đầu ưu đãi năm đầu, 1.538 lượt gia hạn, 491 lượt tắt gia hạn (488 do user, 3 do lỗi thanh toán).
- 79/491 (16,1%) tắt gia hạn ngay trong ngày đăng ký, 121 (24,6%) trong 0–3 ngày. Theo gói: tuần 35 so với 152 lượt đăng ký tuần (23,0%), tháng 44/478 (9,2%), năm 0 lượt tắt. Đọc là "trả nhưng không muốn gia hạn" là T4; đây là tín hiệu cho H3, không phải cỡ nhu cầu mua một lần.
- 27 lượt hoàn tiền; 211 lượt thử lại thanh toán khi gia hạn, 155 cứu được, 49 huỷ sau thử lại. Đây là lỗi thanh toán lúc gia hạn, không phải bước mua đầu, nên không dùng làm đối chứng cho H2b. Play Sales 09/2025–09/2026: 6 dòng hoàn tiền trong 508 dòng, rơi vào 03–08/2026.
- Chưa có: mốc trước 07/01 (dữ liệu Apple bắt đầu 05/04/2026); danh sách giao dịch bị huỷ, hoàn tiền của Play (Extractor kéo được qua kết nối Play Console đang có); lý do huỷ thuê bao của Play (chưa có nguồn kéo đã nối).

### 3.5 Đối thủ và Reddit (VB11, VB14, VB16, VC9, VC16, VC19)

- **Chuyển app:** 34 bài có hướng rõ, Artasy 0; mỗi hướng ≤1 trích dẫn nên không kết luận.
- **Tranh AI:** nửa kỳ sau cao hơn ở Happy Color và Color Pop iOS (p=0,056 và 0,048, kho lệch về review gần đây); Reddit chê tranh AI 2024 2/544 → 2026 ≈12–13/666.
- **Trẻ em:** KIDS 24 tháng Color Pop iOS 49/1.501, Happy Color 38, AA 1: chỉ là mục rủi ro.
- **Reddit (3.003 bài tiếng nói user):** bỏ bài kéo bằng từ động cơ thì "tự hào khi tô xong" 111 đứng đầu, "sở thích" 20 đứng cuối (VC16); 36/36 lượt nhắc iPad đến từ truy vấn "ipad" hoặc r/ipad, còn 64 người tìm app ở r/Coloring, r/AdultColoring: 0 nhắc iPad, 30 nhắc Android (VC19). Vì lệch truy vấn, R5 không dùng Reddit để xếp hạng động cơ hay thiết bị. ≈7/107 người tìm app nói rõ muốn mua một lần; Artasy chỉ có 2 bài nên không đo được cảm nhận về AA (VC18, VC7; T3).

### 3.6 Việc user "thuê" app tô màu (JTBD; mỗi câu ≥2 trích dẫn ở Phụ lục C)

| # | Loại | Câu JTBD | Trích dẫn | Bằng chứng đếm | Mức tin |
|---|---|---|---|---|---|
| J1 | Cảm xúc | Khi xong một ngày căng thẳng, tôi muốn một việc nhẹ tay để đầu óc chậm lại | Q14, Q18 | RELAX dẫn mã khen ở cả 8 bộ app đối thủ n≥30 (mã máy) | 🟡 |
| J2 | Chức năng | Khi tay không khéo, tôi muốn ra một bức tranh gọn đẹp mà không cần biết vẽ | Q5, Q15, Q7 | Tô gọn trong nét được khen ở AA, Recolor, Pigment, Bloom | 🟡 điểm ngang bằng |
| J3 | Chức năng | Khi đang tô, tôi không muốn bị quảng cáo cắt ngang | Q11, Q13 | 920/1.496 review 1–2★ Happy Color, Color Pop nhắc quảng cáo; AA không thuộc nhóm này | 🟡 nhu cầu ở đối thủ |
| J4 | Kinh tế | Tôi muốn thấy đủ giá trị trước khi trả, và không bị neo vào gói tuần | Q3, Q4, Q9, Q10 | 612/861 review 1–2★ nhóm thuê bao nhắc tiền; gói tuần của AA: 35/152 tắt gia hạn ngay ngày đăng ký | ⚠️ |
| J5 | Cảm xúc | Tôi muốn cảm giác tô thật bằng cọ, bút trên tranh có nét khép kín | Q16, Q19, Q20 | Người tìm app: tô thật 18/107, không AI 11/107 | 🟡 |
| J6 | Xã hội | Tôi muốn khoe tranh, được khích lệ, rủ bạn cùng tô | Q8, Q12 | 27,4% user mới iOS vào màn cộng đồng ngày đầu; review chưa đủ lực | ⚠️ |

### 3.7 Phương án cho phần miễn phí (D3, R3 chốt; ≥2 lối có bằng chứng)

| Phương án | Ủng hộ | Chống | Đo bằng gì, khi nào |
|---|---|---|---|
| A. Giữ cấu hình hiện hành tới 15/11 (mặc định do chưa có thước đo; US iOS bắt buộc theo lịch R1) | Khớp lịch R1; đảo ngược được | Lời chê paywall ≈45% review có chữ; chi phí giữ nguyên (điểm cửa hàng, lượt cài không qua quảng cáo) chưa ước được; không học được gì mới | Bác trước hạn nếu ≥14 review 1–2★ PAYWALL (bỏ VN, hai nền tảng) trong 22/09–16/11 (nền 6,8 / 8 tuần; báo nhầm ≈1%; chỉ bắt được khi lời chê gấp đôi) hoặc điểm iOS US < 4,5★ → R3 đưa B, C lên ngoài US iOS. Tự hết hạn 15/11 |
| B. Mở thêm tranh theo tranh đã tô (Q4, Q21) | Lời xin cụ thể nhất trong review; không cần quảng cáo | Lời chê có thể chuyển sang màu, cọ còn khoá (10–11/63); ở Android 49,1% người trả lời câu tuổi dưới 19 và 0 người mua, nên phần nới có thể rơi vào nhóm không tạo doanh thu và vướng chính sách trẻ em (VA63) | Ứng viên từ 16/11, cùng R1 #5; đo mức giảm lời chê, không đo "xoá được" |
| C. Giảm tần suất paywall (4,58 lượt / user / 30 ngày) | Không mở thêm nội dung nên không mất tiền cơ học | Chỉ 2/63 lời chê nói về mời mua dồn dập | Như B |
| D. Mở tranh bằng quảng cáo có thưởng | Q23, #156 xin; là phương án duy nhất đảo lại việc đường quảng cáo co lại từ 12/2025 (§3.1) | Ở mật độ quảng cáo 10–12/2025, `Admob` / New User Tổng iOS là 609 VND ≈ 7,1% `IAP` / New User Tổng iOS 03–08/2026, tức 1 đơn ≈ 353 user mới (T4); hoà vốn nếu mất dưới ≈7% `IAP` vì người trả chuyển sang xem quảng cáo, mức này chưa đo được (U-01); nhóm tuổi và chính sách quảng cáo trẻ em (VA48, VA63); lỗi nhận thưởng #72 | R3 cân lại; R4 chưa đề xuất. Nếu R3 đưa vào: chỉ ngoài US iOS, sau rà tuổi |

### 3.8 Ứng viên khác biệt cho D1 — cùng một ngưỡng (R2 chốt; danh sách thô ở Phụ lục E)

| Ứng viên | Thuận | Nghịch | Kết luận (tin cậy) |
|---|---|---|---|
| Cozy, cute: phong cách thư viện | 'cute' được chọn nhiều nhất ở onboarding (iOS 58,4%, Android 41,9%); iOS COZY 6/47 so với Lake 14/306 | p=0,18 sau hiệu chỉnh ×5; gộp 8/107, p=0,32, lực ≈18%; tỉ lệ mua không đổi theo chủ đề; 'Cozy' nằm trong tên app US; 4/8 bài chỉ có chữ 'cute' | Chưa phân biệt được (thấp) |
| Có trên Android | Lake, Pigment, Infinity không có trên Play (VC15); điện thoại Android trả ngang iPhone; máy tính bảng Android US chưa phân biệt được với iPad | Android chỉ 6,1% `IAP` US; máy tính bảng Android 7 thị trường trả khi đã bấm thấp hơn iPad (OR 0,36) | Chưa quyết được; đọc lại khi R1 #4 tách loại máy (trung bình) |
| Mua một lần, không bắt thuê bao | Lake, Pigment, Recolor, Colorfy, Colouring Book for Me, Infinity chỉ hiện gói thuê bao trong Top IAP US | Danh sách AppTweak dừng ở 10 gói; Lifetime của AA chưa từng hiện; nhu cầu chưa đo được (T3) | Chưa phải khác biệt mà user thấy (trung bình) |
| Cộng đồng | 27,4% user mới iOS vào màn cộng đồng ngày đầu (VA13) | iOS 0/47 so với Pigment 16/245 (p=0,084), lực thấp | Chưa đủ lực (thấp) |
| Tranh do người vẽ, không AI | AA tự khai "hand-crafted" (lời khai) | Lake khai cùng ý và được khen "no AI art"; #145 gọi tranh AA "clearly ai generated" | Ngang Lake (trung bình) |
| Tô gọn trong nét | Q5 (#78), #117 khen | Pigment, Recolor, Bloom được khen cùng tính năng (VB18); TOOL phân tầng theo độ dài không khác Lake | Ngang bằng (trung bình) |
| iPad + Pencil tô thật | 94,7% đơn mới US trên iPad (T1); iPad trả khi đã bấm ≈20%, mọi nhóm máy khác 6–8% (VA41, VA53); Q19 | Lake, Pigment cũng là app iPad; 0/165 review nhắc thiết bị | Không phải khác biệt với nhóm A; là nơi tiền của AA nằm, đầu vào R5, R7 (trung bình) |

Phụ đề US của Lake (từ 22/09), Pigment, Infinity và cả AA đều có "Color Therapy"; từ 22/09 không app iOS nào trong 4 app so sánh còn chữ 'cozy' ở tên hay phụ đề US, còn AA có trong tên (VB34). Đây là dữ kiện cho H5, chưa phải bằng chứng về lượt cài.

### 3.9 Tự soát 7 nguyên tắc chống suy luận ngược

| Nguyên tắc | Tự chấm | Dấu vết |
|---|---|---|
| Sequence | Đạt | Số (§2) → nhánh (§3.1–3.2) → giả thuyết có phép thử (§1); H1, H3, H5 ghi "chưa quyết được" |
| Evidence chain | Đạt một phần | H2: loại máy → bước bấm → trả → cách đo (R1 #4 tách loại máy); H5 và H7 chưa nối được tới tiền |
| Falsifiability | Đạt một phần | H2, H4, phương án A có ngưỡng khai trước; H1, H3, H5, H7 chỉ có bước rẻ nhất |
| Mechanism | Đạt một phần | H2d đã đo; H2c vẫn là phần dư; nhánh lời chê 2026 chưa tách |
| No labels | Đạt | Nhóm app gọi theo mô hình kiếm tiền đo được |
| ≥2 lối có bằng chứng | Đạt | D3 có 4 phương án; D1 có 7 ứng viên; H2 có 4 nhánh; lời chê 2026 có 5 nhánh |
| Non-obvious | Đạt | iPad là nhóm máy duy nhất trả khi đã bấm ≈20%, kể cả iPhone dùng luồng Apple cũng chỉ 7,5%; 23% lượt đăng ký gói tuần tắt gia hạn ngay trong ngày; Lifetime chưa từng được chào |

## 4. Note

### Phương pháp phân tích (đã thực hiện)
- Review AA: gộp hai file Play (bỏ trùng review_id, bỏ 26 dòng id "synthetic_") + 69 review iOS, mã tay đa ngôn ngữ; 63 bài PAYWALL đọc lại toàn văn. Review đối thủ: 64 file, bộ mã 23 chủ đề bằng từ khoá en/de/fr/vi/es, cửa sổ 24 tháng và độ nhạy 12 tháng.
- Fisher hai phía cho hai tỉ lệ; Mantel–Haenszel theo nước cho phép so theo loại máy; Bonferroni trong cùng họ (mã khen với Lake ×5, PAYWALL với 4 app ×4, loại máy ×4); MDE và cỡ mẫu không-kém-hơn theo xấp xỉ chuẩn, lực 80%.
- Truy vấn GA4 BigQuery mới (7,26 GiB, qua scripts/ga4_bq_query.py kèm dry-run): cohort user mới theo nền tảng × loại máy × thị trường, cờ bấm và trả trong 7 ngày. BM đọc qua scripts/extract_bm_period.py và cộng các thị trường.
- Số của sổ dữ kiện chung 28/09 (FBK) thắng số cũ; chỗ khác đều ghi ở Phụ lục D.

### Caveats
- Kho review tự chọn, lệch âm; RSS iOS chỉ trả ≈500 bài gần nhất mỗi kho; bộ mã máy bắt thiếu ngoài mẫu chỉnh (PAYWALL ở Android AA 55%), nên số nội bộ AA lấy mã tay. Một người mã hoá (Claude) ở cả ba kho.
- AA có ≈15,3 review có chữ mỗi tháng; mọi chỉ số dựa trên review cần ≥8 tuần và chỉ thấy chênh lớn. Câu tuổi chỉ có ở luồng onboarding cũ (3,6% user mới, ≈81% ngoài 7 thị trường).
- Chưa có trên đĩa: nhật ký cấu hình phần miễn phí và paywall theo bản; vị trí quảng cáo theo bản (U-13); cấu hình lời mời chấm sao Android (U-28); crash rate chuẩn hoá (API Play chưa bật, Phụ lục B); review Play của Recolor, Colorfy; ánh xạ build ↔ tên bản Android.

### Số bị loại hoặc sửa ở bản này (chi tiết ở Phụ lục D)
- Bỏ: "Android thấp hơn ở ba thước đo"; "Mọi bằng chứng hành vi và doanh thu hiện có đều nghịch"; "≥6/13 bài BUG từ máy tính bảng" (thiếu tỉ lệ nền); "0/13 bài BUG trong đợt bản 299 nên đợt crash không giải thích review"; "1 đơn bằng `Admob` của ≈2.640 user mới" và "`Admob` / NUT US Android 104,7 quá nhỏ" (đo khi quảng cáo gần như tắt); "Lake, Recolor phát miễn phí mỗi ngày vẫn bị chê 54,8–57,6%" làm lý do chống B; "`Số đơn` / NUT US iOS giảm 68,6‰ → 49,0‰ quanh 07/01"; "nhu cầu mua một lần nhỏ"; phép so PAYWALL AA với Lake p=0,042 ở Exec Summary; bước kéo volume cozy/therapy; Pigment rời Play làm bằng chứng cho H2c; bấm → trả 2,8% / 18,7% đặt dưới dòng US.
- Sửa: "bác nhánh tệp user đổi" → chưa phân biệt được, MDE 25,6 điểm; MDE quà tặng ≈20 → 27,8 điểm (bỏ VN); VA37 có VN 7,1% → 53,8% → 3/33 → 60/132; COZY "nghiêng thuận" → chưa phân biệt được; phương án A "khuyến nghị" → mặc định có ngưỡng bác; H4 chỉ chạy sau R1 #4; §3.9 Falsifiability "Đạt" → "Đạt một phần".

## Phụ lục A — Sổ bằng chứng

Tiền tố: VA (AA), VB (đối thủ), VC (Reddit), VK (bộ mã). FB-/U-/DNU- là mã của sổ dữ kiện chung (FBK). Mã R1 (AP18, PW8, #4, #5) giữ nguyên. Mã bản cũ còn được báo cáo khác dẫn (VA11, VA12, VA13, VC2, VC3, VC12, VC15) giữ số.

| id | Claim | Value | File + lọc | Tier |
|---|---|---|---|---|
| VA1 | Kho review AA có chữ | 165 = Android 96 + iOS 69 | SCR/wave1/voc/corpus_coded.csv (REVP ∪ REVI, bỏ trùng review_id) | T2 |
| VA2 | Phân bố sao | 1–2★ 44 (Android 29, iOS 15) · 3★ 14 · 4–5★ 107 (Android 60, iOS 47) | corpus_coded.csv, rating | T2 |
| VA3 | PAYWALL, mã tay | 63/165; Android 32, iOS 31; 1–2★ 33/44 (iOS 13/15) | corpus_coded.csv, codes chứa PAYWALL | T2 |
| VA7 | ADS của AA | 8 bài: chê thật #21, #131; lời mời Premium #70; lỗi thưởng #72; muốn xem #15, #156; không thấy #132, #154. 1–2★ 3/44 so với nhóm thuê bao 98/861, p=0,47 | corpus_coded.csv; FB-140 | T2 |
| VA11 | `Admob` 09/2025–08/2026 | iOS 7.584.651; Android 1.220.274; tổng 8.804.925 VND = 1,04% `Re` 845.223.483 (phần `Admob` trực tiếp) | BM; FB-035 | T2 |
| VA12 | SKU một lần iOS | Lifetime US 99,99 (sale30 69,99), AU 149,99, CA 129,99, DE 99,99 APPROVED, NON_CONSUMABLE; Remove Ads Forever US 5,99, CA 7,99, AU 9,99, DE 6,99: MISSING_METADATA, khai CONSUMABLE | PRICE, product_kind = one_time | T1 |
| VA13 | Cộng đồng | community_scr_view 19.337 lượt / 6.396 user (10/08–08/09); 24 giờ đầu 2.543/9.298 user mới iOS (27,4%) | EVT; FB-211 | T2 |
| VA19 | Câu "shows ads" | Có ở 4/4 bản nháp 2.1.6 (en-GB, en-AU, en-CA, fr-CA), 0/4 mô tả đang hiển thị; 2.1.6 PREPARE_FOR_SUBMISSION | LOGV; FB-082 | T1 |
| VA26 | Nhánh lời chê PAYWALL | 63 bài: tranh, trang 29–30; màu, bảng màu, cọ 10–11 (4 chỉ màu); chung 25–26; mời mua 2 (#50, #70); chỉ giá 2 (#88, #138). 1–2★ ngoài 7 thị trường 19/33 | corpus_coded.csv, đọc toàn văn; FB-139 | T2 |
| VA27 | Điểm sao cửa hàng | iOS US 4,70★ / 340, 1–2★ 12/340; Lake 5,05%, Pigment 5,25%. Play en-US 3,30★ (tổng 211 ở mọi locale). AppTweak Android US 1–2★ 42/115 (36,5%), TB 3,35★; Color Pop Play 9,76%, Bloom 15,96%. Không kèm chữ: iOS US ≈92,6%, Play ≈54–57%. File review Play 3,87★ bị VN 4,96★ kéo lên | ATR; Ratings_Adr_AA+2rivals_18markets_2026-09-14.csv; FB-125 | T3 |
| VA28 | Đơn mới / New User Tổng US, gộp | 01–08/2026 Android 65/3.556 (1,83%), iOS 833/30.299 (2,75%), Fisher p=0,0009; chưa tách loại máy, nên không đọc là chênh nền tảng | salesPkgMix Market US (Order number − Renew User) ÷ BM NUT; FB-124 | T2 |
| VA29 | Bấm → trả 7 ngày, toàn thị trường (không phải US) | Android 23/814 (2,83%), iOS 211/1.131 (18,66%); cohort 23/08–17/09 (3.980 / 9.298 user) | GA4 slim cache; FB-030 | T2 |
| VA30 | D7 theo nền tảng, 7 thị trường | Event giao diện, ngày UTC: 24/914 (2,6%) so với 201/4.701 (4,3%), p=0,021; khối 168–192 giờ: 25/902 so với 171/4.711, p=0,23 | GA4 BQ cohort 23/08–17/09; FB-123, D-01 | T2 |
| VA31 | Crash Android theo bản | 922 crash năm 2026; build 299: 759 (82,3%), 25/06–15/07; crash chưa chuẩn hoá. Số thiết bị máy tính bảng trong bài BUG không dùng: thiếu tỉ lệ nền | Play GCS stats/crashes (bản sao SCR/evil_rc_crash_app_version.pkl); FB-126, U-34 | T2 |
| VA32 | Sự kiện quảng cáo, tần suất paywall | ad_reward 317 lượt (iOS 219, Android 98), 14/05–27/09; ad_show 7 lượt, 1 user, 24/09. paywall_scr_view 93.314 / 20.383 user (10/08–08/09) = 4,58; trung vị 3, p90 10, top 10% = 37% lượt | GA4 BQ; slim cache; FB-082, FB-032 | T2 |
| VA33 | Gói được bấm trên paywall | 01/08–27/09: paywall_package_click 6.506 và paywall_upgrade_click 8.581 lượt, package ∈ {Monthly, Weekly, Yearly}; 0 giá trị khác | GA4Q bq_paywall_params.sql | T2 |
| VA34 | Nguồn remove_ads | 01/08–27/09: iOS 451 lượt / 353 user, Android 347 / 257; upgrade_click iOS 6 lượt, Android 1 | GA4Q bq_removeads.sql | T2 |
| VA35 | `Admob` theo tháng | 08/2026 0,245% `Re`; 09/2026 (01–19/20) 0,10%; iOS 86,1% `Admob` 12 tháng | BM; FB-035 | T2 |
| VA36 | Trước, sau quà tặng tranh | Bỏ VN: 01/02–04/08 41/81 (50,6%) so với 05/08–21/09 16/37 (43,2%), p=0,55, MDE ≈27,8 điểm; có VN 42/89 so với 16/37, p=0,70; theo ngày ra mắt từng nền tảng p=0,84 | corpus_coded.csv; FB-130; VA69 | T2 |
| VA37 | PAYWALL theo thời gian | Bỏ VN: 2025 3/14, 2026 59/121, p=0,087. Có VN: 3/33 (9,1%) → 60/132 (45,5%). 01/01–22/04 20/33 so với 23/04–21/09 39/88, p=0,15 | corpus_coded.csv; VN = Android 'vi' hoặc iOS 'VNM'; FB-131, FB-137 | T2 |
| VA38 | Theo nhóm thị trường, 2026 | Bỏ VN: tiếng Anh lõi 26/54 so với nước khác 33/67, p=1,0; MDE 25,6 điểm | corpus_coded.csv; FB-138; VA69 | T2 |
| VA39 | Giá trong review | PRICE 2025 1/33 → 2026 14/132, p=0,31; lời chê 0 → 11, p=0,12 (có VN). Sáu đoạn giữa mốc giá, bỏ VN: 4/8, 11/17, 8/14, 11/26, 8/16, 17/40; cặp liền kề p=0,51–0,77 | corpus_coded.csv; FB-136, FB-132; rev_an.py | T2 |
| VA40 | US iOS quanh 07/01/2026 | `Số đơn` / NUT 70/1.021 → 98/2.000; tử số gồm gia hạn; salesPkgMix bắt đầu 01/01/2026, ASC 05/04/2026, nên không có đơn mới trước 07/01 | BM US iOS; salesPkgMix; FB-048 | T2 |
| VA41 | iPad, báo cáo Apple | Đơn mới US iPad 630/665 (94,7%, 05/04–24/09); 1F → đơn mới 7 thị trường iPad 592/25.345 (2,34%) so với iPhone 34/4.418 (0,77%), 14/05–17/09, cao hơn ở cả 7 thị trường | ASC sales, Device; FB-120, FB-121 | T1 |
| VA42 | Lực của phép thử | Review 2026: PAYWALL 45,5%; MDE 36,6 / 25,5 / 18,0 điểm với 29 / 60 / 120 bài mỗi bên. Không-kém-hơn trên p=2,27%: biên 5% 212.963 user mỗi nhánh, 20% 13.310 (≈74 ngày ở 357,6 user mới iOS/ngày) | SCR/conv/R4_v3/recompute.py; FB-041 | T4 |
| VA43 | Tiền từ SKU bỏ quảng cáo | 10,5 user/ngày × 1–5% × 5,99 USD × 0,70 × 26.200 VND × 30 ngày = 0,35–1,73 triệu VND | recompute.py; VA34, VA12 | T4 |
| VA44 | Lifetime 0 đơn | Apple 05/04–26/09 chỉ có dòng 1F/3F/7F/IAY; salesPkgMix 01–08/2026 0; Play 0 | ASC sales Product Type Identifier; FB-062, FB-240 | T1 |
| VA45 | Mã khen cùng cửa hàng | iOS: COZY 6/47 so với Lake 14/306, p=0,036 (×5: 0,18); RELAX p=0,12; TOOL p=0,16. Gộp hai nền tảng 8/107, p=0,315, lực ≈18%. 4/8 bài COZY chỉ có 'cute'; 'Cozy' trong tên app US | SCR/wave2/voc/recent.pkl, 4–5★, 24 tháng; FB-141, FB-142 | T2 |
| VA47 | Cộng đồng trong review | iOS 4–5★ 0/47 so với Pigment 16/245 (p=0,084), Colorfy 8/140 (p=0,205), Lake 4/306 (p=1,0) | recent.pkl; FB-211 | T2 |
| VA48 | Tuổi | under_13 312/2.050 câu trả lời (14/05–17/09); người mua 7 ngày ≤ 18 tuổi 1/835; `Admob` > 0 ở mọi thị trường × nền tảng 05–09/2026 | PRF (dim=age); FB-210 | T2 |
| VA49 | Danh mục Play | 19 productId, tất cả là thuê bao | PPC, productId | T1 |
| VA50 | Lượng review | 2026: 132 review có chữ trong ≈8,6 tháng (15,3/tháng); iOS 4–5★ 38 | recompute.py | T2 |
| VA51 | Loại máy, US | Cohort 14/05–17/09, trả trong 7 ngày: Android máy tính bảng 10/547 (1,83%) so với iPad 298/10.925 (2,73%), p=0,28, MDE 2,0 điểm; điện thoại 9/1.366 (0,66%) so với iPhone 17/1.879 (0,90%), p=0,55; gộp 19/1.913 so với 315/12.804; tỉ lệ máy tính bảng 28,6% / 85,3%; tỉ số 0,40 → 0,67 khi chuẩn hoá theo cơ cấu máy iOS | GA4D bq_device.sql → bq_device.csv; dev_an.py, dev_an2.py | T2 |
| VA52 | Loại máy, 7 thị trường | Mantel–Haenszel theo nước, Android so với iOS: máy tính bảng trả / user mới OR 0,55 [0,33; 0,91], p=0,023 (×4: 0,09); bấm → trả OR 0,36 [0,21; 0,62], p=1,4×10⁻⁴ (×4: 0,0006); điện thoại OR 0,97 [0,52; 1,80] và 0,93 [0,48; 1,79]. Bấm / user mới máy tính bảng 191/1.393 (13,7%) so với 1.911/16.300 (11,7%). Tương tác máy tính bảng × nền tảng: trả / user mới p=0,16, bấm → trả p=0,03. Theo nước × loại máy: 0,41 → 0,62 lần | như VA51 | T2 |
| VA53 | iPhone so với iPad, GA4 | Bấm → trả 7 thị trường 24/322 (7,5%) so với 392/1.911 (20,5%), p=1,7×10⁻⁹; bấm / user mới 11,5% so với 11,7%; US 17/234 so với 298/1.372 | như VA51 | T2 |
| VA54 | Đối chiếu FB-030, 23/08–17/09 | Toàn thị trường: Android 23/820 bấm → trả; máy tính bảng 17/371 (4,6%) so với điện thoại 6/449 (1,3%), p=0,006; US điện thoại Android 0/326 so với iPhone 12/593 (một cửa sổ, không lặp lại ở 14/05–22/08) | như VA51, per = B_0823 | T2 |
| VA55 | `IAP` US 01–08/2026 | iOS 490.646.852; Android 31.917.508 VND (6,1%); `IAP` / NUT iOS 16.194, Android 8.976 | extract_bm_period.py --market US; bm_series.py | T2 |
| VA56 | `Admob` iOS theo chế độ | 10–12/2025: `Admob` 3.124.190 / `User tổng` 5.930 = 527 VND; / NUT 5.130 = 609 VND; 14,3% `Re` iOS; `IAP` / NUT 3.646. 03–08/2026: 33 VND / `User tổng`; 35 VND / NUT; 0,41% `Re`; `IAP` / NUT 8.562 | extract_bm_period.py --all-markets --platform iOS, cộng các nước; bm_series.py | T2 |
| VA57 | Lượt cài theo kênh (nền tảng tự báo) | Google Ads iOS 946 / 1.069 / 63 / 0 (10/2025–01/2026); Google Android 364 / 361 (11–12/2025) → 0; ASA iOS 0 → 285 / 709 / 1.311 (01–03/2026); Meta iOS 0 → 661 (01/2026) | PAD paid_ads_AA_all_cleaned.csv, conversion theo tháng × kênh × nền tảng | T2 |
| VA58 | Lịch phát hành iOS | 1.1.17 (24/11/2025) chế độ ngang iPad; 1.2.0 (02/12) Home mới; 1.2.4 (21/12) bút, cử chỉ máy tính bảng; 1.2.5 (01/01/2026); 1.2.6 (19/01) thêm FR, DE, PL, AR | VH AA_iosVersionHistory_2026-09-14.csv | T1 |
| VA59 | Cơ cấu review theo nền tảng | Bỏ VN: 2025 Android 12, iOS 2; 2026 68 và 53. PAYWALL 2026 iOS 30/53, Android 29/68, p=0,15; Android 2025 2/12 → 2026 29/68, p=0,12; tỉ lệ 2025 theo cơ cấu 2026 = 31,3% | corpus_coded.csv; rev_an.py | T2 |
| VA60 | BUG trong nội bộ AA | Android 13/96 so với iOS 5/69, p=0,31; 1–2★ 7/29 so với 2/15, p=0,70; Android 1–2★ PAYWALL 20/29 | corpus_coded.csv; rev_an.py | T2 |
| VA61 | Tháng 9 và build 325 | Crash 09/2026 (tới 25/09) 50/52 build 325; 08/2026 build 314 6 + 321 6; review Android 09/2026: 12, BUG 3 (#90, #91, #94, cả 3 bản 2.1.5). Cửa sổ 25/06–15/07: 4 review Android; P(0 BUG) 56% ở tỉ lệ 13,5%, 12% ở ba lần | SCR/evil_rc_crash_app_version.pkl; corpus_coded.csv; rev_an.py | T2 |
| VA62 | Sự kiện thuê bao Apple | 06/04–27/09/2026: Subscribe 1.001, Start Introductory Offer 161, Renew 1.538, Cancel 491 (Canceled 488, Billing issue 3); Days Before Canceling 0: 79, 0–3: 121 (3 giá trị âm bỏ ra); tắt ngày 0 theo gói: tuần 35 (Subscribe tuần 152), tháng 44 (478), năm 0 lượt Cancel; Refund 27; Billing Retry 211, cứu 155, huỷ sau thử lại 49. Play Sales: Refund 6 / 508 dòng | ASCE subscription_event_2026-04..09 (cộng Quantity); PLS Financial Status; payer_age.py | T1 |
| VA63 | Tuổi theo nền tảng | Android 1.157 người trả lời: dưới 19 568 (49,1%), dưới 13 223 (19,3%), người mua dưới 19 0 (tổng 1); iOS 893: dưới 19 267 (29,9%), dưới 13 89, người mua dưới 19 1 (tổng 7) | PRF dim=age; payer_age.py | T2 |
| VA64 | Chủ đề onboarding | iOS 39.393 user mới: cute 23.001 (58,4%), mua 1,98%; chủ đề khác 1,65–2,17%. Android 18.301: cute 7.673 (41,9%), 0,66%; khác 0,57–0,83% (chọn nhiều chủ đề) | PRF dim=theme; payer_age.py | T2 |
| VA65 | Ngưỡng bác phương án A | 2026 bỏ VN: 32 review 1–2★ PAYWALL trong 264 ngày = 6,8 / 8 tuần; P(≥14 | 6,8) = 1,0%; P(≥14 | 13,6) = 49% | rev_an.py; payer_age.py | T4 |
| VA66 | Trần tiền theo loại máy | Máy tính bảng Android 7 thị trường ở tỉ lệ bấm → trả của iPad: +23 người trả / 127 ngày ≈ 5,5 / 30 ngày × 215.239 VND ≈ 1,2 triệu. iPhone 7 thị trường ở tỉ lệ 1F → đơn mới của iPad: +69 / 127 ngày ≈ 16,3 / 30 ngày ≈ 3,5 triệu | VA52, VA41; ARPPU FB-036 (gồm gia hạn); payer_age.py | T4 |
| VA67 | Quanh 07/01, theo ngày | 01/12/2025–06/01/2026: 1,89 đơn / ngày, 27,6 NUT / ngày; 07–31/01: 3,92 đơn, 80,0 NUT | FB-048 (70/1.021 trong 37 ngày; 98/2.000 trong 25 ngày) | T2 |
| VA68 | Phương án D theo mốc có quảng cáo | 215.239 / 609 ≈ 353 NUT mỗi đơn; 609 / 8.562 = 7,1% `IAP` / NUT iOS 03–08/2026 | VA56; FB-036; misc.py | T4 |
| VA69 | MDE các phép so review | 81 so với 37 bài: 27,8 điểm (có VN 89 so với 37: 27,3); 54 so với 67: 25,6 điểm | rev_an.py | T4 |
| VB4 | Tiền, quảng cáo theo nhóm, 1–2★ | Thuê bao 612/861 tiền, 98/861 quảng cáo; Happy Color + Color Pop 485/1.496 tiền, 920/1.496 quảng cáo | recent.pkl | T2 |
| VB5 | Bảng 4, 1–2★ | Như Bảng 4 | SCR/wave2/voc/t3_share_low_24m.csv | T2 |
| VB6 | ADS 1–2★ | Happy Color 323/484; Color Pop iOS 311/521, Play 286/491; Recolor 38/172; Colorfy 35/171; AA 3/44 | t3_share_low_24m.csv | T2 |
| VB8 | Bảng 4, 4–5★ | Như Bảng 4 | SCR/wave2/voc/t4_share_high_24m.csv | T2 |
| VB11 | Tranh AI | Happy Color 51, Color Pop iOS 36, AA 1; nửa kỳ Happy Color 0,5% → 2,7%, Color Pop iOS 1,3% → 2,9%; p 0,056 / 0,048 | t13_halves.csv; t6_counts_24m.csv | T2 |
| VB14 | Chuyển app | SWITCH 114 trong 24 tháng; 34 có hướng; Artasy 0 | t11_comp_matrix.csv | T2 |
| VB16 | Trẻ em | KIDS 24 tháng Color Pop iOS 49, Happy Color 38, Color Pop Play 27, AA 1 | coded2.pkl | T3 |
| VB18 | Tô gọn trong nét ở đối thủ | Recolor 4★ 18/10/2024; Pigment 5★ 24/07/2026; Bloom 3★ 20/09/2026 | SCR/wave2/voc/corpus.csv | T3 |
| VB25 | Độ nhạy 12 tháng | Thuê bao 384/523 tiền; Happy Color + Color Pop 726/1.175 quảng cáo | recent.pkl | T2 |
| VB26 | BUG so với app Play | AA Android 12/96 (mã tay 13/96) so với Color Pop Play 31/1.187, Bloom 7/246; 1–2★ 6/29 (mã tay 7/29) so với 20/491, 6/178; AA iOS 2/15 so với Pigment 6/138 (p=0,18) | recent.pkl; corpus_coded.csv; FB-126 | T2 |
| VB27 | ONETIME | 11/6.687 (0,16%) trong 24 tháng | recent.pkl | T2 |
| VB28 | ONETIME đọc toàn văn | Mở toàn bộ 7 (Lake 3, Infinity 2, Bloom 1, Color Pop Q10); bỏ quảng cáo 3 (Happy Color); 1 không rõ. Quét thêm 4 cụm: +7–8 bài, độ bắt ≈53–61% | recent.pkl; FB-066, FB-067 | T2 |
| VB29 | PAYWALL cùng khung | iOS, kho mục tiêu, 5 ngôn ngữ, mã máy: AA 7/7; Lake 86/152 (p=0,042), Pigment 61/137 (p=0,004), Recolor 98/171 (p=0,042), Colorfy 51/161 (p<0,001); sau ×4: Pigment 0,016, Lake và Recolor 0,17 | recent.pkl (low, lang5); FB-143 | T2 |
| VB30 | Độ bắt ngoài mẫu | PAYWALL trên AA 1–2★: 22/33 (iOS 11/13, Android 11/20); trong mẫu chỉnh 64/70 | recent.pkl; val_metrics.csv; FB-144 | T2 |
| VB32 | Play của đối thủ, API Play | Recolor, Colorfy có trên Play; review Play trên đĩa chỉ Bloom, Color Pop. play_get_crash_rate, play_get_anr_rate trả lỗi API chưa bật (28/09) | REVC; MCP play-console; FB-127 | T1 |
| VB33 | Volume 'therapy', 'cozy' | GB/CA/AU (25/09): 66 dòng 'therapy', 0 vượt sàn; 39 dòng 'cozy/cosy', 8 vượt sàn. US: 1.006/1.008 cụm AA ở sàn | ATK; ATV; recompute.py; FB-165 | T3 |
| VB34 | Phụ đề đối thủ | Lake US 4.32.0 (22/09/2026) "Color Therapy, Calming ASMR" (trước đó "Cute, Cozy Pages, Relaxing Art"); Pigment "Color Therapy & Painting"; Infinity "Color Therapy: Paint & ASMR" | StoreListing_iOS_AA+4rivals_49markets_2026-09-14.csv; FB-166 | T2/T3 |
| VB35 | Pigment trên Play | com.pixite.pigment HTTP 404 (28/09); lý do rời Play chưa rõ, chỉ là giai thoại cho H2c (T4) | curl; FB-197 | T1 |
| VC2 | Động cơ, mẫu tay | 68/129 bài có động cơ; không dùng để xếp hạng: 67/68 bài đến từ truy vấn động cơ (FB-146) | SCR/wave2/reddit/handcode*.py | T2 |
| VC3 | Động cơ, máy | 3.003 bài: 750 / 465 / 418 / 219 / 187 / 121 | final_tables.json | T2 |
| VC7 | Artasy trên Reddit | 1 bài đội phát triển (06/05/2025), 1 bài user (27/10/2025) | RDT | T1 |
| VC9 | Chê tranh AI theo năm | 2019–2023 0/613; 2024 2/544; 2025 ≈9/1.180; 2026 ≈12–13/666 | final_tables.json + soát tay 31 bài | T2 |
| VC12 | Từ phong cách | Coco Wyo 122 / 117 tác giả; cozy/cosy 122 / 117; Bobbie Goods 32 / 31 | league.json | T2 |
| VC15 | Lake, Pigment, Infinity không có trên Play | Tra package, tên, trang nhà phát hành (10/09/2026); Pigment 404 (VB35) | KBC | T1 |
| VC16 | Động cơ ngoài truy vấn động cơ | 1.501 bài: tự hào 111, cộng đồng 69, sáng tạo 46, thư giãn 41, căng thẳng 23, sở thích 20 | final.pkl (motq) | T2 |
| VC18 | Người tìm app muốn mua một lần | ≈7/107 nói rõ one-time / lifetime / non-subscription | verified_seekers.csv; FB-212 | T3 |
| VC19 | iPad trên Reddit do truy vấn | 36/36 lượt nhắc iPad từ truy vấn "ipad"/"procreate coloring" hoặc r/ipad; 64 người tìm app ở r/Coloring, r/AdultColoring ngoài truy vấn "ipad": 0 iPad, 30 Android | verified_seekers.csv × RDT; FB-148 | T2 |
| VK1 | Độ chính xác độc lập | Mọi mã có báo số ≥ 80% trên 520 đoạn trích | SCR/wave2/voc/precision_holdout.csv | T2 |
| VK3 | Mã hoá lại AA | 30/33 trùng trọn tập mã; kappa PAYWALL 0,939 | SCR/wave1/voc/codes_pass1.py, codes_pass2.py | T2 |

## Phụ lục B — Ký hiệu đường dẫn, lệnh tính lại và bản đồ năng lực

**Ký hiệu:** REVP = products/AA/Raw Data/UA/ASO/Reviews/play_reviews_{2025-04-01_2026-09-16,2026-06-27_2026-09-25}.csv · REVI = products/AA/Raw Data/Reviews/asc_reviews_AA_2025-04-01_2026-09-25.csv · REVC = Raw Data/Market Metrics/art/2026/Reviews/ · RDT = Raw Data/Social Data/research_voice/art/art_coloring_voice_20260925/reddit_raw_posts_en.csv · GA4Q, GA4D = GA4 BigQuery qua scripts/ga4_bq_query.py --product AA · PRF = products/AA/Raw Data/GA4/profile/ga4_profile_AA_20260514_20260917.csv · ASC = products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-04..09.csv · ASCE = …/ASC Sales/subscription_event/AA_asc_subscription_event_2026-04..09.csv · PLS = products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Sales_*.csv · VH = products/AA/Raw Data/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv · PAD = products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv · PRICE = products/AA/Raw Data/Business Metrics/Price History/AA_iosPriceHistory_US-GB-CA-AU-DE-FR-VN_20260925.csv · PPC = …/Price History/AA_playPriceCatalog_all-regions_20260925.csv · ATK = Raw Data/Market Metrics/art/2026/AppTweak/at_kw_top_6744361460-1183717726_us-gb-de_2026-08-25_2026-09-24.csv · ATV = …/AppTweak/at_kw_volume_bulk_6744361460_gb-ca-au_2026-09-25.csv · ATI = Raw Data/Market Metrics/art/{2025,2026}/AppTweak/at_iaps_*.csv · ATR = AppTweak at_ratings_* (US) · LOGA, LOGV = products/AA/Finalized/aso/_logs/ios-appinfo_uk-ca-au_20260925.json, ios-version-2.1.6_{en-GB,en-CA,en-AU}_20260925.json · BM = products/AA/Raw Data/Business Metrics/202[56]/AA_busMetrics_*_{iOS,Adr}_Q*_*.csv · EVT = products/AA/knowledge-base/product/event-tracking.md · KBC = knowledge-base/vertical/art/competitors.md · FBK = SCR/factbase/aa_factbase.md · SCR = C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad · V4 = SCR/conv/R4_v4

**Lệnh tính lại (PYTHONIOENCODING=utf-8):**
- VA51–VA54: `python scripts/ga4_bq_query.py --product AA --max-gb 30 --format csv --max-rows 1000 --sql "$(grep -v '^--' <V4>/bq_device.sql)"` (dry-run trước: 7,26 GiB) → <V4>/bq_device.csv; rồi `cd <V4> && python dev_an.py && python dev_an2.py && python misc.py`.
- VA55, VA56: `cd <V4> && python bm_series.py` (gọi scripts/extract_bm_period.py --product AA theo tháng, cộng các thị trường).
- VA36–VA39, VA59–VA61, VA65, VA69: `cd <V4> && python rev_an.py` (đọc corpus_coded.csv, SCR/evil_rc_crash_app_version.pkl).
- VA62–VA66: `cd <V4> && python payer_age.py`. VA57: đọc PAD, cộng conversion theo tháng × channel × platform. VA58: đọc VH, lọc release_date 11/2025–02/2026. VA67, VA68: phép tính trên FB-048, FB-036, VA56 (misc.py).
- VA1–VA3, VA42, VA43, VA49, VA50, VB33: `python <SCR>/conv/R4_v3/recompute.py`. VA33, VA34: truy vấn bq_paywall_params.sql (12,6 GiB) và bq_removeads.sql (12,9 GiB) trong <SCR>/conv/R4_v3.
- VA7, VA26, VA45, VA47: đọc corpus_coded.csv, recent.pkl; đối chiếu FB-130, FB-139–FB-142. VA27–VA32, VA35, VA40, VA41, VA44, VA48, VB26, VB28–VB30, VB32, VB34, VB35, VC18, VC19: dòng FB tương ứng trong FBK (hai lượt tính lại độc lập).
- VB4, VB5, VB6, VB8, VB11, VB14, VB16, VB18, VB25, VB27, VC2, VC3, VC7, VC9, VC12, VC15, VC16, VK1, VK3: `cd <SCR>/wave2/voc && python build.py && python tables.py && python tables2.py`; `cd <SCR>/wave2/reddit && python classify3.py && python final.py && python league.py`; `python <SCR>/wave2/voc/validate.py`.

**Bản đồ năng lực cho crash rate Android (28/09/2026):** chạy được: đếm crash theo bản và mã máy từ thư mục stats/crashes của Play GCS (bản sao trong SCR, chưa land Raw Data). Chặn vì: `play_get_crash_rate`, `play_get_anr_rate` trả "Play Developer Reporting API chưa được bật cho GCP project" (FB-127). Cần: Product bật API một lần; kế đó Extractor kéo crash rate và ANR rate 28 ngày theo bản và loại máy, kèm số máy đang dùng từng build để chuẩn hoá.

## Phụ lục C — Trích dẫn nguyên văn (26 câu, đã soát an toàn thương hiệu) và bộ mã

| Q | Nguồn | Nguyên văn | Nghĩa tiếng Việt |
|---|---|---|---|
| Q1 | AA #145 · iOS · USA · 1★ · 29/06/2026 | "Out of 213 pages to color you only have 13 unlocked for free" | Trong 213 trang chỉ có 13 trang được mở miễn phí |
| Q2 | AA #155 · iOS · ISR · 1★ · 21/08/2026 | "I started with a palette of browns and blues … to use the usual colors, you have to pay a hefty price" | Bảng màu khởi đầu toàn nâu và xanh; muốn dùng màu thường phải trả giá cao |
| Q3 | AA #147 · iOS · USA · 4★ · 01/07/2026 | "I’ve tried so hard to find an app like this that doesn’t make you pay right away before you can even color anything! … The one down side is that most of the pictures are locked." | Tôi tìm mãi mới thấy một app không bắt trả tiền trước khi kịp tô gì; điểm trừ duy nhất là phần lớn tranh bị khoá |
| Q4 | AA #123 · iOS · USA · 4★ · 19/04/2026 | "just wish for each art piece colored, it would unlock another or two without having to go premium" | Ước gì mỗi tranh tô xong thì mở thêm một hai tranh mà không cần lên premium |
| Q5 | AA #78 · Android · en · 5★ · 15/08/2026 | "they have a feature where you can color within the lines which makes is so much easier for us with unsteady hands" | App có tính năng tô gọn trong nét, dễ hơn hẳn cho người tay không vững |
| Q6 | AA #150 · iOS · ROU · 1★ · 10/07/2026 | "The App is shutting down every 2 minutes, I have reinstalled it again and lost most of my drawings" | Cứ 2 phút app tự tắt; cài lại thì mất gần hết tranh (review iOS, không dùng cho H2) |
| Q7 | AA #157 · iOS · USA · 5★ · 29/08/2026 | "This app is so good and cozy that I paid for premium. I tried other apps and they were not as cozy … every other app is just way to complex." | App hay và cozy tới mức tôi đã mua premium; app khác không cozy bằng và đều quá phức tạp |
| Q8 | AA #120 · iOS · GBR · 5★ · 02/04/2026 | "I’ve already had 2 friends download the app and they are just as in love with it as me." | Đã có 2 người bạn cài app theo tôi, và họ cũng mê như tôi |
| Q9 | Lake · iOS · US · 1★ · 15/09/2026 | "how about a few free pages a week and then also have paid downloadable content. Or at least give me a free sample without wrapping me up in accounts and commitments before I even tried it" | Sao không cho vài tranh miễn phí mỗi tuần rồi bán thêm nội dung? Ít nhất cho dùng thử mà không bắt tài khoản, ràng buộc trước khi tôi kịp thử |
| Q10 | Color Pop · iOS · US · 1★ · 05/09/2026 | "You need to pay for COLORS??? In a COLORING APP? … I would have considered a one-time purchase for this. But $8 a WEEK?" | Phải trả tiền cho màu trong một app tô màu? Tôi đã tính mua đứt một lần, nhưng 8 USD một tuần thì không (nhu cầu mở toàn bộ) |
| Q11 | Happy Color · iOS · US · 1★ · 13/09/2026 | "Literally in the middle of coloring, ads will pop up interrupting your time. … Actively looking for a replacement app that will not interrupt during a coloring session" | Đang tô dở thì quảng cáo bật lên cắt ngang; tôi đang tìm app khác (review đối thủ, chỉ dùng cho J3) |
| Q12 | Happy Color · iOS · AU · 5★ · 14/09/2026 | "It’s got a great community and a good range of images." | App có cộng đồng tuyệt vời và kho tranh đa dạng |
| Q13 | Happy Color · iOS · CA · 5★ · 14/07/2026 | "The thing that really sold it for me was the one time purchase to not have ads … I’m so sick of seeing subscriptions for colouring apps" | Điều thuyết phục tôi là gói mua một lần để bỏ quảng cáo; tôi đã quá chán cảnh app tô màu nào cũng bán thuê bao (không nêu giá) |
| Q14 | Pigment · iOS · GB · 5★ · 19/06/2026 | "At the end of a stressful day this app helps me wind down" | Cuối một ngày căng thẳng, app giúp tôi thả lỏng |
| Q15 | Pigment · iOS · US · 5★ · 24/07/2026 | "Creating from scratch is often disconcerting to me as my hands shake. This app has given me more confidence just by coloring." | Tay tôi hay run nên tự vẽ từ đầu rất khó; chỉ tô thôi mà app đã cho tôi thêm tự tin |
| Q16 | Pigment · iOS · US · 1★ · 08/05/2026 | "when half of those pages are ai slop that can’t be colored properly because placement & anatomy is off and lines aren’t properly connected" | Khi nửa số tranh là hàng AI kém, không tô nổi vì bố cục lệch và nét không khép kín |
| Q17 | Recolor · iOS · US · 1★ · 29/03/2026 | "all of my incomplete pictures are gone that I hadn’t published." | Toàn bộ tranh tô dở chưa đăng đều biến mất |
| Q18 | Reddit r/AdultColoring 1q3kwnv · 04/01/2026 · 13 điểm | "I need to quiet my brain for better sleep … so I decided to try coloring. But I also didn't want to haul out my pens every time" | Tôi cần đầu óc yên lại để ngủ ngon hơn nên thử tô màu, nhưng không muốn lần nào cũng phải bày bút ra |
| Q19 | Reddit r/ipad 1mfle65 · 02/08/2025 | "Is there any iPad app that you can actually just use the Apple Pencil to color like a real coloring book, not by number … It’s super annoying. Have found nothing." | Có app iPad nào cho dùng Apple Pencil tô như sách tô thật, không theo số không? Tìm mãi không ra |
| Q20 | Reddit r/Coloring 1bjunfp · 21/03/2024 · 10 điểm | "Pigment used to be my go-to, but they quit working on Android and the last version is broken on my phone. I loved being able to *color* color, and not just tap to fill." | Pigment từng là app chính của tôi nhưng họ bỏ Android; tôi thích được tô thật, không chỉ chạm để đổ màu (giai thoại; lý do Pigment rời Play chưa rõ) |
| Q21 | AA #164 · iOS · USA · 5★ · 18/09/2026 | "Just wish there were more coloring pages for free but I think you have to do the first to and then more unlock and its more paced" | Ước có thêm tranh miễn phí, nhưng hình như phải tô xong mấy tranh đầu thì mới mở thêm, theo nhịp |
| Q22 | AA #72 · Android · en · 1★ · 01/08/2026 | "To watch an ad then not get the page selected for watching" | Xem quảng cáo xong mà không nhận được trang đã chọn |
| Q23 | AA #15 · Android · en · 3★ · 31/05/2025 | "Personally, I'd rather just put up with ads than do subscriptions." | Cá nhân tôi thà chịu quảng cáo còn hơn đăng ký thuê bao |
| Q24 | AA #75 · Android · en · 3★ · 07/08/2026 · bản 2.1.3 | "it leaves immediately I color" | Vừa tô là app thoát ngay |
| Q25 | AA #21 · Android · en · 1★ · 18/11/2025 · bản 1.1.16 | "TOO MANY ADS" | Quá nhiều quảng cáo |
| Q26 | AA #70 · Android · fr · 1★ · 18/07/2026 | "trop de pub trop de bug et beaucoup trop de pub qui me disent de passer a premium" | Quá nhiều quảng cáo, quá nhiều lỗi, và quá nhiều lời mời lên premium |

Soát an toàn thương hiệu: 0 câu về tôn giáo, tâm linh, LGBTQ+ hay hôn nhân; không câu nào dùng trẻ em; "mandala" không được trích; câu về căng thẳng giữ đúng lời user, không thành lời hứa quảng cáo.

**Bộ mã (tóm tắt; bảng đầy đủ 23 mã như bản 2, SCR/wave2/voc/val_metrics.csv):** một review được gắn mã khi có nhắc tới chủ đề, không kể khen hay chê; khen hay chê đọc từ số sao. Độ chính xác trên mẫu độc lập ≥ 80% ở mọi mã có báo số (VK1). Độ bắt chỉ đo trên mẫu 150 bài đã dùng để chỉnh (PAYWALL 64/70); ngoài mẫu, trên AA 1–2★, PAYWALL bắt 22/33 (iOS 11/13, Android 11/20) (VB30). Mã bắt sót nhiều trong mẫu chỉnh: LIB 9/15, REQUEST 14/17, WTP 1/3, SWITCH 6/8, nên các số này là mức sàn. AA: mã hoá lại mù 33/165 bài, trùng trọn tập mã 30/33 (VK3).

## Phụ lục D — Phản hồi phản biện

**Các vòng trước:** bản 1 → bản 2 (The Evil bản 1, Flawed 3/10; 23 mục: chấp nhận 19, một phần 4) gỡ các hành động, tách nền tảng cho BUG, thêm độ nhạy 12 tháng, bỏ cụm VN khi đếm mã khen. Bản 2 → bản 3 (The Evil bản 2, Flawed 3/10; 18 mục: chấp nhận 8, một phần 10) bỏ D7 9,6%, tách H2 ba nhánh, thêm Lifetime chưa từng được chào, rút H6 vì bước nhảy lời chê chưa xác lập, dựng Bảng 2 cùng cửa hàng.

**Vòng này (bản 3 → bản 4, The Evil bản 3: Flawed 3/10; 8 Critical, 8 Major, 5 Minor):** chấp nhận 16, chấp nhận một phần 5, bác 0.

| # | Mục phản biện (mức) | Phản hồi | Đã đổi gì | Bằng chứng |
|---|---|---|---|---|
| C1 | Chênh Android–iOS nhiễu cơ cấu thiết bị (Critical) | Một phần | Thêm H2d và Bảng 5; rút "ba thước đo" và câu KQ cũ; R2 giữ ứng viên ở chưa quyết được. Sửa hai điểm: trên 14/05–17/09 và theo nước, điện thoại Android ngang iPhone (OR 0,97); hụt nằm ở máy tính bảng, bước bấm → trả (OR 0,36), nên không đổi ứng viên thành "máy tính bảng Android dùng bút". Số 0/326 là một cửa sổ | VA51–VA54 |
| C2 | H2a giữ bằng tín hiệu thiếu tỉ lệ nền; phép thử không đo tiền (Critical) | Một phần | Bỏ "≥6/13 bài BUG từ máy tính bảng"; thay phép thử H2a bằng so theo loại máy trong GA4; bật API chuyển thành bước kiểm hồi quy theo bản (Exec Android P3), không còn dùng để giải thích điểm 1–2★; thống nhất trạng thái H2 ở thân bài và KQ. Sửa: ở trả / user mới không có hụt riêng máy tính bảng, nhưng ở bấm → trả có (tương tác p=0,03), nên H2a chưa bác | VA52, VA60 |
| C3 | Tập nhánh lời chê 2026 không MECE; "bác" ở p=1,0 (Critical) | Chấp nhận | "Bác" → chưa phân biệt được, MDE 25,6 điểm; bảng năm nhánh cùng mốc ở §3.1, kiểm từng nhánh trên dữ liệu có sẵn; D quay lại bàn cân R3. Ghi chú: cú tăng 49 → 281 ngày 06/01 là toàn iOS, US iOS chỉ 24 → 36 (FB-115) | VA56–VA59, VA69 |
| C4 | "So Android AA với app Play không vướng lệch lời mời chấm sao" chưa kiểm (Critical) | Chấp nhận | Rút câu; hai phép so với app Play chỉ đọc hướng; thêm xác nhận lời mời chấm sao Android vào Cần quyết (2) | VA27, U-28 |
| C5 | Loại D, E6 bằng `Admob` đo lúc quảng cáo gần như tắt (Critical) | Chấp nhận | Tính lại ở 10–12/2025: 609 VND / NUT, 1 đơn ≈ 353 user mới, hoà vốn nếu mất < ≈7% `IAP`; lý do còn lại là nhóm tuổi, U-01, #72. E6 so với `IAP` / NUT Android 8.976 VND, chuyển sang "chưa ước được" | VA56, VA68 |
| C6 | Dùng PAYWALL 1–2★ của Lake, Recolor chống B (Critical) | Chấp nhận | Bỏ khỏi cột Chống của B và khỏi Exec Summary; ghi câu hỏi của H1 là mức giảm; đặt dải 29,8–64,6% ở dạng mô tả, không dùng cân B | Bảng 4 |
| C7 | 'Cozy' dựa trên p chưa hiệu chỉnh; đọc Lake một chiều; lượt kéo volume không có luật (Critical) | Chấp nhận | COZY p=0,18 sau ×5, gộp p=0,32 → chưa phân biệt được; bỏ PAYWALL p=0,042 khỏi Exec; H5 ghi hai cách đọc; bỏ bước kéo volume; thêm chủ đề onboarding (cute 58,4%, tỉ lệ mua không đổi) | VA45, VA64, VB29 |
| C8 | 68,6‰ → 49,0‰ quanh 07/01 là do mẫu số phình (Critical) | Chấp nhận | Rút câu; ghi số theo ngày và nói rõ phép so không đọc được tác động giá; không có đơn mới trước 07/01 trên đĩa | VA40, VA67 |
| M1 | Loại nhánh hồi quy bằng 0/13 khi cửa sổ có 4 review (Major) | Chấp nhận | Ghi chưa đủ mẫu (xác suất thấy 0 bài 56%); đưa build 325 và 2.1.5 vào cột Thuận; ghi chưa chuẩn hoá theo máy đang dùng | VA61 |
| M2 | Bấm → trả 2,8% / 18,7% là toàn thị trường, đặt dưới dòng US (Major) | Chấp nhận | Sửa nhãn VA29; tính lại theo loại máy, US và 7 thị trường (MH theo nước); cờ theo user nên lượt bấm lặp không làm lệch | VA29, VA51–VA53 |
| M3 | "Ba thước đo" dùng ba đối chứng khác nhau (Major) | Chấp nhận | Bỏ cụm này ở Chốt; Bảng 2 thêm phép so trong nội bộ AA: BUG p=0,31 | VA60 |
| M4 | Thiếu tiếng nói người đã trả (Major) | Một phần | Thêm §3.4 từ sự kiện thuê bao Apple và Play Sales. Sửa: "theo mốc giá 07/01" không làm được vì dữ liệu Apple bắt đầu 05/04/2026; thử lại thanh toán khi gia hạn là lỗi thẻ, không phải đối chứng cho bước mua đầu của H2b | VA62 |
| M5 | Bỏ sót tỉ trọng user vị thành niên (Major) | Chấp nhận | Tuổi theo nền tảng vào H2c, cột Chống của B, dòng tuân thủ; ghi giới hạn luồng onboarding cũ (3,6% user mới). Chưa tách được tuổi × loại máy vì profile không có loại máy | VA63 |
| M6 | 0,16% review đọc thành "nhu cầu nhỏ" (Major) | Chấp nhận | Đổi thành "chưa đo được nhu cầu" (T3) ở Exec, §3.8, E1 | VB27 |
| M7 | H4 chạy trên Android khi H2b chưa kiểm (Major) | Chấp nhận | H4 chỉ chạy khi R1 #4 bác lỗi luồng; ghi sai số tính với luồng không mất người | H4 |
| M8 | Phương án A không có điều kiện bác, chi phí một chiều (Major) | Chấp nhận | A = mặc định do chưa có thước đo; ngưỡng bác ≥14 review 1–2★ PAYWALL trong 22/09–16/11 hoặc điểm iOS US < 4,5★; chi phí giữ nguyên ghi chưa ước được; §3.9 Falsifiability → Đạt một phần | VA65 |
| m1 | GA4 đã phân biệt H2b với H2c (Minor) | Một phần | Đưa số bấm và bấm → trả theo loại máy vào §3.2. Kết luận ngược hướng: iPhone dùng luồng Apple cũng chỉ trả 7,5% khi đã bấm, nên mẫu hình nghiêng H2c hơn H2b | VA53 |
| m2 | Sổ còn số đã rút, lọc VN không đều, MDE thấp (Minor) | Chấp nhận | Sửa VA37 (3/33 → 60/132); sáu đoạn giá và phép quà tặng bỏ VN; MDE 27,8 điểm; Scope ghi quy tắc bỏ VN | VA37, VA39, VA69 |
| m3 | Android có hai dòng P1, iPhone không có giả thuyết (Minor) | Chấp nhận | Android xuống P2, P3; thêm H7 iPhone với bước rẻ nhất và luật quyết | VA41, VA53, VA66 |
| m4 | SKU Remove Ads tạo động cơ tăng quảng cáo, rủi ro hoàn tiền (Minor) | Chấp nhận | Ghi rủi ro vào H4, ràng buộc giữ mật độ quảng cáo, theo dõi hoàn tiền | H4 |
| m5 | Pigment rời Play dùng như bằng chứng cấu trúc (Minor) | Một phần | Hạ xuống giai thoại (T4), bỏ khỏi H2c và KQ. Chưa dùng doanh thu của app thuê bao trên Play vì lượt kéo tải đối thủ trả rỗng (FB-194) | VB35 |
| KQ | Nếu máy tính bảng Android không thấp hơn iPad ở p<0,05, R2 dựa vào đâu để hạ "có trên Android"? | Trả lời: R4 rút đề nghị hạ | US: máy tính bảng Android 10/547 (1,83%) so với iPad 2,73%, p=0,28 (MDE 2,0 điểm); 7 thị trường theo nước: trả / user mới OR 0,55, p=0,09 sau hiệu chỉnh, chưa phân biệt được; chỉ bước bấm → trả khác (OR 0,36). R2 giữ ứng viên ở chưa quyết được; R1 #4 tách loại máy quyết theo luật ở H2 | VA51, VA52 |

## Phụ lục E — Danh sách phương án thô và bước sàng lọc

Sinh bởi researcher trên dữ liệu R4, bốn kỹ thuật: (a) đảo quy ước ngành, (b) bất đối xứng trong dữ liệu của AA, (c) nhu cầu chưa đáp ứng trong review và Reddit, (d) thứ AA đã có mà chưa dùng.

| # | Kỹ thuật | Phương án thô | Sàng lọc | Đi đâu |
|---|---|---|---|---|
| E1 | a | Bán mở toàn bộ một lần thay cho thuê bao | Nhu cầu chưa đo được (T3); Lifetime chưa từng được chào; 23% đăng ký gói tuần tắt gia hạn ngay trong ngày | H3 (R3) |
| E2 | a | Paywall hiện khi đã tô xong tranh đầu | Đã là ứng viên của R1 #5 | R1 #5 |
| E3 | a | Không nới phần miễn phí, giảm tần suất paywall | 2/63 lời chê nói về mời mua dồn dập | §3.7 C |
| E4 | b | Nói với người dùng iPad + Pencil trước (94,7% đơn mới US trên iPad) | Không khác Lake, Pigment; 0/165 review nhắc thiết bị | §3.8, R5, R7 |
| E5 | b | Giữ 'Cozy' làm làn riêng khi Lake, Pigment, Infinity cùng dùng 'Color Therapy' | Chưa phân biệt được; tỉ lệ mua không đổi theo chủ đề | H5 (R7) |
| E6 | b | Dùng Android làm kênh reach giá rẻ thay vì điểm khác biệt | `IAP` / NUT Android US 8.976 VND; CPI Android chưa có trên đĩa; chưa ước được | R1, R6 |
| E7 | b | Đo listing ở GB/CA/AU vì user mới ngoài quảng cáo ở đó ≈90% là iPad | Nhiễu vì quảng cáo từ 22/09 và chữ quảng bá 25/09 (DNU-105) | Loại |
| E8 | c | Tô thật bằng cọ, không chạm-để-tô | Ngang Lake, Pigment trên iOS | J5 |
| E9 | c | Nhập ảnh riêng để tô | Pigment đã có; AA 2 lời xin | R2 (khoảng trống tính năng) |
| E10 | c | Sao lưu tranh khi cài lại, đổi máy | LOSS 14/6.687; AA 2/165 | R2 |
| E11 | d | Bán SKU bỏ quảng cáo cho người vào từ nút remove_ads | 0,35–1,73 triệu VND/30 ngày (T4); chờ R1 #4 | H4 (R3), không ưu tiên |
| E12 | d | Sửa lỗi nhận thưởng quảng cáo (#72) rồi mới bàn mở bằng quảng cáo | 1 review; ad_reward 317 lượt / 76 ngày | Product, trước phương án D |
| E13 | d | Đọc quà tặng tranh (từ 05/08) như thí nghiệm tự nhiên về phần miễn phí | MDE ≈27,8 điểm, chưa đủ lực | VA36 |
| E14 | d | Nhấn "không quảng cáo xen lúc tô" trên listing | ad_show gần như không bắn, nhưng vị trí quảng cáo theo bản chưa có bản ghi (U-13) | R7, khi Product đã xác nhận |
| E15 | b | Chẩn đoán paywall iPhone (iPhone trả khi đã bấm 7,5% so với iPad 20,5%) | Bước rẻ nhất: so màn paywall hai loại máy | H7 |
