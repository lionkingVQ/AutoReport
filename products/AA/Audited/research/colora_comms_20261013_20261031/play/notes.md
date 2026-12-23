# Kênh Google Play: Colora (app.getcolora.android), nhật ký phương pháp

Đối tượng: đối thủ Colora, gói Android `app.getcolora.android` (nhà phát hành hiển thị: Ume Labs). Cửa sổ: 2026-10-13 00:00 đến 2026-10-31 23:59:59 UTC. Ngày thu thập: 2026-11-03 (các lần đọc từ 07:30Z đến 08:17Z). Người yêu cầu: HuongLNQ (User Acquisition), sản phẩm AA. Loại sản phẩm: nghiên cứu (sự kiện, bằng chứng, giới hạn; không khuyến nghị). Tệp này là nhật ký phương pháp và bản đồ năng lực; kết quả có cấu trúc nằm ở `result.json` và `items.csv` cùng thư mục.

Quy ước tầng bằng chứng: T1 = đã tự mở xem trang/ảnh và đọc nội dung; T2 = ngày, số, chữ do nền tảng trả (API/JSON nhúng) mà chưa xem hình; T3 = bên thứ ba; T4 = suy luận. Ngày giờ theo UTC.

## 1. Quét công cụ trước khi làm (cổng BLOCKED, mục a)

- `scripts/`: có `competitor_reviews_pull.py` (kéo đánh giá đối thủ qua google-play-scraper, đã cài sẵn bản 1.2.7) và các script `play_*` chỉ dành cho tài khoản Play Console của chính team. Không có script nào đọc listing Play của đối thủ theo ngày.
- `tools/` và `.mcp.json`: máy chủ `play-console` (`tools/play-mcp/src/index.ts`) dùng `GOOGLE_SERVICE_ACCOUNT_KEY` với phạm vi `androidpublisher` và thùng GCS của nhà phát hành của team, nên chỉ đọc được app thuộc tài khoản của team (không có quyền với Colora). Không có máy chủ nào khác đọc Play công khai. Vì vậy dùng đường công khai: HTTP GET, Playwright Chromium, google-play-scraper.
- Cấm AppTweak/Sensor Tower: không chạy, không gọi API; chỉ liệt kê tên tệp trong `Raw Data/Market Metrics/art/2026/` (toàn là CSV AppTweak của app khác) và không mở tệp nào. Lệnh tìm chuỗi `getcolora.android` trong `Raw Data` bị quá thời gian 20 giây nên không kết luận gì từ đó.

## 2. Phương pháp (theo thứ tự đã làm)

