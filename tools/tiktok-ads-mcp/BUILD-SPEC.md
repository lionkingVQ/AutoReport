# BUILD SPEC — TikTok Ads MCP connector (`tools/tiktok-ads-mcp/`)

> Mirror pattern của `tools/meta-ads-mcp/`. Đọc kèm recon facts: `tiktok_recon.json` (cùng thư mục scratchpad). Đầy đủ endpoint + gotcha đã verify từ TikTok official SDK + portal docs v1.3.

## 0. Mục tiêu & scope
Dựng MCP server đọc + ghi TikTok Marketing API (TikTok for Business), default **READ-ONLY** giống meta-ads.
- **READ (luôn bật):** account info, advertiser list, integrated report (campaign/adgroup/ad level), campaign/adgroup/ad get, creative/video/image info & search, identity get, BC get, tool lists.
- **WRITE (sau cổng `TIKTOK_READONLY=false` + `confirm:true`):** campaign/adgroup/ad create+update+status, budget update, video/image upload, identity create.
- Build được TRỌN VẸN ngay BÂY GIỜ **không cần token** — token chỉ cắm vào lúc cuối (`config/tiktok-credentials.json`).

## 1. Khác biệt cốt lõi so với Meta (KHÔNG copy nguyên transport)
| | Meta | TikTok |
|--|------|--------|
| Base URL | graph.facebook.com | `https://business-api.tiktok.com/open_api/v1.3/` |
| Auth | `access_token` query param | header **`Access-Token: <token>`** (KHÔNG Bearer) |
| Account id | `act_123` | `advertiser_id` (số) |
| POST body | form-urlencoded | **JSON** (`Content-Type: application/json`) |
| Lỗi | HTTP status | luôn HTTP 200, check **`code === 0`** trong body `{code,message,data,request_id}` |
| Paging | `paging.next` URL | `page`/`page_size` + `data.page_info.total_page` |
| Token TTL | ~60d/system-user | **không hết hạn** (Marketing API) — KHÔNG build refresh loop |

## 2. Cấu trúc thư mục (mirror meta-ads-mcp)
```
tools/tiktok-ads-mcp/
  src/index.ts        # MCP server: load creds, mảng tools[] (JSON Schema viết tay), 2 handler ListTools+CallTool, dispatch if-chain, readonly gate, jsonText output
  src/tiktok-client.ts# class TikTokClient — KHÔNG import MCP SDK. base url+version, header Access-Token, getJson/postJson, check code===0, paging page/page_size, exchangeAuthCode(), loadCreds(), resolveRepoPath()
  src/report.ts       # helper build params cho /report/integrated/get/ (dimensions/metrics theo data_level) — pure, dễ test
  package.json        # name tiktok-ads-mcp, type module, dep @modelcontextprotocol/sdk@^1.29.0; dev esbuild/typescript/@types/node; scripts typecheck/bundle/bundle:test (giống meta)
  tsconfig.json       # copy y nguyên meta
  server.mjs          # esbuild bundle output (COMMIT) — banner shim require/__filename/__dirname giống meta
  src/test-live.ts    # harness chạy khi token về (bundle:test → test-live.mjs)
```

