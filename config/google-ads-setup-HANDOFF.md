# Google Ads — Handoff kết nối & pull data

> **Loại:** Handoff / Setup state
> **Cập nhật:** 25/06/2026 | **Nguồn:** phiên Claude với Leader MKT - LuongTD (Claude + Codex)
> Trạng thái việc kết nối Google Ads để pull data về phân tích. Đọc file này khi tiếp tục setup.

---

## ✅ CẬP NHẬT 23/08/2026 — chìa này phủ CẢ DANH MỤC, không riêng một app

Kiểm bằng chính chìa đang có (`--list-accounts`): **quyền cấp MCC**. Cây tài khoản còn ENABLED:

| Tài khoản | Mã | Ghi chú |
|---|---|---|
| Eup Marketing (MCC) | 580-010-3674 | tài khoản quản lý |
| Eup.Hanzii | 431-825-2161 | nhiều sản phẩm |
| Eup.Mazii | 637-038-7918 | nhiều sản phẩm |
| Eup.Mytest | 604-775-0482 | nhiều sản phẩm |
| eUp_Art | 704-623-0935 | app ngoài danh mục |

Tài khoản CANCELED (Eup.HeyJapan, Eup.Todai, Eup.Jtrans, EUP_Voiky…) trả **0 dòng** cho cửa sổ 2025-06 → 2026-07 ⇒ lịch sử của chúng không đọc lại được qua API.

**Khai báo cũ chỉ có một `customer_id` là DI SẢN, không phải giới hạn quyền** — và nó đã làm 11 sản phẩm bị ghi nhầm là "chỉ nối Apple Search Ads". Đã sửa: `config/projects.json` (`google_ads_accounts`) + `config/paid_ads_engines.json` (`_google_ads_mcc`).

**Gán campaign → sản phẩm phải theo MÃ APP, không theo tên campaign.** Đo trên 2.566 campaign của 4 tài khoản: hàng trăm campaign đặt tên theo **tên gói** (`VN_com.eup.hanzii_…`), một sản phẩm mã `HKR` nhưng tên campaign ghi `HK`, nhiều campaign dùng `DIC/DICT/BRAND`. Lọc theo tên vừa bỏ sót vừa gán sai. Dùng chế độ mới:

```
python scripts/google_ads_pull.py --preset campaign_daily --account <id> \
    --start 2025-06-01 --end 2026-07-31 --by-app
```

`--by-app` đọc `campaign.app_campaign_setting.app_id` rồi khớp với `play_package` / `asc_app_id` / `asa_adam_id`, ghi **mỗi sản phẩm một file** vào `products/<MÃ>/Raw Data/UA/Paid Ads/Google Ads/`; app ngoài danh mục vào `Portfolio/Raw Data/UA/Paid Ads/Google Ads/…_other-apps_…`. Cột `app_store` trong file cho biết **Android hay iOS** (đáng tin hơn token nền tảng trong tên campaign, vốn trống ở phần lớn chi tiêu).

**Đã kéo về 23/08/2026** (4 bộ chỉ số × 4 tài khoản, cửa sổ 01/06/2025 → 31/07/2026): tổng **7.690 tr VND**, đối chiếu với bản quét cả tài khoản lệch **0,01%**. Android **6.981 tr** · iOS **315 tr** · app ngoài danh mục **394 tr**.

**Lưu ý đường ra:** bản script cũ ghi cứng `Raw Data/UA/Paid Ads/Google Ads` (bố cục một-sản-phẩm). Vì cả script nằm ngoài git nên không cổng nào bắt được — đã sửa để đi qua bộ giải phạm vi sản phẩm (`scripts/product.py`). Khi copy kit sang máy khác, **kiểm lại đường ra trước khi chạy**.

---

## Mục tiêu đã chốt
Pull **toàn bộ data Google Ads (read-only)** về để phân tích — **KHÔNG tạo/sửa ad**.

