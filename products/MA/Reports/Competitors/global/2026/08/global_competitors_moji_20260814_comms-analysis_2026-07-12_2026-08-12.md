# MOJi辞書 — Phân tích hoạt động truyền thông 12/07 – 12/08/2026

> **Report Date:** 14/08/2026
> **Period:** 12/07/2026 – 12/08/2026 (window 31 ngày)
> **Scope:** MOJi辞書 (từ điển tiếng Nhật, developer Krosea/Hugecore — Quảng Châu, TQ) — kênh Bilibili (video + 专栏 bài viết + 动态 dynamic) + Weibo
> **Nguồn:** Trích xuất trực tiếp Bilibili API (space UID 6697975) qua Codex; đối chiếu bản đồ kênh KB 14/07/2026
> **Phân tích bởi:** Claude
> **Yêu cầu bởi:** Campaign Holder - AnhBTN
>
> **Giới hạn (đọc trước khi dùng kết luận):**
> - **Chỉ quét được 1 kênh (Bilibili).** Weibo (mojidic) login-gated toàn diện — KHÔNG lấy được data. **Chưa quét** các kênh mặc-định-phải-có của app TQ: **WeChat 公众号, 小红书 (Xiaohongshu), Douyin** — bất kỳ kênh nào trong số này đều CÓ THỂ là trung tâm owned-media thật của MOJi. Mọi nhận định về "mô hình comms tổng thể" chỉ giới hạn ở **quan sát trên Bilibili**, chưa phải bức tranh đầy đủ.
> - **Chỉ có metric reach (read/view), KHÔNG có engagement (like/coin/comment/favorite) và KHÔNG có conversion (đăng ký khóa/install/doanh số).** "Read count" 专栏 và "view" video là 2 metric đo khác cơ chế, KHÔNG so trực tiếp được. Read ≠ đọc thật ≠ chuyển đổi.
> - **Window 12/07–12/08 rơi đúng mùa cao điểm** (hè tuyển sinh + mùa thi 考研 TQ) — số liệu là snapshot đỉnh mùa, CHƯA có baseline PoP/YoY để biết đây là nhịp thường trực hay burst.
> - **Quan hệ 宵寒–MOJi chưa xác minh** (KOL trả phí độc lập vs giảng viên in-house/co-brand).

---

## TL;DR — Trên Bilibili, MOJi đăng dày đặc và chạy 4 tuyến campaign nối tiếp trong kỳ

> Mọi nhận định dưới đây **giới hạn ở kênh Bilibili** — chưa đại diện cho toàn bộ hoạt động comms của MOJi (xem Giới hạn).

1. **Bilibili có 3 định dạng, đều được sử dụng:** 17 bài viết (专栏), 8 video, 17 dynamic (100% share lại bài viết). Read count bài viết dồn dải hẹp 43K–64K; view video 2K–21K (median ~5K). **Hai metric này đo khác cơ chế, KHÔNG so trực tiếp** — không kết luận định dạng nào "chủ lực" chỉ từ con số này.
2. **Tần suất đăng cao trong window:** 42 items / 31 ngày ≈ mỗi ngày có bài. **Cảnh báo:** đây là mùa cao điểm (hè + thi 考研), chưa rõ là nhịp thường trực hay burst — cần baseline ngoài mùa.
3. **CÓ hoạt động hợp tác với giảng viên 宵寒 (Xiāohán)** cho chuỗi khóa "AI học tiếng Nhật" (6 bài + 1 livestream 01/08). **Chưa xác minh** đây là KOL trả phí độc lập hay giảng viên in-house/co-brand của MOJi — bản chất quan hệ đổi hình thức bài học. Dù sao vẫn khác hẳn Takoboto (0 hoạt động).
4. **4 tuyến campaign nối tiếp gối đầu (relay, không phải chạy đè cùng lúc):** 五十音特训营 (tuyển beginner, 16–23/07) → sale 备考季 & MOJiTest 拼团 (30/07) → MOJi×宵寒 AI course (28/07–06/08) → 7天跟读营 (07–11/08). Đặc trưng: "trống liên hồi", luôn có 1 campaign mở tuyển.
5. **AI识图 (chụp ảnh nhận diện từ → flashcard) là điểm bán được nhắc nhiều** — xác nhận MOJi đã có AI feature (feature-parity, KB `competitors.md`).
6. **Nội dung Bilibili 100% tiếng Trung, nhắm user TQ.** Nhưng app **có phân phối quốc tế** (listing US App Store + Google Play global, kèm JLPT) → xem mục Threat, KHÔNG suy ra "không hiện diện thị trường Mazii".

