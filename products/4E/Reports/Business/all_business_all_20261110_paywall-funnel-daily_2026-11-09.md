# BÁO CÁO PHỄU PAYWALL — 4English, 09/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 08/11 · TB 7 ngày 02/11–08/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 09/11 | 08/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 332 | 342 | 339 | −2,2% |
| Xem coupon | 141 | 129 | 139 | +1,6% |
| Áp coupon | 47 | 44 | 41 | +15,4% |
| Đơn chuyển khoản (`purchase`) | 25 | 14 | 24 | +6,1% |
| Đơn IAP (`in_app_purchase`) | 5 | 3 | 5 | +6,1% |
| Tổng đơn ÷ người bấm | 9,0% | 5,0% | 8,3% | +0,7 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 910 người vào paywall (app), −19,9% so với TB 7 ngày; chiếm 8,6% DAU app (TB 7 ngày 10,2%). Bấm nâng cấp (mọi nền tảng) 332 user (−2,2%).
- Nền so sánh bị kéo lên bởi ngày đột biến 05/11, 06/11 (người vào paywall 1.564, 1.580 so với trung vị 994); so với trung vị 7 ngày, hôm nay −8,5%.
- Giữa phễu (app): xem coupon 129 user (−3,0%), áp coupon 43 user (+12,7%); áp ÷ xem coupon 33,3% (TB 7 ngày 28,7%).
- Cuối phễu: 30 đơn (chuyển khoản + IAP, app) trên 910 người vào paywall = 3,30% (TB 7 ngày 2,43%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,56% (23 đơn / 646 người; TB 7 ngày 2,79%); Android 2,65% (7 đơn / 264 người; TB 7 ngày 1,59%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.554 | −4,9% | −3,7% | 2.316 | −15,3% | −1,6% |
| iOS | 6.570 | −1,6% | −2,8% | 1.092 | −11,7% | −1,9% |
| Android | 4.070 | −9,4% | −6,3% | 724 | −13,9% | −0,6% |
| Web | 914 | −6,5% | +2,3% | 500 | −23,8% | −2,5% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 09/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 910 | 1.136,0 | −19,9% | 100% | 646 | 264 | 10.640 | 8,6% (10,2%) |
| Trang chủ | 356 | 505,1 | −29,5% | 39,1% | 232 | 124 | 9.554 | 3,7% (5,1%) |
| Gói từ vựng | 235 | 232,0 | +1,3% | 25,8% | 185 | 50 | 4.285 | 5,5% (5,5%) |
| Tài khoản | 119 | 154,1 | −22,8% | 13,1% | 90 | 29 | 708 | 16,8% (19,6%) |
| Gia sư AI (Tutor) | 90 | 97,0 | −7,2% | 9,9% | 67 | 23 | 2.433 | 3,7% (4,9%) |
| Từ vựng, từ điển | 56 | 56,4 | −0,8% | 6,2% | 21 | 35 | 5.337 | 1,0% (1,1%) |
| Đọc, tin tức | 40 | 45,6 | −12,2% | 4,4% | 30 | 10 | 1.683 | 2,4% (2,6%) |
| Ngữ pháp | 25 | 36,0 | −30,6% | 2,7% | 25 | 0 | 531 | 4,7% (6,8%) |
| Nghe | 22 | 17,3 | +27,3% | 2,4% | 22 | 0 | 346 | 6,4% (5,3%) |
| Thông báo | 20 | 19,6 | +2,2% | 2,2% | 11 | 9 | 532 | 3,8% (3,5%) |
| Không có màn trước (thông báo, liên kết, mở lại app) | 18 | 67,3 | −73,2% | 2,0% | 13 | 5 | — | — |
| IELTS | 18 | 29,0 | −37,9% | 2,0% | 11 | 7 | 779 | 2,3% (3,1%) |
| Bài tập | 15 | 13,3 | +12,9% | 1,6% | 11 | 4 | 308 | 4,9% (4,5%) |
| Video, shorts | 12 | 11,9 | +1,2% | 1,3% | 10 | 2 | 1.182 | 1,0% (1,1%) |
| Màn khác | 59 | 68,6 | −14,0% | 6,5% | 47 | 12 | — | — |

Người vào paywall ÷ DAU app (iOS + Android): 8,6%, TB 7 ngày 10,2%.

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.570 | 646 | 9,8% (11,8%) | 23 | 3,56% (2,79%) | 0,35% (0,33%) |
| Android | 4.070 | 264 | 6,5% (7,9%) | 7 | 2,65% (1,59%) | 0,17% (0,12%) |
| App (iOS + Android) | 10.640 | 910 | 8,6% (10,2%) | 30 | 3,30% (2,43%) | 0,28% (0,25%) |

CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm.

## 6. Đơn mua theo điểm chạm gốc

| Điểm chạm gốc của đơn mua | Đơn (người) ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| home | 12 | 3,7 | 10 | 2 |
| popup:upgrade_pro | 11 | 2,7 | 9 | 2 |
| account_main | 3 | 1,4 | 2 | 1 |
| unknown | 2 | 1,1 | 2 | 0 |
| noti:paywall_master | 1 | 0,1 | 0 | 1 |
| popup:tutor_p1 | 1 | 0,0 | 1 | 0 |
| popup:unlock_ai | 1 | 0,0 | 1 | 0 |
| popup:6aebee4f50a16b6aea073902 | 0 | 0,6 | 0 | 0 |
| paywall_master | 0 | 0,1 | 0 | 0 |
| popup:tutor_p6 | 0 | 0,4 | 0 | 0 |
| vocab | 0 | 0,3 | 0 | 0 |
| popup:explain_interstitial | 0 | 0,4 | 0 | 0 |
| vocabpack_detail_study_result | 0 | 0,1 | 0 | 0 |
| dict_compact_meaning | 0 | 0,1 | 0 | 0 |
| popup:tutor_p12 | 0 | 0,1 | 0 | 0 |
| popup:tutor_p7 | 0 | 0,3 | 0 | 0 |

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 227 / 241 | 19 / 18,0 | 4 / 4,1 |
| Android | 94 / 84 | 6 / 4,9 | 1 / 0,6 |

## 8. Cần chú ý

- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) giảm: 18 người vào paywall so với TB 7 ngày 67,3 (−73,2%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
