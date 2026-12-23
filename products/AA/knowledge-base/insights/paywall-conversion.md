# Insights — Chuyển đổi mua theo loại paywall của Artasy (AA)

> **Cập nhật:** 28/10/2026 | **Nguồn:** GA4 BigQuery `artasy-68fd4.analytics_479360879`, kéo ngày 01/10 và 05/10/2026, lưu ở `products/AA/Raw Data/GA4/adhoc/paywall_*`; đã đọc lại các file CSV ngày 28/10/2026, không chạy truy vấn mới | **Yêu cầu bởi:** Leader MKT - LuongTD (01/10 và 05/10/2026)
> Đọc khi: cần tỉ lệ mua theo từng loại paywall (`paywall_source`) hoặc cần trích số của paywall `app_bar`. Đọc mục "Cách đọc số" trước khi so hai loại paywall với nhau. Cụm "theo ghi chú phiên dd/mm/yyyy" nghĩa là số lấy từ ghi chú của phiên phân tích ngày đó, chưa kiểm lại bằng file trong repo.

---

## Cách đọc số

- **Bỏ dữ liệu máy thử:** loại lượt có `debug_event = 1` và `paywall_source = 'debug'` (luật 1 trong [event-tracking.md](../product/event-tracking.md)). Lượt xem `paywall_scr_view` khử trùng theo (user, timestamp), nên thấp hơn số lượt thô trong event-tracking.md vài phần trăm (ví dụ `app_bar` 23/08–29/09: 4.970 so với 5.003).
- **CR trong file này** = số lượt `paywall_payment_complete` ÷ số lượt `paywall_scr_view` của cùng `paywall_source`. Mẫu số là LƯỢT XEM, không phải người: một người xem nhiều lần được đếm nhiều lần.
- **Lượt mua không có nguồn:** 61 trên 610 lượt mua (06/08–04/10/2026, đều iOS) không có `paywall_source`. Cách gán: lấy `paywall_source` của lượt xem gần nhất của cùng user trong 1 giờ trước lượt mua. Luật này tái hiện đúng nguồn của 549 trên 549 lượt mua đã có nguồn (507 lượt cách ≤5 phút, 39 lượt ≤1 giờ, 3 lượt trên 1 giờ). Kết quả: 28 lượt được gán lại, 33 lượt giữ "không gán được" (28 lượt không có lượt xem nào trước đó trong kỳ, 5 lượt cách trên 1 giờ).
- **Số đơn thật** lấy từ báo cáo bán hàng Apple/Google hoặc cột `Số đơn` của Business Metrics, không lấy từ GA4 (event-tracking.md, luật 2). Bảng `purchase` của DB admin không có cột nguồn paywall nên chỉ cho tổng: 698 dòng mua ở cửa hàng trong 06/08–04/10/2026 (iOS 627, Android 71; 552 là lần mua đầu của user) so với 610 lượt `paywall_payment_complete` của GA4 (iOS 553, Android 57). Số của DB theo phiên 05/10/2026; câu SQL khôi phục `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_rows_in_window.sql` chạy lại 28/10/2026 ra 707 dòng (iOS 636, Android 71; 556 lần mua đầu) vì bản sao DB được làm mới tới 05/10 17:50 UTC sau lần chạy gốc.

## CR mua theo `paywall_source`, 06/08–04/10/2026

**Loại:** Observation | **Độ tin:** ✅ Verified (số đếm: tính lại từ CSV ngày 28/10/2026) · 🟡 Likely (cách đọc: CR theo nguồn không đo hiệu quả của paywall, xem "Yếu tố gây nhiễu chưa loại")

Leader MKT - LuongTD hỏi ngày 05/10/2026 CR mua của từng loại paywall trong hai tháng gần nhất. Dùng GA4 vì DB admin không có cột nguồn paywall. Kỳ 06/08–04/10 là toàn bộ bảng GA4 còn trên BigQuery lúc kéo. Lượt mua đã gán lại 28 lượt như mục trên.

