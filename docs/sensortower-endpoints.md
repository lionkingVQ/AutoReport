# Sensor Tower — Bản đồ endpoint web (đã verify bằng data thật)

> **Loại:** Reference
> **Cập nhật:** 31/07/2026 | **Nguồn:** tự dò trên phiên `app.sensortower.com` đã đăng nhập (profile Brave eUp), phiên Leader MKT - LuongTD
> Ghi lại các endpoint nội bộ của web Sensor Tower kéo được gì, cho app mình và **app đối thủ**. Công cụ chạy: `scripts/sensortower_pull.py`.

---

## 0. Điều kiện chung

| Việc | Chi tiết |
|---|---|
| Xác thực | Bắt buộc có cookie `sensor_tower_session`. Gọi trần → trả về HTML trang login. |
| POST | Cần header `x-csrf-token` (lấy từ `<meta name="csrf-token">` của trang app). Thiếu → HTTP 422. |
| Giới hạn thiết bị | Account bị chặn khi vượt số thiết bị (`/users/too-many-devices`) → dùng lại phiên có sẵn trong Brave thay vì login mới. |
| Rate limit | Gọi dày → HTTP 429 `too many requests`. Script để 2s giữa các call. |
| Bản chất số liệu | **Ước lượng của Sensor Tower**, không phải số nội bộ. Xem [[sensor-tower-reliability]] — file ST 2026 đếm hụt 3–5× so với BM. Dùng để **so tương đối giữa các app trong cùng kỳ**, không dùng làm số tuyệt đối. |

---

## 1. Update history (timeline thay đổi listing)

```
GET /api/{ios|android}/app_update/get_app_update_history?app_id=<ID>&country=<ISO2>
```

- `app_id`: Android = package name (`com.mazii.dictionary`), iOS = số (`933081417`).
- `country`: bắt buộc thuộc danh sách ~120 nước ST hỗ trợ (sai → trả lỗi kèm cả danh sách). Bỏ trống → dùng nước canonical.
- `start_date` / `end_date`: **bị bỏ qua** — luôn trả toàn bộ lịch sử. Tự cắt kỳ sau khi lấy.
- app không tồn tại → `{"update_data": [], "app_info": {}}`.

Cấu trúc: `{"update_data": [[<ngày ISO>, {<loại thay đổi>: {"before":…, "after":…}}], …], "app_info": {…}}`

Loại thay đổi có thật trong payload:

| Nhóm | Field |
|---|---|
| Chung (2 store) | `version` (+ `version_summary` = release note), `name`, `description`, `short_description`, `price`, `icon`, `screenshot`, `category`, `country`, `support_url`, `publisher_id`, `publisher_name`, `file_size`, `minimum_os_version`, `content_rating`, `sdk_id`, `related_app` (before/after/added/removed/common — **danh sách app "tương tự" ⇒ bản đồ đối thủ theo thời gian**), `featured_user_feedback` (review nổi bật: nội dung, rating, version, ngày, nước, tags), `events`, `custom_product_pages`, `unified_app_id` |
| Chỉ Android | `install_range`, `contains_ad`, `feature_graphic` |
| Chỉ iOS | `subtitle`, `promo_text`, `advisory`, `top_in_app_purchase` (iap_id, tên gói, giá, duration), `supported_device`, `supported_language`, `apple_watch_enabled/icon/screenshot`, `imessage_enabled/icon/screenshot` |

`app_info` kèm: `name`, `publisher_name`, `categories`, `valid_countries` (≈112), `top_countries`, `release_date`, `updated_date`, `rating`, `in_app_purchases`, `shows_ads`, `buys_ads`, `icon_url`, link profile.

Độ sâu thực đo (31/07/2026): Mazii Adr/US 1.127 ngày có thay đổi · Mazii Adr/VN 1.215 · Mazii iOS/US 1.006 · MOJi Adr/JP 573 · Duolingo iOS/US 1.826.

---

## 2. Chỉ số theo thời gian — DL / Rev / DAU / Usage

```
POST /api/apps/timeseries/apps            # theo từng store (iOS id + Android package trộn chung được)
POST /api/apps/timeseries/unified_apps    # gộp iOS + Android thành 1 app
```

Body:

```json
{"start_date":"2026-06-01","end_date":"2026-06-30",
 "date_granularity":"daily|weekly|monthly","time_period":"day|week|month",
 "timeseries":["date","units","revenue","dau"],
 "entities":{"app_ids":[933081417,"com.mazii.dictionary"]},
 "filters":{"regions":["JP"],"devices":["iphone","ipad","android"]},
 "fields":["min_date","max_date"],"compact":false,"unix_dates":false}
```

