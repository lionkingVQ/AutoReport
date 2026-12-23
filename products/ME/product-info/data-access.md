# Thẻ truy cập dữ liệu — ME · MeUp

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product ME --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product ME`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/ApiKey_LGB13PHE2EKJ.p8` | `asc_app_id`=6755175330<br>`asc_account`=apple-3 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | ĐÃ KHAI | `config/svc-handy-platform.json` | `play_package`=com.eup.meup<br>`gcs_bucket`=pubsite_prod_5016422966613549120 |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | CHƯA NỐI (thiếu `asa_adam_id`, `asa_org_id`) | — | — |
| **google_ads** — Google Ads (UAC) | ĐÃ KHAI | `config/google-ads-credentials.json` (gitignore) | `google_ads_accounts`=6047750482 |
| **meta_ads** — Meta Ads (Facebook / Instagram) | ĐÃ KHAI | `config/meta-credentials.json` | `campaign_name_substrings`=meup,_me_ |
| **tiktok_ads** — TikTok Ads (Marketing API) | ĐÃ KHAI | `config/tiktok-credentials.json` | `campaign_name_substrings`=meup,_me_ |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=6755175330<br>`play_package`=com.eup.meup |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | CHƯA NỐI (thiếu `singular_apps`) | — | — |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | ĐÃ KHAI | `config/sa-bigquery.json` | `ga4_dataset`=meup-bf64f.analytics_506099324<br>`ga4_property_id`=506099324<br>`ga4_billing_project`=meup-bf64f |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | ĐÃ KHAI | `.secrets/pbi_session_state.json` (gitignore)<br>`config/powerbi-credentials.json` | — |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | CHƯA NỐI (thiếu `admin_db_credentials`) | — | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | CHƯA NỐI (thiếu `admin_web_credentials`) | — | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product ME --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/ApiKey_LGB13PHE2EKJ.p8` — khoá .p8 của nhà apple-3
- **Chìa:** nhà Apple=apple-3 · keyId=LGB13PHE2EKJ · loại khoá=individual · vendorNumber=CHƯA khai
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-3 và appId=6755175330
- **Gọi:** python scripts/asc_pull.py --product ME   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product ME   (doanh thu / Developer Proceeds theo ngày)
- ⚠ thiếu vendorNumber ⇒ báo cáo Sales/proceeds theo ngày (asc_sales_reports_pull.py) — nhà này chưa khai vendorNumber: xin Leader lấy ở App Store Connect → Payments and Financial Reports rồi ghi vào config/asc-accounts.json

### play — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu)
- **Chìa:** `config/svc-handy-platform.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com · project_id=handy-platform-656
- **Gọi:** MCP play-console — tool ĐỌC nhận project=ME; tool GHI còn đòi expect_package=com.eup.meup + confirm:true
- **Gọi:** python scripts/play_gcs_pull.py --product ME --period <YYYY-MM>   (phễu store, cài đặt; thêm --include sales,earnings cho doanh thu)
- **Gọi:** python scripts/play_earnings_pull.py --product ME --period <YYYY-MM>   (doanh thu ròng theo nước người mua)

### google_ads — Google Ads (UAC)
- **Chìa:** `config/google-ads-credentials.json` — chìa dùng chung của danh mục — gitignore — chỉ máy được cấp có
- **Gọi:** python scripts/google_ads_pull.py --product ME --project ME --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gạn theo TÊN campaign — nhóm sản phẩm dùng chung tài khoản con dưới MCC; xem source-registry §4)
- **Gọi:** python scripts/google_ads_pull.py --product ME --by-app --preset campaign_daily --start YYYY-MM-DD --end YYYY-MM-DD   (gán campaign → sản phẩm theo app_id, KHÔNG theo tên — bắt buộc khi tài khoản chứa app của nhiều sản phẩm; mỗi sản phẩm một file, app ngoài danh mục vào Portfolio/)
- *Ghi chú sản phẩm (`_note_google_ads`):* Nối 29/10/2026 — đo bằng lệnh đọc: tài khoản con `Eup.Mytest` (604-775-0482, VND) dưới MCC dùng chung có 13 campaign mang mã ME (VN_Meup_and_*, VN_ME_and_*, US_ME_ios_*, US_ME_and_* …), đều PAUSED lúc đo. Ba tài khoản còn lại của MCC (Eup.Hanzii, Eup.Mazii, eUp_Art) 0 campaign ME. KHÔNG khai `google_ads_customer_id` …