| `paywall_source` | Lượt xem | Lượt mua | CR | iOS (mua / xem) | Android (mua / xem) |
|---|--:|--:|--:|--:|--:|
| app_launch | 65.923 | 77 | 0,12% | 60 / 40.846 (0,15%) | 17 / 25.077 (0,07%) |
| premium_pic | 42.227 | 119 | 0,28% | 111 / 24.375 (0,46%) | 8 / 17.852 (0,04%) |
| onboarding | 31.666 | 128 | 0,40% | 120 / 20.655 (0,58%) | 8 / 11.011 (0,07%) |
| premium_palette | 20.528 | 64 | 0,31% | 58 / 13.892 (0,42%) | 6 / 6.636 (0,09%) |
| intro_offer_paywall | 19.258 | 18 | 0,09% | 16 / 12.810 (0,12%) | 2 / 6.448 (0,03%) |
| **app_bar** | 7.660 | 113 | **1,48%** | 104 / 3.830 (2,72%) | 9 / 3.830 (0,23%) |
| intro_floating_button | 4.186 | 29 | 0,69% | 25 / 2.910 (0,86%) | 4 / 1.276 (0,31%) |
| blank_canvas | 3.147 | 1 | 0,03% | 1 / 1.541 | 0 / 1.606 |
| intro_offer | 2.428 | 5 | 0,21% | 5 / 1.891 (0,26%) | 0 / 537 |
| home_banner | 1.653 | 3 | 0,18% | 2 / 501 (0,40%) | 1 / 1.152 |
| demo_brush | 1.424 | 15 | 1,05% | 13 / 725 (1,79%) | 2 / 699 (0,29%) |
| premium_collection | 1.317 | 2 | 0,15% | 2 / 683 (0,29%) | 0 / 634 |
| after_fm_session | 1.306 | 1 | 0,08% | 1 / 655 | 0 / 651 |
| color_peek | 1.064 | 1 | 0,09% | 1 / 681 | 0 / 383 |
| remove_ads | 836 | 1 | 0,12% | 1 / 453 | 0 / 383 |
| Bốn nguồn còn lại (`app_banner`, `special_offer_popup`, `special_offer_account`, `finish_scr`) | 49 | 0 | — | 0 / 49 | — |
| **Tổng có nguồn** | 204.672 | 577 | **0,28%** | 520 / 126.497 (0,41%) | 57 / 78.175 (0,07%) |

- **Không tính** 33 lượt mua giữ "không gán được". Theo `type`, trước khi gán lại 28 lượt: `normal` 0,28% (451/158.878), `intro_offer` 0,18% (42/23.444); 22.350 lượt xem có nguồn nhưng không có `type`.
- **iOS và Android:** ở cùng nguồn, CR Android thấp hơn iOS nhiều lần (ví dụ `premium_pic` 0,04% so với 0,46%). Ô có dưới 10 lượt mua chỉ để đọc chiều.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/paywall_cr_by_source_AA_2026-08-06_2026-10-04.csv` và `paywall_unsourced_payments_AA_2026-08-06_2026-10-04.csv` (SQL `scripts/sql/aa_paywall_cr_by_source.sql`, `aa_paywall_unsourced_payments.sql`).
- **Yếu tố gây nhiễu đã loại:** lượt máy thử, lượt xem trùng, lượt mua không có nguồn (gán lại theo luật đã kiểm ở trên).
- **Yếu tố gây nhiễu chưa loại:** (1) chọn lọc: người tới paywall từ mỗi nguồn là các nhóm khác nhau (người tự bấm so với paywall do hệ thống bật), nên CR theo nguồn không đo hiệu quả của paywall; báo cáo `all_research_inapp_20260915_audit-in-app-full_2026-08.md` (mục 6) ghi cùng cảnh báo và đề nghị A/B theo TỔNG ĐƠN; (2) nguồn có dưới 20 lượt mua (`demo_brush` 15, `intro_offer` 5, `home_banner` 3…) nhiễu; (3) mẫu số của `app_bar` có nhiều lượt mở lại rất nhanh (mục sau).
- **Chạy lại:** cả năm SQL của file này (`aa_paywall_cr_by_source`, `aa_paywall_unsourced_payments`, `aa_paywall_views_before_purchase`, `aa_paywall_prepath_features`, `aa_paywall_appbar_device`, đều trong `scripts/sql/`) chưa khai trong `config/bq_query_registry.json`; hai câu CR quét ≈16 GiB mỗi câu (≈0,10 USD), `scripts/ga4_bq_query.py` cần `--max-gb 20` (theo ghi chú phiên 05/10/2026). Số kỳ này còn nguyên ở CSV đã trích; GA4 của AA xoá bảng sau 60 ngày nên hai kỳ 06/08–04/10 và 23/08–29/09 không kéo lại đúng được nữa. Bảng số tính lại từ CSV bằng `scripts/sql/aa_paywall_retention_20261028/recalc_paywall_conversion.py` (README ghi SQL, CSV và hàm của từng số; chạy lại 28/10/2026 khớp 105 trên 107 chỉ tiêu, hai ô `o_pay_7d` Android lệch do làm tròn).

## Số lượt xem paywall trước khi mua lần đầu

**Loại:** Observation | **Độ tin:** ✅ Verified (số đếm: tính lại từ CSV ngày 28/10/2026; không kèm giải thích)

561 người mua lần đầu có nguồn (06/08–04/10/2026): trung bình số lượt xem CÙNG nguồn paywall tính đến hết lượt xem dẫn tới mua:

| `paywall_source` | Số người mua | Trung bình lượt xem tới lúc mua |
|---|--:|--:|
| onboarding | 126 | 1,00 |
| intro_offer_paywall | 18 | 1,17 |
| demo_brush | 15 | 1,20 |
| app_bar | 107 | 1,74 |
| premium_palette | 64 | 2,17 |
| intro_floating_button | 29 | 2,17 |
| premium_pic | 115 | 2,20 |
| app_launch | 73 | 4,00 (trung vị 2) |

- Chung: trung bình 2,0, trung vị 1; 62,2% mua ngay ở lượt xem đầu tiên của nguồn đó. Gộp mọi nguồn paywall: trung bình 5,6 lượt, trung vị 3. Riêng 506 người dùng mới trong kỳ: 1,98.
- **Giới hạn:** chỉ đếm người mua, không có người không mua, nên không cho biết cần mấy lượt xem để chuyển đổi.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/paywall_views_before_purchase_AA_2026-08-06_2026-10-04.csv` (user đã băm), SQL `scripts/sql/aa_paywall_views_before_purchase.sql`.

