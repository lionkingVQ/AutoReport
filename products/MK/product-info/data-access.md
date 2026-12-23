# Thẻ truy cập dữ liệu — MK · Mazii Kanji

> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi `python scripts/data_access.py --product MK --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.
> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy (chìa có/không, data tới ngày nào): `python scripts/data_access.py --product MK`.
> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. **Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào `config/projects.json` rồi chạy lại lệnh `--write`.

| Nguồn | Khai báo | Chìa | ID |
|---|---|---|---|
| **asc** — App Store Connect — ASO, review, analytics, doanh thu iOS | ĐÃ KHAI | `config/AuthKey_GU2LH86M24.p8` | `asc_app_id`=6748006251<br>`asc_account`=apple-1 |
| **play** — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu) | ĐÃ KHAI | `config/svc-handy-platform.json` | `play_package`=com.mazii.kanji<br>`gcs_bucket`=pubsite_prod_rev_12831724581725512455 |
| **asa** — Apple Search Ads (Apple Ads) — chi phí, từ khoá, impression share | KHÔNG ÁP DỤNG | — | `asa_org_id`=173550<br>`asa_adam_id`=6748006251 |
| **google_ads** — Google Ads (UAC) | KHÔNG ÁP DỤNG | — | — |
| **meta_ads** — Meta Ads (Facebook / Instagram) | KHÔNG ÁP DỤNG | — | — |
| **tiktok_ads** — TikTok Ads (Marketing API) | KHÔNG ÁP DỤNG | — | — |
| **applovin** — AppLovin — chi phí / creative quảng cáo | ĐÃ KHAI | `config/applovin-credentials.json` | `asc_app_id`=6748006251<br>`play_package`=com.mazii.kanji |
| **singular** — Singular — đo lường cài đặt (MMP): cài đặt theo nguồn, doanh thu cohort | CHƯA NỐI (thiếu `singular_apps`) | — | — |
| **ga4** — GA4 / BigQuery — hành vi trong app (funnel, retention, event) | KHÔNG ÁP DỤNG | — | — |
| **powerbi** — Power BI — Business Metrics (doanh thu, chi phí, cơ cấu gói, retention) | KHÔNG ÁP DỤNG | — | — |
| **admin_db** — DB admin nội bộ của sản phẩm (MySQL, chỉ đọc) | CHƯA NỐI (thiếu `admin_db_credentials`) | — | — |
| **admin_web** — Web admin nội bộ của sản phẩm — danh sách đơn mua gần realtime (đăng nhập form, chỉ đọc) | CHƯA NỐI (thiếu `admin_web_credentials`) | — | — |
| **workspace** — Google Sheets / Docs / Drive / Calendar (MCP google-workspace) | ĐÃ KHAI | `config/sa-workspace.json` | — |
| **report_dailies** — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies) | ĐÃ KHAI | — | — |

> **KHÔNG ÁP DỤNG:** Bật 21/08/2026. Hiện chỉ có phễu cửa hàng Play (GCS) + định danh iOS; CHƯA nối doanh thu, chưa có paid ads riêng, chưa khai markets (bản xuất Play chỉ ghi nhận ID — các thị trường khác dưới ngưỡng 50 lượt xem/ngày nên bị dồn vào nhãn Other). Vì vậy mọi phân …

## Chi tiết từng nguồn đã khai

*Bẫy chung của từng nguồn (không lặp ở đây): `python scripts/data_access.py --product MK --source <khoá>`.*

### asc — App Store Connect — ASO, review, analytics, doanh thu iOS
- **Chìa:** `config/AuthKey_GU2LH86M24.p8` — khoá .p8 của nhà apple-1
- **Chìa:** nhà Apple=apple-1 · keyId=GU2LH86M24 · loại khoá=team · issuerId=69a6de84-5077-47e3-e053-5b8c7c11a4d1 · vendorNumber=CHƯA khai
- **Gọi:** MCP app-store-connect — luôn truyền account=apple-1 và appId=6748006251
- **Gọi:** python scripts/asc_pull.py --product MK   (ASO, review, analytics)
- **Gọi:** python scripts/asc_sales_reports_pull.py --product MK   (doanh thu / Developer Proceeds theo ngày)
- ⚠ thiếu vendorNumber ⇒ báo cáo Sales/proceeds theo ngày (asc_sales_reports_pull.py) — nhà này chưa khai vendorNumber: xin Leader lấy ở App Store Connect → Payments and Financial Reports rồi ghi vào config/asc-accounts.json

### play — Google Play — Console (ASO, cài đặt) + kho báo cáo GCS (phễu store, doanh thu)
- **Chìa:** `config/svc-handy-platform.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=tool-update-gia-taogoi@handy-platform-656.iam.gserviceaccount.com · project_id=handy-platform-656
- **Gọi:** MCP play-console — tool ĐỌC nhận project=MK; tool GHI còn đòi expect_package=com.mazii.kanji + confirm:true
- **Gọi:** python scripts/play_gcs_pull.py --product MK --period <YYYY-MM>   (phễu store, cài đặt; thêm --include sales,earnings cho doanh thu)
- **Gọi:** python scripts/play_earnings_pull.py --product MK --period <YYYY-MM>   (doanh thu ròng theo nước người mua)

### applovin — AppLovin — chi phí / creative quảng cáo
- **Chìa:** `config/applovin-credentials.json` — chìa dùng chung của danh mục
- **Gọi:** python scripts/applovin_pull.py --product MK   (app tự lấy từ asc_app_id + play_package, không khai thêm)

### workspace — Google Sheets / Docs / Drive / Calendar (MCP google-workspace)
- **Chìa:** `config/sa-workspace.json` — chìa dùng chung của danh mục
- **Chìa:** client_email=mazii-team-bot@mazii-marketing.iam.gserviceaccount.com
- **Gọi:** MCP google-workspace — sheets_read/write/append, docs_read/append, drive_list/search, calendar_*
- **Gọi:** python scripts/drive_pull.py   (tải file Drive; không theo sản phẩm)

### report_dailies — Hệ thống nội bộ của công ty — task, worklog, tài liệu sản phẩm, doanh thu (MCP report-dailies)
- **Chìa:** biến môi trường REPORT_DAILIES_TOKEN
- **Gọi:** MCP report-dailies — docs_search / docs_get_page, get_revenue_by_product, list_tasks …

## Ngoài các nguồn trên

- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: xem cuối bản in của `python scripts/data_access.py --product MK` hoặc `config/data_access.json`.
