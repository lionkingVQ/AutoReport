---
title: "SOP: Đánh giá hiệu quả tính năng dài kỳ (YTD) cho một app Migii"
date: 2026-10-06
role: product
tags: [sop, feature-effectiveness, ga4, bigquery, methodology]
---

# SOP: Đánh giá hiệu quả tính năng dài kỳ (YTD) cho một app Migii

Quy trình đã dùng cho [[2026-10-06-topik-feature-effectiveness-t1-t9]]. Áp dụng được cho HSK, JLPT, TOEIC: chỉ cần đổi product, bảng BQ, mapping event và các bẫy tracking riêng của từng app (mục 9).

**Output chuẩn:** 3 file trong `reports/analysis/`
- `YYYY-MM-DD-[app]-feature-effectiveness-t1-tN.md`: báo cáo chính.
- `.xlsx`: bảng số theo tháng, mỗi sheet một bảng.
- `.html`: dashboard biểu đồ, **bắt buộc có phụ lục "Phương pháp & cách lấy dữ liệu"**.

---

## Bước 0. Kiểm tra cái đã có, KHÔNG làm lại ⚠️

Làm bước này trước khi chạy bất kỳ query nào. Cái gì đã có và còn đúng kỳ thì dùng lại, chỉ làm phần còn thiếu.

| Kiểm tra | Cách kiểm tra | Nếu đã có |
|---|---|---|
| **Báo cáo YTD của app đã tồn tại chưa** | `ls reports/analysis/ \| grep -i "[app]-feature-effectiveness"` và `git log --oneline -- 'reports/analysis/*[app]-feature-effectiveness*'` | Đọc file. Nếu đúng kỳ thì chỉ bổ sung phần thiếu hoặc cập nhật tháng mới, không dựng lại. *(Ví dụ: HSK T1–T9 đã có ở [[2026-10-06-hsk-feature-effectiveness-t1-t9]], commit `1aab0af`.)* |
| Đánh giá post-launch từng tính năng | `ls reports/analysis/ \| grep -i [app]` (các file `*-evaluation.md`, `*-funnel.md`, `*-root-cause.md`) | Dùng lại KPI, kết quả, verdict cho Scorecard. **Không tính lại** |
| Báo cáo upsell/renewal, data brief quý | `reports/analysis/*[app]-upsell-renewal*`, `*[app]-q4-planning-data-brief*` | Lấy số đơn, doanh thu SKU, retention cohort từ đó |
| Dashboard GA4 tháng | `docs/dashboards/ga4/[app]/2026-MM-ga4-dashboard-[app].html` | Dùng để đối chiếu MAU, DAU/MAU, không query lại |
| Doanh thu tháng | `reports/monthly/marketing/migii-[app]/`, `reports/quarterly/marketing/migii-[app]/` | Lấy trực tiếp, không tự tính từ event |
| Action log tính năng | `data/operational/product/q-actions/2026-*-[app]-action-converted.md` | Nguồn danh sách tính năng, KPI, kết quả trước/sau |
| Tracking inventory | `reports/analysis/*[app]-event-tracking-*`, `data/operational/product/migii-[app]-event-tracking.md` | Dựng mapping tính năng → event từ đây |
| Bẫy tracking đã biết | Memory `topik-bq-tracking-gotchas`, `hsk-bq-purchase-tracking-gotchas`, mục 9 của SOP này | Áp dụng ngay, không tự phát hiện lại |
| Dữ liệu đơn hàng gốc | `data/raw/purchase-history-*.xlsx` (sheet theo app) | Dùng bản mới nhất; nếu cũ hơn kỳ đánh giá thì xin BO file mới |

**Quy tắc:** trong báo cáo mới, ghi rõ phần nào **dùng lại** (kèm wikilink nguồn) và phần nào **tính mới**.

---

## Bước 1. Chuẩn bị

1. Chạy `git pull origin main`.
2. Đọc `strategy/` (bắt buộc theo CLAUDE.md) và plan quý/năm của app để lấy KPI (D30, CR, practice adoption, TOS, ARPPU, DAU/MAU…).
3. Từ action log, lập danh sách tính năng ra mắt hoặc cập nhật trong kỳ, gồm tháng, KPI, kết quả đã có.

