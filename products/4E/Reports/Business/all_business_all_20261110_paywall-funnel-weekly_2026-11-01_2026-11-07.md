# BÁO CÁO PHỄU PAYWALL THEO TUẦN — 4English, 01/11–07/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_period.py (GA4 trực tiếp)
**Period so sánh:** 01/11–07/11 so với 25/10–31/10 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng (điểm chạm và CR chỉ app iOS + Android)

---

## 0. Chốt

Tuần 01/11–07/11 so với tuần 25/10–31/10. Cột trái là tuần báo cáo, cột giữa là tuần trước.

| Chỉ số | 01/11–07/11 | 25/10–31/10 | So tuần trước |
|---|---:|---:|---:|
| DAU app (iOS + Android), TB/ngày | 11.077 | 11.830 | −6,4% |
| NU app, TB/ngày | 1.837 | 1.914 | −4,0% |
| Người vào paywall (app), TB/ngày | 1.152 | 1.529 | −24,7% |
| Bấm nâng cấp (mọi nền tảng), user TB/ngày | 348 | 411 | −15,1% |
| Xem coupon, user TB/ngày | 142 | 169 | −15,5% |
| Áp coupon, user TB/ngày | 41 | 51 | −18,9% |
| Đơn chuyển khoản (`purchase`), cả tuần | 172 | 149 | +15,4% |
| Đơn IAP (`in_app_purchase`), cả tuần | 34 | 52 | −34,6% |
| Tổng đơn, cả tuần | 206 | 201 | +2,5% |
| CR vào paywall (người vào paywall ÷ DAU app) | 10,4% | 12,9% | −2,5 điểm % |
| CR ra đơn (tổng đơn app ÷ người vào paywall) | 2,49% | 1,83% | +0,66 điểm % |
| CR tổng (tổng đơn app ÷ DAU app) | 0,26% | 0,24% | +0,02 điểm % |

## 1. Đánh giá

**Tuần 01/11–07/11 có ít người vào paywall hơn nhưng vào có chất lượng hơn: người vào paywall giảm 24,7% (8.065 so với 10.706) trong khi tổng đơn đi ngang (206 so với 201, +2,5%), nên CR ra đơn tăng từ 1,83% lên 2,49%.** Phần lượt vào mất đi gần như toàn là lượt do popup chiến dịch và thông báo đẩy kéo vào, những lượt này rất ít ra đơn.

