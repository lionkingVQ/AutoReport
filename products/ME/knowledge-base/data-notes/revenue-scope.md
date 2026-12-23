# Data Notes — Phạm vi doanh thu & chi phí của MeUp (ME)

> **Loại:** Data Notes
> **Cập nhật:** 29/10/2026 | **Nguồn:** chưa có số đo — khai theo chuẩn danh mục; sản phẩm CHƯA có file nào trong `products/ME/Raw Data/Business Metrics/` (kiểm trên đĩa 29/10/2026).
> Đây là phía TRI THỨC của hợp đồng so ngang danh mục; phía khai báo là `config/projects.json` → `projects.ME.metrics_contract`. Cổng V9 của `scripts/products_lint.py` đối chiếu hai bên qua dòng máy-đọc bên dưới.

---

## Hợp đồng so ngang — dòng máy-đọc

> `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> Đổi một trong bốn giá trị thì phải đổi CẢ dòng này và khối `metrics_contract` trong `config/projects.json`.

**Trạng thái dữ liệu:** chưa có Re (doanh thu) hay chi phí nào của ME được nối vào repo. Me/Re của ME chưa tồn tại — báo cáo in "—" kèm lý do, không in 0%. Cơ cấu doanh thu thật của MeUp (IAP / gói / quảng cáo) chưa được xác nhận; các mục dưới là khung mầm, điền khi có số.

---

## Điền gì vào đây

## 1. Cơ cấu doanh thu

Liệt kê mọi nguồn doanh thu, và quan trọng nhất: **marketing có can thiệp được vào nguồn đó không**.

| Nguồn doanh thu | Mô tả | Marketing can thiệp được? | Bộ phận sở hữu |
|---|---|---|---|
| `<vd: mua trong ứng dụng>` | | có | Marketing |
| `<vd: quảng cáo trong ứng dụng>` | | không | `<bộ phận>` |

Nguồn nào marketing **không** can thiệp được thì chỉ được xuất hiện ở phần lưu ý của report và chuyển cho bộ phận sở hữu — không đưa vào phần chỉ số đánh giá, không đề xuất hành động marketing cho nó.

## 2. Ba lựa chọn phạm vi

Đây là ba lựa chọn hiện ra khi skill hỏi user đầu mỗi phân tích. **Mặc định phải là phạm vi hẹp nhất mà marketing can thiệp được.**

| # | Phạm vi | Gồm nguồn nào | Khi nào dùng |
|---|---|---|---|
| 1 | `<hẹp nhất — mặc định>` | | |
| 2 | | | |
| 3 | `<rộng nhất>` | | chỉ khi user yêu cầu rõ |

## 3. Công thức chi phí trên doanh thu

Ghi công thức đang dùng, và ghi rõ mẫu số gồm nguồn nào. Cùng một tên gọi mà mẫu số khác nhau thì hai kỳ không so được với nhau.

## 4. Ngưỡng theo giai đoạn thị trường

Thị trường đã trưởng thành và thị trường mới mở chịu mức chi phí khác nhau — dùng chung một ngưỡng là kết luận sai cho một trong hai.

| Giai đoạn | Ngưỡng tốt | Ngưỡng cần xem lại | Ngưỡng báo động |
|---|---|---|---|
| `<Mature>` | | | |
| `<Growth>` | | | |
| `<GTM>` | | | |

## 5. Quy tắc: chỉ số chi phí KHÔNG đánh giá một chiều

Chi phí trên doanh thu tăng **không đồng nghĩa xấu đi**. Luôn tính kèm ba chiều: chỉ số chi phí · lợi nhuận ròng · giá trị mỗi người dùng. Chi phí tăng mà lợi nhuận ròng và giá trị mỗi người dùng cùng tăng là đang mua tăng trưởng có lãi. Trong phần số liệu, ghi mức thay đổi bằng số — không dùng chữ "xấu đi" hay "tốt lên".
