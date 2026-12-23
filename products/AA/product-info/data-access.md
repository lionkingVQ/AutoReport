# Thẻ truy cập dữ liệu — AA · Artasy

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product AA --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product AA`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/AuthKey_7H94S3S8Q2.p8` | `asc_app_id`=6744361460<br>`asc_account`=apple-4 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | ĐÃ KHAI | `config/svc-handy-platform.json` | `play_package`=com.eup.artasy<br>`gcs_bucket`=pubsite_prod_5016422966613549120 |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | ĐÃ KHAI | `config/asa-api-credentials-AA.json` | `asa_org_id`=8832460<br>`asa_adam_id`=6744361460 |
| **google_ads** — Google Ads (UAC) | ĐÃ KHAI | `config/google-ads-credentials.json` (gitignore) | `google_ads_customer_id`=7046230935<br>`google_ads_accounts`=7046230935 |
| **meta_ads** — Meta Ads (Facebook / Instagram) | ĐÃ KHAI | `config/meta-credentials.json` | `meta_ad_account`=act_2284374015311688<br>`campaign_name_substrings`=artasy |
| **tiktok_ads** — TikTok Ads (Marketing API) | ĐÃ KHAI | `config/tiktok-credentials.json` | `tiktok_advertiser_id`=7491946626748170248<br>`campaign_name_substrings`=artasy |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=6744361460<br>`play_package`=com.eup.artasy |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | ĐÃ KHAI | `config/singular-credentials.json` | `singular_apps`=Artasy |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | ĐÃ KHAI | `config/sa-bigquery-AA.json` | `ga4_dataset`=artasy-68fd4.analytics_479360879<br>`ga4_property_id`=479360879<br>`ga4_billing_project`=artasy-68fd4 |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | ĐÃ KHAI | `.secrets/pbi_session_state.json` (gitignore)<br>`config/powerbi-credentials.json` | — |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | ĐÃ KHAI | `config/admin-db-AA-credentials.json` (gitignore) | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | ĐÃ KHAI | `config/admin-web-AA-credentials.json` (gitignore) | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product AA --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/AuthKey_7H94S3S8Q2.p8` — khoá .p8 của nhà apple-4
- **Chìa:** nhà Apple=apple-4 · keyId=7H94S3S8Q2 · loại khoá=team · issuerId=6c99777f-53ca-4a4f-a16e-0e31e5dca561 · vendorNumber=có
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-4 và appId=6744361460
- **Gọi:** python scripts/asc_pull.py --product AA   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product AA   (doanh thu / Developer Proceeds theo ngày)

### play — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu)
- **Chìa:** `config/svc-handy-platform.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com · project_id=handy-platform-656
- **Gọi:** MCP play-console — tool ĐỌC nhận project=AA; tool GHI còn đòi expect_package=com.eup.artasy + confirm:true
- **Gọi:** python scripts/play_gcs_pull.py --product AA --period <YYYY-MM>   (phễu store, cài đặt; thêm --include sales,earnings cho doanh thu)
- **Gọi:** python scripts/play_earnings_pull.py --product AA --period <YYYY-MM>   (doanh thu ròng theo nước người mua)

### asa — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share
- **Chìa:** `config/asa-api-credentials-AA.json` — chìa RIÊNG của sản phẩm
- **Chìa:** orgId=8832460 · keyId=220ea425-76e5-49a5-bc4b-9860f5d9839a · private_key_path=config/asa-api-private-key-AA.pem · orgId khớp asa_org_id=✓ 8832460
- **Phạm vi:** tài khoản Apple Ads RIÊNG — chìa trỏ bằng `asa_credentials`
- **Gọi:** python scripts/asa_pull.py --product AA   (không qua MCP)
- **Gọi:** python scripts/asa_portfolio_pull.py --product AA --apps <MÃ1,MÃ2,…> --start YYYY-MM-DD --end YYYY-MM-DD   (cấp danh mục: nhiều app cùng org; chìa tự chọn theo `asa_credentials` của các app trong --apps — không khai = chìa chung; --apps phải cùng MỘT org và MỘT chìa, không thì script dừng và báo rõ)
- *Ghi chú sản phẩm (`_note_asa`):* Sửa 25/09/2026: org cũ 173550 là account DÙNG CHUNG, campaign adamId 6744361460 nằm ở đó chỉ là leftover — Leader MKT xác nhận account ASA thật của Artasy là 'eUp_Art' (org 8832460), tài khoản RIÊNG. Đã tạo API client + khoá EC P-256 riêng, trỏ bằng `asa_credentials` (config/asa-api-credentials-AA.json, khoá tại …

### google_ads — Google Ads (UAC)
- **Chìa:** `config/google-ads-credentials.json` — chìa dùng chung của danh mục — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/google_ads_pull.py --product AA --project AA --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gạn theo TÊN campaign — nhóm sản phẩm dùng chung tài khoản con dưới MCC; xem source-registry §4)
- **Gọi:** python scripts/google_ads_pull.py --product AA --by-app --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gán campaign → sản phẩm theo app_id, KHÔNG theo tên — bắt buộc khi tài khoản chứa app của nhiều sản phẩm; mỗi sản phẩm một file, app ngoài danh mục vào Portfolio/)

