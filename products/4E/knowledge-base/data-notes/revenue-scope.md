# Data Notes — Phạm vi doanh thu & chi phí của 4English (4E)

> **Loại:** Data Notes
> **Cập nhật:** 11/09/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD | **Nguồn:** `products/4E/Raw Data/Business Metrics/` kỳ 2026-07, đo bằng chính file trên đĩa ngày 11/09/2026; số gốc kéo từ report Power BI riêng của nhóm 4English (khoá `busmetrics_4e` trong `config/powerbi_models.json`).
> Đây là phía TRI THỨC của hợp đồng so ngang danh mục; phía khai báo là `config/projects.json` → `projects.4E.metrics_contract`. Cổng V9 của `scripts/products_lint.py` đối chiếu hai bên qua dòng máy-đọc bên dưới và CHẶN khi lệch.

---

## Hợp đồng so ngang — dòng máy-đọc

> `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> Đổi một trong bốn giá trị thì phải đổi CẢ dòng này và khối `metrics_contract` trong `config/projects.json`. Lệch một bên là bảng danh mục và báo cáo riêng của sản phẩm ra hai con số, cái nào cũng đúng theo nguồn của nó, và không ai thấy bằng mắt.

## `revenue_scope=all` — bốn cấu phần, không giấu cấu phần nào

| Cấu phần | Là gì | 4E kỳ 2026-07 (VND) |
|---|---|---:|
| **IAP** | doanh thu mua trong ứng dụng, thanh toán qua App Store / Google Play | 123.416.618 |
| **Admob** | doanh thu quảng cáo Admob hiển thị trong ứng dụng | 6.695.024 |
| **Mobile** | doanh thu chuyển khoản ghi nhận trên nền tảng di động | *không ô nào có số* |
| **Web** | doanh thu từ website | 396.801.000 |
| **Tổng bốn cấu phần** | phạm vi `all` cộng đúng bốn cột trên | **526.912.641** |
| Cột `Re` của nguồn | dùng để đối chiếu, KHÔNG dùng để cộng | 526.912.641 |

Bốn cấu phần cộng lại khớp cột `Re` từng đồng (lệch 0,00 VND).

**Đặc thù của 4English — Web gánh phần lớn doanh thu.** Kỳ 2026-07, Web chiếm 75,3% Re (396.801.000 / 526.912.641), IAP 23,4%, Admob 1,3%. Đây KHÔNG phải app bán chủ yếu trong cửa hàng: mọi phân tích cắt theo nền tảng phải nói rõ có tính Web hay không, vì bỏ Web ra là mất ba phần tư doanh thu.

**Cột `Transfer` = cột `Web`, không phải hai khoản khác nhau.** Report nguồn chỉ có MỘT đo `Purchase` cho doanh thu chuyển khoản, và `dim_source` đặt tên nó là `Transfer`. Đo trên trọn 12 tháng đang có (2025-10 → 2026-09): `Purchase` nằm 100% ở nền tảng WEB (4.032.475.349 VND, không đồng nào ở Android/iOS). Vì vậy bộ kéo ghi cùng giá trị đó vào cả hai cột `Transfer` và `Web`, còn `Mobile` để TRỐNG — **cộng cả `Transfer` lẫn `Web` vào một tổng là nhân đôi**.

## `cost_scope=all` — bảy khoản, hai tầng hạt khác nhau

| Khoản chi | Nguồn khai ở hạt nào | 4E kỳ 2026-07 (VND) |
|---|---|---:|
| **ME Ads Install** | sản phẩm × nền tảng × thị trường | 354.854.261 |
| **ME Ads Non-Install** | sản phẩm × nền tảng × thị trường | 100.515 |
| **Thuế** | sản phẩm × nền tảng × thị trường | 26.251.830 |
| **ME Booking** | sản phẩm × thị trường | 8.222.226 |
| **ME Branding** | sản phẩm × thị trường | 7.140.058 |
| **ME Tool** | sản phẩm × thị trường | *không ô nào có số* |
| **Lương NS** | sản phẩm × thị trường | 89.521.619 |
| **Tổng bảy khoản** | phạm vi `all` | **486.090.509** |
| Me/Re kỳ 2026-07 | 486.090.509 / 526.912.641 | **92,25%** |

**`Lương NS` của 4English = `Luong MKT` của report nguồn.** Report này tách lương thành hai dòng: `Luong MKT` và `Luong PE`. Chọn `Luong MKT` vì đúng bảy khoản của đo `ME Total` trong chính report đó là ME Ads Install + ME Ads Non-Install + ME Booking + ME Branding + ME Tool + Luong MKT + Thue — đo kỳ 2026-08 cho kết quả 421.274.769,20 khớp từng đồng với đo `ME Total`. `Luong PE` (118.146.554 VND kỳ 2026-08) chỉ chảy vào `Total Expense`, KHÔNG thuộc chi phí marketing, nên không kéo về và không được cộng vào Me/Re.

## Ba điều phải biết trước khi đọc số 4English

1. **`FO` không cắt được theo nền tảng.** Report nguồn trả cùng một giá trị FO trên mọi dòng nền tảng (đo 2026-08: cả `_All`, `ANDROID`, `IOS`, `WEB` đều đúng 86.988, trong khi cộng theo 177 nước ra đúng 86.988). Vì vậy FO nằm ở file `4E_busMetrics_Overhead_{năm}.csv` theo (ngày × thị trường), và cột `FO` trong file theo nền tảng để TRỐNG. Kéo FO trong truy vấn có nền tảng là nhân bốn lần mà không lỗi nào. Đây là chỗ KHÁC report dùng chung của 13 sản phẩm kia, nơi FO tách thật theo nền tảng.
2. **Report nguồn chứa bốn dự án.** `4English`, `4You`, `4Buddy`, `4Speak` nằm chung một model. Mọi truy vấn bắt buộc lọc `project = 4English`; bộ kéo đã khoá sẵn qua trường `name` trong registry. Không lọc là cộng số của bốn app vào nhau.
3. **Bảy dòng-ngày có `User Organic` ÂM — lỗi của nguồn, không phải lỗi kéo.** Đo trên 7.577 dòng-ngày đã ghi: 7 dòng (0,09%, rơi vào 6 ngày) có `User Organic` âm, lớn nhất là VN/iOS ngày 15/06/2026 (−1.190) và VN/iOS ngày 02/07/2026 (−1.173). Kiểm ngược thẳng lên Power BI ngày 02/07/2026: chính report trả `Total User = 0`, `Users Ads = 1.173`, `Users Non-Ads = −1.173` — tức `Users Non-Ads` được tính bằng Tổng trừ Ads, và hôm đó số tổng của iOS không về trong khi số ads vẫn về. Giữ nguyên số thô (dữ liệu thô không sửa); khi phân tích theo ngày thì loại 6 ngày đó khỏi phép chia tỉ lệ, đừng lấy trung bình đè lên. Cộng cả kỳ thì không có gì âm (Android 198.308 · iOS 180.458 lượt organic).

## Độ phủ hiện có

Dữ liệu bắt đầu từ **2025-10-01** (report nguồn không có tháng nào trước đó) và đã kéo tới **2026-09-10**. Re toàn kỳ: **6.256.729.388 VND**. Cả 12 tháng đều đối chiếu khớp tổng cấp dự án của Power BI (`python scripts/powerbi_api_pull.py --product 4E --start ... --end ... --verify`).
