# AppTweak — Bản đồ endpoint qua phiên web

> **Loại:** Handoff
> **Cập nhật:** 14/08/2026 | **Nguồn:** dò trực tiếp trên tài khoản eupgroup.net (workspace 340151), 3 vòng quét: 19 trang menu → BFS 110 trang → probe có app context
> Dùng khi cần mở rộng `scripts/apptweak_pull.py` sang nhóm data mới, hoặc kiểm tra một chỉ số có lấy được từ AppTweak không.
> Cách chạy + nơi đổ data + giới hạn theo gói: [`docs/handoff-apptweak-crawl.md`](handoff-apptweak-crawl.md).
>
> **Trạng thái nối tool:** **132/133 endpoint đã nối** vào `scripts/apptweak_pull.py` — gom thành **107 nhóm data**, xem bằng `python scripts/apptweak_pull.py --list`. Endpoint duy nhất chưa nối là `ios/applications/{app}/top-taxonomy` — route đã bị AppTweak gỡ, gọi kiểu nào cũng trả `unknown route`. Endpoint mới xuất hiện về sau thì dùng `--raw <đường-dẫn> --param k=v`, không phải sửa script.

---

## 1. Cách truy cập

Gói API trả phí **không có** trong tài khoản (`has_access_to_apptweakapi = false`, 0 credit) → `public-api.apptweak.com` trả `403 NotEnoughCreditsError`. Đường đang dùng là **API nội bộ của giao diện web**, gọi bằng phiên đăng nhập trình duyệt:

```
Base:   https://app.apptweak.com/api/v3/
Header: accept: application/json · x-requested-with: XMLHttpRequest · referer: https://app.apptweak.com/
Phiên:  python scripts/apptweak_login.py --login   (lưu vào config/.apptweak-state, gitignored)
Kéo:    python scripts/apptweak_pull.py ...
```

Tham số chung: `country` (mã 2 chữ), `language`, `device` (`iphone`/`ipad`/`android`), `start_date`/`end_date` (YYYY-MM-DD), `applications` (iOS = số, Android = package).

## 2. Quyền theo gói hiện tại

| Phân hệ | Trạng thái | Hệ quả |
|---|---|---|
| ASO Intelligence | ✅ có (bản dùng thử Enterprise, **hết hạn 17/08/2026**) | mọi endpoint mục 3.1–3.5 chạy |
| Market Intelligence | ✅ có (dùng thử, hết 17/08/2026) | mục 3.6 chạy |
| Search Ads Intelligence | ❌ không có gói | trang chỉ hiện mời mua, không sinh endpoint data |
| Reviews Management | ❌ không có gói | **không lấy được nội dung review** — dùng MCP Play/ASC thay thế |
| Automated Exports | ❌ không có gói | không có endpoint xuất tự động |
| API (public-api) | ❌ 0 credit | token có thật nhưng gọi là 403 |

## 2b. Trạng thái sau khi nối hết (kiểm ngày 14/08/2026)

Chạy thử toàn bộ trên 2 app (iOS + Android) × thị trường VN × T6–T7/2026:

| Trạng thái | Số nhóm | Ghi chú |
|---|---|---|
| Có data | **~95** | đã ghi ra CSV thật |
| Trả rỗng hợp lệ | 8 | `liveops`, `annotations`, `smart_insights`, `tag_groups`, `custom_markets`, `saved_creatives`, `mi_publisher_groups`, `mi_product_groups` — API trả `[]` vì workspace chưa có nội dung đó, không phải lỗi |
| Cần thêm 1 tham số khi gọi | 4 | `mi_seasonality` (`--data-type`), `mi_recent_market_metrics` + `mi_recent_metrics_over_time` (`--mi-product-ids`), `aso_score_preview` (`--payload`) |
| Chỉ chạy cho app game | 1 | `taxonomy_games` |
| Ghi lên hệ thống AppTweak | 1 | `generate_insights` — **`--pull all` cố tình bỏ qua**, chỉ chạy khi gọi đích danh |

Tham số phụ hay dùng: `--keywords` · `--term` (exact_searches) · `--text` (kw_extract) · `--story-ids` · `--cluster` · `--subclass-id` · `--category` (mặc định tự tra từ app) · `--ai-country` (mặc định `us`, AI Visibility chưa hỗ trợ VN) · `--extra k=v` (thêm/ghi đè tham số bất kỳ khi AppTweak đổi API).

## 3. Danh sách endpoint đã dò (133)

Cột "đã nối" = đã có trong `scripts/apptweak_pull.py`. **Từ 14/08/2026 mọi endpoint lấy được đều đã nối** — bảng dưới giữ lại để tra ý nghĩa từng endpoint.

### 3.1 App — iOS (14)

| Endpoint | Nội dung | Đã nối |
|---|---|---|
| `ios/applications/{app}/metadata.json` | title, subtitle, mô tả, screenshot, phiên bản, IAP | ✅ |
| `ios/applications/estimates/downloads.json` | lượt tải ước tính theo ngày | ✅ |
| `ios/applications/estimates/revenues.json` | doanh thu ước tính theo ngày | ✅ |
| `ios/applications/rankings.json` | hạng category theo ngày | ✅ |
| `ios/applications/{app}/ratings-history.json` | phân bố sao theo ngày | ✅ |
| `ios/applications/{app}/power.json` · `current_power.json` | App Power (sức mạnh ASO tổng hợp) | — |
| `ios/applications/{app}/cpps.json` · `{app}/keywords/cpps.json` | Custom Product Pages của app + CPP theo keyword | — |
| `ios/applications/{app}/app-events.json` | In-App Events (sự kiện in-app trên store) | — |
| `ios/applications/{app}/experiments.json` | A/B test store đang chạy | — |
| `ios/applications/{app}/similar-apps-history.json` | app tương tự theo thời gian | — |
| `ios/applications/{app}/icon.json` | icon + lịch sử đổi icon | — |
| `ios/applications/{app}/top-taxonomy` | phân loại taxonomy của app | — |