### meta_ads — Meta Ads (Facebook / Instagram)
- **Chìa:** `config/meta-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_ad_account=act_275799364 · số ad_accounts token thấy=7
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều ad account; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để meta_ads_pull.py tự quét và lọc — đừng dò tay từng tài khoản
- **Gọi:** MCP meta-ads (mặc định chỉ-đọc) — truyền account_id
- **Gọi:** python scripts/meta_ads_pull.py --product ME
- *Ghi chú sản phẩm (`_note_meta`):* Meta + TikTok: DÙNG CHUNG tài khoản của eUp, KHÔNG khai `meta_ad_account`/`tiktok_advertiser_id` (luật ghi chú-thay-vì-khai cho tài khoản chung). Đo 29/10/2026: Meta `act_275799364` (Công ty Cổ phần Công nghệ eUp, VND, Asia/Ho_Chi_Minh) có 15 campaign mã ME, tổng chi 74.416.648 VND từ 25/03/2026 — đang chạy: …

### tiktok_ads — TikTok Ads (Marketing API)
- **Chìa:** `config/tiktok-credentials.json` — chìa dùng chung của danh mục
- **Chìa:** primary_advertiser_id=6997597981692133377 · số advertiser_ids token thấy=4
- **Phạm vi:** DÙNG CHUNG: một token thấy nhiều advertiser; campaign của sản phẩm nhận bằng MÃ SẢN PHẨM ở ô thứ hai của tên campaign (+ campaign_name_substrings, play_package — scripts/campaign_project_match.py). Để tiktok_ads_pull.py tự quét và lọc
- **Gọi:** MCP tiktok-ads — truyền advertiser_id
- **Gọi:** python scripts/tiktok_ads_pull.py --product ME

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product ME   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### ga4 — GA4 / BigQuery — hành vi trong app (funnel, retention, event)
- **Chìa:** `config/sa-bigquery.json` — chìa mặc định dùng chung
- **Chìa:** client_email=mazii-claude-playstore@mazii-mkt.iam.gserviceaccount.com · project_id=mazii-mkt
- **Phạm vi:** chìa BigQuery CHUNG (`config/sa-bigquery.json`) — chỉ đọc được dataset mà service account này đã được cấp quyền
- **Gọi:** python scripts/ga4_bq_query.py --product ME --dry-run   (luôn dry-run + --max-gb trước khi chạy thật)
- **Gọi:** python scripts/bq_extract.py --product ME   (nhu cầu định kỳ, khai ở config/bq_query_registry.json)
- **Gọi:** python scripts/fcm_send.py --product ME --validate-only   (push notification: dùng CHÍNH chìa này, chỉ chạy khi project đã cấp quyền firebase.messaging)
- ⚠ project_id của config/sa-bigquery.json là 'mazii-mkt' nhưng `ga4_billing_project`=meup-bf64f — truy vấn sẽ tính tiền vào dự án của chìa, không phải dự án đã khai (đã kiểm dry-run tạo job được ở dự án khai thì ghi `ga4_billing_cross_project` vào config/projects.json)
- *Ghi chú sản phẩm (`_note_ga4`):* Nối 29/10/2026 — Leader MKT cấp quyền cho service account `mazii-claude-playstore@mazii-mkt` (chìa chung `config/sa-bigquery.json`) trên project Firebase RIÊNG `meup-bf64f`. Đo bằng truy vấn thật: dataset `analytics_506099324` có 60 bảng events_* từ 30/08/2026 đến 28/10/2026 (đúng 60 ngày — có dấu hiệu tự xoá sau 60 …

### powerbi — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention)
- **Chìa:** `.secrets/pbi_session_state.json` — phiên đăng nhập Power BI của người dùng máy này — gitignore — chỉ máy được cấp có
- **Chìa:** `config/powerbi-credentials.json` — email/mật khẩu cho tự đăng nhập — chỉ có tác dụng khi đã điền giá trị thật
- **Gọi:** python scripts/powerbi_api_pull.py --product ME --start <YYYY-MM-DD> --end <YYYY-MM-DD>   (đường chuẩn, hạt NGÀY)
- **Gọi:** python scripts/powerbi_api_pkgmix.py --product ME --start … --end …   (cơ cấu gói bán)
- **Gọi:** python scripts/powerbi_api_productperf.py --product ME --start … --end …   (retention, engagement)

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product ME` hoặc `config/data_access.json`.
