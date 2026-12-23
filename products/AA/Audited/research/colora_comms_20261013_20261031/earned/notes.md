# Colora — truyền thông kiếm được và nhắc đến bởi bên thứ ba (mã earned), 13/10–31/10/2026

Người yêu cầu: HuongLNQ (User Acquisition). Ngày thu thập: 03/11/2026 (UTC). Sản phẩm đang xét: AA (Colora là đối thủ). Loại sản phẩm: nghiên cứu — sự kiện, bằng chứng, giới hạn; không có khuyến nghị.
Cửa sổ: 2026-10-13T00:00:00Z đến 2026-10-31T23:59:59Z. Tầng bằng chứng: T1 = đã tự mở xem trang/ảnh và đọc nội dung; T2 = ngày/số/caption do nền tảng trả mà chưa xem ảnh; T3 = bên thứ ba; T4 = suy luận.

## 1. Kết quả ngắn

1. Trong cửa sổ không tìm thấy bài báo, thông cáo, danh sách "best apps/alternatives", bài Hacker News/Product Hunt/Indie Hackers/Medium/Substack nào nhắc Colora (xem mục 2 của result.json, phần absences, để biết cách liệt kê và chỗ có thể bỏ sót).
2. Reddit: duy nhất 1 bình luận nêu tên app trong cửa sổ — 2026-10-18T18:11:18Z, r/Coloring, thread "Choosing markers for palettes": "I enjoy Colora and Marker Muse. You can put in the vibe you want and pick how many colors and it'll generate a palette for you…" (T1, mở trang thread). Không có bài đăng nào nêu Colora. Có 4 bài người dùng nhắc sách giấy của Didi Plums (15/10, 19/10, 21/10, 31/10), không nhắc Colora. Có thêm 1 bình luận ngày 17/10 (r/AdultColoring) gợi ý công cụ palette generator của Didi Plums mà không nhắc Colora. Tài khoản Reddit u/didiplums (tên khớp thương hiệu; danh tính là T4) không đăng hay bình luận từ 04/01/2026 (kho Arctic Shift: 9 bài, 18 bình luận, 0 mục nhắc Colora).
3. Trước cửa sổ, Reddit có 5 bình luận nêu tên Colora (22/04 r/Ohuhu, 02/06 r/AdultColoring, 22/08 r/Coloring, 07/09 r/Ohuhu, 05/10 r/Coloring) — số tìm thấy, không phải tổng thể.
4. Đối tác Ohuhu: trong cửa sổ chỉ có nội dung Advent Calendar 2026 (bài IG @ohuhuart 29/10 và PR trên Verge Magazine 29/10); cả hai không nhắc Didi Plums hay Colora. Blog Ohuhu không có bài trong cửa sổ (mới nhất 12/10). Mô tả App Store US của Colora ghi "Colora is not affiliated with, endorsed, or sponsored by Ohuhu."
5. Bản tin Didi Plums: 0 bài trong cửa sổ; bài mới nhất 01/10 (có khối quảng bá Colora).
6. Apple: không thấy dấu hiệu biên tập (story "The Best Coloring Apps" 07/09 có 11 app, không có Colora; trang App Store US không có Editors' Choice).

## 2. Phương pháp và lệnh đã chạy (tất cả không đăng nhập, không dùng AppTweak/Sensor Tower)

Mọi script một-lần nằm ở `_scripts/` (đường dẫn tương đối theo `Path(__file__)`), chạy bằng `PROJECT_CODE=AA python -I <script>` từ gốc repo. Media nặng và trang đã tải ở `products/AA/scratchpad/colora-comms-20261103/media/earned/` (ngoài git).

| Nguồn | Script / lệnh | Kết quả chính |
|---|---|---|
| Google News RSS (11 truy vấn) + Bing News RSS (4) + Hacker News Algolia | `hn_news_probe.py` | 166 dòng tin gộp; 17 dòng có ngày trong cửa sổ, 0 dòng về app; bài PR Ohuhu trên Verge (29/10) tìm thấy qua truy vấn Ohuhu advent. Link `news.google.com/rss/articles/...` giải mã bằng `gnews_resolve.py` |
| Hacker News phân trang đủ | `hn_full.py` | 'colora' 52 story + 816 comment; 'ume labs' 63 + 839; 'didi plums' 5 + 100; 'getcolora' 0 + 0 → 0 hit chứa đúng chữ |
| Bing web RSS + DuckDuckGo (15 truy vấn x 3 biến thể) | `web_search_probe.py` | 195 URL; trang khớp chữ Colora đều là store, thư mục, kênh của Didi/Colora hoặc trùng tên (paint, color picker, bất động sản Colora MD) |
| Danh sách best apps (36 truy vấn Bing/DDG) | `listicle_probe.py`, `listicle_probe_bing_extra.py`, `page_probe.py` | 216 trang tải về (163 HTTP 200; 50 trang 403); 62 trang liên quan tô màu; 22 trang có dấu ngày trong cửa sổ (12 liên quan tô màu); 0 trang nhắc Colora (1 trang playgama.com có 'Colora' là game khác) |
| WebSearch của Claude | 25 truy vấn (5 extended), gồm truy vấn giới hạn miền | Chỉ trả trang store, thư mục (mwm.ai, chrome-stats), bản tin Didi, hồ sơ Bright Agency, trang trùng tên |
| Reddit search RSS | `reddit_rss_probe.py` (34 truy vấn, nhịp 9 giây, chờ 20/45/75 giây khi 429) | Mục có chữ 'colora' đều nghĩa khác, trừ 4 bài nhắc Didi Plums trong cửa sổ; `reddit_rss_stats.csv` |
| Reddit tìm kiếm web (Playwright) | `reddit_pw_search.py` (14 truy vấn), `reddit_pw_subs.py` (21 subreddit x bài/bình luận) | Tìm ra các bình luận nêu tên app (6 mục, bảng ở `reddit_colora_app_mentions.csv`) |
| Reddit mở trang thread | `reddit_thread_pw.py` (9 thread) → `build_reddit_evidence.py` | Ngày chính xác từ thuộc tính ts của bình luận; điểm/bình luận lúc đọc 03/11 |
| Kho Arctic Shift | `reddit_arctic_window.py` (20 lệnh), `reddit_ids_resolve.py` | 13/20 lệnh trả kết quả → đúng 1 bình luận trong cửa sổ (18/10); 7 lệnh timeout |
| Reddit nhắc người sáng lập | `reddit_pw_didi.py` (4 truy vấn toàn Reddit + 5 subreddit x bài/bình luận; ngày tra bằng Arctic ids) | 89 mục có ngày (07/2024–10/2026): 26 bình luận nhắc Didi Plums kèm chữ 'palette' (đa số gợi ý palette generator của Didi), 13 mục dẫn link colors.didiplums.com, 0 mục nêu tên Colora; trong cửa sổ 3 mục thấy bằng đường này (bài 15/10, bình luận 17/10, bài 21/10) + 2 bài (19/10, 31/10) thấy qua RSS; tham số t=month của Reddit không giới hạn thời gian nên mẫu trải nhiều tháng. Mẫu từ tìm kiếm Reddit, không phải tổng thể |
| Reddit theo tác giả | `reddit_author_check.py` (`posts/search` và `comments/search` với `author=`: u/didiplums và 7 tên thử), dữ liệu lưu ở `media/earned/reddit_didiplums_author.json` | u/didiplums 9 bài + 18 bình luận, mới nhất 2026-01-04, 0 mục nhắc Colora; 7 tên còn lại 0 mục |
| Reddit đường trực tiếp (ghi lỗi) | `reddit_probe.py` (phần đường trực tiếp; phần Arctic của script này bị tôi dừng vì timeout dày, đã thay bằng `reddit_arctic_window.py`) | Xem mục 3 |
| Trang web/đối tác | `page_probe.py`, `pw_snap.py` | Bản tin Didi (archive + sitemap + 7 bài), didiplums.com, blog Ohuhu (2 trang + 3 bài), Verge, Bright Agency, Apple story, mwm.ai; IG embed của @ohuhuart; Facebook Page Colora và Didi Plums |
| Loại bỏ dữ liệu cá nhân | `sanitize_media.py` | Xem mục 6 |
| Dựng kết quả | `build_outputs.py` + `result_parts.py` | `items.csv`, `result.json` |

Cách lấy ngày: Reddit lấy từ thuộc tính `ts` / `created-timestamp` trên trang thread (khớp kho Arctic Shift); IG từ mã bài (media id → ms, `id_date_decode.py`; đối chiếu nhãn "4d" và bài Verge cùng ngày); TikTok từ id bài (id >> 32); Facebook từ giờ hiển thị trên trang, múi giờ trình duyệt Chromium đo được là Asia/Saigon (UTC+7) nên đổi sang UTC; bản tin từ JSON-LD datePublished.

## 3. Lỗi nguyên văn (đã thử, ghi để không dò lại)

- `https://www.reddit.com/search.json?q=colora+app&sort=new&t=month` → HTTP 403, thân `<body class=theme-beta>…` (189.908 ký tự); cùng kết quả với `old.reddit.com/search.json`, `api.reddit.com/search`, `old.reddit.com/search/.rss`.
- `https://www.reddit.com/search.rss?…` → HTTP 200 nhưng nhỏ giọt: HTTP 429 (thân rỗng) khi gọi dồn; chờ 20/45/75 giây thì qua.
- `https://redlib.catsarch.com/search?…` → HTTP 429 "Making sure you're not a bot!"; `https://safereddit.com/search?…` → HTTP 503 (thân rỗng); `https://redlib.perennialte.ch/search?…` → HTTP 403 "Just a moment...".
- `https://api.pullpush.io/reddit/search/submission/?q=colora&…` → HTTP 522.
- Playwright `old.reddit.com/search?q=colora+app` → "To keep Reddit safe, accounts are required to access old Reddit." Trong khi `www.reddit.com/search/`, `/r/<sub>/search/` và trang thread mở được không đăng nhập.
- Arctic Shift: `HTTP 400 {"data":null,"error":"'query' query parameter requires one of: author, subreddit"}`; `HTTP 422 {"data":null,"error":"Timeout. Maybe slow down a bit"}`; `HTTP 429 {"data":null,"error":"Too many requests"}`.
- Product Hunt (Playwright): HTTP 403, title "Just a moment...", "Performing security verification", Ray ID a54a226fed95cabc.
- `https://www.indiehackers.com/search?q=colora` → HTTP 410.
- TikTok bài creator: `TikTok embed không khả dụng: HTTPError: 503 Server Error: Service Unavailable for url: https://www.tiktok.com/embed/v2/7691545769190624542`; trang hiện captcha "Drag the slider to fit the puzzle" (không vượt).
- X: `https://x.com/search?q=colora%20coloring%20app&f=live` → HTTP 403, trang rỗng. Threads: `"colora coloring app" | No results. | Log in or sign up for Threads`. Facebook: `https://www.facebook.com/search/posts/?q=…` → HTTP 404 "Not Found". Pinterest: "You are signed out | Sign in to get the best experience", truy vấn bị đổi thành "color coloring app"; API tài nguyên → HTTP 403 "Invalid Resource Request".
- Thư mục: chrome-stats.com, appbrain.com, apppage.net, apkpure.com, alternativeto.net → HTTP 403 "Just a moment..."; `mwm.ai/tags/coloring-inspiration-sub` → HTTP 410 "Error 410 - Page Not Found"; apptopia.com chỉ hiện teaser.
- DuckDuckGo HTML: HTTP 202 khi gọi dồn; truy vấn có `df=2026-10-13..2026-10-31` nhiều lần "0 parsed". Bing RSS bỏ qua toán tử `site:` (truy vấn `site:thebrightagency.com "Didi Plums"` trả toàn trang DiDi Global) nên các kết quả `site:` của Bing KHÔNG được dùng làm bằng chứng (file trung gian đã xoá).
- WebSearch giới hạn miền: `API Error: 400 The following domains are not accessible to our user agent: ['reddit.com']` (và theverge.com).
- yt-dlp: `ERROR: Unable to handle request: Unsupported url scheme: "ytsearchdate25"`.
- `https://eu.ohuhu.com/blogs/news` → HTTP 429.

## 4. Bản đồ năng lực

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Tìm báo/PR (Google News RSS, Bing News RSS, WebSearch) | Chạy được | Không thấy bài nhắc app trong cửa sổ; Google News chỉ gồm nguồn tin |
| Hacker News (Algolia) | Chạy được | Phân trang đủ cửa sổ |
| Reddit: bài | Chạy được một phần | RSS + Playwright + Arctic; không có API đầy đủ |
| Reddit: bình luận | Chạy được một phần | Playwright tìm kiếm + Arctic (7/20 lệnh timeout); không bảo đảm đủ |
| Mở trang thread Reddit để lấy ngày chính xác | Chạy được | Playwright, không đăng nhập |
| Product Hunt | Chặn một phần | Cloudflare chặn trình duyệt; Atom feed 50 mục + WebSearch |
| Indie Hackers | Chặn | HTTP 410 |
| Medium / Substack | Chạy được | Feed tag 'colora' 0 mục; API tìm kiếm 0 kết quả |
| Tumblr / Pinterest / X / Threads / Facebook (tìm kiếm, nhóm) | Chặn | Cần đăng nhập hoặc không có ngày |
| Facebook Page công khai | Chạy được một phần | Chỉ thấy 1 bài mới nhất khi không đăng nhập |
| IG: 1 bài qua embed công khai | Chạy được | Caption + ảnh đọc được; không liệt kê được bài khác |
| Danh sách best apps | Chạy được một phần | 50 trang 403; lần chạy thứ hai của DuckDuckGo bị giới hạn nên chỉ tải 120 trong 197 URL ứng viên của lần đầu, sau đó bổ sung 96 URL từ Bing (không liên quan tô màu) |
| Thư mục app bên thứ ba | Chặn một phần | mwm.ai đọc được; Apptopia teaser; còn lại Cloudflare |
| Apple Today / Apps We Love | Không liệt kê được | Không có danh sách công khai; 1 story tìm thấy |
| Hashtag Instagram, Graph API Meta | Chưa thử vì luật | Hạn mức Graph chỉ cho agent ig/ads_meta; cấm hashtag search |
| Video TikTok/YouTube của creator | Chưa thử vì phạm vi | Thuộc agent tt_yt |
| AppTweak, Sensor Tower | Cấm | Không chạy |

## 5. Việc chưa thử và vì sao

- Bình luận 119 của bài IG @ohuhuart 29/10 chưa đọc (trang embed không hiện bình luận).
- Ảnh gallery của 3 bài Reddit về Didi Plums (15/10, 19/10, 31/10) chưa xem nên các mục này xếp T2; chỉ bài 21/10 đã xem ảnh (trang giấy, không có giao diện app).
- Video của hai bài Facebook Page (Colora 21/10, Didi 31/10) chưa xem; xếp T2.
- Trang bài TikTok của creator nhỏ (01/10) không mở được do captcha; chỉ có caption từ kết quả tìm kiếm và số liệu từ `scripts/social_extract.py`.
- eu.ohuhu.com (HTTP 429), email/Stories/TikTok của Ohuhu, Amazon listing của Advent Calendar: chưa kiểm.
- Không thử vượt captcha hay đăng nhập (luật dự án).

## 6. Dữ liệu cá nhân

Không lưu tên, ảnh, username của người dùng thường (người bình luận, người viết đánh giá). `sanitize_media.py` đã: bỏ thẻ `<author>` và `/u/<tên>` khỏi XML Reddit RSS; bỏ khoá `author*` khỏi JSON Arctic; thay dòng tên bằng `[user]` trong văn bản kết quả tìm kiếm Reddit; xoá ảnh chụp có tên hoặc nội dung người dùng thường (tìm kiếm/thread Reddit, Tumblr, Pinterest, ảnh bài Reddit đã tải để xem) và bản sao trang App Store có đánh giá (giữ bản trích không có đánh giá, và bản trích 8 đánh giá hiển thị chỉ gồm ngày, sao, nội dung). Các CSV trong thư mục này chỉ giữ subreddit, tiêu đề, nội dung, ngày, điểm, link. Tên creator xuất hiện trong URL của một bài TikTok neo vì URL là định vị bằng chứng; nội dung đã nêu chỉ ở dạng "creator nhỏ".

## 7. Ghi chú chéo cho agent khác (không phải việc của earned; ghi để tránh sót)

- Facebook Page "Colora" (page_id 1292076903990306): "App Page", 9 follower, "AF10 S.R.L. is responsible for this Page", dẫn tới getcolora.com, chưa có đánh giá; bài hiển thị công khai duy nhất: 21/10 23:25 UTC+7 = 2026-10-21T16:25Z, "POV: you finally found a coloring app that doesn't stress you out" (video 0:25). Facebook Page "Didi Plums Coloring": 3,6K follower; bài mới nhất hiển thị 01/11 01:42 UTC+7 = 2026-10-31T18:42Z ("One last spooky night…"). Snippet tìm kiếm của trang này còn có đoạn "The app for coloring lovers! Still haven't tried Colora? … (now also on Android)" nhưng không đọc được ngày.
- TikTok @didiplums thấy qua DuckDuckGo (ngày suy từ id): 2026-10-01T17:53Z "My Calming Evening Routine: Digital Coloring with Colora App"; 2026-09-29T16:48Z "Unwind with Colora. Cozy pages drawn by Didi Plums…"; 2026-09-08T18:25Z; 2026-08-31T19:32Z. IG reel của Didi: 2026-08-31T19:02Z "THE BIGGEST Colora …" (shortcode Dctyr97uHgq). Tất cả trước cửa sổ; chưa mở xem.
- YouTube: creator nhỏ "LittleTutu Coloring" đăng Short 2026-05-18 "Joining the monthly challenge on the Colora app" (yt-dlp: 904 lượt xem, 10 thích lúc đọc 03/11) — cho thấy thử thách tháng của Colora có người ngoài tham gia; xa cửa sổ nên không vào danh sách neo.
- Trang App Store US của Colora (03/11): 4,8/5 với 259 ratings (nền ghi 255 trong ngày), mô tả "Colora Premium … available weekly, monthly or annually", hiển thị 8 đánh giá có chữ (ngày 13/04–01/11) và các "Developer Response" của Colora (vd. "our ads never promised a free page every day, and we never advertised on Google"; "Premium and the books are separate…"). Mâu thuẫn với kết quả RSS "0 đánh giá có chữ" đã nêu ở nền: trang store có đánh giá có chữ, nên RSS là đường lấy thiếu, không phải app chưa có đánh giá. Chi tiết từng đánh giá/phản hồi thuộc agent ios.
- Giá: bình luận Reddit 05/10 nói "I just pay the 2.99 weekly" (T3) trong khi IAP Weekly ghi nhận 17/10 là $4.99 — chưa giải thích được.
- Bình luận 18/10 nhắc "Marker Muse" như app palette marker khác; chưa nghiên cứu.

## 8. Tệp trong thư mục này

`items.csv` (21 mục: 11 trong cửa sổ + 10 mốc neo), `result.json`, `reddit_colora_app_mentions.csv`, `reddit_didi_posts.csv`, `hn_window_full.json`, `news_rss_hits.csv`, `web_search_hits.csv`, `listicle_probe.csv`, `listicle_candidates.csv`, `reddit_rss_hits.csv`, `reddit_rss_stats.csv`, `reddit_arctic_hits.csv`, `reddit_arctic_status.csv`, `reddit_pw_hits.csv`, `reddit_pw_subs_hits.csv`, `reddit_didi_mentions.csv`, các `*_log.txt`, `page_probe_*.csv`, `_scripts/` (22 script).
