# Kênh ig — Colora, Instagram 13–31/10/2026 (đọc ngày 03/11/2026)

Phạm vi sản phẩm: AA (Artasy) · đối tượng khảo sát: đối thủ Colora (App ID 6755427681) · loại sản phẩm: nghiên cứu (sự kiện + bằng chứng + giới hạn, không khuyến nghị).
Cửa sổ: 2026-10-13 00:00 → 2026-10-31 23:59:59 UTC. Số like/bình luận/lượt xem là số TẠI NGÀY ĐỌC (03/11/2026 ~08:12Z), không phải số trong cửa sổ.

Thang bằng chứng dùng ở đây: T1 = đã tự mở xem ảnh/khung hình/trang; T2 = ngày/số/caption do nền tảng trả mà chưa xem hình; T3 = bên thứ ba; T4 = suy luận của tôi.

## 1. Kết quả chính

| # | Phát hiện | Tầng |
|---|---|---|
| 1 | Trong cửa sổ có đúng 4 bài IG thuộc hệ Colora: reel `@colora_app` 21/10 16:24:53Z (đồng tác giả `@didiplums`) + 3 reel riêng `@didiplums` (14/10 21:13Z, 21/10 20:39Z, 31/10 18:42Z). | T1/T2 |
| 2 | 3 reel riêng của Didi không nhắc Colora: caption 0/3 có từ "Colora"; đã xem toàn bộ khung 1 fps (75 + 41 + 41 khung, bảng thu nhỏ) và bảng mốc 3–4 giây: không có màn hình ứng dụng hay logo Colora; whisper 0 đoạn (14/10, 31/10) và "Thank you." (21/10, nghi nhiễu). | T1 |
| 3 | Reel Colora 21/10 (25 giây): hook "POV: you finally found a coloring app that doesn't stress you out" (giây 0–2), tô trang mùa thu trên máy tính bảng, thấy giao diện app (biểu tượng/chữ "colora", thư viện trang, bảng màu, thanh công cụ, bánh xe màu); không lời thoại; trong 25 khung 1 fps không có chữ CTA, link hay badge cửa hàng. Caption có "COLORA" và 5 hashtag (#colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring). | T1 |
| 4 | Reel 21/10: 245 like, 8 bình luận, 12.763 lượt xem (view_count) lúc đọc, tuổi 12,7 ngày; bằng trung vị 5 reel của tài khoản (12.763 lượt xem, n=5). 3/5 bình luận hiển thị hỏi tên app hoặc iOS/Android; 1 bình luận mong có bản Android. | T2 |
| 5 | 4/5 reel của `@colora_app` là bài cộng tác với `@didiplums` (header "colora_app and didiplums"; JSON nhúng `coauthor_producers` = tài khoản didiplums): 15/09, 24/09, 29/09, 21/10. Reel không cộng tác duy nhất (16/09) có 1.624 lượt xem; 4 reel cộng tác có 12.505–23.642. | T2 (n nhỏ; tương quan, chưa phải nhân quả) |
| 6 | Follower `@colora_app`: 592 (15/10) · 614 (17/10) → 1.007 (03/11 07:33Z). `@didiplums`: 69.010 · 69.032 → 69.119. Mức tăng +393 (+64,0%) so với +87 (+0,13%) — nguyên nhân chưa xác định (xem mục 5). | T2 |
| 7 | `media_count` của `@didiplums` 236 → 239 khớp phép tính: 234 bài riêng + 5 bài cộng tác của tài khoản khác (mục 6). | T2/T1 |
| 8 | Linktree của Didi vẫn để link Colora (App Store + Google Play) ở vị trí #2; `og:updated_time` 2026-09-26T13:27:03Z. | T1/T2 |
| 9 | Không tìm thấy tài khoản IG chính thức khác của Colora/Ume Labs/AF10 (mục 8). | T1 (có giới hạn) |

## 2. Phương pháp và lệnh đã chạy

Tất cả chạy với `PROJECT_CODE=AA`, `PYTHONIOENCODING=utf-8`; script một-lần nằm ở `_scripts/`. Không đăng nhập, không dùng cookie, không đổi User-Agent của trình duyệt; không chạy AppTweak/Sensor Tower; không gọi Codex/the-evil; không sửa `scripts/`, `config/` hay file có sẵn trong `Raw Data/` (hai file kéo sáng 03/11 chỉ được ĐỌC; lệnh probe đã ghi sang `_probe/` bằng `--out`).

1. `_scripts/ig_graph_pull.py profile_media` — Graph `business_discovery` v25.0 (kênh hỏi: IG getreadyfor_jlpt, lấy từ manifest sáng 03/11): hồ sơ + 5 bài `@colora_app` + 50 bài đầu `@didiplums` kèm `media_url`/`thumbnail_url` (không dùng `children{}`).
2. `ig_graph_pull.py didi_pages` — phân trang `media.limit(50).after(...)` thêm 4 trang: tổng 234 bài riêng của `@didiplums` (cũ nhất 2024-07-02) để đối chiếu `media_count`.
3. `meta_organic_voice.py --product AA --out <ig/_probe> --channels 17841435896891283 compet --probe --usernames getcolora,coloraapp,colora_community,colora.coloring,umelabs,getcolora.app,zq_colora_x7k4w9`.
4. `ig_graph_pull.py probe_view_count` (1 lệnh thử trường `view_count`) rồi `ig_graph_pull.py views` (đọc lại like/bình luận + `view_count`). Kết quả: `view_count` có cho cả 34 reel trong 50 bài gần nhất của Didi và 5/5 reel của Colora.
5. `ig_fetch_posts.py` — yt-dlp công khai (`tools/bin/yt-dlp.exe`, định dạng `bv*[height<=1280]+ba/b`, ffmpeg đi kèm repo): tải 9 reel (4 reel trong cửa sổ — 1 của Colora + 3 của Didi — và 5 reel neo); metadata được làm sạch (bỏ username/ID người bình luận, thay @handle bằng "@user").
6. `ig_run_extract.py` → `scripts/meta_ads_creative_extract.py --video … --market US --out <thư mục bài>`: khung hình 1 fps + OCR (tesseract) + lời thoại (faster-whisper "small", CPU).
7. `ig_contact_sheet.py` (bảng khung hình có mốc giây, gồm khung ~0,3 s và khung cuối) và bảng 1 fps thu nhỏ `dense_1fps.jpg` cho 4 reel trong cửa sổ; tất cả đã mở xem bằng công cụ Read. Carousel 10/01 lấy 4 ảnh bằng `scripts/social_extract.py` rồi xem bảng ghép.
8. `ig_web_snapshot.py` / `ig_post_html.py` / `ig_linktree_data.py` — Playwright Chromium mặc định (headless, không đổi User-Agent, không vượt login wall): hồ sơ, lưới, trang bài, Linktree, dò handle, trang Story. `ig_parse_post_json.py` rút ngày đăng, đồng tác giả, thẻ vị trí, nhạc/âm thanh gốc, tag, like/bình luận từ JSON nhúng của chính bài.
9. `ig_scrub.py` — làm sạch dữ liệu người dùng thường (mục 12). `ig_build_outputs.py`, `ig_build_result.py` — dựng `items.csv`, `result.json`, `metrics_20261103.csv`, `graph_media_listing_20261103.csv`, sổ lệnh.

Sổ lệnh Graph: **17/60** (`graph_call_log.csv`): 2 (hồ sơ + bài) + 4 (phân trang) + 8 (probe: 1 `me/accounts` + 7 username) + 1 (thử `view_count`) + 2 (đọc lại). Không gặp lỗi hạn mức (#4/#17/#32/#613); không dùng IG hashtag search.

## 3. Bài trong cửa sổ và bài neo

| id | Ngày (UTC) | Tài khoản | Loại | Nội dung (T1) | Nhắc Colora |
|---|---|---|---|---|---|
| ig-01 | 14/10 21:13:30Z | @didiplums | reel 75 s | Mở hộp Ohuhu "Christmas Art Advent Kit"; "Gifted by @ohuhuart", mã DIDIPLUMS10; nhạc "Twinkling Lights (Reimagined)" – Auni | không |
| ig-02 | 21/10 16:24:53Z | @colora_app + @didiplums (cộng tác) | reel 25 s | Tô trang mùa thu trong app trên máy tính bảng; hook "POV: you finally found a coloring app…"; âm thanh gốc | có |
| ig-03 | 21/10 20:39:44Z | @didiplums | reel 41 s | Tô marker trang "pool party" trong sách Spooky Nights; "available on Amazon"; nhạc "With The Morning Light" – The_Mountain | không |
| ig-04 | 31/10 18:42:41Z | @didiplums | reel 41 s | Tô marker trang phòng ngủ Halloween (Spooky Nights); "available on Amazon"; âm thanh gốc; cách biên cuối cửa sổ 5 giờ 17 phút | không |
| ig-05..07 | 29/09, 24/09, 16/09 | @colora_app | reel | Neo: hai reel hook trùng thông điệp quảng cáo Meta đã ghi ("POV: it's 10pm and this is your therapy now", "I replaced doomscrolling with this") + reel giới thiệu 75 s | có |
| ig-08..10 | 01/10, 28/09, 26/09 | @didiplums | carousel/reel | Neo: bình chọn bìa Winter Cuties; reel Spooky Nights; thử thách Ohuhu (đồng tác giả @ohuhuart) | không |

Ngoài ra `items.csv` còn: ig-11 (reel 15/09 của colora_app, chưa xem hình), ig-12..15 (4 reel trên feed Didi có chữ "Colora" trong caption: 08/09, 31/08, 12/04, 26/03 — chỉ caption + số liệu), ig-16..20 (ảnh chụp hồ sơ, Linktree, dò handle, đối chiếu `media_count`).

Hook "POV…" của reel 21/10 là dòng chữ mới so với năm thông điệp quảng cáo Meta đã ghi ở mốc nền, nhưng cùng dạng "chữ hook + tô trên máy tính bảng" với hai reel neo 24/09 và 29/09 (T1). Việc reel IG và quảng cáo dùng chung hook là đối chiếu chữ, không chứng minh cùng creative (thuộc kênh ads_meta).

## 4. Chỉ số và cách tính trung vị

Nguồn: Graph `business_discovery` đọc 03/11 08:11:45Z (like/bình luận trùng với lần đọc 07:33Z và với JSON nhúng của trang bài). Trung vị tính bằng code (`ig_build_outputs.py`, kết quả ở `metrics_20261103.csv`):

| Tài khoản | Nền | n | Trung vị like | Trung vị bình luận | Trung vị lượt xem |
|---|---|---|---|---|---|
| @didiplums | 12 bài gần nhất mọi loại tại 03/11 (22/08→31/10) | 12 | 629 | 37 | — (carousel không có `view_count`) |
| @didiplums | 12 reel gần nhất (28/05→31/10) | 12 | 512,5 | 6 | 17.219 |
| @didiplums | 12 reel ngay trước 13/10 (tham khảo) | 12 | — | — | 23.263 |
| @colora_app | toàn bộ 5 reel | 5 | 224 | 8 | 12.763 |
| @colora_app | 4 reel trước cửa sổ (tham khảo) | 4 | 197 | 12 | 12.776 |

Bài trong cửa sổ so với nền "12 reel gần nhất": ig-01 ×0,71 like / ×1,67 bình luận / ×0,79 lượt xem; ig-03 ×0,57 / ×0,83 / ×0,63; ig-04 ×0,31 / ×0,33 / ×0,33; ig-02 (Colora) ×1,09 / ×1,00 / ×1,00 (n=5).
Hạn chế: tuổi bài khác nhau (ig-04 chỉ 2,6 ngày, ig-01 19,5 ngày) nên bài mới bị lệch thấp so với trung vị của bài lâu năm; carousel "Which cover do you prefer?" kéo trung vị bình luận mọi-loại lên (438–694 bình luận/bài), vì vậy nền reel-only mới là so sánh cùng loại. `view_count` của bài cộng tác là số gộp hai tài khoản.
Tỷ lệ like/lượt xem (tính từ số trên): ig-02 1,92%, ig-01 2,67%, ig-03 2,68%, ig-04 2,75%.

Nhịp đăng (T2): `@colora_app` 15/09 22:38Z, 16/09 14:09Z, 24/09 23:59Z, 29/09 17:20Z, 21/10 16:24Z (khoảng cách 0, 8, 4 rồi ≈22 ngày); không có bài nào sau 21/10 đến 03/11. `@didiplums` đăng riêng 5/2026: 5; 6/2026: 0 (khoảng trống 39 ngày 28/05→07/07); 7: 4; 8: 7; 9: 4; 10: 4.

## 5. Hồ sơ và follower: giả thuyết cạnh tranh (không khẳng định nguyên nhân)

Mốc: `@colora_app` 592 (15/10) · 614 (17/10) → 1.007 (Graph 07:33Z) · 1.008 (trang web 07:48Z) · 1.009 (Graph 08:11Z) = +393 (+64,0%) so với 17/10, bình quân ≈ +23/ngày trong 17 ngày. `@didiplums` 69.010 · 69.032 → 69.119 (+87, +0,13%).
Không có mốc trung gian: Wayback CDX cho `instagram.com/colora_app` 01/08–03/11 trả 0 bản ghi. Vì vậy không xác định được NGÀY tăng, càng không xác định được nguyên nhân.

| Giả thuyết (T4) | Dữ liệu cần để phân biệt | Nguồn lấy |
|---|---|---|
| a) Tiếp cận chéo từ bài cộng tác (4/5 reel, gồm 21/10) tới người theo dõi 69K của Didi | Chuỗi follower theo ngày quanh 21/10; Insights "follow theo nguồn" và reach tách theo follower/không follower | Insights của chủ tài khoản (Colora/Didi) hoặc chuỗi theo ngày của bên thứ ba — chưa có công khai |
| b) Phân phối trả phí (Meta Ads từ ≥18/09, ≥19 ID, 100% video) | Ngày chạy và nền tảng Instagram của từng thẻ; thẻ có dùng bài IG làm creative không | Meta Ad Library (kênh ads_meta) |
| c) Link từ app / newsletter / Linktree / TikTok của Didi | Ảnh màn hình trong app (có nút theo dõi IG?); các số newsletter 13–31/10 có link IG không | Kênh khác (newsletter, TikTok) hoặc cài app |
| d) Tăng ảo/bot | Chất lượng follower — không đo được công khai | Không có |

