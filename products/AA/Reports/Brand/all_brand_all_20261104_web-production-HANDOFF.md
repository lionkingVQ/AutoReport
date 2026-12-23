# Báo cáo bàn giao Production — Website Artasy (artasy-web), bản cập nhật 04/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-04
**Yêu cầu bởi:** MKT - TrangDMT
**Phân tích bởi:** Claude Code (phiên làm web Artasy)
**Period so sánh:** không áp dụng (bàn giao kỹ thuật, không phải báo cáo số liệu kinh doanh)
**Nguồn dữ liệu:** thư mục `artasy-web/` trên nhánh `trangdmt` (commit `ab1bc55c`); đọc chỉ-đọc https://artasy.net ngày 2026-11-04; đo bằng Playwright Chromium
**Scope:** website tĩnh `artasy-web/`: bản sửa chữ dính liền so với bản đang chạy trên artasy.net; không gồm app, không gồm máy chủ artasy.net
**Thay thế báo cáo:** `all_brand_all_20261030_web-production-HANDOFF.md` (bàn giao lần đầu, 30/10/2026)

---

## 0. Chốt

- **Tình hình:** artasy.net đang chạy đúng bản web của `main` (CSS và JS khớp từng byte); ba tiêu đề dính chữ trên màn hình laptop ("cornerfor", "toenjoy", "pageto") là lỗi của mã web và đã sửa ở bản mới.
- **Việc P1:** chép đè 2 file `index.html` và `app.js` từ gói mới lên máy chủ, rồi xóa cache Cloudflare cho `/`. Các file khác giữ nguyên.
- **Cần quyết:** giữ hay tắt hai thứ Cloudflare đang chèn vào trang (che email, mã đo Insights); quyền dùng nội dung artist và nhạc vẫn chờ Product.
- **Rủi ro lớn nhất:** trang HTML đang được cache 4 giờ, nên khách vẫn nhận bản cũ cho tới khi xóa cache.

---

## 1. Cập nhật 04/11/2026: sửa chữ dính liền

Lỗi nhìn thấy trên màn hình: khi cửa sổ trình duyệt rộng từ 900 px và cao tới 860 px (đa số laptop; Chrome trên MacBook 1440x900 chỉ cao khoảng 780 px), một luật CSS ở cuối `style.css` ẩn dấu xuống dòng trong ba tiêu đề. Mã web không có dấu cách ở chỗ đó, nên hai dòng dính thành một chữ. Đã xác nhận trên artasy.net ngày 04/11 ở cửa sổ 1440x780.

| Tiêu đề | Trước khi sửa (cửa sổ rộng từ 900, cao tới 860) | Sau khi sửa |
| --- | --- | --- |
| Our story | A cozy cornerfor every kind of day. | A cozy corner for every kind of day. |
| Little ways | Little ways toenjoy your time | Little ways to enjoy your time |
| Color a page | From a blank pageto your own colors | From a blank page to your own colors |

Lỗi thứ hai, chỉ lộ ra khi trình duyệt dịch trang, bật chế độ đọc hoặc trình đọc màn hình lấy chữ thô: có 158 chỗ mà hai phần tử có chữ nằm cạnh nhau chỉ tách bằng kiểu dáng, không có khoảng trắng thật, nên thành "Colorpages drawn by real artists" hay "CozySoft piano". Bản sửa thêm khoảng trắng ở cả hai lỗi; bố cục không đổi.

| Chỗ bị dính khi đọc chữ thô | Số chỗ | Chữ thô trước khi sửa |
| --- | --- | --- |
| Dải Color, Listen, Unwind | 3 | Colorpages drawn by real artists |
| Thẻ collection: tên, artist, mô tả, nút "See the story" | 34 thẻ x 3 | Bong Yemby wa.heiheaInspired by timeworn... |
| Nút bảng màu | 10 | Rustic AutumnBasicGarden Pop |
| Nút cọ và texture | 25 | Ball PenBrushPencil |
| Mood (tên và dòng mô tả) và các nút mood | 9 | CozySoft pianoAiryLofi beat |
| Nút âm thanh nền | 3 | NightRainForest |
| Dải timelapse | 1 | ...sardine canA sleepy gnome... |
| Link chân trang (Explore, mạng xã hội) | 5 | Our storySoundsArtists |

Hai file đổi so với gói 30/10 (417 file còn lại giữ nguyên, khớp từng byte):

