# Product — Event Tracking của Artasy (AA)

> **Cập nhật:** 28/10/2026 (bổ sung mục "Quảng cáo trong app (từ bản 2.1.6, dữ liệu 12–13/10/2026)"; các mục còn lại giữ bản 02/10/2026) | **Nguồn:** Google Sheet "[Artasy] Event Tracking_DebugView" của đội sản phẩm (17 tab, đọc toàn bộ ngày 02/10/2026) đối chiếu với GA4 BigQuery `artasy-68fd4.analytics_479360879`; mục quảng cáo trong app: `products/AA/Raw Data/GA4/adhoc/ga4_ad_events_by_country_AA_2026-09-01_2026-10-13.csv` | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: dựng phễu GA4 cho AA, cần biết một `event_name` hay tham số nghĩa là gì, hoặc trước khi tính CR từ GA4. **Đọc mục "Luật đọc số" trước khi trích bất kỳ con số nào.** Bản này thay bản 10/09/2026.

---

## Nguồn và bản lưu

| Thứ | Ở đâu |
|---|---|
| Sheet gốc (đội sản phẩm cập nhật) | https://docs.google.com/spreadsheets/d/1mQSE-w34zu5AM7o7yIEWBwRbBMT_FeuvL8x1xG3DLDY |
| Bản chụp 17 tab ngày 02/10/2026 | `products/AA/product-info/event-tracking/sheet-snapshot-2026-10-02/` (mỗi tab một CSV) |
| Danh mục gộp: mỗi event một dòng, kèm trạng thái thật trên GA4 | `products/AA/product-info/event-tracking/AA_event_catalog_spec-vs-ga4_20261002.csv` (632 dòng) |
| Kiểm kê GA4: mọi event đã bắn × nền tảng, lần đầu/cuối thấy, lượt 09/2026, tên tham số | `products/AA/Raw Data/GA4/adhoc/ga4_event_inventory_AA_2025-01-01_2026-10-01.csv` |
| Giá trị tham số thật 01–30/09/2026 (12 giá trị phổ biến nhất mỗi tham số) | `products/AA/Raw Data/GA4/adhoc/ga4_event_param_values_AA_2026-09-01_2026-09-30.csv` |
| Chạy lại | `python scripts/bq_extract.py --product AA --only aa_ga4_event_inventory --period 2025-01-01:2026-10-01` (≈22 GiB) và `… --only aa_ga4_event_param_values --period 2026-09-01:2026-09-30` (≈7 GiB); cả hai dưới 0,2 USD. Cửa sổ nằm trong `scripts/sql/aa_event_inventory.sql`, `aa_event_param_values.sql`, nên muốn kỳ mới thì sửa ngày trong hai file đó |

Sheet là bản khai; khi sheet và dữ liệu lệch nhau thì **dữ liệu là cái app đang thật sự gửi**. BigQuery chỉ có dữ liệu **từ 14/05/2026**, nên event chỉ dùng trước ngày đó (Halloween 2025, Giáng sinh 2025, các tab DebugView 05–08/2025) không kiểm được.

## Các tab trong sheet

