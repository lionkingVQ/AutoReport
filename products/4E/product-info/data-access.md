# Thẻ truy cập dữ liệu — 4E · 4English

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product 4E --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product 4E`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/ApiKey_IJ30XLMY7XL3.p8` | `asc_app_id`=1287426517<br>`asc_account`=apple-5 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | ĐÃ KHAI | `config/svc-handy-platform.json` | `play_package`=com.new4english.learnenglish<br>`gcs_bucket`=pubsite_prod_5063230763736800302 |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | ĐÃ KHAI | `config/asa-api-credentials-4E.json` | `asa_org_id`=19340890<br>`asa_adam_id`=1287426517 |
| **google_ads** — Google Ads (UAC) | ĐÃ KHAI | `config/google-ads-credentials.json` (gitignore) | `google_ads_customer_id`=4539568301<br>`google_ads_accounts`=4539568301<br>`google_ads_direct_access`=true |
| **meta_ads** — Meta Ads (Facebook / Instagram) | ĐÃ KHAI | `config/meta-credentials.json` | `campaign_name_substrings`=4english |
| **tiktok_ads** — TikTok Ads (Marketing API) | ĐÃ KHAI | `config/tiktok-credentials.json` | `campaign_name_substrings`=4english |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=1287426517<br>`play_package`=com.new4english.learnenglish |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | CHƯA NỐI (thiếu `singular_apps`) | — | — |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | ĐÃ KHAI | `config/sa-bigquery.json` | `ga4_dataset`=dotted-axle-442507-n7.analytics_542106971<br>`ga4_property_id`=542106971<br>`ga4_billing_project`=dotted-axle-442507-n7 |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | ĐÃ KHAI | `.secrets/pbi_session_state.json` (gitignore)<br>`config/powerbi-credentials.json` | `powerbi_report`=busmetrics_4e |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | CHƯA NỐI (thiếu `admin_db_credentials`) | — | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | CHƯA NỐI (thiếu `admin_web_credentials`) | — | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product 4E --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/ApiKey_IJ30XLMY7XL3.p8` — khoá .p8 của nhà apple-5
- **Chìa:** nhà Apple=apple-5 · keyId=IJ30XLMY7XL3 · loại khoá=individual · vendorNumber=CHƯA khai
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-5 và appId=1287426517
- **Gọi:** python scripts/asc_pull.py --product 4E   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product 4E   (doanh thu / Developer Proceeds theo ngày)
- ⚠ thiếu vendorNumber ⇒ báo cáo Sales/proceeds theo ngày (asc_sales_reports_pull.py) — nhà này chưa khai vendorNumber: xin Leader lấy ở App Store Connect → Payments and Financial Reports rồi ghi vào config/asc-accounts.json

### play — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu)
- **Chìa:** `config/svc-handy-platform.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com · project_id=handy-platform-656
- **Gọi:** MCP play-console — tool ĐỌC nhận project=4E; tool GHI còn đòi expect_package=com.new4english.learnenglish + confirm:true
- **Gọi:** python scripts/play_gcs_pull.py --product 4E --period <YYYY-MM>   (phễu store, cài đặt; thêm --include sales,earnings cho doanh thu)
- **Gọi:** python scripts/play_earnings_pull.py --product 4E --period <YYYY-MM>   (doanh thu ròng theo nước người mua)

### asa — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share
- **Chìa:** `config/asa-api-credentials-4E.json` — chìa RIÊNG của sản phẩm
- **Chìa:** orgId=19340890 · keyId=7b93407e-4ce6-40cc-84fa-5d39ee941bec · private_key_path=config/asa-api-private-key-4E.pem · orgId khớp asa_org_id=✓ 19340890
- **Phạm vi:** tài khoản Apple Ads RIÊNG — chìa trỏ bằng `asa_credentials`
- **Gọi:** python scripts/asa_pull.py --product 4E   (không qua MCP)
- **Gọi:** python scripts/asa_portfolio_pull.py --product 4E --apps <MÃ1,MÃ2,…> --start YYYY-MM-DD --end YYYY-MM-DD   (cấp danh mục: nhiều app cùng org; chìa tự chọn theo `asa_credentials` của các app trong --apps — không khai = chìa chung; --apps phải cùng MỘT org và MỘT chìa, không thì script dừng và báo rõ)
- *Ghi chú sản phẩm (`_note_asa`):* Nối 14/09/2026. Tài khoản Apple Ads RIÊNG — org 19340890 tên '4English', tiền tệ USD, múi giờ Asia/Ho_Chi_Minh, quyền 'API Read Only'. KHÁC org 173550 của 15 sản phẩm còn lại, nên phải có khoá riêng: trỏ bằng `asa_credentials` (khoá EC P-256 ở config/asa-api-private-key-4E.pem). CẢNH BÁO TRỘN SỐ: org này chứa HAI app …

