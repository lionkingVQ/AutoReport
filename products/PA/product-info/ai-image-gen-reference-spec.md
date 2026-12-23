# Panji — Quy chuẩn dựng ảnh bằng AI

> **Loại:** Product Info
> **Cập nhật:** 27/08/2026 | **Nguồn:** [`brand-guideline.md`](brand-guideline.md) + đo pixel trên bản đang bán
> **Yêu cầu bởi:** Leader MKT - Lương Thân
> Đọc bởi skill `designer` (dựng creative) và `art-director` (kiểm duyệt thẩm mỹ). Mã màu ở đây phải trùng `brand-guideline.md`; lệch nhau thì guideline đúng.

---

## 0. Cách dùng

AI **chỉ dựng nền và vật thể**. Chữ, nút, bố cục do lớp HTML/CSS lo — vì chữ tiếng Việt có dấu do AI sinh ra hầu như luôn sai, và mã màu do AI sinh ra hầu như luôn lệch.

Panji **không có linh vật**, nên không có bước dán mascot. Đây là khác biệt lớn nhất so với các sản phẩm khác trong danh mục: đừng đi tìm file mascot, cũng đừng để AI vẽ một con vật rồi coi là nhận diện.

---

## 1. Ba lớp

**Lớp 1 — bất biến, có ở mọi ảnh:** hệ hai tông teal + hổ phách trên nền ấm (kem hoặc nâu than). Không xanh dương, không tím, không hồng.

**Lớp 2 — chọn một lần cho mỗi chiến dịch:** chọn **một** chế độ nền (sáng kem hoặc tối nâu than) rồi phủ đồng nhất mọi điểm chạm của chiến dịch đó. Không trộn hai chế độ trong cùng một chiến dịch.

**Lớp 3 — mô-típ theo mục đích:** mô tả vật thể và bố cục, **không** quy định màu (màu đã khoá ở lớp 1–2).

**Ngoại lệ:** ảnh cửa hàng đi theo hệ thường xuyên, không theo chiến dịch — số liệu ở [`aso-screenshot-guideline.md`](aso-screenshot-guideline.md).

---

## 2. Bảng màu

| Vai trò | Tên | Hex |
|---|---|---|
| Primary | Teal Deep | `#0A5B54` |
| Hành động | Teal CTA | `#0E766D` |
| Accent trang trí | Panji Amber | `#E2A53E` |
| Nền sáng | Panji Ivory | `#FAF5EF` |
| Nền tối | Panji Night | `#1D1815` |
| Chữ trên nền tối | Panji Cream | `#F2ECDC` |
| Bề mặt tối | Panji Surface | `#2A231B` |
| Bạc hà | Mint Chip | `#DFEFEC` |

Tỉ lệ phủ **6:3:1** — 6 phần nền (kem hoặc nâu than), 3 phần teal, 1 phần hổ phách.

---

## 3. Khuôn câu lệnh dựng nền

**Nền sáng:**

> warm ivory background `#FAF5EF`, soft mint-teal gradient wash in the lower third, subtle paper grain, deep teal `#0A5B54` geometric shapes, one small amber `#E2A53E` accent element, generous empty space in the top third, flat editorial illustration, no text, no characters, no mascot, no faces

**Nền tối:**

> warm near-black background `#1D1815`, deep teal `#0E766D` glow low in the frame, muted amber `#E2A53E` accent, soft grain, generous empty space in the top third, flat editorial illustration, no text, no characters, no mascot, no faces

**Câu loại trừ, luôn kèm:** `no text, no letters, no watermark, no faces, no human figures, no mascot, no logo, no blue, no purple, no pink, no neon`

**Vì sao "chừa trống một phần ba phía trên":** dải chữ chiếm 28% chiều cao trên cùng của khung ảnh cửa hàng. Nền có chi tiết ở vùng đó là chữ mất đọc.

---

## 4. Nên và không nên

**Nên:** một điểm nhấn hổ phách mỗi ảnh · nền phẳng, ít chi tiết · bố cục có chỗ trống thật · vật thể liên quan tới việc đọc và ghi (trang giấy, thẻ từ, con chữ).

**Không nên:** hai chế độ sáng-tối trong một ảnh · hổ phách làm nền hoặc làm chữ · xanh dương (là màu của Mazii) · nhân vật, mặt người, linh vật · gradient nhiều màu · chữ do AI sinh.

---

## 5. Ảnh tham chiếu

Chưa có. Bộ ảnh cửa hàng đầu tiên dựng xong sẽ trở thành ảnh tham chiếu, đặt trong `creative-refs/`.

Đến khi đó, `art-director` chấm Panji **không có mốc đối chiếu thẩm mỹ** — chỉ chấm được bằng số đo (hài hoà màu, tương phản, trung thành palette), không chấm được "có giống Panji không". Đó là giới hạn đã biết, không phải lỗi.

**Cấm mượn `creative-refs/` của sản phẩm khác:** ảnh tham chiếu của Mazii mang mascot mèo xanh, nền tia sáng và phông Neulis — đưa vào là ra ảnh Mazii.

---

## 6. Giới hạn đã biết

- Chưa có logo nên chưa ảnh nào có wordmark đúng.
- Chưa có mốc thẩm mỹ (mục 5).
- Phông đang dùng không phải phông gốc của app (xem [`brand-guideline.md`](brand-guideline.md) §5).