`timeseries` **chỉ nhận đúng danh sách này** (server tự báo khi sai):

| Field | Nghĩa | Lưu ý |
|---|---|---|
| `units` | Downloads | |
| `revenue` | Doanh thu store (net, đơn vị cent USD) | |
| `rpd` | Revenue per download | |
| `arpdau` | Doanh thu / DAU | |
| `dau` / `wau` / `mau` | Active users | `wau` chỉ chạy với `weekly`, `mau` chỉ với `monthly` |
| `time_spent` | Thời lượng dùng **/ user / ngày** | đơn vị giây |
| `session_duration` | Thời lượng **/ session** | đơn vị giây |
| `session_count` | Số session **/ user / ngày** (= Avg Sessions/Day) | |
| `total_session_count`, `total_time_spent` | Tổng toàn app | kiểm tra chéo: `time_spent = session_count × session_duration` |

`filters.regions` nhận 1 nước mỗi lần nếu muốn tách theo nước (truyền nhiều nước = cộng gộp, không có cột country).

---

## 3. Retention — D1…D365

```
POST /api/v2/apps/facets?query_identifier=<tên bất kỳ>
```

Retention **không** nằm trong timeseries, phải qua facet engine:

```json
{"breakdowns":[["unifiedAppId","appId"]],
 "facets":[{"facet":"unified_app_id","alias":"unifiedAppId"},
           {"facet":"app_id","alias":"appId"},
           {"facet":"est_retention","time_period":"day","value":"1","alias":"retention_d1","measure":"absolute"},
           {"facet":"est_retention","time_period":"day","value":"7","alias":"retention_d7","measure":"absolute"}],
 "filters":{"start_date":"2026-06-01","end_date":"2026-06-30","regions":["JP"],
            "app_ids":[933081417,"com.mazii.dictionary"]}}
```

- `value` chạy được: 1–7, 14, 30, 60, 90, 180, 365 (mốc xa thường `null` nếu kỳ chọn chưa đủ dài).
- UI còn xin thêm cột so kỳ: `…Comparison` và `…Growth` (tự trả khi breakdown có `appId`).
- Facet đã verify hợp lệ: `downloads`, `revenue`, `est_active_users`, `est_install_base`, `est_retention`, `unified_app_id`, `app_id`, `date`. Tên khác (`est_downloads`, `est_time_spent`, `dau`…) → 422 `Unrecognized facet`.
- Hỗ trợ `order_by`, `aggregate_tail` (gom phần đuôi thành "other"), `breakdowns` nhiều tầng.

---

## 4. Danh tính app / publisher (để có TÊN đối thủ, không chỉ id)

```
POST /api/unified/internal_entities   {"ios_app_ids":[...], "android_app_ids":[...], "load_launch_date":true}
GET  /api/unified/apps?app_id_type=…&app_ids=…
GET  /api/unified/apps/{unified_app_id}
GET  /api/unified/apps/{unified_app_id}/category_rankings
```

Trả tên app, tên publisher, `unified_app_id` (khoá gộp iOS+Android), icon, ngày ra mắt.

---

## 5. Xếp hạng category

```
GET /api/{android|ios}/category/category_history?app_ids[]=…&categories[]=…&chart_type_ids[]=…&countries[]=…&start_date=…&end_date=…&is_hourly=…
GET /api/{android|ios}/category/app_category_ranking_summary?app_ids[]=…
GET /api/android/category/category_csv.csv          # xuất CSV
```

---

## 5b. Nguồn install (organic vs paid) — `downloads_by_sources`

```
GET /api/unified/downloads_by_sources?app_ids[]=<uai>&countries[]=US&date_granularity=daily&start_date=…&end_date=…
```

Trả theo ngày, cả số tuyệt đối và tỷ lệ: `organic_abs` / `organic_browse_abs` / `organic_search_abs` / `browser_abs` / `paid_abs` / `paid_search_abs` (+ bản `_frac`). Đây là **ước lượng tách organic-vs-paid của ĐỐI THỦ** — thứ Play Console / ASC chỉ cho với app của mình.

## 5c. App Overlap — user dùng chung app nào

```
GET  /api/unified/app_overlap?app_id=<uai>&category=…&countries[]=US&start_date=…&end_date=…
POST /api/v2/apps/facets    # facet app_a_users_using_app_b_share (kèm unified_app_id gốc)
```

Trả: `app_a_users_using_app_b_share` (bao nhiêu % user app A cũng dùng app B), `app_a_users_likelihood_multiplier`, và cột kỳ trước + chênh lệch. Dùng để đo **giao thoa tệp user với đối thủ**.

