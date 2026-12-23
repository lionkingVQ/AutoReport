# BÁO CÁO PHỄU PAYWALL — Artasy, 03/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-04
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** scripts/email_report/paywall_daily.py (GA4 trực tiếp)
**Period so sánh:** 02/11 · TB 7 ngày 27/10–02/11 | YoY: không có
**Nguồn dữ liệu:** GA4 BigQuery của sản phẩm (user duy nhất/ngày, mọi thị trường)
**Scope:** mọi thị trường × nền tảng

---

## 0. Chốt

**Lượt bấm nâng cấp giảm rõ so với trung bình 7 ngày.**

| Chỉ số (mỗi ngày) | 03/11 | 02/11 | TB 7 ngày | So TB 7 ngày |
|---|---:|---:|---:|---:|
| Người vào paywall (app) | 995 | 981 | 1.058 | −5,9% |
| Bấm nâng cấp | 80 | 90 | 106 | −24,7% |
| Đơn Purchase (`paywall_payment_complete`) | 4 | 20 | 12 | −67,8% |
| Đơn IAP (`in_app_purchase`) | 7 | 10 | 13 | −46,7% |
| Đơn Purchase ÷ người bấm | 5,0% | 22,2% | 11,7% | −6,7 điểm % |

## 1. Đánh giá phễu paywall

- Kết luận: lượt vào paywall bình thường nhưng tỉ lệ ra đơn giảm rõ, vấn đề nằm ở cuối phễu.
- Đầu phễu: 995 người vào paywall (app), −5,9% so với TB 7 ngày; chiếm 77,9% DAU app (TB 7 ngày 79,0%). Bấm nâng cấp (mọi nền tảng) 80 user (−24,7%).
- Giữa phễu (app): bấm nâng cấp 80 user (−24,7%), bằng 8,0% người vào paywall (TB 7 ngày 10,0%).
- Cuối phễu: 4 đơn Purchase (app) trên 995 người vào paywall = 0,40% (TB 7 ngày 1,18%).
- Theo nền tảng (đơn Purchase ÷ người vào paywall): iOS 0,53% (4 đơn / 752 người; TB 7 ngày 1,32%); Android 0,00% (0 đơn / 243 người; TB 7 ngày 0,82%).
- Đơn theo điểm chạm: 4 đơn Purchase (app) trong ngày, gồm app_launch 2, premium_palette 1, Không có nguồn (paywall_source trống) 1.
- Trong các điểm chạm có từ 100 người vào/ngày (TB 7 ngày, đơn ÷ người vào): cao nhất onboarding 0,71% (3,0 đơn/ngày trên 420 người), thấp nhất intro_offer_paywall 0,11% (0,3 đơn/ngày trên 250 người); chung 1,18%.

## 2. Việc nên làm (xếp theo thứ tự ưu tiên)

| # | Ưu tiên | Việc nên làm | Căn cứ | PIC | Mốc đánh giá |
|---|---|---|---|---|---|
| 1 | P1 | Rà luồng cuối phễu từ màn paywall đến thanh toán thành công (chọn gói, chọn cách trả, lỗi thanh toán) trên bản app đang chạy. | Đơn Purchase ÷ người vào paywall 0,40% so với TB 7 ngày 1,18%; lượt vào paywall −5,9%. | Chưa khai PIC | Báo cáo 3 ngày sau: đơn Purchase ÷ người vào paywall về ≥ 1,18%. |
| 2 | P2 | Rà luồng mua trên Android (từ paywall đến thanh toán) vì tỉ lệ ra đơn thấp hơn một nửa iOS. Mẫu đơn nhỏ, cần xem thêm vài ngày trước khi kết luận lỗi. | Android 0,00% (0 đơn / 243 người) so với iOS 0,53% (4 đơn / 752 người); TB 7 ngày Android 0,82%, iOS 1,32%. | Chưa khai PIC | Sau 7 ngày: Android ≥ 50% tỉ lệ iOS (hiện 0%). |

P1 = làm ngay trong ngày hoặc ngày mai, P2 = trong tuần, P3 = theo dõi thêm rồi mới làm. PIC do cấu hình `config/paywall_touchpoints.json` khai theo nhóm việc; mốc đánh giá được đọc lại bằng báo cáo hằng ngày kỳ sau.

## 3. Người dùng hoạt động (DAU) và người dùng mới (NU)

| Nền tảng | DAU | So hôm trước | So TB 7 ngày | NU | So hôm trước | So TB 7 ngày |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả | 1.277 | +1,3% | −4,6% | 458 | +4,8% | −0,7% |
| iOS | 945 | +3,6% | +1,3% | 353 | +11,4% | +6,1% |
| Android | 332 | −4,9% | −18,1% | 105 | −12,5% | −18,2% |

## 4. Điểm chạm vào paywall

