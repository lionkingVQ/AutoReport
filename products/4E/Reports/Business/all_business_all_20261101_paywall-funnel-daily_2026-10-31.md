# BÁO CÁO PHỄU PAYWALL — 4English, 31/10/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-01
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 30/10 · TB 7 ngày 24/10–30/10 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 31/10 | 30/10 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 352 | 351 | 412 | −14,7% |
| Xem coupon | 179 | 182 | 160 | +11,8% |
| Áp coupon | 49 | 48 | 50 | −1,4% |
| Đơn Purchase (`purchase`) | 36 | 21 | 19 | +86,7% |
| Đơn IAP (`in_app_purchase`) | 5 | 7 | 8 | −34,0% |
| Đơn Purchase ÷ người bấm | 10,2% | 6,0% | 4,7% | +5,6 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 1.784 người vào paywall (app), +24,1% so với TB 7 ngày; chiếm 16,0% DAU app (TB 7 ngày 12,1%). Bấm nâng cấp (mọi nền tảng) 352 user (−14,7%).
- Nguồn của chênh lệch: điểm chạm Trang chủ +305 người so với TB 7 ngày, bằng 88% tổng chênh lệch.
- Giữa phễu (app): xem coupon 169 user (+8,0%), áp coupon 46 user (−3,9%); áp ÷ xem coupon 27,2% (TB 7 ngày 30,6%).
- Cuối phễu: 35 đơn Purchase (app) trên 1.784 người vào paywall = 1,96% (TB 7 ngày 1,30%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 2,47% (29 đơn / 1.175 người; TB 7 ngày 1,42%); Android 0,99% (6 đơn / 609 người; TB 7 ngày 1,06%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 0,99% (6 đơn / 609 người) so với iOS 2,47% (29 đơn / 1.175 người); TB 7 ngày Android 1,06%, iOS 1,42%. | KhanhTD (PM 4E) | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 40%). |
| 2 | P3 | Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `purchase` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm. | GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 12.054 | −2,2% | −3,7% | 2.367 | −4,4% | −0,9% |
| iOS | 6.649 | −1,7% | −6,9% | 1.037 | 0,0% | −10,0% |
| Android | 4.532 | +0,5% | −4,4% | 787 | +4,9% | −1,5% |
| Web | 873 | −17,6% | +39,0% | 543 | −21,2% | +24,4% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 31/10 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.784 | 1.437,1 | +24,1% | 100% | 1.175 | 609 |
| Trang chủ | 1.041 | 736,3 | +41,4% | 58,4% | 621 | 420 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 259 | 200,1 | +29,4% | 14,5% | 253 | 6 |
| Gói từ vựng | 244 | 218,0 | +11,9% | 13,7% | 158 | 86 |
| Tài khoản | 131 | 70,9 | +84,9% | 7,3% | 94 | 37 |
| Gia sư AI (Tutor) | 89 | 110,7 | −19,6% | 5,0% | 60 | 29 |
| Từ vựng, từ điển | 77 | 80,1 | −3,9% | 4,3% | 26 | 51 |
| Đọc, tin tức | 43 | 34,4 | +24,9% | 2,4% | 25 | 18 |
| IELTS | 34 | 23,9 | +42,5% | 1,9% | 17 | 17 |
| Ngữ pháp | 33 | 46,9 | −29,6% | 1,8% | 33 | 0 |
| Thông báo | 28 | 13,3 | +110,8% | 1,6% | 24 | 4 |
| Nghe | 24 | 33,7 | −28,8% | 1,3% | 23 | 1 |
| Bài tập | 16 | 27,3 | −41,4% | 0,9% | 10 | 6 |
| Video, shorts | 9 | 12,1 | −25,9% | 0,5% | 7 | 2 |
| Màn khác | 61 | 58,4 | +4,4% | 3,4% | 38 | 23 |

Người vào paywall ÷ DAU app (iOS + Android): 16,0%, TB 7 ngày 12,1%.

## 5. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 249 / 267 | 29 / 13,9 | 2 / 7,0 |
| Android | 90 / 136 | 6 / 4,9 | 3 / 0,6 |

## 6. Cần chú ý

- Android bấm nâng cấp giảm 34%: 90 so với TB 7 ngày 136.
- Điểm chạm Trang chủ tăng: 1.041 người vào paywall so với TB 7 ngày 736,3 (+41,4%).
- Điểm chạm Tài khoản tăng: 131 người vào paywall so với TB 7 ngày 70,9 (+84,9%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `purchase` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._
