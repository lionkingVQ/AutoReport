# Báo cáo bàn giao Production — Website Artasy (artasy-web), bản làm lại cozy diary 10/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** MKT - TrangDMT
**Phân tích bởi:** Claude Code (phiên làm web Artasy)
**Period so sánh:** không áp dụng (bàn giao kỹ thuật, không phải báo cáo số liệu kinh doanh)
**Nguồn dữ liệu:** thư mục `artasy-web/` trên nhánh `trangdmt` (commit `50501597`); đọc chỉ-đọc https://artasy.net ngày 2026-11-10; đo bằng Playwright Chromium
**Scope:** website tĩnh `artasy-web/`: bản làm lại theo định hướng cozy diary (MKT chốt 06/11/2026) và các bản sửa 09 đến 10/11/2026, so với bản đang chạy trên artasy.net; không gồm app, không gồm máy chủ artasy.net
**Thay thế báo cáo:** `all_brand_all_20261104_web-production-HANDOFF.md` (bản cập nhật 04/11/2026)

---

## 0. Chốt

- **Tình hình:** artasy.net đang chạy bản 04/11 (`app.js` trùng từng byte với commit `ab1bc55c`, dòng đầu trang là "The diary your heart paints in color."). Bản mới làm lại giao diện theo định hướng cozy diary: 6 file chạy đổi, 20 file thêm, 2 file video bỏ; bộ chạy từ 419 file (17,2 MB) thành 437 file (18,1 MB).
- **Việc P1:** chép đè bộ file trong `deploy/` của gói mới lên máy chủ (6 file ở gốc, thêm thư mục `fonts/`, bổ sung `img/`), rồi xóa cache Cloudflare cho `/` và `/get.html`. Không động vào các file của store và app (mục 1, bước 3).
- **Cần quyết:** ảnh màn đầu có phần do AI mở rộng (MKT, Leader); quyền dùng nội dung artist và nhạc (Product); chữ trên trang là bản MKT chốt, chưa Leader duyệt; tên pháp nhân và năm bản quyền ở chân trang (Pháp chế); giữ hay tắt hai thứ Cloudflare chèn vào trang (MKT).
- **Rủi ro lớn nhất:** trang HTML trả `cache-control: max-age=14400` (4 giờ) và các file chạy giữ nguyên địa chỉ (`app.js`, `style.css`: máy chủ bỏ qua phần `?v=`), nên khách đã mở trang trong 4 giờ trước giờ đưa lên có thể nhận HTML cũ ghép với JS và CSS mới; xử lý ở mục 1, bước 4.
- **Khác bản gửi trước trong ngày 10/11 (commit `de67d716`):** khối Your diary làm lại theo từng thứ trong tuần (thêm 3 file ảnh trong `img/diary/`) và bỏ chữ "Premium optional" ở hai chỗ; các phần khác giữ nguyên.

---

## 1. Bản mới khác bản đang chạy ở đâu

| Phần | Bản đang chạy (04/11) | Bản mới |
| --- | --- | --- |
| Tiêu đề tab và dòng đầu | "Artasy - The diary your heart paints in color" và "The diary your heart paints in color." | "Artasy - Your cozy coloring diary" và "The cozy diary your heart paints in color." |
| Bố cục | Các khối cũ (Our story, Little ways, Color a page, dải timelapse có video) | Màn đầu rừng mâm xôi với một nút "Pick a page"; Our story có thanh trượt trang trắng sang trang có màu; Make it yours (11 bảng màu, 14 cọ và công cụ, 13 texture); Your diary (bảy thẻ: mỗi thứ trong tuần một trang, sáu ngày trước đã tô, trang hôm nay trắng và bấm để tô); Soundscape (5 bản nhạc, 4 âm thanh nền); Collections ở cuối trang; chân trang |
| Phông chữ | Google Fonts (2 chỗ gọi `fonts.googleapis.com` trong trang đang chạy) | Tự host `fonts/petrona.woff2` và `fonts/manrope.woff2`, kèm giấy phép OFL; khi tải trang không có request nào tới máy chủ ngoài (chỉ có link bấm tới store, mạng xã hội, Gmail ở hộp Say hello và `artasy.net`) |
| Video | 2 file `.mp4` trong `video/` | Bỏ; bản mới không dùng video |
| `get.html` | Phông Google Fonts, màu cũ | Phông tự host, màu thương hiệu; phông địa chỉ từ gốc site (`/fonts/...`) vì server cũng trả trang này ở `/co/<id>` (mục 2) |
| Mã QR trên máy tính (nút "Pick a page") | Trỏ tới `get.html` cùng thư mục | Không đổi: trỏ tới `get.html` cùng thư mục, nên trên artasy.net là `https://artasy.net/get.html` |