| Tab | Nội dung | Tên event | Bắn 09/2026 | Có từ 14/05, ngừng trước 09 | Chưa thấy từ 14/05 |
|---|---|---:|---:|---:|---:|
| Event tracking - 28.8.25 DebugView | Bảng tổng mới nhất của toàn app | 341 | 86 | 18 | 237 |
| [IOS] … 23.5.25 DebugView (Done) · [AND] … 22.5.25 DebugView (Done) | Bảng tổng cũ theo nền tảng, gần trùng bảng 28.8.25 | 342 · 340 | 86 · 86 | 18 · 18 | 238 · 236 |
| Onboarding Revamp | Onboarding mới (tab mở sẵn trong link) | 13 | 13 | 0 | 0 |
| Home Page Revamp | Home mới, đổi tên vài event gallery | 12 | 11 | 0 | 1 |
| Community 1.0 | Cộng đồng, có mục "REVISE EVENT" | 27 | 27 | 0 | 0 |
| Color Peek | Tính năng xem bảng màu mẫu | 8 | 8 | 0 | 0 |
| UGC - Offer Premium Campaign | Quà Exclusive Gift | 3 | 3 | 0 | 0 |
| [Free Coloring Mode] Event Tracking | Màn tô Free Mode | 30 | 19 | 2 | 9 |
| [AI GEN] × 3 tab | Tạo tranh bằng AI, 3 phiên bản | 36 · 28 · 20 | 1 · 2 · 4 | 1 · 1 · 0 | 34 · 25 · 16 |
| [HLW25] · [XMAS25] | Sự kiện mùa 2025 | 21 · 7 | 0 · 0 | 0 · 2 | 21 · 5 |
| Gợi ý sửa event | 39 đề xuất gộp/bổ sung/sửa event | — | — | — | — |
| Data recommendation | Đề xuất thu ID tranh, lượt tô, lượt hoàn thành | — | — | — | — |
| Mẫu Event Tracking | Khuôn trống | — | — | — | — |

Tổng: **515 tên event khai** (đếm tên khác nhau, đã bỏ 4 ô ghi chú lọt vào cột tên). GA4 có **263 tên** từ 14/05/2026, **220 tên** bắn trong 09/2026: 159 có trong sheet, 44 chưa khai, 17 do Firebase tự thu. Còn 333 tên khai chưa thấy lần nào từ 14/05, phần lớn là tên cũ của bảng tổng 2025, AI và sự kiện mùa.

---

## Event cốt lõi đang dùng được (tên và giá trị lấy từ dữ liệu 09/2026)

### Onboarding
`splash_scr_view` → `obd_scr_view` → `obd_name_click` / `obd_name_skip` → `obd_quote_click` / `obd_quote_skip` → `obd_theme_click` / `obd_theme_skip` → `obd_brush_click` / `obd_brush_skip` → `obd_sign_click` / `obd_sign_skip` → `obd_complete_click` → `noti_permission`.
- `obd_theme_click.themes`: chuỗi ghép các chủ đề đã chọn (vd `cute,creatures`), 252 tổ hợp.
- Bước của onboarding cũ vẫn bắn: `obd_type_click` (`type`), `obd_age_click`, `obd_gender_click`, cùng `obd_type_skip_click`, `obd_gender_skip_click`, `obd_age_skip_click` (ba event skip này không có trong sheet).

### Paywall và mua
| Event | Tham số thật | Ghi chú |
|---|---|---|
| `paywall_scr_view` | `paywall_source`, `type` (normal / intro_offer), `intro_eligible`, `image_id`, `palette_id`, `brush_type`, `collection_id` | Sheet ghi `source`; code dùng `paywall_source`. Chỉ 9 lượt còn mang `source` cũ |
| `paywall_intro_offer_shown` | — | 88.083 lượt, chưa khai |
| `paywall_video_playtime` · `paywall_video_continue_click` | — | Video trên paywall, chưa khai |
| `paywall_package_click` | `package`, `has_intro_offer`, `paywall_source` | `package` viết hoa chữ đầu: `Monthly`, `Yearly`, `Weekly` (sheet ghi thường) |
| `paywall_upgrade_click` | `package`, `has_intro_offer`, `paywall_source`, `source` (paywall / home_banner), `type` | |
| `paywall_payment_complete` | `package`, `paywall_source`, `has_intro_offer`, `purchased_with_intro`, `intro_offer_type` (payAsYouGo / payUpFront), `type` | Tín hiệu mua gắn được với nguồn paywall |
| `in_app_purchase` (Firebase tự thu) | `product_id`, `price`, `value`, `currency`, `original_price`, `price_is_discounted`, `validated` | Tín hiệu mua gắn được với SKU và giá. 09/2026: `artasy_sub_yearly_offer` 170, `artasy_sub_monthly` 111, `artasy_sub_yearly` 17 |
| `paywall_exit_click` · `paywall_payment_exit_click` (chỉ iOS) | `paywall_source` | |
| `intro_offer_floating_click` | `source` (home / myzone / community) | Nút nổi ưu đãi, chưa khai |