- **Đầu phễu:** DAU app giảm 6,4% và NU giảm 4,0% (đà giảm từng tuần đã báo). CR vào paywall là 10,4% so với 12,9% vì tuần trước có popup chiến dịch `6ae28f18ec66b8964f0a5b52` (29–31/10) kéo 2.077 phiên vào paywall. Tuần này cũng có một popup như vậy, `6aebee4f50a16b6aea073902` (05–06/11), kéo 975 phiên: người vào paywall ngày 05/11 và 06/11 là 1.564 và 1.578, so với 7,9–10,0% DAU (891–1.109 người) các ngày còn lại.
- **Đích cuối cùng (CR paywall → mua):** phiên vào paywall qua popup chiến dịch chỉ mua 0,62% (6/975), còn phiên vào bằng cách khác mua 2,44% (185/7.595), gấp khoảng 4 lần. Tuần trước popup chiến dịch cho 0,48% (10/2.077), con số này thấp hơn thực tế vì độ phủ của popup mua thành công tuần đó mới 65%. Popup chiến dịch làm đẹp số người vào paywall nhưng gần như không tạo đơn.
- **Theo điểm chạm (chỉ nhóm từ 10 đơn trở lên):** Từ vựng, từ điển 3,13% (13 đơn), Gói từ vựng 2,80% (46 đơn), Gia sư AI 2,40% (16 đơn), Trang chủ 2,21% (81 đơn), Tài khoản 2,20% (24 đơn). Trang chủ chiếm 45,4% số người vào paywall nhưng CR vào paywall chỉ 5,2% (tuần trước 7,5%). Ước tính nếu bỏ phần popup chiến dịch (coi 975 phiên đều thuộc Trang chủ) thì CR mua của Trang chủ khoảng 2,8%, ngang các điểm chạm tốt nhất.
- **Điểm sáng, Tài khoản:** người vào paywall từ Tài khoản tăng 94,1% (1.091 so với 562) và CR vào paywall 19,7% (tuần trước 9,6%). Mức tăng bắt đầu ngày 30/10, trùng thời điểm bản iOS 11.0.6 và Android 10.4.19 xuất hiện: lượt vào từ Tài khoản mỗi ngày trên iOS từ khoảng 40 lên 77–123, trên Android từ khoảng 25 lên 38–60. CR mua 2,20% ngang mức trung bình, tức người vào thêm có chất lượng bình thường.
- **Nền tảng:** CR ra đơn iOS 2,81% (tuần trước 2,14%), Android 1,76% (1,18%). Ở Gói từ vựng, iOS mua 3,52% còn Android 0,71% (3 đơn trên 420 người); ở Gia sư AI iOS 3,43% còn Android 0% (0 đơn trên 202 người). Mẫu Android nhỏ nên chưa kết luận lỗi.
- **Cơ cấu đơn đổi:** chuyển khoản tăng 15,4% (172 so với 149) còn IAP giảm 34,6% (34 so với 52). Chưa giải thích được mức giảm IAP (chênh 18 đơn).
- **Giới hạn:** CR paywall → mua theo điểm chạm đo bằng popup mua thành công, độ phủ 108% tuần này nên CR có thể cao hơn thực tế tới khoảng 8%, và không so được với tuần trước (65%). Điểm chạm dưới 10 đơn chỉ để tham khảo.

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Xem lại cách dùng popup chiến dịch trên Trang chủ: popup đang kéo người vào paywall chung nhưng ít mua. Đổi đích (đưa thẳng tới gói hoặc ưu đãi cụ thể thay vì mở paywall chung) hoặc đổi nội dung ưu đãi, rồi đo lại bằng cùng chỉ số. | Phiên vào qua popup chiến dịch mua 0,62% (6/975), phiên vào bằng cách khác 2,44% (185/7.595). Popup tuần trước 0,48% (10/2.077, đánh giá thấp hơn thực tế). | AnhDH (Leader MKT) | Popup kế tiếp (hoặc bản đã sửa) có CR mua từ 1,5% trở lên trong 7 ngày đầu. |
| 2 | P1 | Xác nhận với team dev việc `popup_show` `success_buy` có bắn đúng một lần cho mỗi đơn trên mọi bản app, để CR theo điểm chạm so được giữa các tuần. | Độ phủ 108% tuần này (222 popup trên 206 đơn) và chỉ 65% tuần trước (131 trên 201); độ phủ theo ngày từ 39% (27/10) đến 132% (01/11). | KhanhTD (PM 4E) | Độ phủ trong khoảng 95–105% ba ngày liên tiếp. |
| 3 | P2 | Thêm lời gọi nâng cấp ở Từ vựng, từ điển và Gói từ vựng, hai điểm chạm có CR mua tốt nhưng ít người dùng màn đi vào paywall. | Từ vựng, từ điển: CR mua 3,13% (13 đơn) nhưng CR vào paywall chỉ 1,1% (415 trên 37.112 người dùng màn). Gói từ vựng: CR mua 2,80% (46 đơn), CR vào paywall 5,6%. | KhanhTD (PM 4E) | CR vào paywall của Từ vựng, từ điển lên từ 1,5% trở lên trong khi CR mua giữ từ 2,5% trở lên. |
| 4 | P2 | Giữ và theo dõi luồng vào paywall từ Tài khoản (thêm từ bản iOS 11.0.6 / Android 10.4.19); xác nhận với product đó là thay đổi chủ đích. | Người vào paywall từ Tài khoản +94,1% (1.091 so với 562), CR vào paywall 19,7% (tuần trước 9,6%), CR mua 2,20% (24 đơn). | KhanhTD (PM 4E) | Tuần 08–14/11: CR vào paywall từ Tài khoản từ 15% trở lên và CR mua từ 2% trở lên. |
| 5 | P3 | Kiểm tra IAP giảm: có đổi giá/gói trên App Store, Google Play hoặc lỗi thanh toán trong tuần không. | IAP 34 đơn so với 52 (−34,6%) trong khi chuyển khoản tăng 15,4%; số đơn nhỏ (chênh 18). | KhanhTD (PM 4E) | Tuần 08–14/11: IAP từ 40 đơn trở lên, hoặc xác định được nguyên nhân. |

## Số theo ngày

| Ngày | DAU app | NU app | Người vào paywall | Bấm nâng cấp | Xem coupon | Áp coupon | Đơn chuyển khoản | Đơn IAP | CR vào paywall | CR ra đơn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01/11 CN | 11.055 | 2.057 | 1.109 | 405 | 155 | 46 | 21 | 4 | 10,0% | 2,25% |
| 02/11 T2 | 11.423 | 1.857 | 1.024 | 360 | 134 | 40 | 30 | 6 | 9,0% | 3,42% |
| 03/11 T3 | 11.595 | 1.801 | 986 | 371 | 135 | 37 | 24 | 3 | 8,5% | 2,74% |
| 04/11 T4 | 11.350 | 1.825 | 891 | 313 | 132 | 38 | 21 | 8 | 7,9% | 2,92% |
| 05/11 T5 | 11.036 | 1.803 | 1.564 | 355 | 163 | 29 | 26 | 1 | 14,2% | 1,66% |
| 06/11 T6 | 10.491 | 1.707 | 1.578 | 335 | 160 | 50 | 25 | 6 | 15,0% | 1,96% |
| 07/11 T7 | 10.590 | 1.806 | 913 | 300 | 118 | 47 | 25 | 6 | 8,6% | 3,40% |

