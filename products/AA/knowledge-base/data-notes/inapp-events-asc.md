# Data notes — In-App Event của AA trên App Store Connect

> **Cập nhật:** 28/10/2026 | **Nguồn:** `scripts/asc_inapp_events_pull.py` và `scripts/asc_inapp_events_perf_pull.py` chạy 24/10/2026; báo cáo ASO 26/09/2026 §3.6 (R7) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần danh sách / ảnh / hiệu suất In-App Event (IAE) của AA, hoặc sắp đề xuất event mới.

---

## Kéo danh sách event và ảnh

- Lệnh: `PROJECT_CODE=AA python scripts/asc_inapp_events_pull.py [--since YYYY-MM-DD] [--dry-run]`. Chỉ đọc, dùng chìa nhà Apple `apple-4` (khai ở `asc_account` của AA trong `config/projects.json`).
- Ra `products/AA/product-info/asc-inapp-events/`: `events.json`, `events.csv`, `images/<eventId>/<locale>/`, `manifest.json`.
- Đo 24/10/2026: 60 event trên ASC (từ 10/05/2025), 38 event chạm cửa sổ 12 tháng.
- Lượt kéo đầy đủ mất khoảng 10 phút (liệt kê event chậm ~5 phút, tải ~80 ảnh PNG 1–2 MB) → chạy nền.
- Vì sao có script riêng: MCP `app-store-connect` không có công cụ đọc IAE, và `scripts/asc_inapp_event.py` chỉ TẠO bản nháp bằng chìa individual, không thấy app AA.
- Trang xem ảnh: `products/AA/Reports/Visual/all_visual_aso_202610_inapp-events-gallery_2025-10_2026-10.html`.

## Hiệu suất từng event

**Loại:** Observation | **Độ tin:** 🟡 Likely

- Lệnh: `PROJECT_CODE=AA python scripts/asc_inapp_events_perf_pull.py` (Analytics Reports API, báo cáo ONGOING "App Store Discovery and Engagement Detailed", dòng `Page Type = In-app event`).
- **Chỉ có từ 09/2026:** yêu cầu ONGOING được lập khoảng 22/09/2026, không có lịch sử trước đó.
- **Bẫy cộng trùng:** dòng DAILY lặp qua 2–3 instance (cửa sổ cuốn 3 ngày), cộng thô sẽ nhân đôi hoặc ba. Phải lấy `ProcessingDate` mới nhất của từng khoá (Page Title, Date, Event, Engagement Type, Source, Territory…). Không cộng DAILY với MONTHLY.
- **Apple ẩn ô dưới 5:** Page view / Get / Open gần như trống; event tháng 09/2026 chỉ có 110–237 Impression/ngày.
- **Hệ quả hành động:** chưa có số liệu đủ để nói event nào "hiệu quả"; chỉ dùng được Impression theo ngày.

## Luật nội bộ ảnh hưởng event

- Báo cáo ASO 26/09/2026 §3.6 (R7) cấm đổi chữ/ảnh US nhìn thấy trong 19/10–15/11/2026 (cửa sổ đo Comp). Thẻ event nằm trên trang sản phẩm mặc định nên mặc định coi là bị khoá cho đến khi UA/Leader xác nhận.
- Đề xuất event T11/2026: `products/AA/Reports/UA/us/2026/10/us_aso_appstore_20261024_inapp-events-proposal_2026-11.md`.
- Event Christmas 2026: đã dừng, xem `products/AA/knowledge-base/product/inapp-events-christmas-2026.md`.