## Bước 2. Kiểm tra dữ liệu BigQuery có từ ngày nào

```sql
SELECT MIN(_TABLE_SUFFIX) mn, MAX(_TABLE_SUFFIX) mx FROM `<project>.<dataset>.events_*`
```

| App | Bảng BQ | Có dữ liệu từ (kiểm tra 06/10/2026) |
|---|---|---|
| TOPIK | `migiitopik.analytics_309406280` | 06/08/2026 |
| HSK | `migii-hsk.analytics_283900292` | 07/08/2026 |
| JLPT / TOEIC | `mytest-1cbde.analytics_217236032` / `analytics_267232539` | chưa kiểm tra |

- **Xu hướng dài kỳ:** dùng **GA4 Data API** (`ga4_run_report`, `product=<app>`), vì API có đủ các tháng.
- **BigQuery:** chỉ dùng cho giai đoạn có export, để phân tích sâu (retention, người mua, phân khúc).
- Khi kỳ chạm các ngày gần nhất, thêm `OR _TABLE_SUFFIX LIKE 'intraday_%'`.

## Bước 3. Loại user thụ động (bắt buộc, áp dụng cho mọi chỉ số)

- **Event thụ động:** `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`.
- **Rà event tự động trước khi chốt định nghĩa:** chạy BQ đếm user-ngày chỉ có các event không kèm `user_engagement` (theo `event_name`). Event hệ thống bị đổi tên có thể lọt qua danh sách trên. Ví dụ TOPIK: event `EPS` (~600 user-ngày/ngày) làm DAU/MAU T9 từ 7,75% thành 8,76%. Đối chiếu thêm DAU/MAU tính chỉ bằng `user_engagement|screen_view`; nếu lệch >0,3pp thì phải tìm event gây lệch.
- **GA4 API:** MAU chủ động = `activeUsers`, `dimensions=month`, `dimension_filter=eventName*=(user_engagement|screen_view)`.
- **BigQuery:** CTE giữ user/ngày có ≥1 event ngoài danh sách trên; mọi query khác JOIN vào CTE này.
- **Đối chiếu:** MAU chủ động trên BQ so với GA4 cùng tháng. TOPIK lệch 0,4%; HSK lệch khoảng 10% (BQ cao hơn). Ghi độ lệch vào phụ lục.
- **Không trộn mẫu số GA4 và BQ** trong cùng một chỉ số.

## Bước 4. Kéo dữ liệu GA4 theo tháng

Tham số chung: `start_date=2026-01-01`, `end_date=<cuối kỳ>`, `product=<app>`.

**Lưu ý trước khi query:**
- Toán tử `*=` là regex **full-match**: viết `theory_gram_.*`, không viết `theory_gram_`.
- Chạy một lần `dimensions=eventName, limit=700` cho cả kỳ để lấy danh sách event thật. Dựng mapping tính năng → regex từ danh sách đó, bỏ các event impression hoặc tự động (banner view, onboarding, home card view…).
- **Ghi lại nguyên văn tham số và SQL** của từng query để đưa vào phụ lục.

| Nhóm chỉ số | dimensions | metrics | dimension_filter |
|---|---|---|---|
| MAU chủ động | `month` | `activeUsers,newUsers,userEngagementDuration,sessions` | `eventName*=(user_engagement\|screen_view)` |
| MAU thô | `month` | `activeUsers,newUsers,eventCount` | – |
| Reach + độ sâu (lặp cho từng tính năng) | `month` | `activeUsers,eventCount` | `eventName*=<regex tính năng>` |
| Completion | `month,eventName` | `activeUsers,eventCount` | `eventName*=(<các event start\|submit>)`, `limit=600` |
| Phễu premium | `month,eventName` | `activeUsers,eventCount` | `eventName*=(unlock_scr_view\|unlock_upgrade_click\|premium_.*_scr_view\|purchase_initiated\|popup_after_premium…)` |
| Nguồn paywall | `month,customEvent:source` | `activeUsers,eventCount` | `eventName==premium_payment_scr_view` (lặp với `unlock_scr_view`, `unlock_upgrade_click`) |
| Practice adoption | `month` | `activeUsers` | regex gộp các kỹ năng luyện tập |
| Event riêng (đề dự đoán, event marketing…) | `month,eventName` | `activeUsers,eventCount` | regex các event đó |