## 5d. Install base & penetration

`POST /api/v2/apps/facets` với các facet: `est_install_base`, `est_install_penetration`, `est_usage_penetration`, `est_open_rate`, `est_active_users` — breakdown theo `unifiedAppId` / `appId` / `date`, `aggregation` nhận `avg` hoặc `avg_for_date`.

## 5e. ASO keyword (rank / traffic / difficulty / opportunity)

`POST /api/v2/apps/facets?query_identifier=…` với `filters` bắt buộc có **`app_ids`** (hoặc `keyword_view_id` của một keyword list đã lưu), kèm `keywords: [...]`, `regions`, `devices`, `os`, `start_date`, `end_date` (+ `comparison_*` để có cột kỳ trước).

Facet: `keyword`, `keyword_rank` (+ `measure: comparison|delta|growth`), `keyword_rank_p7d`, `keyword_rank_7d_growth`, `keyword_traffic` (popularity), `keyword_difficulty_score`, `keyword_opportunity_score`, `est_keyword_downloads` (+ `_share`, growth, previous), `keyword_top_ranking_app_ids`, `keyword_app_count`, `keyword_type`, `keyword_density`, `keyword_occurrences`, `description_length`, `keyword_paid_search_state`, `keyword_top_paid_search_bidder_app_ids`, `keyword_top_paid_search_bidder_sov`.

Chạy được cho **app đối thủ** (chỉ cần đổi `app_ids`). Ví dụ đo thật (Mazii iOS/VN, T7/2026): `mazii` rank 1 · traffic 5,2 · difficulty 6,9 · est downloads 600; `học tiếng nhật` rank 4 · traffic 5,4 · difficulty 8,2 · 244 app cạnh tranh.

## 5f. Ad Intelligence — impression share & creative

```
POST /api/v2/apps/facets      # facet impression_share (alias est_mobile_impression_share), relative_to: all
POST /api/creatives/facets    # thư viện creative + filter
GET  /api/creatives/facets.csv
```

- `impression_share`: share impression quảng cáo theo ngày/nước, `filters.networks` = danh sách 24 network (Admob, Apple Search Ads, Applovin, Facebook, Instagram, TikTok, Unity, Pangle, Moloco, Youtube…). Có `impressionShareComparison`, `impressionShareDelta`, `impressionShareGrowthPercent`.
- `/api/creatives/facets`: `grouped_creative_id`, `creative_ids`, `network`, `grouped_creative_first_seen_at` / `last_seen_at`, `grouped_creative_share`, `grouped_creative_count` + facet filter `filter_ad_type` (video/banner…), `filter_aspect_ratio`, `filter_banner_dimensions`, `filter_placement`, `filter_video_duration`, `filter_ad_objective`. → **crawl được creative đối thủ đang chạy, ở network nào, từ ngày nào tới ngày nào.**
- `/market-analysis/top-advertisers` và `/market-analysis/top-creatives` dùng chung 2 endpoint trên, chỉ khác filter theo nước/category (không cần chỉ định app) → xếp hạng nhà quảng cáo mạnh nhất một thị trường.

## 5g. SDK (app teardown)

```
GET  /api/sdk/{sdk_id}
POST /api/v2/apps/facets     # facet sdk_*
```

Facet: `sdk_id`, `sdk_name`, `sdk_company_name`, `sdk_icon_url`, `sdk_downloads`, `sdk_revenue`, `sdk_dau`, `sdk_days_installed`, `sdk_install_date`, `sdk_apps_detected` (+ comparison/growth), `sdk_latest_apps_detected`, `est_sdk_downloads` (+ `_share`), `sdk_installs`, `sdk_uninstalls`, `sdk_apps_detected_share`. Lọc `filters.sdk_ids` + `sdk_install_status`. → biết **đối thủ nhúng SDK gì** (analytics, ad network, attribution) và SDK nào đang được cài/bỏ.

## 5h. Taxonomy / danh mục (để lọc thị trường)

`GET /api/unified/brand_taxonomy` (cây App IQ Category kèm số app) · `GET /api/game_taxonomy/stats` · `GET /api/game_taxonomy/ip_media_type_hierarchy` · `GET /api/custom_field/custom_field_list?os=…` (bộ custom field/tag rất lớn, gồm cả nhóm sẵn như "ARPDAU last month US").

## 6. Endpoint phụ trợ (UI gọi kèm)