## ✅ TRẠNG THÁI 25/06/2026 — ĐÃ KẾT NỐI XONG qua OAuth (Google Ads API trực tiếp)

Đường BigQuery DTS bị chặn (project `mazii-mkt` chưa bật billing — DTS bắt buộc billing dù free tier). **Đã pivot sang gọi thẳng Google Ads API qua OAuth — KHÔNG cần billing.** Hiện chạy thông end-to-end.

**Đã có đủ (lưu local gitignore `config/google-ads-credentials.json`):** developer_token, OAuth client (Desktop, project mazii-mkt), refresh_token, login_customer_id = MCC `580-010-3674` (Eup Marketing), customer_id = `637-038-7918` (Eup.Mazii).

**API version đang dùng:** `v24` (v21–v24 OK; v20 trở xuống đã sunset → 404/UNSUPPORTED).

**Scripts:**
- `scripts/google_ads_oauth.py` — chạy 1 lần lấy refresh_token + auto-discover Customer ID. Chạy lại khi refresh_token mất/hết hạn.
- `scripts/google_ads_pull.py` — kéo data ra CSV, PRODUCT-AGNOSTIC. Presets: `campaign_daily` (mặc định), `geo_daily`, `device_daily`. `--list-accounts` để xem cây MCC.
  - Tự tách tên campaign (convention `country_project_platform_owner_date`) → cột `camp_country/camp_project/camp_platform/camp_date`. Filter qua THAM SỐ generic: `--project MA` (hoặc `MA,MH`), `--country JP,VN`, `--platform Android` — KHÔNG hardcode sản phẩm.
  - VD: `python scripts/google_ads_pull.py --preset campaign_daily --account 6370387918 --start 2025-01-01 --end 2026-06-25 --project MA`
  - Output: `Raw Data/UA/Paid Ads/Google Ads/google_ads_{preset}_{account}[_{filter}]_{start}_{end}.csv`

**Cây tài khoản dưới MCC Eup Marketing (580-010-3674):** ENABLED = Eup.Mazii `637-038-7918` (account Mazii), Eup.Hanzii `431-825-2161`, Eup.Mytest `604-775-0482`, eUp_Art `704-623-0935`. Còn lại CANCELED.

**⚠️ Account Eup.Mazii LẪN nhiều sản phẩm — phải lọc `--project MA` cho phân tích Mazii.** 4 nhóm (6 tháng đầu 2026): MA=Mazii (519,8tr), MH (57,4tr, KR/VN, owner chintq — sản phẩm khác, chờ xác nhận tên), BK (29,3tr, DE/VN, owner quyenvth — chờ xác nhận), macOS-apps STRI5 (21,7tr, US — quảng cáo phần mềm Mac, convention khác). **Project này chỉ phân tích MA** (chốt LuongTD 25/06).

**Data đã kéo (MA, full history 01/01/2025–25/06/2026):** campaign_daily / geo_daily / device_daily — tổng spend MA ≈ 1,8 tỷ VND, reconcile 3 file. Market lớn nhất JP > TW > ID > US > VN > KR. File trong `Raw Data/UA/Paid Ads/Google Ads/` (data — commit được, KHÁC creds gitignore).

**Chìa Google Ads gitignore — KHÔNG zero-setup cho team (chủ đích):** creds `config/google-ads-credentials.json` gitignore theo yêu cầu LuongTD (token tạo/sửa ad = tiêu tiền; không creds thì script vô dụng). Hai script `scripts/google_ads_{oauth,pull}.py` đã nằm trong git từ 15/09/2026 (bản 25/06/2026 của đoạn này từng ghi cả hai script gitignore). Khác mọi creds khác trong `config/` (Meta/TikTok/SA Play/Workspace) đều commit → zero-setup cho team; riêng chìa Google Ads chỉ sống trên máy được cấp. Máy khác muốn chạy: nhận creds out-of-band, hoặc tự dựng OAuth client riêng. Xoá creds → ngay máy LuongTD cũng không chạy.