**`paywall_source` thật (23/08–29/09/2026, lượt xem):** app_launch 42.415 · premium_pic 27.934 · onboarding 20.660 · intro_offer_paywall 14.046 · premium_palette 13.308 · app_bar 5.003 · intro_floating_button 3.066 · blank_canvas 1.961 · home_banner 1.022 · demo_brush 947 · premium_collection 856 · after_fm_session 838 · color_peek 777 · remove_ads 513 · debug 83 · intro_offer 58 · app_banner 19 · special_offer_popup 17 · special_offer_account 14 · (not set) 10 · finish_scr 1.
- 14 giá trị trên chưa có trong sheet (intro_offer_paywall, premium_palette, intro_floating_button, blank_canvas, demo_brush, premium_collection, after_fm_session, color_peek, remove_ads, debug, intro_offer, app_banner, special_offer_popup, special_offer_account).
- 10 giá trị sheet khai chưa thấy: offline_mode, sales_banner1–3, popup_gift, popup_remind, ugency_bar, remove_ads_toggle, hint_click, bucket_click.
- `package` 09/2026 chỉ có Monthly, Yearly, Weekly; sheet khai thêm `Lifetime` nhưng chưa lượt nào.

### Tô màu
- `color_fm_scr_view` (`source`, `image_id`): vào Free Mode.
- `color_fm_session_start` (chưa khai, 116.461 lượt) và `color_fm_session_end`: `is_completed`, `duration_seconds`, `image_id`, `image_type` (free / premium), `has_action`, `is_published`, `music_mood_used`, `music_mood_switch_count`, `active_color_peek`, `start_time`, `end_time`, `session_id`.
- `color_fm_palette_color_save`, `color_fm_tool_use` (`time_spent`), `color_fm_color_pick`, `color_fm_zoom`, `color_fm_palette_edit` / `color_fm_palette_delete` (code đúng chính tả; sheet ghi `pallate`).
- Tô theo số: `color_number_click`, `color_number_cell_click`, `color_number_complete`.

### Home, quà, cộng đồng
- Home: `home_scr_view`, `home_swipe`, `home_banner_view` (339.699 lượt, `position` 1–4, `route`), `home_banner_click`, `home_collection_click`, `collection_scr_view`, `collection_premium_click`, `blank_canvas_*`. Trừ `home_scr_view` và `home_swipe`, đều chưa khai.
- Quà và popup: `picture_gift_impression` / `picture_gift_click` (từ 05/08/2026, chưa khai); `popup_view` / `popup_interaction` có `popup_type` (picture_gift / special_offer / streak / sales) và `response_type` (continue / close). Hai event popup chỉ có ở tab "Gợi ý sửa event".
- Cộng đồng: `community_scr_view` (`community_source`), `community_post_impression` (tranh hiện ≥ 50% khung), `community_post_view`, `community_post_detail_view` (`view_post_source`: notification, explore, user_profile, foryou, following, myzone_pin), `community_post_like`, `community_post_color`, `community_publish_click`.

### Quảng cáo trong app (từ bản 2.1.6, dữ liệu 12–13/10/2026)
Sheet (chụp 02/10) không khai event quảng cáo nào; danh mục 632 dòng chỉ có `ad_reward` và `ad_show`, ghi nguồn "Firebase tự thu", bản ≤2.1.5, vài lượt. Ba event còn lại xuất hiện từ bản 2.2.0 (TestFlight, 06/10) và 2.1.6 (12–13/10), sau bản chụp, nên chưa có trong sheet và danh mục. Số lượt dưới đây lấy từ GA4 hai ngày 12–13/10/2026 (13/10 là bảng intraday, chưa đủ ngày); bản app và nước theo từng event nằm ở file `ga4_ad_events_by_country_AA_2026-09-01_2026-10-13.csv`. Bối cảnh bản 2.1.6: [global.md](global.md).