| Endpoint | Dùng để |
|---|---|
| `POST /api/insights/timeline` | mốc sự kiện ST tự gắn cho app (`{"app_ids":[…],"countries":[…]}`) |
| `GET /api/insights/official_annotations?app_ids[]=` | annotation do ST biên tập |
| `GET /api/insights/custom_annotations?app_ids[]=` | annotation do team tự thêm |
| `GET /api/app_tag/tags_for_apps?app_ids=&field_categories=` | tag phân loại app |
| `GET /api/entity_groups?entities_type=` | nhóm app/publisher đã lưu |
| `GET /api/alerts/configurations`, `GET /api/alerts/notifications` | cấu hình + lịch sử alert |

---

## 7. Công cụ trong repo

`scripts/sensortower_pull.py` — **13 nhóm data**, chạy được cho app mình và app đối thủ.

**Phiên đăng nhập** (tự chọn theo thứ tự): cookie đã lưu `config/sensortower-session.json` (gitignored — KHÔNG cần đóng Brave) → profile Brave tên `eUp` (phải đóng Brave; chạy xong tự lưu cookie cho lần sau) → `config/.sensortower-state`. Ép nguồn bằng `--session-source cookies|brave|own`. Cookie hiện tại hạn 29/08/2026; hết thì chạy 1 lần `--session-source brave` khi Brave đóng.

**Chọn app — không cần gõ id tay:**

| Cách | Dùng khi |
|---|---|
| `--apps com.mazii.dictionary,933081417` | đã biết id (iOS = số, Android = package) |
| `--names "Migii JLPT,Takoboto"` | chỉ biết tên → tự tra id qua `/api/autocomplete_search` |
| `--from-kb` | lấy **toàn bộ đối thủ trong `knowledge-base/vertical/competitors.md`** + app của mình (package đọc từ `.mcp.json`) |

Id đã tra được cache ở `config/sensortower-apps.json`. Tên tra ra được đối chiếu theo biên từ; lệch thì in cảnh báo `[?] TÊN LỆCH`.

**13 nhóm `--pull`** (`all` = tất cả):

| Nhóm | Ra file | Nội dung |
|---|---|---|
| `entities` | `st_entities_*.csv` | app_id ↔ tên ↔ unified_app_id |
| `metrics` | `st_metrics_*.csv` | units (DL), revenue, rpd, arpdau, dau/wau/mau, time_spent, session_duration, session_count, total_* |
| `retention` | `st_retention_*.csv` | D1…D365 theo `--retention 1,7,30` |
| `channels` | `st_channels_*.csv` | organic browse / organic search / paid / paid search / browser (số + %) |
| `overlap` | `st_overlap_*.csv` | % user app A cũng dùng app B + likelihood + so kỳ trước |
| `installbase` | `st_installbase_*.csv` | install base, install/usage penetration, open rate, active users |
| `keywords` | `st_keywords_*.csv` | rank (+ kỳ trước, delta), traffic, difficulty, opportunity, kw downloads (+share), app_count, top app xếp hạng, trạng thái paid search + top bidder + SOV |
| `creatives` | `st_creatives_*.csv` | creative group, creative_ids, network, first/last seen, share |
| `impression` | `st_impression_*.csv` | ad impression share theo ngày × nước (24 network) |
| `sdk` | `st_sdk_*.csv` | SDK đang nhúng + công ty + ngày cài |
| `ranks` | `st_ranks_*.csv` | rank category theo ngày + mốc `update` |
| `topapps` | `st_topapps_*.csv` | top app 1 thị trường theo downloads/revenue (tìm đối thủ mới) |
| `updates` | `st_update_changes_*.csv` + JSON gốc | timeline thay đổi listing |

```bash
# tất cả, cho Mazii + toàn bộ đối thủ trong KB, 2 thị trường
python scripts/sensortower_pull.py --from-kb --countries JP,VN     --start 2026-06-01 --end 2026-06-30 --pull all     --metrics core,usage --retention 1,7,30 --keywords "mazii,jlpt,học tiếng nhật"

# chỉ chỉ số + retention cho 3 app
python scripts/sensortower_pull.py --apps com.mazii.dictionary,933081417,com.mojitec.mojidict     --countries JP --start 2026-06-01 --end 2026-06-30 --pull metrics,retention

# tìm đối thủ mới trong 1 thị trường
python scripts/sensortower_pull.py --countries JP --start 2026-06-01 --end 2026-06-30     --pull topapps --category 6017 --limit 50
```

Output → `Raw Data/Market Metrics/{year}/SensorTower/`. Preset `--metrics`: `core` · `usage` · `monetization` · `all`.

**Bẫy đã xử lý trong script (ghi lại để khỏi dò lại):**