> ⚠️ Tạo/sửa ad real-time vẫn cần thêm bước (đã có token + OAuth; chỉ cần mở scope ghi + dựng connector). Hiện scope mới là read-only (`adwords`).

## Khi mất quyền — Claude tự chạy lại OAuth

Pull Google Ads (`scripts/google_ads_pull.py`) từng hỏng vì HAI nguyên nhân KHÁC nhau. Cả hai làm pull dừng với dòng `BLOCKED_GADS: HTTP <mã>: …` — đọc mã HTTP và nội dung lỗi để biết dạng nào rồi mới xử (phần nhận diện cũng có ở `config/data_access.json`, nguồn `google_ads`, mục `traps`; dưới đây thêm cách gỡ). Chìa `config/google-ads-credentials.json` gitignore, chỉ có trên máy được cấp: máy không có chìa thì báo người cấp, không tự tạo.

- **Dạng 1 — HTTP 401, `TWO_STEP_VERIFICATION_NOT_ENROLLED`** (gặp ~13/07/2026). Google bắt buộc 2-Step Verification trên tài khoản đăng nhập. Token vẫn cấp được nên **chạy lại OAuth KHÔNG gỡ được dạng này** — đừng mất công. Chỉ gỡ bằng cách bật 2-Step Verification (google.com/landing/2step) trên ĐÚNG tài khoản Google đã nối với chìa; sau khi bật, pull chạy lại bình thường (từ 22/07/2026).
- **Dạng 2 — HTTP 400, `invalid_grant`** (gặp 04/08/2026). Refresh token hết hiệu lực hoặc bị thu hồi (app OAuth ở chế độ Testing thì token chỉ sống ~7 ngày). Đổi thử refresh_token lấy access token trực tiếp ở `https://oauth2.googleapis.com/token` mà cũng trả 400 `invalid_grant` là đúng dạng này (không in giá trị token ra màn hình hay log). Gỡ bằng đăng nhập đồng ý lại — Claude làm hết các bước dưới, trừ bấm Allow:

1. Chạy nền: `python -u scripts/google_ads_oauth.py --port 8899`. **`-u` là cờ của Python (đặt trước tên script) và bắt buộc** — thiếu thì dòng URL bị giữ trong bộ đệm, đọc không ra. Cổng cố định 8899 để biết khi nào xong. Script còn có `--no-browser` nếu không muốn nó tự mở trình duyệt.
2. Đọc URL ở dòng `Open this URL to authorize Google Ads access:` trong file output của tiến trình nền, rồi mở cho người dùng bằng PowerShell `Start-Process "<URL>"`. **Không dùng `cmd /c start`**: URL chứa ký tự `&`, cmd cắt thành lệnh khác.
3. Kiểm trình duyệt đã mở: `Get-Process | Where-Object { $_.MainWindowTitle -ne '' -and $_.ProcessName -match 'chrome|msedge|brave|firefox' }`.
4. Người dùng (tài khoản Google có quyền ở MCC, đã bật 2-Step như Dạng 1) chọn tài khoản và bấm **Allow** — bước duy nhất ngoài tầm Claude. Script tự ghi refresh_token mới vào `config/google-ads-credentials.json` rồi in `Saved refresh_token to …` kèm cây tài khoản; theo dõi tới khi dòng đó xuất hiện (cổng 8899 đóng).
5. **Link hết hạn sau ~1 giờ.** Người dùng chưa bấm kịp → tắt tiến trình cũ (đang giữ cổng 8899) rồi chạy lại từ bước 1 để lấy link mới; không dùng lại link cũ.
6. Xong → chạy lại đúng lệnh pull vừa lỗi (lệnh theo sản phẩm: `python scripts/data_access.py --product <MÃ> --source google_ads`).

Nguồn: ghi chú phiên 04/08/2026 — thủ tục dạng 2 đã chạy thật ngày đó (cấp lại token xong, pull chạy lại cùng ngày; khớp các file `google_ads_*_2026-08-04.csv` trong `products/MA/Raw Data/UA/Paid Ads/Google Ads/`); mốc dạng 1 chưa kiểm lại bằng nhật ký lượt kéo.