| Event | Tham số thật | Lượt trong bản 2.1.6 (12–13/10) | Ghi chú |
|---|---|---|---|
| `ad_show` | `ad_format` (`interstitial`), `placement` (`T2`, `T3`, `T9`, `T12` trong 7 lượt 09/2026), `user_type` | iOS 45 (Indonesia 31, Vietnam 14) · Android 223 (26 nước) | Trước 2.1.6 chỉ 7 lượt trên iOS 2.1.4 ngày 24/09. Tham số của lượt bản 2.1.6: chưa kiểm |
| `ad_reward` | `ad_unit_code`, `reward_type`, `reward_value`, `user_type` | iOS 2 (Indonesia) · Android 4 (Vietnam 2, Indonesia 2) | Bắn từ 14–15/05/2026; tới 01/10 có iOS 213 lượt, Android 96 lượt |
| `ad_reward_earned` | chưa kiểm | iOS 2 (Indonesia) · Android 4 (Vietnam 2, Indonesia 2) | iOS 2.2.0: 3 lượt ngày 06/10 |
| `ad_countdown_remove_ads_click` | chưa kiểm | Android 4 (Indonesia 2, Vietnam 1, Germany 1) · iOS 0 | iOS 2.2.0: 1 lượt ngày 06/10 |
| `ad_mid_picture_skipped` | chưa kiểm | iOS 3 (Vietnam, 13/10) · Android 3 (Vietnam, 12/10) | Chỉ thấy ở Vietnam |

- Ý nghĩa của ba event mới chưa có mô tả trong sheet; đọc theo tên event và hỏi đội sản phẩm trước khi dùng làm chỉ số. Tham số của ba event này: chưa có, vì file giá trị tham số (`ga4_event_param_values_AA_2026-09-01_2026-09-30.csv`) là kỳ 09/2026, trước bản 2.1.6.
- Không có `ad_impression` hay event doanh thu quảng cáo trong GA4 (kiểm kê event tới 01/10/2026 và danh sách `ad_*` tới 13/10/2026).

### Tham số chung
- `user_type` (free / premium): có trên 200 event, dùng tách người đã trả được.
- `combo` (a / b) và `user_id`: có trên 117 và 82 event nhưng rất thưa (`paywall_scr_view`: 295 và 50 trên ≈108.000 lượt), nên không dùng để chia nhóm thử nghiệm hay nối người dùng được.
- `debug_event = 1`: đánh dấu lượt bắn từ máy thử (xem luật 1).

---

## Luật đọc số

1. **Bỏ dữ liệu máy thử trước khi đếm.** Loại lượt có `debug_event = 1` và lượt có `paywall_source = 'debug'`.
2. **Mua:** đếm theo nguồn paywall bằng `paywall_payment_complete` (đã lọc luật 1); đếm theo SKU và giá bằng `in_app_purchase`. Hai số không bằng nhau (09/2026: 341 so với 298 lượt), và cả hai đều không thay được báo cáo bán hàng của Apple/Google khi cần số đơn thật.
3. **Hoàn thành một tranh:** dùng `color_fm_session_end` với `is_completed` đúng (09/2026: 21.437 trên 107.622 phiên). `finish_scr_view` (18 lượt) và `color_fm_done_click` (ngừng từ 15/08) không dùng được.
4. **Giá trị đúng/sai có hai kiểu:** `is_completed`, `has_action`, `is_published`, `active_color_peek`, `streak_day` nhận cả chuỗi `TRUE`/`FALSE` lẫn số `1`/`0`. Lọc phải gộp cả hai kiểu, không thì mất vài dòng.
5. **Không dùng `intro_eligible`** (luôn `false`) và **không dùng `has_intro_offer` của `paywall_package_click`** (luôn `false`). Xem phát hiện 2.
6. **`community_post_view` không phải lượt mở bài.** Từ bản sửa trong tab Community 1.0, event này nghĩa là "tranh hiện ≥ 50% khung liên tục ≥ 3 giây". Lượt mở bài là `community_post_detail_view`.
7. So `package` với chữ hoa đúng như dữ liệu (`Yearly`, không phải `yearly`).

---

## Phát hiện khi đối chiếu

