# Data Notes — Phạm vi doanh thu & chi phí của 4You (4U)

> **Loại:** Data Notes
> **Cập nhật:** 14/09/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD | **Nguồn:** `products/4U/Raw Data/Business Metrics/` kỳ 2026-08, đo bằng chính file trên đĩa ngày 14/09/2026; số gốc kéo từ report Power BI dùng chung của nhóm bốn sản phẩm (khoá `busmetrics_4e` trong `config/powerbi_models.json`), lọc `project = 4You`.
> Đây là phía TRI THỨC của hợp đồng so ngang danh mục; phía khai báo là `config/projects.json` → `projects.4U.metrics_contract`. Cổng V9 của `scripts/products_lint.py` đối chiếu hai bên qua dòng máy-đọc bên dưới và CHẶN khi lệch.

---

## Hợp đồng so ngang — dòng máy-đọc

> `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> Đổi một trong bốn giá trị thì phải đổi CẢ dòng này và khối `metrics_contract` trong `config/projects.json`. Lệch một bên là bảng danh mục và báo cáo riêng của sản phẩm ra hai con số, cái nào cũng đúng theo nguồn của nó, và không ai thấy bằng mắt.

## `revenue_scope=all` — bốn cấu phần, không giấu cấu phần nào

| Cấu phần | Là gì | 4U kỳ 2026-08 (VND) |
|---|---|---:|
| **IAP** | doanh thu mua trong ứng dụng, thanh toán qua App Store / Google Play | 245.117.823 |
| **Admob** | doanh thu quảng cáo Admob hiển thị trong ứng dụng | 14.318.948 |
| **Mobile** | doanh thu chuyển khoản ghi nhận trên nền tảng di động | *không ô nào có số* |
| **Web** | doanh thu từ website | 376.591.000 |
| **Tổng bốn cấu phần** | phạm vi `all` cộng đúng bốn cột trên | **636.027.771** |
| Cột `Re` của nguồn | dùng để đối chiếu, KHÔNG dùng để cộng | 636.027.771 |

Bốn cấu phần cộng lại khớp cột `Re` từng đồng (lệch 0,00 VND).

**Cột `Transfer` = cột `Web`.** Report nguồn chỉ có một đo `Purchase` cho doanh thu chuyển khoản và nó nằm trọn ở nền tảng WEB; bộ kéo ghi cùng giá trị vào cả hai cột, còn `Mobile` để TRỐNG. **Cộng cả `Transfer` lẫn `Web` vào một tổng là nhân đôi.** Chi tiết cơ chế: `products/4E/knowledge-base/data-notes/revenue-scope.md` (cùng một report nguồn).

## `cost_scope=all` — bảy khoản

| Khoản chi | Nguồn khai ở hạt nào | 4U kỳ 2026-08 (VND) |
|---|---|---:|
| **ME Ads Install** | sản phẩm × nền tảng × thị trường | 268.264.608 |
| **ME Ads Non-Install** | sản phẩm × nền tảng × thị trường | 4.606.869 |
| **Thuế** | sản phẩm × nền tảng × thị trường | 14.783.983 |
| **ME Booking** | sản phẩm × thị trường | 21.277.777 |
| **ME Branding** | sản phẩm × thị trường | 30.944.444 |
| **ME Tool** | sản phẩm × thị trường | *không ô nào có số* |
| **Lương NS** | sản phẩm × thị trường | 25.661.332 |
| **Tổng bảy khoản** | phạm vi `all` | **365.539.013** |
| Me/Re kỳ 2026-08 | 365.539.013 / 636.027.771 | **57,47%** |

`Lương NS` lấy từ đo `Luong MKT` của report nguồn, KHÔNG lấy `Luong PE` — cùng quy ước với 4E, lý do ghi ở file revenue-scope của sản phẩm đó.

## Ba điều phải biết trước khi đọc số 4You

1. **Đây là sản phẩm ĐANG TĂNG RẤT NHANH, đừng đọc trung bình cả kỳ.** Doanh thu theo tháng: 01/2026 535.482 → 02/2026 427.617 → 03/2026 501.971 → 04/2026 8.301.301 → 05/2026 75.519.686 → 06/2026 198.531.318 → 07/2026 549.205.684 → 08/2026 636.027.771 → 09/2026 (tới 13/09) 303.702.760. Ba tháng đầu gần như bằng 0 rồi nhân hơn 1.000 lần trong năm tháng. Mọi phép trung bình cả kỳ, mọi so sánh liền kỳ theo % đều méo — chọn cửa sổ từ 05/2026 trở đi khi cần một mặt bằng ổn định.
2. **Ba nền tảng đóng góp gần bằng nhau, khác hẳn 4E.** Đo cả kỳ: iOS 910.789.541 · Web 698.446.451 · Android 163.517.597. 4E thì Web chiếm 75%. Cắt theo nền tảng cho hai sản phẩm này phải đọc riêng, đừng mượn kết luận của nhau.
3. **Report nguồn chứa BỐN dự án** (4English, 4You, và hai app nhỏ chưa khai trong repo). Mọi truy vấn bắt buộc lọc `project = 4You`; bộ kéo đã khoá sẵn qua trường `name` trong registry. Không lọc là cộng số của bốn app vào nhau.

## Độ phủ hiện có

Đã kéo 2025-10-01 → 2026-09-13; doanh thu chỉ bắt đầu có từ 01/2026 (ba tháng cuối 2025 bằng 0 thật, không phải thiếu dữ liệu). Re toàn kỳ **1.772.753.589 VND**. Cả 12 tháng đối chiếu khớp tổng cấp dự án của Power BI.