## 3. tiktok-client.ts (transport)
- `BASE = process.env.TIKTOK_API_BASE ?? "https://business-api.tiktok.com/open_api/v1.3"`.
- `loadCreds()`: ưu tiên `process.env.TIKTOK_ACCESS_TOKEN`, fallback file `resolveRepoPath(process.env.TIKTOK_CREDENTIALS_PATH ?? "config/tiktok-credentials.json")`. Thiếu → throw hướng dẫn xem `config/tiktok-ads-token-setup-guide.md`.
- Mọi call nghiệp vụ: header `Access-Token: <access_token>`, `Content-Type: application/json`. GET → query string (mảng phải `JSON.stringify`, vd `advertiser_ids=["123"]`, `dimensions=["campaign_id","stat_time_day"]`, `fields`, `filtering`). POST → body JSON.
- Sau mỗi call: parse `{code,message,data,request_id}`; `code !== 0` → throw `Error("TikTok ["+code+"] "+message)`.
- `resolveAdvertiser(args)`: args.advertiser_id → creds.primary_advertiser_id → creds.advertiser_ids[0].
- `exchangeAuthCode(app_id, secret, auth_code)`: POST `/oauth2/access_token/` body `{app_id,secret,auth_code}` → trả `{access_token, advertiser_ids[], scope[]}`. (Dùng khi bootstrap token — KHÔNG dùng header, là endpoint app-level.)
- `listAdvertisers(app_id, secret, access_token)`: GET `/oauth2/advertiser/get/` (app-level, token là param).
- Paging helper: lặp page tới `page_info.total_page`.

## 4. config/tiktok-credentials.json (schema; gitignored, KHÔNG commit)
```json
{
  "app_id": "", "app_secret": "", "access_token": "",
  "scopes": [], "advertiser_ids": [{ "advertiser_id": "", "advertiser_name": "", "currency": "", "timezone": "" }],
  "primary_advertiser_id": "", "token_type": "marketing_api", "token_expires_at": "never",
  "created": "", "updated": "", "note": ""
}
```
Tạo file `.example` (commit) + để file thật gitignored. Thêm vào `CREDS` list của setup.py (chỉ báo thiếu, KHÔNG auto-tạo).

## 5. Danh sách MCP tool (tên `tiktok_*`)
**READ (luôn bật):**
- `tiktok_list_advertisers` — /oauth2/advertiser/get/ (cần app_id+secret+token)
- `tiktok_advertiser_info` — /advertiser/info/ (advertiser_ids[], fields)
- `tiktok_get_report` — /report/integrated/get/ : params advertiser_id, report_type(default BASIC), data_level(AUCTION_ADVERTISER|CAMPAIGN|ADGROUP|AD), dimensions[], metrics[](default spend,impressions,clicks,ctr,cpc,cpm,conversion,cost_per_conversion,conversion_rate,video_play_actions,video_watched_6s,video_views_p100,reach,frequency), start_date,end_date, page,page_size, query_lifetime, filtering, enable_total_metrics. (async report task create/check/download = tool optional `tiktok_get_report_async` nếu kịp)
- `tiktok_list_campaigns` — /campaign/get/
- `tiktok_list_adgroups` — /adgroup/get/
- `tiktok_list_ads` — /ad/get/ (gồm review/secondary_status)
- `tiktok_list_videos` — /file/video/ad/search/ ; `tiktok_video_info` — /file/video/ad/info/ ; `tiktok_image_info` — /file/image/ad/info/
- `tiktok_list_identities` — /identity/get/
- `tiktok_list_business_centers` — /bc/get/ ; `tiktok_bc_advertisers` — /bc/advertiser/get/
- `tiktok_tool_region` /tool/region/ , `tiktok_tool_language` /tool/language/ , `tiktok_tool_interest` /tool/interest_category/

**WRITE (gate `TIKTOK_READONLY` + `confirm:true` required):**
- `tiktok_create_campaign` /campaign/create/ — ÉP `operation_status:"DISABLE"` (an toàn, không tự tiêu tiền); chỉ `tiktok_set_status` mới ENABLE được.
- `tiktok_update_campaign` /campaign/update/ (gồm budget cấp campaign khi CBO)
- `tiktok_create_adgroup` /adgroup/create/ — ép DISABLE
- `tiktok_update_adgroup` /adgroup/update/ (budget cấp adgroup + bid)
- `tiktok_create_ad` /ad/create/ — ép DISABLE; nhắc tiền điều kiện upload video/image + identity
- `tiktok_update_ad` /ad/update/
- `tiktok_set_status` — /campaign|adgroup|ad/status/update/ (1 tool nhận level + ids[] + operation_status ENABLE|DISABLE|DELETE). DELETE không hoàn tác → description cảnh báo rõ.
- `tiktok_upload_video` /file/video/ad/upload/ (UPLOAD_BY_FILE cần video_signature=MD5; hỗ trợ UPLOAD_BY_URL)
- `tiktok_upload_image` /file/image/ad/upload/
- `tiktok_create_identity` /identity/create/

