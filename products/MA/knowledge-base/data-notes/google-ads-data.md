# Data Notes — Google Ads (Mazii)

> **Cập nhật:** 26/06/2026 | **Nguồn:** phân tích Google Ads API account Eup.Mazii `637-038-7918` (Leader MKT - LuongTD)
> Đọc trước khi phân tích Google Ads / dùng file paid-ads google. Ghi rõ nguồn nào đúng, gotcha đo lường.

---

## Nguồn chuẩn vs nguồn lỗi
- **CHUẨN:** CSV trong `Raw Data/UA/Paid Ads/Google Ads/` (kéo trực tiếp từ Google Ads API). Dùng cho mọi số tuyệt đối (spend, install) và tỉ lệ.
- **`Raw Data/UA/Paid Ads/Cleaned/paid_ads_gg_cleaned.csv` — ĐÃ SỬA, dùng được cho số tuyệt đối** (verify 05/08/2026). Lịch sử: bản cũ (nguồn export tay) bị **nhân bản dòng ~7×** làm spend & install phồng ~7× (CPI/CTR/CR vẫn đúng vì tử-mẫu phồng đều), và chỉ tới 2026-03. Từ 22/07/2026 `clean_paid_ads.py` đã chuyển sang source từ folder API → hết nhân bản. Đối chiếu T7/2026: gg_cleaned 116.886.211 VND vs API `campaign_daily` 116.886.211 VND — **lệch 0,000%**.
- **`paid_ads_all_cleaned.csv` (file gộp 4 kênh — `filter_data.py paid_ads` đọc file này) — ĐÃ SỬA 05/08/2026.** Trước đó chỉ kênh gg là tươi; ASA/Meta dừng ở 31/03/2026, TikTok ở 16/03/2026 vì bộ gộp vẫn đọc export tay cũ ⇒ phân tích paid ads qua `filter_data` thấy 3 kênh này **chi tiêu = 0 từ T4/2026**. Nay cả 4 kênh đều source từ API pull (ASA quy đổi USD→VND theo tỷ giá ngày), và bộ gộp có **cổng độ tươi**: kênh nào tụt >7 ngày so với kênh mới nhất thì in cảnh báo + lệnh refresh, `--check` trả exit code khác 0.

## Gotcha đo lường (App campaign / UAC)
- **"conversions" = 100% "First open" = INSTALL thật** (category DOWNLOAD) → CPI = cost/install đúng nghĩa.
- **Install ~100% Android** (iOS chỉ ~67 toàn kỳ) → phân tích Android-only.
- **MA = 100% MULTI_CHANNEL (App campaign)** → Google KHÔNG mở keyword / search terms / tuổi-giới tính. Đòn bẩy: asset, tách-campaign, tCPA, budget, geo.
- **cost/conversions theo từng asset = Google PHÂN BỔ ước lượng** (nhiều asset chia 1 impression) → cộng cost-asset thô sẽ double-count (tổng asset_performance > tổng thật). CTR (click/impr) là chỉ số asset-level tin cậy nhất.
- Account `637` gom nhiều project (MA/MH/BK + phần mềm macOS) → **lọc project code MA** cho phân tích Mazii.

## Kéo Google Ads cho MỘT thị trường (ví dụ TW)
- **Lệnh:** `python scripts/google_ads_pull.py --product MA --preset <preset> --start YYYY-MM-DD --end YYYY-MM-DD --country TW`. Cắt theo nước bằng `--country` (đọc token đầu tên campaign — bắt được cả `TW_MA_…` lẫn `TW_com.mazii.dictionary_…`). `--project` lọc theo CHỦ campaign (mã sản phẩm hoặc tên gói), không theo nước — đừng dùng nó để cắt thị trường. Bản kéo có `--country` ghi vào thư mục con `Google Ads/_adhoc/`: đó không phải bản đầy đủ của sản phẩm, nên các bộ gộp/dashboard (chỉ đọc một cấp thư mục) không nhặt nhầm.
- **Preset hay dùng:** `campaign_daily` · `campaign_network_daily` (tách mạng SEARCH / CONTENT = Display / YOUTUBE / SEARCH_PARTNERS — để phân rã CPI theo mạng) · `geo_daily` · `device_daily` (chỉ MOBILE / TABLET / CONNECTED_TV, KHÔNG tách iOS và Android). `change_history` chỉ giữ 30 ngày gần nhất (trần cứng của API): cần biết ai đổi tCPA/ngân sách thì kéo sớm.
- **Sự thật về chi tiêu theo nước = `geo_daily`:** cột `geographicView.countryCriterionId`, Taiwan = `2158` (bảng mã đầy đủ ở `config/google_geo_targets.json`). Đối chiếu 28/10/2026 trên file MA tới 08/08/2026: T3–T7/2026 `geo_daily` (2158) và lọc `camp_country=TW` ra CÙNG số đến từng đồng (12,68 · 13,44 · 11,18 · 15,08 · 14,82 triệu VND) — trong các tháng đó chưa thấy campaign đặt tên không phải TW mà phân phối vào TW.
- **Account:** trong các file MA đã kéo (hai account `637-038-7918` và `604-775-0482`), chi tiêu TW từ 17/04/2025 trở đi nằm hết ở account Eup.Mazii `637-038-7918` (account này LẪN sản phẩm khác — vẫn lọc như trên). Trước đó có thêm campaign `TW_MA_KhaNV_FO` ở account `604-775-0482` (Eup.Mytest): 36,0 triệu VND, 01/01–16/04/2025 — muốn tổng TW cả 2025 phải kéo cả hai account (`--account 6047750482`); riêng account 637 ra 235,0 triệu VND cho 2025.
- **Mẫu CPI leo:** TW T4–T6/2026 — xem `insights/tw.md`, mục "CPI Google Ads TW T4–T6/2026".

## Method phân tích → `.claude/skills/ua-paid-ads-specialist/references/google-ads.md`
(network-split, text-creative theme, phân rã CPI=CPM÷(CTR×CVR), test creative-mệt-vs-mix-shift, tách-campaign để đo theme sạch).
