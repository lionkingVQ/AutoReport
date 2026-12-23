# Đọc số liệu kênh social — Đường đọc từng nền tảng và giới hạn đã đo

> **Cập nhật:** 29/10/2026 | **Nguồn:** phiên làm việc 24/10/2026 với Leader MKT - LuongTD (kiểm Social Map bản đầu rồi kéo lại toàn bộ kênh trong sheet danh sách kênh social, cửa sổ 30/07–21/10/2026); script dựng và nhật ký chạy của phiên đó, đọc lại 29/10/2026; bảng đã land ở `products/<MÃ>/Audited/social/` (commit ab281dda, 25/10/2026) | **Yêu cầu bởi:** Leader MKT - LuongTD
> **Người xác nhận:** chưa có người thứ hai kiểm lại — số đo do Claude chạy ngày 24/10/2026 theo yêu cầu của Leader MKT - LuongTD.
> Vì sao có file này: bản Social Map đầu chỉ nhìn kênh nằm trong quyền token nên báo nhầm “chưa có page”; công thức kéo kênh ngoài quyền (Instagram `business_discovery`, Facebook / Threads trình duyệt khách, `yt-dlp`, RSS) chưa nằm ở chỗ nào trong repo.
> Đọc khi: cần số bài / tương tác / Reach của kênh social của chính eUp — nhất là kênh nằm NGOÀI quyền token Meta — hoặc cần dựng lại bản đồ social, hoặc cần hiểu hai cột `cach_keo` / `do_phu` trong `Audited/social/`.

---

## 0. Áp dụng khi nào

- **Đọc khi:** kéo hoặc đọc số liệu kênh social công khai của eUp mà chưa rõ kênh đó đọc bằng đường nào và đọc được đầy đủ đến đâu.
- **Không chứa số liệu riêng sản phẩm.** Số từng kênh nằm ở `products/<MÃ>/Audited/social/` (luật KHÔNG MƯỢN). Các con số dưới đây đo CÁCH ĐỌC (độ phủ, hạn mức, độ lệch) ngày 24/10/2026; token Meta và danh sách kênh đổi theo thời gian nên đo lại trước khi dựa vào.
- **Phạm vi:** kênh công khai của chính eUp. Instagram của đối thủ: `.claude/skills/extractor/references/source-registry.md` §8 (`meta_organic_voice.py compet`).

---

## 1. Danh sách kênh gốc

### 1.1 Sheet danh sách kênh social eUp

**Loại:** Observation | **Độ tin:** 🟡 Likely — bản kê kênh của phiên 24/10 và bảng `Audited/social/` đã land khớp nhau, nhưng cùng sinh từ một phiên; chưa tải lại Sheet để đối chiếu

- Google Sheet id `19JDtczjdaEdrjOoBVvf8b76b8uS8a64fTNN_leefp94`, một tab, **95 kênh**: Facebook 26 · Instagram 29 · TikTok 13 · YouTube 5 · Threads 20 · Naver blog 1 · Pinterest 1.
- Thuộc 11 nhãn: 4Buddy, Mazii, Todaii Japanese, Hanzii, HeyKorea, HeyJapan, Todaii German, 4You, HeyChina, Migii (JLPT / TOPIK / HSK), Artasy.
- Đây là NGUỒN GỐC để biết eUp có kênh nào — khác danh sách page mà token Meta nhìn thấy (§2). (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026)

### 1.2 Tải sheet không cần chìa — bẫy CSV mất link

**Loại:** Observation | **Độ tin:** 🟡 Likely — đo một lần ngày 24/10/2026

- Sheet mở cho người có link: tải ẩn danh được qua `https://docs.google.com/spreadsheets/d/<id>/export?format=xlsx`, không cần tài khoản dịch vụ.
- **Bẫy:** nhiều ô chỉ ghi TÊN kênh, link nằm trong hyperlink của ô. Xuất CSV là mất link nên phải đọc xlsx bằng `openpyxl` (`cell.hyperlink.target`; lấy chữ hiển thị nếu nó là URL, không thì lấy hyperlink). `openpyxl` đã có trong `requirements.txt`. (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026 trên script dựng của phiên đó)

