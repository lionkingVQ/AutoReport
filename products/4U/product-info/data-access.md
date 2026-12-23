# Thẻ truy cập dữ liệu — 4U · 4You

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product 4U --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product 4U`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/ApiKey_IJ30XLMY7XL3.p8` | `asc_app_id`=6757380843<br>`asc_account`=apple-5 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | CHƯA NỐI (thiếu `gcs_bucket`) | — | `play_package`=com.forlango.foryou_mobile |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | ĐÃ KHAI | `config/asa-api-credentials-4E.json` | `asa_org_id`=19340890<br>`asa_adam_id`=6757380843 |
| **google_ads** — Google Ads (UAC) | ĐÃ KHAI | `config/google-ads-credentials.json` (gitignore) | `google_ads_accounts`=4539568301<br>`google_ads_direct_access`=true |
| **meta_ads** — Meta Ads (Facebook / Instagram) | ĐÃ KHAI | `config/meta-credentials.json` | `campaign_name_substrings`=4you |
| **tiktok_ads** — TikTok Ads (Marketing API) | ĐÃ KHAI | `config/tiktok-credentials.json` | `campaign_name_substrings`=4you |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=6757380843<br>`play_package`=com.forlango.foryou_mobile |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | CHƯA NỐI (thiếu `singular_apps`) | — | — |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | CHƯA NỐI (thiếu `ga4_dataset`, `ga4_billing_project`) | — | — |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | ĐÃ KHAI | `.secrets/pbi_session_state.json` (gitignore)<br>`config/powerbi-credentials.json` | `powerbi_report`=busmetrics_4e |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | CHƯA NỐI (thiếu `admin_db_credentials`) | — | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | CHƯA NỐI (thiếu `admin_web_credentials`) | — | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product 4U --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/ApiKey_IJ30XLMY7XL3.p8` — khoá .p8 của nhà apple-5
- **Chìa:** nhà Apple=apple-5 · keyId=IJ30XLMY7XL3 · loại khoá=individual · vendorNumber=CHƯA khai
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-5 và appId=6757380843
- **Gọi:** python scripts/asc_pull.py --product 4U   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product 4U   (doanh thu / Developer Proceeds theo ngày)
- ⚠ thiếu vendorNumber ⇒ báo cáo Sales/proceeds theo ngày (asc_sales_reports_pull.py) — nhà này chưa khai vendorNumber: xin Leader lấy ở App Store Connect → Payments and Financial Reports rồi ghi vào config/asc-accounts.json

### asa — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share
- **Chìa:** `config/asa-api-credentials-4E.json` — chìa RIÊNG của sản phẩm
- **Chìa:** orgId=19340890 · keyId=7b93407e-4ce6-40cc-84fa-5d39ee941bec · private_key_path=config/asa-api-private-key-4E.pem · orgId khớp asa_org_id=✓ 19340890
- **Phạm vi:** tài khoản Apple Ads RIÊNG — chìa trỏ bằng `asa_credentials`
- **Gọi:** python scripts/asa_pull.py --product 4U   (không qua MCP)
- **Gọi:** python scripts/asa_portfolio_pull.py --product 4U --apps <MÃ1,MÃ2,…> --start YYYY-MM-DD --end YYYY-MM-DD   (cấp danh mục: nhiều app cùng org; chìa tự chọn theo `asa_credentials` của các app trong --apps — không khai = chìa chung; --apps phải cùng MỘT org và MỘT chìa, không thì script dừng và báo rõ)
- *Ghi chú sản phẩm (`_note_asa`):* Nối 14/09/2026 cùng lượt với 4E — DÙNG CHUNG tài khoản Apple Ads org 19340890 và chung cặp khoá (`asa_credentials` trỏ cùng một file). Đo 14/09/2026: 3 chiến dịch, đều tạm dừng, tổng chi 264,27 USD, toàn bộ nhắm thị trường VN. Vì hai sản phẩm chung một org nên MỌI lượt kéo phải lọc theo adamId hoặc theo ô mã sản phẩm …

### google_ads — Google Ads (UAC)
- **Chìa:** `config/google-ads-credentials.json` — chìa dùng chung của danh mục — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/google_ads_pull.py --product 4U --project 4U --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gạn theo TÊN campaign — nhóm sản phẩm dùng chung tài khoản con dưới MCC; xem source-registry §4)
- **Gọi:** python scripts/google_ads_pull.py --product 4U --by-app --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gán campaign → sản phẩm theo app_id, KHÔNG theo tên — bắt buộc khi tài khoản chứa app của nhiều sản phẩm; mỗi sản phẩm một file, app ngoài danh mục vào Portfolio/)
- *Ghi chú sản phẩm (`_note_google_ads`):* Khai 09/11/2026 từ ghi chú `_note_google_ads` của 4E (đo 27/10/2026 bằng truy vấn đọc): tài khoản Google Ads '4English' (453-956-8301) chứa 13 campaign của 4You (iOS 6757380843 + com.forlango.foryou_mobile — đúng asc_app_id/play_package của sản phẩm này). Tài khoản ĐỘC LẬP (VND), không nằm dưới MCC của chìa → đăng …

### meta_ads — Meta Ads (Facebook / Instagram)
- **Chìa:** `config/meta-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_ad_account=act_275799364 · số ad_accounts token thấy=7
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều ad account; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để meta_ads_pull.py tự quét và lọc — đừng dò tay từng tài khoản
- **Gọi:** MCP meta-ads (mặc định chỉ-đọc) — truyền account_id
- **Gọi:** python scripts/meta_ads_pull.py --product 4U

### tiktok_ads — TikTok Ads (Marketing API)
- **Chìa:** `config/tiktok-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_advertiser_id=6997597981692133377 · số advertiser_ids token thấy=4
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều advertiser; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để tiktok_ads_pull.py tự quét và lọc
- **Gọi:** MCP tiktok-ads — truyền advertiser_id
- **Gọi:** python scripts/tiktok_ads_pull.py --product 4U

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product 4U   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### powerbi — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention)
- **Chìa:** `.secrets/pbi_session_state.json` — phiên đăng nhập Power BI của người dùng máy này — gitignore — chỉ máy được cấp có
- **Chìa:** `config/powerbi-credentials.json` — email/mật khẩu cho tự đăng nhập — chỉ có tác dụng khi đã điền giá trị thật
- **Gọi:** python scripts/powerbi_api_pull.py --product 4U --start <YYYY-MM-DD> --end <YYYY-MM-DD>   (đường chuẩn, hạt NGÀY)
- **Gọi:** python scripts/powerbi_api_pkgmix.py --product 4U --start … --end …   (cơ cấu gói bán)
- **Gọi:** python scripts/powerbi_api_productperf.py --product 4U --start … --end …   (retention, engagement)

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product 4U` hoặc `config/data_access.json`.