## 6. Cộng tác và đối chiếu `media_count`

`@didiplums` `media_count` = 239; Graph chỉ liệt kê bài DO tài khoản đăng (234). Hiệu 5 trùng đúng số bài cộng tác mà didiplums là đồng tác giả nhưng chủ bài là tài khoản khác:

| Bài | Chủ bài | Đồng tác giả (JSON nhúng/ header) |
|---|---|---|
| 15/09 DdUyqWzKSBw | @colora_app | didiplums (`coauthor_producers`) |
| 24/09 DdsHUK-K9Ba | @colora_app | didiplums |
| 26/09 DdwN48HG7OT | @ohuhuart | didiplums trong nhóm 5 nghệ sĩ + Ohuhu (header trang bài) |
| 29/09 Dd4R6nMKhhi | @colora_app | didiplums |
| 21/10 Dew0NRcK7Ug | @colora_app | didiplums |

Kiểm số học ở cả hai mốc: 17/10: 236 = 232 bài riêng (234 − 2 bài 21/10 và 31/10) + 4 bài cộng tác; 03/11: 239 = 234 + 5. Mức tăng +3 = 2 bài riêng + 1 bài cộng tác (reel Colora 21/10). Lưới ẩn danh của `@didiplums` (12 ô đầu) hiển thị 3 bài colora_app (24/09, 29/09, 21/10) + bài ohuhuart; bài 15/09 không có trong 12 ô đầu và không cuộn tiếp được nếu không đăng nhập — phép tính chỉ khớp khi tính bài này (đã ghi ở bản đồ năng lực).
`@colora_app`: `media_count` = 5 = số bài liệt kê = 5 ô lưới.
Hệ quả: các reel cộng tác hiện trên cả hai lưới; like/bình luận/lượt xem là số gộp.