Các bản sửa 09 đến 10/11 nằm trong bản mới:

- **Thanh trượt trang trắng sang trang có màu:** mượt, kéo hết cỡ về hai đầu (trang trắng hoàn toàn, trang đủ màu); không còn vòng lặp chạy khi không ai chạm.
- **Hàng bảng màu:** tên không đè nhau ở mọi mức zoom và ở iPad dọc; cửa sổ quá hẹp thì hàng vuốt ngang.
- **Nút màn đầu:** một nút "Pick a page" (có biểu tượng tải) dẫn tới App Store, Google Play hoặc hộp mã QR theo thiết bị.
- **Cửa sổ collection hết giật:** bỏ `backdrop-filter: blur(8px)` của lớp `.sheet` (số đo ở mục 4). Nền cửa sổ nay là lớp tối phẳng; ảnh bìa của collection mở lần trước không còn hiện lên khi bìa mới đang tải.
- **`get.html` giữ phông ở `/co/<id>`:** địa chỉ phông viết từ gốc site. Kiểm ở dev server giả lập việc server trả trang ở đường dẫn sâu: `/co/15` và `/g/gallery/1/0` trước khi sửa đều 404 hai file phông và mất phông, sau khi sửa tải đủ.
- **Your diary theo từng thứ trong tuần (10/11):** mỗi thứ có trang riêng (thứ Hai bàn có đèn, thứ Ba cốc cacao, thứ Tư bồn tắm bọt, thứ Năm lò sưởi, thứ Sáu lều chăn, thứ Bảy nướng bánh, Chủ nhật ngủ trưa). Bảy thẻ là sáu ngày trước hôm nay và hôm nay, tính theo đồng hồ và múi giờ của chính khách (không cố định thứ nào; bản đang chạy cũng tính ngày theo khách nhưng gắn tranh theo vị trí chứ không theo thứ); hiệu ứng nở màu chạy riêng từng thẻ khi thẻ vào màn hình; trang hôm nay trắng với nút "Color it", bấm hay chạm thì tự tô. Máy tính bảng dọc xếp 4 + 3, điện thoại vuốt ngang.
- **Bỏ "Premium optional" (10/11, MKT yêu cầu):** hai chỗ (dưới nút màn đầu và dưới nút ở Your diary); trang chỉ còn "Free to start".

File đổi so với bản đang chạy (411 file còn lại giữ nguyên, gồm 401 file `img/`, 9 file `audio/`, 1 file `vendor/`):

| Loại | Số file | Gồm |
| --- | ---: | --- |
| Đổi | 6 | `index.html`, `style.css` (`?v=56`), `app.js` (`?v=49`), `logo.js` (`?v=14`), `collections-data.js` (`?v=3`), `get.html` |
| Thêm | 20 | `fonts/` 4 file (2 `woff2`, 2 giấy phép OFL); `img/hero.webp` (430.892 byte) và `img/hero-s.webp` (182.686 byte); `img/diary/` 14 file (7 trang đã tô, 7 lớp nét; 586.386 byte) |
| Bỏ | 2 | `video/leafslide.mp4`, `video/sardine.mp4` |