| File | Đổi gì |
| --- | --- |
| `index.html` | Thêm dấu cách trước `<br>` trong ba tiêu đề (sửa lỗi nhìn thấy) và trong chân trang; thêm khoảng trắng giữa các phần tử có chữ ở dải Color, Listen, Unwind và link chân trang; đổi `app.js?v=43` thành `app.js?v=44` |
| `app.js` | Thêm khoảng trắng khi dựng bảng màu, nút cọ và texture, mood, âm thanh nền, thẻ collection, ảnh trong cửa sổ collection và dải timelapse |

**Đưa lên:**

1. Chép đè hai file trên (trong `deploy/` của gói mới) lên máy chủ. Không động vào file khác.
2. Xóa cache Cloudflare cho `/`, vì HTML đang cache 4 giờ. `app.js` đã đổi địa chỉ (`?v=44`) nên tự tải bản mới.
3. Kiểm: mở `/` ở cửa sổ cao dưới 860 px (thu nhỏ cửa sổ trình duyệt cũng được); ba tiêu đề phải có dấu cách như cột "Sau khi sửa" ở trên. Dịch trang sang tiếng Việt thì dải Color, Listen, Unwind đọc "Color pages drawn by real artists".
4. Quay lại khi cần: chép lại hai file cũ từ gói 30/10, rồi xóa cache `/`.

Mã nguồn bản sửa nằm trên nhánh `trangdmt` (commit `ab1bc55c`), chưa gộp vào `main`; gói kèm theo báo cáo này chứa đúng bản đó.

---

## 2. Trang artasy.net đang chạy (đọc 04/11/2026)

Trang đang chạy là bản web của `main`. Các file mà store và app dựa vào vẫn còn nguyên so với 30/10.

| Đường dẫn | Hiện trả | So với 30/10 |
| --- | --- | --- |
| `/` | Trang web mới, 19.963 byte | Đã thay trang React cũ |
| `/privacy.html` | 37.895 byte | Giữ nguyên |
| `/terms.html` | 51.463 byte | Giữ nguyên |
| `/.well-known/apple-app-site-association` | 150 byte, sha256 bắt đầu bằng `9af1665646621e2b` | Không đổi |
| `/.well-known/assetlinks.json` | 441 byte, sha256 bắt đầu bằng `1c7cf2ec84650837` | Không đổi |
| `/get.html` | Trang "Get Artasy" | Trang mới |
| `/co/15`, `/g/gallery/1/0`, `/app?path=search` | Trang "Get Artasy" | Làm theo đề xuất ở bản 30/10 |
| `/favicon.ico`, `/sitemap.xml` | 404 | Chưa có file |
| `/robots.txt` | 1.248 byte | Do Cloudflare tạo (khối Content Signals), không phải file của web |

Trang HTML đang chạy khác file trong repo ở đúng ba chỗ do Cloudflare chèn vào; CSS, JS và dữ liệu collection khớp từng byte:

- **Che địa chỉ email:** `mailto:artasyteam@gmail.com` bị đổi thành `/cdn-cgi/l/email-protection#...`, chữ email hiện "[email protected]" cho tới khi mã giải chạy. Ảnh hưởng nút "Say hello" và email ở chân trang.
- **Mã đo Cloudflare Insights:** thêm `static.cloudflareinsights.com/beacon.min.js` vào `/` và `/get.html`. Bản 30/10 ghi "không có mã đo lường" là đúng với mã web, không đúng với trang đang chạy.
- **Mã giải email:** thêm `/cdn-cgi/scripts/.../email-decode.min.js` ở cuối trang.

Để tắt: Cloudflare, mục Scrape Shield (Email Address Obfuscation) và mục Web Analytics. Người quyết giữ hay tắt: MKT.

OPTIONS vào `/api/contact` và `/api/newsletter/subscribe` nay trả 405 (30/10 trả 200 kèm trang cũ). Trang mới không gọi API nào.

---

## 3. Đưa gì lên

Bộ file chạy vẫn gồm 6 file ở gốc và 4 thư mục, 17,2 MB (18.043.186 byte); ba mục còn lại chỉ dùng để làm việc.

