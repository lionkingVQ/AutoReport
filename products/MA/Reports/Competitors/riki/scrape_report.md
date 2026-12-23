# Báo cáo scrape Facebook — Riki Nihongo

- Thời gian chạy: 2026-08-13T17:30:15.454980+07:00
- Cửa sổ: 2026-01-21 đến 2026-01-31 (inclusive), Asia/Ho_Chi_Minh
- Bài trong cửa sổ: **0**
- Tổng permalink công khai quan sát được: 12
- Coverage có ngày parse được: 2026-08-12T17:25:40.290712+07:00 → 2026-08-13T14:25:40.290712+07:00

## Đánh giá completeness

**Không chứng minh được feed đầy đủ.** Số 0 (nếu có) chỉ có nghĩa là không có bài trong tập bài mà bề mặt công khai trả về; không phải bằng chứng fanpage không đăng bài.
Các feed công khai quan sát được dừng ở login wall/cụm bài gần nhất và không cung cấp cursor để đi tới tháng 1.

## Bài gần cửa sổ

- Trước cửa sổ: không quan sát được
- Sau cửa sổ: 2026-08-12T17:25:40.290712+07:00 — https://www.facebook.com/rikinihongo/videos/ti%E1%BA%BFng-nh%E1%BA%ADt-h%C3%B4m-nay-c%C3%B3-g%C3%AC-%C4%91%C3%A1ng-nh%E1%BB%9B/27107919355547890

## Capability map