---

## (Lưu trữ) Đường từng cân nhắc: BigQuery Data Transfer Service (DTS) — BỎ vì kẹt billing
Thay vì gọi Google Ads API trực tiếp, dùng **BigQuery Data Transfer Service** để Google tự đổ toàn bộ report data của Google Ads vào BigQuery.

**Vì sao chọn DTS (cho nhu cầu read-only):**
- **Không cần developer token, không cần OAuth client, không cần dựng connector** (chỉ đường API trực tiếp / tạo ad mới cần).
- Tận dụng **BigQuery + SA sẵn có** (`mazii-claude-playstore@mazii-mkt.iam.gserviceaccount.com`, project `mazii-mkt`).
- **Chi phí ~$0:** transfer miễn phí; data nhỏ nằm trong free tier (10 GB storage + 1 TB query/tháng).
- Auth bằng **service account** → không vướng yêu cầu 2-Step Verification (đường user OAuth từ 05/2026 bắt buộc 2SV).
- Hạn chế: data cập nhật tối đa **1 lần/24h** (đủ cho phân tích).

**Read-only đọc được gì (qua DTS vào BigQuery):**
- Cấu trúc: campaign, ad group, ad, asset (tiêu đề/mô tả/ảnh/video), keyword, budget, bidding strategy, targeting (location/language/audience).
- Hiệu suất/ngày: impressions, clicks, cost (spend), conversions, conversion value, CTR, avg CPC, CPM, conversion rate, cost/conversion, video views.
- Phân rã: geo, device, network (Search/Display/YouTube/Discover), thời gian, audience segment, age/gender.
- App campaign: installs + in-app actions (nếu có conversion tracking).
- Không có: tạo/sửa ad, đổi budget/bid; thông tin thanh toán chi tiết bị giới hạn.

## ĐANG CHỜ — 3 việc của LuongTD (admin MCC)
1. **ads.google.com (MCC) → Admin → Access and security** → mời `mazii-claude-playstore@mazii-mkt.iam.gserviceaccount.com` quyền **Read only** (mời cấp MCC để kéo hết account con).
2. **console.cloud.google.com (project `mazii-mkt`) → APIs & Services → Library** → bật **BigQuery Data Transfer API**.
3. Cung cấp **Customer ID** (hoặc **MCC ID** nếu lấy tất cả account dưới MCC).

## Sau khi có 3 thứ trên — việc Claude tự làm
- Tạo transfer config + dataset trong BigQuery (qua SA `sa-bigquery.json` nếu đủ quyền; thiếu quyền thì chỉ đúng 1 ô user bấm).
- Verify data về → query/pull toàn bộ ra phân tích UA/paid ads (CPI, ROAS, channel mix, bóc geo/device/ngôn ngữ, đối chiếu organic).

## Developer token (đã nhận, để dành)
- Đã nhận developer token Google Ads, lưu **local** tại `config/google-ads-credentials.json` (**đã gitignore — KHÔNG đẩy lên git** vì là secret tạo-ads-tiêu-tiền, và đường DTS read-only không cần tới).
- **Chỉ cần** nếu sau này muốn **tạo/sửa ad real-time qua Google Ads API**. Khi đó cần thêm: OAuth client (client_id/secret) hoặc SA + domain-wide delegation, Customer ID, và **dựng connector** (Codex), theo pattern Meta/TikTok.
- LuongTD chưa chốt giữ hay xoá token này.

## Tham chiếu
- Đường API trực tiếp (nếu sau cần write): developer token (có) + OAuth client + Customer ID + connector. OAuth nhẹ hơn SA-delegation.
- Project GCP nên dùng cho Google Ads: `mazii-marketing` (OAuth client) hoặc `mazii-mkt` (đã có BigQuery cho DTS).
