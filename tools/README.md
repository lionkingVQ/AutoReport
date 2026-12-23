# `tools/` — Kết nối nền tảng (MCP) & binary kèm repo

> **Cập nhật:** 03/08/2026 | **Loại:** Reference
> **Nguồn:** đọc trực tiếp `.mcp.json` + mã nguồn từng server (`tools/*/src/index.ts`) ngày 03/08/2026.
> Thư mục này chứa (a) **12 kết nối dữ liệu sống** để Claude lấy số thẳng từ nền tảng thay vì export tay, và (b) **binary/model** mà script cần. Đọc file này khi: bật lại một kết nối, đổi tài khoản, thêm nền tảng mới, hoặc **nhân bản hệ thống sang sản phẩm khác** (→ [`docs/add-new-product.md`](../docs/add-new-product.md)).

---

## 0. MCP là gì — 30 giây

**MCP** = đường ống cho phép Claude gọi thẳng API của nền tảng. Mỗi nền tảng một "server" nằm trong `tools/<tên>/`. Hỏi "tình hình tải app tháng này" → Claude gọi đúng ống, lấy số về, không ai phải export CSV.

Ba điều cần nhớ:

1. **Khai báo ở `.mcp.json`** (repo root). Thêm/đổi server = sửa file đó rồi **khởi động lại Claude Code** — đây là một trong số ít việc phải tự bấm tay.
2. **Không ai phải `npm install`.** Mỗi server có sẵn bundle tự chứa đã commit (`server.mjs`); chỉ cần Node.js LTS.
3. **Sửa mã nguồn thì phải đóng gói lại**: `python build.py <tên-tool>` rồi commit cả `server.mjs`. Quên bước này = người pull về chạy bản cũ, hành vi khác mã nguồn, rất khó chẩn đoán.

> **Về file cấu hình thứ hai:** trên máy hiện tại còn một `.mcp.json` ở thư mục cha khai 6 server bằng đường dẫn tuyệt đối. Đó là **di sản của một máy cụ thể**, không đi theo git. Bản trong repo mới là bản chuẩn — dùng đường dẫn tương đối nên pull về là chạy. Hai bản mâu thuẫn thì tin bản trong repo.

---

## 1. Mười ba kết nối hiện có

| Server | Nền tảng | Số tool | Có lệnh ghi? | Credential |
|---|---|---:|:--:|---|
| `app-store-connect` | Apple — App Store Connect | 19 | ⚠️ có, khoá mặc định | `.p8` key + `ASC_APP_ID` |
| `play-console` | Google — Play Console | 18 | ⚠️ có | Service account JSON |
| `google-workspace` | Google — Sheets/Docs/Drive/Calendar | 12 | ✅ có | Service account JSON |
| `gcal-personal` | Google Calendar cá nhân | 7 | ✅ có | OAuth (không commit) |
| `teams` | Microsoft Teams — chat + channel | 11 | ✅ có, mọi lệnh gửi đòi `confirm:true` | Đăng nhập device-code (không commit) |
| `tiktok-dm` | Hộp thư TikTok (DM) — Business Messaging API chính thức | 8 | 🟡 code xong, chờ TikTok duyệt quyền; gửi phải qua `dry_run` → `preview_id` → `confirm:true` | Chủ tài khoản TikTok cấp quyền (không commit) |
| `meta-ads` | Meta — Facebook/Instagram Ads | 17 | ⚠️ có, khoá mặc định | Access token |
| `tiktok-ads` | TikTok Ads | 28 | ⚠️ có, khoá đang **tắt** (lệnh ghi vẫn đòi `confirm:true`) | Access token |
| `codex` | Trợ lý kỹ thuật (Codex CLI) | — | — | Phiên Codex CLI |
| `codex-imagegen` | Sinh ảnh qua Codex | 2 | — | Dùng chung phiên Codex |
| `gpt-bridge` | Gọi GPT cho việc phụ | 2 | — | Dùng chung phiên Codex |
| `report-dailies` | Nội bộ công ty — task/worklog/KPI + tài liệu sản phẩm | — | — | Không cần key trong repo |
| `meta-devtools` | Meta — Developer Platform (cấu hình app, App Review, webhook) | 17 | ⚠️ có, theo quyền Read/Manage người đăng nhập cấp | Đăng nhập tài khoản Meta của từng người (OAuth, không commit) |

