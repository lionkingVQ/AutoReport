# Bản xuất Power BI thô — 10/08/2026

> **Cập nhật:** 23/08/2026 | **Nguồn:** Power BI BusMetrics, xuất tay ngày 10/08/2026
> Giữ NGUYÊN tên file lúc xuất (không đổi tên) theo lệ thư mục `_source/`. Đây là bản thô, chưa land/normalize.

---

| File | Độ hạt | Cột |
|---|---|---|
| `data busmetric 1-8-T8-2026.xlsx` | Android, **theo ngày** 01–08/08/2026 | Date · Re · IAP · Admob · Mobile · Web · Số đơn · ARPU · ARPPU · %CR_Tổng · %CR_NU · %CR_FO |
| `data busmetrics 1-8-T8-2026 ios.xlsx` | iOS, **theo ngày** 01–08/08/2026 | như trên |
| `Date Range 1-8-T8-2026.xlsx` | Android, **theo SKU**, gộp cả kỳ 01–08/08/2026 | Project · Sku · Total Revenue · Order Number · Renew Revenue · Renew Order · Renew/Total Order · Refund Revenue · Refund Order |
| `Date Range 1-8-T8-2026 ios.xlsx` | iOS, theo SKU, kỳ 01–08/08/2026 | như trên |
| `Date Range 24-31-T7-2026.xlsx` | Android, theo SKU, kỳ 24–31/07/2026 | như trên |
| `Date Range 24-31-T7-2026 ios.xlsx` | iOS, theo SKU, kỳ 24–31/07/2026 | như trên |
| `Compare Date 1-8-T8-2025.xlsx` | Android, theo SKU, kỳ **01–08/08/2025** (ô so sánh cùng kỳ năm trước) | như trên |
| `Compare Date 1-8-T8-2026 ios.xlsx` | iOS, theo SKU — tên file ghi 2026 nhưng đây là ô "Compare Date" của báo cáo; **kỳ chưa xác định chắc**, kiểm lại trong file trước khi dùng làm gốc so sánh | như trên |

## Lưu ý

1. **KHÔNG trùng** với `2026/MA_busMetrics_pbiauto_2026-08-01_2026-08-08.xlsx`: bản pbiauto gộp theo Month_Year × Country × Platform, bản này theo NGÀY và tách sẵn Android/iOS, có thêm ARPPU + %CR_FO nhưng không có chia theo thị trường.
2. Hai file `Compare Date …` lấy từ ô so sánh của báo cáo Power BI — đọc kỹ kỳ bên trong file, đừng suy kỳ từ tên file.
3. Trước 23/08/2026 tám file này nằm ở gốc repo. Đã chuyển về đây, nội dung giữ nguyên byte.
