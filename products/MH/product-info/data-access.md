# Thẻ truy cập dữ liệu — MH · Migii HSK

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product MH --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product MH`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/ApiKey_LTULVM22S0FQ.p8` | `asc_app_id`=6444041413<br>`asc_account`=apple-2 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | ĐÃ KHAI | `config/svc-handy-platform.json` | `play_package`=com.eup.migiihsk<br>`gcs_bucket`=pubsite_prod_rev_08092459940382459779<br>`play_dev_id`=5471876505635454505<br>`play_console_app_id`=4972308531324212203 |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | ĐÃ KHAI | `config/asa-api-credentials.json` | `asa_org_id`=173550<br>`asa_adam_id`=6444041413 |
| **google_ads** — Google Ads (UAC) | ĐÃ KHAI | `config/google-ads-credentials.json` (gitignore) | `google_ads_accounts`=4318252161,6047750482,6370387918 |
| **meta_ads** — Meta Ads (Facebook / Instagram) | ĐÃ KHAI | `config/meta-credentials.json` | — |
| **tiktok_ads** — TikTok Ads (Marketing API) | ĐÃ KHAI | `config/tiktok-credentials.json` | — |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=6444041413<br>`play_package`=com.eup.migiihsk |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | CHƯA NỐI (thiếu `singular_apps`) | — | — |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | ĐÃ KHAI | `config/sa-bigquery-migii.json` | `ga4_dataset`=migii-hsk.analytics_283900292<br>`ga4_property_id`=283900292<br>`ga4_billing_project`=migii-hsk |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | ĐÃ KHAI | `.secrets/pbi_session_state.json` (gitignore)<br>`config/powerbi-credentials.json` | — |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | CHƯA NỐI (thiếu `admin_db_credentials`) | — | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | CHƯA NỐI (thiếu `admin_web_credentials`) | — | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product MH --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/ApiKey_LTULVM22S0FQ.p8` — khoá .p8 của nhà apple-2
- **Chìa:** nhà Apple=apple-2 · keyId=LTULVM22S0FQ · loại khoá=individual · vendorNumber=CHƯA khai
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-2 và appId=6444041413
- **Gọi:** python scripts/asc_pull.py --product MH   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product MH   (doanh thu / Developer Proceeds theo ngày)
- ⚠ thiếu vendorNumber ⇒ báo cáo Sales/proceeds theo ngày (asc_sales_reports_pull.py) — nhà này chưa khai vendorNumber: xin Leader lấy ở App Store Connect → Payments and Financial Reports rồi ghi vào config/asc-accounts.json

### play — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu)
- **Chìa:** `config/svc-handy-platform.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com · project_id=handy-platform-656
- **Gọi:** MCP play-console — tool ĐỌC nhận project=MH; tool GHI còn đòi expect_package=com.eup.migiihsk + confirm:true
- **Gọi:** python scripts/play_gcs_pull.py --product MH --period <YYYY-MM>   (phễu store, cài đặt; thêm --include sales,earnings cho doanh thu)
- **Gọi:** python scripts/play_earnings_pull.py --product MH --period <YYYY-MM>   (doanh thu ròng theo nước người mua)