### 1. Dữ liệu máy thử nằm lẫn trong dữ liệu thật
**Loại:** Observation | **Độ tin:** ✅ Verified

09/2026 có 34.493 lượt mang `debug_event = 1` trên 111 event. 12/341 lượt `paywall_payment_complete` mang `paywall_source = debug`, và 83 lượt xem paywall (23/08–29/09) cũng vậy. Bản iOS 2.2.0 đã gửi lượt vào cùng property ở 17 event. Lịch sử phát hành trên đĩa (tới 14/09/2026) dừng ở 2.1.5, nên chưa rõ 2.2.0 là bản thử hay bản đã lên cửa hàng sau 14/09.
- **Bằng chứng:** ga4_event_param_values (debug_event, paywall_source); ga4_event_inventory (last_version).
- **Hệ quả hành động:** mọi phép tính CR từ GA4 phải lọc theo luật 1. Đề nghị đội sản phẩm tách property hoặc chặn bắn từ máy thử.

### 2. Hai tham số về ưu đãi giới thiệu bị kẹt một giá trị
**Loại:** Observation | **Độ tin:** ✅ Verified

`intro_eligible` = `false` ở 107.627/107.627 lượt `paywall_scr_view` 09/2026, trong khi 175 lượt mua cùng tháng có `purchased_with_intro = true`. `has_intro_offer` của `paywall_package_click` = `false` ở 3.211/3.211 lượt, trong khi `paywall_upgrade_click` có 4.340 lượt `true`.
- **Hệ quả hành động:** không đọc được ai đủ điều kiện nhận ưu đãi năm đầu. Cần sửa trước khi chạy phép thử gói năm 27,99 so với 39,99.

### 3. 44 event đang bắn chưa có trong sheet
**Loại:** Observation | **Độ tin:** ✅ Verified

Nhiều lượt nhất 09/2026: `home_banner_view` 339.699 · `color_fm_session_start` 116.461 · `paywall_intro_offer_shown` 88.083 · `popup_view` 26.165 · `picture_gift_impression` 26.129 · `paywall_video_playtime` 25.153 · `collection_scr_view` 15.514 · `popup_interaction` 14.076 · `picture_gift_click` 14.054 · `music_mood_play` 12.826 · `home_collection_click` 11.754 · `paywall_video_continue_click` 9.969 · `search_src_view` 9.219. Danh sách đủ: cột `nguon_khai` của file danh mục.

### 4. Tên trong sheet lệch tên trong code
**Loại:** Observation | **Độ tin:** ✅ Verified

| Sheet khai | Code đang gửi (09/2026) |
|---|---|
| `search_scr_view` (2 lượt) | `search_src_view` (9.219 lượt) |
| `color_fm_pallate_edit` · `color_fm_pallate_delete` | `color_fm_palette_edit` · `color_fm_palette_delete` |
| `finish_save_click` theo quy ước | `finsh_save_click` (thiếu chữ "i", cả sheet lẫn code) |
| `paywall_*` tham số `source` | `paywall_source` |
| `community_post_detail_view` tham số `source` | `view_post_source` |
| `color_mode_click` tham số `mode` | `appearance` |

### 5. Tham số khai nhưng không có trong dữ liệu
**Loại:** Observation | **Độ tin:** ✅ Verified

- `finish_scr_view` thiếu `finish_source`, `time_spent`, `hint_used`. Tab Data recommendation cần `finish_source` để tách "tô xong" với "trang trí lại".
- `color_number_complete` và `color_number_cell_click` thiếu `cell_count`, `hint_used`, `time_spent`.
- `color_hint_click` thiếu `hint`; `finsh_save_click` thiếu `save`; `profile_scr_view`, `search_scr_view` thiếu `source`.
- `signin_continue_click`, `signup_email_click` khai tham số `email`. Dữ liệu không có (đúng, vì email là dữ liệu cá nhân, không được gửi lên GA4). Nên xoá khỏi sheet để không ai gắn theo.

### 6. `obd_type_click` bị Firebase cắt giá trị
**Loại:** Observation | **Độ tin:** ✅ Verified

