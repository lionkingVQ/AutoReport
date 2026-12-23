# Giá, gói và paywall của Artasy so với đối thủ — 7 thị trường, 09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-28 (bản sửa lần 4)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** monetization-specialist + researcher (Đợt 2, bước 2.1 → quyết định D3; bản sửa lần 4 sau phản biện 29/09: một luật cửa sổ sạch cho cả ba lần đổi gói tuần, đọc yearly_offer riêng iPad theo LTV, bỏ việc giữ nguyên tới 26/12, thay A/B xếp đầu bằng phép thử hai yếu tố trên SKU có sẵn)
**Period so sánh:** 7 đoạn cấu hình US iOS 06/04–24/09/2026; cửa sổ 7 và 14 ngày liền trước/sau mỗi lần đổi gói tuần (12/05, 22/06, 24/07); yearly_offer: 24/07–06/09, 10/08–06/09, 17/08–06/09 so với 07/09–24/09; giá khách trả 04/08–26/09/2026; đối thủ: bản ghi AppTweak thấy từ 01/09/2026
**Nguồn dữ liệu:** products/AA/Raw Data/Business Metrics/ASC Sales/{sales,subscription_event,subscriber}/AA_asc_*_2026-04..09.csv (vendor ARTASY, từ 05/04/2026); products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_{US,VN}_*_Q[1-3]_2026.csv; products/AA/Raw Data/Business Metrics/Price History/AA_iosPriceHistory_US-GB-CA-AU-DE-FR-VN_20260925.csv; products/AA/Raw Data/UA/ASO/App Store Connect/Version History/AA_iosVersionHistory_2026-09-14.csv; GA4 BigQuery (một truy vấn 2,76 GiB, user mới US iOS 23/08–17/09); Raw Data/Market Metrics/art/{2025,2026}/AppTweak/at_iaps_*.csv và _raw/iaps__6744361460_*.json; Raw Data/Market Metrics/art/2026/Reviews/; fact base dùng chung R1–R7 ngày 28/09/2026 (mã FB-, LF-, DNU-, U-; Phụ lục A)
**Scope:** US, GB, CA, AU, DE, FR, VN × iOS (AA và đối thủ cùng cửa hàng, cùng loại tiền) + Android (chỉ giá AA). Đơn mới = Units > 0 có Subscription = New trên báo cáo Sales Apple (tới 24/09); lượt tải đầu = Product Type 1F. Tiền giữ loại gốc. Lịch đo US iOS thuộc R1 bản 4: đo Comp 19/10–15/11 trên một cấu hình paywall và giá cố định.
**Báo cáo đi kèm:** R1 `all_research_all_20260925_user-behavior-money-map_2025-09_2026-08.md` (bản 4, sở hữu lịch đo US iOS, Comp, chi UA); R2 `all_competitors_all_20260926_landscape-segment-map_2025-09_2026-09.md`; R4 `all_research_all_20260926_voice-of-customer-reviews_2025-04_2026-09.md`; R5 `all_research_personas_20260926_artasy-personas-anti-personas_2026-05_2026-09.md`; R6 `all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md`; R7 `all_aso_all_20260926_keyword-brandterm-competitor_2026-08_2026-09.md`.

## 0. Chốt

- **Tình hình:** Gói tuần ẩn từ 24/07; yearly_offer 27,99 USD thay gói năm từ ≈07/09; đơn mới / lượt tải đầu iPad US 4,03% (07–24/09, T1).
- **Nguyên nhân chính:** Chưa xác định: cửa sổ sạch quanh 24/07 giảm một nửa, quanh 22/06 không đổi; yearly_offer trên iPad nghiêng dương (T4).
- **Cần quyết:** (1) gói tuần: bật lại 01–04/10 kèm phép đọc (R3 nghiêng) hay giữ ẩn tới 15/11; (2) phép thử hai yếu tố từ 16/11.
- **Rủi ro lớn nhất:** Nếu gói tuần có ích, mỗi ngày giữ ẩn mất 0,3–1,1 triệu VND (T4); gia hạn năm 2 của yearly_offer chỉ thấy từ 08/2027.

## 1. Executive Summary

Bản 4 đọc mọi lần đổi cấu hình bằng một luật: tối đa 7 ngày liền trước/sau, trong cùng một bản app, lượt tải lệch không quá ±20%, báo kèm iPad và số đơn tuyệt đối (3.1, 3.5). Theo luật đó, câu "ẩn gói tuần không làm giảm chuyển đổi" của bản 3 bị rút; hai lần đổi đọc được cho kết quả trái nhau (24/07 giảm một nửa, 22/06 không đổi), nên H-W chưa quyết được. Phép đo Comp của R1 chỉ cần một cấu hình cố định trong 19/10–15/11, không cần gói tuần ẩn, nên bản này đặt lên bàn phương án bật lại trước cửa sổ, có phép đọc trượt được, kèm chi phí của cả hai phía. Không giữ nguyên cấu hình sau 15/11.