### asa — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share
- **Chìa:** `config/asa-api-credentials.json` — chìa mặc định dùng chung
- **Chìa:** orgId=173550 · keyId=e9d57bf2-10dd-42fb-b384-f98aca79f02b · private_key_path=config/asa-api-private-key.pem · orgId khớp asa_org_id=✓ 173550
- **Phạm vi:** tài khoản Apple Ads CHUNG của danh mục (chìa mặc định); tách sản phẩm theo asa_adam_id
- **Gọi:** python scripts/asa_pull.py --product MH   (không qua MCP)
- **Gọi:** python scripts/asa_portfolio_pull.py --product MH --apps <MÃ1,MÃ2,…> --start YYYY-MM-DD --end YYYY-MM-DD   (cấp danh mục: nhiều app cùng org; chìa tự chọn theo `asa_credentials` của các app trong --apps — không khai = chìa chung; --apps phải cùng MỘT org và MỘT chìa, không thì script dừng và báo rõ)
- *Ghi chú sản phẩm (`_note_asa`):* Nối 12/11/2026: ngoài org chính 173550, MH còn chiến dịch ở org 8496940 'eUp global' (chìa config/asa-api-credentials-eUpGlobal.json, khai ở `asa_extra_credentials`). Đo 12/11/2026, cả lịch sử 01/01/2025–11/11/2026: org 8496940 chi MH 10,37 USD (23/06–07/07/2026); hiện không chi đồng nào ở org đó (chiến dịch đang tạm …

### google_ads — Google Ads (UAC)
- **Chìa:** `config/google-ads-credentials.json` — chìa dùng chung của danh mục — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/google_ads_pull.py --product MH --project MH --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gạn theo TÊN campaign — nhóm sản phẩm dùng chung tài khoản con dưới MCC; xem source-registry §4)
- **Gọi:** python scripts/google_ads_pull.py --product MH --by-app --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gán campaign → sản phẩm theo app_id, KHÔNG theo tên — bắt buộc khi tài khoản chứa app của nhiều sản phẩm; mỗi sản phẩm một file, app ngoài danh mục vào Portfolio/)

### meta_ads — Meta Ads (Facebook / Instagram)
- **Chìa:** `config/meta-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_ad_account=act_275799364 · số ad_accounts token thấy=7
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều ad account; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để meta_ads_pull.py tự quét và lọc — đừng dò tay từng tài khoản
- **Gọi:** MCP meta-ads (mặc định chỉ-đọc) — truyền account_id
- **Gọi:** python scripts/meta_ads_pull.py --product MH

### tiktok_ads — TikTok Ads (Marketing API)
- **Chìa:** `config/tiktok-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_advertiser_id=6997597981692133377 · số advertiser_ids token thấy=4
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều advertiser; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để tiktok_ads_pull.py tự quét và lọc
- **Gọi:** MCP tiktok-ads — truyền advertiser_id
- **Gọi:** python scripts/tiktok_ads_pull.py --product MH

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product MH   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### ga4 — GA4 / BigQuery — hành vi trong app (funnel, retention, event)
- **Chìa:** `config/sa-bigquery-migii.json` — chìa RIÊNG của sản phẩm
- **Chìa:** client_email=ga4-reader@mytest-1cbde.iam.gserviceaccount.com · project_id=mytest-1cbde · project_id KHÁC ga4_billing_project (đã xác nhận)=✓ mytest-1cbde → tính tiền migii-hsk
- **Phạm vi:** chìa BigQuery RIÊNG của dự án GCP của sản phẩm (`ga4_sa_key`)
- **Gọi:** python scripts/ga4_bq_query.py --product MH --dry-run   (luôn dry-run + --max-gb trước khi chạy thật)
- **Gọi:** python scripts/bq_extract.py --product MH   (nhu cầu định kỳ, khai ở config/bq_query_registry.json)
- **Gọi:** python scripts/fcm_send.py --product MH --validate-only   (push notification: dùng CHÍNH chìa này, chỉ chạy khi project đã cấp quyền firebase.messaging)

### powerbi — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention)
- **Chìa:** `.secrets/pbi_session_state.json` — phiên đăng nhập Power BI của người dùng máy này — gitignore — chỉ máy được cấp có
- **Chìa:** `config/powerbi-credentials.json` — email/mật khẩu cho tự đăng nhập — chỉ có tác dụng khi đã điền giá trị thật
- **Gọi:** python scripts/powerbi_api_pull.py --product MH --start <YYYY-MM-DD> --end <YYYY-MM-DD>   (đường chuẩn, hạt NGÀY)
- **Gọi:** python scripts/powerbi_api_pkgmix.py --product MH --start … --end …   (cơ cấu gói bán)
- **Gọi:** python scripts/powerbi_api_productperf.py --product MH --start … --end …   (retention, engagement)

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product MH` hoặc `config/data_access.json`.
