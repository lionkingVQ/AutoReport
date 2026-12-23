# BÁO CÁO PHỄU PAYWALL — 4English, 11/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-12
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 10/11 · TB 7 ngày 04/11–10/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 11/11 | 10/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 304 | 336 | 332 | −8,3% |
| Xem coupon | 126 | 158 | 143 | −11,9% |
| Áp coupon | 40 | 38 | 42 | −4,4% |
| Đơn chuyển khoản (`purchase`) | 32 | 30 | 24 | +34,9% |
| Đơn IAP (`in_app_purchase`) | 8 | 2 | 4 | +80,6% |
| Tổng đơn ÷ người bấm | 13,2% | 9,5% | 8,5% | +4,7 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 1.561 người vào paywall (app), +41,6% so với TB 7 ngày; chiếm 14,6% DAU app (TB 7 ngày 10,1%). Bấm nâng cấp (mọi nền tảng) 304 user (−8,3%).
- Nền so sánh bị kéo lên bởi ngày đột biến 05/11, 06/11, 10/11 (người vào paywall 1.564, 1.581, 1.571 so với trung vị 995); so với trung vị 7 ngày, hôm nay +56,9%.
- Nguồn của chênh lệch: điểm chạm Popup chiến dịch (admin) `6af28aec87aa3269c109b532` +463 người so với TB 7 ngày, bằng 101% tổng chênh lệch.
- Giữa phễu (app): xem coupon 122 user (−9,8%), áp coupon 38 user (−1,8%); áp ÷ xem coupon 31,1% (TB 7 ngày 28,6%).
- Cuối phễu: 38 đơn (chuyển khoản + IAP, app) trên 1.561 người vào paywall = 2,43% (TB 7 ngày 2,49%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,14% (34 đơn / 1.082 người; TB 7 ngày 2,55%); Android 0,84% (4 đơn / 479 người; TB 7 ngày 1,63%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 0,84% (4 đơn / 479 người) so với iOS 3,14% (34 đơn / 1.082 người); TB 7 ngày Android 1,63%, iOS 2,55%. | KhanhTD (PM 4E) | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 27%). |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.562 | −0,9% | −2,0% | 2.369 | +7,0% | +0,7% |
| iOS | 6.584 | −2,9% | −1,3% | 1.201 | +8,4% | +7,8% |
| Android | 4.118 | +2,4% | −2,7% | 717 | +8,8% | −0,3% |
| Web | 860 | −0,1% | −4,5% | 451 | +0,7% | −13,1% |

## 4. Điểm chạm vào paywall

| Điểm chạm (`entry_source`) | Người 11/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) | Đơn (người) | CR ra đơn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.561 | 1.102,2 | +41,6% | 100% | 1.082 | 479 | 10.702 | 14,6% (10,1%) | 37 | 2,37% |
| Popup chiến dịch (admin) `6af28aec87aa3269c109b532` | 586 | 123,0 | +376,4% | 37,5% | 408 | 178 | — | — | 8 | 1,37% |
| Popup `upgrade_pro` | 327 | 303,2 | +7,8% | 20,9% | 217 | 110 | — | — | 7 | 2,14% |
| Màn home (`home`) | 296 | 315,0 | −6,0% | 19,0% | 208 | 88 | 9.563 | 3,1% (3,2%) | 10 | 3,38% |
| Thông báo đẩy `paywall_master` | 178 | 94,8 | +87,9% | 11,4% | 124 | 54 | — | — | 0 | 0,00% |
| Màn chính của Tài khoản (`account_main`) | 129 | 130,0 | −0,8% | 8,3% | 93 | 36 | 691 | 18,7% (17,7%) | 2 | 1,55% |
| Popup `explain_interstitial` | 106 | 96,5 | +9,8% | 6,8% | 106 | 0 | — | — | 1 | 0,94% |
| Màn AI Tutor (`tutor`) | 46 | 73,5 | −37,4% | 2,9% | 25 | 21 | 1.603 | 2,9% (3,2%) | 2 | 4,35% |
| Liên kết mở app (deeplink) | 43 | 8,2 | +421,2% | 2,8% | 43 | 0 | — | — | 1 | 2,33% |
| Mở sheet Nhiệm vụ hôm nay (`mission_sheet`) | 17 | 0,0 | — | 1,1% | 13 | 4 | 571 | 3,0% (0,0%) | 0 | 0,00% |
| Popup `tutor_p7`: giữa bài | 16 | 15,8 | +1,6% | 1,0% | 11 | 5 | — | — | 0 | 0,00% |
| Màn Ngân hàng đề IELTS (`ielts_home`) | 16 | 15,0 | +6,7% | 1,0% | 15 | 1 | 749 | 2,1% (1,7%) | 0 | 0,00% |
| Popup `HOME` | 13 | 1,0 | +1.200,0% | 0,8% | 13 | 0 | — | — | 0 | 0,00% |
| Không xác định nguồn (unknown) | 9 | 5,0 | +80,0% | 0,6% | 7 | 2 | — | — | 5 | 55,56% |
| Màn Speak từ main menu (`speak`) | 8 | 10,8 | −25,6% | 0,5% | 6 | 2 | 380 | 2,1% (2,7%) | 0 | 0,00% |
| Popup `tutor_p6`: hết trial nói trước bài | 6 | 13,0 | −53,8% | 0,4% | 4 | 2 | — | — | 0 | 0,00% |
| Các điểm chạm khác (53) | 56 | 77,2 | −27,5% | 3,6% | 29 | 27 | — | — | 1 | 1,79% |
| Chưa gửi entry_source (bản app cũ) | 65 | 60,5 | +7,4% | 4,2% | 19 | 46 | — | — | 0 | — |