`collections-data.js` đổi 10 tên trang (bỏ chữ child, healing); phần còn lại của dữ liệu collection giữ nguyên.

**Đưa lên:**

1. **Sao lưu:** bộ đang chạy trùng với thư mục `deploy/` của gói `Artasy-web-ban-giao-20261104.zip`; giữ gói đó để quay lại.
2. **Chép đè:** toàn bộ `deploy/` của gói mới (6 file ở gốc, `img/`, `audio/`, `vendor/`, và thư mục `fonts/` mới) lên gốc web. Trang mới không dùng `video/`: xóa hay giữ đều không hại.
3. **Không động vào:** `/.well-known/apple-app-site-association`, `/.well-known/assetlinks.json`, `/privacy.html`, `/terms.html` và `/api/*`. Gói này không chứa chúng; mất hai file `.well-known` thì link mở app từ quảng cáo và tin nhắn hỏng.
4. **Cache:** xóa cache Cloudflare cho `/` và `/get.html` (hai file không có `?v=`). `style.css?v=56`, `app.js?v=49`, `logo.js?v=14`, `collections-data.js?v=3` có địa chỉ mới nên tự tải bản mới. Đưa lên vào giờ ít khách, hoặc hạ `max-age` của `/` xuống vài phút trước giờ đưa lên, để rút ngắn thời gian khách còn giữ HTML cũ.
5. **Kiểm sau khi đưa lên:**
   - Mở `/`: tab ghi "Artasy - Your cozy coloring diary", dòng đầu "The cozy diary your heart paints in color.", một nút tím "Pick a page".
   - Network không có request tới `fonts.googleapis.com` hay `fonts.gstatic.com`; `/fonts/petrona.woff2` và `/fonts/manrope.woff2` trả 200, kiểu `font/woff2`.
   - Máy tính bấm "Pick a page": hiện mã QR, dòng dưới mã ghi `artasy.net/get.html`.
   - `/get.html` và `/co/15` hiện trang "Get Artasy" bằng phông Petrona (không rơi về phông hệ thống).
   - Mở một collection, bật bản nhạc Cozy, bấm "Say hello" (Cloudflare đang che địa chỉ email, xem mục 2).
   - Cuộn tới Your diary: bảy thẻ, thẻ cuối ghi TODAY và đúng thứ hôm nay, sáu thẻ trước nở màu; bấm "Color it" thì trang hôm nay tự tô. Muốn thấy thứ khác: đổi ngày của máy rồi tải lại trang.
   - Hai file `.well-known` và `/privacy.html`, `/terms.html` vẫn đúng như bảng mục 2.
6. **Quay lại khi cần:** chép lại `deploy/` của gói 04/11 (419 file), rồi xóa cache `/` và `/get.html`.

Mã nguồn nằm trên nhánh `trangdmt` (commit `50501597`), chưa gộp vào `main`; gói kèm theo báo cáo này chứa đúng bản đó.

---

## 2. Trang artasy.net đang chạy (đọc 10/11/2026)

Trang đang chạy là bản 04/11; mọi file mà store và app dựa vào vẫn nguyên so với báo cáo trước.

