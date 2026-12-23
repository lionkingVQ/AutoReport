# Báo cáo bàn giao Production — Website Artasy (artasy-web)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-30
**Yêu cầu bởi:** MKT - TrangDMT
**Phân tích bởi:** Claude Code (phiên làm web Artasy)
**Period so sánh:** không áp dụng (bàn giao kỹ thuật, không phải báo cáo số liệu kinh doanh)
**Nguồn dữ liệu:** nhánh `main` của repo eup-repo/eUp-Marketing-Agents (`artasy-web/`, nội dung trùng commit `ac8f5f10`); đọc chỉ-đọc artasy.net ngày 2026-10-30; `products/AA/product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md`; số đo tải bằng Playwright Chromium
**Scope:** website tĩnh `artasy-web/` trên `main`; không gồm app, không gồm mã server Express của artasy.net (không nằm trong repo)

---

## 0. Chốt

- **Tình hình:** web tĩnh 17,2 MB (419 file) đã nằm trên `main`, chạy không cần build; mọi phép kiểm đạt, lần mở đầu tải 0,71 MB.
- **Việc P1:** giữ nguyên `/privacy.html`, `/terms.html`, `/.well-known/*` và `/api/*` khi thay trang artasy.net; bản web mới không chứa chúng.
- **Cần quyết:** đường dẫn không có file (`/co/<id>`, `/g/gallery/...`) trả gì; Product chốt quyền dùng nội dung artist và nhạc trước khi công khai.
- **Rủi ro lớn nhất:** ghi đè gốc máy chủ làm mất hai trang chính sách mà mô tả app trên App Store đang trỏ tới.

---

## 1. Việc Production cần làm khi thay trang

Năm việc dưới đây quyết định việc chuyển trang có làm hỏng link của store và của app hay không.

| # | Việc | Vì sao | Người quyết |
| --- | --- | --- | --- |
| 1 | Giữ nguyên `/privacy.html`, `/terms.html`, `/.well-known/apple-app-site-association`, `/.well-known/assetlinks.json` và `/api/*` khi thay trang chủ | Bản web mới không có các file này. Hai trang chính sách đang chạy thật (38 KB và 51 KB) và được dẫn tới trong metadata App Store của Artasy; hai file `.well-known` giữ link mở app | Production |
| 2 | Chỉ đưa bộ file chạy (419 file, 17,2 MB); bỏ lại `README.md`, `tools/`, `data/` | Ba mục này là tài liệu và nguồn dựng lại (1,2 MB); `data/` có bản chép dữ liệu admin | Production |
| 3 | Chọn nội dung trả về cho đường dẫn không có file: `/co/<id>`, `/g/gallery/...`, `/app?...` | Hiện mọi đường dẫn lạ nhận trang chủ cũ với mã 200. Máy chủ chỉ phục vụ file tĩnh sẽ trả 404 cho người mở link khi chưa cài app. Đề xuất: trả `get.html` | Production và Product |
| 4 | Xoá cache Cloudflare cho `/` sau khi chuyển; xoá thêm cho ảnh và âm thanh nếu thay nội dung file | File tĩnh hiện có `max-age=14400` (4 giờ); ảnh và âm thanh giữ nguyên tên file, còn CSS và JS đã gắn `?v=` nên tự đổi | Production |
| 5 | Sao lưu thư mục public đang chạy trước khi chuyển | Cần để quay lại; danh sách file cần sao lưu nằm ở mục 4 | Production |

---

## 2. Đưa gì lên

Bộ file chạy gồm 6 file ở gốc và 4 thư mục, tổng 17,2 MB (18.043.112 byte); ba mục còn lại chỉ dùng để làm việc.