## 7. Linktree `linktr.ee/didiplums` (đọc 03/11 07:46–07:48Z)

Thứ tự link (T1: ảnh chụp đã xem + dữ liệu JSON của trang, lưu ở `linktree_didiplums_20261103.txt`): #1 "Didi Plums x Ohuhu Coloring Page – #OhuhuColorAndBlend Challenge" (`didiplums.com/ohuhu?utm_source=instagram&utm_medium=bio&utm_campaign=ohuhu`); #2 "Colora: Cozy Coloring + Community App" (App Store `apps.apple.com/app/colora-coloring-community/id6755427681`, tuỳ chọn Google Play `app.getcolora.android`); #3–5 Spooky Nights / Fall Cuties / Cozy Shops "OUT NOW!" (mybook.to); "Digital Books – Buy 3 Get 1 Free"; 4 link sách; "Didi Plums' Ohuhu Palette Generator" (`colors.didiplums.com`); "Get 20+ free coloring pages" (`newsletter.didiplums.com`); khối Shop 21 sản phẩm. Biểu tượng mạng xã hội: Amazon, Instagram, TikTok, Facebook.
ID link tăng dần theo thời gian tạo (T4: suy luận): Ohuhu challenge 600524613 (mới nhất) > Spooky Nights 597486127 > … > Colora 552461316. `og:updated_time` = 2026-09-26T13:27:03Z (7,5 phút trước reel thử thách Ohuhu 13:34:36Z). Link thử thách Ohuhu vẫn nằm đầu danh sách dù kỳ nhận bài kết thúc 10/10. Vị trí 6 và 9 không có trong dữ liệu trang đã đọc (có thể là link ẩn; không rõ). Bản text `linktree_didiplums_20261103.txt` đã được làm sạch bằng tay sau lần chạy `ig_linktree_data.py` (bỏ các URL affiliate không có trong bản render; file JSON thô đã xoá).