### 3.2 App — Android (11)

| Endpoint | Nội dung | Đã nối |
|---|---|---|
| `android/applications/{app}/metadata.json` | metadata listing | ✅ |
| `android/applications/estimates/downloads.json` · `estimates/revenues.json` | tải + doanh thu ước tính theo ngày | ✅ |
| `android/applications/rankings.json` | hạng category theo ngày | ✅ |
| `android/applications/{app}/ratings-history.json` | phân bố sao theo ngày | ✅ |
| `android/applications/{app}/live-ops.json` | LiveOps / Promotional Content | — |
| `android/applications/{app}/experiments.json` | Store Listing Experiment (A/B) | — |
| `android/applications/{app}/metadata/non-ab-test-changes.json` | đổi metadata không phải do A/B | — |
| `android/applications/{app}/power.json` | App Power | — |
| `android/applications/{app}/icon.json` | icon + lịch sử | — |
| `android/applications/{app}` | tra nhanh app (dùng trong app browser) | — |
| `android/lite_metadata/lite_metadata.json` | metadata rút gọn nhiều app một lượt | — |

### 3.3 Keyword (10)

| Endpoint | Nội dung | Đã nối |
|---|---|---|
| `{store}/keywords/stats_v2.json` | volume, difficulty, lượt tìm/tải theo tháng, brand | ✅ |
| `{store}/keywords/app-rankings.json` | thứ hạng app trên keyword theo ngày | ✅ |
| `{store}/keywords/volume` (POST) | volume hàng loạt | — |
| `ios/keywords/volume-history` | lịch sử volume theo ngày | — |
| `{store}/keywords/typo_detection.json` | phát hiện keyword sai chính tả | — |
| `ios/keywords/algorithm-update.json` | mốc thuật toán store thay đổi | — |
| `ios/exact_searches.json` | truy vấn tìm chính xác | — |
| `ios/categories/{cat}/keywords/trending` | keyword đang lên theo category | — |
| `utils/keywords_extractor/full_extract_keywords` (GET/POST) | tách keyword từ một đoạn text | — |

### 3.4 Phân tích/so sánh (compute, 11)

`compute/{store}/applications/{app}/taxonomy` · `taxonomy_games` · `twin` (app song sinh giữa 2 store) · `compute/{store}/similarity/mixed/scores.json` · `compute/ios/similarity/semantic_keywords.json` · `compute/ios/clusters` · `compute/ios/cluster-keywords` · `compute/taxonomy-keywords` — dùng cho gom cụm keyword, đo độ giống app, bản đồ taxonomy. **Chưa nối.**

### 3.5 Store & benchmark (10)

`utils/aso_score` (✅ đã nối) · `utils/aso_score/preview` (POST — chấm thử điểm ASO trước khi sửa metadata) · `{store}/icon_color_benchmark.json` · `ios/metadata-benchmarks/ratings_benchmarks.json` · `accounts/{acc}/v2/category-benchmarks.json` (conversion benchmark theo ngành) · `{store}/categories/{cat}/top-history` (top charts theo ngày) · `android/featured-contents/localized-filter.json` · `ios/featured-contents/filter.json` · `ios/stories/*` (4 endpoint — Today Stories của App Store) · `{store}/available-country-languages.json`.

### 3.6 Market Intelligence (13)

`market-intelligence/v2/products` · `products/{uuid}` · `publishers/{uuid}` · `publishers_metrics` · `metrics_over_time` · `recent_metrics_over_time` · `recent_market_metrics` · `search/products` · `date_range` · `publishers/hq/locations` · `market-data/android/market-share.json` · `downloads-top.json` · `seasonality.json` — quy mô thị trường, thị phần, mùa vụ, so sánh nhà phát hành. **Chưa nối.**

### 3.7 AI Visibility (3)

`app-geo/intents` · `app-geo/intents/{id}/performance` · `app-geo/performance/history` — app xuất hiện thế nào trong câu trả lời của trợ lý AI. **Chưa nối.**

### 3.8 Workspace / báo cáo / tài khoản (31)

`workspaces/{ws}/user/*` (14: followed_apps, followed_keywords, keyword_categories, tags, tag_groups, custom_markets, annotations, saved_creatives, nhóm đối thủ MI…) · `reports/*` (6) · `reporting_dashboards/*` (6) · `user/*` (9) · `company/*`, `companies/{id}`, `accounts/{acc}/*`, `apptweak/*plans` (gói + hạn mức) · `ai_agents`. Trong đó **đã nối**: `followed_apps`.

## 4. Chưa lấy được (đã xác minh, không phải chưa tìm)

| Thứ | Vì sao |
|---|---|
| Nội dung review (text) | gói Reviews Management không có → giao diện không gọi endpoint nào |
| Dữ liệu Search Ads | gói Search Ads Intelligence không có |
| Creatives Explorer / Creative Library | trang có tồn tại nhưng không sinh endpoint data với quyền hiện tại |
| Xuất tự động (Automated Exports) | không có gói |

## 5. Dò lại khi giao diện đổi

Script dò nằm trong scratchpad phiên 14/08/2026 (không commit). Cách làm: mở phiên đã đăng nhập bằng Playwright → `page.on("request")` bắt mọi lời gọi `xhr`/`fetch` chứa `/api/` → BFS theo link trong trang + bấm các tab. Không quét được bằng cách đọc mã nguồn giao diện vì đường dẫn được ghép động lúc chạy.
