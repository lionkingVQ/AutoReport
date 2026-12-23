# Artasy — nghiên cứu hành vi hủy gia hạn iOS (20/10/2026): mã dựng số

KB trích: `products/AA/knowledge-base/insights/subscription-renewal-cancel.md` (§3 nguồn 2 và §4). Yêu cầu của Leader MKT - LuongTD ngày 20/10/2026: người đăng ký iOS tắt tự gia hạn vào lúc nào, khác gì người không tắt.
Phạm vi: 25/08–05/10/2026 (thông báo máy chủ của App Store có từ 25/08; bản sao DB admin dừng ở 05/10 17:50 UTC). Giờ trong mã là UTC.

## Con số trong KB → file sinh ra

Phần A–K là các phần của `core_checks.py`; chạy xong nó in bảng "mục KB | tính lại | KB | khớp?". Đã chạy lại 28/10/2026 trên gói dữ liệu của máy dựng: **58 số, 0 lệch**. Cả sáu mô-đun cũng đã chạy lại từ mã trong thư mục này trên một bản sao gói dữ liệu và cho sổ test giống bản gốc (`content_features` 492/492 dòng, `buyer_landmark` 489/489, `engagement_cc` 403/403, `friction_entitlement` 129/129, `moment_map` giống từng bảng; `renewal_tenure` giống trừ 3 ô có lấy mẫu lại, lệch ở chữ số thập phân thứ 2–3).

| Số trong KB | Mã dựng | Ghi chú |
|---|---|---|
| §3 nguồn 2: 199 lần `AUTO_RENEW_DISABLED` (theo gói), vị trí trong chu kỳ lúc tắt 14/9/11/60/6%, ngày 22/09 chỉ 14 thông báo và 0 lần tắt | `sql/f1a_webhooks.sql` → `core_checks.py` J | khớp |
| §3 nguồn 2: 365 người mua lần đầu tắt trong 1 giờ/24 giờ/7 ngày (6,6 · 9,9 · 15,6%), theo gói; 301 người mua đến 28/09 | `build_panel.py` (`panel_buyers.csv`) → `core_checks.py` J | khớp |
| §4: 385 người mua mới, 188 ca tắt, 1.311 đối chứng; `user_id` GA4 khớp `user.id` DB 108/108 | `build_panel.py`, `make_parquet.py`, `sql/g3_purchase_events.sql` → `core_checks.py` B, D, K | khớp |
| §4 khối lượng dùng: phút tô 26,6 so với 52,6, phiên 5,2 so với 9,2, OR 0,58 (0,44–0,77), các lần lặp lại, kỳ sau n = 35 OR 0,79, ngày 8–14 OR 0,89, không tô 14 ngày 45% so với 41% | `core_checks.py` C, I; sổ test đầy đủ: `modules/engagement_cc` | khớp |
| §4 độ gần đây 173 so với 164 giờ (p = 0,33) | sổ test `modules/engagement_cc`, cột `g_hsl` | **chưa dựng lại đúng số**: sổ hiện có cho 249 so với 235 giờ (T0001, p = 0,35) và 189 so với 181 giờ (T0290, p = 0,33) |
| §4 không khác sau chỉnh khối lượng: tranh premium, hoàn thành, số chủ đề, độ mới, tô lại (OR 0,91–1,06) | `core_checks.py` E; `modules/content_features` | khớp |
| §4 crash, Cài đặt, cập nhật bản app, xem paywall/intro offer | `core_checks.py` F; `modules/friction_entitlement` | khớp |
| §4 ngay lượt mua: 80% so với 19,5%, OR 42, trung vị ≈1 phút | `core_checks.py` B, F | khớp; 80% và OR 42 tính trên 35 ca có GA4 phủ 24 giờ, còn tổng số lần tắt trong 24 giờ đầu là 40 |
| §3/§4 lần tắt gói năm trải trên nhiều tháng (14/43 trong 30–90 ngày, 14/43 từ 90 ngày) | `core_checks.py` A; `modules/moment_map`, `modules/renewal_tenure` | khớp |
| §4 giả thuyết `app_bar` 9/46 (19,6%) và mua sau cài ≥24 giờ 12,2% | `core_checks.py` D, G; `modules/buyer_landmark` | khớp |
| §5 "bảng phản hồi trong app có 259 dòng, 4–5 sao" | `pull_db_user_tables.py` (bảng `user_feedbacks`) | 259 dòng là phản hồi của 249 user trong panel (không phải cả bảng 4.869 dòng); 248/259 là 4–5 sao, 11 dòng 1–3 sao |

Các mục §2, §4 phần "mô tả theo ghi chú 19/10" và §5 (khảo sát huỷ Android) không thuộc thư mục này: xem `scripts/sql/aa_admindb_subscription_20261018/`. Số từ App Store Connect/Play Sales: `scripts/sql/aa_subscription_asc_play_20261028/`.

## Đầu vào