### 1.3 Sheet thiếu kênh — bù từ token

**Loại:** Observation | **Độ tin:** ✅ Verified

- Sheet không liệt kê hết kênh đang chạy: thiếu 4English, Facebook của Artasy, ba page Facebook HeyJapan (EN / KR / TW) và nhiều page cộng đồng. Cách bù: thêm mọi page và tài khoản Instagram mà token Meta thấy (`me/accounts`; xem `python scripts/meta_organic_voice.py --list-channels`).
- Đo 24/10/2026: **138 kênh = 95 trong sheet + 43 tìm thêm từ token.** 110 kênh của 13 sản phẩm đã land ở `products/<MÃ>/Audited/social/` (cột `nguon` = `sheet` hoặc `ngoai_sheet`). 28 kênh chưa có chỗ vì chưa có thư mục sản phẩm: 4 kênh 4Buddy trong sheet và 24 page / tài khoản Instagram từ token chưa gán sản phẩm (commit ab281dda).

## 2. Token Meta nhìn thấy gì

**Loại:** Observation | **Độ tin:** 🟡 Likely — bản kê token 24/10 và cột `cach_keo` của bảng đã land khớp nhau, nhưng cùng sinh từ một phiên; chưa đo lại token

- Token hệ thống (`config/meta-credentials.json`) thấy **44 page Facebook và 25 tài khoản Instagram** (đo 24/10/2026). Trong 95 kênh của sheet chỉ **14 Facebook + 12 Instagram** (26/95) nằm trong quyền. Phần còn lại — 12 Facebook, 17 Instagram, toàn bộ TikTok, YouTube, Threads, Naver blog, Pinterest — phải đọc bằng đường khác (§3).
- Hai hàng Facebook dùng id kiểu mới (hàng 70 và 77 của sheet) thực chất là page đã có trong token.
- Token không có quyền đọc bài Threads (chỉ `threads_business_basic`, dùng cho quảng cáo): xem `docs/platform-api-capabilities-meta-tiktok.md` §1.2. (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026)

## 3. Đọc từng nền tảng

### 3.1 Facebook và Instagram TRONG quyền token — Graph API v25.0

**Loại:** Observation | **Độ tin:** 🟡 Likely — công thức chạy thật 24/10/2026, đọc lại từ script dựng ngày 29/10/2026

- **Danh sách bài:** Facebook `/{page}/published_posts` (page token, `since` / `until`); Instagram `/{ig}/media` — không lọc ngày đáng tin nên phân trang rồi lọc phía client. Hai đường này đã có trong `meta_organic_voice.py` và `meta_organic_harvest.py`.
- **Reach cấp page** (chưa script nào trong repo làm): Facebook `page_total_media_view_unique` (kèm `page_media_view`, `page_post_engagements`) với `period=days_28`, `since` = ngày cuối kỳ, `until` = ngày kế tiếp; Instagram `reach` và `views` với `period=day` + `metric_type=total_value` trên cả kỳ. Cửa sổ 84 ngày chia ba kỳ 28 ngày; Facebook lấy giá trị 28 ngày kết thúc đúng ngày cuối mỗi kỳ (xấp xỉ). Cột `reach_28ngay_tb` của `Audited/social/` là trung bình ba giá trị đó.
- Page nhiều bài hay báo `code 1`: hạ `limit` theo bậc, đừng chờ — xem `.claude/skills/extractor/references/source-registry.md` §8.

### 3.2 Instagram NGOÀI quyền token — `business_discovery`

**Loại:** Observation | **Độ tin:** 🟡 Likely — 17 tài khoản chạy thật 24/10/2026; bảng đã land (`cach_keo` = `ig_business_discovery`) có 16 dòng, chênh 1 chưa giải thích được

- Truy vấn Graph `business_discovery` qua một tài khoản Instagram nằm trong token: follower, like và comment từng bài; phân trang `media.limit(50)` + con trỏ `after` đến hết cửa sổ. **Không có Reach.** Một số bài ẩn số like — tương tác trung vị chỉ tính trên các bài còn hiện like.
- Tài khoản riêng tư báo `110/2207013 Invalid user id` và không đọc được bài (`do_phu` = `blocked`); muốn đọc phải chuyển sang tài khoản doanh nghiệp hoặc đưa vào quyền token.
- Hạn mức đã đo: §4.

