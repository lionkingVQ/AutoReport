# Credentials Registry

> **Cần chìa/ID cho MỘT SẢN PHẨM cụ thể (kéo data, gọi MCP nền tảng) → chạy `python scripts/data_access.py --product <MÃ>` TRƯỚC.** Thẻ truy cập trả lời theo sản phẩm × nguồn: chìa nào, ID nào, lệnh nào, nguồn nào `CHƯA NỐI`, bẫy gì — đừng dò từng chìa trong file này. Công thức từng nguồn: `config/data_access.json`; ID/chìa riêng sản phẩm khai ở `config/projects.json`.
> File này xếp theo **CHÌA / DỊCH VỤ** (Key ID, scope, cách xoay, trạng thái MCP) — đọc khi cần chi tiết một chìa. Không hỏi user về SA path hay API key — tra cứu ở đây hoặc ở thẻ.

---

## Quy tắc chọn credential

| Tác vụ | File credential | Cách gọi |
|--------|-----------------|----------|
| Play Console — installs, ratings, reviews, store traffic | **`svc-handy-platform.json`** | MCP `play-console` (tự động) |
| App Store Connect — sales, reviews, analytics | 5 khoá khai trong `config/asc-accounts.json` (`apple-1` mặc định, `apple-2`, `apple-3`, `apple-4`, `apple-5`) | MCP `app-store-connect` (tự động; chọn nhà bằng tham số `account`) |
| Google Sheets / Docs / Drive / Calendar | `sa-workspace.json` | MCP `google-workspace` (tự động) |
| Google Calendar cá nhân | `gcal-personal-credentials.json` (local, gitignored) | MCP `gcal-personal` |
| Microsoft Teams — đọc/gửi chat + channel | `teams-personal-credentials.json` (local, gitignored) | MCP `teams` |
| Hộp thư TikTok (DM) — xem/trả lời tin (chỉ trả lời người đã nhắn trước) | `tiktok-dm-personal-credentials.json` (local, gitignored) + `tiktok-dm-app.json` (dùng chung) | MCP `tiktok-dm` (chờ TikTok duyệt quyền) |
| BigQuery, Play raw data export | `sa-bigquery.json` (MA và các sản phẩm dùng dự án GCP chung) · `sa-bigquery-AA.json` (Artasy, dự án GCP riêng) | Script Python / bq CLI — chìa khoá đọc theo sản phẩm từ `ga4_sa_key` trong `config/projects.json` |
| DB admin nội bộ sản phẩm (kho tranh, hành vi, mua) | `config/admin-db-<MÃ>-credentials.json` (gitignored, có mật khẩu) | `scripts/admin_db_query.py --product <MÃ>` (read-only; cần allow rule) |
| Web admin sản phẩm (danh sách đơn mua gần realtime — không có API JSON) | `config/admin-web-<MÃ>-credentials.json` (gitignored, email + mật khẩu form đăng nhập, tài khoản đầy quyền) | `scripts/admin_purchases_pull.py --product <MÃ>` (chỉ GET) |
| Push notification (Firebase Cloud Messaging) | Cùng khoá BigQuery/GA4 của sản phẩm (`ga4_sa_key`) — chỉ dùng được nếu project đã cấp quyền `firebase.messaging` | `scripts/fcm_send.py --product <MÃ> --topic/--token ...` — hiện đã xác nhận cho AA (05/10/2026) |
| Singular — đo lường cài đặt (attribution): cài đặt quy cho nguồn nào, doanh thu cohort theo campaign | **`singular-credentials.json`** (Reporting API key, chỉ đọc) | Script `scripts/singular_pull.py --product <MÃ>` (không qua MCP) |
| AppLovin — chi phí / creative quảng cáo AppLovin theo ngày | **`applovin-credentials.json`** (Report Key, chỉ đọc) | Script `scripts/applovin_pull.py --product <MÃ>` (không qua MCP) |

---

## Chi tiết từng credential

### `config/svc-handy-platform.json` — Play Console
- **⚠️ Tên file:** `.mcp.json` và **mọi script Play** đều đọc `svc-handy-platform.json`. File `config/sa-play-console.json` là **bản sao trùng khít** (cùng md5) và **không mã nào đọc** — đừng sửa nhầm file đó rồi tưởng đã xoay khoá. Khi đi xin quyền Play Console, hỏi rõ email của service account NÀY.
- **Project GCP:** `handy-platform-656`
- **SA email:** `tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com`
- **Scopes:** `androidpublisher`, `playdeveloperreporting`
- **MCP:** `play-console` trong `.mcp.json`
- **Đa sản phẩm:** tool **ĐỌC** nhận tham số `project` (bí danh `product`) — mã dự án trong `config/projects.json` → lấy đúng app Android của sản phẩm đó, không cần sửa `.mcp.json`. Đã kiểm: đọc được app thứ hai (`MK`) trong cùng phiên. Bucket GCS lấy theo `gcs_bucket` của sản phẩm nếu có khai, không thì dùng bucket trong `.mcp.json` — một tài khoản nhà phát hành thì một bucket chứa nhiều app (đã đếm: 14 package trong bucket hiện tại).
- **Tool GHI (đổi giá gói, bật/tắt base plan) có HAI LỚP KHOÁ** — thiếu lớp nào cũng không ghi gì: (1) **bắt buộc chỉ rõ dự án** (`project`/`product`), không có mặc định cho nhánh ghi; (2) **bắt buộc `expect_package`** = tên gói Android gõ lại bằng tay, server so khớp tuyệt đối với tên gói mà mã dự án trỏ tới. Lớp 1 chặn việc KHÔNG chỉ định; lớp 2 chặn GÕ SAI MÃ (hai mã hai ký tự rất dễ lẫn, mà hậu quả là đổi giá app khác trên store thật). Sau đó vẫn còn `PLAY_READONLY` và `confirm:true`. Đã kiểm 21/08/2026 đủ 4 ca: thiếu mã → chặn · thiếu `expect_package` → chặn kèm tên gói đúng · gõ sai tên gói → chặn kèm cả hai giá trị · đúng cả hai → đi tiếp và dừng ở `confirm:true`.

### `config/sa-workspace.json` — Google Workspace + Calendar
- **Project GCP:** `mazii-marketing` (của team, tạo 19/06/2026 — thay SA công ty cũ)
- **SA email:** `mazii-team-bot@mazii-marketing.iam.gserviceaccount.com`
- **Scopes:** `spreadsheets`, `documents`, `drive`, `calendar`
- **MCP:** `google-workspace` trong `.mcp.json`
- **Tools:** `sheets_read/write/append/list`, `docs_read/append`, `drive_list/search`, `calendar_list_events/create_event/update_event/delete_event`
- **Calendar:** mặc định `CALENDAR_ID=primary` (lịch của chính SA). Override qua env `GOOGLE_CALENDAR_ID`. TZ mặc định `Asia/Ho_Chi_Minh` (env `GOOGLE_CALENDAR_TZ`).
- **⚠️ Lưu ý:** File/Sheet/Doc phải được share cho SA email trên với quyền Editor trước khi dùng được. SA mới ≠ SA cũ → **phải re-share lại** mọi file.
- **Backup SA công ty cũ:** `config/sa-workspace.json.company.bak` (email `id-mazii-content-bot@mazii-community-auto-content...`) — restore file này nếu cần rollback.

### Google Calendar cá nhân — MCP `gcal-personal`
- **MCP:** `gcal-personal` trong `.mcp.json`
- **Auth:** OAuth2 installed-app (Desktop client) + refresh token local, không dùng service account.
- **Scope:** `https://www.googleapis.com/auth/calendar` (Calendar read/write). Không đụng Gmail.
- **2 file (tách dùng-chung vs cá-nhân):**
  - `config/gcal-oauth-client.json` — OAuth client **DÙNG CHUNG, COMMIT** (client_id + client_secret Desktop app; secret Desktop không phải bí mật thật). Không chứa refresh_token.
  - `config/gcal-personal-credentials.json` — token **CÁ NHÂN, GITIGNORED** (refresh_token gắn tài khoản mỗi người). MCP đọc file này.
- **Lấy token:** thành viên chạy `python scripts/gcal_oauth.py` (tự lấy client dùng chung → đăng nhập tài khoản riêng → ghi token cá nhân). Người quản trị dựng client: `python scripts/gcal_oauth.py --init`. Chi tiết: `config/gcal-personal-setup-HANDOFF.md`.
- **Điều kiện thành viên:** email phải nằm trong **Test users** của project GCP (chế độ Testing).
- **Env:** `GCAL_CREDENTIALS` override path token; `GCAL_TZ` default `Asia/Ho_Chi_Minh`; `GCAL_READONLY=true` để chặn create/update/delete/quick_add.

