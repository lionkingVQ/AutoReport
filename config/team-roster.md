# Team Roster — Danh sách nhân sự dự án

> **Loại:** Reference
> **Cập nhật:** 21/12/2026 | **Nguồn:** xác nhận trực tiếp từ team
> Danh sách người làm việc trong dự án, dùng cho session identity (AskUserQuestion đầu phiên) và field "Yêu cầu bởi" trong report. Mỗi dòng = một người với handle + tên đầy đủ ĐÃ XÁC NHẬN.

---

## Quy tắc sử dụng (BẮT BUỘC)

- **KHÔNG bịa tên đầy đủ.** Handle (vd `LuongTD`) **không phải** căn cứ để suy ra tên thật. Đã xảy ra case 18/06/2026: Claude tự bịa `LuongTD` = "Lương Trang Đài" — SAI, không phải tên thật.
- Khi cần tên đầy đủ → **chỉ lấy từ bảng dưới**. Nếu handle chưa có trong bảng hoặc cột "Tên đầy đủ" còn trống → **dùng AskUserQuestion hỏi user**, KHÔNG đoán.
- Khi hỏi session identity đầu phiên, lấy các option từ bảng này (format `[Vị trí] - [Handle]`).
- Cập nhật bảng khi có người mới hoặc khi user xác nhận tên đầy đủ.
- **`PhuongTTT1` và `PhuongTTT` là HAI NGƯỜI KHÁC NHAU** (LuongTD xác nhận 16/11/2026). `PhuongTTT1` (email `phuongttt1@`) là User Acquisition phụ trách 4E — dòng trong bảng. `PhuongTTT` (không số 1) là người khác, chưa có dòng nào trong bảng vì chưa biết vị trí / project phụ trách: KHÔNG gộp hai handle, KHÔNG suy ra người này làm 4E từ cái tên, KHÔNG gán quyền duyệt / email của `PhuongTTT1` cho `PhuongTTT`. Hai handle này cũng phải khác nhau trong mọi control / danh bạ Autopilot.
- **Cột "Project phụ trách"** = các project (sản phẩm) người đó đang phụ trách, ghi theo mã trong `config/projects.json`, nhiều project thì phân tách bằng dấu phẩy; `ALL` = mọi sản phẩm đang hoạt động (không có mặc định nào). Chỉ điền theo thông tin user cung cấp; thiếu/`_(chờ cung cấp)_` thì KHÔNG đoán từ tên file, commit hay lịch sử làm việc — dùng AskUserQuestion hỏi user.
- **Dùng để chốt sản phẩm mặc định của phiên** (sau khi user khai identity): đúng MỘT mã hợp lệ trong `config/projects.json` → làm việc với sản phẩm đó, KHÔNG hỏi, truyền xuống lệnh bằng `PROJECT_CODE=<MÃ>`; nhiều mã hợp lệ → hỏi một lần, chỉ liệt kê mã của người đó; `ALL` hoặc chưa khai → hỏi một lần. Mã khai báo trước mà chưa có trong `config/projects.json` (xem Chú giải mã project: ME, NPD) thì bỏ qua khi chốt mặc định; khi user nhờ làm việc cho mã đó, nói rõ repo chưa có thư mục/dữ liệu của nó và KHÔNG mượn dữ liệu sản phẩm khác — cần làm thật thì khai mã vào `config/projects.json` trước (`docs/add-new-product.md`). User nhờ project khác thì làm project đó cho yêu cầu ấy, không đổi mặc định của phiên.
- **Cột "Xưng hô" là GỢI Ý, KHÔNG phải mệnh lệnh.** Mặc định khi chat là **"bạn / tôi"** (xem §Giao tiếp trong `CLAUDE.md`). Cột này chỉ dùng khi cần một cách gọi trang trọng trong văn bản, hoặc khi user chưa phát tín hiệu nào và muốn giọng lễ phép hơn. **User đang dùng cặp nào thì theo cặp đó** — cách user tự xưng trong tin nhắn thắng cả bảng này. Đọc bảng rồi mặc định gọi "anh/chị" là cách cũ, không còn đúng.

## Danh sách

| Handle | Tên đầy đủ | Vị trí | Xưng hô (gợi ý) | Project phụ trách |
|--------|-----------|--------|---------|---------|
| ChrisHoang | Chris Hoang | CPO | chị | ALL |
| NinhLT | _(chờ xác nhận)_ | CMO | chị | ALL |
| LuongTD | _(chờ xác nhận)_ | Leader MKT | anh | AA, NPD |
| AnhBTN | _(chờ xác nhận)_ | Leader MKT | chị | MA |
| CuongDQ | _(chờ xác nhận)_ | Social Media Manager | anh | MA |
| TamVTM | _(chờ xác nhận)_ | Social Media Manager | chị | MA |
| TrungDT | _(chờ xác nhận)_ | User Acquisition | anh | MA |
| TrangTTQ | _(chờ xác nhận)_ | Product Marketing | chị | MA |
| DuongPA | _(chờ xác nhận)_ | User Acquisition | chị | MA |
| AnhDH | _(chờ xác nhận)_ | Leader MKT | _(chờ xác nhận)_ | ME, 4E |
| HuongLNQ | _(chờ xác nhận)_ | User Acquisition | chị | AA, NPD |
| QuangHD | _(chờ xác nhận)_ | Leader MKT | anh | 4B, 4E |
| KhanhTD | _(chờ xác nhận)_ | PM | _(chờ xác nhận)_ | 4E |
| NgocNQ | _(chờ xác nhận)_ | Leader MKT | _(chờ xác nhận)_ | MTK, MJ, MH |
| ChiNTQ | _(chờ xác nhận)_ | User Acquisition | _(chờ xác nhận)_ | MH, MJ, MTK |
| TrangDMT | _(chờ xác nhận)_ | Social Media Manager | _(chờ xác nhận)_ | AA |
| PhuongTTT1 | _(chờ xác nhận)_ | User Acquisition | _(chờ xác nhận)_ | 4E |
| QuyenPL | _(chờ xác nhận)_ | Leader MKT | _(chờ xác nhận)_ | HA, HC, MH |

## Chú giải mã project (do Leader MKT xác nhận 20/10/2026)

- **`ALL`** — mọi sản phẩm đang hoạt động; không có mặc định.
- **`AA`** — Artasy. Cũng từng là sản phẩm mới nhưng đã thành công nên tách riêng, không nằm trong NPD.
- **`NPD`** — New Product: nhóm gộp mọi sản phẩm mới đang thử nghiệm. Sản phẩm mới ra liên tục và fail thì bị kill rất nhanh nên không khai riêng từng sản phẩm; sản phẩm nào thành công thì tách ra mã riêng như AA. Chưa có trong `config/projects.json`.
- **`ME`** — MeUp. Đã khai trong `config/projects.json` và dựng thư mục `products/ME/` ngày 29/10/2026.
- **`4B`** — 4Buddy, sản phẩm NPD trong bộ pilot agents (Leader MKT xác nhận 21/10/2026). Khai báo trước, hiện chưa có trong repo (`config/projects.json`) và chưa có thư mục `products/4B/`.