## 6. Readonly gate (copy cơ chế meta)
```ts
const TIKTOK_READONLY = (process.env.TIKTOK_READONLY ?? "true").toLowerCase() !== "false";
function assertWriteAllowed(args:any){
  if (TIKTOK_READONLY) throw new Error("Read-only. De ghi: set TIKTOK_READONLY=false trong .mcp.json va truyen confirm:true.");
  if (args?.confirm !== true) throw new Error("Hanh dong ghi can confirm:true.");
}
```
Mọi write tool gọi `assertWriteAllowed(args)` dòng đầu. `confirm` nằm trong `required` của write tool. Create ép status DISABLE. Read tool echo `readonly: TIKTOK_READONLY`.

## 7. Wire .mcp.json (thêm block)
```json
"tiktok-ads": { "command": "node", "args": ["tools/tiktok-ads-mcp/server.mjs"], "env": { "TIKTOK_READONLY": "true" } }
```

## 8. Build / zero-setup
- package.json `bundle` script: esbuild giống meta, `--outfile=server.mjs`, banner shim y nguyên.
- Thêm `"tiktok-ads-mcp"` vào list `TOOLS` trong `build.py`.
- Thêm key `tiktok-ads-mcp` → `tools/tiktok-ads-mcp/server.mjs` vào dict `MCP_TOOLS` trong `setup.py`; thêm `config/tiktok-credentials.json` vào `CREDS`.
- COMMIT `server.mjs`; node_modules gitignored. `check_mcp_registration()` sẽ verify built==wired.

## 9. Acceptance tests (chạy KHÔNG cần live token)
1. `node tools/tiktok-ads-mcp/server.mjs` khởi động + trả ListTools đủ ~24 tool (smoke). Có thể test qua 1 script gửi JSON-RPC list_tools.
2. Schema validation: mỗi tool có inputSchema hợp lệ (type object, required hợp lý). Write tool đều có `confirm` trong required.
3. Dry request-builder: gọi hàm build params của `tiktok_get_report` + `tiktok_set_status` → so khớp URL/body kỳ vọng (vd report GET ra `dimensions=["campaign_id","stat_time_day"]` JSON-stringified, header Access-Token set) — KHÔNG gọi mạng (mock fetch hoặc tách hàm pure trong report.ts).
4. Readonly gate: gọi 1 write tool khi TIKTOK_READONLY=true → trả isError + message hướng dẫn (không chạm mạng).
5. `npm run typecheck` pass.
- `src/test-live.ts`: harness gọi thật khi có token (list advertisers → advertiser_info → 1 report 7 ngày). Bundle qua `bundle:test`. KHÔNG chạy trong CI (cần token).

## 10. Gotcha bắt buộc honor (từ recon)
- code===0 check (không tin HTTP status).
- Mảng trong query phải JSON.stringify; `filtering` là mảng object với `filter_value` = chuỗi JSON.
- date 'YYYY-MM-DD' theo timezone advertiser; multi-advertiser khác tz → `multi_adv_report_in_utc_time`.
- dimensions phải khớp data_level.
- video upload async → poll /file/video/ad/info/ tới khi có video_cover_url.
- mọi ad cần identity_id + identity_type.
- path có trailing slash.
- create ad cần upload creative + identity TRƯỚC.
- bối cảnh 2026: legacy Smart+ sunset 31/03/2026; manual /campaign|/adgroup|/ad/* vẫn dùng. (Chỉ ghi chú, vẫn build manual endpoints.)