### 3.3 Facebook NGOÀI quyền token — trình duyệt khách

**Loại:** Observation | **Độ tin:** 🟡 Likely — đối chiếu với Graph trên 3 page nằm trong quyền

- Không có API cho page ngoài quyền. Chỉ còn mở trang như khách ẩn danh (Playwright): thấy một số bài gần nhất — 9 đến 15 bài ở các page đo ngày 24/10/2026 — rồi trang đòi đăng nhập; gặp tường thì dừng và ghi `partial`. Trang lúc hiện lúc không: page trả trống thì thử lại.
- **Độ lệch đã đo** (so với Graph, 3 page nằm trong quyền): khách thấy 39 trong 187 bài của kỳ; trên các bài khớp, phản ứng giống hệt ở 31/32 bài, bình luận 30/32, chia sẻ chỉ 17/32. Hệ quả: số bài và nhịp đăng của page ngoài quyền chỉ là ảnh chụp các bài mới nhất; không dùng số chia sẻ làm số chính xác. (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026 trên bản ghi đối chiếu của phiên đó)

### 3.4 TikTok — `yt-dlp`

**Loại:** Observation | **Độ tin:** 🟡 Likely — chạy thật 24/10/2026; đối chiếu 6 video (3 TikTok + 3 YouTube) với trang gốc: lượt xem lệch dưới 2% ở 5/6 video

- Công cụ `tools/bin/yt-dlp.exe` (`setup.py` tự tải). Lệnh đã chạy: `yt-dlp --js-runtimes node --flat-playlist -j --playlist-end <N> --sleep-requests 1 https://www.tiktok.com/@<handle>`; dòng flat playlist đã kèm view / like / comment / share / save nên không cần mở từng video. Dừng sớm khi gặp 10 video liên tiếp cũ hơn cửa sổ.
- Ánh xạ cột (đối chiếu với trang video): `repost_count` của yt-dlp = share của TikTok; `save_count` = lượt lưu; lượt repost riêng của TikTok không có trong feed.
- **Bẫy:** lỗi `Unable to extract secondary user ID` hay xảy ra — chờ 20 giây rồi thử lại một lần. Hồ sơ (follower, tổng like) đọc bằng trình duyệt khách và cũng thử lại sau 20 giây khi trống; gặp CAPTCHA thanh trượt thì KHÔNG giải, chỉ đọc phần đang hiện. (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026 trên script dựng)

### 3.5 YouTube — `yt-dlp`

**Loại:** Observation | **Độ tin:** 🟡 Likely — theo script dựng 24/10/2026, chưa chạy lại

- Liệt kê `/videos`, `/shorts`, `/streams` bằng `yt-dlp --flat-playlist -J` (trần 200 video mỗi tab) và lấy `channel_follower_count`; metadata từng video bằng `yt-dlp -j --skip-download`. Kênh nhỏ (≤100 video) kiểm từng video; kênh lớn dừng sau 15 video liên tiếp cũ hơn cửa sổ.
- **Bẫy:** `like_count` và `comment_count` có thể là null (video 0 like; bình luận tắt) — null không phải 0. Script dựng đọc lại từ trang xem / API bình luận của yt-dlp trước khi ghi 0.

### 3.6 Threads — trình duyệt khách

**Loại:** Observation | **Độ tin:** 🟡 Likely — 20 kênh đọc thật 24/10/2026; 770 số đếm hiển thị đối chiếu với dữ liệu nhúng của chính trang: 11 số lệch

- Token không có quyền đọc bài Threads nên chỉ còn trang công khai, đọc như khách ẩn danh (một Chromium, tải tuần tự, nghỉ 3–5 giây giữa kênh). Khách chỉ thấy khoảng **15 bài gần nhất** rồi gặp tường “đăng nhập để xem thêm”: 8 kênh chạm 15 bài, 6 kênh chỉ đọc được 4 bài, 6 kênh đọc hết cửa sổ. Không vượt tường: bài nằm sau tường không dùng (`do_phu` = `partial`). (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026)