| Đường dẫn | Hiện trả | Ghi chú |
| --- | --- | --- |
| `/` | 200, 20.005 byte | Bản 04/11: `app.js?v=44`, `style.css?v=51`, `logo.js?v=13`, `collections-data.js?v=2` |
| `/privacy.html` | 200, 37.895 byte | Không đổi so với 04/11 |
| `/terms.html` | 200, 51.463 byte | Không đổi; bên vận hành ghi "EUP TECHNOLOGY.,JSC." |
| `/.well-known/apple-app-site-association` | 200, 150 byte, sha256 bắt đầu `9af1665646621e2b` | Không đổi |
| `/.well-known/assetlinks.json` | 200, 441 byte, sha256 bắt đầu `1c7cf2ec84650837` | Không đổi |
| `/get.html` | 200, 3.194 byte | Bản 04/11 (phông Google Fonts) |
| `/co/15`, `/g/gallery/1/0`, `/app?path=search` | 200, 3.194 byte | Cùng nội dung `get.html`: server trả trang "Get Artasy" ở các đường dẫn này |
| `/favicon.ico`, `/sitemap.xml` | 404 (915 byte) | Chưa có file |
| `/robots.txt` | 200, 1.248 byte | Do Cloudflare tạo, không phải file của web |
| `/fonts/petrona.woff2`, `/img/hero.webp`, `/img/diary/1980040001.webp` | 404 | File mới của bản này, chưa đưa lên |
| `/video/sardine.mp4` | 200, 156.070 byte | Bản mới không dùng |

Đối chiếu file chạy với lịch sử mã: `app.js` trùng commit `ab1bc55c`; `style.css` trùng commit `ac8f5f10`; `logo.js` trùng commit `7868af34`; `collections-data.js` trùng commit `2a391352` (hai file sau, và `style.css`, chưa đổi từ lần bàn giao trước).

Trang HTML đang chạy vẫn có ba thứ do Cloudflare chèn vào (đếm 3 chỗ trong `/`): che địa chỉ email (đổi `mailto:` thành `/cdn-cgi/l/email-protection#...`), mã đo Cloudflare Insights (`static.cloudflareinsights.com`), mã giải email. Cache: `/` trả `cache-control: max-age=14400` và `cf-cache-status: DYNAMIC`; `style.css` và `app.js` trả `max-age=14400` và `HIT`. Để tắt hai thứ đầu: Cloudflare, mục Scrape Shield (Email Address Obfuscation) và mục Web Analytics. Người quyết giữ hay tắt: MKT.

---

## 3. Đưa gì lên

Bộ file chạy gồm 6 file ở gốc và 4 thư mục, 437 file, 18,1 MB (19.023.213 byte); ba mục còn lại chỉ dùng để làm việc.

| Nhóm | Đường dẫn | Số file | Ghi chú |
| --- | --- | ---: | --- |
| Đưa lên | `index.html`, `get.html`, `style.css`, `app.js`, `logo.js`, `collections-data.js` | 6 | Cả sáu file đều đổi |
| Đưa lên | `img/` | 417 | 370 ảnh collection, 27 mặt nạ cọ và ảnh ghép cho chip, 14 ảnh Your diary, 2 ảnh màn đầu, 4 ảnh tô thử và thanh trượt |
| Đưa lên | `audio/` | 9 | 5 bản nhạc và 4 âm thanh nền, chỉ tải khi khách bấm chọn |
| Đưa lên | `fonts/` | 4 | Thư mục mới: 2 phông `woff2` (83.064 byte) và 2 giấy phép OFL |
| Đưa lên | `vendor/` | 1 | Thư viện mã QR (MIT), chỉ tải khi khách dùng máy tính bấm "Pick a page" |
| Bỏ lại | `README.md`, `.gitignore`, `tools/`, `data/` | 55 | Tài liệu, script dựng lại và kiểm tra, dữ liệu nguồn; không đưa lên máy chủ công khai |

---

## 4. Kết quả kiểm tra

Mọi phép kiểm đều đạt. Chạy ở bản gửi (commit `50501597`) trừ hai phép nêu ngày chạy: độ mượt Collections và phông `get.html` chạy ở commit trước, phần mã liên quan không đổi từ đó.