## 8. Dò tài khoản IG khác (Graph + web, có đối chứng)

| Handle | Graph | Web ẩn danh (03/11 07:48–07:51Z) | Kết luận |
|---|---|---|---|
| colora_app (đối chứng dương) | đọc được | "Colora (@colora_app)", 1.008 follower | đúng tài khoản app |
| zq_colora_x7k4w9 (đối chứng giả) | 110/2207013 Invalid user id | "Profile isn't available • Instagram" | không tồn tại |
| getcolora | 110/2207013 | "Profile isn't available" | không tồn tại |
| coloraapp | 110/2207013 | "Profile isn't available" | không tồn tại |
| getcolora.app | 110/2207013 | "Profile isn't available" | không tồn tại |
| colora_community | 110/2207013 | tồn tại: 66 follower, 26 bài, logo "COLORA community", nội dung sự kiện/cộng đồng địa phương (chữ trên ảnh lưới có vẻ tiếng Indonesia) | thực thể khác |
| colora.coloring | 110/2207013 | tồn tại: 6 follower, 0 bài, bio "Welcome to Colora. A creative space for calm, color, and cozy moments. Color your calm.", logo anh đào–nơ hồng, không có website | chưa xác định liên hệ (nhận diện khác wordmark cầu vồng của app) |
| umelabs | 110/2207013 | tồn tại: "Umelabs Technologies — Digital Transformation Expert", 0 follower, 4 đang theo dõi, website `www.umelabs.com` không phân giải (`net::ERR_NAME_NOT_RESOLVED`) | chưa xác định liên hệ với "Ume Labs" (nhà phát triển trên App Store) |
| colora.app, colora.art, colora.official | (không probe lại) | "Colora – Photo Colorizer" (AI tô màu ảnh cũ, website getcolora.app), "COLORA ART" (cá nhân), "컬로라" (thương hiệu Hàn Quốc) | thực thể khác, khớp kết luận 17/10 |