- `mbasic_http` — **blocked** — HTTP 400; final=https://mbasic.facebook.com/rikinihongo; bytes=3676; title=Error Facebook
- `mbasic_posts_http` — **blocked** — HTTP 400; final=https://mbasic.facebook.com/rikinihongo/posts; bytes=3676; title=Error Facebook
- `mobile_http` — **blocked** — HTTP 400; final=https://www.facebook.com/rikinihongo?_rdr; bytes=1542; title=Error
- `mobile_posts_http` — **blocked** — HTTP 400; final=https://www.facebook.com/rikinihongo/posts?_rdr; bytes=1542; title=Error
- `desktop_http` — **blocked** — HTTP 400; final=https://www.facebook.com/rikinihongo; bytes=1542; title=Error
- `desktop_posts_http` — **blocked** — HTTP 400; final=https://www.facebook.com/rikinihongo/posts; bytes=1542; title=Error
- `mbasic_browser` — **blocked** — HTTP 200; final=https://www.facebook.com/login/?next=https%3A%2F%2Fmbasic.facebook.com%2Frikinihongo&refsrc=deprecated&__mmr=1&_rdr; cards=0; redirected to public login gate
- `mobile_browser` — **works** — HTTP 200; final=https://www.facebook.com/rikinihongo/; cards=1; public feed ended at login wall
- `desktop_posts_browser` — **works** — HTTP 200; final=https://www.facebook.com/rikinihongo/; cards=1; public feed ended at login wall
- `desktop_page_browser` — **works** — HTTP 200; final=https://www.facebook.com/rikinihongo; cards=1; public feed ended at login wall
- `desktop_videos_browser` — **works** — HTTP 200; final=https://www.facebook.com/rikinihongo/videos; cards=10
- `page_plugin_browser` — **works** — HTTP 200; final=https://www.facebook.com/plugins/page.php?href=https%3A%2F%2Fwww.facebook.com%2Frikinihongo&tabs=timeline&width=500&height=1000&show_facepile=false; cards=2
- `wayback_cdx_facebook.com` — **works** — try1=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdb7bc80>, 'Connection to web.archive.org timed out. (connect timeout=5)')); try2=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdb7bfb0>, 'Connection to web.archive.org timed out. (connect timeout=10)')); try3=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdbb0380>, 'Connection to web.archive.org timed out. (connect timeout=20)')); translate_proxy=try1=ReadTimeout: HTTPSConnectionPool(host='web-archive-org.translate.goog', port=443): Read timed out. (read timeout=5); try2=HTTP 200/3 bytes; snapshots=0
- `wayback_cdx_www.facebook.com` — **blocked** — try1=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=www.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afd82bcb0>, 'Connection to web.archive.org timed out. (connect timeout=5)')); try2=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=www.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afd82bb60>, 'Connection to web.archive.org timed out. (connect timeout=10)')); try3=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=www.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdb05af0>, 'Connection to web.archive.org timed out. (connect timeout=20)')); translate_proxy=try1=HTTP 400/5961 bytes; try2=HTTP 400/5961 bytes
- `wayback_cdx_m.facebook.com` — **blocked** — try1=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=m.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdb7b9b0>, 'Connection to web.archive.org timed out. (connect timeout=5)')); try2=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=m.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdb05640>, 'Connection to web.archive.org timed out. (connect timeout=10)')); try3=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=m.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdbb04d0>, 'Connection to web.archive.org timed out. (connect timeout=20)')); translate_proxy=try1=ReadTimeout: HTTPSConnectionPool(host='web-archive-org.translate.goog', port=443): Read timed out. (read timeout=5); try2=HTTP 400/5959 bytes
- `wayback_cdx_mbasic.facebook.com` — **blocked** — try1=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=mbasic.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdbb1430>, 'Connection to web.archive.org timed out. (connect timeout=5)')); try2=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=mbasic.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdbb17f0>, 'Connection to web.archive.org timed out. (connect timeout=10)')); try3=ConnectTimeout: HTTPConnectionPool(host='web.archive.org', port=80): Max retries exceeded with url: /cdx/search/cdx?url=mbasic.facebook.com/rikinihongo*&from=20260118&to=20260210&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest (Caused by ConnectTimeoutError(<HTTPConnection(host='web.archive.org', port=80) at 0x21afdbb1bb0>, 'Connection to web.archive.org timed out. (connect timeout=20)')); translate_proxy=try1=HTTP 400/5964 bytes; try2=ReadTimeout: HTTPSConnectionPool(host='web-archive-org.translate.goog', port=443): Read timed out. (read timeout=10)
- `wayback_availability` — **works** — try1=HTTP 200/266 bytes; closest={'status': '200', 'available': True, 'url': 'http://web.archive.org/web/20220329052240/https://www.facebook.com/rikinihongo/', 'timestamp': '20220329052240'}
- `wayback_availability` — **works** — try1=HTTP 200/266 bytes; closest={'status': '200', 'available': True, 'url': 'http://web.archive.org/web/20220329052240/https://www.facebook.com/rikinihongo/', 'timestamp': '20220329052240'}
- `wayback_availability` — **works** — try1=HTTP 200/266 bytes; closest={'status': '200', 'available': True, 'url': 'http://web.archive.org/web/20220329052240/https://www.facebook.com/rikinihongo/', 'timestamp': '20220329052240'}
- `archive.ph_newest` — **blocked** — try1=ConnectTimeout: HTTPSConnectionPool(host='archive.ph', port=443): Max retries exceeded with url: /newest/https://www.facebook.com/rikinihongo (Caused by ConnectTimeoutError(<HTTPSConnection(host='archive.ph', port=443) at 0x21afdbb0620>, 'Connection to archive.ph timed out. (connect timeout=5)')); try2=ConnectTimeout: HTTPSConnectionPool(host='archive.ph', port=443): Max retries exceeded with url: /newest/https://www.facebook.com/rikinihongo (Caused by ConnectTimeoutError(<HTTPSConnection(host='archive.ph', port=443) at 0x21afdbb0d10>, 'Connection to archive.ph timed out. (connect timeout=10)'))
- `archive.today_newest` — **blocked** — try1=HTTP 404/4107 bytes; try2=HTTP 404/4107 bytes
- `archive.is_newest` — **blocked** — try1=HTTP 429/55506 bytes; try2=HTTP 429/55506 bytes
- `google_search` — **blocked** — try1=HTTP 429/3957 bytes
- `bing_search` — **works** — try1=HTTP 200/123735 bytes; candidates=0