### 3.7 Naver blog và Pinterest — RSS

**Loại:** Observation | **Độ tin:** 🟡 Likely — theo script dựng 24/10/2026

- Naver blog: RSS `https://rss.blog.naver.com/<id blog>.xml` (tối đa 50 bài mới nhất: tiêu đề, link, ngày, danh mục), thêm danh sách bài công khai của blog (tổng số bài, ngày bài mới nhất, bình luận, lượt đọc) và trang bài bản mobile mở bằng trình duyệt khách (like, bình luận). Lượt xem không hiện trên trang công khai.
- Pinterest: RSS `https://www.pinterest.com/<user>/feed.rss`. Đọc được hồ sơ nhưng kênh không có bài trong kỳ thì ghi `empty`. (nguồn: ghi chú phiên làm việc 24/10/2026; kiểm lại 29/10/2026 trên script dựng)

## 4. Hạn mức và nhịp chạy Meta

**Loại:** Observation | **Độ tin:** 🟡 Likely — một lượt chạy 24/10/2026

- Chạy Meta TUẦN TỰ (một luồng, nghỉ 1–1,5 giây giữa các kênh) và đọc header `x-app-usage` sau mỗi lệnh gọi. Ngưỡng bộ dựng 24/10 đã dùng (tự đặt, KHÔNG phải số của Meta): giá trị cao nhất trong `call_count` / `total_time` / `total_cputime` ≥ 40: nghỉ 8 giây; ≥ 60: nghỉ 120 giây; ≥ 85: dừng 15 phút.
- Đo 24/10/2026: `business_discovery` cho 17 tài khoản (32 lệnh gọi) kết thúc ở `call_count` 16, `total_time` 29, `total_cputime` 0 — mức cao nhất là 29, chưa chạm ngưỡng 40. 341 lệnh gọi Graph đọc page và Instagram trong quyền token không trả về header này.
- Mã lỗi hạn mức 4 / 17 / 32 / 613 và HTTP 429 / 503: chờ 60 giây nhân số lần thử. `code 1` không phải hạn mức (§3.1). (nguồn: ghi chú phiên làm việc 24/10/2026 — ghi “~16% hạn mức”, đúng cho `call_count`; kiểm lại 29/10/2026 trên nhật ký chạy)

## 5. Độ tin của số đo

**Loại:** Observation | **Độ tin:** 🟡 Likely — đối chiếu một lần 24/10/2026

- Kéo lại bằng Graph cùng kỳ 30/07–21/10/2026 và so với Social Map bản đầu: số bài khớp đúng từng bài ở **18/21** ô Facebook / Instagram; 3 ô lệch còn lại đều do bản mới gán thêm page ngoài danh sách (phần chênh bằng đúng số bài của các page đó). Reach cấp page ở các ô khớp lệch tối đa 4,0%. (nguồn: bản ghi đối chiếu của phiên 24/10/2026; ghi chú gốc ghi 20/21 ô và Reach lệch dưới 5%, số kiểm lại ngày 29/10/2026 là 18/21 và tối đa 4,0% — chưa mở lại bản ghi để chốt)
- Độ lệch của đường khách và `yt-dlp` nằm ở §3.3, §3.4, §3.6.

## 6. Ranh giới và cách đọc bảng đã land

### 6.1 Ranh giới của các đường “khách”

**Loại:** Observation | **Độ tin:** 🟡 Likely — theo thiết kế của bộ đọc 24/10/2026, cùng nguyên tắc với `scripts/social_extract.py`

- Mọi đường “khách” (Facebook, Threads, TikTok, Naver) chỉ đọc phần trang công khai tự hiển thị: không đăng nhập, không dùng cookie của tài khoản thật, không giải CAPTCHA, không dịch vụ cào hay proxy bên thứ ba, không vượt tường “đăng nhập để xem thêm” — gặp thì dừng và ghi `partial` hoặc `blocked`.
- Phạm vi là kênh công khai của chính eUp. Mở sang kênh đối thủ hoặc tìm theo từ khoá là việc khác: `docs/plan-social-listening-trends.md` §4.5 xếp “Threads qua trình duyệt” vào nhóm cần người có thẩm quyền quyết.

