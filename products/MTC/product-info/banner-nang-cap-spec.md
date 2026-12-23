# Banner / popup thông báo nâng cấp — khổ ảnh & nguồn mascot

> **Sản phẩm:** Migii TOEIC (MTC)
> **Loại:** Product Info | **Cập nhật:** 29/10/2026 | **Nguồn:** user cung cấp 29/10/2026 (ảnh gốc: [`app-ui/thong-bao-nang-cap-6-o.png`](app-ui/thong-bao-nang-cap-6-o.png)); số đo ghi trong ảnh là "lấy từ code hiện tại, Home v2, máy 360dp"
> Dùng khi thiết kế banner/popup báo bản cập nhật (designer đọc file này ở Bước 0).

---

## Nguồn mascot

Thư mục PNG mascot (Google Drive): https://drive.google.com/drive/folders/1RirzxoNDOO-kFzPFd-WdAN3A3FikuWP5

Chưa tải về repo. Khi dựng creative cần mascot thì kéo file từ thư mục này vào `product-info/brand-assets/mascot/` (nền trong suốt). Quy định dùng mascot (đặc điểm nhận dạng, điều cấm) vẫn **chưa có**.

## Sáu ô quảng bá có sẵn

Đơn vị dp. Mọi chữ vẽ native trong app, **không nung vào ảnh** (app có 12 ngôn ngữ) → ảnh banner chỉ là minh hoạ/khối, chữ do app render.

| Mã | Loại | Kích thước | Bo | Ghi chú thiết kế |
|---|---|---|---|---|
| A1 | Banner đầu màn — "dòng thông báo" | 320 × 105 (tỉ lệ 67:22) | 24 | Không dùng ảnh. Nền `primarySurface`, nút đóng ✕, dấu ngoặc `>` phải nói rõ "bấm được". |
| A2 | Banner đầu màn — có đếm ngược | 320 × 105 | 24 | Viên đếm ngược ("Còn 7 ngày") là **thứ duy nhất** dùng màu cam trên màn → trong kỳ thông báo phải hạ các chỗ cam khác. Số ngày tự giảm, không cần đổi ảnh. |
| A3 | Banner đầu màn — "cũ → mới" | 320 × 105 | 24 | Phụ đề trả lời nỗi sợ "mất dữ liệu không?". Hình hai màn vẽ bằng khối, **không phải ảnh chụp**. |
| B1 | Banner giữa màn — thẻ 3 điểm mới | 320 × 181 (tỉ lệ 67:38) | 24 | Cao gấp đôi ô đầu màn: chịu 3 dòng lý do + 2 nút ("Xem trước" / "Để sau"). Đây là chỗ **giải thích**; ô đầu màn chỉ **báo**. |
| B2 | Banner giữa màn — hé màn mới | 320 × 181 | 24 | Hình màn hé ra mép phải, tạo cảm giác "sắp mở"; vẫn là khối vẽ native. Dùng ảnh chụp thật thì phải làm 12 ảnh × 3 mật độ cho mỗi lần sửa UI → không nên. |
| C1 | Popup một trang | rộng 304, cao ~392 | 28 | Ba dòng tick = ba câu hỏi người dùng cũ hỏi nhiều nhất. "Quay về bản cũ được" chỉ ghi khi **thật sự** có đường quay về. |
| C2 | Popup 3 trang lướt | rộng 304, cao ~420 | 28 | Giải thích được nhiều hơn nhưng mỗi trang thêm là một chỗ người ta bấm ✕. Chỉ dùng **sau khi đã nâng cấp** (hướng dẫn chỗ mới), không dùng cho lần báo trước. |

## Luật rút ra từ ảnh

- Banner **không dùng ảnh bán hàng sặc sỡ** — người học đã học cách bỏ qua ảnh; ô thông báo phải trông giống nội dung app.
- Chữ không nung vào ảnh (12 ngôn ngữ). Hình trong banner = khối/icon vẽ native.
- Cam chỉ **một** điểm mỗi màn (đồng bộ luật 8 trong [`brand-guideline.md`](brand-guideline.md)).
- Nút đóng ✕ có ở mọi ô; vùng chạm cả dải, dấu ngoặc phải nói rõ "bấm được".
- Nội dung ví dụ trong ảnh ("Từ 15/11", "Quay về bản cũ trong 30 ngày", "Bài chẩn đoán 15 phút", "Premium và lịch sử giữ nguyên") là **minh hoạ bố cục**, chưa phải thông điệp đã chốt — phải xác nhận với Product trước khi dùng cho truyền thông.