## CR theo nền tảng

Trong ngoặc là tuần trước. Dùng người-ngày (cộng số người của từng ngày) nên một người xuất hiện ở nhiều ngày được đếm nhiều lần.

| Nền tảng | DAU (người-ngày) | Người vào paywall | CR vào paywall | Tổng đơn | CR ra đơn | CR tổng |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 47.008 | 5.621 | 12,0% (14,5%) | 158 | 2,81% (2,14%) | 0,34% (0,31%) |
| Android | 30.532 | 2.444 | 8,0% (10,5%) | 43 | 1,76% (1,18%) | 0,14% (0,12%) |
| App (iOS + Android) | 77.540 | 8.065 | 10,4% (12,9%) | 201 | 2,49% (1,83%) | 0,26% (0,24%) |

## Điểm chạm theo tính năng: CR vào paywall và CR paywall → mua

Điểm chạm là màn đứng ngay trước màn paywall. **CR vào paywall** = người vào paywall từ điểm chạm ÷ người dùng các màn thuộc điểm chạm đó. **CR paywall → mua** = đơn mua thành công gán cho điểm chạm ÷ người vào paywall từ điểm chạm đó (đích cuối cùng), chỉ tính cho tuần báo cáo vì độ phủ của popup mua thành công tuần trước còn thấp (xem mục cách đo). Trong ngoặc là tuần trước.

| Điểm chạm | Người vào paywall | Tuần trước | So tuần trước | % người vào | Người dùng màn | CR vào paywall (tuần trước) | Đơn gán được | CR paywall → mua |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng (app) | 8.065 | 10.706 | −24,7% | 100% | 77.540 | 10,4% (12,9%) | 222 | 2,75% |
| Trang chủ | 3.663 | 5.721 | −36,0% | 45,4% | 69.992 | 5,2% (7,5%) | 81 | 2,21% |
| Gói từ vựng | 1.642 | 1.557 | +5,5% | 20,4% | 29.477 | 5,6% (5,0%) | 46 | 2,80% |
| Tài khoản | 1.091 | 562 | +94,1% | 13,5% | 5.539 | 19,7% (9,6%) | 24 | 2,20% |
| Gia sư AI (Tutor) | 668 | 743 | −10,1% | 8,3% | 13.205 | 5,1% (5,8%) | 16 | 2,40% |
| Không có màn trước (thông báo, liên kết, mở lại app) | 475 | 1.549 | −69,3% | 5,9% | — | — | 4 ⚠ mẫu nhỏ | 0,84% |
| Từ vựng, từ điển | 415 | 556 | −25,4% | 5,1% | 37.112 | 1,1% (1,4%) | 13 | 3,13% |
| Đọc, tin tức | 319 | 250 | +27,6% | 4,0% | 12.364 | 2,6% (1,9%) | 6 ⚠ mẫu nhỏ | 1,88% |
| Ngữ pháp | 244 | 311 | −21,5% | 3,0% | 3.726 | 6,5% (7,5%) | 2 ⚠ mẫu nhỏ | 0,82% |
| IELTS | 199 | 198 | +0,5% | 2,5% | 6.387 | 3,1% (3,0%) | 4 ⚠ mẫu nhỏ | 2,01% |
| Thông báo | 140 | 120 | +16,7% | 1,7% | 3.812 | 3,7% (4,0%) | 1 ⚠ mẫu nhỏ | 0,71% |
| Nghe | 114 | 205 | −44,4% | 1,4% | 2.264 | 5,0% (7,9%) | 2 ⚠ mẫu nhỏ | 1,75% |
| Bài tập | 91 | 164 | −44,5% | 1,1% | 2.126 | 4,3% (6,3%) | 0 ⚠ mẫu nhỏ | 0,00% |
| Video, shorts | 76 | 87 | −12,6% | 0,9% | 7.139 | 1,1% (1,4%) | 4 ⚠ mẫu nhỏ | 5,26% |
| Màn khác | 474 | 405 | +17,0% | 5,9% | — | — | 8 ⚠ mẫu nhỏ | 1,69% |

### Popup chiến dịch: vào paywall nhiều nhưng ít mua