- `overlap` chỉ nhận kỳ **tròn tháng** và **không tính tháng đang chạy** → script tự snap về tháng đã chốt.
- `retention` trả rỗng nếu kỳ còn nằm trong tháng hiện tại → script cảnh báo, chọn kỳ đã chốt.
- `keywords` bắt buộc `filters.app_ids` + danh sách `keywords` (hoặc `keyword_view_id`); thiếu keyword → trả rỗng.
- `creatives` và `impression` bắt buộc truyền đủ **danh sách 24 network**; `creatives` còn cần `new_creatives_only` + `creatives_with_impressions_only`.
- `wau` chỉ chạy `--granularity weekly`, `mau` chỉ `monthly` → script tự bỏ metric không khớp.
- `ranks`: category + chart type phải lấy từ `app_category_ranking_summary` của chính app (Android dùng slug `books_and_reference` + `topselling_free`; iOS dùng id số + `topfreeapplications`). Nhiều tổ hợp trả rỗng là bình thường.
- `topapps`: `filters.categories` phải là **string** (`["6017"]`), truyền số → 422.
- POST nào cũng cần `x-csrf-token`; gọi dày quá → 429, script để 2s giữa các call.

## 8. Bản đồ module (route) của web app + trạng thái quyền

Trích từ bundle JS của app đã đăng nhập (31 route). Cột "quyền" = đã thử mở thật và xem endpoint có trả data.

| Route | Nội dung | Quyền |
|---|---|---|
| `/app-analysis/downloads` · `/revenue` · `/active-users` · `/time-spent` · `/session-count` | DL, Rev, DAU/WAU/MAU, usage | ✅ có data |
| `/app-analysis/retention` | Retention D1–D365 | ✅ |
| `/app-analysis/download-channels` | organic vs paid, browse vs search | ✅ |
| `/app-analysis/app-overlap` | giao thoa tệp user với app khác | ✅ |
| `/app-analysis/install-base-penetration` | install base, penetration, open rate | ✅ |
| `/app-analysis/category-rankings` · `/top-charts` | rank category theo ngày | ✅ |
| `/app-analysis/impression-share` · `/creative-gallery` | ad impression share, creative đối thủ | ✅ |
| `/app-analysis/sdk-analysis` · `/sdk/{id}` | SDK teardown | ✅ |
| `/update-timeline` | timeline thay đổi listing | ✅ |
| `/market-analysis/top-apps` · `/top-advertisers` · `/top-creatives` | bảng xếp hạng thị trường | ✅ |
| `/store-marketing/aso/performance-tracking` (`/aso/*`) | keyword rank/traffic/difficulty | ✅ |
| `/app-analysis/csv-builder` | tự build export CSV | ✅ (chưa dò sâu) |
| `/app-analysis/demographics` | tuổi / giới tính người dùng | ❌ `/api/audience/demographics/averages` → **401 Not authorized** (facet `age`, `gender` được nhận nhưng trả rỗng) |
| `/app-analysis/ad-monetization` | doanh thu/impression quảng cáo trong app | ❌ trang trả màn hình bán gói, không gọi API; mọi facet `est_ad_*`/`ecpm` → 422 không tồn tại |
| `/app-analysis/webstore-revenue` | doanh thu web store | ❌ trang trả màn hình bán gói |
| `/market-analysis/market-size` · `/iq-explorer` | market sizing, IQ explorer | ⚠️ chưa dò (mở không ra endpoint với tham số tối giản) |
| `/api/audience/persona_overlap/*` · `/api/audience/top_advertisers/*` · `/api/web_insights/overlap/*` | audience/web insights | ❌ 401 Not authorized |

## Chưa verify / cần lưu ý

- **Đơn vị `time_spent` / `session_duration`**: nội bộ trả giây (Mazii iOS/JP T6: 76,6 → ~1,3 phút/session; 213 → ~3,6 phút/ngày). Chưa đối chiếu 1 lần với số hiển thị trên UI để chốt cứng.
- `revenue` giả định là cent USD (net) theo quy ước ST — chưa đối chiếu với bảng UI.
- Nhóm ngoài quyền account hiện tại (đã xác nhận, xem §8): demographics/audience, ad-monetization (ad revenue + ad impressions của app), webstore revenue, persona overlap, web insights overlap.
- `market-size` / `iq-explorer`: chưa dò được endpoint với URL tối giản — cần mở đúng bộ tham số của module.
- `/api/creatives/facets` trả metadata creative (id, network, ngày xuất hiện); **chưa kiểm tra đường lấy file ảnh/video creative** (endpoint `/api/ads/creative/…`).
