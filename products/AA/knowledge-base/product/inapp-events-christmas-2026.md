# Product — In-App Event Christmas 2026 của AA (đã dừng)

> **Cập nhật:** 28/10/2026 | **Nguồn:** các phiên làm việc 24–25/10/2026 với Leader MKT (LuongTD); ảnh IAE thật trong `products/AA/product-info/asc-inapp-events/images/` | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: có ai muốn làm lại IAE cho AA (đặc biệt Christmas), để khỏi lặp bốn vòng ảnh đã bị loại.

---

## Trạng thái

**Loại:** Decision | **Độ tin:** ✅ Verified (lệnh trực tiếp của Leader)

- **25/10/2026: Leader không duyệt bản v6 và ra lệnh "dừng làm in app event".** Không tạo event trên ASC, không đề xuất lại trừ khi Leader tự mở lại. Phần dưới là lịch sử để tra khi được mở lại.
- Event "Cây thông của cả thế giới" (thiết kế `https://artasy-68fd4--xmas-design-hkencvht.web.app/`), dự kiến chạy 1–25/12/2026, IMC Christmas từ 16/11, app lên store khoảng 24/11.
- Chữ Leader chốt 24/10/2026: Name **A Seat by the Christmas Tree** (28/30 ký tự), Short **Holly on the mantel, fire low, everyone close.** (46/50). Long đề xuất nhưng Leader chưa nói "ổn": *Frost gathers at the window. With a page to color beside the tree, the evening slows and Christmas settles in.* (110/120).
- Leader loại về chữ: giọng "miracle/magic", nhắc "friends/invite" (app không có chế độ bạn bè), câu cuối kiểu mô tả tính năng.
- **Chưa đẩy lên ASC.** Nếu mở lại: dùng chìa team `apple-4` (xem `data-notes/inapp-events-asc.md`), và theo R7 phải kiểm cửa sổ đo Comp 19/10–15/11 với UA/Leader trước khi bật.

## Các bản ảnh bị Leader loại

**Loại:** Observation | **Độ tin:** ✅ Verified

Ghi nhận 4 vòng; vòng 2 không còn ghi chép riêng.

| Vòng | Bản làm | Lý do Leader loại |
|---|---|---|
| 1 (24/10/2026) | Ảnh nền AI gen (`codex-imagegen`) | "Không theo guideline, không giống style hiện tại, giống tranh gen từ AI, AI slop" |
| 3 (24/10/2026) | Giấy kem đỏ-xanh | "Vẫn không chuẩn brand guideline"; Leader bảo thử dùng Claude tạo |
| 4 (24/10/2026) | Tím lilac + lưới chấm theo `brand-guideline.md` (canvas Claude Design) | "Vibe và style khác hoàn toàn các IAE trước đây và style AA hiện tại, chưa cozy/Christmas, màu nhợt nhạt, palette không ấm" |
| Bản v6 (24–25/10/2026) | Giấy da + chữ "Christmas" đỏ ấm + hero lò sưởi + gấu ngủ + ấm trà + dây đèn; 3 người soi độc lập (v5 chấm 5–6/10, đã sửa) | Leader không duyệt, ra lệnh dừng 25/10 |

## Bài học cho lần sau

- **Đừng gen cảnh bằng AI cho event AA nữa.** Yêu cầu của Leader: theo style các ảnh event hiện tại (tranh nghệ sĩ / tranh app thật đã tô trên giấy kem có thớ, chữ tiêu đề lớn, nhãn dán), chỉ đổi màu và theme sang Christmas.
- **Nhìn ảnh event cũ TRƯỚC khi thiết kế:** `products/AA/product-info/asc-inapp-events/images/<id>/en-US/`, nhất là `6756537364` ("Merry Little Pals" = Christmas 2025), `6812949301` (Petal Paws), `6817271413`, `6810638305`. Ảnh IAE thật của AA là scrapbook: giấy kem có thớ + chấm tuyết, tranh nghệ sĩ tô đậm-ấm (không phải tô phẳng), polaroid/sticker/washi tape, chữ italic serif lớn một màu, microtext + đường kẻ cụt sao 4 cánh, icon phẳng.
- **`brand-guideline.md` (tím, lưới chấm) là cho UI / screenshot store, KHÔNG phải ảnh IAE.** Tài khoản Claude Design không có design system của Artasy (mặc định của org là "Migii Foundation", teal, không dùng cho AA).
- **Kho tranh Drive:** thư mục "Merry Little Pals" (`17HRXFsuxqogjCNJU3SiXmrlT-Lb6q2Sl`, mã 18300x0001) và "Santa’s Tiny Neighborhood" (`1NPe4quOzqDQ1dRt78saqTVq54-sxhsdF`, mã 18100x0001) là PNG nét đen chưa tô (service account chỉ đọc; kéo bằng `scripts/drive_pull.py --folder <id>`). Catalog `Raw Data/AdminDB/AA_picture_catalog_20261002.csv` liệt kê khoảng 100 tranh Giáng sinh khác (mã 1840xxxx, 1810xxxx…) chưa tìm thấy thư mục. Kho Drive không có bản nghệ sĩ tô vector cho tranh Giáng sinh; chỉ có ảnh tô của team ở `/Coloring Pic/ae tô up zô đây nhé/` (bảng màu khác bản đã đăng, có logo Artasy trên JPG).
- **Cách ra tranh đậm-ấm đã dùng ở vòng 4:** lấy màu từ chính tranh đã tô trong ảnh event cũ, căn vào tranh nét kho 1024 (ECC+DIS, SIFT, so khớp mẫu) rồi chuyển màu theo vùng, nét kho vẽ đè; sticker thật cắt từ ảnh Christmas 2025.
- **Quyền dùng tranh trong kho cho quảng bá store chưa ai xác nhận** (cùng trạng thái bộ screenshot, xem `product-info/design-sources.md` §4).
- **Mã và ảnh dựng nằm ngoài git:** `products/AA/scratchpad/xmas-iae-20261024/` và `xmas-art/` bị `.gitignore` chặn (`scratchpad/`); mất thì dựng lại từ ID thư mục Drive. Muốn bền thì chuyển ra thư mục có git khi Leader mở lại.