| Nhóm | Đường dẫn | Số file | Dung lượng | Ghi chú |
| --- | --- | --- | --- | --- |
| Đưa lên | `index.html`, `get.html`, `style.css`, `app.js`, `logo.js`, `collections-data.js` | 6 | 0,19 MB | `index.html` là trang chủ; `get.html` là link tải thông minh, mã QR của trang trỏ tới đây, có `noindex` |
| Đưa lên | `img/` | 401 | 13,5 MB | 370 ảnh collection, 26 mặt nạ cọ và 1 ảnh ghép cho chip, 4 ảnh tô thử |
| Đưa lên | `audio/` | 9 | 3,1 MB | 5 bài nhạc và 4 âm thanh nền, chỉ tải khi khách bấm chọn |
| Đưa lên | `video/` | 2 | 0,3 MB | 2 video trong mục Color a page |
| Đưa lên | `vendor/` | 1 | 0,05 MB | thư viện mã QR (MIT), chỉ tải khi khách dùng máy tính bấm Download |
| Bỏ lại | `README.md`, `tools/`, `data/` | 49 | 1,2 MB | tài liệu, script dựng lại và dữ liệu nguồn; không đưa lên máy chủ công khai |

---

## 3. Trang artasy.net đang chạy

Máy chủ hiện tại là Express phía sau Cloudflare: trong 14 đường dẫn đã thử, 5 có file thật và 9 nhận cùng một trang chủ cũ.

| Đường dẫn | Hiện trả | Sau khi chuyển, nếu không làm gì |
| --- | --- | --- |
| `/` | Trang React "Artasy - Where Art Meets Fantasy", khoảng 2,5 KB, nạp `/assets/index-*.js` | Thành trang web mới |
| `/privacy.html` | Trang chính sách thật, 37.895 byte, sửa lần cuối 02/04/2025 | Mất nếu bị xoá hoặc ghi đè |
| `/terms.html` | Trang điều khoản thật, 51.463 byte | Mất nếu bị xoá hoặc ghi đè |
| `/.well-known/apple-app-site-association` | 150 byte, sha256 bắt đầu bằng `9af1665646621e2b` | Link mở app trên iPhone và iPad hỏng nếu mất hoặc đổi nội dung |
| `/.well-known/assetlinks.json` | 441 byte, sha256 bắt đầu bằng `1c7cf2ec84650837` | Link mở app trên Android hỏng nếu mất hoặc đổi nội dung |
| `/get.html`, `/co/15`, `/g/gallery/1/0`, `/app?path=search`, `/purchases`, `/search`, `/favicon.ico`, `/robots.txt`, `/sitemap.xml` | Cùng trang chủ cũ, mã 200 | `/get.html` thành trang mới; các đường dẫn còn lại ra 404 nếu máy chủ không có luật dự phòng |

- Mã của trang cũ chứa hai đường API, `/api/newsletter/subscribe` và `/api/contact`. Trang mới không gọi API nào; giữ nguyên hai đường này để không mất dữ liệu đã nhận.
- Phía máy chủ chưa kiểm: cần mã server Express và danh sách file trong thư mục public của artasy.net (không nằm trong repo này); mới thử 14 đường dẫn, và không gửi POST thử để khỏi tạo dữ liệu thật.
- Đọc ngày 30/10/2026 bằng GET và HEAD, không gửi dữ liệu lên.

---

## 4. Các bước chuyển và cách quay lại

Chuyển theo thứ tự này để link của store và của app không bị gián đoạn.

1. Sao lưu thư mục public đang chạy: bản build Vite trong `/assets/`, `privacy.html`, `terms.html` và `.well-known/`.
2. Đưa bộ file chạy lên một đường dẫn hoặc máy chủ thử, mở `/` để xem bản mới: tiêu đề tab là "Artasy - The diary your heart paints in color".
3. Chuyển gốc `/` sang bản mới. Giữ nguyên `/privacy.html`, `/terms.html`, `/.well-known/*` và `/api/*`. Thêm luật dự phòng cho đường dẫn không có file (đề xuất `get.html`).
4. Xoá cache Cloudflare cho `/`, và cho ảnh hoặc âm thanh nếu có file bị thay.
5. Kiểm sáu điểm trong bảng dưới.
6. Quay lại khi cần: trả gốc `/` về bản sao lưu rồi xoá cache.

| Kiểm | Kết quả đúng |
| --- | --- |
| `/` | Tiêu đề tab "Artasy - The diary your heart paints in color"; cuộn hết trang, console không có lỗi |
| `/get.html` | Máy tính thấy hai nút App Store và Google Play; điện thoại được chuyển thẳng sang store |
| `/privacy.html` và `/terms.html` | Vẫn mở đúng trang chính sách và điều khoản |
| `/.well-known/apple-app-site-association` | 150 byte, sha256 bắt đầu bằng `9af1665646621e2b` |
| `/.well-known/assetlinks.json` | 441 byte, sha256 bắt đầu bằng `1c7cf2ec84650837` |
| Nút Download trên máy tính | Hiện mã QR; điện thoại quét thì sang đúng store |