**Công thức:**
- Reach = user tính năng / MAU chủ động.
- Độ sâu = eventCount / user.
- Completion = user done / user start (cùng tháng).
- Tỷ lệ unlock → upgrade = user `unlock_upgrade_click` / user `unlock_scr_view` (cùng source).

## Bước 5. Phân tích sâu trên BigQuery (giai đoạn có export)

| Query | Định nghĩa |
|---|---|
| Đối chiếu user thô và chủ động | Đếm user theo tháng: tổng, có ≥1 event chủ động, % thụ động |
| Retention theo tính năng | d0 = ngày đầu dùng tính năng (chừa ≥7 ngày cuối kỳ). D1 = active ngày d0+1; W1 = active ít nhất một ngày trong d0+1…d0+7. So với baseline toàn app |
| Lift người mua | Buyer = proxy người mua của app (mục 9), lấy timestamp mua đầu tiên. Tính năng "dùng trước khi mua" = event có `ts < thời điểm mua`. Lift = %buyer / %non-buyer |
| Phân khúc | Free/Premium (user property premium), level (giá trị phổ biến nhất của user). Reach tính năng theo từng phân khúc |
| DAU/MAU, practice adoption | Tự tính DAU trung bình / MAU. **Không dùng `dauPerMau` theo tháng của GA4** (ra số vô nghĩa) |

SQL đầy đủ nằm trong phụ lục dashboard [[2026-10-06-topik-feature-effectiveness-t1-t9]] (file `.html`, mục "Truy vấn mẫu"). Khi dùng lại, đổi tên bảng, mapping và proxy người mua.

> Retention và lift là **tương quan**, chỉ dùng để so sánh tương đối giữa các tính năng. Luôn ghi caveat này trong báo cáo.

## Bước 6. Đơn hàng và doanh thu

**Đơn hàng:** `data/raw/purchase-history-*.xlsx`, sheet theo app (`TOPIK`, `HSK`).
- Unpivot các cột `goi_mua_i / order_id_i / thoi_gian_tao_i` (định dạng `%d/%m/%Y %H:%M`, GMT+7).
- Dedupe theo `order_id`, lọc theo kỳ.
- Nhóm SKU bằng regex (Premium, Đề dự đoán, MIA/AI, Video, EPS…). Kiểm tra các SKU tăng đột biến, có thể là quà hoặc sự kiện (ví dụ `mia_25uses` của TOPIK T9, `mia_custom` của HSK).

**Lưu ý:** file chỉ chứa user có ≥1 giao dịch từ 01/01/2026. Số giao dịch phát sinh trong năm 2026 là đầy đủ, nhưng renewal tính trên toàn bộ dữ liệu sẽ bị thổi phồng.

**Doanh thu tháng:** lấy từ báo cáo marketing. Không tính từ `purchase_completed`.

## Bước 7. Scorecard tính năng ra mắt trong kỳ

Mỗi dòng gồm tháng, tính năng, KPI (action log/PRD), kết quả, verdict, khuyến nghị.
- Kết quả: lấy từ báo cáo đánh giá đã có (Bước 0). Nếu chưa có thì tính so sánh trước/sau bằng GA4 và số đơn SKU.
- Verdict 🚦: 🟢 Giữ / Đạt · 🟡 Tối ưu / Một phần · 🔴 Dừng / Không đạt / Rủi ro.
- Liệt kê các tính năng **có trong plan/chiến lược nhưng chưa triển khai**, kèm cảnh báo nếu lệch chiến lược.

## Bước 8. Viết output