| Điểm chạm (màn trước paywall) | Người 03/11 | TB 7 ngày | So TB 7 ngày | % người vào | iOS | Android |
|---|---:|---:|---:|---:|---:|---:|
| Tổng người vào paywall (app) | 995 | 1.057,6 | −5,9% | 100% | 752 | 243 |
| app_launch | 667 | 707,1 | −5,7% | 67,0% | 484 | 183 |
| onboarding | 407 | 420,4 | −3,2% | 40,9% | 320 | 87 |
| intro_offer_paywall | 234 | 250,4 | −6,6% | 23,5% | 182 | 52 |
| premium_pic | 213 | 286,1 | −25,6% | 21,4% | 157 | 56 |
| premium_palette | 185 | 184,6 | +0,2% | 18,6% | 145 | 40 |
| app_bar | 70 | 93,1 | −24,8% | 7,0% | 41 | 29 |
| intro_floating_button | 48 | 63,7 | −24,7% | 4,8% | 45 | 3 |
| blank_canvas | 23 | 36,9 | −37,6% | 2,3% | 17 | 6 |
| premium_collection | 16 | 11,4 | +40,0% | 1,6% | 9 | 7 |
| demo_brush | 14 | 14,4 | −3,0% | 1,4% | 9 | 5 |
| after_fm_session | 13 | 14,1 | −8,1% | 1,3% | 6 | 7 |
| home_banner | 8 | 16,1 | −50,4% | 0,8% | 5 | 3 |
| remove_ads | 7 | 8,1 | −14,0% | 0,7% | 4 | 3 |
| Không có nguồn (paywall_source trống) | 0 | 0,1 | −100,0% | 0,0% | 0 | 0 |
| Nguồn khác | 5 | 10,4 | −52,1% | 0,5% | 4 | 1 |

Người vào paywall ÷ DAU app (iOS + Android): 77,9%, TB 7 ngày 79,0%.

## 5. Đơn mua theo điểm chạm

| Điểm chạm | Người vào 03/11 | Đơn 03/11 | Đơn TB 7 ngày | Đơn ÷ người vào | TB 7 ngày |
|---|---:|---:|---:|---:|---:|
| Tổng (app) | 995 | 4 | 12,4 | 0,40% | 1,18% |
| onboarding | 407 | 0 | 3,0 | 0,00% | 0,71% |
| app_launch | 667 | 2 | 2,3 | 0,30% | 0,32% |
| app_bar | 70 | 0 | 2,3 | 0,00% | 2,45% |
| premium_pic | 213 | 0 | 1,4 | 0,00% | 0,50% |
| demo_brush | 14 | 0 | 0,7 | — | — |
| premium_palette | 185 | 1 | 0,6 | 0,54% | 0,31% |
| intro_floating_button | 48 | 0 | 0,6 | 0,00% | 0,90% |
| Không có nguồn (paywall_source trống) | 0 | 1 | 0,4 | — | — |
| intro_offer_paywall | 234 | 0 | 0,3 | 0,00% | 0,11% |
| blank_canvas | 23 | 0 | 0,1 | — | 0,39% |
| Nguồn khác | 5 | 0 | 0,7 | — | — |

_Đơn theo điểm chạm = số lần bắn `paywall_payment_complete` theo tham số `paywall_source` của chính sự kiện đó, cùng nhóm với bảng điểm chạm; mỗi đơn chỉ mang một nguồn nên đơn các dòng cộng lại bằng dòng tổng, còn tỉ lệ từng điểm chạm thường thấp hơn dòng tổng vì một người được tính ở mọi điểm chạm họ đi qua. Đơn ÷ người vào = đơn trong ngày ÷ người mở paywall từ cùng điểm chạm trong ngày (đơn có thể phát sinh ở phiên hoặc ngày khác với lượt xem nên là tỉ lệ gần đúng); TB 7 ngày = tổng đơn ÷ tổng người của 7 ngày liền trước. Đơn mỗi ngày chỉ vài chục, một đơn lệch cũng làm tỉ lệ nhảy mạnh: tỉ lệ chỉ in khi có từ 30 người vào, và điểm chạm không có đơn chỉ hiện khi TB 7 ngày có từ 100 người vào trở lên._

## 6. Theo nền tảng

| Nền tảng | Bấm (nay / TB 7 ngày) | Đơn Purchase (nay / TB) | Đơn IAP (nay / TB) |
|---|---:|---:|---:|
| iOS | 61 / 71 | 4 / 9,9 | 7 / 11,3 |
| Android | 19 / 35 | 0 / 2,6 | 0 / 1,9 |

## 7. Cần chú ý

- Android bấm nâng cấp giảm 46%: 19 so với TB 7 ngày 35.

_Nguồn: GA4, mọi thị trường; so với trung bình 7 ngày liền trước. DAU = user có `session_start`; NU = user có `first_open` (app). Điểm chạm = giá trị tham số `paywall_source` của sự kiện `paywall_scr_view`, chỉ đo app iOS + Android; một người có thể vào từ nhiều điểm nên cột người không cộng ra tổng. Người vào paywall, bấm nâng cấp = user duy nhất; Đơn Purchase / Đơn IAP = số lần bắn sự kiện `paywall_payment_complete` / `in_app_purchase`, hai sự kiện đo song song nên không cộng với nhau. Không khớp 1–1 với `Số đơn` của Business Metrics._