| Nhóm | Đường dẫn | Số file | Ghi chú |
| --- | --- | --- | --- |
| Đưa lên | `index.html`, `get.html`, `style.css`, `app.js`, `logo.js`, `collections-data.js` | 6 | `index.html` và `app.js` là hai file đổi |
| Đưa lên | `img/` | 401 | 370 ảnh collection, 26 mặt nạ cọ và 1 ảnh ghép cho chip, 4 ảnh tô thử |
| Đưa lên | `audio/` | 9 | 5 bài nhạc và 4 âm thanh nền, chỉ tải khi khách bấm chọn |
| Đưa lên | `video/` | 2 | 2 video trong mục Color a page |
| Đưa lên | `vendor/` | 1 | thư viện mã QR (MIT), chỉ tải khi khách dùng máy tính bấm Download |
| Bỏ lại | `README.md`, `tools/`, `data/` | 49 | tài liệu, script dựng lại và dữ liệu nguồn; không đưa lên máy chủ công khai |

---

## 4. Kết quả kiểm tra

Mọi phép kiểm chạy trên bản sửa đều đạt.

| Phép kiểm | Phạm vi | Kết quả | Ngày chạy |
| --- | --- | --- | --- |
| Chữ dính liền trong mã trang | Đếm các cặp phần tử có chữ nằm cạnh nhau không có khoảng trắng, kể cả phần dựng bằng JS và cửa sổ collection | Bản cũ 158 chỗ; bản sửa 0 chỗ, 0 dấu xuống dòng thiếu dấu cách | 04/11 |
| Chữ trên màn hình ở cửa sổ thấp | Ba tiêu đề ở cửa sổ 1440x780, bản đang chạy và bản sửa | Bản đang chạy: "cornerfor", "toenjoy", "pageto"; bản sửa: có dấu cách cả ba | 04/11 |
| Hình trên màn hình | So từng điểm ảnh bản cũ và bản sửa ở 5 cỡ (1440x900, 1280x720, 834x1194, 390x844, 360x640): cả trang, tab Textures, cửa sổ collection | Giống hệt ở 4 cỡ; ở 1280x720 chỉ ba tiêu đề đổi, đúng chỗ sửa. Đo vị trí 663 phần tử ở 1280x720: 0 phần tử xê dịch | 04/11 |
| Thao tác | 11 bảng màu, 27 cọ và texture, 5 mood, 4 âm thanh nền, 34 cửa sổ collection, QR, Say hello; máy tính và điện thoại | 32 phép đạt, 0 lỗi | 04/11 |
| Vừa khung màn hình (`tools/check_fit.py`) | 14 cỡ từ 2560x1440 đến 360x640 | Mọi khối vừa một màn, không cuộn ngang | 04/11 |
| Đối chiếu bản đang chạy với gói 30/10 | CSS, JS, dữ liệu collection trên artasy.net so với file trong gói | Khớp từng byte | 04/11 |
| Quét chữ chồng lên chữ trên artasy.net | 22 cỡ màn hình gồm máy tính, iPad, điện thoại dọc và ngang, cửa sổ thấp; mở cả 34 cửa sổ collection ở 4 cỡ | Không thấy chữ chồng lên chữ; nút đóng "×" của cửa sổ collection nổi lên trên chữ khi cuộn, như mọi nút đóng nổi. Phép quét này không bắt được chữ dính liền do thiếu dấu cách, nên lỗi ba tiêu đề được tìm bằng so điểm ảnh | 04/11 |

---

## 5. Mức tải

Số đo ngày 30/10 trên bản trước khi sửa; bản sửa chỉ thêm 74 byte khoảng trắng nên mức tải không đổi.

| Bước xem trang | Yêu cầu (máy tính) | MB cộng dồn, máy tính | MB cộng dồn, điện thoại |
| --- | ---: | ---: | ---: |
| 1. Mở trang, đợi 3,5 giây | 13 | 0,71 | 0,78 |
| 2. Cuộn hết trang | 24 | 1,35 | 1,38 |
| 3. Thử hết 14 cọ và 13 texture | 51 | 2,68 | 2,72 |
| 4. Mở một collection | 61 | 3,00 | 3,13 |
| 5. Mở hộp mã QR (chỉ máy tính) | 62 | 3,06 | - |
| 6. Bật nhạc Airy kèm tiếng rừng | 64 | 3,44 | 3,51 |