Phiên vào paywall ngay sau khi bấm popup chiến dịch/sale trên app (bấm trong 5 giây trước), so với phiên vào paywall bằng cách khác. Số mua đếm phiên có popup mua thành công sau đó. Tuần trước độ phủ popup mua thành công thấp nên CR tuần trước thấp hơn thực tế; chỉ so trong cùng một tuần.

| Cách vào paywall | Kỳ | Ngày chạy | Phiên vào paywall | Phiên có mua | CR mua |
|---|---:|---:|---:|---:|---:|
| Không qua popup chiến dịch/sale | tuần báo cáo | cả kỳ | 7.595 | 185 | 2,44% |
| `6aebee4f50a16b6aea073902` | tuần báo cáo | 05/11–06/11 | 975 | 6 | 0,62% |
| Không qua popup chiến dịch/sale | tuần trước | cả kỳ | 9.373 | 109 | 1,16% |
| `6ae28f18ec66b8964f0a5b52` | tuần trước | 29/10–31/10 | 2.077 | 10 | 0,48% |

### CR paywall → mua theo nền tảng (tuần báo cáo)

| Điểm chạm | iOS: vào paywall | iOS: đơn | iOS: CR mua | Android: vào paywall | Android: đơn | Android: CR mua |
|---|---:|---:|---:|---:|---:|---:|
| Trang chủ | 2.392 | 63 | 2,63% | 1.271 | 18 | 1,42% |
| Gói từ vựng | 1.222 | 43 | 3,52% | 420 | 3 | 0,71% |
| Tài khoản | 758 | 17 | 2,24% | 333 | 7 | 2,10% |
| Gia sư AI (Tutor) | 466 | 16 | 3,43% | 202 | 0 | 0,00% |
| Không có màn trước (thông báo, liên kết, mở lại app) | 442 | 2 | 0,45% | 33 | 2 | 6,06% |
| Từ vựng, từ điển | 170 | 5 | 2,94% | 245 | 8 | 3,27% |
| Đọc, tin tức | 228 | 5 | 2,19% | 91 | 1 | 1,10% |
| Ngữ pháp | 243 | 2 | 0,82% | 1 | 0 | 0,00% |
| IELTS | 121 | 4 | 3,31% | 78 | 0 | 0,00% |
| Thông báo | 98 | 1 | 1,02% | 42 | 0 | 0,00% |
| Nghe | 93 | 2 | 2,15% | 21 | 0 | 0,00% |
| Bài tập | 50 | 0 | 0,00% | 41 | 0 | 0,00% |
| Video, shorts | 63 | 4 | 6,35% | 13 | 0 | 0,00% |
| Màn khác | 343 | 7 | 2,04% | 131 | 1 | 0,76% |

### Cách đo CR paywall → mua và độ tin cậy

- **Đơn mua thành công** = popup `popup_show` với `popup_id = success_buy` do app bắn khi thanh toán xong, cả IAP lẫn chuyển khoản. Tuần báo cáo có 222 popup so với 206 đơn theo sự kiện `purchase` + `in_app_purchase` (mọi nền tảng): độ phủ 108%, nên CR theo điểm chạm có thể cao hơn thực tế tới khoảng 8% (xếp hạng giữa các điểm chạm không đổi). Tuần trước chỉ 131 popup trên 201 đơn (65%) vì popup mới có ở các bản app phát hành dần; độ phủ theo ngày: 25/10 64%, 26/10 47%, 27/10 39%, 28/10 58%, 29/10 64%, 30/10 74%, 31/10 100%, 01/11 132%, 02/11 100%, 03/11 104%, 04/11 112%, 05/11 108%, 06/11 103%, 07/11 119%. Vì vậy không so CR paywall → mua với tuần trước.
- **Gán điểm chạm:** nối popup với lần vào paywall đầu tiên của cùng người dùng trong cùng phiên, trước lúc có đơn; điểm chạm là màn đứng ngay trước lần vào đó. Nối được 211/222 đơn (95%) tuần báo cáo và 121/131 (92%) tuần trước; phần còn lại không có lần vào paywall cùng phiên nên không tính vào điểm chạm nào.
- **Vì sao không dùng `purchase`:** sự kiện chuyển khoản do máy chủ gửi bằng mã thiết bị giả nên không nối được với phiên của người dùng (1 trong 172 đơn nối được).
- **Mẫu nhỏ:** điểm chạm dưới 10 đơn trong tuần được gắn ⚠, CR chỉ để tham khảo. Một người vào paywall từ nhiều điểm chạm được đếm ở mỗi điểm, nên tổng người ở các dòng lớn hơn dòng Tổng.
- Số liệu hôm nào chưa có bảng chính thức thì dùng bảng tạm của GA4, có thể lệch nhẹ.