Điểm chạm theo file event tracking: tham số `entry_source` gửi kèm màn paywall = nơi người dùng bấm mở paywall (tên theo tab event (cột Trigger của dòng screen_view, định nghĩa popup_id); `popup:<mã>` nếu mở từ popup; `noti:<loại>` nếu từ thông báo đẩy; deeplink; unknown), giữ nguyên suốt phiên mua. Người dùng màn = người mở màn có cùng tên trong ngày (mẫu số CR vào paywall; popup, thông báo, deeplink không có mẫu số). Đơn (người) = người thấy popup mua thành công (`success_buy`) mang cùng `entry_source`, gồm cả IAP lẫn chuyển khoản; CR ra đơn = Đơn ÷ người vào paywall từ điểm chạm đó. Một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Người vào paywall ÷ DAU app (iOS + Android): 14,6%, TB 7 ngày 10,1%. Độ phủ `entry_source` ngày báo cáo: 95,8% người vào paywall. TB 7 ngày của từng điểm chạm chỉ tính các ngày có độ phủ đủ: 07/11–10/11 (4 ngày).

## 5. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.584 | 1.082 | 16,4% (12,6%) | 34 | 3,14% (2,55%) | 0,52% (0,32%) |
| Android | 4.118 | 479 | 11,6% (8,7%) | 4 | 0,84% (1,63%) | 0,10% (0,14%) |
| App (iOS + Android) | 10.702 | 1.561 | 14,6% (11,1%) | 38 | 2,43% (2,27%) | 0,36% (0,25%) |

CR vào paywall = người vào paywall ÷ DAU cùng ngày. CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm nằm ở bảng điểm chạm.

## 6. Cơ cấu gói mua theo SKU