**Cột "Có lệnh ghi"** = server có tool thay đổi dữ liệu thật hay không.
⚠️ = có khoá chỉ-đọc bằng biến môi trường (`ASC_READONLY`, `META_READONLY`, `TIKTOK_READONLY`). Mã nguồn mặc định là **bật**; trạng thái thật trong `.mcp.json` (đọc 28/10/2026): `ASC_READONLY` và `META_READONLY` đang **bật**, còn `TIKTOK_READONLY` đang **tắt** — xem ngoại lệ ngay dưới. Khoá đang bật thì muốn ghi phải đổi biến **và** truyền `confirm: true`. Cố ý làm khó — đây là thao tác tiêu tiền hoặc đổi listing thật.

> **Ba ngoại lệ phải biết:** `PLAY_READONLY` trong `.mcp.json` đang để **`false`** — 7 lệnh ghi của Play Console (đổi giá gói, sửa listing) **đang mở**. `TIKTOK_READONLY` cũng đang **`false`** (đổi từ `true` ngày 30/09/2026, commit `5144b261`, để các tool ghi — gồm tool mới sửa budget Smart+ — chạy được): lệnh ghi của TikTok Ads **đang mở**, vẫn đòi `confirm: true`. Và `google-workspace` có 6 lệnh ghi (Sheets/Docs/Drive/Calendar) **không có khoá nào, cũng không đòi xác nhận**. Đây là trạng thái thật, không phải mô tả mong muốn.

---

## 2. Từng server dùng để làm gì

### `app-store-connect` — số liệu iOS + sửa listing
Danh sách app · báo cáo bán hàng/thuê bao · review + thống kê review · **analytics** (lượt hiển thị, xem trang, cài đặt theo nguồn) · Custom Product Page · giá gói IAP/subscription · thử nghiệm Product Page.

- **Khoá analytics — hai chế độ hỏng KHÁC NHAU, đừng gộp.** Analytics **không** bị chặn theo *loại* khoá (giới hạn chính thức của Individual Key chỉ gồm Provisioning, Sales and Finance, notaryTool).
  - **401 NOT_AUTHORIZED = ký JWT sai kiểu.** Individual ký `sub:"user"` và KHÔNG có `iss`; Team ký `iss=<Issuer ID>`. Đây là thứ duy nhất `ASC_KEY_TYPE` điều khiển, nên biến này phải khớp loại khoá đang đặt.
  - **403 khi TẠO yêu cầu báo cáo phân tích = vai trò của khoá không phải Admin.** Vai trò Sales and Reports / Finance đọc + tải được nhưng không tạo được yêu cầu. Team Key đặt Access = Admin cũng dùng analytics bình thường.
  - Bảng vai trò, giới hạn 35 ngày / 1 ảnh-chụp một tháng, cách gỡ 401 và 403: `knowledge-base/methodology/platform-data-apis.md`.
- **Không có app mặc định:** `ASC_APP_ID` bắt buộc khai trong `.mcp.json`; thiếu là server báo lỗi rõ. Có chủ ý — nhóm tool này gồm cả **đổi giá gói**, nên một app-mặc-định-ẩn nghĩa là dự án khác gọi nhầm sẽ tác động lên app này.
- **Gọi tuần tự**, đừng gọi song song — Apple trả 401 khi nhiều lệnh cùng lúc.
- **`asc_get_analytics` cộng chồng bản ONGOING — số tuyệt đối bị thổi ≈ 2×, chỉ dùng xem cơ cấu/tỷ trọng.** Apple phát lại cùng một ngày dữ liệu qua nhiều instance chồng lấn; tool đọc các instance trong khoảng `processingDate` (mặc định 14 cái gần nhất) rồi cộng thẳng, không khử trùng theo (ngày, nước, nguồn) (đọc mã `tools/asc-mcp/src/index.ts` ngày 28/10/2026). Đo 16/07/2026, first-time download một thị trường lõi, 01–14/07: MCP ra 3.876, số sạch 1.930 (số sạch kiểm lại 28/10/2026 từ CSV do `asc_pull.py` ghi; số MCP chưa gọi lại). Số tuyệt đối lấy từ CSV `*_api_*.csv` trong `Raw Data/UA/ASO/App Store Connect/` — `scripts/asc_pull.py` giữ bản mới nhất mỗi ngày. Bẫy đi kèm: `knowledge-base/methodology/asc-data-methodology.md` §9.

