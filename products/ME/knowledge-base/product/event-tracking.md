# Product — Event Tracking của MeUp (ME)

> **Loại:** Product | **Cập nhật:** 29/10/2026 | **Nguồn:** Google Sheet "[MeUp] Event Tracking" của đội sản phẩm (13 tab, đọc ngày 29/10/2026) đối chiếu với GA4 thật `meup-bf64f.analytics_506099324` (60 ngày 30/08–28/10/2026). Bản này thay bản xlsx `[MeUp] Event Tracking.xlsx` (7 tab, tháng 05/2026).
> Đọc khi: dựng/kiểm phễu GA4 cho ME, cần biết một `event_name` hay tham số nghĩa là gì, hoặc trước khi trích CR từ GA4. **Đọc mục "Luật đọc số" trước khi trích bất kỳ con số nào.**

---

## Nguồn và bản lưu

| Thứ | Ở đâu |
|---|---|
| Sheet gốc (đội sản phẩm cập nhật) | https://docs.google.com/spreadsheets/d/13SPvyyghjWB-9dZs15Fff75nUUNurBqjjONl1mgJkAo |
| Bản chụp 13 tab ngày 29/10/2026 (mỗi tab một CSV, giữ nguyên ô) | `products/ME/product-info/event-tracking/sheet-snapshot-2026-10-29/` |
| Danh mục gộp: mỗi event một dòng, kèm trạng thái thật trên GA4 (416 dòng) | `products/ME/product-info/event-tracking/ME_event_catalog_spec-vs-ga4_20261029.csv` |

Sheet là bản **khai**; khi sheet và dữ liệu lệch nhau thì **dữ liệu là cái app đang thật sự gửi**. GA4 của ME chỉ có **60 ngày** (từ 30/08/2026), nên event chỉ bắn trước ngày đó sẽ hiện "chưa thấy" dù từng chạy.

Sheet đọc được bằng service account `mazii-team-bot@mazii-marketing.iam.gserviceaccount.com` (đã được share quyền xem). Đọc lại: Sheets API `values.get` từng tab (quyền `spreadsheets.readonly`); dữ liệu GA4 lấy bằng một truy vấn kiểm kê `events_*` quét ≈0,57 GB (dưới 0,01 USD).

## Các tab trong sheet

Cột chung: `Status` (Đã có / Thêm mới / Mới / Chỉnh sửa / Bỏ), `Screen name`, `Check` Android/iOS, `Event_Name (≤35 ký tự)` theo khuôn `[tên màn]_[function]_[final action]`, `Triggered`, `Param_Type` (Event / User Property), `Params`, `Param_Value`, `Description`, `App Version`, `Note`, `Dev Note`. Một event có nhiều dòng: dòng đầu mang tên event, các dòng sau là tham số.

| Tab | Nội dung | Tên event khai | Đang bắn (15–28/10) | Ngừng trước 15/10 | Chưa thấy trong 60 ngày |
|---|---|---:|---:|---:|---:|
| Hà làm vào đây | AI Coach (bong bóng, lời mời sau bài, phiên chat, quiz) — mục mở sẵn trong link, app bản 1.6.1 trở đi | 24 | 18 | 3 | 3 |
| 1. Onboarding | Onboarding v1 | 23 | 23 | 0 | 0 |
| 1. Onboarding (new) | Onboarding v2 (S0–S9, chọn path/struggle/goal) | 26 | 26 | 0 | 0 |
| New | Tính năng mới: paywall offer/gift, practice, progress, keypoint… | 73 | 33 | 7 | 33 |
| 2. Home | Home | 20 | 15 | 0 | 5 |
| 3. Learning | Roadmap, keypoint (đọc/nghe/làm bài), warm-up | 52 | 36 | 1 | 15 |
| 4. Explore | Khám phá khoá học, tìm kiếm | 15 | 14 | 1 | 0 |
| 5. Habit | Thói quen | 28 | 14 | 11 | 3 |
| 6. Profile | Hồ sơ, cài đặt, đăng nhập, **paywall** | 37 | 26 | 3 | 8 |
| 7. Live Activity | Thẻ màn khoá, nhắc quay lại | 5 | 3 | 0 | 2 |
| 9. Exit feedback | Khảo sát thoát bài | 5 | 5 | 0 | 0 |
| 10. Library | Thư viện, nội dung đã lưu | 31 | 30 | 1 | 0 |
| 11. Confession | Confession | 7 | 7 | 0 | 0 |
| Sheet3 | Các dạng câu hỏi keypoint (single/multi/gap/arrange/record) | 35 | 0 | 0 | **35** |

Cộng theo tên khác nhau: **332 event + 2 user property** (`coach_persona`, `coach_last_session_at`, khai nhầm ở cột tên event). GA4 có **312 tên event** trong 60 ngày: 203 có trong sheet và đang bắn, 27 có trong sheet nhưng đã ngừng, 15 do Firebase tự thu, **66 đang/đã bắn mà sheet chưa khai**. Còn **102 event khai nhưng chưa từng thấy** trong GA4.

---

## Phát hiện cần xử lý