| Gói | Đơn ngày báo cáo | Tỷ trọng | TB 7 ngày | Tỷ trọng TB 7 ngày | iOS | Android | Web | Chuyển khoản | IAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng đơn | 40 | 100,0% | 28,1 | 100,0% | 34 | 4 | 2 | 32 | 8 |
| Master 1 năm | 16 | 40,0% | 13,1 | 46,7% | 14 | 2 | 0 | 12 | 4 |
| Pro Lifetime | 16 | 40,0% | 9,9 | 35,0% | 12 | 2 | 2 | 14 | 2 |
| Pro 1 năm | 5 | 12,5% | 2,6 | 9,1% | 5 | 0 | 0 | 4 | 1 |
| Pro 3 tháng | 3 | 7,5% | 1,9 | 6,6% | 3 | 0 | 0 | 2 | 1 |
| Master 3 tháng | 0 | 0,0% | 0,6 | 2,0% | 0 | 0 | 0 | 0 | 0 |
| Gói khác | 0 | 0,0% | 0,1 | 0,5% | 0 | 0 | 0 | 0 | 0 |

**Chi tiết SKU (ngày báo cáo):**

| SKU | Gói | Đơn ngày báo cáo | Tỷ trọng | TB 7 ngày | iOS | Android | Web | Chuyển khoản | IAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng đơn |  | 40 | 100,0% | 28,1 | 34 | 4 | 2 | 32 | 8 |
| 4e_i_lifetime_65 | Pro Lifetime | 12 | 30,0% | 6,1 | 12 | 0 | 0 | 11 | 1 |
| 4e_i_full_365days_60 | Master 1 năm | 10 | 25,0% | 6,4 | 10 | 0 | 0 | 10 | 0 |
| 4e_i_365days_49 | Pro 1 năm | 5 | 12,5% | 1,6 | 5 | 0 | 0 | 4 | 1 |
| 4e_i_full_365days_65 | Master 1 năm | 4 | 10,0% | 1,3 | 4 | 0 | 0 | 0 | 4 |
| 4e_a_full_365days_60 | Master 1 năm | 2 | 5,0% | 2,0 | 0 | 2 | 0 | 2 | 0 |
| 4e_a_lifetime_65 | Pro Lifetime | 2 | 5,0% | 1,3 | 0 | 2 | 0 | 1 | 1 |
| 4e_i_90days_35 | Pro 3 tháng | 2 | 5,0% | 0,4 | 2 | 0 | 0 | 1 | 1 |
| 4e_p_lifetime_0 | Pro Lifetime | 2 | 5,0% | 0,0 | 0 | 0 | 2 | 2 | 0 |
| 4e_i_90days_25 | Pro 3 tháng | 1 | 2,5% | 1,1 | 1 | 0 | 0 | 1 | 0 |

Đơn = số lần bắn sự kiện mua (cùng cách đếm bảng chốt): chuyển khoản lấy SKU ở items[].item_id của `purchase`, IAP lấy `product_id` của `in_app_purchase`; iOS/Android/Web là nền tảng của thiết bị bắn sự kiện. Gói gom theo tên SKU (có `full` = Master) khai ở `config/paywall_touchpoints.json`. Tỷ lệ theo affiliate/saler chưa có: GA4 không gửi mã giới thiệu hay mã coupon kèm đơn, Power BI (bảng doanh thu 4E) không có cột affiliate/saler; số liệu này nằm ở hệ thống quản lý đơn nội bộ chưa nối vào báo cáo.

## 7. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 212 / 232 | 27 / 17,4 | 7 / 4,0 |
| Android | 80 / 85 | 3 / 5,6 | 1 / 0,4 |

## 8. Cần chú ý

- Điểm chạm Popup chiến dịch (admin) `6af28aec87aa3269c109b532` tăng: 586 người vào paywall so với TB 7 ngày 123,0 (+376,4%).
- Điểm chạm Thông báo đẩy `paywall_master` tăng: 178 người vào paywall so với TB 7 ngày 94,8 (+87,9%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = tham số `entry_source` theo file event tracking, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics. Số hôm nay lấy từ bảng GA4 tạm (chưa chốt), có thể lệch nhẹ._