Graph không phân biệt được tài khoản không tồn tại với tài khoản cá nhân/riêng tư (cùng mã lỗi, kể cả handle giả) — đường web ẩn danh bù được. Bio `@colora_app` chỉ dẫn tới getcolora.com; Linktree không dẫn tới IG nào khác của Colora.

## 9. Bản đồ năng lực

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Graph `business_discovery`: hồ sơ, bài, like, bình luận, `view_count`, caption, `media_url` | chạy được | `media_url` vắng ở 3 reel Didi dùng nhạc có bản quyền (14/10, 21/10, 28/09) và ở reel colora_app 15/09 → các video này tải bằng yt-dlp |
| yt-dlp tải reel Instagram không đăng nhập | chạy được | 9/9 reel; carousel báo lỗi (xem mục 10) |
| `social_extract.py` lấy ảnh carousel | chạy được | 4/4 ảnh |
| ffmpeg + tesseract + whisper "small" (CPU) | chạy được | whisper nhận sai tên riêng ("Kalora/getkalora.com" ở reel neo 16/09) và có thể bịa câu ở đoạn nhạc ("Thank you.", "Don't forget to like, subscribe, and share!"); OCR kém với chữ cách điệu |
| Playwright Chromium mặc định: hồ sơ, lưới 12 ô, trang bài, Linktree | chạy được | hộp thoại đăng nhập phủ lên trang nhưng nội dung dưới vẫn đọc được; không đóng/vượt hộp thoại |
| JSON nhúng trang bài (cộng tác, nhạc, thẻ vị trí, tag) | chạy được | không có `play_count`; không thấy khoá `is_paid_partnership`/`sponsor_tags` |
| Story, nội dung Highlight | chặn (cần đăng nhập) | mục 10 |
| Live | chưa thử | không có endpoint công khai |
| Reach/Insights, nguồn follow | chặn | chỉ chủ tài khoản |
| Chuỗi follower theo ngày | chặn | không có bản lưu |
| Cuộn hết lưới Didi (xác minh bài 15/09) | một phần | cuộn cần đăng nhập |
| Tracker follower bên thứ ba | chưa thử | thường chặn bot; không vượt chặn |
| IG hashtag search / tab "được gắn thẻ" (bài người dùng tạo) | chưa thử | luật hạn mức Meta + không đăng nhập |
| @ohuhuart (đối tác) đăng gì trong cửa sổ | chưa thử | ngoài phạm vi tài khoản Colora/Ume Labs/AF10 |