| Phép kiểm | Phạm vi | Kết quả | Ngày chạy |
| --- | --- | --- | --- |
| Chữ đè chữ, chữ bị khung cắt, chữ tràn khỏi thẻ hoặc màn hình, hai khối nối tiếp nhau mà chồng lên nhau, cuộn ngang (`tools/check_layout.py`) | 38 cỡ màn hình từ 320x568 đến 3200x1800 theo pixel CSS, gồm các mức zoom 50% đến 200%; mỗi cỡ: 7 khối, tab Textures, 4 hộp nổi (collection, collection có lời dài, mã QR, Say hello), menu | 0 lỗi | 10/11 |
| Vừa khung màn hình (`tools/check_fit.py`) | 14 cỡ từ 2560x1440 đến 360x640 | Mọi khối vừa một màn (điện thoại tới 1,5 màn), không cuộn ngang | 10/11 |
| Thao tác | 51 phép: 11 bảng màu, cọ và texture, nhạc và âm thanh nền, 34 thẻ collection và cửa sổ, QR, Say hello, thanh trượt, Your diary, chế độ giảm chuyển động; máy tính và iPhone giả lập | 51 đạt, 0 lỗi; không request lỗi, không lỗi console, không gọi máy chủ ngoài | 10/11 |
| Your diary theo từng thứ (script tạm, đồng hồ giả lập) | 7 thứ trong tuần (Hai 9/11 đến Chủ nhật 15/11/2026); cùng một thời điểm ở hai múi giờ (Asia/Ho_Chi_Minh, America/Los_Angeles); màu nở từng thẻ (máy tính, điện thoại vuốt); bấm trang hôm nay (chuột, chạm); giảm chuyển động; chạy trên bản chạy riêng và trên bản một file | 38 phép đạt: mỗi thứ ra đúng chuỗi sáu ngày trước cộng hôm nay, đúng trang và tên; cùng lúc Ho Chi Minh là thứ Ba còn Los Angeles là thứ Hai; sáu thẻ nở lần lượt từ trái sang phải; trang hôm nay chờ tới khi bấm | 10/11 |
| Độ mượt khi ảnh Collections hiện (Chromium, CPU chậm 4 lần, khoảng 130 đến 180 khung mỗi lần, cache trống) | Kệ hiện vào màn hình, cuộn ngang kệ, mở collection 14, 9 và 6 trang, cuộn trong cửa sổ collection | Trước sửa: mở collection có 3 đến 5 khung quá 34 ms (tệ nhất 67 ms), cuộn trong cửa sổ có 7 khung. Sau sửa: 0 khung quá 34 ms ở cả hai. Kệ ngay từ đầu đều 16,7 ms. Bỏ bóng đổ ảnh hay hiệu ứng hiện dần thì không đổi; chỉ bỏ `backdrop-filter` mới hết giật | 10/11 |
| Bìa collection trên mạng chậm (độ trễ 700 ms) | Mở collection thứ hai ngay sau collection thứ nhất | Bìa cũ ẩn trong lúc bìa mới tải, bìa mới hiện đủ khi xong | 10/11 |
| Phông `get.html` ở đường dẫn sâu | `/get.html`, `/co/15`, `/g/gallery/1/0` (dev server giả lập việc server trả trang) | Cả ba tải đủ phông, không request lỗi | 10/11 |
| Chrome thật của MKT (macOS) mở link xem thử | Nút màn đầu, thanh trượt | Một nút "Pick a page"; thanh trượt kéo hết được hai đầu | 09/11 |
| Chrome thật của MKT (macOS) mở link xem thử bản mới | Your diary | Bảy thẻ đúng thứ, sáu trang đã nở màu; bấm "Color it" thì trang hôm nay tô màu | 10/11 |
| Đối chiếu bản đang chạy với lịch sử mã | `app.js`, `style.css`, `logo.js`, `collections-data.js` trên artasy.net so với mọi commit từng sửa chúng | Cả bốn khớp từng byte với một commit | 10/11 |

---

## 5. Mức tải

Đo trên bản gửi, cache trống, bằng dev server, chưa nén; bước 1 điện thoại màn 3x.