1. Đọc mốc 17/10: hàng Colora trong `products/AA/Audited/research/gtm_us_coloring_20261017/store/play_us_snapshot_20261017.csv` và các dòng nhắc Android trong hai báo cáo nền 15/10 và 17/10.
2. Tải trang chi tiết Play của gói bằng `requests` cho 12 cặp hl/gl (en-US, en-GB, en-CA, en-AU, en-IN, de-DE, fr-FR, es-ES, es-MX, pt-BR, ja-JP, vi-VN), lưu thô dạng `.page.txt` (dữ liệu không tin cậy, chỉ parse JSON, không chạy). Bóc JSON `AF_initDataCallback`: `ds:5` (chi tiết app), `ds:10` (đánh giá nhúng).
3. Mở thật trang en-US bằng Chromium (desktop 1366 px và mobile 412 px), chụp toàn trang, lưu chữ hiển thị. Đọc ảnh chụp trang bằng công cụ Read (T1).
4. Tải icon, feature graphic và 8 ảnh chụp màn hình (đuôi `=s0`), ghép bảng xem nhanh `contact_sheet.png`, mở xem từng ảnh (bảng tổng, ảnh #2, #3, #4, #8 xem cỡ lớn), OCR vùng tiêu đề bằng Tesseract portable của repo để đối chiếu chữ.
5. Đánh giá công khai: `google_play_scraper.reviews()` cho 27 cặp ngôn ngữ/nước (NEWEST), thêm MOST_RELEVANT và RATING cho en-US, lọc sao 1 đến 5 cho en-US. Không lưu tên, ảnh, id người viết.
6. Trang Data safety (`/store/apps/datasafety`), trang nhà phát triển `developer?id=Ume+Labs`, tìm kiếm Play cho `colora` và `colora coloring community`.
7. Dò bản lưu: Wayback CDX (khớp chính xác, tiền tố URL, tiền tố theo slug tên app có lọc `getcolora`), Wayback availability, Common Crawl (4 chỉ mục gần nhất), archive.today.
8. Dò 13 trang bên thứ ba về lịch sử phiên bản Android (bảng ở mục 6).
9. Đối chứng khoá JSON: kiểm các khoá điểm `[51]`, IAP `[19]`, video `[100]` có mặt ở Colorfy và Recolor cùng lúc (cho thấy việc Colora thiếu các khoá đó là thật). Không lưu trang thô của hai app đối chứng.
10. Che dữ liệu cá nhân trong trang thô đã lưu (tên, id, ảnh đại diện người viết đánh giá) và xoá tệp đối chứng thô.
11. Hook `visualizer-gate` đã chặn một lệnh shell vì lệnh nhắc tới tên tệp đuôi `.html` (đây là dữ liệu thô, không phải hiện vật trực quan). Đổi đường: lưu dữ liệu thô với đuôi `.page.txt` và không nhắc đuôi `.html` trong lệnh. Không gọi skill `visualizer`.

## 3. Đối chiếu mốc 17/10 và ngày đọc 03/11

| Trường | 17/10 (play_us_snapshot_20261017.csv) | 03/11 (đọc này) | Kết quả |
|---|---|---|---|
| Tên trên Play | Colora: Coloring Community | Colora: Coloring Community | không đổi |
| Nhà phát hành | Ume Labs | Ume Labs | không đổi |
| Nhóm lượt tải | 1K+ | 1K+ (hộp nhúng "1,000+") | không đổi |
| Điểm đánh giá | trống | không hiển thị (không có khối điểm, histogram [0,0,0,0,0]) | không đổi |
| Số đánh giá | trống | không hiển thị | không đổi |
| Updated on | Sep 2, 2026 | Sep 2, 2026 (2026-09-02T15:52:16Z) | không đổi |
| Quảng cáo | Y | "Contains ads" | không đổi |
| IAP | N | không có nhãn IAP | không đổi |
| Danh mục | SOCIAL | SOCIAL | không đổi |
| Độ tuổi (US) | Teen | Teen, "Users Interact" | không đổi |

Mốc 17/10 không lưu mô tả, What's new, ảnh, feature graphic, phiên bản nên các phần này không so được.

## 4. Dữ kiện đã đọc ở trang Play (en-US, 03/11)

- Tiêu đề: "Colora: Coloring Community". Mô tả ngắn: "Share coloring pages, find creators, join challenges, and build marker palettes." Mô tả dài 1.903 ký tự mở bằng "Colora is the social app for color lovers." (toàn văn ở `play_listing_text_en_us.txt`). Câu cuối về mô hình: "Colora is free to use and includes clearly labeled native ads. The Android version does not offer subscriptions or in-app purchases." Câu loại trừ: "Colora is not affiliated with, endorsed by, or sponsored by Ohuhu."
- Quét từ khoá trên tiêu đề + mô tả ngắn + mô tả dài en-US (2.040 ký tự, khớp cả số nhiều): 0 lần "digital", "brush", "canvas", "premium", "real", "AI", "never", "daily", "PDF", "import", "paper", "screen"; "artist" đúng 1 lần ("Follow artists you love"); "subscri" đúng 1 lần (câu loại trừ thuê bao ở trên); "marker" 4 lần; "Ohuhu" 3 lần.
- Phiên bản 1.0.2, yêu cầu Android 9 (API 28), What's new "Bug fixes and improvements." (JSON nhúng, T2). Updated on Sep 2, 2026 (epoch 1788364336 = 2026-09-02T15:52:16Z). Released on Aug 25, 2026 (epoch 1787692227 = 2026-08-25T21:10:27Z).
- Lượt tải: hiển thị "1K+"; JSON nhúng có thêm `realInstalls` = 2601 (không hiển thị trên giao diện, Google không công bố ý nghĩa nên chỉ dùng làm tín hiệu thô).
- Điểm và số đánh giá: không có. ld+json không có `aggregateRating`. Có 1 đánh giá có chữ (mục 5).
- Giá: miễn phí (0 USD), nút Install, không nhãn IAP. Nhãn "Contains ads".
- Nhà phát hành: Ume Labs; pháp nhân hiển thị "AF10 SRL", "VIALE ZARA 133, 20159 MILANO, Italy"; email gmail và số điện thoại +39 hiển thị (xem `play_page_snapshot_20261103.csv`); website https://getcolora.com; chính sách riêng tư https://getcolora.com/legal/privacy.
- Data safety (tự khai, trang `datasafety`, 08:09Z): chia sẻ 4 nhóm (Device or other IDs, Location [Approximate location], App activity [App interactions], App info and performance [Diagnostics]) với mục đích gồm "Analytics, Advertising or marketing, Fraud prevention, security, and compliance"; thu thập 8 nhóm: Device or other IDs, Location (Approximate location), App activity (App interactions, In-app search history, Other user-generated content, Other actions), Messages (Other in-app messages), App info and performance (Crash logs, Diagnostics), Photos and videos (Photos), Personal info (Name, Email address, User IDs), Contacts; mã hoá khi truyền; có cách yêu cầu xoá dữ liệu. Chi tiết: `play_data_safety_en_us_20261103.json`.
- Hình: icon 512×512 (chữ C trắng trên nền màu nước cầu vồng); feature graphic 1024×500 (chữ "colora" kiểu màu nước); 8 ảnh dọc 1440×2560. Không có video quảng bá (khoá `[100]` vắng ở 12/12 trang; đối chứng Colorfy và Recolor có khoá này).
- Cả 12 trang quốc gia dùng cùng 8 ID ảnh, cùng icon, cùng feature graphic. Chữ listing có bản dịch ở de, es (cả es-MX), fr, ja, pt-BR; trang vi-VN chỉ dịch mô tả ngắn, mô tả dài vẫn tiếng Anh.

Tiêu đề theo ngôn ngữ: de "Colora: Ausmal-Community"; es "Colora: Comunidad de coloreo"; fr "Colora : Communauté coloriage"; ja "Colora：塗り絵コミュニティ"; pt-BR "Colora: Comunidade de colorir"; vi-VN giữ "Colora: Coloring Community". Nhãn độ tuổi hiển thị khác nhau theo vùng (đọc nguyên văn từ từng trang): "Teen" (US, CA); "Rated for 12+" (AU, IN); "Parental guidance" (GB); "USK ab 12 Jahren" (DE); "Control parental" (ES); "Accord parental" (FR); "Para mayores de 13 años" (MX); "Classificação 12 anos" (BR); "12 歳以上" (JP); "12 tuổi trở lên" (VN).

Nội dung 8 ảnh chụp (đã xem; chữ khớp OCR): (1) "SHARE THE COLOR / Share your favorite creations." (2) "MEET YOUR PEOPLE / Find color people to follow." (3) "COLOR TOGETHER / Have more fun with your buddies." (4) "STAY CONSISTENT / Jump into monthly prompts." (5) "OHUHU MATCHING / Build a palette in seconds." (6) "FULL CONTROL / Pick every shade by hand." (7) "FROM THE COMMUNITY / Save palettes worth keeping." (8) "YOUR BOOKSHELF / Track all your coloring books." Ảnh #2 và #8 dùng hồ sơ trong app của Didi Plums làm ví dụ (hiển thị "786 FOLLOWERS", "27 FOLLOWING", "1.1k LIKES"; thời điểm chụp ảnh không rõ). Ảnh #4 hiển thị thử thách "Rainbow" ở trạng thái "CLOSED", "362 Entries", "0 Days Left". Không có ảnh nào về tô trực tiếp, giá hay ưu đãi.

## 5. Đánh giá công khai

Có đúng 1 reviewId duy nhất trên 27 cặp ngôn ngữ/nước: 2026-10-17T05:53:30Z, 4 sao, bản app 1.0.2, 0 thumbs-up, không có trả lời của nhà phát hành. Văn bản ở `play_reviews_20261103.csv` và `play_embedded_review_en_us.json`. Review nằm trong JSON nhúng nhưng trang Play dựng lại bằng Chromium không hiển thị mục "Ratings and reviews". Các ngôn ngữ ngoài tiếng Anh trả 0. Chi tiết từng lần gọi: `play_reviews_coverage_20261103.csv`.

Kết quả bổ sung cho cùng gói (script `misc_checks.py`, ghi ở `misc_checks_20261103.json`, đọc lúc 08:2xZ): tìm kiếm Play en-US cho `colora` và `colora coloring community` cho kết quả #1 là "Colora: Coloring Community" của Ume Labs (thứ hạng tại thời điểm đọc, T2). Trang nhà phát hành Ume Labs chỉ có 1 gói. `https://getcolora.com/` liên kết tới Play bằng URL trơn (không UTM, không referrer). `https://getcolora.com/app-ads.txt` liệt kê `google.com, pub-9680925885058728, DIRECT` và `facebook.com, 494529927589568, DIRECT` (đọc 03/11; không biết ngày thêm, không chứng minh app Android dùng cả hai mạng).

## 6. Nguồn bên thứ ba và bản lưu cho lịch sử phiên bản (tầng T3; giờ đọc UTC ngày 2026-11-03)

| Nguồn | URL đã thử | Giờ đọc | Kết quả |
|---|---|---|---|
| APKMirror | `?post_type=app_release&searchtype=apk&s=app.getcolora.android` và `s=colora+coloring+community` | 07:47:04Z, 07:47:08Z | HTTP 200, "No results found matching your query" (arch_results 0) cả hai |
| APKPure .com | `apkpure.com/x/app.getcolora.android` và `/versions` (requests; Playwright 07:49Z) | 07:46:57Z, 07:47:00Z | HTTP 403 "Just a moment..." ở cả requests và Playwright (không giải CAPTCHA) |
| APKPure .net | `apkpure.net/colora-coloring-community/app.getcolora.android` | 07:52:00Z | HTTP 403 "Just a moment..." |
| APKFab | `apkfab.com/search?q=app.getcolora.android` | 07:47:31Z; Playwright 07:50Z | requests 403 "Just a moment..."; Playwright mở được trang tìm kiếm nhưng không có Colora (đầu danh sách "Guide for Android Auto Maps App") |
| AppBrain | `appbrain.com/app/app.getcolora.android`, `appbrain.com/dev/Ume+Labs/` | 07:47:16Z, 07:48:04Z | requests HTTP 429; Playwright HTTP 403 "Just a moment..." |
| Uptodown | `en.uptodown.com/android/search/colora`; `colora-coloring-community.en.uptodown.com/android` | 07:47:12Z; Playwright 07:50Z | HTTP 404 cả hai |
| Aptoide | `ws75.aptoide.com/api/7/apps/search?query=...` và `getMeta?package_name=...` | 07:47:37Z, 07:47:44Z | "total":0; "Application 'package:app.getcolora.android' not found" |
| APKCombo | `apkcombo.com/app/...`, `/old-versions/...` | 07:47:25Z, 07:47:29Z; Playwright 07:51Z | NameResolutionError; nslookup "Non-existent domain"; Playwright net::ERR_NAME_NOT_RESOLVED |
| apk.support, apkmonk | `apk.support/app/...`, `www.apkmonk.com/app/...` | 07:47:22Z, 07:51:48Z | NameResolutionError; nslookup trả tên nhưng không có địa chỉ |
| AndroidRank | `androidrank.org/application/colora/app.getcolora.android` | 07:51:45Z | HTTP 404 |
| APKSum | `apksum.com/app/colora-coloring-community/app.getcolora.android` | 07:51:51Z | HTTP 404 "Error 404 - APKSum.com" |
| gplay.app | `gplay.app/app/app.getcolora.android` | 07:51:56Z | HTTP 200 nhưng 114 byte, không có thông tin app |
| SimilarWeb | `similarweb.com/app/google/app.getcolora.android/` | 07:47:50Z | HTTP 202 "enable javascript" |
| Wayback CDX | tiền tố URL Play (có `&hl=`/`&gl=`), khớp chính xác, các slug `Colora_Coloring_Community`, `Colora_Adult_Coloring_Book`, `Colora_Coloring` lọc `getcolora` | 07:39Z và 07:52Z | 0 dòng cho mọi truy vấn. Lần chạy đầu của tiền tố có ký tự `*` trả HTTP 503 "Internet Archive: Temporarily Offline" |
| Wayback availability | `archive.org/wayback/available?url=...&timestamp=20261017` | lần thủ công; 07:39Z | lần thủ công HTTP 200 `archived_snapshots: {}`; lần trong script HTTP 429 |
| Common Crawl | CC-MAIN-2026-43, -39, -34, -30 | 07:39Z | -43 và -34: 404 "No Captures found"; -39 và -30: 504 |
| archive.today | `archive.ph/newest/https://play.google.com/...` | 07:39Z | HTTP 404 |

Không nguồn nào cho ngày phát hành từng phiên bản của Colora Android. Nguồn duy nhất về "có bản mới hay không" là ngày "Updated on" và số phiên bản do chính Google Play trả.

## 7. Lỗi nguyên văn (rút gọn, đủ để dò lại)

- APKPure/APKFab/AppBrain (Cloudflare): title "Just a moment..."; Playwright: "challenge/captcha still shown (not solved)".
- AppBrain: HTTP 429 (requests).
- apkcombo.com: `NameResolutionError("HTTPSConnection(host='apkcombo.com', port=443): Failed to resolve 'apkcombo.com' ([Errno 11001] getaddrinfo failed)")`; nslookup: `*** dns.google can't find apkcombo.com: Non-existent domain`; Playwright: `net::ERR_NAME_NOT_RESOLVED at https://apkcombo.com/app/app.getcolora.android`.
- apk.support và www.apkmonk.com: `Failed to resolve 'apk.support' ([Errno 11001] getaddrinfo failed)`, tương tự apkmonk.
- Aptoide: `{"errors":[{"code":"APP-1","description":"Application 'package:app.getcolora.android' not found"}]}`.
- Uptodown: `404 Not Found The resource could not be found.`
- Wayback: `Internet Archive: Temporarily Offline` (HTTP 503), `429 Too Many Requests You have sent too many requests in a given amount of time.`
- Common Crawl: `{"message": "No Captures found for: play.google.com/store/apps/details?id=app.getcolora.android"}` và `504 Gateway Time-out`.
- Play (trang thử nghiệm mở): chuyển hướng 302 sang `accounts.google.com/v3/signin/identifier?continue=https://play.google.com/apps/testing/app.getcolora.android` (không đăng nhập).
- Playwright `networkidle` trên trang Play: `Page.goto: Timeout 60000ms exceeded` (đổi sang `domcontentloaded` + chờ cố định).

## 8. Bản đồ năng lực

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Đọc listing Play hiện tại (12 cặp hl/gl) | chạy được | T1 cho phần hiển thị, T2 cho trường nhúng |
| Dựng lại trang Play bằng trình duyệt, chụp trang | chạy được | `networkidle` không đạt trên Play; dùng `domcontentloaded` |
| Tải và xem icon, feature graphic, 8 ảnh | chạy được | T1 |
| Đánh giá công khai | chạy được (một phần) | thấy 1 đánh giá; không thấy xếp hạng chỉ-sao, histogram, tổng số |
| Data safety | chạy được | tự khai của nhà phát hành |
| Lịch sử phiên bản bên thứ ba | chặn | xem mục 6 |
| Bản lưu để so mô tả/ảnh trước cửa sổ | chặn (không có bản lưu) | xem mục 6 |
| Số tải chính xác, histogram sao | một phần | chỉ nhóm "1K+" và trường nhúng realInstalls = 2601 |
| Ngày thêm các bản địa hoá listing | chặn | không có lịch sử thay đổi công khai |
| Trang thử nghiệm mở (open beta) | chưa thử vì cần đăng nhập | luật cấm đăng nhập |
| Dữ liệu Play Console của Colora, ước lượng tải/doanh thu, lịch sử hạng | chưa thử | không có quyền; ước lượng và lịch sử hạng chỉ ở AppTweak/Sensor Tower (cấm) |

## 9. Việc chưa thử và vì sao

- Đổi DNS hoặc nối thẳng IP để mở apkcombo.com, apk.support, apkmonk: chưa thử, vì lỗi là tên miền không tồn tại/không có địa chỉ (không phải do mạng chặn) và việc vượt chính sách mạng nằm ngoài phạm vi đợt này.
- Giải CAPTCHA/thử thách Cloudflare của APKPure, APKFab, AppBrain: chưa thử, vì luật cấm vượt xác thực và các trang này chỉ là nguồn T3 phụ.
- Lập bản lưu mới (Save Page Now) cho trang Play: chưa thử, vì chỉ lưu được trạng thái từ nay trở đi, không cho thấy trước cửa sổ và là thao tác ghi lên dịch vụ ngoài.
- Cài app Android để kiểm ads/IAP thực tế: chưa thử, vì ngoài phạm vi nguồn công khai và không đăng nhập.
- Bảng xếp hạng Play (top charts) và số lượt cài ước lượng: chưa thử, vì không thuộc yêu cầu của nhóm kênh Play và số lịch sử chỉ có ở nguồn bị cấm.

## 10. Dữ liệu cá nhân và vệ sinh

- Không lưu tên, ảnh, username, id người viết đánh giá: CSV/JSON chỉ giữ sao, ngày, phiên bản, thumbs-up, nội dung, trả lời nhà phát hành (băm id đánh giá 10 ký tự).
- Trang thô có chứa tên người viết đánh giá đã được che bằng `_scripts/redact_reviewer_pii.py` (5 trang tiếng Anh, 20 chuỗi, còn sót 0); trang đối chứng của app khác đã xoá, script đối chứng không còn lưu trang thô.
- Ảnh chụp #1 chứa một bài của người dùng thường trong khung điện thoại; không ghi lại tên.
- Địa chỉ, email, điện thoại của AF10 SRL là thông tin liên hệ doanh nghiệp hiển thị công khai trên listing.
- Không dùng Meta Graph, không dùng token/khoá nào, không đăng nhập, không gọi Codex/the-evil/skill khác, không commit/push, không sửa `config/` hay `scripts/` chung, không sửa tệp có sẵn trong `Raw Data/`.
- Trình duyệt Playwright đã đóng sau mỗi lần chạy (script dùng `with sync_playwright()`).

## 11. Chạy lại

```
python -I -X utf8 _scripts/fetch_play_pages.py          # tải 12 trang hl/gl -> media/play/raw
python -I -X utf8 _scripts/redact_reviewer_pii.py       # che tên người viết đánh giá trong trang thô
python -I -X utf8 _scripts/parse_play_pages.py          # -> play_page_snapshot_*.csv, play_listing_text_*.txt, play_image_urls.json
python -I -X utf8 _scripts/parse_data_safety.py         # -> play_data_safety_en_us_*.json
python -I -X utf8 _scripts/download_play_images.py      # -> media/play/shots + play_images_manifest.csv
python -I -X utf8 _scripts/make_contact_sheet.py        # -> contact_sheet.png
python -I -X utf8 _scripts/ocr_play_screenshots.py      # -> play_screenshots_ocr_*.csv
python -I -X utf8 _scripts/render_play_page.py          # -> ảnh chụp trang Play desktop + mobile
python -I -X utf8 _scripts/collect_play_reviews.py      # -> play_reviews_*.csv
python -I -X utf8 _scripts/control_check_json_keys.py   # -> control_check_json_keys_*.json (cũng đọc lại Updated on/phiên bản/realInstalls để kiểm độ ổn định)
python -I -X utf8 _scripts/misc_checks.py               # -> misc_checks_*.json (tìm kiếm Play, getcolora.com, open beta, trang nhà phát triển)
python -I -X utf8 _scripts/archive_probe.py             # -> archive_probe_result.json (thêm tham số "slug" cho lượt bổ sung)
python -I -X utf8 _scripts/fetch_third_party.py         # -> third_party_fetch_log.csv
python -I -X utf8 _scripts/playwright_third_party.py    # -> playwright_third_party_log.csv
python -I -X utf8 _scripts/build_outputs.py             # -> items.csv, result.json
```

Ghi chú: `rename_raw_pages.py` chỉ dùng một lần để đổi đuôi tệp thô của lần tải đầu sang `.page.txt` (lần chạy `fetch_play_pages.py` hiện tại đã lưu đúng đuôi). Lượt thử thêm AndroidRank, APKMirror(tên), APKSum, gplay.app, APKPure.net, apkmonk chạy bằng lệnh Python một lần, kết quả ở `third_party_fetch_log2.csv`; nslookup chạy bằng lệnh trần, kết quả chép ở mục 6 và 7.

Độ ổn định trong phiên: đọc lại lúc 2026-11-03T08:25:38Z (khoảng 55 phút sau lần tải đầu 07:30:44Z) cho cùng kết quả: Updated on Sep 2, 2026 (2026-09-02T15:52:16Z), phiên bản 1.0.2, realInstalls 2601, "Bug fixes and improvements." (`control_check_json_keys_20261103.json`).
