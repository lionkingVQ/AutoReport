# [BÁO CÁO TRUYỀN THÔNG ĐỐI THỦ] — Lake, Pigment, Colora, Color Pop: kênh, nội dung, đối tượng nhắm tới, thông điệp, IMC (đến 15/10/2026)

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-15
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude, quy trình nghiên cứu đa agent (kiểm kê kênh → 5 nhánh xem ảnh/video thật → tổng hợp từng hãng → kiểm chứng độc lập 2 góc → tổng hợp chéo → rà lỗ hổng); không dùng skill phân tích có sẵn
**Period so sánh:** không so kỳ. "Đang truyền thông" = 13/04/2026–15/10/2026 (6 tháng); "đã từng" = trước 13/04/2026 (Lake và Pigment có lịch sử từ 2015–2017)
**Nguồn dữ liệu:** Instagram Graph API `business_discovery` (chỉ đọc, bài công khai) · yt-dlp (TikTok, YouTube, Instagram reel công khai) · Meta Ad Library US (Playwright) · Wayback Machine · website, blog, press kit của từng hãng · API lookup App Store của Apple + trang Google Play · Reddit qua kho lưu trữ công khai (T3) · đánh giá App Store qua RSS công khai của Apple (chỉ để đối chiếu đối tượng thực tế). Dữ liệu thô và hồ sơ từng hãng: `products/AA/scratchpad/comms-research-20261013/` (không commit). KHÔNG dùng Sensor Tower, AppTweak.
**Scope:** 4 đối thủ trực tiếp — Lake (iOS id 1183717726), Pigment (1062006344), Colora (6755427681 / app.getcolora.android), Color Pop (1517805311). Kênh truyền thông công khai, chủ yếu tiếng Anh/US. Không có số tải, doanh thu, chi tiêu quảng cáo, hiệu quả quảng cáo, targeting thật hay nhân khẩu khán giả thật. Tầng bằng chứng: T1 = tự xem hình/video · T2 = số liệu/caption lấy từ nền tảng · T3 = bên thứ ba · T4 = suy luận. Mọi "hãng nhắm ai" là T4.

---

## 0. Chốt

- **Tình hình:** Cả 4 hãng mở bằng cảm xúc (thư giãn/cozy) và chứng minh bằng chức năng; mỗi hãng giữ một chỗ đứng riêng (mục 1).
- **Điều đáng chú ý nhất:** góc "không cần kỹ năng" và "khoảng lặng ngắn" đã có người dùng ở cấp truyền thông (Color Pop, Lake, Colora); Positioning của AA mới kiểm ở title/subtitle.
- **Cần quyết:** (1) lập trường về AI — Lake và Colora nói "không AI", Color Pop dùng AI làm lợi ích; (2) xem lại Trụ chứng minh số 3 của Positioning; (3) có mở app 4 đối thủ để xem onboarding/paywall hay không.
- **Rủi ro lớn nhất:** toàn bộ "hãng nhắm ai" suy ra từ nội dung; không có targeting, chi tiêu, hiệu quả, và chưa xem bên trong app của hãng nào.

---

## 1. Executive Summary

### 1.1 Kết luận theo hãng

| Hãng | Chiến lược truyền thông chính | Thông điệp chính (nguyên văn) | Đối tượng nhắm (primary) | Cảm xúc ↔ chức năng | Độ tin |
|---|---|---|---|---|---|
| **Lake** | "Phòng tranh nghệ sĩ thật + góc chậm lại trên iPad", chủ yếu organic: IG theo lịch ra sách 21 ngày/lần + Meet the Artist + mẹo; blog SEO và Reddit hỗ trợ. Định vị "không AI" nằm ở điểm chạm tĩnh, hiếm lặp trong caption hằng tuần | "Real artists behind every drawing" · "NO AI ART" · "Same sofa. same screen. Completely different ending to your day." | Người tô cơ bản muốn đẹp hơn và đã có app; chủ iPad + Pencil; người trân trọng nghệ sĩ/phản AI (ở tầng định vị); healing (ở tầng tuyên bố) | IG nghiêng nội dung con người/catalog giọng ấm; video ngắn và store nghiêng chức năng | Cao ở tầng tĩnh; trung bình ở IG |
| **Pigment** | "Phòng tô màu cozy có thư viện mới mỗi tuần": sách mới + vòng thử thách tháng ↔ Gallery (UGC) giữ người dùng iPad; Meta Ads hẹp bằng video creator POV | "Color. Breathe. Unwind." · "A kind corner of the internet." | Chủ iPad + Pencil; healing/thư giãn và tô cơ bản (ở store/paid); cute/cozy (ở paid) | Hook cảm xúc, chức năng làm bằng chứng | Trung bình |
| **Colora** | Giai đoạn 1: mượn tệp fan nghệ sĩ Didi Plums (IG 69 nghìn) để ra mắt "social app for color lovers". Từ 31/08/2026 thêm lớp "marker thật, artist thật, không AI" bán bằng Meta Ads cho người tô sách giấy | "What if coloring had its own app? Well, I built it." · "Ever been scared to ruin a page you love?" · "A new page every day by a real artist. Never AI." | Người thích tranh cute/cozy; người tô sách giấy bằng marker cồn (ở paid); fan Didi (ra mắt/organic) | Hai tầng: hook cảm xúc, thân quảng cáo và store dẫn bằng chức năng | Trung bình |
| **Color Pop** | Nhà máy creative trả phí (video kiểu UGC có kịch bản: tay + Pencil tô nhân vật IP trên iPad), AI tạo trang tô từ ý tưởng/ảnh, nuôi bằng kho trang tô miễn phí SEO (web, Pinterest, IG) | "it's like a mini therapy session in an app" · "Fix it in one click" · "Imagine It. Color It." | Người tô cơ bản (không cần là nghệ sĩ); healing; fan IP + Gen Z/anime; người tò mò AI | Đa hướng theo kênh, không có số gộp | Trung bình |

### 1.2 Hàm ý cho Artasy (T4: suy luận từ truyền thông đối thủ, chưa kiểm bằng dữ liệu AA)

| Priority | Vấn đề | Căn cứ | Việc nên cân nhắc | Metric theo dõi |
|:---:|---|---|---|---|
| P1 | Trụ chứng minh số 3 của Positioning ("góc không cần chuẩn bị/kỹ năng chưa ai claim") đúng ở title/subtitle nhưng không còn trống ở truyền thông | Color Pop dùng làm hook paid chính ("not an artist", "fix it in one click"); Lake "No drawing skills needed"; Colora "No layers, no complicated menus, nothing to set up" | Giữ góc này nhưng khác ở cách nói (không hứa "tô đẹp", không dạy kỹ thuật); sửa lại trụ số 3 trước hạn Positioning 30/11/2026 | Kết quả Phase 1 "Color Your Calm" so với giả định của trụ số 3 |
| P1 | Lập trường AI chưa có trong Positioning; đối thủ chia hai phía | Lake, Colora: "không AI"; Color Pop: AI là lợi ích; Pigment: luật thi cấm AI nhưng Help Center cho đăng tranh AI nếu ghi nguồn | Lãnh đạo chốt lập trường trước khi viết thông điệp mới | Có/không có dòng AI trong brief và Positioning |
| P2 | "Khoảng lặng ngắn ngày bận" đã bị chạm ở 3/4 hãng | Color Pop ("Need a 10-minute break from being an adult?" — Reddit, T3), Colora ("POV: it's 10pm and this is your therapy now"), Lake ("Same sofa…") | Giữ sắc thái "nhẹ nhõm, không phán xét"; tránh ngôn ngữ therapy (brand voice AA đã cấm) | Tỷ lệ nội dung AA có từ cấm theo brand voice |
| P2 | Ba khoảng trống còn thấy trong mẫu (giả thuyết, độ tin thấp) | (G1) giọng người dùng thật kể một khoảnh khắc nhẹ nhõm; (G2) nhịp "không chấm điểm"; (G3) giải thích rõ miễn phí/trả phí — xem mục 3.5 | Đưa vào danh sách giả thuyết để thử bằng dữ liệu AA, không coi là khuyến nghị đã xác nhận | Kết quả từng thử nghiệm khi có |
| P3 | Thiết bị iPad mới dùng làm bối cảnh hình ảnh, chưa hãng nào dựng thông điệp chính trên "tô trên iPad" | iPad + Pencil có trong hình của cả 4 hãng; 94,6% đơn mới AA đến từ iPad (Positioning, T1) | Cân nhắc iPad như bối cảnh khoảnh khắc, không so sánh với giấy (Colora đã giữ góc giấy → iPad) | — |