1. **Sự kiện mua gói chưa có trong sheet.** `subscription_completed` (32 user, 39 lượt, 60 ngày) là tín hiệu mua thật nhưng KHÔNG có ở tab nào; sheet chỉ khai `paywall_subscribe_click` (tab Profile) mà dữ liệu chỉ có 1 lượt. Cùng nhóm chưa khai: `subscription_failed`, `paywall_win_back_shown` (354 user), `home_premium_click`. Phễu thanh toán của ME trong `config/ga4_funnels.json` đang dựa vào `subscription_completed`.
2. **Onboarding v2 chưa có event `onboard_v2_*` trong sheet.** `onboard_v2_path_select` (1.321 user), `onboard_v2_courses_loaded` (1.293), `onboard_v2_complete` (1.270) đang bắn nhưng chỉ tab "1. Onboarding (new)" khai `obd_*`. Cắt hai luồng bằng tham số `onboard_version` (`v2` có trên các event `obd_*` mới).
3. **`app_error` 6.994 user, 68.274 lượt (60 ngày), không có trong sheet.** Mức này cao so với mọi event khác — nên hỏi đội dev đây là gì (lỗi mạng? crash không nghiêm trọng?) trước khi đọc phễu.
4. **Event ngừng bắn đột ngột** (có trong sheet, lần cuối thấy trước 15/10): cụm `practice_hub_*` / `prac_quiz_*` (ngừng 24–26/09), cụm `habit_edit_*` / `habit_manage_*` (ngừng 08–09/10), `coach_quiz_run` (24/09), `coach_open_silent` (05/10), `keypoint_exs_result_view` (24/09). Có thể tính năng bị tắt/đổi tên hoặc bản app mới bỏ — chưa rõ, hỏi đội sản phẩm; đừng đưa các event này vào phễu.
5. **Tab Sheet3 (35 event dạng câu hỏi keypoint) chưa bắn event nào.** Event thật của phần luyện tập là `keypoint_exs_*` và `prac_quiz_*`, tên khác với khai.
6. **Sheet khai nhưng chưa bắn** nhiều trong tab New (33), Learning (15), Home (5): đang chờ dev hoặc chưa phát hành.
7. **Tham số khai nhưng chưa thấy trong dữ liệu** (14 event, xem cột `tham_so_khai_nhung_chua_thay`): ví dụ `paywall_scr_view` khai `course_id/course_name` nhưng dữ liệu chỉ có `source`, `paywall_*`; `keypoint_complete_scr_view` khai `mode`. Phễu cắt theo `source` (có thật), không cắt theo `course_id`.

## Event cốt lõi đang dùng được (đo trên dữ liệu 60 ngày)

| Việc | Event (user 60 ngày) | Ghi chú |
|---|---|---|
| Mở app lần đầu | `first_open` (7.089) | Firebase tự thu; `splash_scr_view` nhiều user hơn (8.037) nên dùng `first_open` làm mốc |
| Onboarding | `obd_welcome_scr_view` (6.872) → `obd_age_select` (6.383) → `obd_course_select` (6.029) → `home_scr_view` (4.526) | `age` có 5 giá trị; `path_selected` có 36 giá trị |
| Học một bài | `roadmap_scr_view` (6.587) → `keypoint_intro_scr_view` (5.279) → `keypoint_read_scr_view` (5.720) → `keypoint_complete_scr_view` (3.152) → `keypoint_complete_click` (1.895) | `keypoint_read_scr_view` nhiều user hơn `keypoint_intro_scr_view` vì vào thẳng từ nơi khác |
| Thói quen | `habit_start_scr_view` (4.175) → `habit_start_add` (3.058) | |
| Paywall | `paywall_scr_view` (952) → `paywall_plan_click` (86) → `paywall_upgrade_click` (66) → `subscription_completed` (32) | tham số `source` (8 giá trị, vd `home_premium_button`, `habit_full_slot`), `product_id`, `price` (VND, vd `699.000đ`) |
| Paywall phụ | `paywall_gift_scr_view` (3.340), `paywall_offer_scr_view` (2.896) → `paywall_offer_claim_click` (244) | Khác `paywall_scr_view`, đếm riêng |
| Xoá app | `app_remove` (435) | Android |

## Luật đọc số

- **Doanh thu và số đơn không lấy từ GA4:** `subscription_completed` không mang giá trị tiền. Lấy từ Business Metrics / store, rồi đối chiếu số đơn trước khi trích CR.
- **Cột `ban_app_cuoi` trong danh mục là chuỗi lớn nhất theo thứ tự chữ**, không phải theo số phiên bản (vd iOS hiện `99.0.0`, chưa rõ nghĩa). Chỉ dùng để biết có ghi nhận bản app, không dùng để suy bản mới nhất.
- **`trang_thai_ga4` tính trên cửa sổ 60 ngày:** "đang bắn" = có lượt trong 15–28/10/2026; "đã ngừng" = lần cuối thấy trước 15/10; "chưa thấy" = không có lượt nào từ 30/08 (có thể đã chạy trước đó).
- **Tên event phải khớp đúng dữ liệu đang chạy:** không tự sửa tên trong phễu; đổi tên chỉ làm được ở code app.
- Số user ở đây là `user_pseudo_id` khác nhau; một người đổi máy được đếm hai lần.

## Cập nhật lần sau

1. Đọc lại 13 tab (Sheets API, quyền xem) và ghi đè bản chụp trong `sheet-snapshot-<ngày>/`.
2. Chạy lại truy vấn kiểm kê `events_*` của `meup-bf64f.analytics_506099324` (dry-run trước, trần 3 GB) rồi dựng lại danh mục gộp.
3. Cập nhật mục "Phát hiện" và bảng tab ở trên; kiểm lại tên event trong `config/ga4_funnels.json` (khối `ME`) khi sheet đổi.
