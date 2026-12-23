# App Store Connect MCP Server

MCP server cho phép Claude/Codex truy vấn App Store Connect từ repo `mazii-strategy`.
Source of truth là `src/index.ts`; sau khi sửa phải chạy `python build.py asc-mcp` để regenerate `server.mjs`.

## Cấu hình

Server được khai báo trong `.mcp.json`:

| Env | Bắt buộc | Mô tả |
|---|---:|---|
| `ASC_KEY_ID` | Có nếu không dùng multi-account | Key ID của App Store Connect API key mặc định |
| `ASC_ISSUER_ID` | Có nếu không dùng multi-account | Issuer ID của App Store Connect API key mặc định |
| `ASC_P8_PATH` | Có nếu không dùng multi-account | Đường dẫn file `.p8`, relative từ repo root hoặc absolute |
| `ASC_READONLY` | Không | Mặc định `true`. Khi `true`, mọi tool ghi bị chặn trước khi gọi Apple API |
| `ASC_ACCOUNTS_PATH` | Không | JSON array `[{ "name": "...", "keyId": "...", "issuerId": "...", "p8Path": "..." }]` để dùng nhiều account |

`ASC_READONLY` là cổng an toàn mặc định. Để cho phép thao tác ghi, cần set `ASC_READONLY=false` trong `.mcp.json`, restart MCP server, và mỗi lần gọi tool ghi vẫn phải truyền `confirm:true`.

## Tools

| Tool | Loại | Chức năng |
|---|---|---|
| `asc_list_accounts` | Read | Liệt kê account khả dụng và trạng thái readonly, không trả secret |
| `asc_list_apps` | Read | Liệt kê apps trong account |
| `asc_get_reviews` | Read | Lấy customer reviews gần đây theo app/territory/rating |
| `asc_get_review_stats` | Read | Tổng hợp tối đa 500 customerReviews gần đây: average rating, phân bố sao, territory |
| `asc_get_sales_report` | Read | Lấy sales/subscription report theo vendorNumber/frequency/reportDate |
| `asc_get_analytics` | Read | Tạo analytics snapshot và tải report; không đổi store metadata |
| `asc_list_custom_product_pages` | Read | List Custom Product Pages, versions và localizations đọc được |
| `asc_list_pp_experiments` | Read | List Product Page Optimization experiments V2 và treatments |
| `asc_list_iaps` | Read | List inAppPurchasesV2 của app |
| `asc_list_subscriptions` | Read | List subscriptionGroups, subscriptions và `priceSummary` gọn theo `territory` tham chiếu |
| `asc_create_custom_product_page` | Write gated | Tạo Custom Product Page cho `appId` kèm inline version/localization đầu tiên; optional `visible` được PATCH sau khi tạo |
| `asc_start_pp_experiment` | Write gated | PATCH experiment V2 với `started=true` |
| `asc_stop_pp_experiment` | Write gated | PATCH experiment V2 với `started=false` |
| `asc_create_iap` | Write gated | Tạo consumable/non-consumable/non-renewing IAP bằng `/v2/inAppPurchases` |
| `asc_update_iap` | Write gated | Sửa name/referenceName của IAP |
| `asc_create_subscription` | Write gated | Tạo auto-renewable subscription trong subscription group |
| `asc_update_subscription` | Write gated | Sửa metadata cơ bản của subscription |
| `asc_set_subscription_price` | Write gated | Tạo subscription price từ `subscriptionPricePointId` |
| `asc_set_iap_price` | Write gated | Full-replace IAP price schedule bằng `baseTerritoryId` và danh sách đầy đủ `manualPrices` |

Mọi tool nhận optional `account` nếu `ASC_ACCOUNTS_PATH` được cấu hình. Nếu bỏ trống, server dùng account đầu tiên hoặc account từ env cũ để giữ tương thích ngược.

## Lưu ý quyền và an toàn

- File `.p8` là private key, không commit, không log, không gửi qua kênh không an toàn.
- Key chỉ có quyền read có thể trả `403` với tool đọc sâu như IAP/subscription/CPP hoặc mọi tool ghi.
- Tool ghi cần role phù hợp trong App Store Connect, thường là App Manager/Admin tùy endpoint.
- Không test live các tool ghi trên store thật nếu chưa có approval rõ, vì giá/gói/CPP/experiment có thể ảnh hưởng doanh thu hoặc trạng thái review.
- `asc_list_subscriptions` mặc định chỉ lấy giá của `territory="USA"` để tránh dump toàn bộ price points. Khi cần soi chi tiết, truyền `verbose:true` và `priceLimit` nhưng output vẫn được giới hạn.
- `asc_set_iap_price` dùng `POST /v1/inAppPurchasePriceSchedules` và Apple xử lý như full replace. Phải truyền đủ `manualPrices` hiện hành nếu mục tiêu là no-op/giữ toàn bộ territory.
- `asc_get_review_stats` chỉ thống kê customerReviews mà Apple API trả về, thường là review gần đây có nội dung; không phải histogram rating toàn store.