---

## 2. Bảng số và so sánh chéo

Số đếm lấy từ hồ sơ từng hãng (script từng hãng tính từ dữ liệu thô, nhãn nội dung do một người gán, đã qua kiểm chứng độc lập). Cửa sổ và mẫu khác nhau giữa các hãng (Color Pop IG chỉ có 30 bài từ 14/09; Lake/Pigment tính 6 tháng) nên chỉ đọc theo thứ bậc thô, không so trực tiếp từng con số.

### 2.1 Kênh truyền thông × đối thủ

Ký hiệu: A = đang hoạt động · nhỏ = rất nhỏ/thưa · ngủ = có kênh nhưng không đăng · ? = không xác nhận/không xem được · (T3) = chỉ qua kho lưu trữ bên thứ ba. Follower/like là quy mô truyền thông, không phải số tải.

| Kênh | Lake | Pigment | Colora | Color Pop |
|---|---|---|---|---|
| Instagram | A. @lakecoloring ≈21,4 nghìn follower; 56 bài/6 tháng (~2,1/tuần; 50% reel, 46,4% carousel); like trung vị 27,5 | A. @pigment_app ≈42 nghìn; 53 bài/6 tháng (45,3% reel); like trung vị 11; từng nghỉ 22 ngày (11/08–03/09) | nhỏ. @colora_app 592 follower, 4 reel (15–29/09), im từ 29/09. Truyền thông đi chủ yếu qua IG nghệ sĩ @didiplums 69.010 follower | A nhưng mới. @colorpop.ai ≈14,9 nghìn; 30 bài từ 14/09 (100% ảnh, 0 reel); like trung vị 3, comment 0 |
| TikTok | A theo đợt. @lakecoloringapp; 17 video/6 tháng, view trung vị 552 | nhỏ. @pigment_app 741 follower; 17 video/6 tháng, view trung vị 144; nghỉ 52 ngày | ? kênh app chưa xác nhận. Kênh nghệ sĩ @didiplums: video ra mắt Colora 125.800 view | nhỏ. @colorpopai ≈39,4 nghìn follower; video thấy được mới nhất 23/07/2026; 1 video = 89,8% tổng view; sở hữu MWM xác minh gián tiếp |
| YouTube | A theo đợt. 951 sub; 4 video dài + 14 Shorts/6 tháng; Shorts trung vị 1.307,5 view | A. Kênh chung @pixite 17,6 nghìn; 14 video/6 tháng, 3/14 là sản phẩm khác | ? kênh app chưa xác nhận; YouTube nghệ sĩ gần như ngưng | nhỏ. @ColorPopTutorials 55 sub, lập 16/06/2026; 39/41 video ≤10 giây |
| Facebook / Threads | A. FB ≈4K; Threads 4.034 (T3) | A. FB ≈86 nghìn nhưng reaction trung vị 3; Threads ≈6.005 | nhỏ. Page "Colora" (2 bài, trùng caption IG) kiêm trang nhà quảng cáo | ngủ. FB 1,5K, là Page nền cho Meta Ads; Threads ? |
| Pinterest | ngủ ~7 tháng (68 follower) | ngủ (kênh công ty 141) | ? | A. 533 follower, 49 board, 8.032 pin; phễu SEO trang tô miễn phí |
| Web / blog | A. Blog Lake Stories 99 bài (6 tháng: 24), im 10/2021–07/2025 rồi hồi sinh bằng SEO | ? website bị captcha | nhỏ. getcolora.com 1 màn hình + form email | A. colorpop.ai dựng lại 09–10/2026, ≈4.578 slug tag |
| Reddit | A (T3). r/lakecoloring, nhân viên tự khai là mod; 79 bài từ 13/04, 15 bài "CHALLENGE" | không thấy | ? (403) | chỉ paid. u/ColorPopAI 73 bài/23 tiêu đề (T3), đợt cuối 28/08–18/09 |
| Newsletter | không thấy | không thấy | A (của nghệ sĩ Didi, beehiiv): 6/54 số nhắc Colora | không thấy |
| Meta Ads (Ad Library US) | 0 thẻ dưới trang Lake (15/10); chỉ 2 quảng cáo 23 giờ (02/2026) dưới trang creator/artist, bên trả tiền không xác định | 21 thẻ/39 ad đến 13/10; 15/21 là creator POV; +2 thẻ creator #ad từ 14/10 | ≥19 library_id (16 Active), 100% video, từ ít nhất 18/09 (số là sàn) | 561 thẻ nạp (91,6% video); Active 121 (13/10) → 186 (15/10) |
| Store | App Store là điểm chạm định vị tĩnh (khung 10 "NO AI ART") | Hero "Color. Breathe. Unwind." | Đổi sang "Adult Coloring Book / Real Marker Feel" | 15 In-App Event (theo Wayback) |
| Không thấy / chưa xác nhận | X ?; linktr.ee không vào được | X ?, website captcha | TikTok/YouTube/X/Pinterest/Reddit/LinkedIn của app: không phân biệt được "không tồn tại" với "bị chặn" (WAF trả cùng trang cho cả handle bịa) | X, Snapchat không thấy; TikTok @colorpop.ai (link trên website) = 0 video |

Vai trò kênh (T4, rút từ nội dung đã xem): Lake — IG là trục, blog SEO/Reddit/TikTok theo đợt hỗ trợ; Pigment — IG + Gallery trong app, Facebook/Threads cross-post; Colora — kênh nghệ sĩ Didi để ra mắt, Meta Ads để bán lớp "marker thật"; Color Pop — paid (Meta/Google/TikTok/Reddit) là lõi, Pinterest + web + IG làm phễu printable.

### 2.2 Bản đồ đối tượng (suy luận từ nội dung, T4)

Ad Library không có targeting, không có nhân khẩu follower. Ký hiệu: **P** primary · **S** secondary · **W** weak/incidental · **N** not-targeted · **?** không rõ; độ tin: c = cao, t = trung bình, th = thấp.

