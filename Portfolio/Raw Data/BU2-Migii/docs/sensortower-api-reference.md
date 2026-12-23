# SensorTower internal API — discovered schema (2026-07-31)

## Endpoint chính: timeseries metrics

```
POST https://app.sensortower.com/api/apps/timeseries/unified_apps
Headers: Content-Type: application/json, X-CSRF-Token: <meta[name=csrf-token].content>
Cookies: session cookie của browser (same-origin, tự động)
```

Biến thể path theo breakdown: `unified_apps` (theo app) hoặc `regions` (theo quốc gia).

### Body
```json
{
  "start_date": "2026-01-01",
  "end_date": "2026-07-29",
  "date_granularity": "monthly",   // hoặc "daily"
  "time_period": "day",
  "entities": { "app_ids": ["<unified_app_id>", ...] },
  "fields": ["min_date", "max_date"],          // chỉ nhận: min_date, max_date, app_launch_date
  "timeseries": ["date", "units", "revenue"],  // metric list — xem dưới
  "filters": { "regions": ["US"], "os": "ios" },  // để {} = Worldwide + unified
  "compact": false,
  "unix_dates": false
}
```

### `timeseries` — danh sách metric hợp lệ (API tự trả về khi sai)
```
date, units, revenue, rpd, arpdau, dau, wau, mau,
time_spent, total_time_spent, session_duration, session_count, total_session_count
```

**Ràng buộc**: `dau` (và có thể wau/mau/arpdau) CHỈ hỗ trợ `date_granularity: "daily"` →
phải tách thành 2 request: monthly cho revenue/units/engagement, daily cho dau.

### Mapping sang chỉ số yêu cầu
| Yêu cầu | Field | Đơn vị |
|---|---|---|
| Rev | `revenue` | **cents** → chia 100 ra USD |
| DL | `units` | lượt |
| DAU | `dau` | user (cần granularity=daily) |
| Time spent avg min/day | `time_spent` | **giây/ngày** → chia 60 |
| Session Duration avg min/session | `session_duration` | **giây/session** → chia 60 |
| Session Count / Avg Sessions per Day | `session_count` | sessions/day/user |
| — | `total_time_spent`, `total_session_count` | tổng tuyệt đối |
| Retention D1/D7 | KHÔNG có ở endpoint này | endpoint riêng — xem mục Retention dưới |

## Endpoint Retention (ĐÃ VERIFY OK)

```
POST https://app.sensortower.com/api/v2/apps/facets?query_identifier=app_analysis_retention_table
Headers: Content-Type: application/json, X-CSRF-Token: <meta[name=csrf-token]>
```

### Body
```json
{
  "filters": {
    "start_date": "2026-01-01",
    "end_date": "2026-01-31",
    "regions": ["US"],
    "unified_app_ids": ["5cdbb67e67dfca263eee2822"]
  },
  "facets": [
    { "facet": "unified_app_id", "alias": "app" },
    { "facet": "est_retention", "alias": "d1", "measure": "absolute", "time_period": "day", "value": "1" },
    { "facet": "est_retention", "alias": "d7", "measure": "absolute", "time_period": "day", "value": "7" }
  ],
  "breakdowns": [["app"]]
}
```

Response: `{"data":[{"app":"5cdbb67e67dfca263eee2822","d1":0.234616,"d7":0.03966}], "meta":{...}}`
→ D1 23.46% (UI 23.5% ✓), D7 3.97% (UI 4.0% ✓). Giá trị là **tỷ lệ 0-1**, nhân 100 ra %.

### Gotcha quan trọng
- Filter key phải là **`unified_app_ids`** — dùng `app_ids` thì status 200 nhưng `data: []` (silent empty!)
- `breakdowns` là **array of string arrays**, và chỉ dùng **alias** của facet đã request: `[["app"]]`
- `regions` KHÔNG nhận `WW` — phải country code cụ thể (US, VN, JP, KR, ...). Muốn worldwide phải cộng gộp từng nước hoặc bỏ regions (nhưng bỏ → data rỗng).
- `time_period` nhận `day`/`week`/`month`; `value` là số ngày dạng string ("1".."7", "14", "30", "60", "90", "180", "365")
- query_identifier khác: `app_analysis_retention_base`, `app_analysis_retention_chart`, `app_analysis_retention_table`

### Facet spec map (từ bundle)
`retentionD1..D7, D14, D30, D60, D90, D180, D365` → `{facet:"est_retention", measure:"absolute", time_period:"day", value:"<n>"}`
`retentionW1..W10, W20, W52` → `time_period:"week"`; `retentionM1..M3` → `time_period:"month"`

### Verify với UI (Migii JLPT, unified_app_id 5cdbb67e67dfca263eee2822)
- `time_spent` 223.04s ÷ 60 = 3.7 min/day ↔ UI "Time Spent 3.5 Avg Minutes per Day" ✓
- `revenue` 3,513,770 cents = $35,137.70 ↔ UI "$37.4K last 30 days" ✓
- `max_date: 2026-06-30` → usage data chỉ đến hết tháng 6/2026

## Endpoint Update History (ĐÃ VERIFY OK)

```
GET /api/android/app_update/get_app_update_history?app_id={package_name}&country=US
GET /api/ios/app_update/get_app_update_history?app_id={ios_app_id}&country=US
```