## `app_bar`: 41,4% lượt xem là lần mở lại ≤1 giây kể từ lúc thoát paywall khác

**Loại:** Observation | **Độ tin:** ✅ Verified (số đếm: tính lại từ CSV ngày 28/10/2026) · ⚠️ Assumption (cách giải thích: GA4 không có event chạm app bar)

Leader MKT - LuongTD hỏi ngày 01/10/2026 người dùng làm gì trước khi tới paywall có `paywall_source = app_bar`. Trả lời lúc đó chỉ ở dạng quan sát, không kèm đề xuất. Kỳ 23/08–29/09/2026: 4.970 lượt xem của 3.243 user (đã khử trùng; mọi nguồn paywall: 132.675 lượt).

- **Có paywall khác ngay trước:** 96,9% lượt `app_bar` có một lượt xem paywall khác trước đó trong cùng phiên, và 95,8% có `paywall_exit_click` là event paywall liền trước. Đặc điểm này không riêng `app_bar`: các nguồn paywall giữa phiên khác cũng có 92–98% lượt xem với paywall khác trước đó trong phiên.
- **Mở lại rất nhanh:** 2.057 lượt (41,4%) mở ≤1 giây kể từ lúc thoát paywall khác (event paywall liền trước là `paywall_exit_click`); ≤0,5 giây: 28,9%; ≤3 giây: 50,1%. Các nguồn paywall khác: 0,5% (689 trên 127.705 lượt). `app_bar` chiếm 74,9% mọi lượt paywall mở ≤1 giây kể từ một lần thoát (2.057 trên 2.746). Trung vị độ trễ kể từ lần thoát: ≈0,3 giây (iOS), ≈0,5 giây (Android). Chuỗi điển hình theo ghi chú phiên 01/10/2026 (chưa kiểm lại: file đã trích không có event `screen_view`): paywall (app_launch, onboarding…) → thoát → `home_scr_view` → `screen_view` màn `iap` sau 0,15–0,95 giây → `paywall_scr_view` với `app_bar`.
- **Máy tính bảng:** 95,4% lượt mở lại nhanh là máy tính bảng. Tỉ lệ lượt `app_bar` mở lại ≤1 giây theo loại máy: iPad 37,8% (876/2.317), Android tablet 56,0% (1.087/1.942), Android điện thoại 15,4% (92/597), iPhone 1,8% (2/111).
- **Theo bản app:** iOS 43,3% (436/1.007) ở bản 2.1.4 và 31,6% (422/1.334) ở bản 2.1.5; theo ba khoảng ngày, iOS 41,4% (23/08–05/09) → 34,5% (06–19/09) → 29,3% (20–29/09). Android phẳng: 46,0% và 46,7% theo bản; 45,4% · 49,6% · 45,0% theo khoảng ngày. Tương quan với bản 2.1.5; chưa biết bản 2.1.5 đổi gì.
- **Chưa đo được "chạm":** GA4 không có event chạm app bar, nên không phân biệt được người chạm, app tự mở lại hay chạm đúp. Không gọi các lượt này là "người chạm app_bar".
- **Phần còn lại (58,6%, 2.913 lượt, không phải mở lại ≤1 giây):** event có ý nghĩa liền trước là `color_fm_session_end` 22,2%, `home_scr_view` 16,2%, `noti_permission` 9,8%, `collection_scr_view` 7,3%, `myzone_scr_view` 5,1%; trung vị phiên 319 giây; 48,6% chưa vẽ nét nào. Toàn bộ `app_bar`: trung vị phiên 186,5 giây, 58,5% chưa vẽ nét nào, 59,1% xem trong vòng 1 ngày kể từ lúc cài.
- **Kết quả (chỉ tương quan):** tỉ lệ lượt `app_bar` có ít nhất một lượt mua trong 7 ngày kế tiếp (cột `o_pay_7d`; không lọc theo độ dài thời gian theo dõi, nên lượt gần cuối kỳ bị thấp):

  | Nhóm lượt | iOS | Android |
  |---|--:|--:|
  | `app_bar` mở lại ≤1 giây | 1,9% (17/878) | 0,9% (10/1.179) |
  | `app_bar` còn lại | 12,1% (188/1.550) | 1,3% (17/1.363) |
  | Các nguồn paywall khác (so sánh) | 2,0% (1.548/78.860) | 0,45% (221/48.762) |

  Gộp hai nền tảng: `app_bar` 4,7% (232/4.970), nguồn khác 1,4% (1.769/127.622). Lượt mở lại nhanh chuyển đổi ngang mức nền; phần còn lại cao hơn nhiều. Tín hiệu mua đo được chủ yếu trên iOS.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/paywall_prepath_features_AA_2026-08-23_2026-09-29.csv.gz` (một dòng mỗi lượt xem paywall, mọi nguồn, user đã băm) và `paywall_appbar_device_AA_2026-08-23_2026-09-29.csv.gz` (loại máy và bản app của lượt `app_bar`); SQL `scripts/sql/aa_paywall_prepath_features.sql`, `aa_paywall_appbar_device.sql`. Báo cáo onboarding 02/10/2026 (`all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md`, mục 3.5, M5-F9) ghi 40,0% và 95,1% trên tập lượt khác (user cài từ 11/08): cùng hướng.
- **Yếu tố gây nhiễu chưa loại:** quan hệ chỉ là tương quan; chưa tách được người mở vì muốn mua khỏi người bị mở lại ngoài ý muốn.
- **Hệ quả khi trích số `app_bar`:** ghi rõ mẫu số (lượt xem hay user), quy ước ≤1 giây và tách máy tính bảng với điện thoại. CR 1,48% ở mục trên (06/08–04/10) tính trên mọi lượt xem, gồm cả lượt mở lại nhanh; tỉ lệ mở lại nhanh chỉ đo ở kỳ 23/08–29/09.

## Câu hỏi còn mở về `app_bar`

**Loại:** Hypothesis | **Độ tin:** ⚠️ Assumption (GA4 không có dữ liệu để phân định; chưa dùng làm cơ sở sửa app khi chưa có xác nhận của dev)

Chỉ đội sản phẩm/dev app trả lời được ba câu sau:

1. Vị trí nút app bar so với nút đóng paywall trên máy tính bảng: lượt mở lại sau 0,3–0,5 giây có phải là chạm nhầm khi đóng paywall không.
2. Đoạn code nào đặt `paywall_source = app_bar`, và vì sao event thoát mang `paywall_source = unknown` (1.997 trên 97.999 lượt `paywall_exit_click` trong 09/2026, theo `ga4_event_param_values_AA_2026-09-01_2026-09-30.csv`).
3. Bản iOS 2.1.5 đổi gì khiến tỉ lệ mở lại nhanh ở iOS giảm từ 43,3% xuống 31,6%.
