# BÁO CÁO PHỄU PAYWALL — 4English, 10/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-11
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 09/11 · TB 7 ngày 03/11–09/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 10/11 | 09/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 336 | 340 | 337 | −0,2% |
| Xem coupon | 158 | 141 | 140 | +13,1% |
| Áp coupon | 38 | 47 | 42 | −8,9% |
| Đơn chuyển khoản (`purchase`) | 30 | 25 | 23 | +31,2% |
| Đơn IAP (`in_app_purchase`) | 2 | 5 | 5 | −56,2% |
| Tổng đơn ÷ người bấm | 9,5% | 8,8% | 8,1% | +1,4 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: lượt vào paywall tăng nhiều nhưng đơn mua không tăng theo, phần lượt vào tăng thêm chưa chuyển thành đơn trong ngày.
- Đầu phễu: 1.571 người vào paywall (app), +40,0% so với TB 7 ngày; chiếm 14,5% DAU app (TB 7 ngày 10,2%). Bấm nâng cấp (mọi nền tảng) 336 user (−0,2%).
- Nền so sánh bị kéo lên bởi ngày đột biến 05/11, 06/11 (người vào paywall 1.564, 1.580 so với trung vị 986); so với trung vị 7 ngày, hôm nay +59,3%.
- Nguồn của chênh lệch: điểm chạm Trang chủ +376 người so với TB 7 ngày, bằng 84% tổng chênh lệch.
- Tín hiệu trùng thời điểm (chưa phải bằng chứng nhân quả): popup `6af28aec87aa3269c109b532` 508 user bấm so với TB 7 ngày 0,0 (chưa xuất hiện trong 7 ngày trước).
- Giữa phễu (app): xem coupon 151 user (+13,9%), áp coupon 37 user (−4,4%); áp ÷ xem coupon 24,5% (TB 7 ngày 29,2%).
- Cuối phễu: 31 đơn (chuyển khoản + IAP, app) trên 1.571 người vào paywall = 1,97% (TB 7 ngày 2,39%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 1,91% (21 đơn / 1.099 người; TB 7 ngày 2,77%); Android 2,12% (10 đơn / 472 người; TB 7 ngày 1,52%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Đối chiếu lịch popup và thông báo đẩy ngày 10/11 với điểm chạm Trang chủ: xác nhận lượt vào tăng là chiến dịch có chủ đích; nếu chiến dịch còn chạy thì xem lại ưu đãi và nội dung vì đơn chưa tăng theo. | Trang chủ: 878 người so với TB 7 ngày 501,7 (+75,0%); tổng vào paywall +40,0%, tổng đơn app +15,4%. Trùng thời điểm: popup `6af28aec87aa3269c109b532` 508 user bấm so với TB 7 ngày 0,0 (chưa xuất hiện trong 7 ngày trước). | AnhDH (Leader MKT) | Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về quanh 10,2%, hoặc tổng đơn ÷ người vào paywall về ≥ 2,39%. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.663 | −0,3% | −2,1% | 2.215 | −5,1% | −6,0% |
| iOS | 6.780 | +2,6% | +0,9% | 1.108 | +0,5% | −0,6% |
| Android | 4.022 | −3,7% | −6,4% | 659 | −9,8% | −8,9% |
| Web | 861 | −5,8% | −4,4% | 448 | −10,4% | −13,5% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 10/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.571 | 1.122,3 | +40,0% | 100% | 1.099 | 472 | 10.802 | 14,5% (10,2%) |
| Trang chủ | 878 | 501,7 | +75,0% | 55,9% | 569 | 309 | 9.678 | 9,1% (5,1%) |
| Gói từ vựng | 237 | 229,0 | +3,5% | 15,1% | 185 | 52 | 4.248 | 5,6% (5,4%) |
| Không có màn trước (thông báo, liên kết, mở lại app) | 180 | 67,3 | +167,5% | 11,5% | 176 | 4 | — | — |
| Tài khoản | 138 | 145,6 | −5,2% | 8,8% | 90 | 48 | 724 | 19,1% (18,9%) |
| Gia sư AI (Tutor) | 77 | 97,7 | −21,2% | 4,9% | 45 | 32 | 1.826 | 4,2% (4,8%) |
| Từ vựng, từ điển | 70 | 55,9 | +25,3% | 4,5% | 28 | 42 | 5.245 | 1,3% (1,1%) |
| Thông báo | 48 | 21,3 | +125,5% | 3,1% | 34 | 14 | 575 | 8,3% (3,9%) |
| Ngữ pháp | 46 | 34,6 | +33,1% | 2,9% | 43 | 3 | 574 | 8,0% (6,5%) |
| Đọc, tin tức | 46 | 45,6 | +0,9% | 2,9% | 36 | 10 | 1.674 | 2,7% (2,7%) |
| IELTS | 25 | 26,7 | −6,4% | 1,6% | 12 | 13 | 773 | 3,2% (3,0%) |
| Nghe | 22 | 18,7 | +17,6% | 1,4% | 19 | 3 | 363 | 6,1% (5,7%) |
| Video, shorts | 21 | 12,3 | +70,9% | 1,3% | 15 | 6 | 1.163 | 1,8% (1,1%) |
| Bài tập | 11 | 12,7 | −13,5% | 0,7% | 8 | 3 | 297 | 3,7% (4,3%) |
| Màn khác | 52 | 68,3 | −23,8% | 3,3% | 43 | 9 | — | — |

Người vào paywall ÷ DAU app (iOS + Android): 14,5%, TB 7 ngày 10,2%.

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.780 | 1.099 | 16,2% (11,7%) | 21 | 1,91% (2,77%) | 0,31% (0,32%) |
| Android | 4.022 | 472 | 11,7% (7,9%) | 10 | 2,12% (1,52%) | 0,25% (0,12%) |
| App (iOS + Android) | 10.802 | 1.571 | 14,5% (10,2%) | 31 | 1,97% (2,39%) | 0,29% (0,24%) |

CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm.

## 6. Đơn mua theo điểm chạm gốc

| Điểm chạm gốc của đơn mua | Đơn (người) ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| home | 10 | 5,4 | 10 | 0 |
| popup:upgrade_pro | 6 | 4,3 | 4 | 2 |
| unknown | 6 | 1,4 | 1 | 5 |
| account_main | 2 | 1,9 | 1 | 1 |
| popup:6af28aec87aa3269c109b532 | 2 | 0,0 | 2 | 0 |
| vocab | 1 | 0,3 | 1 | 0 |
| popup:explain_interstitial | 1 | 0,4 | 1 | 0 |
| noti:paywall_master | 1 | 0,3 | 0 | 1 |
| tutor | 1 | 0,0 | 0 | 1 |
| popup:tutor_p12 | 1 | 0,1 | 0 | 1 |
| deeplink | 1 | 0,0 | 1 | 0 |
| popup:6aebee4f50a16b6aea073902 | 0 | 0,6 | 0 | 0 |
| paywall_master | 0 | 0,1 | 0 | 0 |
| popup:tutor_p6 | 0 | 0,4 | 0 | 0 |
| vocabpack_detail_study_result | 0 | 0,1 | 0 | 0 |
| dict_compact_meaning | 0 | 0,1 | 0 | 0 |
| popup:tutor_p7 | 0 | 0,3 | 0 | 0 |
| popup:tutor_p1 | 0 | 0,1 | 0 | 0 |
| popup:unlock_ai | 0 | 0,1 | 0 | 0 |

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 237 / 237 | 19 / 17,7 | 2 / 4,0 |
| Android | 82 / 85 | 10 / 4,6 | 0 / 0,6 |

## 8. Cần chú ý

- Điểm chạm Trang chủ tăng: 878 người vào paywall so với TB 7 ngày 501,7 (+75,0%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) tăng: 180 người vào paywall so với TB 7 ngày 67,3 (+167,5%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
