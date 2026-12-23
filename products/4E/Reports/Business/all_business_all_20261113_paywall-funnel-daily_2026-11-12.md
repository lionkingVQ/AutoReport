# BÁO CÁO PHỄU PAYWALL — 4English, 12/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-13
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 11/11 · TB 7 ngày 05/11–11/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 12/11 | 11/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 301 | 304 | 331 | −9,1% |
| Xem coupon | 125 | 126 | 142 | −12,1% |
| Áp coupon | 31 | 40 | 42 | −26,4% |
| Đơn chuyển khoản (`purchase`) | 30 | 32 | 25 | +18,6% |
| Đơn IAP (`in_app_purchase`) | 6 | 8 | 4 | +35,5% |
| Tổng đơn ÷ người bấm | 12,0% | 13,2% | 9,0% | +3,0 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: phễu ổn định, từng bước nằm trong biên dao động của 7 ngày liền trước.
- Đầu phễu: 1.209 người vào paywall (app), +0,8% so với TB 7 ngày; chiếm 11,0% DAU app (TB 7 ngày 11,1%). Bấm nâng cấp (mọi nền tảng) 301 user (−9,1%).
- Giữa phễu (app): xem coupon 122 user (−10,0%), áp coupon 31 user (−21,9%); áp ÷ xem coupon 25,4% (TB 7 ngày 29,3%).
- Cuối phễu: 34 đơn (chuyển khoản + IAP, app) trên 1.209 người vào paywall = 2,81% (TB 7 ngày 2,43%).
- Theo nền tảng (tổng đơn ÷ người vào paywall): iOS 3,29% (28 đơn / 850 người; TB 7 ngày 2,58%); Android 1,67% (6 đơn / 359 người; TB 7 ngày 1,45%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 11.812 | +1,9% | +0,6% | 2.331 | −2,4% | −1,6% |
| iOS | 6.751 | +1,9% | +2,0% | 1.195 | −1,7% | +5,7% |
| Android | 4.206 | +2,6% | −0,3% | 713 | −0,7% | −1,3% |
| Web | 855 | −1,2% | −4,9% | 423 | −7,0% | −17,9% |

## 4. Điểm chạm vào paywall theo màn tính năng

| Màn tính năng | Người 12/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Trong đó qua popup | Người dùng màn | CR vào paywall (TB 7 ngày) | Đơn (người) | CR ra đơn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.209 | 1.199,4 | +0,8% | 100% | 850 | 359 | — | 10.957 | 11,0% (11,1%) | 38 | 3,14% |
| Home (trang chủ) | 330 | 531,4 | −37,9% | 27,3% | 253 | 77 | 18 | 9.790 | 3,4% (5,5%) | 12 | 3,64% |
| Vocab (từ vựng) | 265 | 251,4 | +5,4% | 21,9% | 182 | 83 | 262 | 4.927 | 5,4% (5,3%) | 8 | 3,02% |
| Tài khoản | 112 | 132,6 | −15,5% | 9,3% | 77 | 35 | 0 | 1.967 | 5,7% (6,8%) | 5 | 4,46% |
| AI Tutor | 71 | 96,4 | −26,3% | 5,9% | 41 | 30 | 23 | 1.653 | 4,3% (4,5%) | 1 | 1,41% |
| Ngữ pháp, bài tập | 71 | 51,8 | +37,1% | 5,9% | 59 | 12 | 69 | 775 | 9,2% (7,4%) | 0 | 0,00% |
| Luyện đọc (báo, sách, song ngữ) | 54 | 47,8 | +13,0% | 4,5% | 41 | 13 | 53 | 1.869 | 2,9% (2,7%) | 2 | 3,70% |
| Giải trí (video, truyện chêm, game) | 35 | 35,2 | −0,6% | 2,9% | 30 | 5 | 33 | 2.087 | 1,7% (1,8%) | 0 | 0,00% |
| Từ điển (tra từ) | 33 | 20,8 | +58,7% | 2,7% | 20 | 13 | 19 | 3.331 | 1,0% (0,7%) | 0 | 0,00% |
| Luyện đề IELTS | 29 | 36,2 | −19,9% | 2,4% | 20 | 9 | 19 | 784 | 3,7% (4,1%) | 1 | 3,45% |
| Luyện nghe | 26 | 25,4 | +2,4% | 2,2% | 21 | 5 | 26 | 359 | 7,2% (7,4%) | 0 | 0,00% |
| Trong paywall (đổi gói, thanh toán) | 12 | 5,2 | +130,8% | 1,0% | 3 | 9 | 11 | 1.215 | 1,0% (0,4%) | 0 | 0,00% |
| Speak (luyện nói) | 7 | 10,6 | −34,0% | 0,6% | 5 | 2 | 1 | 409 | 1,7% (2,7%) | 1 | 14,29% |
| Onboarding | 2 | 2,8 | −28,6% | 0,2% | 2 | 0 | 0 | 1.278 | 0,2% (0,2%) | 0 | 0,00% |
| Khám phá | 2 | 0,8 | +150,0% | 0,2% | 1 | 1 | 2 | 1.077 | 0,2% (0,1%) | 0 | 0,00% |
| Thông báo đẩy | 308 | 116,6 | +164,2% | 25,5% | 210 | 98 | — | — | — | 4 | 1,30% |
| Liên kết mở app (deeplink) | 33 | 15,2 | +117,1% | 2,7% | 32 | 1 | — | — | — | 1 | 3,03% |
| Không xác định nguồn (unknown) | 8 | 5,8 | +37,9% | 0,7% | 7 | 1 | — | — | — | 3 | 37,50% |
| Popup không ghi màn đang mở | 2 | 1,6 | +25,0% | 0,2% | 0 | 2 | — | — | — | 0 | 0,00% |
| Chưa gửi entry_source (bản app cũ) | 51 | 61,2 | −16,7% | 4,2% | 20 | 31 | — | — | — | 0 | — |

Màn tính năng = nơi người dùng đang ở khi bấm mở paywall, gom từ tham số `entry_source` theo file event tracking: mở thẳng từ một màn thì lấy màn đó; mở từ popup (`popup:<mã>`) thì lấy màn đang hiện popup (tham số `source` của lần popup đó hiện gần nhất, cùng người cùng ngày). Gom màn thành nhóm theo tên màn khai ở `config/paywall_touchpoints.json` (`feature_groups`). Trong đó qua popup = người vào paywall từ màn đó nhưng qua một popup (popup khoá tính năng, popup chiến dịch…). Người dùng màn = người mở bất kỳ màn nào của nhóm trong ngày (mẫu số CR vào paywall). Đơn (người) = người thấy popup mua thành công (`success_buy`) quy về màn theo cùng cách, gồm cả IAP lẫn chuyển khoản. Thông báo đẩy, deeplink và bản app chưa gửi `entry_source` không phải màn nên xếp cuối. Một người có thể vào từ nhiều màn nên cột người không cộng ra tổng.

## 5. Chi tiết điểm chạm (`entry_source`)

| Điểm chạm (`entry_source`) | Người 12/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android | Người dùng màn | CR vào paywall (TB 7 ngày) | Đơn (người) | CR ra đơn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.209 | 1.199,4 | +0,8% | 100% | 850 | 359 | 10.957 | 11,0% (11,1%) | 38 | 3,14% |
| Popup `upgrade_pro` | 354 | 308,6 | +14,7% | 29,3% | 227 | 127 | — | — | 11 | 3,11% |
| Màn home (`home`) | 305 | 312,2 | −2,3% | 25,2% | 233 | 72 | 9.787 | 3,1% (3,2%) | 12 | 3,93% |
| Thông báo đẩy `paywall_master` | 304 | 113,0 | +169,0% | 25,1% | 208 | 96 | — | — | 4 | 1,32% |
| Popup `explain_interstitial` | 115 | 98,8 | +16,4% | 9,5% | 115 | 0 | — | — | 0 | 0,00% |
| Màn chính của Tài khoản (`account_main`) | 110 | 130,2 | −15,5% | 9,1% | 77 | 33 | 692 | 15,9% (17,9%) | 5 | 4,55% |
| Màn AI Tutor (`tutor`) | 50 | 68,2 | −26,7% | 4,1% | 30 | 20 | 1.578 | 3,2% (3,2%) | 0 | 0,00% |
| Liên kết mở app (deeplink) | 33 | 15,2 | +117,1% | 2,7% | 32 | 1 | — | — | 1 | 3,03% |
| Mở sheet Nhiệm vụ hôm nay (`mission_sheet`) | 16 | 3,4 | +370,6% | 1,3% | 14 | 2 | 1.071 | 1,5% (2,9%) | 0 | 0,00% |
| Popup `tutor_p12`: hết lượt Luyện tập Từ vựng | 15 | 9,2 | +63,0% | 1,2% | 9 | 6 | — | — | 0 | 0,00% |
| Màn hình thu gọn hiển thị nghĩa cơ bản của từ (`dict_compact_meaning`) | 12 | 6,6 | +81,8% | 1,0% | 6 | 6 | 2.674 | 0,4% (0,3%) | 0 | 0,00% |
| Màn Ngân hàng đề IELTS (`ielts_home`) | 10 | 15,2 | −34,2% | 0,8% | 10 | 0 | 784 | 1,3% (1,7%) | 0 | 0,00% |
| Popup `tutor_p6`: hết trial nói trước bài | 10 | 11,6 | −13,8% | 0,8% | 6 | 4 | — | — | 1 | 10,00% |
| Popup `HOME` | 10 | 3,6 | +177,8% | 0,8% | 10 | 0 | — | — | 0 | 0,00% |
| Popup `tutor_p7`: giữa bài | 8 | 16,0 | −50,0% | 0,7% | 4 | 4 | — | — | 0 | 0,00% |
| Không xác định nguồn (unknown) | 8 | 5,8 | +37,9% | 0,7% | 7 | 1 | — | — | 3 | 37,50% |
| Các điểm chạm khác (57) | 35 | 285,6 | −87,7% | 2,9% | 20 | 15 | — | — | 1 | 2,86% |
| Chưa gửi entry_source (bản app cũ) | 51 | 61,2 | −16,7% | 4,2% | 20 | 31 | — | — | 0 | — |

Điểm chạm theo file event tracking: tham số `entry_source` gửi kèm màn paywall = nơi người dùng bấm mở paywall (tên theo tab event (cột Trigger của dòng screen_view, định nghĩa popup_id); `popup:<mã>` nếu mở từ popup; `noti:<loại>` nếu từ thông báo đẩy; deeplink; unknown), giữ nguyên suốt phiên mua. Người dùng màn = người mở màn có cùng tên trong ngày (mẫu số CR vào paywall; popup, thông báo, deeplink không có mẫu số). Đơn (người) = người thấy popup mua thành công (`success_buy`) mang cùng `entry_source`, gồm cả IAP lẫn chuyển khoản; CR ra đơn = Đơn ÷ người vào paywall từ điểm chạm đó. Một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Người vào paywall ÷ DAU app (iOS + Android): 11,0%, TB 7 ngày 11,1%. Độ phủ `entry_source` ngày báo cáo: 95,8% người vào paywall. TB 7 ngày của từng điểm chạm chỉ tính các ngày có độ phủ đủ: 07/11–11/11 (5 ngày).

## 6. CR theo nền tảng

| Nền tảng | DAU | Người vào paywall | CR vào paywall (TB 7 ngày) | Tổng đơn | CR ra đơn (TB 7 ngày) | CR tổng (TB 7 ngày) |
|---|---:|---:|---:|---:|---:|---:|
| iOS | 6.751 | 850 | 12,6% (13,6%) | 28 | 3,29% (2,58%) | 0,41% (0,35%) |
| Android | 4.206 | 359 | 8,5% (9,6%) | 6 | 1,67% (1,45%) | 0,14% (0,14%) |
| App (iOS + Android) | 10.957 | 1.209 | 11,0% (12,1%) | 34 | 2,81% (2,23%) | 0,31% (0,27%) |

CR vào paywall = người vào paywall ÷ DAU cùng ngày. CR ra đơn = tổng đơn (chuyển khoản + IAP) ÷ người vào paywall. CR tổng = tổng đơn ÷ DAU. TB 7 ngày = tổng 7 ngày ÷ tổng 7 ngày liền trước. CR ra đơn theo từng điểm chạm nằm ở bảng điểm chạm.

## 7. Cơ cấu gói mua theo SKU

| Gói | Đơn ngày báo cáo | Tỷ trọng | TB 7 ngày | Tỷ trọng TB 7 ngày | iOS | Android | Web | Chuyển khoản | IAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng đơn | 36 | 100,0% | 29,7 | 100,0% | 28 | 6 | 2 | 30 | 6 |
| Master 1 năm | 19 | 52,8% | 14,1 | 47,6% | 15 | 3 | 1 | 14 | 5 |
| Pro Lifetime | 14 | 38,9% | 10,4 | 35,1% | 12 | 2 | 0 | 14 | 0 |
| Pro 1 năm | 2 | 5,6% | 3,3 | 11,1% | 0 | 1 | 1 | 2 | 0 |
| Pro 3 tháng | 1 | 2,8% | 1,4 | 4,8% | 1 | 0 | 0 | 0 | 1 |
| Master 3 tháng | 0 | 0,0% | 0,4 | 1,4% | 0 | 0 | 0 | 0 | 0 |

**Chi tiết SKU (ngày báo cáo):**

| SKU | Gói | Đơn ngày báo cáo | Tỷ trọng | TB 7 ngày | iOS | Android | Web | Chuyển khoản | IAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng đơn |  | 36 | 100,0% | 29,7 | 28 | 6 | 2 | 30 | 6 |
| 4e_i_full_365days_60 | Master 1 năm | 14 | 38,9% | 7,9 | 14 | 0 | 0 | 11 | 3 |
| 4e_i_lifetime_65 | Pro Lifetime | 12 | 33,3% | 6,7 | 12 | 0 | 0 | 12 | 0 |
| 4e_a_full_365days_60 | Master 1 năm | 3 | 8,3% | 2,3 | 0 | 3 | 0 | 2 | 1 |
| 4e_a_lifetime_65 | Pro Lifetime | 2 | 5,6% | 1,3 | 0 | 2 | 0 | 2 | 0 |
| 4e_i_full_365days_65 | Master 1 năm | 1 | 2,8% | 1,6 | 1 | 0 | 0 | 0 | 1 |
| 4e_i_90days_25 | Pro 3 tháng | 1 | 2,8% | 0,7 | 1 | 0 | 0 | 0 | 1 |
| 4e_a_365days_50 | Pro 1 năm | 1 | 2,8% | 0,6 | 0 | 1 | 0 | 1 | 0 |
| 4e_p_full_365days_0 | Master 1 năm | 1 | 2,8% | 0,3 | 0 | 0 | 1 | 1 | 0 |
| 4e_p_365days_0 | Pro 1 năm | 1 | 2,8% | 0,0 | 0 | 0 | 1 | 1 | 0 |

Đơn = số lần bắn sự kiện mua (cùng cách đếm bảng chốt): chuyển khoản lấy SKU ở items[].item_id của `purchase`, IAP lấy `product_id` của `in_app_purchase`; iOS/Android/Web là nền tảng của thiết bị bắn sự kiện. Gói gom theo tên SKU (có `full` = Master) khai ở `config/paywall_touchpoints.json`. Tỷ lệ theo affiliate/saler chưa có: GA4 không gửi mã giới thiệu hay mã coupon kèm đơn, Power BI (bảng doanh thu 4E) không có cột affiliate/saler; số liệu này nằm ở hệ thống quản lý đơn nội bộ chưa nối vào báo cáo.

## 8. Nhánh Luyện tập Từ vựng (AI Tutor) → đơn Master

| Bước | Ngày báo cáo | TB 7 ngày | iOS | Android |
|---|---:|---:|---:|---:|
| Thấy popup | 40 | 28,8 | 25 | 15 |
| Bấm nâng cấp trên popup | 15 | 9,2 | 9 | 6 |
| Vào paywall từ popup | 15 | 9,2 | 9 | 6 |
| Mua thành công (người) | 0 | 0,5 | 0 | 0 |
| Đơn của người mua | 0 | 0,5 | 0 | 0 |
| Đơn Master | 0 | 0,5 | 0 | 0 |

Popup `tutor_p12` theo tab event của sheet event tracking; người = user duy nhất trong ngày. Bấm ÷ thấy popup 37,5%; mua thành công ÷ vào paywall 0,0%; đơn Master ÷ người thấy popup 0,00%. Mua thành công = popup `success_buy` mang `entry_source` = popup:tutor_p12; gói lấy từ SKU đơn mua cùng người cùng ngày (gói Master nhận theo tên SKU khai ở `config/paywall_touchpoints.json`). TB 7 ngày chỉ tính các ngày từ khi popup chạy: 06/11–11/11 (6 ngày).

## 9. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn chuyển khoản (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 232 / 231 | 23 / 19,4 | 5 / 3,9 |
| Android | 62 / 87 | 5 / 5,3 | 1 / 0,6 |

## 10. Cần chú ý

- Điểm chạm Thông báo đẩy `paywall_master` tăng: 304 người vào paywall so với TB 7 ngày 113,0 (+169,0%).
- Điểm chạm Popup chiến dịch (admin) `6af28aec87aa3269c109b532` giảm: 0 người vào paywall so với TB 7 ngày 217,8 (−100,0%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = tham số `entry_source` theo file event tracking, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn chuyển khoản = số lần bắn `purchase`, Đơn IAP = số lần bắn `in_app_purchase` (sheet event tracking: IAP không bắn `purchase`, nên hai loại đơn tách rời và cộng lại thành Tổng đơn). `purchase` đổi nguồn phát từ máy chủ sang app ngày 28–30/10 (từ 30/10 mọi đơn mang `payment_type` = chuyển khoản), nên TB 7 ngày trước 30/10 có thể lệch định nghĩa. Không khớp 1–1 với `Số đơn` của Business Metrics. Số hôm nay lấy từ bảng GA4 tạm (chưa chốt), có thể lệch nhẹ._
