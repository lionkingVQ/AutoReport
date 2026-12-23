# BÁO CÁO PHỄU PAYWALL — 4English, 04/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-05
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 03/11 · TB 7 ngày 28/10–03/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Lượt bấm nâng cấp giảm rõ so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 04/11 | 03/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 311 | 370 | 391 | −20,5% |
| Xem coupon | 130 | 135 | 166 | −21,5% |
| Áp coupon | 37 | 37 | 49 | −24,7% |
| Đơn chuyển khoản (`purchase`) | 21 | 24 | 24 | −13,0% |
| Đơn IAP (`in_app_purchase`) | 8 | 3 | 6 | +30,2% |
| Tổng đơn ÷ người bấm | 9,3% | 7,3% | 7,7% | +1,6 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 882 người vào paywall (app), −39,2% so với TB 7 ngày; chiếm 7,9% DAU app (TB 7 ngày 12,6%). Bấm nâng cấp (mọi nền tảng) 311 user (−20,5%).
- Nền so sánh bị kéo lên bởi ngày đột biến 29/10, 30/10, 31/10 (người vào paywall 2.247, 1.893, 1.814 so với trung vị 1.109); so với trung vị 7 ngày, hôm nay −20,5%.
- Nguồn của chênh lệch: điểm chạm Trang chủ −455 người so với TB 7 ngày, bằng 80% tổng chênh lệch.
- Giữa phễu (app): xem coupon 118 user (−26,2%), áp coupon 30 user (−36,2%); áp ÷ xem coupon 25,4% (TB 7 ngày 29,4%).
- Cuối phễu: 26 đơn (chuyển khoản + IAP, app) trên 882 người vào paywall = 2,95% (TB 7 ngày 2,05%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,19% (21 đơn / 658 người; TB 7 ngày 2,35%); Android 2,23% (5 đơn / 224 người; TB 7 ngày 1,40%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Trang chủ. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Trang chủ 317 so với trung vị 7 ngày 547,0 (−42,0%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 12.081 | −2,6% | −2,9% | 2.289 | +2,3% | −5,8% |
| iOS | 6.996 | −1,3% | +0,9% | 1.111 | +0,1% | +0,3% |
| Android | 4.208 | −5,6% | −8,7% | 699 | +2,0% | −10,5% |
| Web | 877 | +2,2% | −2,6% | 479 | +8,4% | −11,6% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 04/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 882 | 1.450,0 | −39,2% | 100% | 658 | 224 | 11.204 | 7,9% (12,6%) |
| Trang chủ | 317 | 772,0 | −58,9% | 35,9% | 229 | 88 | 10.152 | 3,1% (7,3%) |
| Gói từ vựng | 233 | 227,9 | +2,3% | 26,4% | 182 | 51 | 4.471 | 5,2% (5,3%) |
| Tài khoản | 136 | 124,6 | +9,2% | 15,4% | 98 | 38 | 765 | 17,8% (15,1%) |
| Gia sư AI (Tutor) | 77 | 89,0 | −13,5% | 8,7% | 61 | 16 | 1.694 | 4,5% (5,0%) |
| Từ vựng, từ điển | 47 | 70,4 | −33,3% | 5,3% | 23 | 24 | 5.484 | 0,9% (1,3%) |
| Đọc, tin tức | 44 | 41,1 | +6,9% | 5,0% | 35 | 9 | 1.799 | 2,4% (2,2%) |
| Ngữ pháp | 31 | 38,7 | −19,9% | 3,5% | 31 | 0 | 527 | 5,9% (6,8%) |
| IELTS | 27 | 29,9 | −9,6% | 3,1% | 17 | 10 | 891 | 3,0% (3,2%) |
| Không có màn trước (thông báo, liên kết, mở lại app) | 21 | 168,9 | −87,6% | 2,4% | 19 | 2 | — | — |
| Nghe | 13 | 20,0 | −35,0% | 1,5% | 11 | 2 | 306 | 4,2% (6,1%) |
| Thông báo | 10 | 20,1 | −50,4% | 1,1% | 8 | 2 | 551 | 1,8% (3,8%) |
| Bài tập | 9 | 17,3 | −47,9% | 1,0% | 5 | 4 | 317 | 2,8% (5,2%) |
| Video, shorts | 8 | 10,4 | −23,3% | 0,9% | 7 | 1 | 1.003 | 0,8% (1,1%) |
| Màn khác | 64 | 60,7 | +5,4% | 7,3% | 44 | 20 | — | — |

Người vào paywall ÷ DAU app (iOS + Android): 7,9%, TB 7 ngày 12,6%.

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.996 | 658 | 9,4% (14,3%) | 21 | 3,19% (2,35%) | 0,30% (0,34%) |
| Android | 4.208 | 224 | 5,3% (10,0%) | 5 | 2,23% (1,40%) | 0,12% (0,14%) |
| App (iOS + Android) | 11.204 | 882 | 7,9% (12,6%) | 26 | 2,95% (2,05%) | 0,23% (0,26%) |

CR vào paywall = người vào paywall ÷ người dùng (DAU, hoặc người mở các màn thuộc điểm chạm đó, cùng ngày). CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm chưa tính được vì GA4 chưa gắn đơn mua với điểm chạm.

## 6. Đơn mua theo điểm chạm gốc

| Điểm chạm gốc của đơn mua | Đơn (người) ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| account_main | 1 | 0,0 | 0 | 1 |

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 221 / 267 | 13 / 18,4 | 8 / 4,9 |
| Android | 75 / 108 | 5 / 5,1 | 0 / 1,3 |

## 8. Cần chú ý

- Android bấm nâng cấp giảm 31%: 75 so với TB 7 ngày 108.
- Điểm chạm Trang chủ giảm: 317 người vào paywall so với TB 7 ngày 772,0 (−58,9%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) giảm: 21 người vào paywall so với TB 7 ngày 168,9 (−87,6%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