| Nhóm | Lake | Pigment | Colora | Color Pop | Đọc nhanh |
|---|---|---|---|---|---|
| Người vẽ chuyên nghiệp | W (t) | W (t) | N (t) | W (t) | Không hãng nào nhắm; nghệ sĩ là nguồn cung/giá trị thương hiệu, không phải khách |
| Người tô màu cơ bản | P (t) | P (t) | S (t) | P (c) | 3/4 primary; hook "không cần kỹ năng" |
| Healing / thư giãn | P (t)* | P (t)* | S (t) | P (t) | 4/4 từ secondary trở lên |
| Trẻ em / gia đình (KHÔNG áp dụng cho AA, chỉ mô tả) | W (t) | N (c) | N (c) | S (th)** | Chỉ Color Pop có góc phụ huynh |
| Người thích tranh phức tạp | W (th) | S (t) | W (t) | S (t) | Không hãng nào dùng làm thông điệp chính |
| Người thích tranh cute/cozy | S (t) | P (t) | P (c) | P (t) | 3/4 primary; Colora rõ nhất |
| Chủ iPad + Apple Pencil | P (c) | P (c) | S (t) | S (t) | Phần lớn là ràng buộc sản phẩm |
| Người tìm cộng đồng | W (t) | S (t) | P (t) | S (t) | Colora "social app"; Pigment Gallery; Lake chuyển UGC sang Reddit |
| Fan IP / hoài niệm (không áp dụng AA) | W (t) | S (t) | N (t) | P (c) | Pigment: chỉ Neopets hiệu quả (7 bài, like trung vị 91 ≈ 5 lần) |
| Gen Z / anime | W (t) | W (th) | N (t) | P (t) | Color Pop IG: anime 15/30 bài |
| Người tò mò AI | N (c) | N (t) | N (c) | S (c) | Chỉ Color Pop dùng AI làm lợi ích |
| Người lớn tuổi | N (th) | ? (th) | ? (th) | N (th) | Không hãng nào có tín hiệu rõ |

\* Lake và Pigment: primary ở tầng tuyên bố/store/paid, chỉ secondary ở IG organic gần đây (Lake IG 6 tháng: bài chuyên đề wellbeing 3/56 = 5,4% khi bỏ 2 bài Pride; Pigment IG 6 tháng: từ khoá lõi 6/53 = 11,3%).
\*\* Color Pop: kịch bản phụ huynh/trẻ nhỏ có ở Meta Active (30/09, 06/10) và 2 video TikTok; cùng footage mang hai thông điệp trái nhau ("not just for kids" so với "why is my kid so quiet"). Lake có dấu vết cũ (Short 06/2024), không có trong 6 tháng gần nhất.

Nhóm đặc thù: Lake — người trân trọng nghệ sĩ/phản AI (P ở định vị tĩnh; "AI" chỉ xuất hiện trong 3/600 caption IG), phụ nữ trưởng thành (blog 04/03/2026 tự khai "the vast majority of Lake's users are women"; độ tuổi 25–40 là T4, độ tin trung bình-thấp). Pigment — hobby artist/người tô nâng cao (S, t). Colora — người tô sách giấy bằng marker cồn (P ở paid, t), fan nghệ sĩ Didi (P ở ra mắt/organic, t). Color Pop — người tò mò AI và fan IP là hai nhóm paid lớn; nhắm rộng nhất nhóm (đếm 12 nhóm: Color Pop primary 5/secondary 5; Pigment 4/3; Colora 2/3; Lake 3/1), đọc là rải nhiều góc song song, không có một dịch chuyển chung.

### 2.3 Trục cảm xúc ↔ chức năng

Không có thước đo thống nhất giữa 4 hãng (nhãn E/F/M do một người gán, mẫu khác nhau, quy ước gán nhãn ảnh hưởng mạnh tới kết quả). Bảng dưới là phán đoán T4, độ tin thấp-trung bình; thứ tự chính xác giữa Lake và Pigment không phân định được.

| Hãng | Vị trí | Bằng chứng | Cảnh báo |
|---|---|---|---|
| Lake | Cảm xúc/giá trị, kèm lớp chức năng giữ chân | IG: nội dung con người + catalog giọng ấm (E 41%–74% tuỳ cách gán); store và video ngắn nghiêng chức năng (App Store 7/10 khung; video ngắn 20/31 = 64,5%); bài mẹo/tính năng có like trung vị cao nhất (46 so với 30,5) | 74% phụ thuộc việc gán E cho 33 bài artist/sách mới |
| Pigment | Cảm xúc ở lớp hook, chức năng làm bằng chứng | Hero App Store "Color. Breathe. Unwind."; quảng cáo "POV: it's time to unwind and get cozy"; 4/5 footage quảng cáo đã mở có UI cọ/bảng màu; nội dung view cao là kỹ thuật | IG E 67,9% chỉ là mặc định của hai trụ; ngoài hai trụ đó E = 7/24 = 29,2% |
| Colora | Giữa, hai tầng | Hook và thương hiệu dẫn bằng cảm xúc; thân quảng cáo và store dẫn bằng chức năng (lời thoại video A: 4/20 cảm xúc, 15/20 chức năng) | Organic Didi 67,2% "cảm xúc" do loại bài quyết định (77/80), không dùng làm số đo |
| Color Pop | Giữa, nghiêng chức năng ở owned/chuyển đổi, đa hướng ở paid | IG 22/30 là trang line-art (printable); lợi ích AI/"fix it in one click" là công cụ; hook paid vẫn là "mini therapy" | Hai thước TikTok 07/2026 ngược nhau (nhãn nội dung E 13/F 4 so với caption F 11/E 2) |

Điều nói chắc hơn: cả 4 hãng dùng cảm xúc để mở và chức năng để chứng minh; không hãng nào dẫn hoàn toàn bằng chức năng.

### 2.4 Dòng thời gian IMC (cũ → mới)

| Thời điểm | Lake | Pigment | Colora | Color Pop |
|---|---|---|---|---|
| 2015–2020 | Apple Editors' Choice/Design Award 2017, Spoonflower, scholarship 2019 (blog, T3) | Ra mắt 2015; Marvel 2017 (T3) | n/a (ra mắt 2026) | Ra mắt app 2020 |
| 2022–2024 | UGC IG; Mental Health Month hằng năm (2023–2026); mùa lễ tháng 12 mỗi năm từ 2022; Lake 4.0 (12/10–19/11/2023) | Thử thách tháng từ 07/2022; meme + comment-to-get 2023–24; Featured Artist từ 01/2024; Mental Health 33% off (05/2024) | n/a | 02/2023 ra mắt AI generator (Product Hunt, báo Pháp, T3); 12/2024 bắt đầu format "confession" |
| 2025 | Starter pack #starterpacknoai (15/04); Weekly Coloring Challenge hè (30/06–25/08); phim "This is Lake" 45 giây (09/06, TikTok); Tips&Tricks IG từ 24/10; "Acts of Kindness" + mã KINDNESS25 (12/2025) | IP: Smurfs (22/09–29/10), Peanuts (23/10–21/11), Neopets (10/2025–02/2026); giveaway ProCase (18–25/12); 10 năm + TikTok LIVE + App of the Day (12/2025); Creator POV paid từ 30/10 | 07/2025 Palette Generator (công cụ web miễn phí, hãng marker Ohuhu; TikTok 166.600 view) | Seeding TikTok 18–20/11 (7 video, 1 video 42,7M view); "Fix it in one click" từ 11/2025; Reddit Ads từ 03/2025 |
| 2026 Q1 | "Did you know?" (đổi tên 23/02); persona "If Lake had a dating profile" (10/02); giveaway 14/02; blog hồi sinh SEO từ 01/2026 | Gallery roundup từ 18/02; Neopets kết thúc 17/02 | 27/02 newsletter Palette Generator; 13/03 beta TestFlight; 18/03 App Store; **26/03 reel "Meet Colora" (ra mắt)** | 02/2026 "Grown-up reset" (Meta/Google, Inactive); Super Bowl newsjack 11–13/02 (Reddit); landing Webflow web-to-app 02/02–11/05 |
| Từ 13/04 (6 tháng) | Reddit thử thách tháng + seeding có tiết lộ; Mental Health Month 2026 yếu (14–20 like); NEW BOOK mỗi 21 ngày từ 07/05; Book of the Week từ 06/07 (hằng tuần từ 23/09); giveaway merch 27/07; Recreate/Import/Lines 08–10 | Không thấy chiến dịch mới lớn (IP và giveaway đã dừng); Charcoal Brush + thử thách tháng 9 (08–09); chữ trích "review" trên video từ 28/09; IG nghỉ 22 ngày rồi đăng lại 28/09 | Challenge Rainbow 12/04 (0,15× trung vị); TikTok Didi không nhắc Colora 22/04–31/08; **31/08 "biggest update" tô số + Android + 8 ngôn ngữ**; 14/09 FB Page; 15/09 IG @colora_app; **từ ít nhất 18/09 Meta Ads** (nhạc nền "New art"), đợt "scared to ruin a page / Never AI" từ 27/09; Didi × Ohuhu #OhuhuColorAndBlend 26/09–10/10 | Ảnh AI "prompt" 08–22/04; 16/06 mở YouTube Shorts; batch creator + 13 video AI 17–23/07; Odyssey 19–21/08; Reddit Ads 28/08–18/09; **14/09 IG hằng ngày**; "Okay but have you tried Color Pop AI yet?" từ 18/09 |
| 10/2026 (đến 15/10) | Recreate v4.32.0 (22/09); 1 bài "real human artist" (12/10) | Meta: +2 thẻ creator #ad từ 14/10 | Meta đợt 08/10, 10/10, 12/10; IG @colora_app im từ 29/09; reel 14/10 "Gifted by ohuhuart" (kênh Didi) | Halloween "Spooky season, cozy mind" từ 01/10; Blank Canvas từ 06/10; Pink Ribbon Challenge 03/10; Meta Active 121 → 186 (13–15/10) |

