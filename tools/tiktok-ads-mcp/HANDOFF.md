# HANDOFF — TikTok Ads MCP connector

> **Ngày:** 24/06/2026 | **Người làm:** Leader MKT - LuongTD (Claude, fallback build vì Codex hết hạn đăng nhập)
> Mục đích: tiếp tục/dùng đầu nối TikTok Ads trên máy khác. Đã build + kích hoạt + verify trên data thật.

---

## TL;DR — trạng thái hiện tại

- Đầu nối **TikTok Ads (Marketing API v1.3)** đã build xong, wire vào `.mcp.json`, **đã kích hoạt token thật**.
- **28 tool** (read + write), mặc định trong mã **READ-ONLY** (`TIKTOK_READONLY=true`); write cần bật cờ + `confirm:true`. Hiện `.mcp.json` đặt `false` (từ 30/09/2026) nên lệnh ghi đang mở.
- Đã verify trên data thật: 3 ad account, đọc **615 campaigns** + report + identities; **Spark Ads chạy được** (đã test trên mã creator thật).
- Token (có quyền write/management) **đã commit** vào repo theo quy ước zero-setup (như Meta/Play/Apple).

## Tiếp tục trên máy khác — 3 bước

1. `git pull` branch `luongtd`.
2. `python setup.py` (tự cài deps nếu thiếu; bundle `server.mjs` đã commit nên không cần build).
3. **Khởi động lại Claude Code** → MCP `tiktok-ads` tự nạp. Gõ chat thẳng là dùng được (vd "tình hình TikTok Ads tháng này").

Không cần làm lại token — đã có trong `config/tiktok-credentials.json`.

## 3 ad account đã ủy quyền (đều VND)

| advertiser_id | Tên | Timezone |
|---|---|---|
| `6997597981692133377` (chính) | Công ty Cổ Phần Công nghệ eUp0818 | Asia/Ho_Chi_Minh |
| `7491620138741612545` | eUp_Art | Asia/Bangkok |
| `7491946626748170248` | eUp_Art001 | Asia/Bangkok |

## Cách dùng

- **Đọc** (luôn bật): `tiktok_list_advertisers`, `tiktok_advertiser_info`, `tiktok_get_report` (spend/CPI/CTR/CR/video metrics theo advertiser/campaign/adgroup/ad), `tiktok_list_campaigns|adgroups|ads`, `tiktok_list_videos|video_info|image_info`, `tiktok_list_identities`, `tiktok_identity_video_info`, `tiktok_list_business_centers|bc_advertisers`, `tiktok_tool_region|language|interest`.
- **Ghi** (mặc định trong mã là TẮT; hiện `.mcp.json` đã đặt `false` từ 30/09/2026 nên ĐANG MỞ): để bật/tắt → trong `.mcp.json` đổi `"TIKTOK_READONLY"` rồi restart; mỗi lệnh ghi vẫn cần `confirm:true`. Gồm: `tiktok_create/update_campaign|adgroup|ad`, `tiktok_set_status` (ENABLE/DISABLE/DELETE), `tiktok_update_budget` (qua update), `tiktok_upload_video|image`, `tiktok_create_identity`, `tiktok_authorize_spark_code`.
- An toàn: lệnh create luôn ép `operation_status=DISABLE` (không tự chạy/tiêu tiền); chỉ `tiktok_set_status` mới ENABLE.

## Spark Ads (đã verify trên mã thật)

Luồng turnkey:
1. Creator generate post code → `tiktok_authorize_spark_code({ auth_code, confirm:true })` → trả `identity_id` (kiểu AUTH_CODE).
2. `tiktok_create_ad` với creative chứa `identity_id` + `identity_type:"AUTH_CODE"` + (tùy) `tiktok_item_id`.

Endpoint xác minh: `POST /tt_video/authorize/` param `auth_code` → `{ identity_id }`. Identity TT_USER (tài khoản creator link sẵn) cũng dùng được; khi đó cần `tiktok_item_id` của post.

## Kiến trúc (mirror meta-ads-mcp)

```
tools/tiktok-ads-mcp/
  src/index.ts         # MCP server: tool definitions + dispatch + readonly gate
  src/tiktok-client.ts # transport: base v1.3, header Access-Token, code===0 check, paging page/page_size, exchangeAuthCode, upload multipart
  src/report.ts        # buildReportParams (pure) cho /report/integrated/get/
  src/test-live.ts     # harness gọi API thật (npm run bundle:test → test-live.mjs)
  server.mjs           # bundle esbuild (COMMIT) — sửa src thì: python build.py tiktok-ads-mcp
  BUILD-SPEC.md        # spec đầy đủ + endpoint map
```
- Đã đăng ký trong `build.py` (TOOLS) + `setup.py` (MCP_TOOLS) + `.mcp.json`.
- Sửa code nguồn → `python build.py tiktok-ads-mcp` để rebuild bundle, rồi commit `server.mjs`.

## Việc còn mở / next

- **Tạo Spark ad end-to-end thật:** mới verify tới bước ra `identity_id`. Khi muốn chạy thật: bật write, tạo campaign (DISABLE) → adgroup → `tiktok_create_ad` với identity AUTH_CODE → kiểm tra review status qua `tiktok_list_ads` → `tiktok_set_status` ENABLE khi APPROVED. Có thể cần `tiktok_item_id` cho 1 số trường hợp — lấy/xác nhận khi tạo ad thật.
- **Async report** (dataset lớn): hiện dùng synchronous `/report/integrated/get/` (page_size ≤1000). Nếu cần kéo dài ngày/nhiều dimension → thêm tool async (`/report/task/create|check|download`). Chưa làm.
- **Codex:** phiên build này Codex hết hạn đăng nhập → Claude tự build. Lần sau cần sửa lớn, re-auth Codex (`codex login`) rồi giao Codex.
