# BÁO CÁO PHỄU PAYWALL — 4English, 03/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-04
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 02/11 · TB 7 ngày 27/10–02/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 03/11 | 02/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 361 | 360 | 395 | −8,7% |
| Xem coupon | 134 | 134 | 167 | −19,6% |
| Áp coupon | 37 | 40 | 51 | −26,8% |
| Đơn chuyển khoản (`purchase`) | 24 | 30 | 24 | +1,2% |
| Đơn IAP (`in_app_purchase`) | 3 | 6 | 7 | −55,3% |
| Tổng đơn ÷ người bấm | 7,5% | 10,0% | 7,7% | −0,2 điểm % |

## 1. Cập nhật event tracking (đọc lại sheet trước khi làm báo cáo)

- Sheet event tracking sửa lần cuối 04/11/2026 11:26 (phiên bản 1122); không đổi so với lần đọc trước.
- Ghi chú trong sheet từ vài ngày gần đây (event liên quan phễu):
  - `purchase`, `screen_view`, `popup_show` (03/11): Thêm 03/11/2026 — KB-21259 (iOS), KB-21262 (Android). Spec: dev-handover/PAYWALL_ENTRY_SOURCE_PURCHA…
  - `vocab_practice_end` (02/11): Đề xuất 2026-11-02 — KB-20539 (nhánh feature/KB-20539-tutor-vocab-practice). Spec: 4english-docs/AI Tutor/AI Tutor — Bà…
  - `home_invite_view`, `home_invite_tap`, `home_invite_close` (29/10): Đề xuất 2026-10-29 — Bubble mời thử mode (Phiên 2→6 · Home), handoff design_hando…
  - `live_activity_start`, `live_activity_tap`, `live_activity_end`, `live_activity_blocked` (29/10): Đề xuất 2026-10-29 — Live Activity nhắc ôn tập (chỉ…

## 2. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 968 người vào paywall (app), −33,1% so với TB 7 ngày; chiếm 8,5% DAU app (TB 7 ngày 12,5%). Bấm nâng cấp (mọi nền tảng) 361 user (−8,7%).
- Nền so sánh bị kéo lên bởi ngày đột biến 29/10, 30/10, 31/10 (người vào paywall 2.247, 1.893, 1.814 so với trung vị 1.109); so với trung vị 7 ngày, hôm nay −12,7%.
- Giữa phễu (app): xem coupon 131 user (−18,6%), áp coupon 37 user (−23,1%); áp ÷ xem coupon 28,2% (TB 7 ngày 29,9%).
- Cuối phễu: 27 đơn (chuyển khoản + IAP, app) trên 968 người vào paywall = 2,79% (TB 7 ngày 2,06%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,27% (23 đơn / 703 người; TB 7 ngày 2,36%); Android 1,51% (4 đơn / 265 người; TB 7 ngày 1,43%).

## 3. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 1,51% (4 đơn / 265 người) so với iOS 3,27% (23 đơn / 703 người); TB 7 ngày Android 1,43%, iOS 2,36%. | KhanhTD (PM 4E) | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 46%). |
| 2 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Từ vựng, từ điển. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Từ vựng, từ điển 43 so với trung vị 7 ngày 76,0 (−43,4%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |
| 3 | P3 | Xác nhận ngày phát hành bản app gửi tham số `entry_source` (điểm chạm gốc của đơn mua) theo khai báo mới trong sheet event tracking; từ bản đó báo cáo tự có đơn mua theo điểm chạm. | Chưa có sự kiện nào mang `entry_source` trên GA4 tới ngày báo cáo, nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Báo cáo đầu tiên sau phát hành có bảng đơn mua theo điểm chạm gốc. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 4. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 12.263 | +0,3% | −1,7% | 2.223 | −3,9% | −9,7% |
| iOS | 7.040 | +2,7% | +1,3% | 1.102 | +1,7% | −0,9% |
| Android | 4.365 | −3,2% | −5,6% | 679 | −11,5% | −13,6% |
| Web | 858 | −1,0% | −4,7% | 442 | −4,5% | −21,7% |

## 5. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 03/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 968 | 1.446,1 | −33,1% | 100% | 703 | 265 |
| Trang chủ | 377 | 779,4 | −51,6% | 38,9% | 285 | 92 |
| Gói từ vựng | 229 | 225,6 | +1,5% | 23,7% | 168 | 61 |
| Tài khoản | 158 | 110,0 | +43,6% | 16,3% | 110 | 48 |
| Gia sư AI (Tutor) | 92 | 88,1 | +4,4% | 9,5% | 64 | 28 |
| Đọc, tin tức | 49 | 38,0 | +28,9% | 5,1% | 34 | 15 |
| Từ vựng, từ điển | 43 | 74,0 | −41,9% | 4,4% | 11 | 32 |
| Ngữ pháp | 40 | 40,9 | −2,1% | 4,1% | 39 | 1 |
| IELTS | 28 | 29,6 | −5,3% | 2,9% | 17 | 11 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 21 | 169,4 | −87,6% | 2,2% | 18 | 3 |
| Nghe | 18 | 22,1 | −18,7% | 1,9% | 15 | 3 |
| Thông báo | 16 | 18,6 | −13,8% | 1,7% | 9 | 7 |
| Bài tập | 14 | 17,9 | −21,6% | 1,4% | 11 | 3 |
| Video, shorts | 10 | 10,4 | −4,1% | 1,0% | 9 | 1 |
| Màn khác | 67 | 59,7 | +12,2% | 6,9% | 50 | 17 |

Người vào paywall ÷ DAU app (iOS + Android): 8,5%, TB 7 ngày 12,5%.

## 6. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 270 / 266 | 21 / 17,7 | 2 / 5,6 |
| Android | 74 / 113 | 3 / 5,4 | 1 / 1,1 |

## 7. Cần chú ý

- Android bấm nâng cấp giảm 35%: 74 so với TB 7 ngày 113.
- Điểm chạm Trang chủ giảm: 377 người vào paywall so với TB 7 ngày 779,4 (−51,6%).
- Điểm chạm Tài khoản tăng: 158 người vào paywall so với TB 7 ngày 110,0 (+43,6%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics._