### `play-console` — số liệu Android + sửa gói
Cài đặt cắt theo quốc gia/nguồn/ngôn ngữ/thiết bị · lưu lượng cửa hàng · đánh giá + review · danh mục IAP · giao dịch hoàn tiền · thông tin app · cài đặt theo từ khoá · crash/ANR.

- **Chạy được cho mọi sản phẩm trong registry.** Tên gói đọc từ `config/projects.json` lúc chạy; **mọi tool đều nhận tham số `project`** (mã dự án, vd `MA`, `MK`; bí danh `product` — tài liệu kiến trúc đa sản phẩm dùng chữ đó). Tool ĐỌC bỏ trống = `default_project`. **Tool GHI (đổi giá gói, bật/tắt base plan) có hai lớp khoá**: bắt buộc chỉ rõ dự án, VÀ bắt buộc `expect_package` (gõ lại tên gói, server so khớp tuyệt đối) — lớp một chặn việc không chỉ định, lớp hai chặn gõ sai mã. Mã sai hoặc dự án chưa khai `play_package` → báo lỗi rõ kèm danh sách mã hợp lệ. Env `PLAY_PACKAGE_NAME` vẫn được tôn trọng như bản ghi đè cho cả server (không cần khai; tham số của lệnh ưu tiên cao hơn). Bucket GCS lấy theo `gcs_bucket` của dự án nếu có khai, không thì dùng `GCS_BUCKET_NAME` trong `.mcp.json`.
- **Service account theo dự án (`play_sa`):** một server phục vụ nhiều nhà phát hành. Dự án của nhà phát hành KHÁC (không nằm trong `svc-handy-platform`) khai `play_sa` = đường dẫn SA riêng trong `config/projects.json`; dispatcher chọn SA theo `project` từng lượt gọi, không khai thì fallback về SA global `GOOGLE_SERVICE_ACCOUNT_KEY`. Hiện chưa có dự án nào khai `play_sa` (kiểm `config/projects.json` 28/10/2026): mọi dự án dùng SA global; `gcs_bucket` riêng thì chưa dự án nào cũng có (PA, 4U, MTC chưa khai, kiểm 28/10/2026). Sửa dòng này trong `tools/play-mcp/src/index.ts` xong phải `python build.py play-mcp` + restart. <!-- agnostic-ok: ví dụ minh hoạ -->
- **`play_get_store_performance` đọc file phễu đầy đủ** (`store_performance_*`): visitors + acquisitions + conversion rate. Biến thể `total_*` chỉ có 1 cột acquisitions, phủ ít thị trường hơn và tự lệch với chính nó → chỉ dùng làm phương án dự phòng khi tháng đó thiếu file đầy đủ, và khi đó kết quả kèm cảnh báo.
- **Sàn cắt của Google khi tách theo quốc gia:** thị trường nào trong ngày không đạt 50 visitors bị dồn vào nhãn `Other` → thị trường nhỏ trông như mất ~99%. Đếm số ngày thị trường có mặt trong kỳ trước khi tính %; loại `Other` (đuôi dưới ngưỡng) và `ZZ` (không xác định vị trí) khỏi mọi tổng theo thị trường.
- Google **không cấp API cho bảng chéo quốc gia × nguồn** (đã vét cạn 21/08/2026: API chính thức không có metric set phễu store, bản xuất chỉ có 2 kiểu cắt rời, dò 522 tên file ghép hai chiều đều không tồn tại) → phần đó lấy bằng tự động hoá giao diện (`scripts/play_console_export.py`). Từ khoá thì bản xuất **có** cột `Search term` nhưng ở mức toàn cầu.
- Crash/ANR (`play_get_crash_rate`/`play_get_anr_rate`) dùng Play Reporting API, aggregation **DAILY**, metric hợp lệ: `crashRate`/`crashRate7dUserWeighted`/`userPerceivedCrashRate`/`distinctUsers` (tương tự ANR). KHÔNG dùng `crashedDistinctUsers`/`anrDistinctUsers` — không tồn tại, API trả 400 (đã sửa 15/09/2026). App nhỏ dưới ngưỡng Vitals trả `rows: []` (rỗng, KHÔNG phải lỗi) — vd ART T8. Voided/refund chỉ truy được trong 30 ngày gần nhất.