## Archive recovery follow-up (13/08/2026)

### Wayback Machine

- Direct CDX trên `web.archive.org` được retry tuần tự với timeout 30/60/120 giây và exponential backoff: cả HTTP lẫn HTTPS đều `ConnectTimeout` từ mạng hiện tại.
- CDX qua public Google Translate proxy hoạt động. Kết quả cho khoảng mở rộng 18/01–10/02/2026 là JSON `[]` trên cả bốn pattern: `facebook.com/rikinihongo*`, `www.facebook.com/rikinihongo*`, `m.facebook.com/rikinihongo*`, `mbasic.facebook.com/rikinihongo*`. Hai pattern theo numeric page ID `943649955715171` cũng trả `[]`.
- Truy vấn rộng 01/01/2025–13/08/2026 chỉ tìm thấy ba capture: page redirect ngày 26/03/2025 và hai capture của video ID `932497880288105` ngày 14/10/2025. Raw `id_` HTML của video tải được nhưng payload là `VideoHomeVideoNotFoundRoot`/`fail_bad_preloaders`, không có caption hay published time để tạo row đáng tin cậy.
- Availability API hoạt động và, khi hỏi quanh 21/01, 26/01 và 31/01/2026, cả ba lần đều trả snapshot gần nhất là **29/03/2022**, không phải snapshot trong/giáp cửa sổ.
- Vì CDX không có snapshot trong cửa sổ, không tồn tại `id_` snapshot in-window để trích permalink/caption/media.

### archive.today / archive.ph / archive.is

- `archive.today/newest/...`: HTTP 404, không có newest snapshot cho URL page.
- `archive.ph`: các probe đầu trả HTTP 429 challenge; lần CLI cuối connect-timeout.
- `archive.is`: HTTP 429 challenge.
- Không giải CAPTCHA/challenge và không submit archive mới.

### Search discovery

- Google từng trả một indexed result có ngày **23/01/2026**, title/caption fragment bắt đầu `日本語を食べません…`, nhưng sau đó áp unusual-traffic/CAPTCHA/HTTP 429 trước khi permalink đích có thể được ghi nhận. Fragment không đủ định danh post nên không được thêm giả vào CSV.
- Bing HTTP/browser/RSS hoạt động nhưng bỏ qua hoặc xử lý sai toán tử `site:`/date, trả kết quả không liên quan; không tìm được permalink Riki in-window.
- Reverse-search fragment qua Brave, DuckDuckGo, Yandex, Mojeek, Qwant và Yahoo không tìm được permalink; các surface lần lượt trả 429/202 robot page/CAPTCHA/403/service unavailable/HTTP 500.

### Archive bổ sung

- Common Crawl hoạt động. Đã kiểm tra toàn bộ collection `CC-MAIN-2026-04`, `08`, `12`, `17`, `21`, `25`, `30` trên bốn hostname page; tất cả trả chính xác `No Captures found`.
- Arquivo.pt: CDX HTTP 403; text-search retry 120 giây bị connect-timeout. Memento TimeTravel hostname không resolve. URLScan public search hoạt động nhưng trả 0 result.

### Kết luận evidence

- **Post phục hồi hoàn chỉnh trong cửa sổ: 0.** Không có row nào được append vì không surface nào trả đồng thời permalink + ngày publish + caption.
- Đây **không phải bằng chứng fanpage không đăng bài**: Google có dấu vết indexed ngày 23/01 nhưng permalink bị chặn trước khi thu được.
- Không đạt điều kiện “near-zero proof”: archive không cung cấp một cặp published post gần nhất trước và sau cửa sổ. Evidence gần nhất chỉ là capture trước cửa sổ (14/10/2025, payload video-not-found) và live post sau cửa sổ (12/08/2026), không đủ để suy ra khoảng trống nội dung.

## Ràng buộc tuân thủ

Chỉ đọc bề mặt public; không đăng nhập, không vượt CAPTCHA/consent, không gọi private API. Request được chạy tuần tự với khoảng nghỉ.