### 6.2 Đọc bảng `Audited/social/` — cột `cach_keo` và `do_phu`

**Loại:** Observation | **Độ tin:** ✅ Verified — đọc từ 13 file `social_channels_*_2026-07-30_2026-10-21.csv` (110 dòng) ngày 29/10/2026

| `cach_keo` | Đường đọc | Reach | Mục |
|---|---|---|---|
| `graph` | Graph API v25.0 bằng token | có (`reach_28ngay_tb`) | §3.1 |
| `ig_business_discovery` | Graph `business_discovery` | không | §3.2 |
| `browser` | trình duyệt khách (Facebook, Threads) | không | §3.3, §3.6 |
| `yt-dlp` | `tools/bin/yt-dlp.exe` (TikTok, YouTube) | không; có `view_tong_ky` | §3.4, §3.5 |
| `rss` | RSS (Naver blog, Pinterest) | không | §3.7 |

`do_phu`: `full` = đã đọc tới ngày đầu kỳ · `partial` = chỉ đọc được vài bài gần nhất vì trang đòi đăng nhập · `empty` = đọc được hồ sơ nhưng không có bài trong kỳ · `blocked` = không đọc được bài (tài khoản Instagram riêng tư). Chi tiết từng kênh ở cột `ghi_chu_do_phu`.

**Luật đọc:**
1. Reach chỉ có ở `graph`. Ô trống ở kênh khác nghĩa là KHÔNG có đường đọc, không phải 0 — không đặt Reach của kênh `graph` cạnh kênh khác.
2. `partial` là ảnh chụp các bài mới nhất: không tính nhịp đăng hay số bài của kỳ từ đó (§3.3).
3. 0 bài xuất hiện ở cả `full` (đường trình duyệt đã tới đầu kỳ) và `empty` (yt-dlp, RSS) — đọc `ghi_chu_do_phu` rồi mới kết luận.
4. `view_tong_ky` chỉ có cho TikTok và YouTube.

## 7. Bài học và việc còn dở

### 7.1 Bản đầu báo nhầm “chưa có page” vì chỉ nhìn kênh nằm trong token

**Loại:** Observation | **Độ tin:** 🟡 Likely — theo memory ngày 24/10/2026; bản đầu không nằm trong repo nên chưa kiểm lại

- Social Map bản đầu chỉ có Facebook và Instagram nằm trong quyền token, nên ghi “chưa có page” ở Indonesia, Thái Lan, 4You VN, HeyKorea VN và HeyChina VN trong khi sheet liệt kê kênh ở đó. Leader MKT - LuongTD yêu cầu kiểm lại ngày 24/10/2026.
- **Cách làm đúng:** đi từ danh sách kênh gốc (§1), gán cho MỖI kênh một đường đọc (§3), rồi ghi độ phủ từng kênh (`full` / `partial` / `empty` / `blocked`) kèm lý do. Không đọc được bằng API không có nghĩa là không có kênh.
- Bộ thu thập dựng ngày 24/10/2026 chưa nằm trong repo: xem mục “Nguồn CHƯA có công cụ pull” của `.claude/skills/extractor/references/source-registry.md`.

### 7.2 Bản artifact đã đăng

**Loại:** Observation | **Độ tin:** ⚠️ Assumption — theo memory ngày 24/10/2026, chưa mở lại

- Bản chi tiết đã đăng ngày 24/10/2026 thành artifact riêng tư của Leader MKT - LuongTD (chỉ chủ sở hữu mở được nên không ghi link ở đây). Chưa có tóm tắt từng kênh vì các agent bị giới hạn phiên.
- Đã gặp khi dựng: Facebook ngoài quyền phải thử lại khi trống (trang lúc hiện lúc không); một agent trọng tài từng chạy quá sâu, tốn rất nhiều lượt.
