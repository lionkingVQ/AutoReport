---
paths:
  - "products/*/Reports/UA/**"
---

# Khung báo cáo Paid Ads (ngày / tuần / tháng) — người yêu cầu đã chốt, KHÔNG hỏi lại

> Ghi 02/11/2026 theo yêu cầu User Acquisition - HuongLNQ ("tôi không muốn nhắc lại cấu trúc mỗi lần"). Mẫu gốc: `products/AA/Reports/UA/all/2026/10/all_ua_all_20261030_paid-3-network-weekly-summary_2026-10-22_2026-10-28.md`; bản tháng: báo cáo tháng 10 của AA (all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10, chưa đẩy lên repo, đang ở máy HuongLNQ).

**Thứ tự khối:** Header → `## 0. Chốt` → `## Giới hạn dữ liệu cần đọc trước` → `## 1. Tổng quan` (bảng Tổng 3 network; bảng Doanh thu + User) → `## 2. Chi tiết` (2.1 so sánh theo network: **tổng network → theo thị trường → theo campaign**, mỗi dòng 3 hàng kỳ trước / kỳ này / Δ, cột Spend · Hiển thị · CPM · CTR · Clicks · cvr · ipm · Install · CPI; + diễn biến theo ngày/tuần; 2.2 Vấn đề; 2.3 Đề xuất chưa thực thi, chia (a) campaign (b) creative) → `## 3. Tổng kết` → `Note`.

**Phân tích đi từ số tổng xuống từng thị trường**, rồi mới tới campaign. Báo cáo tháng: User tổng → User Ads / User Organic → từng chỉ số (Spend, CPM, CTR, cvr, CPI) giải thích tăng/giảm, theo thị trường; thêm khối chất lượng người dùng (retention D1/D3, event/user, session/user, thời lượng/user) có chart đường theo ngày + đường trung bình + trung bình trượt 7 ngày, 8 tuần, tô ngày cuối tuần.

**Kỳ tháng = tháng đủ (01–cuối tháng) so tháng liền trước**, không cắt theo nguồn nào thiếu.

**Nguồn thiếu → lấy từ nguồn gốc, không bỏ khối:** Business Metrics thiếu/cụt thì dựng lại User = GA4 BigQuery `first_open` (truy vấn khai ở `config/bq_query_registry.json`, chạy `scripts/bq_extract.py`), Re = App Store Connect + Google Play, chi = API từng network; GA4/Firebase không đủ (bảng AA chỉ giữ 60 ngày) thì dùng Power BI `Product Performance Metrics` hoặc DB admin (`scripts/admin_db_query.py`, `admin_purchases_pull.py`) rồi ghi nguồn + độ phủ trong "Giới hạn dữ liệu".

**Preflight bắt buộc trước khi cộng số:** kiểm dòng trùng của `paid_ads_<MÃ>_fb_cleaned.csv` (cùng ad hai tên camp, nền tảng trống vs iOS) — sự cố 02/11/2026; đối chiếu chi các network với `ME Ads Install` theo ngày; kiểm ngày cuối của Business Metrics (ngày cụt làm `User tổng` ra thấp, `User Organic` âm).

**Install = SỐ TỔNG, KHÔNG lấy số SKAN (HuongLNQ yêu cầu 02/11/2026, áp cho MỌI report Paid Ads ngày/tuần/tháng/danh mục, mọi sản phẩm).** Đọc Install của network từ cột tổng: spine TikTok `paid_ads_<MÃ>_tiktok_cleaned.csv` cột `conversion` ĐÃ gồm SKAdNetwork (`tiktok_ads_pull.py` cộng sẵn: conversion + skan_app_install); `skan_install` chỉ là phần nhớ để truy vết — KHÔNG cộng thêm, không đưa thành cột/dòng riêng trong report. Lỗi thật 02/11/2026: báo cáo tháng 10 AA cộng `conversion + skan_install` nên TikTok T10 dư 185 Install (1.162 thay vì 977), kéo CPI gộp lệch −55,0% thay vì −51,7%; đã sửa. Kiểm máy được: trong spine `conversion >= skan_install` ở mọi dòng — nếu code có `+ skan` lên cột `conversion` là sai.

