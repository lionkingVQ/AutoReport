# BÁO CÁO PHỄU PAYWALL — 4English, 01/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-02
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 31/10 · TB 7 ngày 25/10–31/10 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 01/11 | 31/10 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 400 | 356 | 410 | −2,5% |
| Xem coupon | 155 | 182 | 169 | −8,1% |
| Áp coupon | 46 | 49 | 51 | −9,0% |
| Đơn Purchase (`purchase`) | 21 | 36 | 21 | −1,3% |
| Đơn IAP (`in_app_purchase`) | 4 | 5 | 7 | −46,2% |
| Đơn Purchase ÷ người bấm | 5,2% | 10,1% | 5,2% | +0,1 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 1.095 người vào paywall (app), −28,3% so với TB 7 ngày; chiếm 10,1% DAU app (TB 7 ngày 12,9%). Bấm nâng cấp (mọi nền tảng) 400 user (−2,5%).
- Nguồn của chênh lệch: điểm chạm Trang chủ −342 người so với TB 7 ngày, bằng 79% tổng chênh lệch.
- Giữa phễu (app): xem coupon 153 user (−6,4%), áp coupon 46 user (−4,7%); áp ÷ xem coupon 30,1% (TB 7 ngày 29,5%).
- Cuối phễu: 21 đơn Purchase (app) trên 1.095 người vào paywall = 1,92% (TB 7 ngày 1,35%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 1,87% (14 đơn / 747 người; TB 7 ngày 1,51%); Android 2,01% (7 đơn / 348 người; TB 7 ngày 1,01%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Trang chủ. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Trang chủ 475 so với TB 7 ngày 816,7 (−41,8%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |
| 2 | P3 | Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `purchase` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm. | GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.663 | −4,4% | −7,2% | 2.498 | +5,0% | +2,9% |
| iOS | 6.347 | −5,3% | −10,7% | 1.091 | +4,5% | −3,8% |
| Android | 4.521 | −2,4% | −4,0% | 944 | +19,3% | +21,2% |
| Web | 795 | −8,9% | +5,6% | 463 | −14,7% | −9,9% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 01/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.095 | 1.527,3 | −28,3% | 100% | 747 | 348 |
| Trang chủ | 475 | 816,7 | −41,8% | 43,4% | 328 | 147 |
| Gói từ vựng | 248 | 222,4 | +11,5% | 22,6% | 168 | 80 |
| Tài khoản | 158 | 80,1 | +97,1% | 14,4% | 108 | 50 |
| Gia sư AI (Tutor) | 106 | 106,0 | 0,0% | 9,7% | 77 | 29 |
| Từ vựng, từ điển | 76 | 79,4 | −4,3% | 6,9% | 25 | 51 |
| Đọc, tin tức | 44 | 35,7 | +23,2% | 4,0% | 29 | 15 |
| Ngữ pháp | 38 | 44,4 | −14,5% | 3,5% | 38 | 0 |
| IELTS | 27 | 28,3 | −4,5% | 2,5% | 15 | 12 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 17 | 220,0 | −92,3% | 1,6% | 14 | 3 |
| Nghe | 13 | 29,3 | −55,6% | 1,2% | 10 | 3 |
| Thông báo | 13 | 17,0 | −23,5% | 1,2% | 10 | 3 |
| Bài tập | 12 | 23,4 | −48,8% | 1,1% | 5 | 7 |
| Video, shorts | 9 | 12,4 | −27,6% | 0,8% | 6 | 3 |
| Màn khác | 71 | 57,7 | +23,0% | 6,5% | 51 | 20 |

Người vào paywall ÷ DAU app (iOS + Android): 10,1%, TB 7 ngày 12,9%.

## 5. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 295 / 265 | 14 / 15,6 | 3 / 6,6 |
| Android | 90 / 134 | 7 / 5,0 | 1 / 0,9 |

## 6. Cần chú ý

- Android bấm nâng cấp giảm 33%: 90 so với TB 7 ngày 134.
- Điểm chạm Trang chủ giảm: 475 người vào paywall so với TB 7 ngày 816,7 (−41,8%).
- Điểm chạm Tài khoản tăng: 158 người vào paywall so với TB 7 ngày 80,1 (+97,1%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `purchase` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._