**Cấu trúc file .md:**
1. TL;DR (bảng 5–7 kết luận + ưu tiên).
2. Bối cảnh, nguồn dữ liệu, bảng nền tảng theo tháng (MAU, NU, engagement, practice adoption, doanh thu).
3. A. Tính năng lõi: Reach, Độ sâu, Completion, Paywall, Đơn hàng SKU, BQ (retention, lift, phân khúc).
4. B. Scorecard.
5. C. Ma trận Reach × Giá trị.
6. D. Tracking issues.
7. E. Khuyến nghị (Action / Owner / Priority).
8. F. Cross-check chiến lược.
9. Phụ lục: mapping event, phương pháp, caveat.
10. Related (wikilinks).

**File .xlsx** (openpyxl), mỗi sheet một bảng: Nền tảng · Reach · Users · Độ sâu · Completion · Phễu premium · Nguồn thanh toán · Unlock theo source · Đơn hàng SKU · Event riêng · BQ đối chiếu · BQ retention · BQ người mua · BQ phân khúc · Scorecard. Dòng đầu mỗi sheet ghi nguồn và định nghĩa.

**File .html:** dùng lại file `.html` TOPIK hoặc HSK làm template.
- Toàn bộ số liệu nằm trong một biến `const D = {...}` ở thẻ `<script>`. Thay biến này và sửa phần text/insight.
- Biểu đồ dùng Chart.js (cdnjs), palette dataviz, hỗ trợ sáng/tối.
- Phụ lục bắt buộc gồm:
  - nguồn dữ liệu;
  - lọc user thụ động;
  - định nghĩa chỉ số;
  - mapping event;
  - truy vấn mẫu (dạng `<details>` thu gọn được);
  - caveat;
  - checklist tái lập.

**Ghi chú dữ liệu ngay dưới từng bảng:** khi một bảng có số bất thường (đột biến, gãy theo version, lỗi tracking, số không so được), ghi nguyên nhân **ngay dưới bảng đó** trong cả 3 file: khối `> 📝 Ghi chú dữ liệu` trong .md, khối ghi chú dưới bảng trong .html, và dòng ghi chú đầu sheet trong .xlsx. Mục Tracking issues chỉ là bảng tổng hợp, không thay thế ghi chú tại chỗ. Mỗi ghi chú nêu: nguyên nhân, version/commit hoặc ngày bắt đầu và kết thúc, chỉ số nên dùng thay thế. Nếu chưa rõ nguyên nhân thì ghi "chưa rõ".

**Cách tìm nguyên nhân khi số đột biến:**
1. Tách theo event: event nào chiếm phần lớn số đếm.
2. Tách theo `appVersion` và nền tảng (GA4: `dimensions=eventName,appVersion,streamName`) để tìm version bắt đầu hoặc hết lỗi.
3. Tìm chỗ log trong code app: `git grep <tên enum event> origin/develop`, rồi `git log -S <tên enum>` để tìm commit thay đổi. Lỗi hay gặp là log trong `build()` thay vì `initState()`.
4. Đối chiếu với chỉ số không bị ảnh hưởng (số user, completion theo user, reach) để kết luận hành vi thật có đổi hay không.

**Kiểm tra trước khi xong:**
- MAU chủ động BQ so với GA4.
- Reach tính năng lớn nhất so với báo cáo cũ.
- Mở HTML trên browser: console không lỗi, mobile không tràn ngang, dark mode hoạt động.
- Gõ `end` để commit (add từng file, verify `git status`).

---

## 9. Bẫy tracking riêng từng app

### TOPIK (chi tiết: memory `topik-bq-tracking-gotchas`)
- **Nút nâng cấp Luyện tập đổi event từ v1.9.99:** `practice_unclock_click` (không có `source`) → `paywall_topik_view_scr`. Tỷ lệ unlock→upgrade và nguồn thanh toán của Luyện tập phải gộp event này; khi một source tụt đột ngột, luôn tách theo `appVersion` trước khi kết luận.
- **Event tự động `EPS`** (param `previous_os_version`/`previous_app_version`, không kèm `user_engagement`) phải đưa vào danh sách thụ động trên BQ, cùng `first_open`.
- Param `level` bị ghi đè bởi level của user. Trên GA4 API, `customEvent:level` là `(not set)` khoảng 97%, nên chia level chỉ làm được trên BQ (giá trị int 1/2/3).
- **Proxy người mua:** `popup_after_premium` (in-app, khoảng 60% đơn VN). `purchase_completed` bị spam ở TW.
- Premium V2 (`premium_screen_view`, từ cuối T5/2026) không gắn `source`; `purchase_initiated` chỉ có từ T5.
- `document_*` gần như về 0 từ T8/2026. `roadmap_started_click` giảm khoảng 1/2 từ v2.0.26. `vocab_widget_open_click` = 0.