- Trong 0,71 MB lần đầu có 0,18 MB phông chữ tải từ Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`); trên trang đang chạy còn thêm mã đo của Cloudflare như mục 2.
- Mọi số là bản chưa nén; đo trên máy làm việc bằng Chromium, không giới hạn mạng, chưa đo trên mạng thật.

---

## 6. Chờ quyết trước khi công khai

Tám mục dưới đây không thuộc việc của Production; mỗi mục có người quyết.

| # | Mục | Hiện trạng | Người quyết |
| --- | --- | --- | --- |
| 1 | Quyền dùng nội dung của artist | Trang hiện 34 collection: tên, bìa, 302 trang tô và 17 lời giới thiệu của artist. Checklist quyền ngày 22/10/2026 ghi chưa có văn bản xác nhận nào trong repo. Trang không dùng chân dung và chữ ký artist | Product |
| 2 | Quyền dùng nhạc | 5 bài. Airy, Joyful, Calm ghi tác giả Clavier-Music; app ghi "TBD" cho Cozy và Dreamy nên trang chỉ ghi tên bài. File âm thanh cắt từ bản quay màn hình, đã qua hai lần nén | Product |
| 3 | Tên pháp nhân | Chân trang ghi "ARTASY COMPANY LIMITED"; trang `/terms.html` đang chạy ghi bên vận hành là "EUP TECHNOLOGY.,JSC." | Pháp chế |
| 4 | Năm bản quyền | Chân trang ghi "© 2025", hôm nay là 2026 | Pháp chế |
| 5 | Link chính sách và điều khoản | Chân trang chưa có link tới `/privacy.html` và `/terms.html`; hai trang này đang chạy | MKT |
| 6 | Đo lường | Link store là link thuần, không có mã chiến dịch; ngoài mã đo Cloudflare Insights do Cloudflare chèn (mục 2), trang không gắn công cụ đo nào, nên chưa biết lượt cài đến từ web | MKT |
| 7 | Thẻ chia sẻ và biểu tượng | Chưa có favicon, ảnh chia sẻ (`og:image`), `canonical`, `sitemap.xml`; `/favicon.ico` và `/sitemap.xml` trả 404 | MKT chọn ảnh; Production đặt file |
| 8 | Ô nhận email | Trang mới không có ô nhận email (bỏ ngày 29/10 theo yêu cầu); liên hệ qua artasyteam@gmail.com và mạng xã hội | MKT |

---

## 7. Chưa kiểm tra

Các mục này chưa chạy; mỗi dòng ghi lý do.

| Chưa kiểm | Vì sao |
| --- | --- |
| Đúng chỗ người báo lỗi nhìn thấy chữ dính | Chưa có ảnh chụp từ người báo lỗi. Lỗi ba tiêu đề tái hiện được trên artasy.net ở cửa sổ 1440x780 nhưng chưa xác nhận đó là chỗ họ thấy; chưa thử bằng chính trình dịch của Chrome cho 158 chỗ còn lại |
| Safari, Firefox và thiết bị thật | Máy làm việc chỉ có Chromium (Playwright); điện thoại chỉ giả lập bằng Chromium |
| Tốc độ trên mạng thật (Lighthouse, PageSpeed) | Mới đo trên máy làm việc, không giới hạn mạng |
| Kiểm tra truy cập chính thức (axe, trình đọc màn hình) | Chưa chạy công cụ nào; trang có nhãn aria và tôn trọng chế độ giảm chuyển động nhưng chưa có số đo |
| Mở thẳng một collection trong app trên iPhone và iPad | Trang web không biết máy đã cài app chưa nên không mở thẳng được; cần link scheme riêng hoặc host link riêng của app, Artasy chưa có |

---

## 8. Nguồn

| Mục | Nơi lấy |
| --- | --- |
| Mã | Repo `eup-repo/eUp-Marketing-Agents`, thư mục `artasy-web/`, nhánh `trangdmt`, commit `ab1bc55c`. Bản đang chạy trên artasy.net trùng nội dung với `main` (commit gộp `b1f54f66`, web ở `ac8f5f10`) |
| Người yêu cầu | MKT - TrangDMT |
| Tài liệu bảo trì | `artasy-web/README.md` (cách dựng lại dữ liệu, quy tắc không để chữ dính liền) |
| Máy chủ hiện tại | Đọc ngày 04/11/2026 bằng GET, HEAD và OPTIONS trên artasy.net, không gửi dữ liệu |
| Quyền nội dung | `products/AA/product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md` |
| Phép kiểm | `artasy-web/tools/check_fit.py` nằm trong repo; các bài kiểm còn lại là script tạm của phiên làm việc, chưa đưa vào repo |
