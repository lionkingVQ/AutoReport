# Data Notes — Phạm vi doanh thu & chi phí của Todaii Japanese (TJ)

> **Cập nhật:** 26/08/2026 | **Nguồn:** Leader MKT chốt phạm vi cho tab Business của báo cáo danh mục UA (26/08/2026); số kiểm chứng đo từ `products/TJ/Raw Data/Business Metrics/` kỳ 2026-07 bằng `scripts/extract_bm_period.py` ngày 26/08/2026.
> Đây là phía TRI THỨC của hợp đồng so ngang danh mục; phía khai báo là `config/projects.json` → `projects.TJ.metrics_contract`. Cổng V9 của `scripts/products_lint.py` đối chiếu hai bên qua dòng máy-đọc bên dưới và CHẶN khi lệch.

---

## Hợp đồng so ngang — dòng máy-đọc

> `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> Đổi một trong bốn giá trị thì phải đổi CẢ dòng này và khối `metrics_contract` trong `config/projects.json`. Lệch một bên là bảng danh mục và báo cáo riêng của sản phẩm ra hai con số, cái nào cũng đúng theo nguồn của nó, và không ai thấy bằng mắt.

## `revenue_scope=all` — bốn cấu phần, không giấu cấu phần nào

| Cấu phần | Là gì | TJ kỳ 2026-07 (VND) |
|---|---|---:|
| **IAP** | doanh thu mua trong ứng dụng, thanh toán qua App Store / Google Play | 962.082.351 |
| **Admob** | doanh thu quảng cáo Admob hiển thị trong ứng dụng | 35.458.680 |
| **Mobile** | doanh thu chuyển khoản ngân hàng (bảng chỉ số gọi đầy đủ là Purchase Mobile) | 23.827.171 |
| **Web** | doanh thu từ website (bảng chỉ số gọi đầy đủ là Purchase Web) | 40.545.341 |
| **Tổng bốn cấu phần** | phạm vi `all` cộng đúng bốn cột trên | **1.061.913.543** |
| Cột `Re` của nguồn | dùng để đối chiếu, KHÔNG dùng để cộng | 1.061.913.543 |

Bốn cấu phần cộng lại khớp cột `Re` từng đồng (lệch 0,00 VND). Đây là phép đối chiếu bắt buộc: bảng danh mục cộng CẤU PHẦN chứ không đọc cột tổng, nên nếu hai bên lệch thì hoặc bộ trích đọc sai cột, hoặc nguồn có thêm một nguồn doanh thu chưa khai.

**Vì sao lấy phạm vi đầy đủ, không lấy `transfer-only`:**

1. **Leader MKT chốt ngày 26/08/2026** cho tab Business của báo cáo danh mục: Revenue trên trang là bức tranh tài chính đầy đủ, và Admob là một nhánh con hiện ra trên cây bổ chứ không bị giấu vào phần dư.
2. **Bổ được thì phải cộng khít.** Cây bổ của tab Business đòi tổng các node con bằng đúng node cha ở mọi bậc. Bốn cấu phần này là MỘT phép đo được tách cột nên cộng lại khít tuyệt đối; bỏ Admob và Web ra khỏi mẫu số thì chiều cơ cấu doanh thu không còn cộng về tổng.
3. **Cả danh mục phải khai giống nhau mới đứng cạnh nhau được.** `config/portfolio_metrics.json` → `fairness.require_same_declarations` không phải dòng ghi chú: hai sản phẩm khai khác nhau thì bộ cuộn tách thành hai cột riêng và không có cách nào đặt chúng vào cùng một ô so sánh.

## `cost_scope=all` — bảy khoản, ba tầng hạt khác nhau

| Khoản chi | Nguồn khai ở hạt nào | Là gì | TJ kỳ 2026-07 (VND) |
|---|---|---|---:|
| **ME Ads Install** | sản phẩm × nền tảng × thị trường | chi quảng cáo tính theo lượt cài | 220.587.621 |
| **ME Ads Non-Install** | sản phẩm × nền tảng × thị trường | chi quảng cáo không tính theo lượt cài | *không ô nào có số* |
| **Thuế** | sản phẩm × nền tảng × thị trường | thuế trên chi quảng cáo | 15.777.902 |
| **ME Booking** | sản phẩm × thị trường | chi booking KOL/KOC | 42.439.726 |
| **ME Branding** | sản phẩm × thị trường | chi làm thương hiệu | *không ô nào có số* |
| **ME Tool** | sản phẩm | chi công cụ marketing | *không ô nào có số* |
| **Lương NS** | sản phẩm | chi lương nhân sự marketing | 57.003.978 |
| **Tổng bảy khoản** | | phạm vi `all` | **335.809.227** |

> **Cột `ME tổng` của nguồn KHÔNG phải tổng bảy khoản — đừng lấy nó làm mẫu đối chiếu.** Đo TJ kỳ 2026-07: cột `ME tổng` = 236.365.523 VND, đúng bằng ba khoản cấp nền tảng (ME Ads Install + ME Ads Non-Install + Thuế = 236.365.523). Bốn khoản chung (ME Booking + ME Branding + ME Tool + Lương NS = 99.443.704) sống ở file `*_busMetrics_Overhead_*` riêng, ở hạt thô hơn, nên không nằm trong cột đó. Bảy khoản cộng lại = 335.809.227 VND.

Ba tầng hạt ở cột thứ hai là ràng buộc số học, không phải chi tiết kỹ thuật: bốn khoản chung KHÔNG quy được về nền tảng, nên bảng nào bổ chi phí xuống nền tảng thì phần đó phải đứng thành một node riêng, không được rải đều xuống các nền tảng — nguồn lặp nguyên giá trên cả ba nền tảng nên rải xuống là nhân ba.

## `order_definition` và `currency`

- `order_definition=so-don-tra-phi-trong-ky` — đếm cột `Số đơn` của nguồn, là số đơn trả phí phát sinh TRONG kỳ. Đo kỳ 2026-07: 1.696 đơn.
- `currency=VND` — Business Metrics đã ở VND sẵn, không quy đổi, nên không có bước tỷ giá nào chen vào giữa. Mọi con số trong file này là VND.

## Chưa chốt: ngưỡng đánh giá Me/Re

**TJ CHƯA có bảng ngưỡng Me/Re nào được chốt** — không có ngưỡng theo giai đoạn thị trường, không có ngưỡng chung. Đây là trạng thái thật, không phải mục bỏ trống chờ điền cho đủ khuôn.

- **Không mượn bảng ngưỡng của sản phẩm khác.** Bảng ngưỡng theo giai đoạn thị trường trong `products/MA/knowledge-base/data-notes/revenue-scope.md` là tham số RIÊNG của sản phẩm đó, dựng trên lịch sử thị trường của nó; áp sang đây là lấy số của sản phẩm này chấm bằng thước của sản phẩm kia.
- **Chưa chốt thì không đưa lên trang.** Tab Business in Me/Re như một số đo và nói rõ đo được hay không đo được, KHÔNG phán cao hay thấp.
- **Khi nào chốt thì phải chốt cùng hai chiều còn lại**, đúng khung đã dùng cho cả họ báo cáo: `Net Profit` (doanh thu trừ chi phí — Me/Re tăng mà Net vẫn dương và tăng là chuyện khác hẳn) và `LTV` proxy (`CR` × `ARPPU` — mua user đắt hơn nhưng đáng tiền là chuyện khác hẳn). Một mình Me/Re không kết luận được gì.

Số của kỳ 2026-07 để tham chiếu, **không phải ngưỡng**: chi quảng cáo 236.365.523 trên doanh thu đầy đủ 1.061.913.543 VND; cộng cả bốn khoản chung thì tử số thành 335.809.227.