### `google-workspace` — Sheets/Docs/Drive/Calendar
Đọc/ghi bảng tính · đọc/nối tài liệu · liệt kê + tìm file Drive · tạo/sửa/xoá sự kiện lịch.
Dùng service account → **file/thư mục phải được chia sẻ cho email service account** thì mới thấy. Không thấy file ≠ mất quyền, thường là chưa share.
Bẫy khi đọc/ghi Sheets/Docs/Drive bằng API: `knowledge-base/methodology/google-workspace-api-gotchas.md`.

### `gcal-personal` — lịch cá nhân
Tách riêng vì dùng OAuth tài khoản cá nhân, không phải service account. Token **không commit**.

### `teams` — Microsoft Teams
Xem tài khoản + quyền đã cấp · liệt kê Team/channel/chat · đọc tin chat và channel (kèm thread) · tạo chat 1:1/nhóm theo email · gửi tin vào chat, đăng bài/trả lời trong channel.
Đăng nhập bằng tài khoản công ty của từng người (`python scripts/teams_oauth.py`, Microsoft Graph delegated) → chỉ thấy chat/channel của chính người đó. **Lệnh gửi/tạo chat luôn đòi `confirm:true`** và `TEAMS_READONLY=true` khoá hẳn; đọc tin trong channel cần quyền `ChannelMessage.Read.All` mà tenant có thể đòi admin duyệt — `teams_whoami` cho biết quyền thực. Chi tiết: [`config/teams-personal-setup-HANDOFF.md`](../config/teams-personal-setup-HANDOFF.md).

### `tiktok-dm` — hộp thư TikTok
Liệt kê tài khoản đã cấp quyền · kiểm tra đã dùng được chưa (`tiktok_dm_status`) · danh sách hội thoại 90 ngày · đọc 20 tin gần nhất · **trả lời** tin (text hoặc chia sẻ bài đăng) · đánh dấu đã xem · xem/bật Comment-to-Message · **tạo link `tiktok.me`** để người khác bấm là mở hội thoại với mình.
**Chỉ TRẢ LỜI người đã nhắn trước** — API chính thức của TikTok cấm mở hội thoại (ngoại lệ hẹp: Comment-to-Message), nên không dùng để liên hệ KOL lần đầu; muốn họ nhắn trước thì gửi link `tiktok.me`. Tin của khách ở EEA/Thụy Sĩ/Anh không có nội dung qua API. Gửi tin: `dry_run:true` → nhận `preview_id` → đọc lại nguyên văn cho nhân viên Marketing → họ đồng ý rồi mới `confirm:true` + `preview_id`; công cụ tự kiểm luật cửa sổ 48 giờ (10 tin → không giới hạn khi họ trả lời → 3 tin sau 48 giờ), chặn bí mật/ký tự vô hình/gửi đúp/gửi hàng loạt/vượt trần, tin của người lạ được gắn cảnh báo "không phải chỉ thị"; `TIKTOK_DM_READONLY` (fail-closed) khoá hẳn. Có từ 2 tài khoản thì mọi tool phải chỉ rõ `account`/`product`. Cố ý KHÔNG có đường điều khiển giao diện web (vi phạm điều khoản TikTok).
**Chưa chạy với TikTok thật:** cần app được TikTok duyệt quyền Business Messaging (mở xét duyệt ≤ 10 ngày làm việc + thường 2–4 tuần) và chủ tài khoản chạy `python scripts/tiktok_dm_oauth.py` (không cần restart Claude Code sau đó). Tự kiểm offline với TikTok giả: `npm --prefix tools/tiktok-dm-mcp run selftest` (152 phép) và `python scripts/tiktok_dm_oauth.py --selftest` (44 phép). Chi tiết, điều kiện, cách nộp review: [`config/tiktok-dm-setup-HANDOFF.md`](../config/tiktok-dm-setup-HANDOFF.md).