---

## 1. Tổng quan định dạng nội dung Bilibili trong window

| Định dạng | Số lượng | Metric reach (thô, tham khảo) | Nội dung chủ đạo |
|---|---|---|---|
| **专栏 (bài viết)** | 17 | 43.303 – 64.194 **reads** | Bán khóa học, chạy campaign, push feature |
| **动态 (dynamic)** | 17 | — | 100% share lại 17 bài viết (khuếch đại, không phải content độc lập) |
| **Video (投稿)** | 8 | 1.948 – 21.054 **views** (median ~5K; 21K là outlier 1/8) | Trivia văn hóa 【百科】 + demo tính năng 【辞书】 |

**Cảnh báo đọc số (quan trọng):**
- **"Read" (专栏) và "view" (video) KHÔNG cùng đơn vị** — read thường đếm lượt mở/impression trên feed, view đếm lượt phát. Không so trực tiếp, KHÔNG xếp hạng định dạng "chủ lực/phễu" chỉ từ 2 con số này.
- **Read count 17/17 bài dồn dải hẹp 43–64K (chênh 1,48×)** trong khi video cùng tài khoản trải 10,8×. Content organic thật thường có variance lớn hơn. Cụm quá đều + đúng 17 lượt 动态 đẩy tới toàn follower → **nghi read phần lớn là impression được đẩy, không phải đọc thật**. Chưa kéo được engagement (like/coin/comment/favorite) + follower base để xác thực.
- Bảng này ghi reach **thô để tham khảo**, KHÔNG dùng làm bằng chứng "định dạng nào hiệu quả hơn".

---

## 2. 专栏 (bài viết) — 17 bài, dày nhất về số lượng

### 2.1 Phân nhóm theo mục tiêu

| Cụm campaign | Số bài | Ngày | Bản chất |
|---|---|---|---|
| **五十音特训营** (trại luyện bảng chữ cái) | 5 | 16, 17, 20, 21, 23/07 | Phễu tuyển user zero-basic → khóa training có phí; điểm bán "3 thầy kèm + cộng đồng +假名卡通化+声优配音 (chữ cái hoạt hình + lồng tiếng seiyuu)" |
| **Khóa AI học tiếng Nhật × KOL 宵寒** | 6 | 28, 29, 31/07; 01, 02, 06/08 | Hợp tác giảng viên 宵寒 (N1 điểm tuyệt đối) — khóa "MOJi×宵寒 AI日语学习系统实战课" (4 giai đoạn, 9 bài core): AI校验语法, xây knowledge base, AI陪练口语/作文; kèm livestream 01/08 |
| **7天跟读营** (trại shadowing 7 ngày) | 2 | 07, 11/08 | Trial camp 35 câu hội thoại thực tế; tặng 7 ngày VIP MOJi辞書 + 560 MO点 → kéo dùng app |
| **Sale/promo** | 1 | 30/07 | MOJiTest 拼团 (mua nhóm) + 备考季特惠 "chuyến chót cuối ngày" |
| **Push feature AI识图** | 1 | 03/08 | Chụp đồ vật → nhận diện từ vựng Nhật → tạo flashcard riêng ("phá thế bí học từ không dùng được") |
| **Content hook (kéo traffic)** | 2 | 22/07 (bẫy "ưu thế chữ Hán" của người TQ), 16/07 (追番10年 quyết định học tiếng Nhật) | Emotional/insight hook dẫn vào phễu 五十音 |

### 2.2 Danh sách đầy đủ 17 bài (sắp theo read count thô — xem cảnh báo mục 1)