### HSK (chi tiết: memory `hsk-bq-purchase-tracking-gotchas`)
- **Stream:** GA4 có 2 stream app (`Migii HSK` = iOS, `Migii HSK Android`) và 1 stream web. Lọc hoặc cộng theo `streamName`.
- **Paywall:** `source` trên các màn premium/unlock chỉ có từ cuối T8/2026, nên không gán được paywall theo tính năng cho T1–T7. Thay bằng `survey_after_purchase_*` (lý do mua).
- **Proxy người mua:** `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*` ∪ `midautumn_spin` (lượt quay Trung thu 22–27/9/2026 chỉ cấp cho người mua trong kỳ; 57 người quay nhưng chỉ 37 có event mua). Khi có sự kiện tương tự, thêm event "chỉ người mua mới có" của sự kiện đó vào proxy. **Không dùng** `purchase_success_click` (hỏng từ v2.3.45). `purchase_completed` = 0 trên iOS.
- **Premium:** `is_premium` chỉ có trên khoảng 9% event, nên phân khúc Premium chỉ là proxy.
- **Spam / phình event:**
  - Từ v2.3.45, `theory_*_scr_view` bắn khi mở tab, nên reach Lý thuyết phải đo bằng event cấp bài (unit/test/flc).
  - Màn Shooter (v2.3.47–2.3.50) spam `theory_vocab_scr_view` / `home_scr_view`, nên chỉ đếm user hoặc session.
  - Thi thử và Ngữ pháp spam 40–80 event/user (nặng nhất trên iOS) vì `trial_exam_full_doing_scr_view` và `theory_gram_unit_scr_view` được log trong `build()`: mỗi lần vẽ lại màn hình là thêm 1 event. Commit `9c5d4d65` (KB-3199) chuyển sang `initState()`; hết lỗi từ **v2.3.30** (Ngữ pháp, T6) và **v2.3.34** (Thi thử, T7). Không so độ sâu qua mốc này; dùng reach và completion.
  - `trial_exam_full_result_scr_view`: ~15 event/user ở v2.3.20–2.3.23 (log trong `build()`); chỉ 20–60% user nộp đề có event ở v2.3.24–2.3.30 (trùng commit `de91b270`); ổn định từ v2.3.31. Đo completion Thi thử bằng doing → submit.
  - `hskk_trial_exam_result_scr_view` vẫn log trong `build()` (tính đến 06/10/2026): chỉ đếm user, không đếm event.
  - `theory_vocab_test_result_scr_view` mất từ v2.3.47.
- **Lịch vận hành** (kiểm soát khi đọc T8–T9):
  - Thi online chỉ mở 29–31/8 và 12–18/9.
  - Đề dự đoán (`forecast_*`) tắt từ 14/9.
  - Vòng quay Trung thu chạy 22–27/9. Loại 18–21/9 (test nội bộ).

### Chung cho mọi app
- So sánh trước/sau một release thì kiểm soát lịch campaign và ngày rollout (bỏ 1–2 ngày đầu), tách iOS/Android.
- Event `*_scr_view` có thể được log dạng `screen_view` + `firebase_screen` trong BQ, nên số đếm có thể lệch so với GA4 API theo eventName. Chọn một nguồn cho mỗi chỉ số.

## Related
- [[2026-10-06-topik-feature-effectiveness-t1-t9]] · [[2026-10-06-hsk-feature-effectiveness-t1-t9]]
- [[workflow-guide]] · [[skill-catalog]]
