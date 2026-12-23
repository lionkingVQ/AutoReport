# Data Notes — Phạm vi doanh thu & ngưỡng chi phí trên doanh thu

> **Cập nhật:** —
> Khai cơ cấu doanh thu của sản phẩm và ngưỡng đánh giá chi phí. Skill phân tích kinh doanh đọc file này TRƯỚC khi hỏi user chọn phạm vi — thiếu nó thì các lựa chọn hiện ra sai cấu trúc.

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