| Bước xem trang | Yêu cầu (máy tính) | MB cộng dồn, máy tính | MB cộng dồn, điện thoại |
| --- | ---: | ---: | ---: |
| 1. Mở trang, đợi 3,5 giây | 30 | 1,66 | 1,66 |
| 2. Cuộn hết trang | 53 | 1,96 | 1,93 |
| 3. Thử hết cọ và texture | 87 | 3,30 | 3,27 |
| 4. Mở một collection | 99 | 3,52 | 3,69 |
| 5. Mở hộp mã QR (chỉ máy tính) | 105 | 3,57 | - |
| 6. Bật nhạc Airy kèm tiếng rừng | 114 | 3,95 | 4,07 |

- **Bước 1 gồm (máy tính):** 14 ảnh Your diary 0,56 MB, ảnh màn đầu `hero.webp` 0,41 MB, ảnh thanh trượt và trang tô thử 0,41 MB, mã trang (`app.js`, `logo.js`, `collections-data.js`) 0,14 MB, phông 0,08 MB, `style.css` 0,04 MB, HTML 0,01 MB. Điện thoại màn 2x chọn `hero-s.webp` (0,17 MB) nên bước 1 là 1,42 MB.
- **So với bản trước:** bước 1 là 0,71 MB ở lần đo 30/10 (gồm 0,18 MB phông tải từ Google Fonts). Bản mới tải lần đầu nhiều hơn 0,95 MB vì ảnh màn đầu và ảnh Your diary; không còn request nào tới Google Fonts.
- Số đo chưa nén, trên máy làm việc bằng Chromium, không giới hạn mạng; chưa đo trên mạng thật.

---

## 6. Chờ quyết trước khi công khai

Mười một mục dưới đây không thuộc việc của Production; mỗi mục có người quyết.

| # | Mục | Hiện trạng | Người quyết |
| --- | --- | --- | --- |
| 1 | Quyền dùng nội dung của artist | Trang hiện 34 collection: tên, bìa, 302 trang tô và lời giới thiệu của artist. Checklist quyền ngày 22/10/2026 ghi chưa có văn bản xác nhận nào trong repo. Trang không dùng chân dung và chữ ký artist | Product |
| 2 | Quyền dùng nhạc | 5 bài. Airy, Joyful, Calm ghi tác giả Clavier-Music; app ghi "TBD" cho Cozy và Dreamy nên trang chỉ ghi tên bài. File âm thanh cắt từ bản quay màn hình, đã qua hai lần nén | Product |
| 3 | Ảnh màn đầu | Ảnh rừng mâm xôi là Header App Store 21:9, hai bên do GPT Image mở rộng (Leader duyệt cho header store 23/10/2026; luật "không ảnh AI" từ 28/10 áp cho hero mail và minh hoạ). Đổi ảnh không phải sửa mã: `python3 tools/build_hero.py <ảnh 21:9>` | MKT, Leader |
| 4 | Câu chữ trên trang | Câu thương hiệu, mission, vision và brand story là bản MKT chốt 06/11/2026, chưa Leader duyệt; định vị v1 và giọng v1 trong repo chưa đổi | Leader |
| 5 | Miễn phí hay không | Trang chỉ ghi "Free to start" (MKT bỏ "Premium optional" ngày 10/11/2026); chưa hứa phần nào của bảng màu và Color Peek là miễn phí | Product |
| 6 | Tên pháp nhân | Chân trang ghi "ARTASY COMPANY LIMITED (ARTASY CO., LTD)"; `/terms.html` đang chạy ghi bên vận hành là "EUP TECHNOLOGY.,JSC." | Pháp chế |
| 7 | Năm bản quyền | Chân trang ghi "© 2025", hôm nay là 2026 | Pháp chế |
| 8 | Link chính sách và điều khoản | Chân trang chưa có link tới `/privacy.html` và `/terms.html`; hai trang này đang chạy | MKT |
| 9 | Đo lường | Link store là link thuần, không có mã chiến dịch; ngoài mã đo Cloudflare Insights do Cloudflare chèn (mục 2), trang không gắn công cụ đo nào, nên chưa biết lượt cài đến từ web | MKT |
| 10 | Thẻ chia sẻ và biểu tượng | Trang chưa có favicon, `apple-touch-icon`, `og:*`, `twitter:*`, `canonical`; `/favicon.ico` và `/sitemap.xml` trả 404 | MKT chọn ảnh; Production đặt file |
| 11 | Ô nhận email | Trang không có ô nhận email (bỏ ngày 29/10 theo yêu cầu); liên hệ qua artasyteam@gmail.com và mạng xã hội | MKT |

