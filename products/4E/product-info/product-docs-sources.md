# Product Docs — Đường vào tài liệu gốc của sản phẩm

> **Loại:** Product Info
> **Cập nhật:** 13/11/2026 (Leader MKT - AnhDH giao danh sách link từ Google Sheet "Tài nguyên cần có" → tab 4English; sheet được cập nhật lần 2 cùng ngày: thêm link Drive UI; đã kiểm cả 6 link đọc được bằng chìa `sa-workspace` ngày này)
> Chỉ chứa **đường vào** hệ tài liệu sản phẩm, KHÔNG chép nội dung vào repo. Tài liệu do đội sản phẩm cập nhật liên tục; chép về là có ngay hai phiên bản mâu thuẫn.

---

## Hệ tài liệu

| Mục | Giá trị |
|---|---|
| Hệ tài liệu đang dùng | Google Drive + Google Sheets |
| Cách truy cập từ Claude | MCP `google-workspace` (`sheets_read`, `drive_list`, `drive_search`) · kéo file về: `python scripts/drive_pull.py --file <id> --out <đường dẫn>` |
| Không gian / thư mục gốc | Drive: thư mục **Tài nguyên ASO** (`1qFvB79Tx7vskM-lemKHFJSyjlbEKj-yF`) |
| Quyền cần có | Chỉ đọc. Đội sản phẩm gửi link mới thì nhớ **mở quyền** cho chìa `sa-workspace` (đã đọc được đủ 6 link dưới đây, kiểm 13/11/2026) |

## Bản đồ nhánh tài liệu

| Nhánh | Chứa gì | Khi nào cần tra |
|---|---|---|
| **Brand guideline / tài nguyên ASO** — Drive folder [Tài nguyên ASO](https://drive.google.com/drive/folders/1qFvB79Tx7vskM-lemKHFJSyjlbEKj-yF?usp=sharing) (`1qFvB79Tx7vskM-lemKHFJSyjlbEKj-yF`) | Hiện có 1 file: `4english-brand-color-system-final.png` (hệ màu thương hiệu). Sửa lần cuối 10/11/2026 | Cần mã màu/hệ màu 4English để khai `brand-guideline.md` + `brand-tokens.json` hoặc dựng ảnh store |
| **Doc sản phẩm** — Drive file [`4english-learning-cs.html`](https://drive.google.com/file/d/1eSmOjgeZhtFiysnxJQHK67E1tcBdZ38k/view?usp=sharing) (`1eSmOjgeZhtFiysnxJQHK67E1tcBdZ38k`) | Tài liệu sản phẩm dạng HTML (~574 KB). Sửa lần cuối 11/11/2026 | Cần biết tính năng, màn hình, luồng học của app |
| **Định vị / định hướng truyền thông** — Google Sheet [Bộ tài liệu các dự án training nhân sự và AI](https://docs.google.com/spreadsheets/d/1OfveA8aEi43dzPtprxC89kIWM4nMVQkAJaRProSCCIk/edit?gid=533925592#gid=533925592) (`1OfveA8aEi43dzPtprxC89kIWM4nMVQkAJaRProSCCIk`), **chỉ đọc tab `4English_Training_Hoàn thành`** (gid `533925592`) | Định vị "4English for life — siêu ứng dụng tự học tiếng Anh", vấn đề cốt lõi, lời hứa sản phẩm, metric thành công, cùng các nhóm map sứ mệnh, hành trình, gói, đối thủ, từ điển (mã bản ghi `4ENGLISH-…`). Sheet sửa lần cuối 13/11/2026 | Cần định vị, thông điệp, định hướng truyền thông của 4English |
| **Thiết kế (Figma / Design System)** — Drive file [`4English Design System.zip`](https://drive.google.com/file/d/1e2Zfy4UHdLRnujg_ll3rMvNPWMbjO2JC/view?usp=sharing) (`1e2Zfy4UHdLRnujg_ll3rMvNPWMbjO2JC`) | Gói Design System dạng zip (~5,1 MB), **không phải link Figma**. Đăng 10/11/2026 | Cần thành phần UI, màu, phông chữ của app để dựng creative/ảnh store |
| **Target audience, insight, painpoint** — Drive file ảnh [Target Audience 4English](https://drive.google.com/file/d/1km_ekicEGX4OE3cPFEqDsjND2tJcRC3M/view?usp=sharing) (`1km_ekicEGX4OE3cPFEqDsjND2tJcRC3M`) | Ảnh PNG (~346 KB). Đăng 10/11/2026 | Cần chân dung người dùng, insight, nỗi đau cho content/creative |
| **Drive UI sản phẩm (ảnh màn hình app)** — Drive folder [Ảnh chụp màn hình](https://drive.google.com/drive/folders/1SxwZXDvO4z_OsHJ-Q3LKLovm2s_vKCRD?usp=sharing) (`1SxwZXDvO4z_OsHJ-Q3LKLovm2s_vKCRD`) | 2 thư mục con (đo 13/11/2026): `Mobile` có 9 ảnh JPG (Bộ từ, Game, Home, IELTS, Khám phá, Luyện nghe, Luyện nói, SRS, Video Luyện nghe); `Tablet` có 42 ảnh PNG đặt tên mặc định của máy (`IMG_0685` → `IMG_0757`; `IMG_0731(1).PNG` và `IMG_0731.PNG` cùng dung lượng 2.678.285 byte nên nhiều khả năng là bản trùng). Chưa kéo về repo (`app-ui/` vẫn là khung mẫu) | Cần ảnh UI thật để ghép khung thiết bị (xem `app-ui/README.md`) |

### Lưu ý khi đọc

- Sheet định vị là **bộ tài liệu chung nhiều sản phẩm** (có tab Mazii, Hanzii, Todaii, HeyLearning, eUp, MIGII…): chỉ đọc tab `4English_Training_Hoàn thành`, không lấy số/ý của tab sản phẩm khác (luật KHÔNG MƯỢN).
- Tab 4English có 31 bản ghi mã `4ENGLISH-…` (định vị, map sứ mệnh–giải pháp, hành trình người dùng, gói dịch vụ, đối thủ, từ điển); **26/31 đã có "Nội dung chính thức"**, 5 còn trống (đo 13/11/2026) — mục nào chưa điền thì báo thiếu, không suy diễn.
- Tên file ảnh UI trong folder Drive **chưa theo chuẩn `screen_name` của event tracking**: `Mobile` đặt tên hiển thị tiếng Việt (`Bộ từ.jpg`, `Luyện nghe.jpg`…), `Tablet` còn tên mặc định `IMG_xxxx` nên không biết ảnh nào là màn nào (vd `home`, `listen`, `vocab` ở tab `param_screen_name` của sheet event). Sheet tài nguyên dặn đặt tên theo chuẩn này — khi kéo ảnh về `app-ui/`, đổi tên cho khớp `screen_name`, đừng tự đoán ảnh nào ứng màn nào.
- Hai file ảnh/zip không đọc được qua `sheets_read`/`docs_read`: kéo về bằng `drive_pull.py` vào thư mục tạm rồi xem.

## Quy tắc trích dẫn

Khi dùng một trang tài liệu làm căn cứ trong report, ghi kèm **mã trang + ngày cập nhật của trang đó**. Tài liệu sống thì kết luận dựa trên nó cũng có hạn dùng — không ghi ngày thì sáu tháng sau không ai biết kết luận còn đúng không.