### US iOS (61,09% Re 12 tháng; 94,7% đăng ký mới US trên iPad, FB-120)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Gói tuần ẩn từ 24/07. Cửa sổ sạch (cùng bản app): lần ẩn 24/07 đơn mới / lượt tải 2,89% → 1,35% (p 0,014), lần bật 22/06 1,93% → 2,04% (p 0,88) (Bảng 2) | Giả thuyết H-W chưa quyết được: hai lần đọc sạch trái nhau, mỗi cửa sổ 12–36 đơn, cả hai ở cấu hình chưa có yearly_offer (T4) | K2: bật lại 01–04/10, đọc tới 14/10 trên iPad, cố định 15/10–15/11; hoặc K1 giữ ẩn theo R1 (3.1) | Ẩn lại 15/10 nếu cận trên 80% của giá trị / lượt tải iPad (sau / trước) < 1 |
| P1 | Không có nhật ký cấu hình; bộ dò bản 3 chỉ bắt giá hoặc SKU mới, bỏ lọt đổi cơ cấu paywall và bản app (≈1,9 bản / 28 ngày) | Mốc cấu hình dựng lại từ báo cáo bán (T2); 4 lần đổi giá 23–26/09 chưa có dòng nhật ký (FB-080) | Nhật ký + bộ dò 4 phần, kéo ASC Sales tự động hằng ngày (#2, 3.8) | 0 thay đổi không nhật ký, 0 báo động chưa giải thích trong 19/10–15/11 |
| P2 | yearly_offer thay gói năm từ ≈07/09. Trên iPad, đăng ký mới / 1.000 lượt tải 33,3 → 40,3 so với nền 10/08–06/09 (Bảng 3) | Giả thuyết H-Y: giá năm đầu thấp kéo thêm người mua gói năm; gói tháng giảm bù tối đa ≈44% phần tăng (p 0,14; T4). Giá trị theo LTV −3% đến +26% (nền 10/08), 7/9 kịch bản dương | Giữ; phép thử trực tiếp 27,99 so với 39,99 từ 16/11 (#3); ngưỡng đảo khi chưa thử (#4) | Giá trị LTV / 1.000 lượt tải iPad ≥ 16,5 triệu VND (4 tuần) |
| P3 | 0 lượt dùng thử cấp cho user mới 06/04–24/09 (T1, FB-001) | Chưa có bằng chứng hiệu quả; tần suất ở đối thủ ủng hộ gói tuần + dùng thử, không ủng hộ gói năm + dùng thử (T3, Bảng 5) | Sau phép thử hai yếu tố; (a') gói tuần + 3 ngày dùng thử trước (a) gói năm + dùng thử (3.4) | Hàng rào hoàn tiền 14 ngày sau lần thu đầu |

### GB, CA, AU, DE, FR iOS (GB + CA + AU ≈11,8% IAP 06–08 theo báo cáo store, FB-200)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | FR: năm đầu yearly_offer 41,99 EUR so với gói năm thường 34,99 (+20%), nhưng số 41,99 là bản ghi AppTweak 30/07, trước đợt hạ tháng 08; 0 người mua offer ở FR | Năm đầu neo 70% giá gói năm cũ (T1 ở 5 nước, FB-055); GB, CA, AU đã đặt lại ≈51–53% (23–26/09), DE bằng giá thường (không hại) | Đọc giá năm đầu FR hiện hành; nếu cao hơn giá thường thì hạ về ≤ giá thường, không đổi giá gói thường (#5) | Năm đầu ≤ giá gói năm thường ở FR |

### VN iOS + Android (2,10% Re)

| Priority | Vấn đề | Root cause (tầng bằng chứng) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P3 | Giá khách trả đổi không nhật ký: gói tháng 59.000 → 79.000 (23/05) → 130.000 (28/08) → 55.000 (≈24–25/09); từ 07/09 cả 7/7 lượt mua gói năm là yearly_offer 209.000 (FB-052, FB-054) | Mọi cửa sổ giá VN có n ≤ 31, tháng 03 bị đỉnh lưu lượng che (T2, FB-058 đến FB-060) | Giữ giá VN; VN ngoài mọi phép thử (#6) | IAP / New User Tổng VN ≥ 2.612 khi New User Tổng 518–961/tháng |

Android (10,74% Re): giữ giá Play; công tắc gói tuần áp cả Android (FB-077), không đọc riêng vì mẫu nhỏ. Gắn sự kiện thanh toán Android là R1 #4.

### Hành động hợp nhất (khung 90 ngày 28/09–26/12/2026; xếp theo tiền liên quan)

| # | Priority | Market × Platform | Action | Metric + Target (bác bỏ khi) | Tác động kỳ vọng 90 ngày (tầng) | Owner | Hạn |
|---|:---:|---|---|---|---|---|---|
| 1 | P1 | Mọi nước (công tắc toàn cầu); đọc trên US iOS | Leader chọn K2 (R3 nghiêng, độ tin thấp) hoặc K1. K2: bật gói tuần trong 01–04/10, đọc từ ngày bật tới 14/10, cố định cấu hình 15/10–15/11 | Ẩn lại 15/10 khi cận trên 80% của tỉ số giá trị / 1.000 lượt tải iPad (sau / trước) < 1, lượt tải iPad lệch ≤ ±20% | K2: 0 đến +1,1 triệu/ngày, cận xấu −0,4 (T4). K1: 0 thay đổi, bỏ lỡ 15–52 triệu cho 01/10–15/11 nếu H-W đúng (T4) | Product Owner - DucND (bật/ẩn); Product Marketing Manager - TamKTM (đọc); duyệt Leader MKT - LuongTD | 01/10–15/10 |
| 2 | P1 | 7 nước iOS | Nhật ký cấu hình + bộ dò 4 phần (3.8): giá/SKU mới; tỉ trọng SKU trong đơn mới US; mọi bản app 19/10–15/11 có dòng nhật ký, bản chạm paywall lùi qua 15/11; kéo ASC Sales tự động hằng ngày. Xác nhận 4 lần đổi 23–26/09 có chủ đích hay không | 0 thay đổi không nhật ký và 0 báo động chưa giải thích trong 19/10–15/11; có → R1 xử lý cửa sổ Comp theo luật của R1 | 0 trực tiếp. Không có bộ dò, xác suất 28 ngày không thay đổi nào chỉ ≈36–39% (S19, T4) | DucND (nhật ký, xác nhận trước 10/10); TamKTM (bộ dò); Project Manager - SanDK (lịch bản app) | từ 01/10 |
| 3 | P2 | US iOS; yếu tố gói tuần mở ra toàn iOS trừ VN | Phép thử hai yếu tố theo user (3.3): gói tuần hiện / ẩn × gói năm 27,99 năm đầu / 39,99. Mốc khả thi 31/10 và 15/11 | Luật khai trước ở 3.3 (cận dưới 80% > 0 thì triển khai) | 0 trong 90 ngày; quyết H-W và H-Y ≈08/02/2027 | DucND (khả thi); TamKTM (đọc); duyệt LuongTD | 31/10; bắt đầu từ 16/11 |
| 4 | P2 | US iOS | Ngưỡng đảo yearly_offer khi #3 chưa chạy (3.2) | 4 tuần < 16,5 triệu VND / 1.000 lượt tải iPad, lượt tải iPad 87–130/ngày → quay về 39,99, ghi nhật ký | 0 nếu không kích hoạt (T4) | TamKTM (đọc); DucND (đổi) | từ 16/11 |
| 5 | P3 | FR iOS | Đọc giá năm đầu yearly_offer FR hiện hành; nếu cao hơn gói năm thường thì hạ về ≤ giá thường; không nâng giá gói thường | Năm đầu ≤ giá thường ở FR | Chưa ước được: 0 người mua offer ở FR (S9) | Product Marketing - TrangTTQ (đọc); DucND (sửa) | trước 19/10 |
| 6 | P3 | VN iOS + Android | VN-1: giữ giá, VN ngoài mọi phép thử (3.7) | Hai tháng liền IAP / New User Tổng < 2.612 khi New User Tổng 518–961 → mở lại VN-2, VN-4 | 0 | TamKTM | 10–12/2026 |

Không cộng các dòng. So với bản 3, đã bỏ: giữ nguyên cấu hình US tới 26/12 (thay bằng #1, #3 và luật 3.3); luật năm đầu ≤ 70% cho 5 nước (thu về FR, #5); A/B dùng thử xếp đầu (xuống sau #3). Việc DucND gánh được chia: đọc và bộ dò cho TamKTM, lịch bản app cho SanDK, đọc giá FR cho TrangTTQ.

## 2. Bảng số

### Bảng 1 — Đơn mới / lượt tải đầu theo đoạn cấu hình (báo cáo Sales Apple, T1)

| Đoạn | Gói tuần | Lượt tải đầu US/ngày | Tỉ trọng iPad | Đơn mới US/ngày | Đơn mới / lượt tải US | US, chỉ iPad | Ngoài US trừ VN | Thay đổi trùng thời điểm |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 06/04–11/05 | bật (4,99) | 109,1 | 88,5% | 4,39 | 4,02% | 4,37% | 0,97% | — |
| 12/05–21/06 | ẩn | 183,1 | 84,0% | 3,02 | 1,65% | 1,90% | 0,65% | gói tháng +30% (US), bản 2.0.4, lượt tải +68% |
| 22/06–23/07 | bật (6,99) | 183,3 | 87,4% | 4,59 | 2,51% | 2,69% | 0,87% | bản 2.1.0 (17/06), giá tuần 4,99 → 6,99 |
| 24/07–30/07 | ẩn | 171,0 | 84,2% | 2,14 | 1,25% | 1,49% | 1,06% | bản 2.1.3 ngày 30/07 |
| 31/07–16/08 | ẩn | 130,1 | 89,8% | 3,35 | 2,58% | 2,82% | 1,52% | yearly_offer có đơn từ 31/07 (US 01/08); ngoài US hạ gói năm 04–09/08; lượt tải −24% |
| 17/08–06/09 | ẩn | 123,9 | 87,9% | 4,10 | 3,31% | 3,54% | 1,57% | yearly_offer lên dần; lượt tải thấp nhất kỳ |
| 07/09–24/09 | ẩn | 153,4 | 66,5% | 4,67 | 3,04% | 4,03% | 1,76% | yearly_offer thay gói năm; Meta 8/9, TikTok 16/9 mang lượt tải iPhone |

Cùng định nghĩa cho mọi ô (Units > 0, chưa trừ hoàn tiền; bản 3 dùng số ròng ở cột US nên 12/05–21/06 ghi 1,61%). Tỉ lệ trên lượt tải đi ngược lượng lượt tải (3.5), nên mọi so sánh đoạn dài ở bảng này chỉ để mô tả; kết luận về gói tuần dựa trên Bảng 2.

### Bảng 2 — Cửa sổ sạch quanh mỗi lần đổi gói tuần: tối đa 7 ngày, trong cùng một bản app (một luật cho cả ba; T1 đếm, đọc nguyên nhân T4)

| Lần đổi | Trước → sau (bản app) | Lượt tải đầu US/ngày | Tỉ trọng User Ads (BM) | Đơn mới US (trong đó gói tuần) | Đơn mới / lượt tải (p Fisher) | iPad (p) | Ngoài US trừ VN (p) | Thay đổi khác | Đọc được? |
|---|---|---:|---:|---|---|---|---|---|---|
| 12/05 ẩn | 05–11/05 → 12–15/05 (2.0.3) | 130,6 → 127,0 | 42% → 44% | 35 (13) → 12 (0) | 3,83% → 2,36% (0,16) | 4,24% → 2,59% (0,16) | 0,72% → 0,30% (n 9 / 3) | gói tháng US 9,99 → 12,99 (file 12/05, bán từ 13/05) | Không: trùng tăng giá gói tháng |
| 22/06 bật | 17–21/06 → 22–26/06 (2.1.0) | 218,0 → 215,6 | 47% → 42% | 21 (0) → 22 (7) | 1,93% → 2,04% (0,88) | 2,15% → 2,12% (1,00) | 0,41% → 0,83% (0,16) | giá tuần 6,99 là một phần của thay đổi | Có |
| 24/07 ẩn | 17–23/07 → 24–29/07 (2.1.2) | 178,0 → 173,2 | 38% → 35% | 36 (14) → 14 (0) | 2,89% → 1,35% (0,014) | 3,20% → 1,61% (0,028) | 0,96% → 0,95% (1,00) | 3 đơn tuần lạc ngoài US | Có |

Hai lần đọc được trái nhau. Đơn gói tháng + năm / 1.000 lượt tải: 22/06 19,3 → 13,9 (p 0,40), tức 7 đơn gói tuần thay chỗ đơn gói khác; 24/07 17,7 → 13,5 (p 0,50), tức đơn gói tuần mất đi không được gói khác bù (S3). Ở cỡ mẫu này, cơ chế (cộng thêm hay thay chỗ) chưa phân biệt được. Cửa sổ 7 ngày không cắt theo bản app cho 22/06 là 1,69% → 2,56%, vì 15–16/06 còn bản 2.0.6 và 27/06 có 11 đơn: không dùng (Phụ lục C3).

### Bảng 3 — US iPad: đăng ký mới theo gói / 1.000 lượt tải đầu iPad, tiền lần thu đầu và giá trị theo LTV (T1 đếm; giá trị T4)

| Cửa sổ | Lượt tải iPad/ngày | Gói tháng | Gói năm + offer | Tổng | Tiền lần thu đầu / lượt tải (USD) | Giá trị LTV (triệu VND / 1.000 lượt tải): thấp / cao / offer thấp + năm cao |
|---|---:|---:|---:|---:|---:|---|
| 24/07–06/09 | 117,3 | 13,8 | 15,0 | 28,8 | 0,497 | 16,3 / 22,2 / 20,2 |
| 10/08–06/09 | 108,3 | 16,8 | 16,5 | 33,3 | 0,543 | 18,2 / 24,8 / 21,7 |
| 17/08–06/09 | 108,9 | 17,5 | 17,9 | 35,4 | 0,577 | 19,3 / 26,4 / 22,8 |
| 07/09–24/09 | 101,9 | 11,4 | 28,9 | 40,3 | 0,675 | 20,3 / 31,2 / 21,0 |

So 07–24/09 với ba nền: tổng +40% / +21% / +14% (p 0,02 / 0,20 / 0,41); gói năm + offer tăng (p < 0,001 / 0,005 / 0,021); gói tháng giảm (p 0,48 / 0,14 / 0,12). Giá trị theo LTV FB-037: +4% đến +40%, −3% đến +26%, −8% đến +18%. Trên mọi thiết bị, tổng đi ngang so với nền 10/08 (30,8 → 30,4) vì lượt tải iPhone từ quảng cáo tăng; số iPad thay số gộp ở mọi kết luận H-Y.

### Bảng 4 — Giá khách trả khi đăng ký mới (ASC Sales 04/08–26/09, T1) và giá đối thủ (AppTweak, T3)

| Nước (tiền) | Gói tuần (niêm yết) | Gói tháng | Gói năm thường | yearly_offer năm đầu (người mua) | Năm đầu / gói năm | Đối thủ: trung vị giá thấp nhất mỗi app, tuần / tháng / năm (n) |
|---|---|---|---|---|---|---|
| US (USD) | 6,99 | 12,99 | 39,99 (đơn cuối 07/09) | 27,99 (102) | 0,70 | 3,99 (14) / 9,99 (14) / 46,99 (13) |
| GB (GBP) | 6,49 | 9,99 (từ 20/08) | 29,99 (từ 04/08; trước 54,99) | 38,49 (3; 13–17/09) → 15,99 (6; từ 23/09) | 1,28 → 0,53 | 2,99 (9) / 8,74 (10) / 42,99 (9) |
| CA (CAD) | 9,99 | 17,99 | 55,99 (từ 04/08; trước 59,99) | 41,99 (6) → 28,99 (1; 26/09) | 0,75 → 0,52 | chỉ Color Pop: 2,79 / 12,99 / 49,99 |
| AU (AUD) | 9,99 | 18,99 | 56,99 (từ 08/08; trước 99,99) | 69,99 (AppTweak 21/09, 0 người mua) → 28,99 (1; 26/09) | 1,23 → 0,51 | chỉ Color Pop: 5,99 / 14,49 / 57,99 |
| DE (EUR) | 5,99 | 10,99 | 34,99 (từ 09/08; trước 49,99) | 34,99 (1; 11/09) | 1,00 | 3,24 (6) / 7,99 (7) / 43,49 (6) |
| FR (EUR) | 6,99 | 10,99 | 34,99 (1 đơn 20/08) | 41,99 (AppTweak 30/07, trước đợt hạ tháng 08; 0 người mua) | chưa biết giá hiện hành | 3,24 (6) / 7,99 (7) / 46,99 (5) |
| VN (VND) | 39.000 | 55.000 (≈24–25/09) | 390.000 (1 đơn 19/08; trước 299.000) | 209.000 (9), gia hạn cấu hình 165.000 | 0,54 | 95.500 (4) / 229.000 (3) / 929.000 (3) |

Cột AA là giá khách trả, cột đối thủ là giá niêm yết thấp nhất. Cùng chuẩn niêm yết cho AA ở US (AppTweak 25/09): tuần 6,99 / tháng 8,99 / năm 29,99 (S15), tức gói tháng niêm yết thấp nhất của AA dưới trung vị đối thủ, còn gói tháng khách mới thật sự thấy là 12,99. Lịch sử giá trên đĩa lệch giá khách trả ở 6/7 nước (FB-050, FB-051).

### Bảng 5 — Dùng thử ở đối thủ (AppTweak, bản ghi từ 01/09/2026; T3; tối đa 10 IAP mỗi app)

| Nước | App (chạm trần 10 IAP) | Gói tuần có dùng thử / app có gói tuần | Gói năm có dùng thử / app có gói năm (cận trên) | IAP xếp đầu có dùng thử (tuần · tháng · năm) |
|---|---:|---|---|---|
| US | 16 (8) | 13/14 | 6/13 (≤ 10/15) | 13/14 (11 · 1 · 1) |
| GB | 11 (6) | 8/9 | 3/9 (≤ 6/10) | 7/8 (6 · 0 · 1) |
| DE / FR | 8 (5) | 6/6 | 3/6 và 2/5 (≤ 5/7) | 6/6 (5 · 0 · 1) |
| VN | 4 (3) | 4/4 | 1/3 (≤ 3/4) | 4/4 (3 · 0 · 1) |

Tần suất niêm yết, không phải hiệu quả. IAP xếp đầu là gói năm dùng thử chỉ có ở Lake, app có tỉ lệ review "dùng thử + bị trừ tiền" cao nhất (9/558 so với 21/6.129 ở app khác, p ≈ 0,0005; FB-134). Lịch sử AppTweak US quá nông để thấy cấu hình đối thủ đã thử rồi bỏ (FB-065).

## 3. Detail

### 3.1 Gói tuần — giả thuyết H-W

- **Đã biết (T1/T2):** cả 3 lần đổi áp toàn cầu, cả iOS lẫn Android; lần hiện lại 22/06 lệch vài ngày theo nước; sau 24/07 US 0 đơn tuần mới tới 26/09 (FB-077). Công tắc phía máy chủ là suy luận (T4); nhắm theo nước hay theo user chưa biết (U-10).
- **Luật cửa sổ sạch (áp như nhau cho 12/05, 22/06, 24/07):** tối đa 7 ngày liền trước/sau, cắt để cả hai phía cùng một bản app (lượt tải mới luôn nhận bản đang bán); đọc được khi lượt tải đầu US/ngày lệch ≤ ±20% và không có đổi giá hay gói khác; báo kèm iPad, số đơn tuyệt đối, ngoài US. Kết quả ở Bảng 2: 12/05 không đọc được; 24/07 giảm một nửa; 22/06 không đổi. Cửa sổ 45 ngày 24/07–06/09 của bản 3 (2,63% gộp) trộn yearly_offer từ 01/08, lượt tải −24% và đợt tăng từ 17/08: rút khỏi mọi căn cứ.
- **Chuỗi bằng chứng:** tín hiệu = đơn gói tuần xuất hiện/biến mất (T1) → cơ chế = chưa phân biệt được lối vào cộng thêm với thay chỗ (T4) → kết quả = một lần giảm một nửa, một lần không đổi → phép đo quyết định = #3 (theo user); K2 chỉ là lần đọc thứ tư, trên cấu hình hiện tại. Giới hạn: 12–36 đơn mỗi cửa sổ; cả hai lần ở cấu hình chưa có yearly_offer, mà yearly_offer cũng là một lối vào giá thấp.
- **Ngoài US trừ VN:** 22/06 0,41% → 0,83% (p 0,16), 24/07 đi ngang (0,96% → 0,95%). Cửa sổ sạch không cho thấy "ngoài US lợi khi ẩn"; mức tăng sau đó trùng đợt hạ gói năm 04–09/08 và yearly_offer (FB-012). Lý do "lợi ròng Other iOS −15 đến +17 triệu" của bản 3 không còn đứng.
- **Giá trị (T1, cùng độ dài quan sát):** tiền nhận về trong 63 ngày đầu mỗi người mua mới US: gói tuần 6,99 18,18 USD [13,94–22,78] (n = 44), gói tháng 12,99 15,99 [14,38–17,72] (n = 93); chênh +2,19 [−2,33; +7,08], hai lứa khác thời kỳ (S10). Gói tuần lấy khách từ gói tháng thì không thấy mất tiền (khoảng chứa 0); rủi ro chính là khi lấy từ yearly_offer (LTV 0,51–0,87 triệu so với 0,57–0,66, FB-037).
- **H-W viết lại:** "Trong cấu hình có yearly_offer, hiện gói tuần 6,99 làm tăng giá trị LTV / lượt tải iPad US." Chưa kiểm được trên nền hiện tại.

| Phương án | Chi phí kỳ vọng (T4) | Phép thử trượt được trên nền hiện tại? | Xung đột lịch | Kết luận |
|---|---|---|---|---|
| K1. Giữ ẩn tới 15/11 (lịch R1) | 0 nếu H-W sai; 0,3–1,1 triệu/ngày nếu đúng (+0,57 đến +1,72 đơn/ngày × LTV gói tuần 0,57–0,66 triệu; S7, FB-013), tức 15–52 triệu cho 01/10–15/11 | Không tới 15/11 | Không | Chấp nhận được nếu Leader giữ nguyên R1 |
| K2. Bật lại 01–04/10, đọc tới 14/10, cố định 15/10–15/11 | Cận tốt như K1; cận xấu ≈ −0,4 triệu/ngày nếu mọi đơn tuần (1,26–1,38/ngày khi bật, FB-016) lấy từ yearly_offer ở LTV cao nhất; khi đó tiền thu trước của gói năm thành thu dần | Có (luật dưới); bắt được ≈64% nếu giảm 30% | Cửa sổ Comp đọc trên cấu hình có gói tuần, vẫn một cấu hình; cần Leader đồng ý đổi điểm "gói tuần giữ ẩn" của R1 | ★ nghiêng, độ tin thấp: phần mất tối đa nhỏ hơn phần có thể mất khi giữ ẩn; không phải vì H-W đã rõ |
| K3. Theo user, yếu tố 1 của #3 | Nửa chi phí K1 trong thời gian thử | Có; MDE ≈34% (US, 8 tuần) | Cần U-10, từ 16/11 | Phép thử quyết định |
| K4. Xen kẽ 2 tuần bật – 2 tuần ẩn, 8 tuần (R1 SW1) | Nửa chi phí K1 | MDE ≈42% nền | Công tắc toàn cầu; trùm Black Friday nếu chạy từ 16/11 | Dự phòng từ 04/01/2027 nếu K3 không làm được |

**Luật đọc K2 (khai trước):** cửa sổ sau = ngày bật → 14/10; cửa sổ nền = cùng số ngày liền trước. Chỉ số: giá trị LTV cận thấp / 1.000 lượt tải iPad US (thước đo của Bảng 3) và đơn mới iPad / ngày. Chỉ đọc khi lượt tải iPad/ngày lệch ≤ ±20%. Ẩn lại ngày 15/10 khi cận trên của khoảng 80% hai phía (như #3) cho tỉ số sau / trước < 1: ẩn nhầm ≈10% khi không có tác động (chi phí thấp: quay về hiện trạng), bắt được ≈64% nếu giảm 30% và ≈82% nếu giảm 40% (tính trên tỉ lệ đơn mới; giá trị có phương sai lớn hơn nên đây là cận trên). Ngược lại giữ bật, cấu hình cố định 15/10–15/11; ghi "H-W được ủng hộ" chỉ khi cận dưới 80% > 1. Nếu bản 2.1.6 (R7 #1) lên trong cửa sổ đọc, cắt cửa sổ ở ngày trước khi 2.1.6 lên để hai phía cùng bản 2.1.5 (luật Bảng 2); còn dưới 5 ngày thì không đọc và giữ bật. Nếu Leader chọn K1: chi phí trên được chấp nhận để giữ nguyên R1, xét lại ngày 15/11 cùng #3.

### 3.2 yearly_offer ở US — giả thuyết H-Y, đọc trên iPad

- **Đã biết (T1):** đơn gói năm thường 39,99 cuối cùng ngày 07/09; yearly_offer chiếm 14/18 đơn gói năm tuần 31/08–06/09 (FB-024). Bảng 3: lượt tải iPad ổn định (108 → 102/ngày).
- **Kết quả:** tổng đăng ký mới / lượt tải iPad tăng ở cả ba nền; gói năm + offer tăng có ý nghĩa, gói tháng giảm không có ý nghĩa. So với nền 10/08: gói tháng −5,4, gói năm + offer +12,4 / 1.000, nên "khách dịch từ gói tháng" giải thích tối đa ≈44% (T4, p gói tháng 0,14).
- **Thước đo:** tiền lần thu đầu / lượt tải (+17% đến +36%) lệch sẵn về gói năm vì lần thu đầu của gói năm bằng 12 tháng; chỉ dùng làm chỉ số phụ. Chỉ số chính là giá trị theo LTV từng gói (FB-037, cận thấp và cao), khai rõ giả định gia hạn năm 2.
- **Độ nhạy gia hạn năm 2 (U-17, S6):** yearly_offer thua cấu hình trước chỉ khi tỉ lệ gia hạn năm 2 ở 39,99 dưới ≈4% (nền 10/08) đến ≈11% (nền 17/08), trong trường hợp gói năm thường gia hạn 40%. Nếu gói năm thường gia hạn 0–20%, offer thua chỉ khi gia hạn dưới 3%. Lứa đầu tới hạn 08/2027 (20 người US mua 08/2026, FB-022).
- **Kết luận:** giữ yearly_offer, độ tin thấp–vừa; rủi ro còn lại là gia hạn năm 2, không phải chuyển đổi.

| Phương án | Ưu | Nhược | Kết luận |
|---|---|---|---|
| Y1. Giữ, kèm ngưỡng đảo (#4) | Số iPad nghiêng dương | Không quyết được H-Y | ★ tới khi Y2 chạy |
| Y2. Thử trực tiếp 27,99 năm đầu so với 39,99 không ưu đãi (yếu tố 2 của #3) | Trả lời thẳng H-Y; hai SKU có sẵn, tách nhánh trên store | Cần U-10; kết quả ≈08/02/2027 | ★ từ 16/11 |
| Y3. Quay về 39,99 ngay | Không dạy khách chờ ưu đãi | Bỏ phần tăng gói năm + offer (p ≤ 0,021) | Loại |
| Y4. Thêm mức 46,99 (trung vị đối thủ US; 27,99 thấp hơn giá năm thấp nhất của 11/13 đối thủ) | Kiểm dư địa giá | Chia mỏng lưu lượng; cần SKU mới | Chỉ sau Y2, nếu 39,99 không thua 27,99 |

**Ngưỡng đảo (#4, khi #3 chưa chạy, từ 16/11):** giá trị LTV cận thấp / 1.000 lượt tải iPad US trong 4 tuần < 16,5 triệu VND (nền 10/08–06/09 là 18,2 trừ một độ lệch chuẩn 4 tuần; hệ số biến thiên tuần 0,163, S18), khi lượt tải iPad 87–130/ngày → quay về 39,99, ghi nhật ký. Kích hoạt nhầm ≈1% nếu giá trị thật ở mức 20,3 hiện nay; ≈54% nếu giá trị thật thấp hơn nền 10%.

### 3.3 Sau 15/11 — phép thử hai yếu tố và luật cho 16/11–26/12

- **Thiết kế:** gán ngẫu nhiên theo user tại paywall đầu tiên, phân tầng US / ngoài US. Yếu tố 1: gói tuần 6,99 hiện / ẩn (toàn iOS trừ VN). Yếu tố 2 (chỉ US): gói năm là yearly_offer (27,99 năm đầu) hoặc artasy_sub_yearly (39,99). Gói tháng 12,99 ở mọi nhánh. Mọi SKU đã có, không sửa giá, không cần bật dùng thử. R1 #5 chọn giữa dùng thử và lùi paywall sau 15/11; R3 đề xuất chạy #3 trước vì không phụ thuộc việc bật dùng thử (chưa từng cấp cho user mới), Leader chốt thứ tự.
- **Chỉ số chính:** giá trị LTV dự phóng / user mới trong 35 ngày (mỗi lượt mua × LTV cận thấp theo SKU, FB-037; gia hạn năm 2 giả định 20% cho cả hai gói năm). "27,99 thắng" chỉ ghi khi thắng cả ở giả định offer gia hạn 0%. Chỉ số phụ: tiền nhận về 35 ngày, số đơn mới tuyệt đối mỗi nhánh.
- **Tử số:** SKU gói tuần và hai SKU gói năm tách nhánh trên báo cáo Sales Apple; gói tháng dùng chung (29% đăng ký mới US 07–24/09) nên phải gán nhánh vào giao dịch (appAccountToken).
- **MDE (S8):** mỗi yếu tố dùng toàn bộ lưu lượng: US ≈34% (8 tuần), ≈28% (12 tuần); yếu tố gói tuần trên toàn iOS trừ VN ≈26% (8 tuần). Nhóm con ngoài US ≈39% (8 tuần). Với hiệu ứng thật +20%, khả năng luật cận dưới 80% triển khai đúng ≈76% (US, 12 tuần).
- **Luật:** triển khai mức của một yếu tố khi cận dưới 80% > 0 (triển khai nhầm ≈10% khi không có tác động); bỏ khi cận trên 95% < +10%; còn lại giữ cấu hình trước thử. Nhóm con chỉ bị chặn khi cận trên 80% của nhóm đó < 0. Tương tác hai yếu tố chỉ báo mô tả. Không đổi giá SKU trong thử; đợt sale mùa lễ (nếu Leader chốt) chỉ áp cho SKU ngoài thử, hoặc lùi thử sang 04/01/2027.
- **Mốc khả thi cứng:** 31/10 DucND xác nhận paywall đặt được danh sách SKU theo user (U-10) và gán nhánh chạy trên bản thử; 15/11 gán nhánh ≥ 95% giao dịch thử. Chạy 12 tuần từ 16/11 → ≈08/02/2027.

| Phương án cho 16/11–26/12 | Chi phí kỳ vọng (T4) | Học được gì | Kết luận |
|---|---|---|---|
| L1. Hết giữ nguyên ngày 15/11 (như R1), chạy #3 từ 16/11 | Nửa lưu lượng ở mức kém hơn trong 12 tuần | H-W và H-Y | ★ nếu đạt mốc 31/10 |
| L2. Hết giữ nguyên, không phép thử (trượt mốc 31/10) | Như cấu hình 15/11; #4 chặn cận xấu của yearly_offer | Không | Dự phòng; K4 từ 04/01/2027 |
| L3. Giữ nguyên tới 26/12 (bản 3) | 13–47 triệu thêm cho 41 ngày nếu H-W đúng và đang K1; không phục vụ phép đo nào sau 15/11 | Không | Loại |
| L4. Dùng thử trước | Cần bật dùng thử (chưa từng cấp cho user mới) | Chỉ dùng thử | Sau #3 (3.4) |

**Luật cho 27/12:** nếu tới 15/12 chưa có phép thử nào chạy, không đổi cấu hình 16/12–03/01/2027: đây là lứa user mới lớn nhất năm (tuần kết thúc 28/12/2025: Số đơn 24 so với 9 tuần trước, New User Tổng 253 so với 122; BM US iOS, S17), mọi thay đổi trong đó không đọc được. Bắt đầu #3 hoặc K4 từ 04/01/2027.

### 3.4 Dùng thử — sau phép thử hai yếu tố

- **Hiện trạng (T1):** 0 lượt dùng thử cho user mới 06/04–24/09; 3 lượt trên trial_artasy_sub_monthly đều là thuê bao cũ; 142/142 lượt ưu đãi giới thiệu là trả trước (FB-001, FB-025). GA4 intro_eligible chưa từng 'true' (FB-002, T2).
- **Bằng chứng hiệu quả:** chưa có. Tần suất đối thủ (T3) ủng hộ gói tuần + dùng thử, không ủng hộ gói năm + dùng thử (Bảng 5). Các app có dùng thử cũng có nội dung miễn phí (Recolor 3 tranh mỗi ngày, Pigment, Infinity, Lake theo review; FB-190, FB-191), nên dữ liệu đối thủ không tách được dùng thử có thêm gì khi đã có Free Mode.
- **Thứ tự ứng viên (độ tin thấp):** (a') gói tuần 6,99 + dùng thử 3 ngày (trial_artasy_sub_weekly đang 4,99 ở US, phải đặt 6,99) trước (a) gói năm + dùng thử 3 ngày (artasy_sub_trial_yearly lệch giá gói năm ở 4 vùng, FB-043); (b) lùi paywall tới sau tranh đầu (R1 3.3) cần bản app. Xếp theo tần suất đối thủ và độ khả thi, không theo độ dễ đo. Điều kiện chung: ≥ 1 Free Trial trên báo cáo Apple và intro_eligible = 'true' trên thiết bị thử.
- **Hàng rào (đã chạy thử trên dữ liệu cũ, S11–S12):** bỏ Cancel, vì Apple ghi Cancel khi kỳ trả phí hết hạn (0/536 lượt Cancel ở tuổi ≤ 3 ngày; yearly_offer 141 lượt bắt đầu, 0 Cancel, 0 Refund). Dừng nhánh thử khi có ≥ 4 hoàn tiền trong 14 ngày sau lần thu đầu trên 50 lần thu đầu đầu tiên: nền gói năm thường 11/388 = 2,8%, dừng nhầm ≈5%, bắt được ≈75% nếu tỉ lệ thật 10%.
- **Chi phí không đảo ngược:** người bắt đầu dùng thử dùng mất lượt ưu đãi giới thiệu của nhóm thuê bao (17 SKU cùng nhóm), nên không còn nhận được năm đầu 27,99. Đếm số người này theo nhánh và ghi vào rủi ro; DucND kiểm màn intro_offer (≈8% người trả US iOS, FB-027) có dùng chung nhóm không, nếu có thì đặt SKU dùng thử ở nhóm riêng.

### 3.5 Đo lường cho mọi phép đọc D3 (T1)

- **Tỉ lệ đi theo lượng lượt tải:** 24 tuần US iPad 06/04–20/09: lượt tải 574–1.329/tuần, đơn mới 13–37/tuần; tương quan lượt tải với đơn mới −0,11, với tỉ lệ −0,77; độ co giãn log–log −0,17 (S7). Quy ước: mọi phép đọc trước/sau báo kèm lượt tải/ngày và số đơn tuyệt đối; lượt tải lệch quá ±20% giữa hai cửa sổ thì không đọc thay đổi tỉ lệ là tác động của giá. Trong phép thử ngẫu nhiên, điều này tự cân giữa các nhánh.
- **iPad:** 94,7% đăng ký mới US (FB-120); iPad chuyển đổi ≈3 lần iPhone ở cả 7 nước (FB-121). Quảng cáo mạng xã hội tháng 09 đưa tỉ trọng iPhone trong lượt tải đầu US từ 8,8–14,8%/tuần lên 30,3% (tuần 07/09) và 43,1% (tuần 14/09) (S20). Kết luận US theo iPad.
- **iPhone hụt ở đâu (GA4, user mới US iOS 23/08–17/09, 7 ngày; T2; S14):** tới paywall 91,3% so với 96,7% iPad; bấm nâng cấp / người xem 11,3% so với 12,7% (p 0,39); trả / người bấm 20% so với 33% (p 0,048; iPhone chỉ 12 người trả); vào Free Mode trong 24 giờ 66,9% so với 77,7%. Ý định mua như nhau, khoảng cách nằm ở bước hoàn tất và mức dùng, nên không có căn cứ cho mức giá riêng iPhone. Chuyển cho R1 (chủ quyết định chi UA): giá trị một lượt tải iPhone ≈ 1/3 iPad (FB-121); nhắm iPad là giả thuyết U-26.

### 3.6 yearly_offer ngoài US

- **T1:** ở mọi nước đối chiếu được, năm đầu bằng 70% giá gói năm trước đợt hạ tháng 08 (US, GB, CA, DE, VN; FB-055). Đã đặt lại, không nhật ký: GB 15,99 từ 23/09; CA, AU 28,99 ngày 26/09 (≈51–53% gói năm hiện hành). DE 34,99 bằng giá thường: không giảm giá nhưng không hại. FR: 41,99 chỉ là bản ghi AppTweak 30/07, trước khi gói năm FR về 34,99; giá năm đầu hiện hành chưa có trên đĩa.
- **Bỏ luật ≤ 70% cho 5 nước của bản 3:** "thiết kế gốc 70%" chỉ suy từ US, mỗi nước n < 30, và GB/CA/AU đã ở ≈0,52. Nguyên tắc còn giữ: ưu đãi không đắt hơn giá thường. #5 chỉ còn FR; không đạt chỉ tiêu bằng cách nâng giá gói thường; mọi lần đổi có dòng nhật ký #2.
- VN: giá gia hạn cấu hình 165.000 thấp hơn gói năm 58%, tiền liên quan ≤ 0,6 triệu/năm từ 08/2027 với 9 người mua hiện có (9 × 225.000 × 0,7 × 40% gia hạn; T4): ghi nhận, không ưu tiên.

### 3.7 VN

- **Giá khách trả (T1):** gói tháng 59.000 (7 đơn) → 79.000 (10 đơn) → 130.000 (2 đơn) → 55.000 (≈24–25/09); gói năm 299.000 (22 đơn) → 390.000 (1 đơn 19/08); từ 21/08 mọi đơn gói năm VN ở 209.000 (FB-054). Kết luận "gói năm VN nhạy giá" đã bỏ từ bản 3 (đỉnh lưu lượng tháng 03, FB-058 đến FB-060).
- **VN-1 sửa ngưỡng:** nền 04–07 (bỏ tháng 03 như đã bỏ ở kết luận giá): IAP / New User Tổng 3.480 ± 868, ngưỡng 2.612; thêm điều kiện New User Tổng trong 518–961/tháng (±30% quanh 740) để ngưỡng không bật vì lưu lượng (S16). Tháng 08: 2.769 (New User Tổng 531); 01–19/09: 3.863. IAP còn gồm gia hạn của user cũ (BM không tách). VN-2 (gói tháng 79.000), VN-4 (88–115% giá US) mở lại khi VN-1 bật; VN-3 (bỏ gói tháng) loại. Nếu chọn K2, gói tuần 39.000 hiện lại ở VN theo công tắc toàn cầu; VN-1 theo dõi luôn phần này.

### 3.8 Lịch thay đổi và bộ dò (#2)

Lịch thay đổi chạm D3 (07/01 đến 26/09) ở Phụ lục C2. Bộ dò khai trước, chạy hằng ngày từ 01/10:
1. Giá khách trả mới hoặc SKU mới trong đơn mới ở 7 nước (ASC Sales).
2. Tỉ trọng SKU trong đơn mới US theo 7 ngày trượt: yearly_offer ngoài 52–85% (dải 95% quanh 69% của 07–24/09, S9), hoặc SKU nào từ ≥ 2 đơn/tuần về 0 hay từ 0 lên ≥ 2. Nếu K2, dải tính lại trên 7 ngày 08–14/10. Lần yearly_offer thay gói năm ≈04–07/09 sẽ bật cờ này (gói năm 4 → 2 → 0 đơn/tuần), điều bộ dò bản 3 bỏ lọt.
3. Bản app: 12 bản trong 23/03–03/09, ≈1,9 bản / 28 ngày, xác suất 28 ngày không có bản nào ≈15% (S13). Mọi bản phát hành 19/10–15/11 có dòng nhật ký trước ngày nộp; bản chạm paywall lùi qua 15/11.
4. Kéo ASC Sales tự động hằng ngày (hiện kéo tay); ngày dữ liệu cuối cũ hơn 3 ngày là báo động.

| Priority | Action | Metric (mẫu số) | Baseline (cửa sổ) | Kỳ vọng | Bác bỏ khi | Owner / Timeline |
|:---:|---|---|---|---|---|---|
| P1 | #1 K2 (nếu Leader chọn) | Giá trị LTV cận thấp / 1.000 lượt tải iPad US; đơn mới iPad/ngày | Cùng số ngày liền trước ngày bật | Không giảm | Cận trên 80% của tỉ số < 1 → ẩn lại 15/10 | DucND + TamKTM / 01–15/10 |
| P1 | #2 nhật ký + bộ dò | Thay đổi không nhật ký; báo động chưa giải thích | 5 lần chạm US trong 136 ngày (FB-080) | 0 trong 19/10–15/11 | ≥ 1 → R1 xử lý cửa sổ Comp | DucND, TamKTM, SanDK / từ 01/10 |
| P2 | #3 mốc khả thi | Danh sách SKU theo user; gán nhánh trên giao dịch thử | Chưa có (U-10) | Xác nhận 31/10; ≥ 95% ngày 15/11 | Trượt 31/10 → L2, K4 từ 04/01/2027 | DucND / 31/10, 15/11 |
| P2 | #4 ngưỡng đảo | Giá trị LTV cận thấp / 1.000 lượt tải iPad, 4 tuần | 10/08–06/09: 18,2 triệu | ≥ 16,5 | < 16,5 khi lượt tải iPad 87–130/ngày → 39,99 | TamKTM / từ 16/11 |
| P3 | #5 FR | Năm đầu / gói năm thường FR | Chưa có giá hiện hành | ≤ 1 | > 1 sau 19/10 → sửa | TrangTTQ + DucND / trước 19/10 |
| P3 | #6 VN-1 | IAP / New User Tổng VN theo tháng (BM) | 04–07: 3.480 ± 868 | ≥ 2.612 | Hai tháng liền < 2.612 khi New User Tổng 518–961 | TamKTM / 10–12/2026 |

## 4. Note

### Phương pháp
- Đơn mới = Units > 0 có Subscription = New trên báo cáo Sales Apple, tới 24/09; phần 25–26/09 chỉ dùng cho giá khách trả. Tiền 63 ngày theo người mua lấy từ báo cáo Subscriber (có Subscriber ID).
- Cửa sổ sạch: tối đa 7 ngày liền trước/sau ngày đổi, cắt theo ngày phát hành trong Version History, cổng lượt tải ±20%, Fisher hai phía. Giá trị theo LTV = số đăng ký mới × LTV FB-037 (T4). MDE: hai tỉ lệ, α 0,05 hai phía, power 0,8, chia 50/50; luật triển khai và luật K2 dùng khoảng 80% hai phía.
- Đối thủ: AppTweak `last_seen_at` từ 01/09/2026, bỏ AA và SKU "Legacy". GA4: một truy vấn chạy thử trước (2,76 GiB).

### Caveats
- Không có nhật ký cấu hình: mọi mốc ẩn/hiện, hạ giá, đổi ưu đãi là quan sát (T2). Báo cáo Sales Apple chỉ có từ 05/04/2026.
- R1 §0 và dòng P3 US iOS của R1 vẫn dùng phép so 45 ngày (2,51% → 2,58%); bản này thay bằng cửa sổ sạch. R1 cập nhật ở bản sau của R1; R3 không sửa R1.
- Cờ dùng thử của đối thủ chưa đối chiếu với paywall thật; luật một ưu đãi giới thiệu mỗi nhóm là tài liệu ngoài (T3). Chưa xét thanh toán ngoài App Store (không có dữ liệu giao dịch ngoài store trên đĩa).

### Tự kiểm 7 nguyên tắc chống suy luận ngược

| Nguyên tắc | Tự chấm | Căn cứ |
|---|---|---|
| Sequence | Đạt có điều kiện | Một luật cửa sổ sạch (cùng bản app) áp cho cả ba lần đổi, kể cả khi kết quả làm yếu lập luận của chính bản này (22/06); câu chốt bản 3 dựng trên cửa sổ gộp đã rút; mọi ngưỡng (K2, #4, VN-1, hàng rào dùng thử) khai trước khi có số 10–12/2026 |
| Evidence chain | Đạt có điều kiện | H-W: tín hiệu → cơ chế chưa phân biệt → kết quả trái nhau → phép đo #3 (3.1); H-Y đọc trên iPad theo LTV; dùng thử ghi "chưa có bằng chứng hiệu quả" |
| Falsifiability | Đạt | K2 ẩn lại 15/10; #4 quay về 39,99; #3 luật cận 80%; VN-1 có cổng lưu lượng; hàng rào hoàn tiền đã chạy thử trên dữ liệu cũ |
| Mechanism | Đạt có điều kiện | Cơ chế gói tuần và yearly_offer ghi T4; dùng thử không còn dựa vào "đối thủ làm vậy" |
| No labels | Đạt | Không câu "[thị trường] là [nhãn] nên [hành động]" |
| Alternatives | Đạt | Gói tuần K1–K4; yearly_offer Y1–Y4; 16/11–26/12 L1–L4; dùng thử (a'), (a), (b); VN-1 đến VN-4 |
| Non-obvious | Đạt có điều kiện | Phép thử hai yếu tố trên SKU có sẵn trả lời H-W và H-Y cùng lúc, không cần bật dùng thử; Y4 từ giá năm thấp hơn 11/13 đối thủ; tiền 63 ngày gói tuần không thấp hơn gói tháng (khoảng chứa 0) nên rủi ro gói tuần chủ yếu ở phía yearly_offer; iPhone hụt ở bước hoàn tất chứ không ở ý định mua, nên không đề xuất giá riêng iPhone |

### Phản hồi phản biện
Vòng 29/09 (9 Critical, 3 Major, 5 Minor): chấp nhận 14, chấp nhận một phần 3, không bác điểm nào; số của phản biện khác số tính lại thì ghi cả hai (Phụ lục D). Sổ bằng chứng: Phụ lục A. Lệnh tính lại: Phụ lục B. Bảng hỗ trợ: Phụ lục C.

## Phụ lục A — Sổ bằng chứng

Ký hiệu: ASCS = products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-04..09.csv · ASCE = …/ASC Sales/subscription_event/*.csv · ASCR = …/ASC Sales/subscriber/*.csv · BMUS / BMVN = products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_{US_iOS,VN_*}_Q*_2026.csv · ATA / ATB = Raw Data/Market Metrics/art/{2025,2026}/AppTweak/at_iaps_*.csv · FB = fact base R1–R7 ngày 28/09/2026.

| id | Claim | Value | File + filter | Tier |
|---|---|---|---|---|
| S1 | Bảng 1 theo đoạn | US 1F/ngày 109,1 / 183,1 / 183,3 / 171,0 / 130,1 / 123,9 / 153,4; đơn mới 158 / 124 / 147 / 15 / 57 / 86 / 84; iPad 152/3.476, 120/6.309, 138/5.128, 15/1.008, 56/1.985, 81/2.287, 74/1.835; ngoài US trừ VN 61/6.311 … 66/3.744 | ASCS, Country Code US; 1F Units; IAY Subscription = New, Units > 0; Device iPad | T1 |
| S2 | Cửa sổ sạch cùng bản app | Bảng 2; tỉ trọng User Ads = Σ User Ads / Σ User tổng; bản app theo release_date (2.0.3 từ 23/04, 2.0.4 15/05 22:56Z; 2.1.0 17/06, 2.1.1 26/06 16:38Z; 2.1.2 15/07 23:07Z, 2.1.3 30/07 04:45Z) | ASCS + BMUS + Version History | T1 / T4 |
| S2b | Cửa sổ không cắt theo bản app | 7 ngày: 12/05 3,83% → 1,75%; 22/06 1,69% → 2,56% (p 0,10); 24/07 2,89% → 1,25% (p 0,005); 14 ngày ở Phụ lục C3 | ASCS | T1 |
| S3 | Đơn gói tháng + năm / 1.000 lượt tải | cùng bản app: 12/05 24,1 → 23,6; 22/06 21/1.090 → 15/1.078 (p 0,40); 24/07 22/1.246 → 14/1.039 (p 0,50); 22/06–23/07 17,6 → 24–30/07 12,5 | ASCS, US, họ SKU | T1 |
| S4 | iPad theo gói | Bảng 3 (đơn: 73/49/30 → 21/1/52 …; tiền lần thu đầu = Σ Units × Developer Proceeds / 1F iPad) | ASCS, US, Device iPad | T1 |
| S5 | Giá trị theo LTV | Bảng 3, ba kịch bản: thấp (tháng 0,48, năm 0,73, offer 0,51), cao (0,52 / 1,09 / 0,87), offer thấp + năm cao (0,52 / 1,09 / 0,51) | S4 × FB-037 | T4 |
| S6 | Hoà vốn gia hạn năm 2 của offer | nền 24/07: −20% đến −4%; 10/08: −12% đến +4%; 17/08: −7% đến +11% (gói năm thường 0–40%, gói tháng 0,48–0,52) | S4; LTV = năm đầu + r × 0,89 triệu | T4 |
| S7 | Tuần iPad; hồi quy | 24 tuần 06/04–20/09: lượt tải 574–1.329/tuần, đơn mới 13–37/tuần; tương quan −0,11 / −0,77, log–log −0,17; mọi thiết bị −0,04 / −0,74; đơn mới tuần ~ log lượt tải + cờ gói tuần: +4,02 ± 2,44 đơn/tuần (≈ +0,57/ngày) | ASCS, US iPad, tuần thứ Hai–Chủ nhật | T4 |
| S8 | MDE | US 3,04%, 153,4 1F/ngày: 34% (8 tuần), 25% (15), 28% (12; khả năng triển khai đúng ở +20% = Φ(2,0 − 1,28) ≈ 76%); ngoài US trừ VN 1,76%, 208,0: 39% / 28%; toàn iOS trừ VN 2,31%, 361,4: 26% / 19%; iPad 4,03%, 101,9: 36% (8), 30% (12); K2 14 ngày: sai số chuẩn tương đối 18,3%, với khoảng 80% hai phía bắt được 64% ở −30%, 82% ở −40%, ẩn nhầm 10% | ASCS 07–24/09 + công thức hai tỉ lệ | T4 |
| S9 | Tỉ trọng SKU US | 07–24/09: offer 58 (69%), tháng 24 (29%), năm 2; 7 ngày ≈33 đơn, dải 95% 52–85%; theo tuần (31/08, 07/09, 14/09, 21/09): năm 4/2/0/0, offer 14/30/17/11, tháng 8/8/12/4 | ASCS, US New | T1 |
| S10 | Tiền 63 ngày / người mua mới US | tuần 6,99: 18,18 USD [13,94–22,78], n 44, 3,43 lần thu; tuần 4,99: 17,09 [14,62–19,57], n 82; tháng 12,99: 15,99 [14,38–17,72], n 93; tháng 9,99: 15,19, n 112; chênh tuần 6,99 − tháng 12,99 +2,19 [−2,33; +7,08] (bootstrap 4.000) | ASCR, lần thu đầu theo Subscriber ID, US | T1 |
| S11 | Hoàn tiền ≤ 14 ngày | gói năm thường 11/388 lần thu đầu (≤ 3 ngày 8); yearly_offer 0/141; gói tuần 4 trên 1.212 lần thu; gói tháng 10/1.117; luật ≥ 4/50: dừng nhầm 5,1% ở 2,8%, bắt 75% ở 10% | ASCR Refund = Yes, Event Date − Purchase Date; nhị thức | T1 / T4 |
| S12 | Tuổi lúc Cancel | 0/536 lượt Cancel (gồm Canceled from Billing Retry) ở ≤ 3 ngày từ Original Start Date; trung vị gói tháng 31 ngày, gói tuần 17; yearly_offer 141 lượt bắt đầu, 0 Cancel, 0 Refund | ASCE tới 24/09 | T1 |
| S13 | Nhịp bản app | 12 bản 23/03–03/09; khoảng cách trung bình 14,3–14,9 ngày; ≈1,9–2,0 bản / 28 ngày; P(0) ≈14–15% | Version History, Poisson | T1 / T4 |
| S14 | Phễu 7 ngày theo thiết bị | iPad 2.494 user: paywall 24 giờ 2.411, bấm 309 / 2.426 người xem, trả 103, Free Mode 24 giờ 1.937; iPhone 577: 527, 60 / 533, 12, 386 | GA4 BQ `device_funnel.sql`, first_open 23/08–17/09, platform IOS, United States | T2 |
| S15 | AA niêm yết US (AppTweak) | 25/09: tuần 6,99 / 6,99 (30%) / 8,99; tháng 8,99 / 9,99 / 12,99; năm 29,99 (dùng thử) / 29,99 (50%) / 39,99; FR chỉ có bản ghi 30/07 | ATA, application 6744361460 | T3 |
| S16 | Nền VN-1 | IAP / New User Tổng 04–07: 3.773 / 2.204 / 4.148 / 3.795 → 3.480 ± 868; New User Tổng 931 / 705 / 727 / 595 → 740; 08: 2.769 (531); 01–19/09: 3.863 (324) | BMVN iOS + Adr, tới 19/09 | T2 |
| S17 | Mùa lễ 2025 | tuần kết thúc 21/12 và 28/12/2025: Số đơn 9 → 24, New User Tổng 122 → 253 | BMUS 2025 Q4 | T2 |
| S18 | Chuỗi cho ngưỡng đảo | giá trị LTV cận thấp / 1.000 lượt tải iPad theo tuần 27/07–14/09: 14,0 / 17,3 / 15,0 / 18,5 / 22,6 / 16,8 / 21,3 / 19,8; hệ số biến thiên 0,163; ngưỡng 16,5; kích hoạt ≈1% / 16% / 54% ở giá trị thật 20,3 / 18,2 / 16,4 | ASCS, US iPad | T1 / T4 |
| S19 | Không thay đổi trong cửa sổ | Poisson: 28 ngày 35,7–38,7%; 42 ngày 21,4–24,1% | FB-080 | T4 |
| S20 | Tỉ trọng iPhone trong lượt tải đầu US theo tuần | 27/07–06/09: 8,8–14,8%; tuần 07/09 30,3%; tuần 14/09 43,1% | ASCS, US 1F theo Device, tuần thứ Hai–Chủ nhật (`r3v3_asc.py` mục C) | T1 |
| P1 | Giá khách trả hiện hành | Bảng 4, cột AA | ASCS, IAY New, Units > 0, report_date ≥ 04/08, Country × SKU × Customer Price × Order Type | T1 |
| P2 | Gói năm thường theo mức giá | GB 54,99 → 29,99 (04/08); AU 99,99 → 56,99 (08/08); DE 49,99 → 34,99 (09/08); CA 59,99 → 55,99 (04/08); VN 299.000 → 390.000 (19/08) | ASCS, artasy_sub_yearly, Order Type trống | T1 |
| P3 | Lượt mua 07–24/09 | yearly_offer US 58, ngoài US 32; gói năm thường ngoài US 2; FR 0 offer | ASCS | T1 |
| P4 | SKU dùng thử US (niêm yết) | trial_artasy_sub_weekly 4,99; artasy_sub_trial_yearly 29,99; trial_artasy_sub_monthly 8,99; trial_artasy_sub_yearly 49,99 | Price History iOS, market US, product_id chứa "trial" | T1 |
| C1 | Dùng thử ở đối thủ | Bảng 5 | ATA + ATB, last_seen_at ≥ 01/09/2026, bỏ AA; trần = iap_rank ≥ 10 | T3 |
| C2 | Giá thấp nhất mỗi đối thủ | Bảng 4, cột cuối | ATA + ATB, gói thuê bao không "Legacy", trung vị | T3 |
| F1 | Hồi quy gói tuần gộp | theo ngày +0,92 ± 0,30 đến +1,72 ± 0,35 | FB-013, FB-014 | T4 |
| F2 | Dùng thử, intro_offer | 0 lượt cho user mới; 142/142 trả trước; intro_eligible 0 'true'; màn intro_offer 13/159 ≈8% người trả | FB-001, FB-002, FB-025, FB-027 | T1 / T2 |
| F3 | LTV mỗi đơn mới | tuần 6,99 0,57–0,66; tháng 0,48–0,52; năm 0,73–1,09; offer 0,51–0,87 triệu | FB-037 | T4 |
| F4 | Đối thủ có nội dung miễn phí | Recolor 3 tranh/ngày; Pigment, Infinity tự nêu nội dung miễn phí; Lake theo review | FB-190, FB-191 | T3 |
| F5 | Comp | 0,918 triệu/ngày; R1 #3 +23 đến +29 triệu nếu Comp chuyển đổi bằng trung bình | FB-044, FB-046 | T4 |

## Phụ lục B — Lệnh tính lại

`<SCR>` = C:/Users/Admin/AppData/Local/Temp/claude/d--eUp-Workspace-arch/32e0ec2d-edf1-4ac9-8dcd-196da251b8d4/scratchpad. Chạy từ gốc repo, `PYTHONIOENCODING=utf-8`.
- S2b, S4, S5, S7, S8, S9: `python <SCR>/conv/R3_v4/r3v4.py` (mục A–H; kết quả `r3v4.out`). S1: `python <SCR>/conv/R3_v4/r3v4_seg.py`. S2, S3: `python <SCR>/conv/R3_v4/r3v4_build.py`.
- S6, S8 (K2), S11 (luật), S16, S18: `python <SCR>/conv/R3_v4/r3v4_b.py`. S10, S11: `python <SCR>/conv/R3_v4/r3v4_sub.py`.
- S14: `python scripts/ga4_bq_query.py --product AA --dry-run --max-gb 30 --sql "$(cat <SCR>/conv/R3_v4/device_funnel.sql)"` rồi chạy lại không có `--dry-run`, `--format csv`.
- S12: `pd.concat(subscription_event/*.csv)`, report_date ≤ 2026-09-24, Event chứa "Cancel", tuổi = Event Date − Original Start Date. S13: Version History, lọc 23/03–04/09. S17: BMUS 2025 Q4 theo tuần kết thúc Chủ nhật.
- P1–P3, C1, C2: `python <SCR>/conv/R3_v3/r3v3_asc.py` (mục D, E, F) và `python <SCR>/conv/R3_v3/r3v3_comp.py` (bản 3, không đổi).
- Khác bản 3: cột US của Bảng 1 nay tính gộp (Units > 0) như cột iPad; 12/05–21/06 thành 1,65% (bản 3: 1,61% ròng).

## Phụ lục C — Bảng hỗ trợ

### C1 — IAP xếp đầu của từng đối thủ (AppTweak, bản ghi từ 01/09/2026; T3)

| Nước | IAP xếp đầu (giá, số ngày dùng thử) |
|---|---|
| US | Color Pop tuần 7,99 (3) · Infinity tuần 4,99 (3) · Lake năm 39,99 (7) · Pigment tuần 4,99 (7) · Adult Colouring tuần 2,99 (7) · Color by Number tháng 9,99 (3) · Color Goods tháng 5,99 (không) · Colorfy tuần 2,99 (7) · Colouring Book for Me tuần 2,99 (7) · Cozy Home tuần 3,99 (3) · Dark Color tuần 9,99 (3) · Paint by Number tuần 4,99 (3) · Pixel Art tuần 7,99 (3) · Recolor tuần 9,99 (7) · Happy Color, Zen Color: gỡ quảng cáo 7,99 / 9,99 |
| GB | Color Pop tuần 7,99 (3) · Lake năm 39,99 (7) · Color Goods tháng 5,99 (không) · Colorfy tuần 2,99 (7) · Colouring Book for Me tuần 2,29 (7) · Dark Color tuần 6,99 (3) · Paint by Number tuần 4,99 (3) · Pixel Art tuần 7,49 (3) · Happy Color, Zen Color: gỡ quảng cáo |
| DE / FR | Color Pop tuần 7,99 (3) · Lake năm 39,99 (7) · Pigment tuần 4,99 (7) · Colorfy tuần 7,99 (7) · Paint by Number tuần 5,49 (3) · Pixel Art tuần 7,99 (3) · Happy Color, Zen Color: gỡ quảng cáo |
| VN | Color Pop tuần 189.000 (3) · Infinity tuần 149.000 (3) · Lake năm 929.000 (7) · Pigment tuần 109.000 (7) |
| CA / AU | Color Pop tuần 10,49 CAD / 12,99 AUD (3) |

Gói năm thấp nhất US theo app: Colouring Book for Me 19,99 · Adult Colouring 22,99 · Cozy Home 29,99 · Lake 29,99 · Infinity 39,99 · Color Pop 39,99 · Pixel Art 46,99 · Color Goods, Color by Number, Happy Color 49,99 · Dark Color, Paint by Number 69,99 · Recolor 79,99. Năm đầu 27,99 của AA thấp hơn giá năm thấp nhất của 11/13 đối thủ US (T3). Ưu đãi trả phí ở đối thủ: Infinity tuần đầu 0,99; Color Pop tháng đầu 2,99 (US); Recolor tháng đầu 0,99; Lake FR năm đầu 29,99.

### C2 — Lịch thay đổi chạm D3 (T1 = bản ghi niêm yết; T2 = dựng lại từ báo cáo bán)

| Mốc | Thay đổi | Tầng |
|---|---|---|
| 07/01 | US tuần 2,99 → 4,99, tháng 4,99 → 9,99 (cùng ngày GB/CA/AU/DE/FR) | T1 |
| 25–26/04 | Tiền nhận về iOS 85% → 70% giá khách trả | T1 |
| 12–15/05 | Gói tháng tăng ở 6 nước (US 9,99 → 12,99, bán từ 13/05); gói tuần ẩn (đơn mới cuối 11/05); bản 2.0.4 (15/05) | T1 giá / T2 ẩn |
| 17/06; 22/06 | Bản 2.1.0; gói tuần hiện lại ở 6,99 (US), lệch theo nước tới 21/07 | T1 / T2 |
| 24/07 | Gói tuần ẩn (đơn mới US cuối 23/07) | T2 |
| 25/07–01/08 | yearly_offer có đơn đầu: Android 25/07, iOS 31/07 (PH), US 01/08 | T2 |
| 04–09/08 | Hạ gói năm ngoài US (GB, CA 04/08; AU 08/08; DE 09/08); VN lên 390.000 (19/08) | T2 |
| ≈04–07/09 | yearly_offer thay gói năm thường trên paywall US | T2 |
| 23/09; ≈24–25/09; 26/09 | GB năm đầu 15,99; VN gói tháng 55.000; CA, AU 28,99 (4 lần, chưa có dòng nhật ký) | T2 |

### C3 — Cửa sổ không cắt theo bản app (đối chiếu Bảng 2; không dùng để kết luận)

| Lần đổi | Cửa sổ | Lượt tải US/ngày (lệch) | Đơn mới / ngày | Đơn mới / lượt tải | iPad | p (mọi thiết bị / iPad) |
|---|---|---|---|---|---|---|
| 12/05 ẩn | 7 ngày | 130,6 → 130,9 (0%) | 5,00 → 2,29 | 3,83% → 1,75% | 4,24% → 1,93% | 0,007 / 0,009 |
| 22/06 bật | 7 ngày | 211,9 → 217,7 (+3%) | 3,57 → 5,57 | 1,69% → 2,56% | 1,81% → 2,78% | 0,10 / 0,12 |
| 24/07 ẩn | 7 ngày | 178,0 → 171,0 (−4%) | 5,14 → 2,14 | 2,89% → 1,25% | 3,20% → 1,49% | 0,005 / 0,013 |
| 12/05 ẩn | 14 ngày | 109,4 → 156,6 (+43%, không đọc) | 4,07 → 3,57 | 3,72% → 2,28% | 4,14% → 2,65% | 0,012 / 0,021 |
| 22/06 bật | 14 ngày | 210,6 → 199,6 (−5%) | 2,71 → 5,00 | 1,29% → 2,51% | 1,45% → 2,68% | 0,001 / 0,003 |
| 24/07 ẩn | 14 ngày | 168,5 → 156,4 (−7%) | 4,43 → 2,86 | 2,63% → 1,83% | 2,80% → 2,05% | 0,072 / 0,148 |

Hai cửa sổ 22/06 không cắt theo bản app đều cho chiều tăng, nhưng phần trước 17/06 thuộc bản 2.0.6 và phần sau 26/06 thuộc bản 2.1.1; trong cùng bản 2.1.0 tỉ lệ không đổi (Bảng 2).

## Phụ lục D — Phản hồi phản biện

**Các vòng trước (26/09 và 28/09).** Vòng 1–2 dựng lại D3 theo tầng bằng chứng, hạ tần suất dùng thử đối thủ về T3, đặt điều kiện gán nhánh và luật cận dưới 80%, đưa VN ra ngoài A/B. Vòng 28/09 (bản 2 → 3) chuyển mọi phép đọc sang báo cáo Sales Apple, rút phép bật lại gói tuần kiểu trước/sau có ngưỡng cũ, sửa giá khách trả theo Customer Price ở 6/7 nước, bỏ "gói năm VN nhạy giá", đặt nhật ký cấu hình. Những điểm đó còn hiệu lực trừ phần bảng dưới sửa.

**Vòng 29/09 (bản 3):**

| # | Điểm được nêu (tóm tắt) | Kết luận | Đã xử lý thế nào | Bằng chứng |
|---|---|---|---|---|
| C1 | Câu "ẩn gói tuần không làm giảm chuyển đổi" chỉ đúng trên cửa sổ gộp 45 ngày; cửa sổ sạch 24–30/07 ngược lại; nhiễu xử lý không đối xứng; sai tầng | Chấp nhận | Tái lập 15/1.197 = 1,25% (iPad 1,49%), p 0,008. Một luật cho cả ba lần đổi, thêm điều kiện cùng bản app (Bảng 2): 12/05 không đọc được; 24/07 giảm một nửa (p 0,014); 22/06 không đổi (1,93% → 2,04%), nên lần 22/06 mà phản biện gọi là "mẫu số sạch nhất" không ủng hộ gói tuần khi cắt trong bản 2.1.0. Mục 0 ghi "chưa xác định". Tách Bảng 1 thành 24–30/07 · 31/07–16/08 · 17/08–06/09; số đếm T1, đọc nguyên nhân T4; vế ngoài US sửa theo cửa sổ sạch (đi ngang). Chi phí giữ ẩn có ở K1 | S1, S2, S2b, S3 |
| C2 | H-Y đọc trên số gộp thiết bị, trái quy ước iPad | Chấp nhận | Bảng 3 riêng iPad, ba nền, giá trị LTV và độ nhạy gia hạn năm 2. Số tính lại: −3% đến +26% (nền 10/08), +4% đến +40% (24/07), −8% đến +18% (17/08); phản biện ghi −4% đến +25%, +7% đến +44%, −9% đến +17% (khác bộ kịch bản LTV). "Khách dịch" hạ về T4, ≤ 44%, p 0,14 | S4, S5, S6 |
| C3 | Hàng rào Refund + Cancel 3 ngày có nền bằng 0 | Chấp nhận một phần | Chạy thử: 0/536 Cancel ở ≤ 3 ngày, offer 0 Refund. Bỏ Cancel; luật hoàn tiền 14 ngày sau lần thu đầu, ≥ 4/50, nền 2,8%, dừng nhầm ≈5%. Không nhận phần "review 1–2 sao theo nhánh": review không gắn được với user nên không chia được theo nhánh | S11, S12 |
| C4 | A/B (a) không trả lời được H-Y; tử số store chỉ đúng một phần | Chấp nhận | Bỏ câu "trả lời luôn H-Y". H-Y thử trực tiếp 27,99 so với 39,99 (yếu tố 2 của #3); gói tháng dùng chung nên ghi rõ cần gán nhánh vào giao dịch; ngưỡng đảo #4 cho khoảng chưa thử | 3.2, 3.3 |
| C5 | Chỉ số tiền cửa sổ ngắn lệch về gói năm, không thấy gia hạn năm 2 | Chấp nhận | Chỉ số chính = giá trị LTV dự phóng theo SKU, khai giả định gia hạn 20% và kiểm ở 0%; tiền 35 ngày thành chỉ số phụ; bảng hoà vốn gia hạn | S5, S6, 3.3 |
| C6 | Bằng chứng đối thủ nói về dùng thử gói tuần, phép thử lại là gói năm | Chấp nhận một phần | Ghi "chưa có bằng chứng hiệu quả"; thêm (a') gói tuần + dùng thử, xếp trên (a); dùng thử xuống sau #3. Kiểm Free Mode: các app có dùng thử cũng có nội dung miễn phí (F4), nên dữ liệu đối thủ không trả lời được câu này; chưa tách tần suất theo nhóm có/không miễn phí vì 13/14 app US đều có dùng thử ở gói tuần | Bảng 5, F4 |
| C7 | Bộ dò bỏ lọt đổi cơ cấu paywall và bản app | Chấp nhận | Bộ dò 4 phần (3.8), gồm tỉ trọng SKU (dải 52–85%) và nhật ký bản app; nhịp bản app tái lập (12 bản, ≈1,9 / 28 ngày, P(0) ≈15%); xác nhận 4 lần đổi 23–26/09 trước 10/10 | S9, S13 |
| C8 | Giữ nguyên tới 26/12 không tính chi phí, không phương án, không luật thoát | Chấp nhận | Hết giữ nguyên ngày 15/11 như R1; bảng L1–L4 có chi phí; mốc khả thi 31/10 và 15/11; luật cho 27/12; chia việc khỏi DucND. Chi phí giữ ẩn tính lại 0,3–1,1 triệu/ngày nếu H-W đúng (phản biện 0,5–1,1: bản này thêm cận dưới từ hồi quy iPad) | 3.1, 3.3, S7 |
| C9 | Hành động chỉ lặp các trục có sẵn trong brief | Chấp nhận một phần | Thêm phép thử hai yếu tố, Y2 (thử thẳng H-Y), Y4 (mức 46,99 từ lợi thế giá so với đối thủ), phễu iPhone (S14). Không nhận "lối vào riêng cho lượt tải iPhone": GA4 cho tỉ lệ bấm như iPad (p 0,39), iPhone chỉ 12 người trả trong 26 ngày nên không thử được; nhắm iPad trong UA thuộc R1 | S14, 3.2, 3.5 |
| M1 | Tỉ lệ / lượt tải chủ yếu phản ánh lượng lượt tải | Chấp nhận | Tái lập: −0,11 / −0,77 / −0,17 (24 tuần iPad). Quy ước ±20% và số đơn tuyệt đối ở 3.5; áp cho Bảng 2, K2, #4 | S7 |
| M2 | Ngưỡng VN-1 tính trên nền có tháng 03 | Chấp nhận | Nền 04–07: 3.480 ± 868, ngưỡng 2.612, cổng New User Tổng 518–961. Tử số vẫn là IAP (gồm gia hạn) vì BM không tách đơn mới VN; ghi ở 3.7 | S16 |
| M3 | Luật năm đầu ≤ 70% không có cơ chế, tự mâu thuẫn | Chấp nhận | Bỏ luật; #5 chỉ còn FR, không nâng giá gói thường, có dòng nhật ký | 3.6 |
| m1 | So giá không cùng chuẩn; FR 41,99 đã cũ | Chấp nhận | Thêm giá niêm yết thấp nhất của AA ở US (S15); FR ghi "chưa biết giá hiện hành", #5 đọc lại | S15, Bảng 4 |
| m2 | LTV gói tuần n = 43, quan sát ngắn | Chấp nhận | Thêm tiền 63 ngày theo người mua có khoảng tin cậy; mọi chi phí dùng cả khoảng | S10 |
| m3 | Luật nhóm con đọc trên mẫu không đủ | Chấp nhận | MDE nhóm con ngoài US 39%; chỉ chặn nhóm con khi cận trên 80% < 0; phân tầng lúc gán nhánh | S8, 3.3 |
| m4 | Cấu hình hiện tại được mặc nhiên làm mặc định | Chấp nhận | K1 có chi phí và mốc xét lại; bỏ ★ khỏi K1; K2 là phương án R3 nghiêng | 3.1 |
| m5 | Dùng thử làm người huỷ mất quyền ưu đãi giới thiệu | Chấp nhận | Ghi chi phí không đảo ngược ở 3.4; DucND kiểm màn intro_offer có chung nhóm không | 3.4 |
| PM1–PM3 | Hàng rào tự dừng; cửa sổ Comp nhiễm mà sổ báo 0; tới 26/12 chưa phép thử nào | Chấp nhận | Tương ứng C3, C7, C8 | — |
| KQ | Dựa vào đâu để vẫn ghi "ẩn gói tuần không làm giảm chuyển đổi" và giữ ẩn tới 26/12 | Trả lời | Không còn dựa vào đâu: câu đó đã rút, việc giữ tới 26/12 đã bỏ. Cửa sổ sạch cho kết quả trái nhau (24/07 giảm một nửa, 22/06 trong cùng bản app không đổi), nên H-W ghi "chưa xác định". Phép đo Comp chỉ cần một cấu hình cố định trong 19/10–15/11, nên bản này đưa K2 (bật lại 01–04/10, đọc tới 14/10) lên cho Leader chọn, cạnh chi phí của K1 (0,3–1,1 triệu/ngày nếu H-W đúng) | Bảng 2, 3.1 |