## 10. Lỗi nguyên văn

- Graph probe, 7/7 handle: `110/2207013: Invalid user id` (kể cả handle giả).
- yt-dlp trên carousel 10/01: `ERROR: [Instagram] Dd957X7RtGe: No video formats found!; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U` → chuyển sang `social_extract.py` (chạy được).
- yt-dlp trên Story: `ERROR: [instagram:story] You need to log in to access this content. Use --cookies-from-browser or --cookies for the authentication. See  https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp  for how to manually pass cookies`.
- Trang `/stories/colora_app/` và `/stories/didiplums/` (ẩn danh): "See this story before it disappears / Check out the latest photos and videos from colora_app. / Sign Up / Log in".
- Wayback CDX: `instagram.com/colora_app` 01/08–03/11 → HTTP 200 nội dung `[]`; `linktr.ee/didiplums` → HTTP 403.
- `http://www.umelabs.com/` → `net::ERR_NAME_NOT_RESOLVED`.
- Lưới hồ sơ: "Show more posts from didiplums" → "See photos, videos and more from didiplums. Sign up and never miss a post from didiplums." (hộp thoại đăng nhập).
- Một lệnh HTTP trực tiếp tới instagram.com có đổi User-Agent (giả trình thu thập) bị bộ phân loại quyền chặn ("Bot Check Circumvention"); không lặp lại, không tìm cách vòng; thay bằng Playwright mặc định không đổi User-Agent và các công cụ của repo.

## 11. Xử lý dữ liệu cá nhân (luật 10)

- Metadata yt-dlp chỉ lưu bản đã làm sạch (`info_scrubbed.json`): không có username/ID người bình luận; @handle trong nội dung bình luận thay bằng "@user".
- Đã xoá HTML trang bài, `next_data` của Linktree và ảnh chụp trang bài/tài khoản khác (có bình luận, ảnh người dùng thường, danh sách người lạ); bản tổng hợp web (`web_snapshots_20261103.json`) đã cắt trước bình luận đầu tiên, bỏ danh sách link và `og:image`. Giữ ảnh chụp của hồ sơ `@colora_app`, `@didiplums`, Linktree và `@colora.coloring` (chỉ logo + bio).
- Bình luận được trích chỉ theo nội dung/ngày/số like. Tên người thắng giải trong caption của @ohuhuart không được lưu.

## 12. Giới hạn và việc chưa làm

- Chưa nghe âm thanh bằng tai: nhận định về lời thoại dựa vào whisper (có thể bịa/nhầm) + mức âm lượng; chữ trên màn hình dựa vào việc mở xem khung hình (OCR kém với chữ cách điệu).
- Kết luận "không thấy" chỉ áp cho feed/reel/carousel đã liệt kê; Story/Highlight/Live không kiểm được; caption 08/09 của Didi ghi "link in bio and in my stories" nên Story có thể có nội dung Colora (T2, chưa kiểm).
- "Không có nhãn đối tác trả phí" chỉ nghĩa là JSON nhúng bản ẩn danh không có khoá; công bố bằng chữ ("Gifted by @ohuhuart") vẫn có ở 14/10.
- Tên 7 gói IAP chủ đề của Colora (mốc nền 17/10: Spooky Nights, Spooky Days, Cozy Hygge, Fall Cuties, Cozy Shops, Family Moments, Fluffy Hygge) đều trùng tên sách trong Linktree của Didi (T1 cho phía Linktree; phía IAP lấy từ mốc nền, chưa kiểm lại). Trong cửa sổ không có bài IG nào nối sách Spooky Nights/các sách này với gói trong app Colora.
- Không đánh giá hiệu quả, không khuyến nghị cho Artasy (đúng loại sản phẩm: nghiên cứu).