---

## 7. Chưa kiểm tra

Các mục này chưa chạy; mỗi dòng ghi lý do.

| Chưa kiểm | Vì sao |
| --- | --- |
| Safari, Firefox và thiết bị thật (iPhone, iPad) | Máy làm việc chỉ có Chromium (Playwright); bản WebKit của công cụ kiểm không mở được trang trên máy này; điện thoại chỉ giả lập bằng Chromium |
| Độ mượt trên máy thật | Số khung hình ở mục 4 đo bằng Chromium giả lập CPU chậm 4 lần, chưa đo trên máy thật |
| Tốc độ trên mạng thật (Lighthouse, PageSpeed) | Mới đo trên máy làm việc, không giới hạn mạng |
| Bản mới sau khi Cloudflare xử lý | Chưa đưa lên máy chủ nên chưa thấy: nút "Say hello" và email ở chân trang bị Cloudflare đổi như mục 2, kiểm lại sau khi đưa lên |
| Kiểm tra truy cập chính thức (axe, trình đọc màn hình) | Chưa chạy công cụ nào; trang có nhãn aria và tôn trọng chế độ giảm chuyển động nhưng chưa có số đo |
| Mở thẳng một collection trong app trên iPhone và iPad | Trang web không biết máy đã cài app chưa nên không mở được thẳng; cần link scheme riêng hoặc host link riêng của app, Artasy chưa có |

---

## 8. Nguồn

| Mục | Nơi lấy |
| --- | --- |
| Mã | Repo `eup-repo/eUp-Marketing-Agents`, thư mục `artasy-web/`, nhánh `trangdmt`, commit `50501597`; 9 commit đổi `artasy-web/` kể từ bản đang chạy (`ab1bc55c`): `85fad9f6` làm lại cozy diary 06/11, `4a9fab57`, `3d9d3b36`, `cc5a73f4`, `7d95a20b` (thanh trượt, bảng màu, nút màn đầu), `f01b00cf` (công cụ bản một file), `b15f52f8` (cửa sổ collection hết giật), `de67d716` (phông `get.html`), `50501597` (Your diary theo từng thứ, bỏ "Premium optional") |
| Định hướng thiết kế | `products/AA/Reports/Brand/all_brand_all_20261106_cozy-diary-direction-web-HANDOFF.md` |
| Người yêu cầu | MKT - TrangDMT |
| Tài liệu bảo trì | `artasy-web/README.md` (cách dựng lại dữ liệu, quy tắc chữ không dính liền, quy tắc không làm mờ nền cửa sổ nổi, quy tắc địa chỉ phông của `get.html`) |
| Máy chủ hiện tại | Đọc ngày 10/11/2026 bằng GET và HEAD trên artasy.net, không gửi dữ liệu |
| Quyền nội dung | `products/AA/product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md` |
| Phép kiểm | `artasy-web/tools/check_fit.py` và `artasy-web/tools/check_layout.py` nằm trong repo; bài thao tác, đo khung hình và đo mức tải là script tạm của phiên làm việc, chưa đưa vào repo |
| Bản xem thử một file | `artasy-web/tools/build_single.py` gộp cả trang thành một file HTML để gửi xem nội bộ; không phải bản đưa lên máy chủ |
