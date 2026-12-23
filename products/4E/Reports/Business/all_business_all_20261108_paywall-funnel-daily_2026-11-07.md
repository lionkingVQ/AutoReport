# BÁO CÁO PHỄU PAYWALL — 4English, 07/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-08
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 06/11 · TB 7 ngày 31/10–06/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Lượt bấm nâng cấp giảm rõ so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 07/11 | 06/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 295 | 335 | 357 | −17,3% |
| Xem coupon | 117 | 160 | 152 | −22,8% |
| Áp coupon | 47 | 50 | 41 | +13,8% |
| Đơn chuyển khoản (`purchase`) | 25 | 25 | 26 | −4,4% |
| Đơn IAP (`in_app_purchase`) | 6 | 6 | 5 | +27,3% |
| Tổng đơn ÷ người bấm | 10,5% | 9,3% | 8,7% | +1,9 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 903 người vào paywall (app), −29,4% so với TB 7 ngày; chiếm 8,6% DAU app (TB 7 ngày 11,4%). Bấm nâng cấp (mọi nền tảng) 295 user (−17,3%).
- Nền so sánh bị kéo lên bởi ngày đột biến 31/10 (người vào paywall 1.814 so với trung vị 1.109); so với trung vị 7 ngày, hôm nay −18,6%.
- Nguồn của chênh lệch: điểm chạm Trang chủ −318 người so với TB 7 ngày, bằng 84% tổng chênh lệch.
- Giữa phễu (app): xem coupon 109 user (−25,3%), áp coupon 43 user (+9,9%); áp ÷ xem coupon 39,4% (TB 7 ngày 26,8%).
- Cuối phễu: 31 đơn (chuyển khoản + IAP, app) trên 903 người vào paywall = 3,43% (TB 7 ngày 2,35%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,82% (24 đơn / 628 người; TB 7 ngày 2,67%); Android 2,55% (7 đơn / 275 người; TB 7 ngày 1,62%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.412 | +1,4% | −5,2% | 2.376 | +11,7% | +2,4% |
| iOS | 6.344 | +0,1% | −6,2% | 1.076 | +3,7% | −1,0% |
| Android | 4.129 | +0,0% | −6,6% | 714 | +6,9% | −5,3% |
| Web | 939 | +18,7% | +9,4% | 586 | +39,2% | +22,3% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 07/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 903 | 1.279,3 | −29,4% | 100% | 628 | 275 | 10.473 | 8,6% (11,4%) |
| Trang chủ | 310 | 627,6 | −50,6% | 34,3% | 209 | 101 | 9.267 | 3,3% (6,2%) |
| Gói từ vựng | 224 | 237,3 | −5,6% | 24,8% | 165 | 59 | 3.791 | 5,9% (5,6%) |
| Tài khoản | 126 | 156,6 | −19,5% | 14,0% | 87 | 39 | 689 | 18,3% (19,5%) |
| Gia sư AI (Tutor) | 125 | 90,3 | +38,4% | 13,8% | 82 | 43 | 2.301 | 5,4% (5,0%) |
| Từ vựng, từ điển | 60 | 61,7 | −2,8% | 6,6% | 27 | 33 | 4.592 | 1,3% (1,1%) |
| Ngữ pháp | 42 | 33,6 | +25,1% | 4,7% | 42 | 0 | 474 | 8,9% (6,2%) |
| Đọc, tin tức | 40 | 46,0 | −13,0% | 4,4% | 31 | 9 | 1.458 | 2,7% (2,6%) |
| IELTS | 28 | 29,3 | −4,4% | 3,1% | 15 | 13 | 959 | 2,9% (3,3%) |
| Không có màn trước (thông báo, liên kết, mở lại app) | 20 | 103,0 | −80,6% | 2,2% | 14 | 6 | — | — |
| Nghe | 20 | 16,9 | +18,6% | 2,2% | 17 | 3 | 298 | 6,7% (5,2%) |
| Thông báo | 18 | 21,7 | −17,1% | 2,0% | 10 | 8 | 489 | 3,7% (3,9%) |
| Bài tập | 13 | 13,4 | −3,2% | 1,4% | 6 | 7 | 264 | 4,9% (4,3%) |
| Video, shorts | 12 | 10,4 | +15,1% | 1,3% | 11 | 1 | 1.085 | 1,1% (1,0%) |
| Màn khác | 66 | 67,4 | −2,1% | 7,3% | 51 | 15 | — | — |

Người vào paywall ÷ DAU app (iOS + Android): 8,6%, TB 7 ngày 11,4%.

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.344 | 628 | 9,9% (13,1%) | 24 | 3,82% (2,67%) | 0,38% (0,35%) |
| Android | 4.129 | 275 | 6,7% (9,0%) | 7 | 2,55% (1,62%) | 0,17% (0,15%) |
| App (iOS + Android) | 10.473 | 903 | 8,6% (11,4%) | 31 | 3,43% (2,35%) | 0,30% (0,27%) |

CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm.

## 6. Đơn mua theo điểm chạm gốc

| Điểm chạm gốc của đơn mua | Đơn (người) ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| home | 11 | 0,7 | 9 | 2 |
| popup:upgrade_pro | 6 | 1,3 | 5 | 1 |
| unknown | 4 | 0,3 | 3 | 1 |
| account_main | 4 | 0,6 | 3 | 1 |
| popup:explain_interstitial | 2 | 0,0 | 2 | 0 |
| vocabpack_detail_study_result | 1 | 0,0 | 1 | 0 |
| dict_compact_meaning | 1 | 0,0 | 1 | 0 |
| popup:tutor_p6 | 1 | 0,1 | 1 | 0 |
| vocab | 1 | 0,1 | 1 | 0 |
| popup:tutor_p7 | 1 | 0,0 | 1 | 0 |
| popup:6aebee4f50a16b6aea073902 | 0 | 0,6 | 0 | 0 |
| paywall_master | 0 | 0,1 | 0 | 0 |
| popup:tutor_p12 | 0 | 0,1 | 0 | 0 |

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 207 / 254 | 18 / 20,0 | 6 / 3,6 |
| Android | 74 / 88 | 7 / 5,3 | 0 / 1,1 |

## 8. Cần chú ý

- Điểm chạm Trang chủ giảm: 310 người vào paywall so với TB 7 ngày 627,6 (−50,6%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) giảm: 20 người vào paywall so với TB 7 ngày 103,0 (−80,6%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