### meta_ads — Meta Ads (Facebook / Instagram)
- **Chìa:** `config/meta-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_ad_account=act_275799364 · tài khoản của sản phẩm=act_2284374015311688 · Artasy · đang hoạt động
- **Phạm vi:** tài khoản quảng cáo RIÊNG — gọi MCP với account_id=act_2284374015311688
- **Gọi:** MCP meta-ads (mặc định chỉ-đọc) — truyền account_id
- **Gọi:** python scripts/meta_ads_pull.py --product AA

### tiktok_ads — TikTok Ads (Marketing API)
- **Chìa:** `config/tiktok-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_advertiser_id=6997597981692133377 · tài khoản của sản phẩm=7491946626748170248 · eUp_Art001
- **Phạm vi:** advertiser RIÊNG — gọi MCP với advertiser_id=7491946626748170248
- **Gọi:** MCP tiktok-ads — truyền advertiser_id
- **Gọi:** python scripts/tiktok_ads_pull.py --product AA

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product AA   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### singular — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort
- **Chìa:** `config/singular-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/singular_pull.py --product AA
- *Ghi chú sản phẩm (`_note_singular`):* Thêm 17/10/2026: chìa Singular phủ 3 app của eUp (Artasy, HeyJapan, HeyKorea) nên phải khai ĐÚNG tên hiển thị của app thuộc sản phẩm này (chiều `app` trong Singular) — scripts/singular_pull.py lọc theo đây và dừng nếu thiếu. AppLovin không cần khai riêng: scripts/applovin_pull.py lọc theo `asc_app_id` + `play_package` …

### ga4 — GA4 / BigQuery — hành vi trong app (funnel, retention, event)
- **Chìa:** `config/sa-bigquery-AA.json` — chìa RIÊNG của sản phẩm
- **Chìa:** client_email=claude-play-bot@artasy-68fd4.iam.gserviceaccount.com · project_id=artasy-68fd4
- **Phạm vi:** chìa BigQuery RIÊNG của dự án GCP của sản phẩm (`ga4_sa_key`)
- **Gọi:** python scripts/ga4_bq_query.py --product AA --dry-run   (luôn dry-run + --max-gb trước khi chạy thật)
- **Gọi:** python scripts/bq_extract.py --product AA   (nhu cầu định kỳ, khai ở config/bq_query_registry.json)
- **Gọi:** python scripts/fcm_send.py --product AA --validate-only   (push notification: dùng CHÍNH chìa này, chỉ chạy khi project đã cấp quyền firebase.messaging)
- *Ghi chú sản phẩm (`_note_ga4`):* GA4 AA tự xoá bảng sau 60 ngày (chủ đích, Leader MKT chốt 04/10/2026). Độ phủ theo thành phố, khoảng thiếu và việc service account chưa có Viewer cho GA4 Data API: xem products/AA/knowledge-base/data-notes/global.md.
- *Ghi chú sản phẩm (`_note_push`):* Push FCM gửi được bằng `scripts/fcm_send.py --product AA`. Chạm thông báo mở màn trong app (Community, kiểm 28/10/2026); mở link ngoài app: chưa thấy dấu hiệu, theo ghi chú phiên 27/10/2026, chưa kiểm lại; Remote Config 0 tham số (cùng ghi chú) — chi tiết ở products/AA/knowledge-base/product/noti-system.md.

### powerbi — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention)
- **Chìa:** `.secrets/pbi_session_state.json` — phiên đăng nhập Power BI của người dùng máy này — gitignore — chỉ máy được cấp có
- **Chìa:** `config/powerbi-credentials.json` — email/mật khẩu cho tự đăng nhập — chỉ có tác dụng khi đã điền giá trị thật
- **Gọi:** python scripts/powerbi_api_pull.py --product AA --start <YYYY-MM-DD> --end <YYYY-MM-DD>   (đường chuẩn, hạt NGÀY)
- **Gọi:** python scripts/powerbi_api_pkgmix.py --product AA --start … --end …   (cơ cấu gói bán)
- **Gọi:** python scripts/powerbi_api_productperf.py --product AA --start … --end …   (retention, engagement)

### admin_db — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc)
- **Chìa:** `config/admin-db-AA-credentials.json` — chìa RIÊNG của sản phẩm — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/admin_db_query.py --product AA --schema   (chỉ SELECT/SHOW/DESCRIBE; cần allow rule vì chìa có mật khẩu)

### admin_web — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc)
- **Chìa:** `config/admin-web-AA-credentials.json` — chìa RIÊNG của sản phẩm — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/admin_purchases_pull.py --product AA --check   (thử đăng nhập + đọc trang 1, không ghi gì)
- **Gọi:** python scripts/admin_purchases_pull.py --product AA --latest 30   (bản ghi mới nhất; realtime: --hours N · --since today · --after-id <id đã thấy>)
- **Gọi:** python scripts/admin_purchases_pull.py --product AA --since 2026-10-01 --until 2026-10-27 --format csv --out <file>   (email được che; --with-email mới ra email thật)
- *Ghi chú sản phẩm (`_note_admin_web`):* ĐƠN MUA realtime của Artasy = web admin Laravel https://admin.artasy.net/purchases (đăng nhập form, KHÔNG có API JSON), nối 28/10/2026 để ghép giá bán với giá store và ước doanh thu realtime. Admin KHÔNG có cột giá và KHÔNG phải sổ thu tiền đầy đủ: đơn MỚI được ghi gần đủ (Android 240/241 đơn gốc trong Google Play …

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product AA` hoặc `config/data_access.json`.