### 2.5 Mô-típ lặp lại giữa các hãng

| Mô-típ | Lake | Pigment | Colora | Color Pop | Nhận xét |
|---|---|---|---|---|---|
| Nghệ sĩ có tên | Trụ chính (Meet the Artist 15%) | Thưa (Featured Artist 01/2024–05/2026) | Gói trong một nghệ sĩ (Didi); paid gỡ tên | Không (0 artist feature/30 bài IG) | Chỉ Lake coi nghệ sĩ là bản sắc |
| Giveaway / mã giảm | Mã 25% theo mùa/nguồn (BLOG25…); 6 tháng chỉ 1 giveaway (merch 27/07) | ProCase 12/2025; không có trong 6 tháng | Giveaway marker của Didi × Ohuhu (không gắn Colora) | Không thấy; CTA "Try it free" | Không đủ chuỗi để nói xu hướng chung của 4 hãng |
| Mùa lễ | Tháng 12 hằng năm (4 năm liên tiếp) | Nhỏ (7/132 bài) | 9/119 bài Didi, không gắn app | In-App Event theo mùa 6/15; Halloween | Lake nhất quán nhất |
| IP bản quyền / trend-jacking (không áp dụng AA) | Không | Có, ngủ đông (chỉ Neopets hiệu quả) | Không | Trụ chính | Pigment cho thấy IP hiệu quả không ổn định |
| Thiện nguyện / CSR | Chia doanh thu cho nghệ sĩ (tự khai); chưa thấy quyên góp từ 2022 | Không | Không | Cause-awareness nhẹ (Pink Ribbon 03/10), chưa thấy đối tác/donation | Không hãng nào có chương trình quyên góp được chứng minh |
| UGC / cộng đồng | UGC IG mạnh 2023–25 rồi gần mất; Reddit thử thách | Trụ lớn (UGC repost 24,5% + thử thách tháng) | Challenge tháng yếu; "social app" | Tranh người dùng IG 8/30 (không credit) rồi dừng | Pigment bền nhất nhưng tương tác công khai thấp |
| Creator / KOL | Mã theo creator; 2 quảng cáo creator/artist (bên trả không rõ) | Creator POV paid (13/15 thẻ nhãn HappyDownloads; ai quay là T4) | Không xác nhận | Creator ẩn danh, kịch bản (không #ad ở TikTok) | Không hãng nào công bố hợp tác KOL lớn |
| Đối tác thiết bị/công cụ | Paperlike, Apple | ProCase, Apple | Ohuhu (Colora ghi "not affiliated") | Apple (Featured) | Mô-típ "đồ nghề" ở 3/4 |
| Ngày nhận thức | Women's Day, Autism Day, GAAD, Earth Day (cũng có Pride — LGBTQ+, KHÔNG áp dụng cho AA) | Mental Health Awareness (promo 33%) | Không thấy | Pink Ribbon | Chỉ Lake có lịch ngày nhận thức đều |

### 2.6 Quảng cáo trả phí so với organic

| Hãng | Paid | Organic | Cách phân vai | Độ tin |
|---|---|---|---|---|
| Lake | Không thấy dưới trang Lake (Meta US 15/10: 0 thẻ; tra theo page id nên có giới hạn). Apple Search Ads/Google chưa kiểm được | IG ~2,1 bài/tuần, blog SEO, Reddit nhân viên, mã giảm theo nguồn | "Chủ yếu organic" là T4 (0 thẻ Meta không loại trừ kênh khác) | Thấp-trung bình |
| Pigment | Meta 21 thẻ/39 ad; 15/21 creator POV (~6 footage từ một buổi quay), chạy 183–348 ngày | IG: sách mới/UGC/thử thách; tương tác thấp | Paid kéo người mới có iPad bằng hook cozy; organic giữ chân + cộng đồng; paid ít nhắc cộng đồng | Trung bình |
| Colora | Meta từ ≥18/09: ≥19 library_id, 100% video, một thân ~46 giây + 5 hook, link App Store, thấy ở GB/CA/AU/US/DE/IE; tên Didi bị gỡ (0/19 ID) | Kênh nghệ sĩ Didi: ra mắt, challenge, update; 0/5 bài IG Didi từ 09/09 nhắc Colora | Hai lớp tách rời: organic mượn fan nghệ sĩ; paid bán "marker thật". "Đội app chạy paid tách khỏi Didi" là gián tiếp, chưa có bằng chứng hợp đồng | Trung bình |
| Color Pop | Paid là lõi: Meta 561 thẻ US nạp (91,6% video), Active 121 → 186 trong 13–15/10 (79 thẻ mới 12–15/10, gần như toàn cụm "Okay but"); vài creative thấy ở cả Meta/Google/TikTok/Reddit (ví dụ T1, không khái quát) | IG hằng ngày (like trung vị 3), TikTok dừng 23/07 (trong 35/51 video liệt kê được), YouTube 55 sub | "Nhà máy creative": paid dẫn, organic làm phễu SEO printable | Trung bình |

Không có số chi tiêu hay hiệu quả của hãng nào; số thẻ là cận dưới và khác đơn vị giữa hãng (thẻ, library_id, ad).

---

## 3. Chi tiết từng hãng

Đường dẫn T1 viết tắt: `SP/` = `products/AA/scratchpad/comms-research-20261013/`. Mỗi hãng có hồ sơ đầy đủ ở `SP/<hãng>/_out/dossier_final.md`.

### 3.1 Lake

- **Kênh trục và nhịp:** IG @lakecoloring (56 bài/6 tháng; NEW BOOK carousel ra đúng 21 ngày/lần — 7 khoảng cách liên tiếp 07/05–01/10, 15/18 bài vào thứ Năm → lịch catalog); blog Lake Stories 99 bài (SEO, CTA onelink, mã BLOG25); Reddit nhân viên; TikTok/YouTube theo đợt (YouTube: 32 Shorts Q3/2025, 0 Q1/2026).
- **Trụ nội dung** (IG 100 bài từ 15/12/2025; nhãn tay, đếm bằng code; trong ngoặc là 6 tháng, n=56): sách mới/Book of the Week 21% (26,8%) · Meet the Artist 15% (artist-centric gộp 36%; 17,9%) · mẹo/Did you know? 15% (toàn reel, like trung vị 46 = 1,5× mức 30,5; 16,1%) · đội ngũ/lifestyle 12% (8,9%) · mùa lễ 9% + giveaway 4% (1,8% + 1,8%: số 100 bài chủ yếu là mùa lễ cuối 2025) · meme 8% (10,7%) · wellbeing chuyên đề 5% (5,4% khi bỏ 2 bài Pride).
- **Đối tượng (T4):** primary — người tô cơ bản muốn đẹp hơn và đã có app (t); chủ iPad + Pencil (c ở social; blog 2026 mở sang iPhone/không Pencil 5/45 bài); người trân trọng nghệ sĩ/phản AI (t, tầng định vị); healing (t, tầng tuyên bố; secondary ở IG 6 tháng); phụ nữ trưởng thành (t-th). Secondary: cute/cozy, người đi làm áp lực. Weak: tranh phức tạp (bài Meet the Artist Kürşat Ünsal 06/04/2026 "architectural, detail-rich" 153 like ≈ 5× trung vị), người vẽ chuyên nghiệp (nghệ sĩ là bên cung), trẻ em (chỉ dấu vết cũ; không áp dụng AA). Not-targeted: tò mò AI, người cao tuổi.
- **Thông điệp:** (1) nghệ sĩ thật được chia một phần phí thuê bao (tự khai, chưa kiểm chứng độc lập), không AI — primary ở tầng tĩnh (App Store khung 10, bio, press kit "Celebrate Artists. Celebrate Human Creativity."); số nghệ sĩ tự khai không nhất quán (100+/130+/150+). (2) Tô màu = screen time chủ động, thay doomscroll — primary ở tầng tuyên bố. Phụ: ai cũng tô đẹp, Recreate/Import/Lines, đội nhỏ tự trào, mã 25% theo mùa.
- **Cảm xúc vs chức năng:** xem 2.3. Bài chức năng có like cao hơn bài cảm xúc (38 so với 29,5; riêng reel 38 so với 25).
- **IMC:** Artist-first (Meet the Artist + NEW BOOK, 2022–nay, recurring) · Human art/No AI/Support Artists (hạ xuống định vị tĩnh: 3 caption IG có "AI" + 1 bài "real human artist" 12/10/2026 + 1 bài blog) · Mùa lễ cuối năm hằng năm (Merry & Bright 2022 → Acts of Kindness 2025; KINDNESS25 là mã giảm 25% gói năm, không phải quyên góp) · Mental Health Month 2023–2026 (2026 yếu: 14–20 like) · Lake 4.0 (10–11/2023) · Did you know? (từ 24/10/2025) · Book of the Week (từ 06/07/2026) · Reddit thử thách tháng.
- **Bằng chứng T1 tiêu biểu:** `SP/lake/ig/lakecoloring/sheets/ig_sheet_09.jpg` (5/5 carousel artist cùng template: chân dung tròn gradient + huy hiệu "MEET THE ARTIST"); `SP/lake/ig/vid2/digest/DTiMQfCjFv8/` ("Where your subscription goes… Color real art, support real artists."); `SP/lake/brand/appstore/shots/ipad_10.jpg` ("NO AI ART"); reel hướng dẫn đầu tiên của nghệ sĩ https://www.instagram.com/reel/DRDSpY-jLlA/ (14/11/2025; lời thoại "Hi, I'm Sarah and I'm an artist in Lake… hue, value and saturation"); reel "Did you know?" https://www.instagram.com/reel/DcOXnN1MXqU/ (19/08/2026: giọng người hướng dẫn "Did you know that you can create a whole mood using only two colors?"); reel POV iPad + Pencil trên sofa, không lời thoại, tô trang cute nét tay https://www.instagram.com/reel/DeZaE9IA-Bv/ (12/10/2026).
- **Hạn chế:** IG phân tích 600/1.379 bài; 8/28 reel trong 6 tháng chỉ có ảnh bìa; follower TikTok không đọc được; "0 thẻ Meta" tra theo page id.

### 3.2 Pigment

- **Kênh trục và nhịp:** IG @pigment_app + Gallery trong app + thử thách tháng (đủ 10/10 tháng 2026); chỉ 10/27 tuần có bài sách mới nên "10–20 trang mỗi tuần" là lời hãng, không phải nhịp đo được. Like trung vị IG giảm theo giai đoạn: 22 → 14 → 13 → 11.
- **Trụ nội dung** (IG 6 tháng, n=53): sách tô mới hằng tuần 30,2% · UGC repost (winner, Gallery roundup) 24,5% · tính năng + tutorial 15,1% · thử thách tháng 13,2% (like trung vị bằng mức chung 11; "nearly 300 ENTRIES" 03/09 là số tự báo, https://www.instagram.com/p/Dc1X0ppjk5A/) · cozy/healing "Color with Me" 9,4% · IP + giveaway 0/53 · series "Color the Classics" (≥9 bài, 05/2025–09/2026). 43/53 bài (81,1%) không có người trong khung. Tranh organic: chi tiết/trang trí 18/33 (54,5%), kawaii/cozy 7/33 (21,2%) — thẩm mỹ kawaii/pastel là của quảng cáo và App Store, không phải của organic.
- **Video:** nội dung view cao nhất là kỹ thuật (YouTube: Coloring Modes 8.131, Radial Palette Apple Pencil Pro 5.710, Shading & Layering 4.367; TikTok Glowing Light 7.250).
- **Paid:** 15/21 thẻ (71,4%) là creator POV (~6 footage từ một buổi quay; 13/15 nhãn partnership "HappyDownloads" — ai quay video là T4); copy có relax/unwind/stress/cozy ở 15/21 thẻ, 6/6 thẻ đang chạy (đến 13/10); 0/21 nhắc AI.
- **Đối tượng (T4):** healing primary ở App Store + paid (t-c; IG organic chỉ secondary); tô cơ bản và cute/cozy primary ở store/paid (t); chủ iPad + Pencil primary (c, ràng buộc sản phẩm); tranh phức tạp secondary (t-c); hobby artist/người tô nâng cao secondary (t); fan IP hoài niệm secondary, ngủ đông; cộng đồng secondary; trẻ em not-targeted (không áp dụng AA); tò mò AI not-targeted. Đối chiếu T3 (100 review US): thư giãn nhắc 20/100, paywall 32/100.
- **Thông điệp:** primary — thư giãn/thoát ly ("Color. Breathe. Unwind."); cộng đồng tử tế, winner chọn ngẫu nhiên ("A kind corner of the internet."); nội dung mới liên tục. "Nghệ sĩ thật, không AI" hạ xuống thấp-trung bình: luật thi cấm AI (12/42 bài luật toàn lịch sử; 3/7 trong 6 tháng) nhưng Help Center cho đăng tranh AI nếu ghi nguồn; IG 2024 từng đăng tranh AI.
- **Cảm xúc vs chức năng:** xem 2.3.
- **IMC:** thử thách tháng (recurring từ 07/2022; hiệu quả công khai thấp) · kỷ nguyên IP 09/2025–02/2026 (Smurfs, Peanuts, Neopets) rồi dừng · giveaway ProCase 12/2025 · 10 năm + TikTok LIVE + App of the Day 12/2025 · Creator POV paid từ 30/10/2025 · Gallery roundup + weekly book drop · Charcoal Brush gắn thử thách tháng 9 · chữ trích "review" phủ lên video từ 28/09 (nguồn thật chưa chứng minh: không khớp 505 review App Store thu được).
- **Bằng chứng T1 tiêu biểu:** `SP/pigment/ig/pigment_app/sheets/ig_sheet_01.jpg` (poster nền tối, sách mới); `SP/pigment/brand/appstore/shots/ipad_01.jpg` (hero "Color. Breathe. Unwind."); `SP/pigment/short/tt/digest/7691411308834475294/`; reel quay màn hình không lời với chữ phủ (12 reel IG chỉ có digest/bìa, chưa mở khung hình).
- **Hạn chế:** website chặn captcha; X chưa xác nhận; follower chỉ có một bản chụp nên "giảm quy mô" chỉ nói được về like mỗi bài và nhịp đăng; TikTok 6/17 và YouTube 8/14 video 6 tháng có digest.

### 3.3 Colora

- **Kênh và quan hệ nghệ sĩ:** kênh app rất nhỏ (IG @colora_app 592 follower, 4 reel 15–29/09, im đến 15/10). Phần lớn truyền thông qua kênh nghệ sĩ Didi Plums: IG 69.010 follower (24 bài từ 13/04; 4/232 bài nhắc Colora, 2/24 trong 6 tháng), TikTok (video ra mắt 26/03 125.800 view; 6/80 video nhắc Colora = 2,9% tổng view), newsletter (6/54 số). Quan hệ Didi với pháp nhân AF10 S.r.l./Ume Labs chưa xác nhận (Wayback rỗng, không tài liệu nối).
- **Trụ nội dung** (IG Didi, cửa sổ 6 tháng, n=23): ra sách mới + poll bìa 43,5% · tutorial/hiệu ứng/công cụ Ohuhu 21,7% · ASMR tô marker giấy 17,4% (31,9% trên mẫu 119 bài lệch về bài nhiều like) · giới thiệu app 8,3% (2/24). Nội dung viral thật là tô giấy ASMR của Didi, không phải nội dung app. Paid: 1 thân ~46 giây + 5 hook A–E, 100% video, 0 ảnh.
- **Đối tượng (T4):** cute/cozy primary (c); người tô sách giấy bằng marker cồn primary ở paid (t, nghiêng cao: cả 5 hook lấy giấy/sách/marker làm chuẩn); fan Didi primary ở ra mắt/organic (t); cộng đồng primary ở ra mắt/store, mờ ở paid (0/13 primary text, 0/10 lời thoại nhắc cộng đồng); tô cơ bản secondary; healing secondary (lời thoại quảng cáo 0/10 nhắc thư giãn; cảm xúc thư giãn có ở primary text, headline "The calm kind of creative", 2 reel POV); chủ iPad secondary; người vẽ chuyên nghiệp not-targeted nhưng độ tin chỉ trung bình (bản 1.0.27 ngày 09/10 thêm hue ring, harmony, hex, eyedropper); trẻ em not-targeted (tên "Adult Coloring Book", Terms 13+; xếp hạng tuổi 9+/12+/13+ không nhất quán); fan IP, Gen Z/anime, tò mò AI: not-targeted.
- **Thông điệp (hai lớp lệch nhau):** organic/store — "What if coloring had its own app? Well, I built it." · "social app for color lovers". Paid — "Ever been scared to ruin a page you love? So we made a place where you can color it, again and again." · "I know, a screen isn't paper. So we made the colors act like your markers…" · "A new page every day by a real artist. Never AI." (lần kéo đầu, 13 ID: có trong 7/9 video khác nhau, 10/13 ID, đã grep lại 13 digest; "a real artist" số ít trong lời thoại EN nhưng "real artists" ở primary text). Phụ: "I replaced doomscrolling with this", "POV: it's 10pm and this is your therapy now", "No layers, no complicated menus".
- **IMC:** Palette Generator Ohuhu miễn phí (07/2025 → nhúng vào app 08/2026) · beta TestFlight 13/03 → App Store 18/03 → reel/TikTok 26/03 → email 02/04 (founder-led, không có đối tác chiến dịch) · challenge tháng (Rainbow 04/2026: 0,15× trung vị) · "Biggest update ever" tô số + Android + 8 ngôn ngữ (31/08–08/09; 0,61× trung vị) · mở IG/FB app 14–29/09 · Meta Ads từ ≥18/09 (làn nhạc nền "New art" 18–24/09, rồi hook "scared to ruin a page" từ 27/09; hook A là cùng một video chạy lại 27/09, 01/10, 12/10) · cross-promo "free page của tháng, tô trong Colora" (newsletter 10/09, 01/10) · Didi × Ohuhu 26/09–10/10 (không gắn Colora).
- **Bằng chứng T1 tiêu biểu:** `SP/colora/ads/digest/1140111755371242/digest.md` (lời thoại "Ever been scared to ruin a page you love?…"); `SP/colora/ig/colora_app/sheets/ig_sheet_01.jpg` (POV iPad tô trang Athens, nến; mèo ngủ trên chăn); https://www.instagram.com/reel/DWW2WG_jN7G/ (reel ra mắt 26/03: 2,12× like, 13,1× comment so với trung vị tài khoản Didi).
- **Hạn chế:** 7/12 loại kênh riêng của app chưa xác nhận (WAF trả cùng trang cho handle bịa); chưa xem bên trong app (kể cả "tô số" 31/08); 7/14 reel Didi trong 6 tháng chưa có digest; 112 bài IG Didi cũ chưa xem hình; Ad Library báo ≈23 kết quả nhưng chỉ thấy 19 ID, không có chi tiêu.

### 3.4 Color Pop

- **Kênh:** paid là lõi (Meta, Google/YouTube, TikTok CCL, Reddit Ads u/ColorPopAI); owned là phễu SEO trang tô miễn phí (website ≈4.578 slug tag, Pinterest 8.032 pin, IG hằng ngày từ 14/09). TikTok @colorpopai là kênh hoạt động thật (35/51 video liệt kê được; 16 video ẩn chứa ≈69% like tích luỹ nên "ngừng đăng" chỉ đúng với 35 video thấy được). Sở hữu MWM: **trung bình-cao, gián tiếp** — lời thoại "So confession time. I downloaded ColorPop thinking it was just for kids…" trùng từng chữ giữa video TikTok 7574007353968790806 và quảng cáo Meta 1463152471922440 của Page "Color Pop"; Pinterest domain colorpop.ai xác minh. Còn thiếu bio/link nêu MWM; website vẫn trỏ về @colorpop.ai (tài khoản 2023, 0 video).
- **Trụ nội dung:** trang line-art miễn phí hằng ngày (IG 22/30 = 73,3%, caption khuôn 30/30, 0 nhắc app) · tranh người dùng đã tô (8/30 = 26,7%, 19/09–04/10 rồi dừng, không credit) · TikTok: "confession/mini therapy" 2/35 video = 90,7% tổng view (1 video 42,7M = 89,8%; cùng caption có video 37,2 nghìn và 5,5 nghìn view nên không kết luận "công thức chứng minh reach"), "fix it in one click" 7/35 = 20%, video AI 13/35 · YouTube Shorts bám IP/trend 27/41 (66%), 39/41 ≤10 giây · Meta: 91,6% video, cụm "Okay but have you tried Color Pop AI yet?" 147/186 = 79,0% thẻ Active (15/10). IG nghiêng anime (15/30) hơn cute thuần.
- **Đối tượng (T4):** tô cơ bản primary (c; "not an artist" là hook, không phải chân dung thật); healing primary (t); cute/cozy primary (t); fan IP/pop-culture và Gen Z/anime/nữ trẻ primary (không áp dụng AA); tò mò AI secondary (c); tranh phức tạp, chủ iPad + Pencil, cộng đồng secondary (t); phụ huynh/trẻ em secondary, độ tin thấp-trung bình (Meta Active 30/09 và 06/10 "if you need a break from your toddler…"; SEO Kids+Toddlers 7,7% so với Adults 5,8% trên 48/2000 danh mục; không áp dụng AA); người vẽ chuyên nghiệp weak (0 artist feature/CSR/collab trong 561+152 thẻ).
- **Thông điệp — tách theo thời gian:** *lịch sử (11/2025–02/2026, vẫn tái dùng một phần creative):* "not just for kids / mini therapy session in an app" · "Having trouble coloring under the black lines? Fix it in one click." · "I'm not even an artist like at all… it's like high-end coloring." *6 tháng gần nhất (từ 13/04):* nghiêng "AI + self-care" qua copy "Okay but have you tried Color Pop AI yet?" (self-care 98/121 thẻ Active ngày 13/10; chữ "therapy" 0/121), "Turn Photos into Drawings With AI / Imagine It. Color It.", Halloween "Spooky season, cozy mind". Phụ: community gallery/streak, tiết kiệm hơn giấy bút ("are you really about to drop 80 bucks on markers…" — Inactive 02/2026), brush "pro", free printable. Claim "no annoying ads" lệch review (51/100 review nhắc quảng cáo, T3).
- **Cảm xúc vs chức năng:** xem 2.3 (đa hướng: hook paid cảm xúc/xã hội hoặc một chức năng, thân bài thư giãn; IG organic thuần utility).
- **IMC / chiến thuật:** ra mắt AI generator 02/2023 (T3) · seeding TikTok 18–20/11/2025 · "Fix it in one click" từ 11/2025 (recurring, đa kênh) · "Grown-up reset" 02/2026 · batch creator + 13 video AI 17–23/07 · Reddit Ads 28/08–18/09 · IG hằng ngày từ 14/09 · Halloween từ 01/10 · "Okay but…" từ 18/09. Hạ thành chiến thuật đơn lẻ, chưa phải campaign phối hợp: Super Bowl 02/2026, landing Webflow 02/02–11/05 (203 thẻ, 193 video), Odyssey 19–21/08, Blank Canvas từ 06/10, Pink Ribbon Challenge 03/10 (cause-awareness nhẹ, không có donation). Nhịp thay creative: 53,2% thẻ sống ≤7 ngày (234/440 thẻ có đủ ngày) — chỉ nạp 561/≈1.200 thẻ nên chỉ giữ kết luận "volume cao, tái dùng creative".
- **Bằng chứng T1 tiêu biểu:** quảng cáo Meta 1463152471922440 (https://www.facebook.com/ads/library/?id=1463152471922440, Inactive từ 02/2026): tôi mở bảng khung hình — POV iPad + Apple Pencil tô môi kim tuyến, chữ phủ "Save your lipsticks, try them all virtually", lời thoại confession đè lên; `SP/colorpop/short/digest_tt/7574007353968790806/digest.md` (cùng lời thoại); `SP/colorpop/ig/retry15/sheets/ig_sheet_01.jpg`–`03.jpg` (22 trang line-art, tranh anime/kawaii/gothic có watermark).
- **Hạn chế:** không có chi tiêu/hiệu suất; Meta ≈69 digest trên 561 thẻ (≈12%), cụm "Okay but" 10 digest trên 147 thẻ; 22 Shorts YouTube và 16/51 video TikTok chưa xem khung hình; chưa mở app; Reddit chỉ qua kho lưu trữ.

### 3.5 Khoảng trống và hàm ý cho Artasy (T4)

Positioning hiện tại (v1, 02/10/2026, hiệu lực đến 30/11/2026, trạng thái "working hypothesis"): người tô màu trên iPad chịu áp lực công việc/nhịp sống; AA biến vài phút tô thành khoảng lặng bình yên, không đòi chuẩn bị hay kỹ năng; không phải app luyện kỹ năng, không trị liệu y khoa, không độc quyền "calm", không tô theo số. Bằng chứng ở đây là truyền thông của đối thủ, không phải dữ liệu AA; mọi mục dưới là giả thuyết cần kiểm bằng số liệu AA (Phase 1 "Color Your Calm") trước khi dùng.

**Ba chỗ đối chiếu với Positioning:**
1. "Không cần kỹ năng/chuẩn bị" không còn trống ở truyền thông — xem P1 mục 1.2. Độ tin: cao về việc có người dùng, trung bình về mức nhấn.
2. "Khoảng lặng ngắn ngày bận" bị chạm ở Color Pop, Colora, Lake. Color Pop nói thẳng "mini therapy" — ngôn ngữ AA đã cấm.
3. "Không phải app tô theo số": hồ sơ ghi bản cập nhật 31/08/2026 của Colora mô tả "tô số"; chưa xem trong app nên chưa rõ cơ chế. Độ tin thấp.

**Hãng nào đang giữ góc nào:**

| Góc | Người giữ | Mức giữ |
|---|---|---|
| Nghệ sĩ thật + không AI + chia doanh thu (tự khai) | Lake (định vị tĩnh); Colora (paid) | Cao/trung bình; Lake hiếm lặp ở nội dung hằng tuần (3/600 caption) |
| Thư viện mới hằng tuần + thử thách/Gallery | Pigment | Trung bình (like trung vị 11) |
| Cozy-cute thị giác nhất quán xuyên organic/paid/store | Colora | Cao |
| Cảm giác vật lý "marker thật" cho người tô sách giấy | Colora | Trung bình-cao ở paid |
| Kho creative paid + IP + AI + SEO printable | Color Pop | Cao về khối lượng; thông điệp bất nhất |
| Mẹo/tính năng một thao tác (giữ chân) | Lake (like trung vị 46); Pigment (video kỹ thuật view cao) | Trung bình |
| Healing/thư giãn ở tầng tuyên bố | Cả 4 | Đông; AA đã xác định không độc quyền |

**Góc còn trống hoặc chưa ai làm rõ (giả thuyết, độ tin thấp):**
- **G1** — giọng người dùng thật kể lại một khoảnh khắc nhẹ nhõm: Color Pop có format "confession" nhưng là kịch bản ghép, lời thoại mô-đun dùng lại trên nhiều footage, giọng hype và ngôn ngữ therapy; Lake/Pigment dùng giọng thương hiệu hoặc không mặt. Sắc thái AA (không hype, không therapy, không "bạn nên") khác Color Pop về nội dung nhưng giống về hình thức nên người xem lướt có thể gộp hai kiểu.
- **G2** — nhịp "không chấm điểm" ở hình thức nội dung: thử thách có winner (Pigment chọn ngẫu nhiên; Colora "One theme, one deadline"), checklist sách mới, mẹo kỹ thuật; chưa thấy hãng nào nói "xong hay dở dang đều được" (T4: vắng trong mẫu). Chưa có bằng chứng người xem thích hơn.
- **G3** — giải thích rõ miễn phí/trả phí: paywall là điểm đau được nhắc ở Pigment (32/100 review), Lake (84/154 review có nhắc giá/đăng ký — regex rộng, không phải tỷ lệ phàn nàn) và AA (33/44 review 1–2★ theo Positioning); cả 4 dùng "trang miễn phí" làm mồi, không hãng nào giải thích rõ trong truyền thông (vắng trong mẫu). Có thể là cơ hội truyền thông hoặc chỉ là vấn đề sản phẩm; chưa đủ bằng chứng khuyến nghị cụ thể.
- **G4** — iPad như thiết bị cho khoảnh khắc, không chỉ bối cảnh hình ảnh (xem P3 mục 1.2).
- **G5** — "dùng nhẹ, không streak/nhắc nhở ép buộc": Color Pop copy "Okay but" có streak + daily challenge; Pigment thử thách tháng có thưởng; Colora challenge theo hạn chót.

**Nên cân nhắc:** giữ "khoảng lặng bình yên" và cạnh tranh bằng giọng và thực thi; học nhịp catalog đều của Lake (NEW BOOK 21 ngày — rẻ, dễ giữ; mẹo ngắn có like cao nhưng chỉ chứng minh giữ chân người đã có app); học từ Colora cách đặt đúng nỗi đau của một nhóm thật thay vì "calm" chung (nhưng thấy rủi ro phụ thuộc một nghệ sĩ và thông điệp hai lớp lệch nhau); học từ Pigment rằng vòng UGC rẻ nhưng tương tác công khai thấp; chốt lập trường AI trước khi viết thông điệp.
**Nên tránh (theo brand voice và brand safety của AA):** ngôn ngữ "therapy/mini therapy/mental care/chữa lành"; hook "tô đẹp/không tràn viền/làm đúng" kiểu "fix it in one click"; IP không có giấy phép và trend-jacking; góc phụ huynh/trẻ nhỏ và "all ages"; chủ đề tôn giáo, LGBTQ+, hôn nhân trong lịch nội dung (Lake có Pride, Women's Day, Autism Day — lịch lễ AA chọn lọc, bỏ nhóm thuộc brand safety); nêu tên đối thủ trong copy; claim chưa kiểm chứng ("chia doanh thu cho nghệ sĩ" của Lake là tự khai; "10–20 trang/tuần" của Pigment chỉ 10/27 tuần có bài; "no annoying ads" của Color Pop lệch review).

---

## 4. Note

**Phương pháp.** Dữ liệu kéo ngày 13–15/10/2026. Instagram đọc bằng Graph API `business_discovery` (API chính thức, chỉ đọc bài công khai của tài khoản Business/Creator, không đăng nhập; token Meta dùng chung của công ty); video tải bằng yt-dlp (không đăng nhập), mỗi video cắt khung hình, OCR chữ trên màn hình và chuyển lời thoại bằng whisper (CPU); quảng cáo từ Meta Ad Library công khai; trang web chụp bằng Playwright. Con số tỷ lệ do script tính từ dữ liệu thô; nhãn trụ nội dung và nhãn cảm xúc/chức năng do một người gán (T4), lỗi thường gặp ở ranh giới giữa trụ (cozy so với healing, đội ngũ so với catalog).

**Phạm vi đã xem** (đếm từ lịch sử công cụ của các agent: file ảnh/bảng khung hình khác nhau đã mở bằng công cụ xem ảnh; thư mục video đã xử lý gồm khung hình + OCR + lời thoại):

| Hãng | Ảnh/bảng khung hình đã mở | Video đã xử lý | Instagram feed 6 tháng đã xem + gán nhãn | Video/quảng cáo đã xem | Chưa xem khung hình |
|---|---:|---:|---|---|---|
| Lake | 198 | 121 | 56/56 bài | IG reel 20/28 trong 6 tháng (toàn lịch sử 36/223); TikTok 17/17; Shorts 10/14 | 8 reel IG; 4 Shorts (nhãn từ tiêu đề) |
| Pigment | 185 | 134 | 53/53 bài | IG reel 24/24 có digest; TikTok 6/17; YouTube 8/14; Meta: 5 trong ≈6 footage POV khác nhau (21 thẻ) đã mở | 12 reel IG (chỉ digest/bìa); 11 TikTok + 6 YouTube |
| Colora | 147 | 94 | @colora_app 4/4; Didi 23/24 bài | Meta 19/19 library_id có digest; Didi: reel 7/14, TikTok 15/17 | 7 reel Didi; bài 14/10; 112 bài IG Didi cũ |
| Color Pop | 238 | 167 | 30/30 bài | TikTok 35/35 (28 bảng khung hình, 7 chỉ digest); Meta ≈69 digest/561 thẻ (≈12%) | 22 Shorts YouTube; 16/51 TikTok không liệt kê được |

**Kiểm chứng.** Hồ sơ từng hãng qua 2 góc độc lập (kiểm chứng bằng chứng: mở lại file gốc, tính lại số, đối chiếu trích dẫn; và góc tìm bằng chứng phản: lấy mẫu ngẫu nhiên seed=7 các bài hồ sơ không trích dẫn), rồi hoàn thiện; sau đó rà lỗ hổng toàn bộ (≈150 đường dẫn bằng chứng mẫu, 0 file thiếu). Ví dụ chỉnh sửa đã áp dụng: Lake wellbeing 6/80 → 4/80 (2 bài Pride không phải wellbeing); Pigment healing trên IG 21,3% → 11,3% (con số cũ bị thổi phồng bởi cozy/hashtag); Colora "Never AI 9/9 video" → 7/9 video khác nhau (grep lại 13 digest), healing hạ từ primary xuống secondary; Color Pop một bằng chứng sở hữu TikTok bị bỏ vì sai (ad 2106562500123939 là Mario, không phải cảnh Bart). Báo cáo này còn áp dụng các sửa của bước rà cuối: số 6 tháng của Lake (3/56 thay vì 5/100), bỏ câu "giveaway giảm ở cả 4 hãng" và "thi tài", tách thông điệp lịch sử/6 tháng của Color Pop, dùng cột 6 tháng cho Colora, bỏ sơ đồ trục cảm xúc ngụ ý thứ tự.

**Chưa biết hoặc không tiếp cận được:**
- Chi tiêu, hiệu quả, targeting quảng cáo của cả 4 hãng (Ad Library không cung cấp; số thẻ là cận dưới; Lake có thể chạy qua Apple Search Ads/Google, không kiểm được).
- Bên trong app của cả 4 (onboarding, paywall, cộng đồng, "tô số" của Colora).
- Follower chỉ có một bản chụp theo ngày kéo, không có chuỗi theo thời gian; nhân khẩu khán giả thật không có ("phụ nữ 25–40" của Lake là T4 + tự khai).
- Quan hệ Didi Plums với AF10 S.r.l./Ume Labs; quyền sở hữu TikTok @colorpopai (gián tiếp); nguồn thật của các câu "review" phủ trên video Pigment.
- Website Pigment bị captcha; X, linktr.ee, Reddit trực tiếp, kênh riêng của Colora trên TikTok/YouTube: không tiếp cận được hoặc không phân biệt được "không tồn tại" với "bị chặn".
- Mức chồng lấn khán giả với AA ở 7 thị trường (US, GB, CA, AU, VN, DE, FR): dữ liệu truyền thông chủ yếu tiếng Anh.

**Sự cố quy trình.** Giữa chừng (14/10) việc kéo Instagram chạm hạn mức theo giờ của app Meta dùng chung ("Application request limit reached", mức dùng 186%), nên nhánh Instagram của Pigment chạy lại sau khi hạn mức hồi (15/10). Marketing API (số liệu Meta Ads) không bị ảnh hưởng — đã thử cuộc gọi đọc tài khoản và insights trong lúc bị giới hạn. Các lần kéo sau nên chạy tuần tự, bản nhẹ (`--light`, bỏ `children{}`).

**Nội dung cấm.** Báo cáo này và bản tổng hợp chéo không có số tải/doanh thu và không dùng Sensor Tower/AppTweak (đã grep toàn bộ `_out/*.md`). Một số file thô/trung gian (chữ trang store, lời thoại quảng cáo) có huy hiệu số tải do chính hãng hiển thị (ví dụ "10M+ Downloads" trên Google Play) — không dùng làm số liệu và không trích ở đây.

**Bước chưa làm.** Chưa chạy bước phản biện The Evil của repo cho báo cáo này (đã có kiểm chứng 2 góc + rà lỗ hổng như trên); chưa mở nốt các video liệt kê ở bảng "Chưa xem khung hình".
