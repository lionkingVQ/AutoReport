---
paths:
  - "products/*/Reports/UA/**"
  - "scripts/ua_monthly/**"
---

# Báo cáo THÁNG UA — khuôn KHOÁ CỨNG (HuongLNQ chốt 02–03/11/2026)

**Khi user yêu cầu "report tháng" / "báo cáo tháng" / "tổng kết tháng" cho UA: dùng ĐÚNG khuôn ở [`.claude/skills/_shared/ua-monthly-report/FORMAT.md`](../skills/_shared/ua-monthly-report/FORMAT.md)** — không hỏi lại cấu trúc, không dựng lại từ đầu, không thêm/bớt mục. Trang artifact khoá sẵn ở [`artifact-page.html`](../skills/_shared/ua-monthly-report/artifact-page.html); số tính bằng `scripts/ua_monthly/calc.py` và `charts.py`.

Tóm tắt (chi tiết và cột dữ liệu ở FORMAT.md):

1. **User Ads** — 6 số tổng (Spend, Install, CPI ads 3 network, CPI US, Revenue, Revenue US; `.md` thêm CPI tổng) → **chỉ US** từng network (Meta, TikTok, AppLovin, US 3 network: Spend · CPI · CPM · CTR · cr · Install, **số kỳ này + % so với kỳ trước**, không Hiển thị/Clicks/số kỳ trước; Revenue US ở dòng 3 network) → hình CPI US (cột dọc) + Spend US theo tuần với đường Revenue US → ngoài US **1 câu** → thác nước Install (Chi → CPM → CTR → cr; **không có chữ nhận xét sau bảng**).
2. **User Organic** — tổng → Android/iOS (chỉ dòng tổng) → **iOS** từng nguồn (GA4 + App Store Connect) → nguồn nào làm tăng/giảm. Không có phần Android chi tiết.
3. **User behavior in app** — 1 bảng US iOS và toàn app (11 chỉ số, số kỳ này + %, không số kỳ trước).
4. **Nhận xét và next action** — 3 nhận xét + 1 bảng next action gộp (chưa thực thi, chờ duyệt).

**Luật số:** thay đổi mọi chỉ số theo **% tương đối**, cấm "+xx điểm" (lỗi 02/11/2026: người yêu cầu không chấp nhận); nguyên nhân phải có **số lượng và %**; Install = số tổng (không SKAN); kiểm trạng thái camp qua MCP trước khi đề xuất; quyền đề xuất theo nhóm camp ở `ua-paid-report-structure.md`. Cổng máy: `report_lint.py` W23 (thiếu mục) và W24 (số liền "điểm").

Khung 5 mục (Tổng quan → … → Kết luận) và khung rút gọn trước đó đã **bị thay**; chỉ dùng lại khi HuongLNQ đòi đích danh.