### Microsoft Teams cá nhân — MCP `teams`
- **MCP:** `teams` trong `.mcp.json` (`tools/teams-mcp/`) — đọc/gửi chat 1:1, nhóm và channel qua Microsoft Graph.
- **Auth:** OAuth2 device-code (client công khai, không secret) + refresh token local; không dùng service account.
- **Scope mặc định:** `User.Read`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Chat.ReadWrite`, `ChannelMessage.Send` (+ `ChannelMessage.Read.All` nếu xin thêm bằng `--scopes-extra`). Quyền thực được cấp do tenant quyết định — `teams_whoami` liệt kê.
- **2 file (tách dùng-chung vs cá-nhân):**
  - `config/teams-oauth-client.json` — client **DÙNG CHUNG, COMMIT** (client_id công khai của Microsoft Graph Command Line Tools; công ty có app Azure riêng thì thay). Không chứa token.
  - `config/teams-personal-credentials.json` — token **CÁ NHÂN, GITIGNORED** (refresh_token gắn tài khoản mỗi người; MCP tự ghi lại khi Microsoft xoay token).
- **Lấy token:** `python scripts/teams_oauth.py` (nhập mã ở trang Microsoft, đăng nhập tài khoản công ty). Chi tiết + xử lý tenant chặn: `config/teams-personal-setup-HANDOFF.md`.
- **Env:** `TEAMS_CREDENTIALS` override path token; `TEAMS_READONLY=true` chặn mọi lệnh gửi/tạo chat. Lệnh gửi luôn đòi `confirm:true`.

### Hộp thư TikTok (DM) — MCP `tiktok-dm`
- **MCP:** `tiktok-dm` trong `.mcp.json` (`tools/tiktok-dm-mcp/`, 8 tool) — xem hộp thư + trả lời tin TikTok qua **TikTok Business Messaging API chính thức** (open_api v1.3 `/business/message/*`, Open Beta từ 16/05/2025). Hướng dẫn đầy đủ: `config/tiktok-dm-setup-HANDOFF.md`.
- **TRẠNG THÁI (27/10/2026): code xong, CHƯA chạy được với TikTok thật.** Còn hai điều kiện bên ngoài: (1) app TikTok for Business phải được TikTok cấp quyền **Business Messaging** sau Data Security & Privacy Review thủ công — mở xét duyệt ≤ 10 ngày làm việc sau khi nộp form, rồi thường 2–4 tuần đánh giá, không theo dõi được tiến độ; (2) chủ từng tài khoản TikTok tự bấm cấp quyền.
- **Vì sao token quảng cáo không dùng được:** hộp thư đòi token NGẮN HẠN của CHỦ TÀI KHOẢN (`/tt_user/oauth2/token/`), khác loại token advertiser của `tiktok-ads`. Đã thử thật 27/10/2026: gọi `/business/message/conversation/list/` bằng token quảng cáo → `40105`, giống hệt token rác.
- **Auth:** `Access-Token` sống 1 ngày; làm mới bằng refresh_token sống 1 năm qua `/tt_user/oauth2/refresh_token/`; thu hồi qua `/tt_user/oauth2/revoke/` (`--forget`). Dùng chung `app_id`/`app_secret` của `tiktok-credentials.json`.
- **2 file (tách dùng-chung vs cá-nhân):**
  - `config/tiktok-dm-app.json` — link cấp quyền + redirect URL của app, **DÙNG CHUNG, COMMIT** (công khai, không bí mật). Đặt một lần bằng `python scripts/tiktok_dm_oauth.py --set-app --auth-url "<link>"`.
  - `config/tiktok-dm-personal-credentials.json` — token **CÁ NHÂN, GITIGNORED** (refresh_token từng tài khoản TikTok; MCP tự ghi lại khi TikTok xoay token; khoá ghi bằng file `.lock`; file ghi quyền riêng tư).
- **Lấy token:** chủ tài khoản chạy `python scripts/tiktok_dm_oauth.py --alias <tên> --product <MÃ> --no-prompt` (tự bấm Authorize trên trang TikTok; script KHÔNG nhập mật khẩu hộ; kiểm `state` chống link giả). `--status` xem, `--check` thử hộp thư, `--forget --yes` thu hồi + xoá. **Không cần restart Claude Code sau khi cấp quyền** (chỉ lần đầu pull `.mcp.json` mới phải duyệt server). Có từ 2 tài khoản thì mọi tool phải chỉ rõ `account` hoặc `product`.
- **Giới hạn của TikTok (không phải của công cụ):** chỉ TRẢ LỜI người đã nhắn trước, cấm mở hội thoại (ngoại lệ hẹp: Comment-to-Message cho người bình luận có ý định mua — chỉ tài khoản đăng ký VN/ID/TH); sau tin khách gửi tối đa 10 tin/48 giờ, khách trả lời thì không giới hạn trong 48 giờ, quá 48 giờ chỉ còn 3 tin; tài khoản phải Advanced Access hoặc Verified Business, chủ trên 18 tuổi; tài khoản đăng ký ở EEA/Thụy Sĩ/Anh bị loại, Mỹ cần duyệt thêm; **tin của khách ở EEA/Thụy Sĩ/Anh không có nội dung qua API**; chỉ thấy 100 hội thoại / 90 ngày, 20 tin mỗi hội thoại.
- **Env:** `TIKTOK_DM_CREDENTIALS` (file token), `TIKTOK_DM_READONLY` (khoá gửi, **đọc fail-closed**: chỉ rỗng/false/0/no/off mới mở), `TIKTOK_DM_MAX_SENDS_PER_DAY` (mặc định 100), `TIKTOK_DM_MAX_SENDS_PER_10MIN` (mặc định 10), `TIKTOK_DM_APP_CREDENTIALS` (file có app_id/app_secret), `TIKTOK_DM_APP_ID` + `TIKTOK_DM_APP_SECRET`, `TIKTOK_DM_LOG`, `TIKTOK_DM_API_BASE` (chỉ nhận business-api.tiktok.com hoặc localhost khi chạy thử), `TIKTOK_DM_LINK_FILE` (script cấp quyền). Gửi luôn qua `dry_run` → `preview_id` → `confirm:true`; `.claude/settings.json` đặt hộp xin quyền cho mọi lệnh gửi.
- **KHÔNG làm:** điều khiển giao diện web tiktok.com bằng trình duyệt/script — điều khoản TikTok cấm tự động hoá, rủi ro khoá tài khoản hoặc cấm gửi DM. Công cụ này cố ý không có đường đó.

### Gmail cá nhân (đọc/nháp/gửi/trả lời/nhãn) — `scripts/send_email.py`
- **Auth:** OAuth2 installed-app, dùng chung OAuth client `config/gcal-oauth-client.json` (COMMIT). Scope `https://www.googleapis.com/auth/gmail.modify` — đọc/tìm thư, nháp, gửi, trả lời, nhãn; KHÔNG xoá vĩnh viễn. Token cũ chỉ `gmail.send` chạy lại `gmail_oauth.py` để lên quyền.
- **Token cá nhân, GITIGNORED:** `config/gmail-personal-credentials.json` — tạo bằng `python scripts/gmail_oauth.py` (mỗi người 1 lần, người gửi = tài khoản đã đăng nhập).
- **Hộp thư dùng chung (vd `artasyteam@gmail.com`):** `python scripts/gmail_oauth.py --account artasyteam` → token riêng `config/gmail-artasyteam-credentials.json` (gitignored), gửi bằng `send_email.py --account artasyteam`. Không đè token cá nhân. **Guard theo sản phẩm (28/10/2026):** hộp thư chung chỉ gửi được cho sản phẩm khai nó ở `gmail_account` trong `config/projects.json` (`artasyteam` → AA) và đòi `--product`/`PROJECT_CODE`; sai sản phẩm hoặc không nói rõ thì `send_email.py`/`send_campaign.py` dừng.
- **Hộp thư của MÁY chạy Autopilot (nhiều máy 14/11/2026 — bảng đủ ở mục "Autopilot — chìa và khoá riêng của MÁY chạy" bên dưới):** mỗi máy tự chọn hộp gửi — `install --yes --mailbox <nhãn>` ghi nhãn vào `.autopilot-runtime/machine.json` (gitignore); token `config/gmail-<nhãn>-credentials.json` (gitignored) do người trên máy đó tạo bằng `python scripts/gmail_oauth.py --account <nhãn>`. Không khai thì lùi về hộp của sản phẩm (`uac_autopilot_mailbox` / `asa_autopilot_mailbox` trong `config/projects.json`, hiện `marketing@eupgroup.net`, nhãn `marketing`). Nhãn `personal` không bao giờ là hộp bot. Dòng lệnh KHÔNG dùng được hộp bot, kể cả đọc (search/list/read/labels) — thư đã gửi của bot mang mã xác nhận riêng một người; kiểm token hộp bot bằng `python scripts/uac_autopilot/run.py --product <MÃ> preflight` (hoặc preflight của asa_autopilot). `scripts/gmail_oauth.py` đã in gợi ý này.
- **Điều kiện:** email nằm trong **Test users** của project GCP + **Gmail API đã bật** ở project của OAuth client (APIs & Services → Library). Service account `sa-workspace.json` KHÔNG gửi được thay người dùng: đo 08/10/2026 impersonate `marketing@eupgroup.net` với scope gmail.send → `unauthorized_client` (chưa cấp domain-wide delegation).
- **Hạn token OAuth — GIẢ ĐỊNH CHƯA KIỂM:** ghi chú cũ cho rằng app OAuth của project GCP đang ở chế độ **Testing** nên refresh token chỉ sống khoảng 7 ngày. Nguồn duy nhất là một lần lỗi 20/10/2026 trong ghi chú phiên; chưa ai đo chu kỳ, chưa kiểm trạng thái phát hành của app. Câu trích cũ "Token gửi mail hết hạn/bị thu hồi (400)" không có trong mã — câu thật của `send_email.py` là "Token Gmail hết hạn/bị thu hồi (<mã lỗi>)", gộp cả token hết hạn lẫn token bị THU HỒI, nên lần lỗi đó chưa chứng minh được chu kỳ 7 ngày. **Việc cần kiểm:** (1) GCP Console → APIs & Services → OAuth consent screen của project chứa `config/gcal-oauth-client.json`: "Publishing status" là Testing hay In production, user type Internal hay External; (2) nếu là Testing + External thì refresh token hết hạn sau 7 ngày (luật của Google cho app Testing) → hoặc chuyển app sang Internal / In production, hoặc ghi lịch đăng nhập lại hằng tuần cho từng máy chạy Autopilot (mỗi máy sẽ báo P1 hộp thư hỏng `MAILBOX_UNAVAILABLE` / `HOP_THU` và chỉ giảm mỗi tuần); (3) sửa đoạn này theo kết quả. Gặp lỗi token thì chạy lại `python scripts/gmail_oauth.py`: trình duyệt mở ra, chọn đúng tài khoản gửi rồi bấm Allow trong 5 phút (quá 5 phút script báo hết thời gian chờ), sau đó gửi lại. Tới khi kiểm xong, kế hoạch gửi kéo dài quá 7 ngày kể từ lúc nối token (vd chiến dịch chia nhiều đợt) nên coi như token có thể hết hạn giữa chừng: kiểm token trước mỗi đợt (hộp bot Autopilot: `preflight` của engine), lỗi thì chạy lại `gmail_oauth.py`.

### Hộp thư công ty trên máy chủ thư riêng (IMAP/SMTP) — `scripts/mail_imap.py`
- **Khi nào dùng:** hộp thư của người đó nằm trên máy chủ thư riêng của công ty (webmail Roundcube, không phải Gmail). `send_email.py` + connector Google của claude.ai chỉ thấy Gmail → đăng nhập Google được mà KHÔNG thấy thư công ty. Dùng công cụ này.
- **Auth:** email + mật khẩu hộp thư (đăng nhập thường, không OAuth). Máy chủ tự tìm từ đuôi email (autoconfig công khai của máy chủ thư → `mail.<đuôi>` → tên trong chứng chỉ TLS), cổng IMAP 993 (SSL) · SMTP 587 (STARTTLS) hoặc 465 (SSL).
- **Chìa cá nhân, GITIGNORED:** `config/mail-imap-credentials.json` — tạo bằng `python scripts/mail_imap.py login` (mỗi người 1 lần, mật khẩu gõ không hiện chữ; script thử đăng nhập IMAP + SMTP rồi mới lưu). Người gửi = tài khoản đã nối; `--from-name` chỉ đổi tên hiển thị, không giả địa chỉ khác.
- **Cổng chống tự duyệt Autopilot:** thư dựng bằng `send_email.build_message` nên bị chặn dòng lệnh DUYET/TUCHOI/VETO/HOAN/DUNG/TIEPTUC/KICHHOAT, tag luồng `[UAC-…]`/`[ASA-…]`, trả lời vào luồng thư của bot; `reply` đọc CẢ luồng từ máy chủ rồi mới gửi. Không có cờ tắt.
- **Giới hạn đã biết:** máy chủ không có tính năng gom luồng sẵn → `read --thread` tự ghép theo header (thư không ghi `References` có thể rớt khỏi luồng); cổng 25/143/110 không mở từ ngoài mạng công ty; mỗi thư tối đa 50 MB. Chưa có hộp thư dùng chung (`--account`) — thêm khi cần, kèm guard theo sản phẩm như Gmail.
- **Chưa kiểm trên hộp thư thật** (cần mật khẩu của người dùng): đã kiểm offline (`--selftest`), kết nối + tự tìm máy chủ thật; đăng nhập/đọc/gửi thật chạy sau `login`.
- **Hộp thư BOT của UAC / ASA Autopilot trên mail nội bộ (16/11/2026):** chìa RIÊNG của máy chạy, theo nhãn hộp — `config/mail-imap-<nhãn>-credentials.json` (GITIGNORED; email + mật khẩu hộp thư BOT, không dùng hộp của người duyệt), tạo bằng `python scripts/autopilot_core/imapbox.py login --account <nhãn>`. Có file này → engine dùng mail nội bộ thay Gmail cho nhãn đó (`docs/uac-autopilot.md` §2.16). Bắt buộc `imapbox.py probe` ra "CÓ" (máy chủ ghi Authentication-Results) trước khi nối.

### Autopilot — chìa và khoá riêng của MÁY chạy (nhiều máy, 14/11/2026)

Máy nào cũng cài được UAC / ASA Autopilot (`docs/uac-autopilot.md` §2.17, `docs/asa-autopilot.md` §7d); quyền chạy + ghi một sản phẩm = máy đang giữ khoá trên nhánh `autopilot-claims`. Những thứ dưới đây là của TỪNG máy, không lên git, không chép chìa đăng nhập giữa máy:

| Thứ | Ở đâu trên máy | Máy có được bằng cách nào | Thiếu thì sao |
|---|---|---|---|
| Hộp thư gửi + đọc lệnh của máy | `config/gmail-<nhãn>-credentials.json`; nhãn ghi trong `machine.json` (thư mục `.autopilot-runtime/`) | `python scripts/gmail_oauth.py --account <nhãn>` rồi `run.py --product <MÃ> install --yes --mailbox <nhãn>`; hộp phải nằm trong Test users của project GCP; hạn token chưa kiểm (mục Gmail ở trên) | Lùi về hộp của sản phẩm (`uac_autopilot_mailbox` / `asa_autopilot_mailbox` trong `config/projects.json`); hộp hỏng → cảnh báo P1, lượt chỉ giảm / phanh |
| Chìa ghi Google Ads | `config/google-ads-credentials.json` (lớp local, xem dòng Google Ads ở bảng "Bốn tích hợp KHÔNG đi qua MCP") | `python scripts/google_ads_oauth.py` — đăng nhập bằng tài khoản được sửa camp; script tự ghi `bot_identity` (email đã đăng nhập) | `NO_WRITE_KEY` / `NO_BOT_IDENTITY` → máy chỉ báo cáo, mã thoát 0, không lỗi |
| Chìa ghi Apple Ads | `.secrets/asa-autopilot/asa-write-credentials-<orgId>.json` → `.secrets/asa-autopilot/asa-write-credentials.json` (bỏ qua nếu khai org khác) → `config/asa-write-*-credentials.json` khai đúng `orgId` | Admin Apple Ads tạo user API riêng cho bot (vai trò "API Account Read & Write") trên org của sản phẩm, gửi file chìa cho người vận hành máy | `NO_WRITE_KEY`; nhiều file `config/` khớp → không chọn (mơ hồ); vai trò Read Only → `READ_ONLY_KEY`; chìa không thấy org → `KEY_ORG_UNSEEN` — đều chỉ báo cáo, báo cáo ngày vẫn gửi |
| Khoá HMAC của máy (sổ, duyệt, giấy phép, bộ đếm tài khoản) | `.secrets/uac-autopilot/` và `.secrets/asa-autopilot/` → `{ledger,approval,permit,account}-hmac.key` | Tự sinh ở lần `install --yes` đầu (không ghi đè khoá có sẵn, không bao giờ in nội dung) | `NO_HMAC` → chỉ báo cáo; sổ của máy trước sang máy mới qua bản sao + dòng `IMPORT` (ký lại bằng khoá máy mới), không chép khoá |
| Danh bạ người duyệt của máy (bậc, sản phẩm, email) — TUỲ CHỌN từ 15/11/2026 | `.secrets/uac-autopilot/approvers.json`, `.secrets/asa-autopilot/approvers.json` | KHÔNG tự sinh: người vận hành máy đang chạy gửi một bản qua kênh riêng (không commit) | Máy dùng danh bạ chung `config/autopilot_people.json` + bậc trong control (người duyệt toàn cục = bậc cao nhất) — vẫn nhận lệnh duyệt / `KICHHOAT` qua thư. Có danh bạ thì email của nó GỘP với file chung. Khác quyền giữa hai máy (kể cả có ↔ không có) → mã khoá người duyệt lệch → máy tự xin `KICHHOAT` |
| Email dùng chung (người nhận thư + xác minh người gửi lệnh) | `config/autopilot_people.json` (COMMIT, chỉ email) | Người có quyền điền `{"directory": {"<handle>": "<email>" hoặc ["<email>", …]}}`; email ở đây quyết ai trả lời thư được tính là người duyệt (địa chỉ ghi ở đây được nhận lệnh dù ngoài domain công ty) → sửa phải review như sửa quyền | Người `always_cc` thiếu email (ở cả file này lẫn danh bạ máy) → thư vẫn gửi, preflight + báo cáo ghi P1 |

Xem máy nào đang giữ sản phẩm nào: `python scripts/autopilot_core/claims.py status`. Cấu hình máy này: `python scripts/autopilot_core/machine.py show`. Phiên Claude không đọc `.secrets/**` (deny) — kiểm chìa bằng `run.py --product <MÃ> preflight` của engine.

### Bot chat nội bộ (`config/chat-bot-credentials.json`, GITIGNORED) — `scripts/chat_bot/run.py`
- **Loại:** token bot (`Authorization: Bot <token>`) của bot tạo trên trang Cài đặt → Trợ lý AI và bot; token chỉ hiện MỘT lần, mất thì vào trang bot bấm Đổi token (token cũ hỏng ngay). Chủ bot: AnhDH (13/11/2026).
- **Phạm vi:** đọc/gửi ở các chat mà bot là thành viên (thêm bot vào nhóm: chủ bot phải là admin nhóm). Không đọc được tin cũ. Hướng dẫn tạo bot: tài liệu trong `docs/` về bot chat.
- **Lộ token:** Đổi token ngay rồi sửa file; tin gửi bằng bot hiện dưới tên bot, ai trong nhóm cũng đọc được — không để bot trả số nhạy cảm ở nhóm không đáng tin.

### `config/sa-bigquery.json` — BigQuery / Play raw
- **Project GCP:** `mazii-mkt`
- **SA email:** `mazii-claude-playstore@mazii-mkt.iam.gserviceaccount.com`
- **Chưa có MCP** — dùng qua Python hoặc `bq` CLI
- **Script:** `$env:GOOGLE_APPLICATION_CREDENTIALS = "config/sa-bigquery.json"`
- **GA4 BigQuery export (property 151427231):** query jobs billed to `mazii-mkt`, data in `handy-platform-656.analytics_151427231`; use `scripts/ga4_bq_query.py` with `config/sa-bigquery.json`, `--dry-run`, and `--max-gb` cost guards.

### `config/sa-bigquery-AA.json` — BigQuery / GA4 của Artasy (AA)
- **Project GCP:** `artasy-68fd4` (tên hiển thị "Artasy") — **dự án RIÊNG, không dùng chung với `mazii-mkt`**
- **SA email:** `claude-play-bot@artasy-68fd4.iam.gserviceaccount.com`
- **Nhận ngày:** 10/09/2026. **Đã kiểm cùng ngày:** lấy được token, đọc được 2 bộ dữ liệu (`analytics_479360879` = bản xuất GA4 của property 479360879, và `data_analyst` = 8 bảng do đội sản phẩm tự dựng: churn, ltv, retention_test, basic_user, adhoc_users, active_user_test, data_raw_test, user_email), tạo được job truy vấn (thử bằng dry-run).
- **Độ phủ:** `events_*` có 111 bảng ngày phủ **14/05/2026 → 09/09/2026** + 9 bảng intraday. **KHÔNG có lịch sử trước 14/05/2026** dù app mở từ 04/2025 — mọi phân tích hành vi của Artasy bị chặn ở mốc đó.
- **Chưa có MCP** — dùng qua `scripts/ga4_bq_query.py` (tự chọn đúng chìa theo `--product AA`) hoặc `scripts/bq_extract.py` qua `config/bq_query_registry.json`.
- **Tính tiền theo byte quét, hoá đơn ghi vào `artasy-68fd4`** (KHÔNG ghi vào `mazii-mkt`). Đo thử: 8 ngày × mọi event = 34,2 MB ≈ 0,0002 USD. Vẫn phải qua `--dry-run` + `--max-gb` như mọi truy vấn khác.
- **Firebase Cloud Messaging (push notification) — đã cấp quyền 05/10/2026.** Cùng khoá `sa-bigquery-AA.json`, cùng project `artasy-68fd4` (project GA4 và project Firebase là MỘT, vì GA4 cho app chạy trên nền Firebase). Đã kiểm: gọi `messages:send` (`validate_only`) qua `scripts/fcm_send.py --product AA` → HTTP 200. Dùng `--topic <tên>` để gửi theo nhóm đã subscribe hoặc `--token <device token>` để gửi 1 máy; luôn thử `--validate-only` trước khi gửi thật.

### `config/sa-bigquery-migii.json` — BigQuery / GA4 của họ Migii (MH, MTK)
- **Project GCP chứa SA:** `mytest-1cbde` (project của Migii JLPT) — **SA email:** `ga4-reader@mytest-1cbde.iam.gserviceaccount.com`. Nhận ngày 29/10/2026 từ người giữ BQ.
- **Đã kiểm 29/10/2026:** SA thấy 3 project — `migii-hsk`, `migiitopik`, `mytest-1cbde`; đọc được GA4 export + `data_analyst` của từng project.
- **Khai theo sản phẩm** (`ga4_sa_key` trong `config/projects.json`): **MH** = `migii-hsk.analytics_283900292` (app `com.eup.migiihsk`, 30/08 → 28/10/2026); **MTK** = `migiitopik.analytics_309406280` (Android `com.korean.migiitopik`, iOS `eup.mobi.migiitopik`, 30/08 → 28/10/2026). Hoá đơn ghi vào chính project của từng app.
- **KHÔNG dùng cho MJ qua mã này:** dataset `mytest-1cbde.analytics_217236032` là của app `com.eup.mytest` (Migii JLPT), chưa khai cho MJ.
- **Đo thử:** 1 ngày sự kiện, quét 35 MB ≈ 0,0002 USD. Vẫn qua `--dry-run` + `--max-gb`.

### `config/admin-db-<MÃ>-credentials.json` — DB admin nội bộ của sản phẩm (MySQL)
- **Nội dung:** host/port/user/password của hệ admin sản phẩm (kho tranh, hành vi user, mua). **Gitignored** (có mật khẩu admin đầy quyền) — KHÁC service-account key store nên KHÔNG commit tới khi team cấp user MySQL read-only riêng hoặc chốt policy.
- **Cách dùng:** `scripts/admin_db_query.py --product <MÃ>` (chỉ SELECT/SHOW/DESCRIBE). Cần allow rule `Bash(python scripts/admin_db_query.py:*)` trong `.claude/settings.local.json` vì creds có mật khẩu → cổng an toàn chặn tới khi allow.
- **Đã có:** AA = `config/admin-db-AA-credentials.json` (hệ admin Artasy). DB `artasy` có `user_picture_action`, `picture`, `category`, `purchase`... — xem báo cáo `products/AA/Reports/Research/`.

### `config/admin-web-<MÃ>-credentials.json` — web admin của sản phẩm (đăng nhập form, chỉ đọc)
- **Nội dung:** `base_url` + `email` + `password` đăng nhập web admin (Laravel) của sản phẩm. **Gitignored** — tài khoản admin ĐẦY QUYỀN (tạo đơn cấp tay, thu hồi premium); script chỉ GET. Nên xin bên dev một tài khoản CHỈ ĐỌC rồi đổi vào file này.
- **Cách dùng:** `scripts/admin_purchases_pull.py --product <MÃ>` — danh sách đơn mua gần realtime (trang không có API JSON nên script bóc HTML, 15 dòng/trang). Lệnh + bẫy đầy đủ: `python scripts/data_access.py --product <MÃ> --source admin_web`.
- **Đã có:** AA = `config/admin-web-AA-credentials.json` (web admin Artasy, nối 28/10/2026). Mục đích: lấy đơn mua realtime để ghép với giá trên store và ước doanh thu realtime — bảng đơn mua KHÔNG có cột giá.

### `config/AuthKey_R0PE1MN5CTT6.p8` — Apple App Store Connect, nhà apple-1 (🔴 ĐÃ HỎNG từ ~27/10/2026 — KHÔNG DÙNG)
- **Trạng thái:** Apple trả 401 NOT_AUTHORIZED trên MCP lẫn script (nghi bị thu hồi); nhà apple-1 đã chuyển sang chìa team `GU2LH86M24` (mục bên dưới). File giữ để đối chiếu, thẻ truy cập xếp vào nhóm chìa "đừng chọn". Các dòng sau là lịch sử khi chìa còn sống.
- **Chẩn đoán 401 ASC — làm theo thứ tự, ĐỪNG kết luận theo loại chìa:** `python scripts/asc_accounts_probe.py` soi sống từng nhà. Nhà khác cùng loại chìa vẫn OK ⇒ lỗi nằm ở chìa của nhà đó (bị thu hồi/hết quyền), không phải cách ký hay đồng hồ máy ⇒ xin Admin của nhà Apple đó tạo chìa mới (Users and Access → Integrations), bỏ file `.p8` vào `config/`, sửa `config/asc-accounts.json` + khai dòng vào sổ khoá `.gitignore`, rồi chạy lại probe.
- **Key ID:** `R0PE1MN5CTT6` | **Loại:** Individual Key (Users and Access → Integrations → Individual Keys)
- **Quyền:** Admin / All Apps → đọc được sales, reviews, **analytics** (`analyticsReportRequests` trả 201 — đã test).
- **MCP:** `app-store-connect` trong `.mcp.json` — bắt buộc env `ASC_KEY_TYPE=individual`.
- **Lưu ý ký token (quan trọng):** Individual key ký JWT bằng `sub:"user"`, **KHÔNG dùng Issuer ID** (khác Team key dùng `iss`). "Developer ID" Apple hiển thị trên UI (`69a6de84-...`) chỉ tham khảo, KHÔNG đưa vào token. Ký sai kiểu → lỗi 401 NOT_AUTHORIZED. Key này KHÔNG expire (có thể revoke).

### `config/ApiKey_LTULVM22S0FQ.p8` — App Store Connect, nhà Apple thứ hai (ĐANG DÙNG từ 29/10/2026)
- **Key ID:** `LTULVM22S0FQ` | **Loại:** Individual Key | **Tên account trong MCP:** `apple-2`
- **Thay chìa cũ `S1QEQO8JZOJ2` ngày 29/10/2026:** chìa cũ trả 401 NOT_AUTHORIZED trên MCP và `asc_pull.py` (nhà Apple-3, Apple-5 cùng loại chìa vẫn chạy ⇒ lỗi ở chìa, không ở cách ký). Chìa mới đọc được danh sách 22 app gồm MH, MTK, MJ. File `ApiKey_S1QEQO8JZOJ2.p8` giữ lại, không dùng. Các mục bên dưới là lịch sử đo trên chìa cũ — chìa mới cần đo lại quyền tạo yêu cầu báo cáo.
- **Phủ 21 app** — nhà chi tiền quảng cáo Apple nhiều nhất danh mục. Sản phẩm nào thuộc nhà này: trường `asc_account` trong `config/projects.json`.
- **Đã kiểm 22/08/2026:** danh sách app ✅ · review ✅ · analytics ✅ (kéo được số lượt tải thật theo ngày/nước).
- **Kiểm lại 03/09/2026 (lượt 2) — ĐỦ QUYỀN, đã gỡ.** Vai trò của chìa đã được nâng lên **Admin**; `POST /analyticsReportRequests` cho Panji trả **201 Created**. Phép thử phân biệt vẫn giữ để dùng lại: POST lên app ĐÃ CÓ yêu cầu ONGOING sẵn — đủ quyền thì Apple trả **409 STATE_ERROR**, thiếu quyền thì **403 FORBIDDEN**; đừng đọc 403 thành "app này có vấn đề", nó là vấn đề của CHÌA và đúng cho mọi app của nhà đó.
- **Lịch sử của sự cố** (giữ lại vì nó giải thích các khoảng trống dữ liệu): trong khoảng 22/08–03/09/2026 chìa này ĐỌC được nhưng KHÔNG TẠO được yêu cầu báo cáo, vì khoá cá nhân thừa hưởng vai trò người sinh ra nó và người đó chưa có Admin. Hệ quả đo được lúc 03/09: **MH và MTK — hai sản phẩm ĐANG HOẠT ĐỘNG — không có yêu cầu báo cáo nào**, tức phễu cửa hàng iOS của chúng chưa từng tồn tại; PA cũng vậy. Đã tạo bù cả ba (ONGOING + ảnh-chụp lịch sử) ngay sau khi quyền lên. Ngày trước thời điểm tạo ONGOING thì **mất vĩnh viễn** — chỉ ảnh-chụp mới lấy lại được, và chỉ lùi tới 01/01/2024.
- **Lệnh dùng lại:** `python scripts/asc_report_request_ensure.py --products active --with-snapshot --dry-run` để soi app nào còn thiếu, bỏ `--dry-run` để tạo. Chạy lại mỗi khi thêm sản phẩm mới vào nhà này.
- Ký JWT giống key individual: `sub:"user"`, KHÔNG dùng Issuer ID.
- **Lưu ý:** key mới tạo cần vài phút Apple mới kích hoạt — 401 ngay sau khi cấp là bình thường, thử lại sau.

### `config/AuthKey_7H94S3S8Q2.p8` — App Store Connect, nhà Apple thứ tư (ĐANG DÙNG)

- **Nhà:** ARTASY COMPANY LIMITED. Nối ngày 18/09/2026. Chỉ có **1 app**: `com.eup.artasy` (Artasy, mã AA).
- **Khác ba nhà kia:** đây là khoá cấp **Team**, nên JWT phải mang `iss` = Issuer ID `6c99777f-53ca-4a4f-a16e-0e31e5dca561`. Ba khoá còn lại là khoá **individual**, ký bằng `sub: "user"` và không cần Issuer ID — ký nhầm dạng thì Apple trả 401 NOT_AUTHORIZED.
- **Khai ở:** `config/asc-accounts.json`, tên account `apple-4`; `config/projects.json` khoá AA có `asc_account: "apple-4"`.
- **Mở được gì:** ô 100 ký tự từ khoá (9 bản dịch), tên và phụ đề (21 bản dịch), lịch sử phiên bản. Trước ngày này mọi số phía iOS của AA đều thiếu vì app nằm ngoài ba chìa cũ.
- **Lưu ý:** MCP `app-store-connect` nạp danh sách account lúc khởi động, nên sau khi thêm nhà mới phải **khởi động lại Claude Code** thì tham số `account: "apple-4"` mới dùng được.

### `config/ApiKey_IJ30XLMY7XL3.p8` — App Store Connect, nhà Apple thứ năm (ĐANG DÙNG)

- **Nhà:** 4ENGLISH TECHNOLOGY COMPANY LIMITED. Nối ngày 28/10/2026. **Key ID:** `IJ30XLMY7XL3` | **Loại:** Individual Key, **có quyền Admin** | **Tên account trong MCP:** `apple-5`.
- **Thay khoá 28/10/2026:** khoá đầu `RTW0QU6PNPPX` (thiếu Admin) đã bị revoke trên App Store Connect (đo: Apple trả 401) và file đã xoá khỏi repo; không dùng lại.
- **Phủ 6 app:** 4English `1287426517` (4E), 4You `6757380843` (4U), 4Buddy `6786938841`, 4Speak `6758041859` + bản dev `6781537455`, app support `6753971412`. Chỉ 4E và 4U có mã trong `config/projects.json`; 4Buddy và 4Speak chưa khai nên không có thư mục sản phẩm.
- **Đã kiểm 28/10/2026 (lệnh đọc, trên app 4English; 4You: review, phiên bản, gói đăng ký, IAP):** danh sách app ✅ · review ✅ · phiên bản ✅ · gói đăng ký ✅ · IAP ✅ · analytics (đọc yêu cầu ONGOING) ✅ · CPP ✅.
- **ĐỦ QUYỀN TẠO yêu cầu analytics (đo 28/10/2026 với khoá `IJ30XLMY7XL3`):** `POST /analyticsReportRequests` lên app 4English (đã có ONGOING sẵn) trả **409 STATE_ERROR** — đúng dấu hiệu Admin (thiếu quyền thì 403; khoá đầu `RTW0QU6PNPPX` từng trả 403). Hiện chỉ **4English** có yêu cầu ONGOING (dữ liệu 21/01 → 26/10/2026, `asc_pull.py --dry-run` đọc ổn); **4You, 4Buddy, 4Speak, 4Speak Dev, app support đều 0 yêu cầu** (đo bằng khoá đầu 28/10/2026) ⇒ phễu cửa hàng iOS của 4U chưa có dữ liệu cho tới khi tạo yêu cầu: `python scripts/asc_report_request_ensure.py --products 4U --with-snapshot --dry-run`, bỏ `--dry-run` để tạo. Ngày trước lúc tạo ONGOING thì mất vĩnh viễn — càng trễ càng mất nhiều.
- **Chưa kiểm:** báo cáo Sales/Subscription (thiếu `vendorNumber` của nhà này trong `config/asc-accounts.json`).
- Ký JWT giống key individual: `sub:"user"`, KHÔNG dùng Issuer ID.
- **Khai ở:** `config/asc-accounts.json` tên `apple-5`; `config/projects.json` khoá 4E và 4U có `asc_account: "apple-5"`. MCP `app-store-connect` nạp danh sách account lúc khởi động nên phải khởi động lại Claude Code thì `account: "apple-5"` mới dùng được.

### `config/ApiKey_LGB13PHE2EKJ.p8` — App Store Connect, nhà Apple thứ ba (ĐANG DÙNG)
- **Key ID:** `LGB13PHE2EKJ` | **Loại:** Individual Key | **Tên account trong MCP:** `apple-3`
- **Phủ 16 app** nhóm sản phẩm mới.
- **Đã kiểm 22/08/2026:** danh sách app ✅ · review ✅ · analytics — đọc ✅.
- **Kiểm lại 03/09/2026 — VẪN THIẾU QUYỀN TẠO:** `POST /analyticsReportRequests` trả **403 FORBIDDEN**. `apple-2` đã được nâng lên Admin trong cùng ngày, **nhà thứ ba thì chưa** — đừng suy từ chìa này sang chìa kia. Câu cũ *"chưa app nào có yêu cầu báo cáo → cần tạo một lần mới có số"* đọc như thể chỉ thiếu một lượt chạy; sự thật là **chìa này không tạo được**.
- **Chưa chặn ai lúc này** (nhà thứ ba chỉ có `EZ`, đang tắt), nhưng sẽ chặn ngay sản phẩm đầu tiên được bật ở nhà này. Gỡ giống `apple-2`: nâng vai trò người sinh chìa lên **Admin**, hoặc lấy chìa do một Admin sinh.

### `config/AuthKey_GU2LH86M24.p8` — App Store Connect, nhà apple-1 (ĐANG DÙNG từ 27/10/2026)
- **Key ID:** `GU2LH86M24` | **Issuer ID:** `69a6de84-5077-47e3-e053-5b8c7c11a4d1` | **Loại:** Team Key
- **Đang là chìa của nhà `apple-1` (21 app, có MA `933081417`)** trong `config/asc-accounts.json` và trong `.mcp.json` (mặc định MCP). Đã đo 29/10/2026 bằng `asc_accounts_probe.py`: đọc được 21 app; 27/10 đọc được báo cáo analytics của MA. **Chưa đo quyền TẠO yêu cầu báo cáo** (phép thử: POST ONGOING lên app đã có ONGOING — 409 là đủ quyền, 403 là thiếu).
- Trước 27/10/2026 chìa này là dự phòng (rollback). **Đừng chép lại câu "team key không có quyền analytics" — đã bị đo ngược.** Các lỗi 401/403 từng gặp với `GU2LH86M24` chưa bao giờ được tách khỏi lỗi ký JWT đã fix ở commit `68566d74` (chính thân commit đó ghi: "thực ra là lỗi xác thực, không phải phân quyền"). Analytics không bị chặn theo *loại* khoá: 401 là ký sai kiểu, 403 lúc TẠO yêu cầu báo cáo là vai trò khoá không phải Admin — xem `knowledge-base/methodology/platform-data-apis.md`.
- Cấu hình MCP tương ứng đã ghi sẵn trong `.mcp.json`: `ASC_KEY_ID=GU2LH86M24`, `ASC_KEY_TYPE=team`, `ASC_ISSUER_ID=69a6de84-5077-47e3-e053-5b8c7c11a4d1`, `ASC_P8_PATH=config/AuthKey_GU2LH86M24.p8`. MCP nạp chìa lúc khởi động — đổi chìa xong phải khởi động lại Claude Code.
- **Lưu ý:** Apple key KHÔNG expire (khác Google OAuth)

---

## Trạng thái MCP

| Service | MCP | Credential |
|---------|-----|------------|
| Play Console (Android) | ✅ `play-console` | `svc-handy-platform.json` |
| App Store Connect (iOS) | ✅ `app-store-connect` | chìa theo nhà Apple trong `config/asc-accounts.json` (mặc định MCP = `AuthKey_GU2LH86M24.p8`, team key); soi sống: `scripts/asc_accounts_probe.py` |
| Google Sheets / Docs / Drive | ✅ `google-workspace` | `sa-workspace.json` |
| Google Calendar cá nhân | ✅ `gcal-personal` | `gcal-personal-credentials.json` (local OAuth, gitignored) |
| Microsoft Teams cá nhân | ✅ `teams` | `teams-personal-credentials.json` (local OAuth, gitignored) |
| Hộp thư TikTok (DM) | 🟡 `tiktok-dm` — code xong, chờ TikTok duyệt quyền Business Messaging + chủ tài khoản cấp quyền | `tiktok-dm-personal-credentials.json` (local OAuth, gitignored) + `tiktok-dm-app.json` (dùng chung) |
| Meta Ads (Facebook/IG) | ✅ `meta-ads` (default read-only; đổi placement ad set qua `scripts/meta_ads_update.py`) | `meta-credentials.json` |
| Instagram DM (đọc/trả lời) | ❌ Chưa có MCP — `scripts/ig_dm.py --product <MÃ>` (mặc định chỉ đọc; gửi cần `--send --approve`; IG của sản phẩm khai ở `instagram_id` trong `projects.json`) | `meta-credentials.json` (token System User) |
| TikTok Ads | ✅ `tiktok-ads` (token có quyền ghi; `.mcp.json` đặt `TIKTOK_READONLY=false` từ 30/09/2026 nên lệnh ghi đang MỞ, mỗi lệnh vẫn đòi `confirm:true`) — **đã kích hoạt** | `tiktok-credentials.json` |
| BigQuery / Play raw data | ❌ Chưa có MCP | `sa-bigquery.json` |
| GPT / OpenAI bridge | ✅ `gpt-bridge` (mode `cli`) | `.codex/auth.json` — dùng Codex CLI, không cần API key riêng |
| Sinh ảnh qua Codex | ✅ `codex-imagegen` | dùng chung phiên Codex CLI (`.codex/auth.json`) |
| Task / worklog / tài liệu sản phẩm nội bộ | ✅ `report-dailies` | không có file trong `config/`, **nhưng bắt buộc biến môi trường `REPORT_DAILIES_TOKEN` trên từng máy** — thiếu là lỗi xác thực |
| Meta Developer Platform (cấu hình app, App Review, webhook) | 🟡 `meta-devtools` — đã khai trong `.mcp.json`, mỗi người tự đăng nhập OAuth một lần qua `/mcp`; server Meta đang mở dần nên có tài khoản chưa được vào | không có file trong `config/` — token OAuth gắn tài khoản Meta của người đăng nhập, không lưu trong repo |

### Bốn tích hợp KHÔNG đi qua MCP (script Python/Node đọc thẳng)

| Nguồn | Credential | Script | Ghi chú |
|---|---|---|---|
| Apple Search Ads | `asa-api-credentials.json` + `asa-api-private-key.pem` | `scripts/asa_pull.py` | Quyền Read Only — phân tích được, không đổi bid được |
| Apple Search Ads — chìa GHI cá nhân (gitignored) | `asa-write-<handle>-credentials.json` + `asa-write-<handle>-private-key.pem` (chỉ trên máy chủ chìa) | `asa_pull.AppleAdsClient` với `--config` trỏ file này; ASA Autopilot trên MÁY GIỮ KHOÁ (ASA, MÃ) tìm chìa ghi theo thứ tự `.secrets/asa-autopilot/asa-write-credentials-<org>.json` → `.secrets/asa-autopilot/asa-write-credentials.json` → `config/asa-write-*-credentials.json` có `orgId` = `asa_org_id` của sản phẩm (nhiều file khớp → không chọn; vai trò Read Only → chỉ báo cáo; userId của chìa qua `GET /me` cache ở `.autopilot-runtime/asa/`) | Quyền **API Campaign Manager** — đổi được camp/kw/negative/bid, tiêu tiền thật; chỉ dùng khi chủ chìa yêu cầu đổi cấu hình, kéo số liệu vẫn dùng chìa read-only. Có ngày 06/11/2026: `asa-write-chintq-*` (org 173550) và `asa-write-chintq-eupglobal-*` (org **8496940 'eUp global'**). **Org 8496940 là tài khoản DỰ PHÒNG** (ChiNTQ chốt 06/11/2026): chỉ dùng khi org chính 173550 gặp sự cố; **cấm tạo/bật/sửa camp ở org này khi ChiNTQ chưa duyệt rõ trong lượt đó**, đọc số liệu thì được. |
| Apple Search Ads — tài khoản riêng của sản phẩm 4E | `asa-api-credentials-4E.json` + `asa-api-private-key-4E.pem` | `scripts/asa_pull.py --product 4E` | Org **19340890** (tên '4English'), tiền tệ USD, quyền Read Only. KHÁC org 173550 ở dòng trên — mỗi tài khoản Apple Ads là một cặp khoá riêng, dùng chéo thì token vẫn ký được nhưng API trả RỖNG, và rỗng trông y hệt 'không chi đồng nào'. Sản phẩm trỏ tới chìa của mình bằng `asa_credentials` trong `config/projects.json`; không khai = dùng chìa chung. Org này chứa hai app nên lượt kéo phải lọc theo `adamId`/mã sản phẩm trong tên chiến dịch. |
| Apple Search Ads — tài khoản 'eUp global' (đọc) | `asa-api-credentials-eUpGlobal.json` + `asa-api-private-key-eUpGlobal.pem` | `scripts/asa_pull.py --config config/asa-api-credentials-eUpGlobal.json` | Org **8496940**, tiền tệ USD, quyền **API Read Only** (đo 12/11/2026 qua `GET /acls`), tạo 12/11/2026 bởi LuongTD. Đây là chìa ĐỌC dùng chung (commit), khác chìa GHI `asa-write-chintq-eupglobal-*` của ChiNTQ ở dòng trên. Đo 12/11/2026: 39 chiến dịch (6 ENABLED + 33 PAUSED) của adamId 1576311051 (HJ), 1463267540 (MJ), 1107177166 (TJ), 6445801713 (MTK), 6444041413 (MH), 933081417 (MA) — nên org này KHÔNG chỉ là dự phòng. Nối 12/11/2026: HJ và TJ chạy ở CẢ HAI org (30 ngày 13/10–11/11: HJ 352,41 USD ở org 173550 + 669,34 USD ở org này; TJ 2.963,99 + 937,77) nên khai file này ở `asa_extra_credentials` của HJ/TJ trong `config/projects.json` — `scripts/asa_pull.py` (--campaign-daily, --adgroup-daily, --period) kéo cả hai org bằng chìa của từng org rồi gộp vào CÙNG một file, độ phủ đối chiếu trên tổng. Các script khác (asa_portfolio_pull, asa_category_sov, asa_settings_snapshot, asa_change_history_pull, asa_update, ASA Autopilot) CỐ Ý chỉ đọc org chính: đầu ra của ba script đầu là ĐẦU VÀO của ASA Autopilot (facts/account_state đọc `asa_pf_*` + snapshot cài đặt để dựng trạng thái tài khoản org chính) — trộn camp/từ khoá/bid của org 8496940 vào đó là đưa dữ liệu tài khoản khác vào quyết định của máy; `asa_update` + Autopilot là đường GHI, org 8496940 cấm ghi khi ChiNTQ chưa duyệt. Muốn thị phần/từ khoá RIÊNG org 8496940: `python scripts/asa_portfolio_pull.py --apps HJ,TJ --org-id 8496940 --config config/asa-api-credentials-eUpGlobal.json --label eUpGlobal --start .. --end .. --out-dir <thư mục riêng, KHÔNG phải Raw Data/UA/Paid Ads/ASA Portfolio>` (không cần sửa code, đã chạy thử 12/11/2026 ra 22 camp của HJ+TJ ở org này). BẮT BUỘC --out-dir riêng: Autopilot nhặt file `asa_pf_*` theo MÃ trong tên, nên file org 8496940 mang mã HJ/TJ mà nằm trong thư mục danh mục chính thì có thể bị nhặt nhầm. MJ/MTK/MH cũng khai file này (cả lịch sử 01/2025–11/2026 chỉ chi 159,31 / 35,42 / 10,37 USD ở org này, đa số là camp thử 23/06–07/07/2026, hiện tạm dừng). MA có 2 camp tạm dừng ở org này nhưng 0 chi tiêu cả lịch sử → CHƯA khai (MA đang chạy ASA Autopilot, không đụng khi chưa có chi tiêu); thấy MA chạy thật ở org này thì thêm `asa_extra_credentials`. Tự kiểm: `python scripts/asa_multi_org_selftest.py`. Lượt kéo luôn lọc theo `adamId`/mã sản phẩm trong tên chiến dịch. |
| Power BI (Business Metrics) | Phiên `.secrets/pbi_session_state.json` (phiên đăng nhập của người dùng máy này, gitignore, mỗi máy một phiên) · `powerbi-credentials.json` chỉ là khung mẫu `DAN_*` | `scripts/powerbi_pull.py` | **Chìa thật là phiên đăng nhập, không phải file trong `config/`**: `powerbi-credentials.json` KHÔNG chứa mật khẩu thật (khung mẫu chưa điền — đừng đi tìm mật khẩu ở đó; chỉ khi điền giá trị thật thì `powerbi_pull.py` mới tự đăng nhập). Hết phiên → người dùng chạy `python scripts/powerbi_pull.py --login` một lần (cần đăng nhập tay). **`401 PowerBINotLicensedException` = tài khoản đang đăng nhập mất license Power BI, không phải lỗi script** — đã gặp 02/10/2026 (ghi chú phiên, chưa kiểm lại: mọi lệnh lấy số `explore/*` của tài khoản Leader MKT báo lỗi này, mở report trên trình duyệt cũng hiện hộp thoại đòi nâng cấp giấy phép; đổi sang tài khoản còn license thì đọc lại đúng số). Gặp lỗi này: đừng sửa script, báo Leader MKT cấp tài khoản còn license rồi `--login` lại. |
| Google Ads | `google_ads_oauth_client.json` (commit) + `google-ads-credentials.json` (local) | `scripts/google_ads_{oauth,pull}.py` qua `scripts/google_ads_creds.py` | **Chìa chia HAI lớp (12/11/2026).** Lớp commit `config/google_ads_oauth_client.json` = danh tính app OAuth (`client_id`/`client_secret`) dùng chung — một mình nó không đọc/ghi được tài khoản quảng cáo nào. Lớp local `google-ads-credentials.json` (gitignore) = `developer_token` (nhận nội bộ, KHÔNG commit) + `refresh_token` (sinh khi MÁY ĐÓ tự đăng nhập browser, cùng MCC/customer_id do `google_ads_oauth.py` tự ghi — quyền đọc/ghi của máy nào là của máy đó, nên không bao giờ chia sẻ). Máy mới: `git pull` → `python scripts/google_ads_oauth.py` (đăng nhập + nhập developer token) là kéo số được; thiếu developer token/refresh_token thì dừng, báo người cấp, KHÔNG tự tạo hay commit. Writer `google_ads_update.py` cũng ghép hai lớp qua `google_ads_creds.py` (từ 14/11/2026; file này vào `engine_sha` của UAC Autopilot), chỉ ghi trên MÁY GIỮ KHOÁ (GG, MÃ) (`NOT_CLAIM_HOLDER`). Chìa ghi của mỗi máy là của máy đó: `google_ads_oauth.py` tự ghi `bot_identity` (email đã đăng nhập — đối soát change_event cần); thiếu `bot_identity` / thiếu chìa → máy chỉ báo cáo (`NO_BOT_IDENTITY` / `NO_WRITE_KEY`), không lỗi. |
| BigQuery / GA4 | `sa-bigquery.json` · `sa-bigquery-AA.json` | `scripts/bq_extract.py` (qua `config/bq_query_registry.json`) · `scripts/ga4_bq_query.py --product <MÃ>` | Tính tiền theo byte quét — có cổng hỏi trước khi chạy. **Chìa theo sản phẩm:** đọc `ga4_sa_key` trong `config/projects.json`, chưa khai thì lùi về `sa-bigquery.json` |
| Singular (đo lường cài đặt — MMP) | `singular-credentials.json` | `scripts/singular_pull.py` | Chỉ đọc. Chìa phủ 3 app (Artasy, HeyJapan, HeyKorea) → sản phẩm khai `singular_apps` trong `config/projects.json` |
| AppLovin (quảng cáo) | `applovin-credentials.json` | `scripts/applovin_pull.py` | Chỉ đọc. Chỉ hỏi được 45 ngày gần nhất → phải kéo định kỳ |

### `config/tiktok-credentials.json` — TikTok Ads (Marketing API v1.3)
- **MCP:** `tiktok-ads` trong `.mcp.json` — env `TIKTOK_READONLY`: không đặt thì mã nguồn mặc định chỉ-đọc (`true`); **hiện `.mcp.json` đặt `false` (từ 30/09/2026, commit `5144b261`) nên lệnh ghi tạo/sửa/xoá ads đang MỞ**, mỗi lệnh ghi vẫn phải truyền `confirm:true`. Muốn khoá lại: đặt `TIKTOK_READONLY=true` rồi restart Claude Code.
- **Trạng thái (24/06/2026):** đã kích hoạt — token marketing API trong `tiktok-credentials.json`. 27 tool read+write. **Đã verify trên data thật:** 3 ad account (eUp0818 chính, eUp_Art, eUp_Art001), đọc 615 campaigns + report + identities. Token **có quyền write/management** (xác nhận qua `/tt_video/authorize/` chạy được).
- **Spark Ads:** verified. `tiktok_authorize_spark_code` (auth_code creator) → identity_id (AUTH_CODE) → dùng trong `tiktok_create_ad` (identity_type=AUTH_CODE). Endpoint `/tt_video/authorize/` param `auth_code`.
- **Lấy token (nếu cần làm lại):** theo `config/tiktok-ads-token-setup-guide.md`. 4 thứ: App ID, App Secret, link redirect chứa `auth_code`, Advertiser ID.
- **Token:** Marketing API access_token KHÔNG hết hạn (chỉ revoke). Header `Access-Token`.
- **Lưu trữ:** theo quy ước repo (zero-setup), credential trong `config/` được **commit** như meta/play/asc. Token TikTok có quyền **write** (tạo/sửa/tiêu tiền) nên nhạy cảm hơn meta (read-only) — `TIKTOK_READONLY=true` sẽ chặn mọi thao tác ghi kể cả khi token có mặt, nhưng `.mcp.json` hiện đặt `false` (từ 30/09/2026) nên chỉ còn lớp `confirm:true` ở từng lệnh ghi. Nếu muốn để token ngoài git → cân nhắc lúc cắm token (hỏi LuongTD).

### `config/singular-credentials.json` — Singular (đo lường cài đặt, MMP) — Reporting API v2.0
- **Là gì:** chìa Reporting API của tài khoản Singular (Developer Tools → API Keys). **Chỉ đọc** báo cáo, không đổi được gì. Nhận ngày 17/10/2026 từ Leader MKT (LuongTD). **Lưu trữ:** theo quy ước repo (zero-setup) — đã khai ở sổ khoá `.gitignore`, được commit như meta/ASA (chỉ đọc, không tiêu tiền).
- **Phủ:** 3 app — Artasy (khai ở `singular_apps` của AA), HeyJapan, HeyKorea; 15 nguồn (AdWords, Apple Search Ads, AppLovin, Facebook, Organic + 10 nguồn tự khai).
- **Cách gọi:** `scripts/singular_pull.py --product <MÃ>` (chìa đi trong header `Authorization`, không đưa lên URL, không in ra log). Sản phẩm khác muốn kéo thì khai `singular_apps` ở `config/projects.json`.
- **Đã kiểm 17/10/2026:** `reporting/filters` 200 · tạo báo cáo + hỏi trạng thái + tải file chạy thông · kéo thật cho AA: 4 ngày có số (13–16/10), cổng đối chiếu 0 chỗ lệch.
- **Ba điều cần biết** (chi tiết: `.claude/skills/extractor/references/source-registry.md` §4g): kết nối nguồn Facebook trong Singular đang `login error` (đo 15–16/10/2026) · Singular không có chi phí AppLovin · chi phí Apple Search Ads gắn app `N/A`.
- **Xoay chìa:** tạo chìa mới trên Singular → ghi đè `api_key` trong file → xong, không phải sửa script.

### `config/applovin-credentials.json` — AppLovin (quảng cáo) — Reporting API
- **Là gì:** Report Key của tài khoản AppLovin (dashboard → bấm tài khoản góc phải trên → Keys → Report Key). **Chỉ đọc** báo cáo, không đổi được chiến dịch hay ngân sách. Nhận ngày 17/10/2026 từ Leader MKT (LuongTD). **Lưu trữ:** như trên — commit theo quy ước zero-setup, đã khai ở sổ khoá `.gitignore`.
- **Cách gọi:** `scripts/applovin_pull.py --product <MÃ>` (chìa nằm trên URL của AppLovin nên script che chìa trong mọi thông báo lỗi). Sản phẩm → app lấy từ `asc_app_id` + `play_package`, không cần khai thêm. **Cùng một chìa** còn mở Asset Reporting API (`/assetReport`, `/assetAnalyticsReport`) và HTML Metrics API (`/playableMetrics`) — script kéo cả hai (đã kiểm 20/10/2026: HTTP 200), không cần chìa mới.
- **Giới hạn quan trọng:** chỉ hỏi được **45 ngày gần nhất** — ngày cũ hơn mất vĩnh viễn nếu không kéo kịp. Ngày sớm nhất còn hỏi được hiện là 14/10/2026 (đo 17/10) ⇒ phải kéo lại **trước 27/11/2026**, sau đó ít nhất mỗi 4 tuần.
- **Đã kiểm 17/10/2026:** 200 · báo cáo advertiser theo campaign và theo creative · bộ lọc theo mã app chạy đúng · `report_type=publisher` trả `Invalid Column` (tài khoản chưa có MAX publisher). Tài khoản hiện chỉ có chiến dịch của AA; kéo thật: 3 ngày, 35,327898 USD, cổng độ phủ `gap_pct=0,00%`.
- **Xoay chìa:** tạo Report Key mới ở dashboard → ghi đè `report_key` trong file.

---

## Cách đổi service account (1 bước)

Tất cả MCP đều trỏ vào **tên file theo vai trò** (stable alias), không trỏ vào tên SA cụ thể. Để đổi SA cho bất kỳ service nào:

1. Download JSON key mới từ GCP Console → IAM & Admin → Service Accounts
2. **Ghi đè file alias tương ứng** (ví dụ: `sa-workspace.json`)
3. Restart Claude Code

Không cần sửa `.mcp.json`. Không cần sửa bất kỳ script nào.

### Ví dụ rotate sa-workspace:
```powershell
# Backup bản cũ nếu muốn
Copy-Item config\sa-workspace.json config\sa-workspace.json.bak

# Ghi đè bằng key mới (kéo từ GCP Console)
Copy-Item "C:\Downloads\mazii-community-auto-content-newkey.json" config\sa-workspace.json
```
→ Restart Claude Code → xong.
