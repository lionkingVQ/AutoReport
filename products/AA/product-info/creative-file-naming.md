# Quy tắc đặt tên file creative AA (Drive)

Áp dụng cho mọi video, timelapse, playable, ảnh upload lên thư mục `AA_Creative Asset` trên Drive (mọi thư mục con). File mới upload được đổi tên **tự động** (xem cuối file).

## Mẫu

`AA_[Loại]_[DDMM]_[nội-dung]`

| Phần | Quy tắc | Ví dụ |
|---|---|---|
| `AA` | Mã sản phẩm, viết hoa, luôn đứng đầu | `AA` |
| `[Loại]` | Đúng một trong bốn: `Timelapse`, `Video`, `Playable`, `Image` (viết hoa chữ đầu) | `Timelapse` |
| `[DDMM]` | Ngày + tháng, 4 chữ số, luôn có số 0 đứng đầu | `0510` = 5/10, `2710` = 27/10 |
| `[nội-dung]` | Tiếng Anh, 2–3 từ, viết thường, nối bằng dấu gạch ngang `-`, mô tả cái nhìn thấy trong ảnh/video | `girl-coloring-flower` |

Các phần nối nhau bằng dấu gạch dưới `_`. Dấu gạch ngang `-` chỉ dùng trong phần nội dung.

## Ví dụ

- `AA_Timelapse_2710_mandala-coloring`
- `AA_Video_0510_girl-coloring-flower`
- `AA_Playable_1510_color-by-number`
- `AA_Image_2810_bear-bunny-sleeping`

## Lưu ý

- Không dấu tiếng Việt, không khoảng trắng, không ký tự đặc biệt.
- `[DDMM]` là ngày tạo/upload file; nếu cùng ngày có nhiều file cùng nội dung, thêm `-2`, `-3` ở cuối nội dung (`girl-coloring-flower-2`).
- Giữ đuôi file gốc (`.mp4`, `.mov`, `.html`, `.zip`, `.jpg`, `.png`…), viết thường (`.JPG` → `.jpg`); file Drive chưa có đuôi thì thêm đúng đuôi theo định dạng thật.
- Phân loại: quay/dựng thao tác thật (người cầm iPad, hướng dẫn, ASMR) = `Video`; quá trình tô tranh tua nhanh trong app = `Timelapse`; file HTML quảng cáo tương tác = `Playable`; mọi ảnh tĩnh (ảnh chụp, before/after, ảnh thành phẩm) = `Image`.
- Cùng một tranh thì dùng đúng cùng một `[nội-dung]` ở mọi creative (timelapse, video, playable), dù khác loại hay khác ngày; tên tranh gốc đặt ở lần đầu, các lần sau lấy lại nguyên văn. Chỉ khi trùng cả loại + ngày + nội dung mới thêm `-2`, `-3`.
- Nội dung đặt theo thứ bạn thấy trong hình (đối tượng chính + hành động/đồ vật), không dùng mã tranh hay tên file gốc của máy.
- Tên thư mục con: viết thường, tiếng Anh, nối bằng gạch ngang (`timelapse`, `playable`, `video-ugc`); không đặt tên thư mục theo mẫu của file.

## Tự động đổi tên file mới

Bot Drive quét cây `AA_Creative Asset` (kể cả thư mục con tạo sau) theo chu kỳ khai ở [`creative-drive-watch.json`](creative-drive-watch.json); file nào chưa đúng mẫu tên thì được xem nội dung rồi đổi tên theo đúng quy tắc trên. Đổi sai thì sửa tay tên đúng trên Drive; bot chỉ đổi file CHƯA đúng mẫu nên không đè tên bạn đã sửa.

- Chạy tay / xem kế hoạch: `python scripts/drive_rename_creatives.py --product AA [--dry-run]`
- Đăng ký / gỡ lịch quét: `--install` / `--uninstall` (Windows Task Scheduler `Claude-Drive-Rename-Creatives-AA`)
- Nhật ký: `~/.claude/logs/drive_rename_creatives.log`; sổ tên cũ → tên mới: `~/.claude/logs/drive_rename_creatives_ledger.jsonl`
- Thư mục gốc mới/đổi: sửa `root_folder_id` trong file khai báo; bot Drive `mazii-team-bot@mazii-marketing.iam.gserviceaccount.com` cần quyền Editor trên thư mục đó.
