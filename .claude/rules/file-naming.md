---
paths:
  - "Reports/**"
  - "products/*/Reports/**"
  - "Audited/**"
  - "products/*/Audited/**"
---

# File Naming Conventions

> Path-scoped rule — tự nạp khi Claude đụng file khớp glob (đã probe xác nhận). Tách từ CLAUDE.md để giữ core gọn; hiệu lực rule không đổi.

---

## File Naming Conventions

| Loại | Pattern | Ví dụ |
|------|---------|-------|
| Report | `Reports/[Dept]/[country]_[dept]_[platform]_[report-date]_[report-name]_[period].md` | `Reports/ASO/jp/2025/jp_aso_all_20260405_audit_2025-Q3-Q4.md` |
| Audit data | `audit_[platform]_[product]_[market].csv` | `audit_instagram_mazii_en.csv` |
| Raw export (Social) | `[PROJECT]_[MARKET]_[PLATFORM]Page_[product+market]_[period].csv` | `MA_VN_FBPage_MaziiVN_2025032026.csv  *(ví dụ — `MA` là mã dự án hiện tại)*` |
| ASO iOS (ASC) | `[Metric]_iOS_[Source]_[period].csv` | `ProductPageView_iOS_StoreSearch_2025_Q1-2026.csv` |
| ASO Android (Play Console) | `PPV+Install_Adr_[Dimension]_[Value]_[Daily\|Total]_[period].csv` | `PPV+Install_Adr_KW_JP_Daily_2025_Q1-2026.csv` |

**Giải thích các field (Report):**

| Field | Giá trị | Ghi chú |
|-------|---------|---------|
| country | Mã thị trường khai trong `config/markets.json` (viết thường), cộng `en`, `global`, `all`, hoặc ghép 2 market bằng gạch ngang (`id-tw`, `tw-vn`) | `en` = English global, `global`/`all` = đa thị trường. Cổng `report_lint` đọc danh sách mã thẳng từ sổ khai (kể cả thị trường đang khảo sát) — mở thị trường mới là thêm một dòng trong sổ, KHÔNG sửa cổng |
| dept | `aso`, `ua`, `social`, `brand`, `business`, `competitors`, `research`, `booking`, `campaigns` | Trùng với tên folder trong `Reports/` |
| platform | `playstore`, `appstore`, `ios`, `android`, `facebook`, `instagram`, `tiktok`, `googleads`, `asa`, `reddit`, `community`, `inapp`, `personas`, `all` | `all` = đa nền tảng |
| report-date | `YYYYMMDD` | Ngày viết report (không phải ngày data) |
| report-name | hyphen-separated | Tên mô tả nội dung: `audit`, `health-review`, `analysis`, `diagnostic`... |
| period | `2026-03`, `2026-Q1`, `2025`, `2025-07_2026-03` | Tháng / quý / năm / range. Bỏ qua nếu không có period cụ thể |