**Cổng máy:** `scripts/report_lint.py` check **W22** (cấu hình `install_total_only` ở `config/report_lint.json`) cảnh báo mọi dòng trong `Reports/UA/**` nhắc `SKAN` / `SKAdNetwork` — viết lại thành "số tổng của network", không giải thích hay tính lại CPI bằng số SKAN. Prompt báo cáo ngày/tuần (`scripts/meta_claude_daily_report.py`) đã khoá cùng luật.

**Báo cáo THÁNG:** khuôn KHOÁ CỨNG ở `.claude/skills/_shared/ua-monthly-report/FORMAT.md` (4 mục: User Ads → User Organic → User behavior in app → Nhận xét và next action; chốt 02–03/11/2026, thay khung 5 mục).

**Kiểm trạng thái camp TRƯỚC khi đề xuất (HuongLNQ yêu cầu 02/11/2026, áp cho mọi report Paid Ads/UA):** tại thời điểm viết báo cáo, hiện chỉ chạy camp **US**; mọi camp nhắm thị trường khác US đã dừng. Quy trình bắt buộc: (1) kiểm trạng thái hiện tại qua MCP — Meta `meta_list_campaigns` (lọc `ACTIVE`), TikTok `tiktok_list_campaigns` (`operation_status` ENABLE/DISABLE), AppLovin theo chi tiêu 3 ngày gần nhất (không có MCP), Google/ASA theo dữ liệu lưu (ghi rõ nếu thiếu chìa); (2) đưa bảng "Đang chạy / Đã tắt" vào báo cáo; (3) đề xuất chỉ cho camp đang chạy (giữ, giảm, tắt, đổi creative); camp đã tắt chỉ ra dưới dạng **điều kiện bật lại**, không viết "dừng"/"tắt" cho camp đã dừng; số lịch sử của camp đã tắt dùng làm bằng chứng, không làm đối tượng hành động. Lỗi thật 02/11/2026: báo cáo tháng 10 AA đề xuất "dừng TikTok AU/CA" và "giữ camp 12/10, 20/10, 22/10" trong khi các camp đó đã DISABLE.

**Đối chiếu chi với Power BI (HuongLNQ yêu cầu 02/11/2026):** báo cáo tháng/tuần phải có bảng chi theo kỳ so với cột `ME Ads Install` của Business Metrics (Power BI) và nêu **tổng chi tất cả kênh** (3 network + ASA + Google), không chỉ 3 network — T10/2026 chi 3 network +42,1% nhưng tất cả kênh −3,6% vì tháng 9 còn ASA 25,22 triệu và Google 8,73 triệu VND. Quy tắc đã đo: `ME Ads Install` của Power BI = Meta + TikTok (install) + Google + ASA, **không có AppLovin** (từ 14/10 chênh đúng bằng chi AppLovin theo ngày); khớp từng ngày < 0,1% khi đã bỏ dòng Meta trùng. Không kéo được Power BI mới (thiếu phiên) thì dùng bản đã lưu và ghi đến ngày nào.

**Quyền đề xuất theo nhóm camp (mục 2.3, HuongLNQ chốt 03/11/2026):** AppLovin: creative và cách giảm CPI/CPM, tăng ngân sách khi số tốt, giảm chỉ khi ngân sách đang > $10/ngày (sàn nền tảng); camp `_anhdm_` (Meta) chỉ tăng/giảm ngân sách + bật/tắt; camp còn lại thêm cải thiện creative; Meta `_claude_` theo mục 4. Canonical: `.claude/skills/ua-paid-ads-specialist/SKILL.md`.

**Báo cáo NGÀY/TUẦN có mục 4 "Camp do Claude lên" (người yêu cầu chốt 02/11/2026):** sau `## 3. Tổng kết` thêm `## 4. Camp do Claude lên` — bảng camp → ad set → ad của camp tên chứa `_claude_` + "Action tiếp theo" cụ thể (đối tượng · hành động bật/tắt/tăng ngân sách bao nhiêu · chỉ số vượt ngưỡng · kiểm lại khi nào). Luật tạo camp + ngưỡng: `.claude/rules/meta-camp-create.md`.