---

## 5. Kết quả kiểm tra

Mọi phép kiểm đã chạy đều đạt trên bản web của main: không có lỗi trang, không có yêu cầu thất bại, không thiếu file.

| Phép kiểm | Phạm vi | Kết quả | Ngày chạy |
| --- | --- | --- | --- |
| Vừa khung màn hình (`tools/check_fit.py`) | 14 cỡ từ 2560x1440 đến 360x640; mỗi khối của trang | Mọi khối vừa một màn, không cuộn ngang | 30/10, trên bản xuất từ main |
| Kiểm tổng | Header, menu, Contact, Download và mã QR, Say hello, cửa sổ của 34 collection, chữ trên trang; máy tính và điện thoại | 32 phép đạt, 0 lỗi | 30/10 |
| Menu và nút Contact | 5 cỡ: 393x700, 375x812, 360x640, 834x1194, 1440x900 | 20 phép đạt, 0 lỗi | 30/10 |
| Cọ và texture | 14 cọ và công cụ, 13 texture: chọn được, có nét, đổi màu theo bảng màu, ảnh hỏng vẫn có nét thay | 20 phép đạt, 0 lỗi | 30/10 |
| Bảng màu | 11 bảng; màu tranh khớp bảng đã chọn | Lệch màu tối đa 0 ở cả 11 bảng | 30/10 |
| Âm thanh | 5 mood, 4 âm thanh nền, chạy lặp 40 giây không ngắt, âm lượng, tạm dừng, file hỏng | 21 phép đạt, 0 lỗi | 30/10 |
| Đo tải | Máy tính và điện thoại; mở hết cọ, texture, một collection, mã QR, nhạc | 0 lỗi trang, 0 yêu cầu thất bại, 0 file thiếu, 0 cookie | 30/10 |
| Đối chiếu với main | 468 file trong `artasy-web/` của main so với thư mục làm việc | Không khác biệt | 30/10 |

---

## 6. Mức tải

Lần mở đầu tải 0,71 MB trên máy tính và 0,78 MB trên điện thoại; dùng hết mọi tính năng cũng chỉ tới khoảng 3,5 MB.

| Bước xem trang | Yêu cầu (máy tính) | MB cộng dồn, máy tính | MB cộng dồn, điện thoại |
| --- | ---: | ---: | ---: |
| 1. Mở trang, đợi 3,5 giây | 13 | 0,71 | 0,78 |
| 2. Cuộn hết trang | 24 | 1,35 | 1,38 |
| 3. Thử hết 14 cọ và 13 texture | 51 | 2,68 | 2,72 |
| 4. Mở một collection | 61 | 3,00 | 3,13 |
| 5. Mở hộp mã QR (chỉ máy tính) | 62 | 3,06 | - |
| 6. Bật nhạc Airy kèm tiếng rừng | 64 | 3,44 | 3,51 |