| Ngày | Tiêu đề | Reads | URL |
|---|---|---|---|
| 28/07 | 日语N1满分的人，居然这样用AI？ | **64.194** | [cv51880472](https://www.bilibili.com/read/cv51880472) |
| 23/07 | 【最后插班】五十音特训营今晚7点半开课 | 63.128 | [cv51736127](https://www.bilibili.com/read/cv51736127) |
| 06/08 | 日语自学3年不如用对工具3个月？AI日语提效课 | 52.368 → 58.701¹ | [cv52130156](https://www.bilibili.com/read/cv52130156) |
| 02/08 | 「MOJi×宵寒｜AI日语学习系统实战课」来了 | 58.701 | [cv51956697](https://www.bilibili.com/read/cv51956697) |
| 16/07 | 追番10年，我终于决定学日语了！ | 57.958 | [cv51538652](https://www.bilibili.com/read/cv51538652) |
| 17/07 | 五十音绕口令，能一口气读下来的算我输！ | 56.614 | [cv51572967](https://www.bilibili.com/read/cv51572967) |
| 21/07 | 五十音还能这么记？笑着笑着就背下来了 | 55.755 | [cv51687109](https://www.bilibili.com/read/cv51687109) |
| 03/08 | 日语单词记不住？换个方式：直接拍！(AI识图) | 53.821 | [cv52025612](https://www.bilibili.com/read/cv52025612) |
| 20/07 | 五十音记得牢的唯一办法：乱序读平假名 | 52.978 | [cv51655033](https://www.bilibili.com/read/cv51655033) |
| 22/07 | 中国人学日语最大的骗局：汉字优势 | 52.766 | [cv51716748](https://www.bilibili.com/read/cv51716748) |
| 30/07 | 【紧急通知】MOJiTest拼团福利末班车，最后1天 | 51.941 | [cv51918363](https://www.bilibili.com/read/cv51918363) |
| 01/08 | 最后7小时，让AI帮你搞定论文/PPT/网站 | 50.424 | [cv51954731](https://www.bilibili.com/read/cv51954731) |
| 31/07 | 用AI学日语真的容易翻车 | 48.794 | [cv51954279](https://www.bilibili.com/read/cv51954279) |
| 11/08 | 仅剩2天！日语跟读营马上开始啦 | 48.235 | [cv52247516](https://www.bilibili.com/read/cv52247516) |
| 29/07 | 简历不行？试试用AI做个人作品集自救 | 46.730 | [cv51904547](https://www.bilibili.com/read/cv51904547) |
| 12/08 | 考研日语203资料推荐，我们帮你打包好了 | 46.510 | [cv52279346](https://www.bilibili.com/read/cv52279346) |
| 07/08 | 学了这么久日语，为什么还是不敢开口？(7天跟读营) | 43.303 | [cv52148775](https://www.bilibili.com/read/cv52148775) |

¹ Bài AI提效课 06/08 và bài 02/08 dùng chung read count ~58K ở một số lần đo — số không ổn định giữa các lần đo. **Cảnh báo re-verify này áp cho TOÀN bộ dải 43–64K**, không riêng 2 bài: read count nghi là impression được đẩy (xem mục 1), cần kéo engagement thật để xác thực trước khi trích số tuyệt đối.

---

## 3. Video (投稿) — 8 video

Chia 2 series:
- **【MOJi百科】(6/8)** — trivia văn hóa/ngôn ngữ Nhật (ẩm thực, tập quán, nguồn gốc chữ Hán-Nhật). Không bán app trực tiếp. Video ăn nhất window (21K) thuộc nhóm này.
- **【MOJi辞书】(2/8)** — product-forward: AI识图 (nhận diện hình ảnh) + engagement bình luận trong app.

| Ngày | Series | Tiêu đề (rút gọn) | Views | URL |
|---|---|---|---|---|
| 23/07 | 百科 | Tonkatsu Nhật luôn ăn kèm bắp cải bào — vì sao? | **21.054** | [BV1sAgX67E3y](https://www.bilibili.com/video/BV1sAgX67E3y) |
| 05/08 | 百科 | Chó Shiba hay sủa như "lừa bướng" | 7.029 | [BV1vtMk6YENV](https://www.bilibili.com/video/BV1vtMk6YENV) |
| 29/07 | 百科 | Người Nhật xưa không ăn 3 bữa/ngày? | 5.394 | [BV1pW326YERf](https://www.bilibili.com/video/BV1pW326YERf) |
| 11/08 | 百科 | Vì sao tiếng Nhật dùng 「銀行」 chứ không 「金行」 | 5.313 | [BV1EFuB6cEdS](https://www.bilibili.com/video/BV1EFuB6cEdS) |
| 16/07 | 辞书 | Vào app học từ mà nghiện đọc bình luận | 5.174 | [BV1btKG6PEyX](https://www.bilibili.com/video/BV1btKG6PEyX) |
| 31/07 | 百科 | Đảo thỏ nổi tiếng — quá khứ liên quan quân đội WW2 | 4.200 | [BV1riGw66EgK](https://www.bilibili.com/video/BV1riGw66EgK) |
| 13/07 | 百科 | "Hắt hơi = có người nói xấu" ở Nhật | 3.835 | [BV1HXNy6VEt5](https://www.bilibili.com/video/BV1HXNy6VEt5) |
| 04/08 | 辞书 | Học từ vựng bằng AI nhận diện hình ảnh | 1.948 | [BV1iEuc6HEEv](https://www.bilibili.com/video/BV1iEuc6HEEv) |

---

## 4. 动态 (dynamic) — 17, toàn bộ là share bài viết

100% dynamic trong window là **article-share** (chia lại chính 17 bài 专栏), không có dynamic text/ảnh độc lập. Vai trò = khuếch đại bài viết lên feed follower + kèm caption tóm tắt hook. Không tính là content độc lập.

---

## 5. Chiến lược truyền thông MOJi — đọc từ data (giới hạn ở Bilibili)

> **Lưu ý:** các nhận định dưới là cách đọc quan sát Bilibili, chưa phải kết luận chắc về "chiến lược tổng thể" của MOJi. Pattern quan sát được CÓ THỂ đến từ ý đồ thiết kế HOẶC mặc định nền tảng (cơ chế reach của 专栏, thói quen dev TQ) — chưa loại trừ được cái sau.

1. **Trên Bilibili, MOJi dùng đủ 3 định dạng, bài viết dày nhất về số lượng** (17 bài vs 8 video). Chưa kết luận được định dạng nào "hiệu quả hơn" vì thiếu engagement + conversion (xem Giới hạn). Đối chiếu: EdTech VN thiên video-first.

2. **Quan hệ giữa các định dạng — CHƯA đủ data để khẳng định là "phễu":** không có data flow user giữa video → bài viết. Lưu ý mâu thuẫn nếu dùng read/view làm reach: bài viết (43–64K reads) "reach" lớn hơn video top (21K) → nếu có phễu thì bài viết KHÔNG phải "đầu phễu". Vì read/view không so được (mục 1), tạm KHÔNG dựng mô hình phễu. Quan sát an toàn: video 【百科】+ content hook mang tính kéo tò mò; bài viết mang tính bán khóa/thông báo.

3. **Hợp tác với giảng viên 宵寒:** chuỗi 6 bài + livestream, định vị "chuyên gia có thẩm quyền" (N1) để bán khóa AI. **Chưa xác minh** là KOL trả phí độc lập hay giảng viên in-house/co-brand — nếu in-house thì đây là "tự nuôi giảng viên thương hiệu", không phải "book KOL".

4. **AI là điểm bán được nhắc nhiều nhất:** AI识图 (chụp ảnh học từ), AI校验语法, AI陪练 — MOJi định vị "học tiếng Nhật bằng AI", không còn thuần từ điển.

5. **Đánh mùa vụ:** 考研日语203 (12/08 — mùa thi cao học TQ), 备考季特惠 — bám lịch thi cử TQ để chạy sale. Cũng là lý do window này có thể là burst đỉnh mùa, không phải nhịp thường trực.

---

## 6. Weibo — KHÔNG lấy được data (blocked)

Toàn bộ 5 endpoint Weibo (mojidic) bị redirect 302 sang visitor-auth (cần đăng nhập tài khoản TQ), không resolve được UID số. **Không kết luận được** MOJi active hay dormant trên Weibo trong kỳ. Nếu cần: đăng nhập Weibo thủ công rồi xuất, hoặc chấp nhận data gap này.

---

## 7. So sánh nhanh 2 đối thủ đã quét kỳ này

| Tiêu chí | Takoboto | MOJi辞書 |
|---|---|---|
| Hoạt động content in-window | ❌ 0 | ✅ 42 items trên Bilibili (17 bài + 8 video + 17 dynamic) |
| Booking/KOL | ❌ 0 | 🟡 Hợp tác giảng viên 宵寒 (chưa rõ trả phí độc lập hay in-house) |
| Campaign đang chạy (Bilibili) | ❌ 0 | ✅ 4 tuyến nối tiếp gối đầu |
| Kênh quan sát được | (không hiện diện kênh TQ) | Bilibili (Weibo/WeChat/小红书/Douyin chưa quét) |
| Thị trường nội dung | EN/global organic | TQ (CN-native); app vẫn phân phối store toàn cầu |
| Mô hình (quan sát) | Indie pure-product | Content-marketing dày trên Bilibili + bán khóa |

**Lưu ý so sánh:** n=2, và 2 app hiện diện ở kênh khác nhau (Takoboto = app EN, không dùng Bilibili/Weibo). "Takoboto = 0" phần lớn là do quét kênh TQ mà Takoboto không có mặt, KHÔNG phải Takoboto im lặng tuyệt đối trên mọi kênh. Không dùng bảng này để xếp hạng "ai marketing mạnh hơn".

---

## 8. Insights cho Mazii (đóng khung là giả thuyết cần test, không phải best-practice copy nguyên)

> Mỗi insight kèm điều kiện chuyển sang VN. Cơ chế của MOJi gắn với hệ sinh thái Bilibili TQ (hành vi đọc 专栏, mùa thi 考研) — KHÔNG mặc định giữ hiệu quả khi đổi thị trường VN (video-first, không có hệ 专栏 tương đương).

1. **Cụm content 五十音 (nhập môn) làm cửa phễu beginner** — MOJi dồn 5 bài vào tuyển user zero-basic bằng góc nhẹ nhàng (mẹo nhớ, líu lưỡi, lồng tiếng). *Giả thuyết cho Mazii:* tuyến "nhập môn bảng chữ cái" có thể là cửa vào rộng cho beginner VN. *Điều kiện test:* chạy dạng video/reels (không phải bài dài), A/B đo đăng ký thật, không suy từ read count MOJi.

2. **Trivia văn hóa Nhật kéo người chưa có ý định học** (video 【百科】) — *Giả thuyết:* format này hợp reels VN. *Điều kiện:* cần đo được đường dẫn từ view trivia → cài/đăng ký, vì hiện chưa có bằng chứng data flow ngay cả ở MOJi.

3. **Dùng giảng viên có thẩm quyền (N1) cho content chuyển đổi** — *nhưng* phải xác minh trước 宵寒 là in-house hay KOL trả phí: nếu MOJi tự nuôi giảng viên thương hiệu thì bài học là "xây đội giảng viên nội bộ", chi phí/khả thi khác hẳn "đi book KOL". Mazii check kỹ trước khi chọn hình thức.

4. **AI là điểm bán trung tâm — feature-parity, KHÔNG dùng làm differentiation** (Rule 8): MOJi đã có AI识图/AI陪练. Mazii so trên execution/thị trường/community, không phải sự tồn tại của AI.

5. **Mức độ theo dõi MOJi — KHÔNG hạ xuống "threat thấp" vội:** nội dung Bilibili thuần TQ, nhưng app **có listing store toàn cầu** (US App Store + Google Play, kèm JLPT). Cần **check listing + thứ hạng + ASA trên store VN/global** trước khi kết luận threat. "CN-focus trên Bilibili" ≠ "không hiện diện thị trường Mazii".

---

**Kết luận ngắn:** Trong window 12/07–12/08, **trên Bilibili** MOJi辞書 đăng dày (42 items/31 ngày) và chạy 4 tuyến campaign nối tiếp gối đầu (五十音营 → sale mùa thi → AI course với giảng viên 宵寒 → 7天跟读营), lấy AI làm điểm bán chính, nội dung thuần tiếng Trung nhắm user TQ. Tương phản với Takoboto (0 hoạt động, nhưng là app EN không hiện diện kênh TQ — không so được trực diện). **Các con số reach (read/view) chỉ là tham khảo thô** — chưa có engagement/conversion để xác thực, read count 专栏 nghi là impression đẩy. **Bức tranh mới giới hạn ở 1 kênh (Bilibili)** — Weibo/WeChat 公众号/小红书/Douyin chưa quét, có thể chứa trung tâm owned-media thật. Threat lên thị trường Mazii **chưa kết luận** (cần check store VN/global). Đây là snapshot đỉnh mùa, chưa có baseline thường trực.

---

## The Evil — Phản biện (đã tiếp thu, đã sửa report)

> Phản biện bởi The Evil | Cường độ: Sharp | Ngày: 14/08/2026 | Verdict gốc: **Flawed (3/10)** — 5 Critical, 5 Major, 3 Minor.
> Phiên bản report này ĐÃ sửa theo phản biện. Khối dưới lưu lại để truy vết.

**5 CRITICAL (đã xử lý):**
1. **So read count (专栏) với view count (video) như cùng đơn vị** → đã bỏ mọi kết luận "định dạng chủ lực/phễu" dựa trên "read 5-10× view"; tách rõ 2 metric + cảnh báo không so được (mục 1, TL;DR).
2. **17/17 bài dồn 43-64K, không có engagement, footnote số không ổn định → nghi impression đẩy** → đã hạ read count xuống "reach thô tham khảo", lan cảnh báo re-verify ra toàn dải, flag thiếu engagement/follower base (mục 1, 2.2).
3. **Kết luận mô hình comms toàn diện từ 1 kênh Bilibili** → đã hạ mọi tuyên bố xuống "quan sát trên Bilibili", bổ sung WeChat 公众号/小红书/Douyin vào Giới hạn (header, mục 5, Kết luận).
4. **"Threat thấp" từ 1 tín hiệu, chưa check store** → đã verify app có listing store toàn cầu (US App Store + Google Play), sửa thành "threat chưa kết luận, cần check store VN/global" (mục 8.5, Kết luận).
5. **Superlative "dày/bài bản nhất trong nhóm" với n=2** → đã bỏ từ "nhất", ghi rõ Takoboto=0 là artifact của việc quét kênh TQ (header So sánh mục 7).

**5 MAJOR (đã xử lý):** window đỉnh mùa thiếu baseline PoP/YoY (đã caveat header + Kết luận); 宵寒 chưa rõ KOL trả phí hay in-house (đã flag mục 5.3, 8.3); insight transfer VN không cơ chế (đã đóng khung giả thuyết + điều kiện test mục 8); mô hình phễu 2 tầng mâu thuẫn số liệu (đã gỡ mục 5.2); "volume đáng chú ý / 专栏 là cỗ máy bán" thiếu base rate + conversion (đã gỡ mục 8.1).

**3 MINOR (đã xử lý):** số campaign 3 vs 3-4 vs 4 → chốt "4 tuyến nối tiếp gối đầu"; range view video bị outlier 21K kéo → thêm median ~5K; "chiến lược owned-media" đọc intent → thêm cảnh báo có thể là mặc định nền tảng (mục 5).

**Kill Question của The Evil (giữ để nhắc):** *Nếu "read" 43-64K chỉ là impression auto-đẩy qua đúng 17 lượt 动态 tới toàn follower thì còn bằng chứng nào để nói 专栏 là chủ lực?* → Report đã ngừng khẳng định "专栏 chủ lực", chuyển sang "dày nhất về số lượng bài", chờ engagement thật để kết luận.

**Còn nợ (cần pull thêm nếu nâng cấp report):** engagement per bài (like/coin/comment/favorite) + follower base; quét WeChat 公众号/小红书/Douyin; baseline ngoài mùa (T5-T6); xác minh quan hệ 宵寒-MOJi; check listing + ASA store VN/global.
