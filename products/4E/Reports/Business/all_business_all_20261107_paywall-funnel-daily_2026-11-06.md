# BÁO CÁO PHỄU PAYWALL — 4English, 06/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-07
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 05/11 · TB 7 ngày 30/10–05/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 06/11 | 05/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 332 | 354 | 359 | −7,4% |
| Xem coupon | 157 | 163 | 155 | +1,5% |
| Áp coupon | 48 | 29 | 41 | +17,1% |
| Đơn chuyển khoản (`purchase`) | 25 | 26 | 26 | −2,2% |
| Đơn IAP (`in_app_purchase`) | 6 | 1 | 5 | +23,5% |
| Tổng đơn ÷ người bấm | 9,3% | 7,6% | 8,5% | +0,9 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: lượt vào paywall tăng nhiều nhưng đơn mua không tăng theo, phần lượt vào tăng thêm chưa chuyển thành đơn trong ngày.
- Đầu phễu: 1.556 người vào paywall (app), +17,5% so với TB 7 ngày; chiếm 15,1% DAU app (TB 7 ngày 11,7%). Bấm nâng cấp (mọi nền tảng) 332 user (−7,4%).
- Nền so sánh bị kéo lên bởi ngày đột biến 30/10, 31/10 (người vào paywall 1.893, 1.814 so với trung vị 1.109); so với trung vị 7 ngày, hôm nay +40,3%.
- Nguồn của chênh lệch: điểm chạm Trang chủ +253 người so với TB 7 ngày, bằng 109% tổng chênh lệch.
- Tín hiệu trùng thời điểm (chưa phải bằng chứng nhân quả): popup `6aebee4f50a16b6aea073902` 569 user bấm so với TB 7 ngày 76,9.
- Giữa phễu (app): xem coupon 151 user (+1,6%), áp coupon 45 user (+16,7%); áp ÷ xem coupon 29,8% (TB 7 ngày 26,0%).
- Cuối phễu: 31 đơn (chuyển khoản + IAP, app) trên 1.556 người vào paywall = 1,99% (TB 7 ngày 2,22%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 2,45% (25 đơn / 1.019 người; TB 7 ngày 2,50%); Android 1,12% (6 đơn / 537 người; TB 7 ngày 1,59%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Đối chiếu lịch popup và thông báo đẩy ngày 06/11 với điểm chạm Trang chủ: xác nhận lượt vào tăng là chiến dịch có chủ đích; nếu chiến dịch còn chạy thì xem lại ưu đãi và nội dung vì đơn chưa tăng theo. | Trang chủ: 917 người so với TB 7 ngày 664,0 (+38,1%); tổng vào paywall +17,5%, tổng đơn app +5,3%. Trùng thời điểm: popup `6aebee4f50a16b6aea073902` 569 user bấm so với TB 7 ngày 76,9. | AnhDH (Leader MKT) | Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về quanh 11,7%, hoặc tổng đơn ÷ người vào paywall về ≥ 2,22%. |
| 2 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 1,12% (6 đơn / 537 người) so với iOS 2,45% (25 đơn / 1.019 người); TB 7 ngày Android 1,59%, iOS 2,50%. | KhanhTD (PM 4E) | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 46%). |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.128 | −6,9% | −8,8% | 2.105 | −10,0% | −11,2% |
| iOS | 6.290 | −7,0% | −7,9% | 1.024 | −7,1% | −5,8% |
| Android | 4.047 | −4,6% | −9,6% | 660 | −5,2% | −13,8% |
| Web | 791 | −16,3% | −11,8% | 421 | −22,3% | −18,6% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 06/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.556 | 1.323,9 | +17,5% | 100% | 1.019 | 537 | 10.337 | 15,1% (11,7%) |
| Trang chủ | 917 | 664,0 | +38,1% | 58,9% | 543 | 374 | 9.159 | 10,0% (6,5%) |
| Gói từ vựng | 205 | 235,6 | −13,0% | 13,2% | 144 | 61 | 3.778 | 5,4% (5,5%) |
| Không có màn trước (thông báo, liên kết, mở lại app) | 168 | 117,1 | +43,4% | 10,8% | 161 | 7 | — | — |
| Tài khoản | 163 | 149,0 | +9,4% | 10,5% | 117 | 46 | 724 | 22,5% (18,3%) |
| Gia sư AI (Tutor) | 86 | 90,3 | −4,7% | 5,5% | 49 | 37 | 1.712 | 5,0% (5,0%) |
| Từ vựng, từ điển | 67 | 64,1 | +4,5% | 4,3% | 26 | 41 | 4.593 | 1,5% (1,2%) |
| Đọc, tin tức | 49 | 45,1 | +8,5% | 3,1% | 33 | 16 | 1.525 | 3,2% (2,5%) |
| Thông báo | 42 | 20,6 | +104,2% | 2,7% | 30 | 12 | 491 | 8,6% (3,7%) |
| IELTS | 26 | 29,7 | −12,5% | 1,7% | 20 | 6 | 719 | 3,6% (3,3%) |
| Ngữ pháp | 23 | 35,1 | −34,6% | 1,5% | 23 | 0 | 490 | 4,7% (6,5%) |
| Video, shorts | 18 | 9,1 | +96,9% | 1,2% | 13 | 5 | 1.004 | 1,8% (0,9%) |
| Nghe | 13 | 17,4 | −25,4% | 0,8% | 10 | 3 | 297 | 4,4% (5,4%) |
| Bài tập | 10 | 13,7 | −27,1% | 0,6% | 6 | 4 | 263 | 3,8% (4,3%) |
| Màn khác | 65 | 65,4 | −0,7% | 4,2% | 47 | 18 | — | — |

Người vào paywall ÷ DAU app (iOS + Android): 15,1%, TB 7 ngày 11,7%.

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.290 | 1.019 | 16,2% (13,5%) | 25 | 2,45% (2,50%) | 0,40% (0,34%) |
| Android | 4.047 | 537 | 13,3% (9,0%) | 6 | 1,12% (1,59%) | 0,15% (0,14%) |
| App (iOS + Android) | 10.337 | 1.556 | 15,1% (11,7%) | 31 | 1,99% (2,22%) | 0,30% (0,26%) |

CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm.

## 6. Đơn mua theo điểm chạm gốc

| Điểm chạm gốc của đơn mua | Đơn (người) ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| popup:upgrade_pro | 9 | 0,0 | 7 | 2 |
| home | 5 | 0,0 | 4 | 1 |
| popup:6aebee4f50a16b6aea073902 | 4 | 0,0 | 4 | 0 |
| account_main | 3 | 0,1 | 1 | 2 |
| unknown | 2 | 0,0 | 1 | 1 |
| paywall_master | 1 | 0,0 | 1 | 0 |
| popup:tutor_p6 | 1 | 0,0 | 1 | 0 |
| vocab | 1 | 0,0 | 1 | 0 |
| popup:tutor_p12 | 1 | 0,0 | 0 | 1 |

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 225 / 253 | 21 / 19,3 | 4 / 3,7 |
| Android | 93 / 91 | 4 / 5,3 | 2 / 1,1 |

## 8. Cần chú ý

- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) tăng: 168 người vào paywall so với TB 7 ngày 117,1 (+43,4%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