- Trong 0,71 MB lần đầu có 0,18 MB phông chữ tải từ Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`), là host ngoài duy nhất; không có cookie, không có mã đo lường.
- Mọi số là bản chưa nén vì máy chủ thử chỉ phục vụ file thô; 0,19 MB chữ (HTML, CSS, JS, dữ liệu) sẽ nhỏ đi khi bật nén gzip hoặc brotli.
- Đo trên máy làm việc bằng Chromium, không giới hạn mạng: LCP 0,59 giây (máy tính) và 0,52 giây (điện thoại), CLS 0,05 và 0. Chỉ để tham khảo, chưa đo trên mạng thật.

---

## 7. Chờ quyết trước khi công khai

Tám mục dưới đây không thuộc việc của Production; mỗi mục có người quyết.

| # | Mục | Hiện trạng | Người quyết |
| --- | --- | --- | --- |
| 1 | Quyền dùng nội dung của artist | Trang hiện 34 collection: tên, bìa, 302 trang tô và 17 lời giới thiệu của artist. Checklist quyền ngày 22/10/2026 ghi chưa có văn bản xác nhận nào trong repo; quét `knowledge-base` và `product-info` của Artasy chỉ thấy ghi chú "chờ đồng ý bằng văn bản". Trang không dùng chân dung và chữ ký artist | Product |
| 2 | Quyền dùng nhạc | 5 bài. Airy, Joyful, Calm ghi tác giả Clavier-Music; app ghi "TBD" cho Cozy và Dreamy nên trang chỉ ghi tên bài. File âm thanh cắt từ bản quay màn hình, đã qua hai lần nén, kém bản gốc trong app | Product |
| 3 | Tên pháp nhân | Chân trang ghi "ARTASY COMPANY LIMITED"; trang `/terms.html` đang chạy ghi bên vận hành là "EUP TECHNOLOGY.,JSC." | Pháp chế |
| 4 | Năm bản quyền | Chân trang ghi "© 2025", hôm nay là 2026 | Pháp chế |
| 5 | Link chính sách và điều khoản | Chân trang mới chưa có link tới `/privacy.html` và `/terms.html`; hai trang này đang chạy | MKT |
| 6 | Đo lường | Link store là link thuần, không có mã chiến dịch; trang không gắn GA4 hay công cụ đo nào nên chưa biết lượt cài đến từ web | MKT |
| 7 | Thẻ chia sẻ và biểu tượng | Chưa có favicon, ảnh chia sẻ (`og:image`), `canonical`, `robots.txt`, `sitemap.xml`; máy chủ hiện trả trang chủ cho `/favicon.ico`, `/robots.txt`, `/sitemap.xml` | MKT chọn ảnh; Production đặt file |
| 8 | Ô nhận email | Mã trang cũ có API newsletter và API liên hệ; trang mới không có ô nhận email (bỏ ngày 29/10 theo yêu cầu), liên hệ qua artasyteam@gmail.com và mạng xã hội | MKT |

---

## 8. Chưa kiểm tra

Các mục này chưa chạy; mỗi dòng ghi lý do.

| Chưa kiểm | Vì sao |
| --- | --- |
| Safari, Firefox và thiết bị thật | Máy làm việc chỉ có Chromium (Playwright); điện thoại chỉ giả lập bằng Chromium |
| Tốc độ trên mạng thật (Lighthouse, PageSpeed) | Mới đo trên máy làm việc, không giới hạn mạng |
| Kiểm tra truy cập chính thức (axe, trình đọc màn hình) | Chưa chạy công cụ nào; trang có nhãn aria và tôn trọng chế độ giảm chuyển động nhưng chưa có số đo |
| API `/api/*` phía máy chủ | Mã server Express của artasy.net không nằm trong repo; không gửi POST thử để khỏi tạo dữ liệu thật |
| Máy chủ thử (staging) | Chưa có địa chỉ thử; mọi phép kiểm chạy trên máy làm việc với bản xuất của main |
| Mở thẳng một collection trong app trên iPhone và iPad | Trang web không biết máy đã cài app chưa nên không mở thẳng được; cần link scheme riêng hoặc host link riêng của app, Artasy chưa có |

---

## 9. Nguồn

| Mục | Nơi lấy |
| --- | --- |
| Mã | Repo `eup-repo/eUp-Marketing-Agents`, thư mục `artasy-web/`, nhánh `main`. Commit gộp `b1f54f66` (29/10/2026 22:58, Leader MKT - LuongTD); nội dung web trùng commit `ac8f5f10`, đã đối chiếu từng file bằng `git archive` và `diff -rq` |
| Người yêu cầu | MKT - TrangDMT (các phiên làm web 28-29/10/2026); gộp vào main: Leader MKT - LuongTD |
| Tài liệu bảo trì | `artasy-web/README.md` (cách dựng lại dữ liệu collection, cọ, âm thanh) |
| Máy chủ hiện tại | Đọc ngày 30/10/2026 bằng GET và HEAD trên artasy.net, không gửi dữ liệu |
| Quyền nội dung | `products/AA/product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md` và `leader-feedback.md` cùng thư mục `aso-showcase` |
| Phép kiểm | `artasy-web/tools/check_fit.py` nằm trong repo; bài kiểm tổng, menu, cọ, bảng màu, âm thanh và đo tải là script tạm của phiên làm việc, chưa đưa vào repo |
