# BÁO CÁO PHỄU PAYWALL — 4English, 30/10/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-02
**Yêu cầu bởi:** Leader MKT - AnhDH
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 29/10 · TB 7 ngày 23/10–29/10 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Phễu ổn định, không có biến động lớn so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 30/10 | 29/10 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Bấm nâng cấp | 351 | 432 | 411 | −14,5% |
| Xem coupon | 182 | 186 | 156 | +17,0% |
| Áp coupon | 48 | 52 | 52 | −8,4% |
| Đơn Purchase (`purchase`) | 21 | 20 | 18 | +16,7% |
| Đơn IAP (`in_app_purchase`) | 7 | 9 | 7 | −2,0% |
| Đơn Purchase ÷ người bấm | 6,0% | 4,6% | 4,4% | +1,6 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: lượt vào paywall tăng nhiều nhưng đơn mua không tăng theo, phần lượt vào tăng thêm chưa chuyển thành đơn trong ngày.
- Đầu phễu: 1.889 người vào paywall (app), +41,2% so với TB 7 ngày; chiếm 16,7% DAU app (TB 7 ngày 11,2%). Bấm nâng cấp (mọi nền tảng) 351 user (−14,5%).
- Nguồn của chênh lệch: điểm chạm Trang chủ +542 người so với TB 7 ngày, bằng 98% tổng chênh lệch.
- Tín hiệu trùng thời điểm (chưa phải bằng chứng nhân quả): popup `6ae28f18ec66b8964f0a5b52` 728 user bấm so với TB 7 ngày 104,9.
- Giữa phễu (app): xem coupon 173 user (+13,0%), áp coupon 43 user (−16,2%); áp ÷ xem coupon 24,9% (TB 7 ngày 33,5%).
- Cuối phễu: 20 đơn Purchase (app) trên 1.889 người vào paywall = 1,06% (TB 7 ngày 1,31%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 1,24% (16 đơn / 1.288 người; TB 7 ngày 1,38%); Android 0,67% (4 đơn / 601 người; TB 7 ngày 1,16%).

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Đối chiếu lịch popup và thông báo đẩy ngày 30/10 với điểm chạm Trang chủ: xác nhận lượt vào tăng là chiến dịch có chủ đích; nếu chiến dịch còn chạy thì xem lại ưu đãi và nội dung vì đơn chưa tăng theo. | Trang chủ: 1.178 người so với TB 7 ngày 636,4 (+85,1%); tổng vào paywall +41,2%, đơn Purchase app +13,8%. Trùng thời điểm: popup `6ae28f18ec66b8964f0a5b52` 728 user bấm so với TB 7 ngày 104,9. | AnhDH (Leader MKT) | Báo cáo 2 ngày sau: người vào paywall ÷ DAU app về quanh 11,2%, hoặc đơn Purchase ÷ người vào paywall về ≥ 1,31%. |
| 2 | P2 | Gắn nguồn (màn gọi, mã popup, loại thông báo) vào sự kiện `purchase` cùng team dev để đo đơn mua theo điểm chạm. Hiện chỉ đo được người vào paywall theo điểm chạm. | GA4 chưa gắn đơn mua với điểm chạm nên chưa trả lời được điểm chạm nào ra đơn. | KhanhTD (PM 4E) | Có đơn Purchase theo điểm chạm trong báo cáo hằng ngày sau khi bản app có tham số mới phát hành. |
| 3 | P3 | Xem lại vị trí và điều kiện hiện nút nâng cấp ở điểm chạm giảm: Nghe, Bài tập. Số người nhỏ, chỉ hành động nếu còn thấp thêm 2 ngày nữa. | Nghe 17 so với TB 7 ngày 40,4 (−58,0%); Bài tập 12 so với TB 7 ngày 35,7 (−66,4%). | KhanhTD (PM 4E) | Báo cáo 3 ngày sau: các điểm chạm này về quanh TB 7 ngày, hoặc xác nhận có thay đổi chủ đích. |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 12.373 | −5,2% | −0,7% | 2.484 | −3,3% | +7,1% |
| iOS | 6.793 | −7,1% | −5,7% | 1.044 | −10,8% | −10,7% |
| Android | 4.520 | −4,8% | −5,4% | 751 | −0,8% | −7,6% |
| Web | 1.060 | +6,5% | +122,4% | 689 | +7,7% | +103,8% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 30/10 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 1.889 | 1.338,3 | +41,2% | 100% | 1.288 | 601 |
| Trang chủ | 1.178 | 636,4 | +85,1% | 62,4% | 722 | 456 |
| Không có màn trước (thông báo, liên kết, mở lại app) | 278 | 186,3 | +49,2% | 14,7% | 274 | 4 |
| Gói từ vựng | 194 | 214,6 | −9,6% | 10,3% | 147 | 47 |
| Tài khoản | 112 | 64,7 | +73,1% | 5,9% | 74 | 38 |
| Gia sư AI (Tutor) | 87 | 110,7 | −21,4% | 4,6% | 54 | 33 |
| Từ vựng, từ điển | 84 | 81,4 | +3,2% | 4,4% | 35 | 49 |
| Đọc, tin tức | 43 | 32,7 | +31,4% | 2,3% | 28 | 15 |
| Ngữ pháp | 35 | 49,3 | −29,0% | 1,9% | 35 | 0 |
| Thông báo | 35 | 8,6 | +308,3% | 1,9% | 32 | 3 |
| IELTS | 29 | 20,7 | +40,0% | 1,5% | 17 | 12 |
| Nghe | 17 | 40,4 | −58,0% | 0,9% | 15 | 2 |
| Bài tập | 12 | 35,7 | −66,4% | 0,6% | 6 | 6 |
| Video, shorts | 9 | 11,3 | −20,3% | 0,5% | 8 | 1 |
| Màn khác | 52 | 63,0 | −17,5% | 2,8% | 33 | 19 |

Người vào paywall ÷ DAU app (iOS + Android): 16,7%, TB 7 ngày 11,2%.

## 5. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 224 / 276 | 16 / 12,7 | 5 / 6,6 |
| Android | 115 / 127 | 4 / 4,9 | 2 / 0,6 |

## 6. Cần chú ý

- Điểm chạm Trang chủ tăng: 1.178 người vào paywall so với TB 7 ngày 636,4 (+85,1%).
- Điểm chạm Không có màn trước (thông báo, liên kết, mở lại app) tăng: 278 người vào paywall so với TB 7 ngày 186,3 (+49,2%).
- Điểm chạm Tài khoản tăng: 112 người vào paywall so với TB 7 ngày 64,7 (+73,1%).

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app) hoặc `first_visit` (web). Điểm chạm = màn đang mở ngay trước khi vào màn paywall, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Bấm nâng cấp, xem/áp coupon = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `purchase` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._
