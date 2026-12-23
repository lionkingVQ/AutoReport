# BÁO CÁO PHỄU PAYWALL — 4English, 29/10/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-10-31
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 28/10 · TB 7 ngày 22/10–28/10 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 29/10 | 28/10 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 431 | 463 | 394 | +9,4% |
| Xem coupon | 186 | 185 | 150 | +24,2% |
| Áp coupon | 52 | 72 | 52 | +0,6% |
| Đơn Purchase (`purchase`) | 20 | 17 | 17 | +14,8% |
| Đơn IAP (`in_app_purchase`) | 9 | 9 | 7 | +37,0% |
| Đơn Purchase ÷ người bấm | 4,6% | 3,7% | 4,4% | +0,2 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: lượt vào paywall tăng nhiều nhưng đơn mua không tăng theo, phần lượt vào tăng thêm chưa chuyển thành đơn trong ngày.
- Đầu phễu: 2.241 người vào paywall (app), +92,5% so với TB 7 ngày; chiếm 18,7% DAU app (TB 7 ngày 9,7%). Bấm nâng cấp (mọi nền tảng) 431 user (+9,4%).
- Nguồn của chênh lệch: điểm chạm Trang chủ +873 người so với TB 7 ngày, bằng 81% tổng chênh lệch.
- Tín hiệu trùng thời điểm (chưa phải bằng chứng nhân quả): popup `6ae28f18ec66b8964f0a5b52` 734 user bấm so với TB 7 ngày 0,0 (chưa xuất hiện trong 7 ngày trước).
- Giữa phễu (app): xem coupon 179 user (+20,7%), áp coupon 50 user (−1,7%); áp ÷ xem coupon 27,9% (TB 7 ngày 34,3%).
- Cuối phễu: 19 đơn Purchase (app) trên 2.241 người vào paywall = 0,85% (TB 7 ngày 1,47%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 1,04% (16 đơn / 1.537 người; TB 7 ngày 1,52%); Android 0,43% (3 đơn / 704 người; TB 7 ngày 1,37%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Đối chiếu lịch popup và thông báo đẩy ngày 29/10 với điểm chạm Trang chủ: xác nhận lượt vào tăng là chiến dịch có chủ đích; nếu chiến dịch còn chạy thì xem lại ưu đãi và nội dung vì đơn chưa tăng theo. | Trang chủ: 1.369 người so với TB 7 ngày 495,9 (+176,1%); tổng vào paywall +92,5%, đơn Purchase app +10,8%. Trùng thời điểm: popup `6ae28f18ec66b8964f0a5b52` 734 user bấm so với TB 7 ngày 0,0 (chưa xuất hiện trong 7 ngày trước). | AnhDH (Leader MKT) | Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về quanh 9,7%, hoặc đơn Purchase ÷ người vào paywall về ≥ 1,47%. |
| 2 | P2 | Rà ưu đãi coupon / flash sale đang hiển thị: người xem tăng nhưng người áp không tăng, xem điều kiện áp mã và mức giảm có đủ hấp dẫn không. | Xem coupon 179 user (+20,7%), áp coupon 50 user (−1,7%) so với TB 7 ngày. | AnhDH (Leader MKT) | Báo cáo 3 ngày sau: áp ÷ xem coupon về ≥ 34,3%. |
| 3 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 0,43% (3 đơn / 704 người) so với iOS 1,04% (16 đơn / 1.537 người); TB 7 ngày Android 1,37%, iOS 1,52%. | KhanhTD (PM 4E) | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 41%). |
| 4 | P2 | Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `purchase` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm. | GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành. |
| 5 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Nghe, Bài tập. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Nghe 27 so với TB 7 ngày 46,6 (−42,0%); Bài tập 24 so với TB 7 ngày 42,4 (−43,4%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 13.010 | +1,2% | +5,1% | 2.564 | +2,6% | +13,6% |
| iOS | 7.277 | 0,0% | +0,6% | 1.168 | −2,3% | −1,1% |
| Android | 4.738 | +0,5% | −1,3% | 756 | +0,3% | −8,8% |
| Web | 995 | +16,2% | +197,4% | 640 | +16,2% | +159,4% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 29/10 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 2.241 | 1.164,0 | +92,5% | 100% | 1.537 | 704 |
| Trang chủ | 1.369 | 495,9 | +176,1% | 61,1% | 807 | 562 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 466 | 121,7 | +282,9% | 20,8% | 463 | 3 |
| Gói từ vựng | 207 | 209,4 | −1,2% | 9,2% | 153 | 54 |
| Gia sư AI (Tutor) | 83 | 114,0 | −27,2% | 3,7% | 41 | 42 |
| Từ vựng, từ điển | 82 | 85,3 | −3,9% | 3,7% | 38 | 44 |
| Tài khoản | 65 | 64,7 | +0,4% | 2,9% | 40 | 25 |
| Ngữ pháp | 46 | 52,7 | −12,7% | 2,1% | 46 | 0 |
| Đọc, tin tức | 37 | 32,0 | +15,6% | 1,7% | 22 | 15 |
| Thông báo | 30 | 4,7 | +536,4% | 1,3% | 28 | 2 |
| IELTS | 28 | 17,1 | +63,3% | 1,2% | 26 | 2 |
| Nghe | 27 | 46,6 | −42,0% | 1,2% | 23 | 4 |
| Bài tập | 24 | 42,4 | −43,4% | 1,1% | 7 | 17 |
| Video, shorts | 14 | 9,7 | +44,1% | 0,6% | 13 | 1 |
| Màn khác | 59 | 69,4 | −15,0% | 2,6% | 38 | 21 |

Người vào paywall ÷ DAU app (iOS + Android): 18,7%, TB 7 ngày 9,7%.

## 5. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 285 / 273 | 16 / 12,3 | 9 / 5,9 |
| Android | 126 / 116 | 3 / 4,9 | 0 / 0,7 |

## 6. Cần chú ý

- Điểm chạm Trang chủ tăng: 1.369 người vào paywall so với TB 7 ngày 495,9 (+176,1%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) tăng: 466 người vào paywall so với TB 7 ngày 121,7 (+282,9%).
- Điểm chạm Nghe giảm: 27 người vào paywall so với TB 7 ngày 46,6 (−42,0%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `purchase` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._

## 7. Kiểm tra thủ công nguyên nhân người vào paywall tăng (29/10)

Đối chiếu trên GA4 ngày 29/10: sự kiện đứng ngay trước lúc mở paywall (trong 5 giây, cùng phiên).

- **Popup chiến dịch trên Trang chủ** (`popup_id` 6ae28f18ec66b8964f0a5b52, loại `campaign`): chỉ xuất hiện ngày 29/10 trong cửa sổ 22–29/10. Hiển thị cho 4.508 user iOS và 1.804 user Android; 496 iOS + 238 Android bấm vào ảnh (`image_tap`), mở thẳng paywall. Trong nhóm "Trang chủ" có 476 iOS + 230 Android mở paywall ngay sau lần bấm này.
- **Thông báo đẩy iOS**: nhóm "Không có màn trước" trên iOS có 337 user mở paywall ngay sau `notification_open_ios` (28/10: 64 user). Android không đổi: 567 user mở thông báo (TB các ngày 22–28/10 khoảng 480).
- Trang chủ cũng có đỉnh tương tự ngày 15/10, 16/10 và 20/10 (2.053–2.147 người so với khoảng 440–640 các ngày thường). Chỉ ngày 20/10 đã tra: 720 user Android mở paywall ngay sau lần bấm một popup trên Trang chủ; 15/10 và 16/10 chưa tra nguyên nhân.

Chưa kiểm: lịch chạy chiến dịch popup/thông báo của team (không có trong dữ liệu đã kéo) và tỉ lệ mua của riêng nhóm người vào từ popup (GA4 không gắn đơn với điểm chạm).