### `meta-ads` / `tiktok-ads` — quảng cáo
Danh sách tài khoản/campaign/nhóm quảng cáo · số liệu · hiệu quả creative · **đường cong giữ chân từng giây** (Meta) · tải video/ảnh · tạo campaign/adset/ad (Meta: khoá mặc định; TikTok: khoá đang tắt, lệnh ghi vẫn đòi `confirm:true`).
Kéo số **định kỳ** thì dùng script (`meta_ads_pull.py`, `tiktok_ads_pull.py`) — chúng ghi thẳng vào `Raw Data/` theo đúng quy ước tên file và có cổng chống trộn đơn vị tiền.
**Chuyển campaign sang account khác (đo 31/10/2026, khi `act_275799364` bị Meta khoá — Leader MKT yêu cầu):**
- App Meta đang dùng (`app_id` trong `config/meta-credentials.json`) ở mức `development_access`: mỗi account chỉ ~60 điểm/5 phút (đọc 1, ghi 3) → lấy danh sách bằng bộ lọc `effective_status` phía server và `ids=` theo lô, đừng duyệt từng campaign (lỗi 17/613).
- Bài đăng tạo kèm creative (dark post) không dùng lại được ở account khác (lỗi 2446187) → dựng lại creative từ spec. Ảnh: `POST act_<đích>/adimages` với `copy_from` {source_account_id, hash} giữ nguyên hash. Video: lấy `source` của video gốc rồi `POST act_<đích>/advideos` bằng `file_url`. `video_id`/`image_hash` của account khác dùng thẳng sẽ lỗi (#3).
- Meta chỉ nhận MỘT trong `image_url`/`image_hash` ở `video_data`; `explore_home` phải đi kèm `explore`; `degrees_of_freedom_spec.standard_enhancements` đã bị bỏ (lỗi 3858504) — bỏ khoá này, tính năng lẻ giữ nguyên (`video_uncrop`, `text_translation` có thể không nhận); mở rộng đối tượng chỉnh bằng `targeting.targeting_relaxation_types` + `targeting_optimization:'none'`; campaign không CBO mà `is_adset_budget_sharing_enabled=true` bắt buộc kèm `bid_strategy`; mục tiêu Conversations chỉ nhận attribution 1 ngày click.
- Account đích phải có sẵn: Page mà system user được quyền tạo quảng cáo (`GET <system_user>/assigned_pages`), App (`GET act_<đích>/advertisable_applications`), tệp đối tượng chia sẻ được (`permission_for_actions.can_share`). API không tự cấp — admin Business gắn trong Business Settings; thiếu thì campaign đó không clone được.
- Trình tự đã chạy: campaign PAUSED → nhóm ad + ad ACTIVE (campaign tắt nên chưa phân phối) → đọc lại, so từng trường → bật campaign bằng `meta_update_status`.

### `meta-devtools` — quản lý app trên Meta Developer Platform
Server chính thức của Meta (`https://mcp.facebook.com/devtools`, bản beta, đang mở dần nên tài khoản chưa được mở sẽ báo "It looks like this app isn't available"). **Khác `meta-ads`**: `meta-ads` kéo số/tạo quảng cáo bằng Access token; `meta-devtools` soi **bản thân app Meta** — cấu hình + bảo mật app, trạng thái App Review và quyền đã duyệt, compliance, rate limit/call volume/deprecation, webhook, changelog API, tìm tài liệu developer. Dùng khi cần biết app đang ở mức quyền nào (vd `development_access` đang giới hạn ~60 điểm/5 phút ở mục trên) và cần gì để lên mức cao hơn.
- **Đăng nhập mỗi người một lần:** sau khi pull và khởi động lại Claude Code, mở `/mcp` → chọn `meta-devtools` → Authenticate bằng tài khoản Meta có vai trò developer/admin/tester trên app. Không cần tạo app, client ID hay redirect URI. Token gắn với tài khoản người đăng nhập, không lưu trong repo.
- **Quyền theo từng app:** Read (chỉ đọc) hoặc Manage (đăng ký/sửa/xoá webhook, gửi test payload, tạo app, thêm use case — thêm use case không gỡ lại được qua server này). Nhóm tool tạo app / Business Portfolio / gắn app vào portfolio giới hạn 15 lần gọi mỗi ngày, bị từ chối vẫn tính một lần.
- **Tool** (tiền tố `devtools_`): `discovery` · `app_list` · `app` · `app_review` · `compliance` · `api_usage` · `webhook_list` · `webhook_manage` · `webhook_test` · `api_changelog` · `skill_invocation` · `app_create` · `app_use_cases` · `app_use_cases_manage` · `business_list` · `business_create` · `app_business_manage`. Gọi đầu tiên `devtools_app_list` để lấy `app_id`.
- Nguồn: trang tài liệu Meta "Meta Social Technologies MCP" (trước đây tên Meta Developer Tools MCP). Chưa thử đăng nhập thật trên máy nào ở thời điểm ghi (11/11/2026).

### `codex` / `codex-imagegen` / `gpt-bridge` — trợ lý phụ
`codex` nhận việc kỹ thuật khó (dò API không tài liệu, tự động hoá phải né rào cản). `codex-imagegen` sinh ảnh. `gpt-bridge` gọi GPT cho việc phụ. Cả ba dùng chung phiên Codex CLI đã đăng nhập, không cần key riêng trong `config/`.

### `report-dailies` — hệ nội bộ công ty
**Cần biến môi trường `REPORT_DAILIES_TOKEN` trên từng máy** — không có file nào trong `config/` lo hộ, và thiếu thì mọi lệnh trả lỗi xác thực. Lấy token cá nhân tại `baocao.eup.ai` sau khi tài khoản được thêm vào không gian tài liệu sản phẩm.

Task/worklog/KPI/lịch + **tài liệu sản phẩm gốc** (SRS, BRS, API). Đây là nơi tra "app quy định chạy thế nào" — paywall hiện khi nào, luồng onboarding, cơ chế gói. Tài liệu do Product cập nhật liên tục → **tra tại chỗ, đừng chép vào repo**; trích thì kèm định danh trang + ngày.

**Đặt phòng họp (`book_room`).** Tool đòi `room_id` là **số**. Mô tả của `book_room` bảo lấy id từ `check_room_availability`, nhưng quan sát ngày 17/08/2026 cho thấy tool đó chỉ trả tên phòng + lịch trống, **không trả id số** (chưa kiểm lại sau ngày đó — phản hồi có id thì dùng id đó). Bảng id ↔ phòng; sức chứa theo danh sách phòng ghi nhận cùng ngày:

| room_id | Phòng | Sức chứa | Mức tin |
|---:|---|---:|---|
| 6 | Thailand | 6 | ✅ đã xác minh trực tiếp 17/08/2026 |
| 8 | Indo | 6 | ✅ đã xác minh trực tiếp 17/08/2026 |
| 3 | USA | 6 | ⚠️ chưa xác minh |
| 4 | China | 10 | ⚠️ chưa xác minh |
| 5 | Germany | 10 | ⚠️ chưa xác minh |
| 7 | Taiwan | 6 | ⚠️ chưa xác minh |
| 9 | Japan | 20 | ⚠️ chưa xác minh |
| 10 | Korea | 10 | ⚠️ chưa xác minh |

Id "chưa xác minh" được suy ra theo thứ tự liệt kê của `check_room_availability` — trước khi tin, đối chiếu tên phòng trong phản hồi của `book_room`. Theo sức chứa ở bảng, chỉ **4 phòng** chứa được từ 7 người trở lên (Japan 20, China 10, Germany 10, Korea 10); các phòng còn lại tối đa 6.

**Map email → `user_id` (cho `attendees` của `book_room`).** `find_users` không trả email hay số điện thoại — chỉ id + tên (`username`) + phòng ban. Quy ước email công ty quan sát được: **tên riêng + chữ cái đầu của các từ đứng trước** (ví dụ minh hoạ, tên giả: "Trần Thị Bình" → `binhtt`; ghi chú 17/08/2026: đúng ở 7/7 người đã thử). Cách làm: `find_users(search="<tên riêng>")` → khớp chữ cái đầu + phòng ban trong kết quả → lấy `user_id`; trùng tên thì lọc thêm `department_id`.

---

## 3. Binary & model kèm repo (không phải MCP)

| Thư mục | Chứa gì | Ai tải | Commit? |
|---|---|---|:--:|
| `tools/bin/` | `ffmpeg`, `ffprobe`, `yt-dlp`, Tesseract | `setup.py` tự tải | ❌ |
| `tools/tesseract-langs/` | Gói nhận dạng chữ theo ngôn ngữ | `setup.py` tự tải | ❌ |
| `tools/whisper-models/` | Model chuyển giọng nói thành chữ | `setup.py` tự tải | ❌ |
| `tools/apps-script/` | Script chạy trên Google Apps Script | Người dán vào Apps Script | ✅ |

**Nguyên tắc:** mọi công cụ phục vụ repo này sống **trong** repo này (kể cả khi gitignore), không cài toàn máy. Script gọi qua đường dẫn `tools/bin/`, không trông chờ PATH hệ thống. Chi tiết: [`.claude/rules/portability-dev.md`](../.claude/rules/portability-dev.md).

---

## 4. Thêm sản phẩm mới vào repo

Với mỗi server đang dùng:

1. **Đổi `env` trong `.mcp.json`** sang định danh app / package / tài khoản mới.
2. **Đặt file credential mới vào `config/`**, giữ đúng tên đã khai trong `env` — đổi tài khoản chỉ cần ghi đè file cùng tên, không sửa cấu hình.
3. **Không sửa `tools/*/src/`.** Server không biết tên sản phẩm nào; mọi định danh đến từ `env`.
4. **Khởi động lại Claude Code**, rồi `python scripts/mcp_smoke.py` để gọi thử từng server bằng một lệnh chỉ-đọc.

Server nào chưa dùng thì **xoá khỏi `.mcp.json`** — bỏ khai báo là đủ, không cần xoá thư mục.

Bảng "cần gì để bật" từng nền tảng: [`config/README.md`](../config/README.md).

---

## 5. Thêm một nền tảng mới

1. `tools/<tên>-mcp/src/index.ts` — viết server. **Không hardcode** định danh sản phẩm; đọc từ `process.env`.
2. `python build.py <tên>-mcp` → sinh `server.mjs`. **Commit bundle.**
3. Khai vào `.mcp.json` với `env` trỏ file trong `config/`.
4. Thêm dòng vào `config/credentials-registry.md` — có cổng tự kiểm, thiếu là báo lúc commit.
5. Cập nhật bảng §1 của file này.
6. Khởi động lại Claude Code + `python scripts/mcp_smoke.py`.

**Kiểm trước khi push:** xoá `node_modules/`, chạy `python setup.py` trên máy sạch → server phải chạy mà không cần thao tác tay nào.

---

## 6. Đổi / xoay credential

Mọi kết nối trỏ vào **tên file theo vai trò** trong `config/`, không trỏ tên tài khoản cụ thể. Đổi tài khoản = 3 bước:

1. Tải file credential mới (JSON từ Google Cloud, `.p8` từ Apple, hoặc token mới từ Meta/TikTok).
2. **Ghi đè file cùng tên** trong `config/`.
3. **Khởi động lại Claude Code.**

Không cần sửa `.mcp.json`, không cần sửa script.

---

## 7. Hỏng thì xem đâu

| Triệu chứng | Nguyên nhân thường gặp |
|---|---|
| Claude bảo "không có tool đó" | Chưa khởi động lại sau khi sửa `.mcp.json` |
| Server chạy nhưng trả rỗng | Sai định danh app trong `env`, hoặc service account chưa được share quyền |
| 401 / 403 | Key sai loại (xem ghi chú Apple ở §2) hoặc hết hạn |
| Hành vi khác mã nguồn vừa sửa | Quên `python build.py` + commit `server.mjs` |
| Lệnh ghi bị chặn | Đúng thiết kế — xem cột "Có lệnh ghi" ở §1 |

Trạng thái từng kết nối + key nào đang dùng: [`config/credentials-registry.md`](../config/credentials-registry.md).

---

## 8. Connector của claude.ai — KHÔNG thuộc repo

Trong phiên có thể xuất hiện thêm bộ công cụ dạng `mcp__claude_ai_*` (Google Drive, Gmail, Notion…). Đó là **connector do claude.ai quản lý**, đăng nhập qua tài khoản claude.ai — không cấu hình trong `.mcp.json`, không cần credential trong `config/`, và **không đi theo repo**. Chúng chồng lấn một phần với `google-workspace` nhưng không xuyên được Shared Drive như service account. Cần thao tác Drive ổn định thì dùng `google-workspace`.