### google_ads — Google Ads (UAC)
- **Chìa:** `config/google-ads-credentials.json` — chìa dùng chung của danh mục — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/google_ads_pull.py --product 4E --project 4E --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gạn theo TÊN campaign — nhóm sản phẩm dùng chung tài khoản con dưới MCC; xem source-registry §4)
- **Gọi:** python scripts/google_ads_pull.py --product 4E --by-app --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gán campaign → sản phẩm theo app_id, KHÔNG theo tên — bắt buộc khi tài khoản chứa app của nhiều sản phẩm; mỗi sản phẩm một file, app ngoài danh mục vào Portfolio/)
- *Ghi chú sản phẩm (`_note_google_ads`):* CẢNH BÁO TRỘN SỐ (đo 27/10/2026 bằng truy vấn đọc): tài khoản Google Ads '4English' (453-956-8301) chứa 25 campaign của BỐN app — 4English (iOS 1287426517 + com.new4english.learnenglish: 8 campaign), 4You (6757380843 + com.forlango.foryou_mobile: 13), 4Buddy (6786938841 + com.fourbuddy.fourbuddy: 3) và app mang ô `4S` …

### meta_ads — Meta Ads (Facebook / Instagram)
- **Chìa:** `config/meta-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_ad_account=act_275799364 · số ad_accounts token thấy=7
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều ad account; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để meta_ads_pull.py tự quét và lọc — đừng dò tay từng tài khoản
- **Gọi:** MCP meta-ads (mặc định chỉ-đọc) — truyền account_id
- **Gọi:** python scripts/meta_ads_pull.py --product 4E
- *Ghi chú sản phẩm (`_note_meta`):* Campaign của 4English nằm trong tài khoản Meta DÙNG CHUNG act_275799364 (Business eUp), không phải tài khoản riêng — nên KHÔNG khai `meta_ad_account` (trường phải DUY NHẤT giữa các sản phẩm; khai là dựng ràng buộc sai). Campaign được nhận nhờ ô `4e` trong tên (scripts/campaign_project_match.py). Nguồn: đo 10/09/2026 …

### tiktok_ads — TikTok Ads (Marketing API)
- **Chìa:** `config/tiktok-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_advertiser_id=6997597981692133377 · số advertiser_ids token thấy=4
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều advertiser; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để tiktok_ads_pull.py tự quét và lọc
- **Gọi:** MCP tiktok-ads — truyền advertiser_id
- **Gọi:** python scripts/tiktok_ads_pull.py --product 4E
- *Ghi chú sản phẩm (`_note_tiktok`):* Đo 27/10/2026 bằng tiktok_list_campaigns: advertiser '4English Technology' (7560715208998633473, nối vào token 26/10/2026) chứa 27 campaign gồm VN_4E_* (sản phẩm này), VN_4U_* (4You) và VN_4B_* (4Buddy) — advertiser DÙNG CHUNG của nhóm 4*, nên KHÔNG khai `tiktok_advertiser_id` (trường phải DUY NHẤT). Mọi lượt kéo phải …

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product 4E   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### ga4 — GA4 / BigQuery — hành vi trong app (funnel, retention, event)
- **Chìa:** `config/sa-bigquery.json` — chìa mặc định dùng chung
- **Chìa:** client_email=mazii-claude-playstore@mazii-mkt.iam.gserviceaccount.com · project_id=mazii-mkt · project_id KHÁC ga4_billing_project (đã xác nhận)=✓ mazii-mkt → tính tiền dotted-axle-442507-n7
- **Phạm vi:** chìa BigQuery CHUNG (`config/sa-bigquery.json`) — chỉ đọc được dataset mà service account này đã được cấp quyền
- **Gọi:** python scripts/ga4_bq_query.py --product 4E --dry-run   (luôn dry-run + --max-gb trước khi chạy thật)
- **Gọi:** python scripts/bq_extract.py --product 4E   (nhu cầu định kỳ, khai ở config/bq_query_registry.json)
- **Gọi:** python scripts/fcm_send.py --product 4E --validate-only   (push notification: dùng CHÍNH chìa này, chỉ chạy khi project đã cấp quyền firebase.messaging)

### powerbi — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention)
- **Chìa:** `.secrets/pbi_session_state.json` — phiên đăng nhập Power BI của người dùng máy này — gitignore — chỉ máy được cấp có
- **Chìa:** `config/powerbi-credentials.json` — email/mật khẩu cho tự đăng nhập — chỉ có tác dụng khi đã điền giá trị thật
- **Gọi:** python scripts/powerbi_api_pull.py --product 4E --start <YYYY-MM-DD> --end <YYYY-MM-DD>   (đường chuẩn, hạt NGÀY)
- **Gọi:** python scripts/powerbi_api_pkgmix.py --product 4E --start … --end …   (cơ cấu gói bán)
- **Gọi:** python scripts/powerbi_api_productperf.py --product 4E --start … --end …   (retention, engagement)
- *Ghi chú sản phẩm (`_note_powerbi_report`):* 4English KHÔNG nằm trên report BusMetrics dùng chung (đo 10/09/2026: report đó liệt kê 32 dự án, không có 4English). Nó có report riêng, khai trong config/powerbi_models.json dưới khoá `busmetrics_4e` — model khác, tên bảng đo khác. Report đó chứa BỐN dự án (4English, 4You, 4Buddy, 4Speak) nên mọi truy vấn bắt buộc …

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product 4E` hoặc `config/data_access.json`.