29 lượt 09/2026 có `firebase_error` với `error_value = type` và `error_length = 101`: chuỗi ghép nhiều chủ đề dài quá 100 ký tự nên Firebase bỏ giá trị.

### 7. Đề xuất trong tab "Gợi ý sửa event" chưa được triển khai
**Loại:** Observation | **Độ tin:** 🟡 Likely

Các ô "Đã sửa AND/IOS" để FALSE. Các tên mới đề xuất (`gallery_filter_apply_click`, `gallery_lk_cate_scr_view`, `gallery_gr_cate_pic_click`, `myzone_art_zone_view`, `mission_zone_view`, `search_filter_apply_click`, `free_trial_scr_view`, `free_trial_start_click`…) chưa bắn lần nào từ 14/05/2026. Ngoại lệ: `popup_view`, `popup_interaction` và `gallery_unfinished_shortcut_click` đang bắn.

### 8. AI gần như chưa gắn đo
**Loại:** Observation | **Độ tin:** ✅ Verified

65 tên khác nhau khai ở 3 tab AI. Từ 14/05 chỉ `ai_icon_click`, `ai_scr_view`, `ai_exit_click` từng bắn, chỉ trên Android bản 1.2.x. Trong 09/2026, `ai_icon_click` và `ai_scr_view` mỗi event 1 lượt.

### 9. Ô tick kiểm tra trong sheet không phản ánh trạng thái thật
**Loại:** Observation | **Độ tin:** ✅ Verified

Ví dụ tab Onboarding Revamp: 13/13 event đang bắn trong 09/2026 (11 trên cả Android lẫn iOS; `obd_name_click`, `obd_name_skip` chỉ iOS), nhưng ô Android/iOS để FALSE ở mọi dòng có ô. Không dùng các ô này để biết event đã gắn hay chưa; tra file danh mục.

### 10. Event chỉ bắn trên một nền tảng
**Loại:** Observation | **Độ tin:** ✅ Verified

16 event trong sheet chỉ bắn trên một nền tảng trong 09/2026 (không tính 2 event đăng nhập Apple, vốn chỉ có trên iOS):
- Chỉ iOS: `obd_name_click`, `obd_name_skip`, `paywall_payment_exit_click`, `search_scr_view`, `search_pic_click`, `search_result_pic_click`, `gallery_search_click`, `gallery_gr_new_*`.
- Chỉ Android: `ai_*`, `color_appearance_click`, `color_appearance_cancel`, `gallery_gr_foryou_*`, `mission_scr_view`.

So phễu Android với iOS ở các bước này là so hai thứ khác nhau.

### Đã kiểm, không có vấn đề
263 tên event, dưới giới hạn 500 tên của Firebase; không tên event nào dài quá 40 ký tự.

---

## Việc đề nghị đội sản phẩm

**Loại:** Recommendation | **Độ tin:** 🟡 Likely (thứ tự theo tác động tới số đo doanh thu)

1. Chặn lượt từ máy thử khỏi property thật (phát hiện 1).
2. Sửa `intro_eligible` và `has_intro_offer` của `paywall_package_click` (phát hiện 2).
3. Bổ sung 44 event đang bắn vào sheet, kèm toàn bộ giá trị `paywall_source` (phát hiện 3).
4. Thống nhất tên giữa sheet và code (phát hiện 4). Đổi tên trong code sẽ làm đứt chuỗi dữ liệu, nên ưu tiên sửa sheet theo code.
5. Thêm `finish_source` cho `finish_scr_view`, và trường tiến độ cho tô theo số (phát hiện 5).
6. Gắn nhóm thử nghiệm theo người dùng trên mọi lượt paywall và mua, nếu chạy phép thử gói theo người dùng: `combo` hiện quá thưa (tham số chung).

> Phễu trong `config/ga4_funnels.json` → `AA` đang dùng `community_post_view` (xem luật 6) và chưa lọc dữ liệu máy thử (luật 1). Phễu AI và dùng thử vẫn tắt, đúng với phát hiện 7–8. Chưa sửa file phễu trong lượt này.
