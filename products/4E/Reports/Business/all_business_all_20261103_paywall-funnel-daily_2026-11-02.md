# BÁO CÁO PHỄU PAYWALL — 4English, 02/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 01/11 · TB 7 ngày 26/10–01/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 02/11 | 01/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 358 | 405 | 406 | −11,7% |
| Xem coupon | 134 | 155 | 169 | −20,6% |
| Áp coupon | 40 | 46 | 51 | −21,3% |
| Đơn Purchase (`purchase`) | 30 | 21 | 22 | +37,3% |
| Đơn IAP (`in_app_purchase`) | 6 | 4 | 6 | −4,5% |
| Đơn Purchase ÷ người bấm | 8,4% | 5,2% | 5,4% | +3,0 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 1.017 người vào paywall (app), −30,6% so với TB 7 ngày; chiếm 9,1% DAU app (TB 7 ngày 12,6%). Bấm nâng cấp (mọi nền tảng) 358 user (−11,7%).
- Nguồn của chênh lệch: điểm chạm Trang chủ −409 người so với TB 7 ngày, bằng 91% tổng chênh lệch.
- Giữa phễu (app): xem coupon 132 user (−19,2%), áp coupon 39 user (−19,7%); áp ÷ xem coupon 29,5% (TB 7 ngày 29,7%).
- Cuối phễu: 29 đơn Purchase (app) trên 1.017 người vào paywall = 2,85% (TB 7 ngày 1,45%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 2,91% (21 đơn / 722 người; TB 7 ngày 1,65%); Android 2,71% (8 đơn / 295 người; TB 7 ngày 1,03%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Trang chủ. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Trang chủ 386 so với TB 7 ngày 794,7 (−51,4%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |
| 2 | P3 | Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `purchase` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm. | GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 12.099 | +2,4% | −3,2% | 2.305 | −8,3% | −7,2% |
| iOS | 6.801 | +6,5% | −2,7% | 1.082 | −1,5% | −3,3% |
| Android | 4.431 | −4,3% | −4,6% | 760 | −20,1% | −3,3% |
| Web | 867 | +9,1% | +0,1% | 463 | 0,0% | −20,2% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 02/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.017 | 1.466,0 | −30,6% | 100% | 722 | 295 |
| Trang chủ | 386 | 794,7 | −51,4% | 38,0% | 259 | 127 |
| Gói từ vựng | 256 | 223,6 | +14,5% | 25,2% | 195 | 61 |
| Tài khoản | 178 | 92,4 | +92,6% | 17,5% | 121 | 57 |
| Gia sư AI (Tutor) | 88 | 98,7 | −10,9% | 8,7% | 69 | 19 |
| Từ vựng, từ điển | 60 | 77,7 | −22,8% | 5,9% | 24 | 36 |
| Đọc, tin tức | 40 | 37,9 | +5,7% | 3,9% | 28 | 12 |
| IELTS | 35 | 29,6 | +18,4% | 3,4% | 19 | 16 |
| Ngữ pháp | 34 | 41,9 | −18,8% | 3,3% | 34 | 0 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 19 | 177,4 | −89,3% | 1,9% | 12 | 7 |
| Bài tập | 19 | 19,3 | −1,5% | 1,9% | 9 | 10 |
| Nghe | 12 | 24,9 | −51,7% | 1,2% | 12 | 0 |
| Thông báo | 11 | 18,3 | −39,8% | 1,1% | 5 | 6 |
| Video, shorts | 9 | 12,1 | −25,9% | 0,9% | 7 | 2 |
| Màn khác | 62 | 57,4 | +8,0% | 6,1% | 50 | 12 |

Người vào paywall ÷ DAU app (iOS + Android): 9,1%, TB 7 ngày 12,6%.

## 5. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 251 / 268 | 21 / 16,4 | 5 / 5,3 |
| Android | 92 / 124 | 8 / 4,9 | 1 / 1,0 |

## 6. Cần chú ý

- Điểm chạm Trang chủ giảm: 386 người vào paywall so với TB 7 ngày 794,7 (−51,4%).
- Điểm chạm Tài khoản tăng: 178 người vào paywall so với TB 7 ngày 92,4 (+92,6%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) giảm: 19 người vào paywall so với TB 7 ngày 177,4 (−89,3%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `purchase` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._