- **DB admin `artasy`** (MySQL, chỉ đọc, cần mạng nội bộ/VPN; khoá ở `config/admin-db-AA-credentials.json`, không theo git): `purchase_webhook_messages`, `purchase`, `user`, `device`, `user_picture_action`, `picture` (+ chủ đề, bộ sưu tập), `gems_transaction`, `picture_gift`, `user_mission_progress`, `notification`, `post`, `post_like`, `comment`, `user_follow`, `post_pin`, `user_feedbacks`, `survey`, `log_gen_picture_by_ai`, `user_collection_un_lock`, `user_event_process`, `purchase_log`. Bản sao đứng yên từ 05/10 17:50 UTC nên kéo lại cho cùng dữ liệu (kiểm `SELECT MAX(created_at) FROM purchase` trước).
- **GA4 BigQuery** (iOS, 14/05–19/10/2026; liên tục chỉ từ 21/08): sự kiện thô của các user trong panel.

## Chạy lại (từ gốc repo; `<W>` = `products/AA/scratchpad/cancel-behavior-20261020`, thư mục làm việc không theo git)

1. Thư viện phân tích: `python -m pip install -r scripts/sql/aa_cancel_behavior_20261020/requirements.txt`
2. DB: chạy `scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_cancel_behavior_20261020/sql/f1a_webhooks.sql --format csv --out <W>/data/f1a_webhooks.csv`, tương tự `f1b_purchases.sql` → `data/f1b_purchases.csv`.
3. `python -X utf8 scripts/sql/aa_cancel_behavior_20261020/build_panel.py` → `data/panel_*.csv` (kỳ trả tiền, ca tắt, đối chứng, người mua mới).
4. `python -X utf8 scripts/sql/aa_cancel_behavior_20261020/pull_db_user_tables.py` → `data/db_*.csv` (hành vi theo user; câu SQL có danh sách ID được sinh lúc chạy vào `<W>/sql/`, ngoài git).
5. GA4 (BigQuery tính tiền theo byte quét, có dry-run và trần `--max-gb`): `build_ga4_id_queries.py --step map` rồi chạy lệnh nó in ra; `run_g2.py` (14 lượt kéo theo cửa sổ ngày); `build_ga4_id_queries.py --step extra` và `--step has_action`; `sql/g3_purchase_events.sql` bằng `scripts/ga4_bq_query.py`.
6. `python -X utf8 scripts/sql/aa_cancel_behavior_20261020/make_parquet.py` → `data/pq/*.parquet` (bảng `anchors`, `buyers`, `periods`, `ga_raw`...).
7. `python -X utf8 scripts/sql/aa_cancel_behavior_20261020/core_checks.py` (hoặc `--part J,K` cho phần chỉ cần CSV của bước 2–3).
8. Sổ test đầy đủ của từng mô-đun (kế hoạch kiểm định `plan.md` viết trước khi chạy): `modules/buyer_landmark` 01→04 · `modules/content_features` 01→02 · `modules/engagement_cc` `build_features` → `run_analysis` → `run_analysis2` · `modules/friction_entitlement` 00→02 · `modules/moment_map` `prep` → `lifetable` · `modules/renewal_tenure` 01 → 01b → 02 → 03. Kết quả ghi vào `<W>/out/<mô-đun>/`.

## Lưu ý khi tái lập

- **GA4 của AA tự xoá bảng ngày sau 60 ngày** (xem `products/AA/knowledge-base/data-notes/global.md`): các bảng 21/08–19/10 không kéo lại được sau khi hết hạn. Gói dữ liệu đã dựng (~480 MB, có ID người dùng nên KHÔNG theo git) nằm ở `<W>` trên máy dựng; bước 5 chỉ chạy lại được cho phần còn trong 60 ngày. DB admin không có hạn này.
- Mã đã bỏ đường dẫn tuyệt đối: dữ liệu và kết quả đọc/ghi ở `<W>` (đổi bằng biến môi trường `CANCEL_STUDY_WORKDIR`), xem `paths.py`.
- Bốn câu SQL tĩnh ở `sql/` không có ID. Các câu có danh sách ID (`f2_*`, `g1`, `g2_*`, `g4`, `g5`) do `pull_db_user_tables.py`, `run_g2.py`, `build_ga4_id_queries.py` sinh lúc chạy; không đưa vào repo.
- Sáu mô-đun chạy ngày 20/10; số đầu bảng trong KB là bản chạy lại bằng `core_checks.py` trên cùng gói dữ liệu (phần A–I là các đoạn kiểm lại ngày 20/10, phần J–K là các đoạn đếm lại ngày 28/10).
- Các `plan.md` và mã trong thư mục này dẫn «README §1/§2/§3» (định nghĩa ca và đối chứng, gói dữ liệu, luật phủ GA4 và kiểm duyệt dữ liệu) là README gốc của `<W>`, không theo git nên không nằm trong repo; README này không thay được. Chưa có bản làm sạch của các mục đó trong repo.