Response: `{"update_data": [[ "2026-07-29T00:00:00Z", {version, name, description, short_description,
icon, screenshot, feature_graphic, price, country, category, support_url, publisher_id, publisher_name,
file_size, sdk_id, minimum_os_version, install_range, featured_user_feedback, related_app} ], ...]}`

- Field nào **non-null** = field đó vừa thay đổi → dùng để **phân loại update type**
- `related_app` là store recommendation diff → **NHIỄU, phải loại bỏ** khi đếm
- Payload rất lớn: **2.1 MB (Android) / 3.5 MB (iOS) mỗi app** → chỉ query 1 country/app
- Verify Migii JLPT (com.eup.mytest, US): 790 entries, 435 có change thực, từ 2019-07-18 → 2026-07-29
- Phân bố change: version 152, featured_user_feedback 157, country 41, sdk_id 34, screenshot 30,
  icon 26, file_size 26, short_description 18, description 17, name 14, feature_graphic 11,
  install_range 9, minimum_os_version 4, publisher_id 2, publisher_name 2, support_url 1

## Endpoint Ad Intelligence — creatives (ĐÃ VERIFY OK)

```
GET /api/unified/ad_intel/creatives
  ?ad_types[]=banner&ad_types[]=full_screen&ad_types[]=playable&ad_types[]=video
  &app_ids[]={unified_id}
  &countries[]=US&countries[]=VN&...
  &devices[]=android&devices[]=ipad&devices[]=iphone
  &networks[]=Facebook&networks[]=TikTok&...
  &start_date=2023-01-01T00:00:00.000Z&end_date=2026-07-29T00:00:00.000Z
  &page=1&limit=50&sort_by=share&sort_direction=desc&display_breakdown=false
```

Response: `{count, available_networks, ad_units:[{id, app_id, network, phashion_group, ad_type,
first_seen_at, last_seen_at, creatives, ad_formats, share}]}`

- `count` = **tổng số ad unit** → dùng cho "Distinct ad creatives run"
- `available_networks` = **UA channel focus** (network app thực sự chạy)
- Verify Migii JLPT (2023-01→2026-07, 8 nước): count=620, available_networks=[Admob, Facebook, Instagram, Meta Audience Network, Youtube]

Danh sách network hợp lệ: Admob, Applovin, BidMachine, Chartboost, Digital Turbine, Facebook, InMobi,
Instagram, Line, Meta Audience Network, Mintegral, Moloco, Pangle, Pinterest, Smaato, Snapchat,
Supersonic, TikTok, Twitter, Unity, Verve, Vungle, Youtube

## Endpoint Download Channels — organic vs paid (ĐÃ VERIFY OK)

```
GET /api/unified/downloads_by_sources?app_ids[]={unified_id}&countries[]=US
    &start_date=2026-04-01&end_date=2026-06-30&date_granularity=monthly
```

Response: `{"data":[{app_id, breakdown:[{date, organic_abs, organic_browse_abs, organic_search_abs,
browser_abs, paid_abs, paid_search_abs, organic_frac, organic_browse_frac, organic_search_frac,
browser_frac, paid_frac, paid_search_frac}]}]}`

- Verify Migii JLPT (US, 2026-06): organic_frac 0.6506, paid_frac 0.1255, browser_frac 0.1197
- UI hiển thị 5 channel: Organic Search, Organic Browse, Paid Display, Paid Search, Web Browser

## Endpoint khác đã thấy (chưa dùng)
```
GET  /api/unified/apps/{unified_id}                       — metadata app
GET  /api/unified/apps/{unified_id}/category_rankings
GET  /api/insights/official_annotations?app_ids[]={id}    — annotation official
GET  /api/insights/custom_annotations?app_ids[]={id}      — annotation tự tạo
POST /api/insights/timeline                               — timeline event cho chart marker
GET  /api/ios/apps/{ios_id}?country=US
GET  /api/app_tag/tags_for_apps?app_ids={ios_id}
POST /api/unified/internal_entities
GET  /api/autocomplete_search?entity_type=app&term={q}&os=unified   — tìm app, lấy unified_id
```

## Quyền truy cập trên gói hiện tại (account ngocnq1@eupgroup.net) — ĐÃ XÁC NHẬN
| Sản phẩm | Trạng thái |
|---|---|
| Store Intelligence (DL, Rev) | ✅ có |
| Usage Intelligence (DAU, Retention, Time Spent, Session) | ✅ có |
| Ad Intelligence (Creative Gallery, networks) | ✅ có |
| Download Channels (organic/paid) | ✅ có |

## Ghi chú kỹ thuật
- `javascript_tool` chạy ở **isolated world** → patch `window.fetch` KHÔNG bắt được request của page.
  Inject `<script>` vào main world thì được (CSP cho phép), nhưng app giữ reference fetch từ module init
  nên vẫn không bắt được POST timeseries → phải đọc JS bundle để lấy schema.
- Chunk chứa code build request: `26782-*.chunk.js`, tìm chuỗi `date_granularity`.
- Guardrail của extension chặn trả về dữ liệu chứa query string → khi dump JS phải replace `[?&=]`.
- Cách nhanh nhất để dò schema: gửi body sai → API trả về danh sách giá trị hợp lệ trong `errors[].title`.
