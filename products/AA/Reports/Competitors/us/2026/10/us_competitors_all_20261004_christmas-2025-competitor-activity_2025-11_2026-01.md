# Hoạt động của đối thủ trong mùa Giáng sinh 2025 — Artasy, thị trường US, 11/2025–01/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-04
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** crawl công khai (Meta Ad Library, Instagram, TikTok, YouTube, App Store, Wayback Machine, AppTweak) do Claude chạy thay Codex; không dùng skill phân tích
**Period so sánh:** không so kỳ. Cửa sổ quan sát 01/11/2025–10/01/2026; nền 01/10–31/10/2025 để thấy ai đổi nhịp quanh lễ
**Nguồn dữ liệu:** Meta Ad Library US (crawl 04/10/2026); Instagram qua Graph API business_discovery; TikTok/YouTube qua yt-dlp; App Store US (lịch sử phiên bản, bản lưu Wayback 05/11/2025–13/01/2026); `Raw Data/Market Metrics/art/2025/AppTweak/at_ratings_6744361460-1183717726_us-gb-ca_2025-09-01_2026-09-24.csv`; bản sao dữ liệu thô: `products/AA/scratchpad/xmas-competitor-christmas-20261004/` (không commit)
**Scope:** 12 đối thủ đã có trong project + 8 app mới tìm thêm (5 tô màu/tô số, 3 thiền/self-care). Chỉ App Store US và kênh công khai tiếng Anh. Chỉ báo dữ kiện đã thấy; không có khuyến nghị.

Tầng bằng chứng: **T1** bản ghi của nền tảng (ghi chú phiên bản, trang App Store lưu Wayback, lịch sự kiện in-app) · **T2** đo từ chỉ số (đếm quảng cáo, bài đăng, lượt xem, số đánh giá) · **T3** lời kể công khai (chữ trong quảng cáo/caption, bình luận Reddit, kết quả tìm kiếm) · **T4** suy luận, có nhãn.

---

## 0. Chốt

- **Tình tiết chính:** 6/12 đối thủ đã có trong project có hoạt động Noel nhìn thấy được (Lake, Pigment, Recolor, Happy Color, Zen Color, Color Goods). Dạng lặp lại nhiều nhất: bộ tranh/sự kiện theo mùa (Advent Calendar, thử thách tháng 12, bộ holiday) và nội dung kể chuyện "cozy/kindness" trên social.
- **Giá:** chỉ 2 đối thủ có ưu đãi nhìn thấy: Recolor (Black Friday "10 MONTHS FREE", gói năm giảm 50%, gói tháng giảm trên 60%, T1 ngày 18/11/2025) và Lake (mã KINDNESS25 giảm 25% gói năm, T3, đăng 19/12/2025). Happy Color, Pigment, Color Pop, Zen Color: không thấy ưu đãi giá.
- **Quảng cáo trả phí:** Color Pop và Zen Color chạy số lượng creative lớn trong cửa sổ (438 và 759 quảng cáo trong Ad Library, T2) nhưng chữ quảng cáo không có từ khoá Noel nào; khung hình Color Pop xem tận mắt (6 quảng cáo) là quay iPad + Apple Pencil, không có hình Noel.
- **Rủi ro lớn nhất:** Ad Library không cho thấy chi tiêu và độ phủ không đều theo từng nhà quảng cáo — AA chi tiêu Meta US mỗi ngày từ 01/01/2026 (file chi tiêu theo ngày), nhưng Library chỉ có 11 quảng cáo của AA, tất cả bắt đầu từ 22/09/2026. Vì vậy "không thấy quảng cáo" ≠ "không chạy".

---

## 1. Executive Summary — bản đồ hoạt động Noel 2025

| Đối thủ | Nhóm | Hoạt động theo mùa đã thấy (kèm ngày) | Ưu đãi giá | Độ chắc |
|---|---|---|---|---|
| Lake | Đã có | Icon app đổi màu Noel từ 02/12/2025 (v4.18.0); dải "Sparkle Season" trong app đăng 10/12; bộ holiday "Act of Kindness" ra 25/12 (IG); playlist "Colorful Holiday Hits"; giveaway 2 gói năm (đóng 29/12); reel 01/12 "Didn't buy one thing on Black Friday" (20 like) | Mã KINDNESS25 giảm 25% gói năm (reel IG + TikTok 19–22/12) | T1 (ghi chú phiên bản), T3 (caption) |
| Pigment | Đã có | Bản quyền thương hiệu: Peanuts/Snoopy Noel (16–25/12), sách Nutcracker (11/12), Neopets (18/11); thử thách "#2025DecemberChallenge – Cozy & Bright" (01/12); giveaway 19/12 | Không thấy | T3 (caption IG/TikTok); không có ghi chú phiên bản mùa lễ (v3.8 08/12 chỉ nói Help Center) |
| Recolor | Đã có | Ghi chú v5.6.10 ngày 22/12: "Christmas offers!"; listing 18/11 nhắc "Event for the Holiday Season: Advent Calendar"; mục "Christmas / Color for the holidays" | "10 MONTHS FREE – Black Friday offer" (18/11, "claim before end of week"); gói năm giảm 50%; gói tháng giảm trên 60% | T1 (Wayback + ghi chú phiên bản) |
| Happy Color | Đã có | Sự kiện in-app có ngày: Advent Calendar 01–25/12 (25 quà), "Winter with Mickey & Minnie" 20/11–21/12, "Color and Send your Postcards" 25/11–26/12; subtitle 13/12: "The holiday season just feels better with Disney"; 2 quảng cáo "Color Your Holiday Magic!" (18/11–11/12 và 10/12 trở đi) | Không thấy giảm giá (Premium tháng 9,99 USD, năm 49,99 USD) | T1 (trang Wayback 13/12) |
| Zen Color | Đã có | Thử thách "Warmth & Wonder" và "Santa's Herald" (16/11–01/12); subtitle 22/11: "Snow and home's warmth meet in festive joy"; trang App Store dẫn tới app riêng "Christmas Color by Number Game" cùng nhà phát hành | Không thấy | T1 (Wayback 22/11) |
| Color Goods | Đã có | v1.9.6 ngày 24/11: 2 bộ holiday (FUNNY SANTA, MERRY FRIENDS, 48 trang); v1.9.3 04/10 Halloween; v2.0 24/12 thêm like/chia sẻ | Không thấy | T1 (ghi chú phiên bản) |
| Cozy Home | Đã có | Chỉ thấy qua TikTok `@cozyhome_color` (chưa xác nhận là kênh của Abovegames; tài khoản lập 15/12/2025): 15 bài trong cửa sổ, 8 bài nhắc christmas/holiday. Ghi chú phiên bản chỉ "minor stability" | Không thấy | T3, chủ tài khoản chưa xác nhận |
| Color Pop (MWM) | Đã có | Quảng cáo Meta giữ một công thức quanh năm (xem §3.1). Listing 19/11: subtitle "Level up your art with brand-new creative tools." Menu AI trên web có "Reindeer", "Turkey", "December" | Gói "Weekly Special Offer" 3,99/7,99 USD cạnh "Weekly Premium Pass" 7,99 USD (19/11); không chứng minh giảm giá | T1, T2 |
| Colorfy (Wildlife Studios) | Đã có | Ghi chú v6.30.0 (21/10): "New images". Tài khoản TikTok EU của "Wild Life Inc." có 9 quảng cáo (16/06/2025–09/01/2026) cho app *Color by Number*, 22/12–09/01 quay trước cây thông (agent đọc thư viện TikTok, T3). Không có TikTok/IG chính thức đọc được | Không thấy | T3 |
| Colouring Book for Me · Infinity · Bloom | Đã có | Không thấy hoạt động Noel. Infinity: 3 bài Facebook tháng 12, 132 quảng cáo Library đều bắt đầu từ 01/2026. Bloom: 238 quảng cáo Library bắt đầu 01–02/2026 | Không thấy | T2 (vắng mặt, xem §4 về độ phủ) |
| **Mới** — Dazzly (GEODE) | Tô theo số kiểu kim cương | TikTok: 8 bài, tất cả tháng 10 (2,3 triệu views một bài ngày 11/10); không bài nào sau 11/10/2025. Library: 78 quảng cáo, 0 trong cửa sổ | — | T2 |
| **Mới** — Paint.ly, Tayasui, Colorscapes, Impala "Color Party" | Tô màu/tô số | Paint.ly: 62 bài IG (29/29/4 theo tháng 10/11/12), 1 bài nhắc mùa lễ. Tayasui: 11 bài IG, 0 bài mùa lễ. Colorscapes: không thấy quảng cáo Meta (page tìm được, 0 quảng cáo). Impala: 1 bài IG (giveaway Noel) | — | T2 |
| **Mới** — Headspace | Thiền (gián tiếp) | Black Friday: trang chủ giảm 50% 07–30/11 và "Cyber Monday exclusive" 50% ngày 03/12 (Wayback); 13 video YouTube 29/10–02/12 gắn link 50% (`utm_content=meditation_BFCM`); TikTok "2026 is a blank slate / pick a New Year's intention" 30/12 đạt 4,9 triệu views | Giảm 50% | T1, T2 |
| **Mới** — Finch | Self-care (gián tiếp) | Sự kiện tháng 12 "Frosted Fairytale" (chủ đề Nutcracker) báo 25/11 (132 nghìn views); video 16/12 với âm thanh "All I Want For Christmas", caption không có từ mùa lễ: 6,1 triệu views | Không thấy | T2 |
| **Mới** — Calm | Thiền (gián tiếp) | Trang đích "40% off Calm Premium" (lưu 07 và 14/11); 136 bài IG, 4,4% có từ khoá Noel | 40% (không chứng minh gắn Noel) | T1/T2 |

---

## 2. Bảng số

### 2.1 Social organic — số bài và tỉ lệ có từ khoá Noel trong 01/10/2025–10/01/2026

| Đối thủ · kênh | Follower | Bài trong cửa sổ | Theo tháng 10/11/12/01 | % có từ khoá Noel | Black Friday | Giveaway | Đếm ngược |
|---|---:|---:|---|---:|---:|---:|---:|
| Lake · IG | 21.403 | 40 | 11/11/16/2 | 37,5% | 1 | 1 | 0 |
| Lake · TikTok | 1.544 | 10 | 3/4/3/0 | 30,0% | 0 | 0 | 0 |
| Pigment · IG | 42.012 | 46 | 16/10/16/4 | 28,3% | 0 | 1 | 0 |
| Pigment · TikTok | 742 | 32 | 11/6/11/4 | 34,4% | 0 | 2 | 0 |
| Pigment (kênh Pixite) · YouTube | 17.600 | 26 | 14/4/7/1 | 23,1% | 0 | 1 | 0 |
| Happy Color · IG | 267.423 | 74 | 23/20/24/7 | 28,4% | 0 | 1 | 2 |
| Happy Color · TikTok | 14.600 | 48 | 8/17/18/5 | 31,2% | 0 | 0 | 0 |
| Zen Color · TikTok | 10.700 | 484 | 415/67/0/2 | 0,0% | 0 | 0 | 0 |
| Color Pop · TikTok `@colorpopai` (quan hệ với MWM chưa xác nhận) | 38.400 | 14 | 0/7/7/0 | 0,0% | 0 | 0 | 0 |
| Cozy Home · TikTok (chủ chưa xác nhận) | 287 | 15 | 0/0/7/8 | 100%* | 0 | 0 | 0 |
| Dazzly · TikTok | 1.385 | 8 | 8/0/0/0 | 0,0% | 0 | 0 | 0 |
| Paint.ly · IG | 420 | 62 | 29/29/4/0 | 1,6% | 0 | 0 | 0 |
| Headspace · TikTok | 1.800.000 | 78 | 24/20/25/9 | 37,2% | 1 | 0 | 1 |
| Headspace · YouTube | 1.160.000 | 84 | 30/22/28/4 | 9,5% | 13 | 0 | 0 |
| Finch · TikTok | 481.200 | 111 | 37/33/31/10 | 6,3% | 0 | 0 | 0 |
| Calm · TikTok | 1.100.000 | 88 | 33/23/24/8 | 13,6% | 0 | 0 | 0 |

\* Từ khoá "cozy" nằm trong cờ nên Cozy Home và Calm bị tính cao; từ khoá chặt hơn (christmas/holiday) cho Cozy Home 8/15 bài. IG chỉ có like và comment, không có views. Facebook không đọc được cho hầu hết tài khoản (§4).

### 2.2 Meta Ad Library US — quảng cáo giao với 01/11/2025–10/01/2026 (crawl 04/10/2026)

| Nhà quảng cáo | Tổng quảng cáo thấy trong Library | Giao với cửa sổ | Định dạng | Quảng cáo có từ khoá Noel/ưu đãi trong chữ | Ghi chú |
|---|---:|---:|---|---:|---|
| Color Pop (page chính) | 1.220 | 438 | 438 video | 0 | 13/89/186/150 quảng cáo bắt đầu trong 10/11/12/01; 64 quảng cáo bắt đầu cùng ngày 18/11/2025; 339/438 cùng headline "Have a break and color!" |
| Zen Color (2 page) | 693 + 1.201 | 373 + 386 | 660 video, 99 ảnh | 0 | 670 quảng cáo headline "Zen Color – Your Coloring Book 2025", 89 bản "2026" |
| Happy Color | 150 lấy được / 2.738 báo | 74 | 54 DCO, 20 video | 2 | Chủ đạo Disney và Star Wars; 2 quảng cáo "Color Your Holiday Magic!" (18/11/2025 và 10/12/2025). Chưa lấy hết (bị giới hạn 150 nhóm) |
| Pigment / Pixite | 2 + 3 | 0 | — | 0 | Tất cả bắt đầu từ 30/01/2026 |
| Infinity | 132 | 0 | — | 0 | Bắt đầu 01–02/2026 |
| Bloom | 238 | 0 | — | 0 | Bắt đầu 01–02/2026 |
| Dazzly | 78 | 0 | — | 0 | — |
| Lake · Recolor · Colorfy · Cozy Home · Color Goods · Colouring Book for Me | không tìm được page có quảng cáo | — | — | — | Tìm theo tên trả về nhà quảng cáo không liên quan |
| AA (Artasy) — đối chứng | 11 | 0 | — | — | Tất cả bắt đầu 22/09–02/10/2026 dù AA có chi tiêu Meta mỗi ngày từ 01/01/2026 (§4) |

### 2.3 Số đánh giá mới trên App Store US (iPhone), AppTweak — chỉ báo gián tiếp mức sử dụng, không phải lượt tải

| App | Tháng 10/2025 | Tháng 11 | Tháng 12 | 01–11/01/2026 | Tháng 12 / tháng 11 |
|---|---:|---:|---:|---:|---:|
| Pigment | 1.950 | 1.842 | 3.067 | 1.264 | ×1,67 |
| Lake | 820 | 772 | 1.136 | 405 | ×1,47 |
| Color Pop | 14.391 | 19.360 | 22.298 | 7.599 | ×1,15 |
| Artasy | 51 | 17 | 2 | 2 | ×0,12 |

Nguồn: hiệu số số đánh giá luỹ kế đầu mỗi tháng (T3, AppTweak). Chỉ có dòng iPhone cho US; AA có 84,6% lượt tải đầu từ iPad (báo cáo bản đồ đối thủ 26/09) nên số của AA và các app khác không cùng cơ sở thiết bị. Hộp thoại xin đánh giá và bản phát hành làm lệch số này.

---

## 3. Chi tiết

### 3.1 Color Pop — quy mô lớn, một công thức, không đổi theo mùa
- **Đã thấy (T2/T3):** 438 quảng cáo video giao với cửa sổ; quảng cáo đầu tiên trong Library bắt đầu 28/10/2025; 64 quảng cáo bắt đầu cùng ngày 18/11/2025. Chữ: "Have a break and color! — Looking for a cool way to chill?" (339/438 cùng headline). 6 quảng cáo xem khung hình: người quay iPad + Apple Pencil; chữ trên màn hình "POV: It's time to get cozy on your iPad", "my girlfriend was obsessed", "having trouble coloring under the black lines?"; một khung là bìa phim Stranger Things 5 (tranh tô theo hình đang thịnh hành), không có hình Noel.
- **Trùng khớp quan sát được (T3):** TikTok `@colorpopai` được lập 18/11/2025; video cùng ngày 18/11 có caption "Looking for a cool way to chill?" đạt 42,7 triệu views (152.600 like), cùng câu với phần thân quảng cáo Meta. Quan hệ giữa `@colorpopai` và MWM chưa được xác nhận bằng nguồn công khai nào; liên hệ chỉ dựa vào trùng chữ và trùng ngày (T4).
- **Chưa biết:** chi tiêu; ảnh quảng cáo Meta có chuyển sang Noel ở các quảng cáo khác ngoài 6 quảng cáo đã xem hay không.

### 3.2 Zen Color — sản xuất creative theo lô; Noel đi qua kênh cửa hàng
- 759 quảng cáo giao với cửa sổ, hầu như cùng một headline (670 bản "2025"); TikTok `@zencolor.app` đăng 415 video tháng 10/2025, 67 tháng 11, 0 tháng 12, 2 tháng 01 (577 video từ 05/09/2023 tới 04/01/2026, T2). Video 31/10/2025 "The ultimate stress reliever!" 5,9 triệu views.
- Noel xuất hiện ở trang cửa hàng (thử thách, subtitle, app Christmas riêng — T1), không ở chữ quảng cáo hay caption TikTok.

### 3.3 Lake — Noel kể bằng "kindness"; có mã giảm giá từ đối tác nội bộ
- Chủ đề cả mùa là "act of kindness / random acts of kindness": bộ holiday 25/12, mã KINDNESS25 ("our little act of kindness is gifting you…"), giveaway "tặng một gói năm cho người cần được tử tế". Bài IG 29/12 đóng giveaway đạt 66 like, 76 comment (nhiều comment nhất trong các bài IG của kênh trong cửa sổ).
- Bài TikTok có view cao nhất trong mùa: time-lapse tô tranh Noel bằng Apple Pencil trên iPad, 1.393 views (17/12). Kênh TikTok chỉ 1.544 follower.
- Tháng 11 không có chiến dịch giá nhìn thấy; bài duy nhất nhắc Black Friday là reel 01/12 "Didn't buy one thing on Black Friday" (20 like), nội dung phi thương mại.
- Ghi chú phiên bản: 02/12 icon Noel; 15/12 công cụ Smudge; 18/12 tính năng Search ("an early Christmas present").
- Reddit (T3, kho lưu trữ): 05/01 và 08/01/2026 hai bình luận tự xưng nhân viên Lake nói "no AI"; 30/01/2026 một người dùng nói "cannot afford the subscription".

### 3.4 Pigment — bản quyền thương hiệu + thử thách cộng đồng
- Peanuts/Snoopy Noel (3 reel 16–25/12), sách Nutcracker (11/12), Neopets (18/11, 91 like), thử thách "Cozy & Bright" (01/12 và 10/12). Giveaway cùng đối tác (procase) ngày 19/12: 98 like, 295 comment (nhiều comment nhất trong các bài IG của kênh trong cửa sổ).
- Tỉ lệ bài có từ khoá Noel 28–34% trên IG/TikTok; kênh YouTube chung của Pixite có 26 bài trong cửa sổ.
- Không có ghi chú phiên bản hay ưu đãi giá theo mùa trong dữ liệu đã đọc.

### 3.5 Happy Color — lịch sự kiện in-app dày nhất đã thấy
- Ba sự kiện chồng nhau, cộng thêm "Kindness Unwrapped: Advent Calendar" (25 mini-story) trong mô tả; bài IG ra mắt Advent Calendar 01/12: 234 like, 89 comment. TikTok 28/12 "shake your phone" (quả cầu tuyết) 380 views.
- Quảng cáo Meta quanh Disney/Star Wars; 2/74 quảng cáo có chữ Noel (T2, mẫu chưa đầy đủ).

### 3.6 Recolor — nơi duy nhất có ưu đãi Black Friday đã kiểm bằng trang cửa hàng
- Bản lưu 18/11/2025: "10 MONTHS FREE – Black Friday offer inside. Biggest offer ever, limited time only" + gói năm −50% + gói tháng −60%+. Ghi chú v5.6.10 ngày 22/12 chỉ có "Christmas offers!" (không nêu mức). Không có TikTok/IG/YouTube hoạt động trong cửa sổ (TikTok cuối 12/12/2023; YouTube cuối 14/09/2022; Facebook cuối 08/10/2024). Không có quảng cáo Meta US trong Library.

### 3.7 Các nhóm gián tiếp (Headspace, Finch, Calm)
- Headspace đặt ưu đãi 50% xuyên Black Friday–Cyber Monday ở cả web, YouTube lẫn TikTok; nội dung Noel/Năm mới là hoạt ảnh thở, không lời (video 14/12 1,3 triệu views, không CTA).
- Finch gắn Noel vào sự kiện trong app (Frosted Fairytale) và dùng âm thanh bài hát Noel không đưa vào caption.
- Hai nhóm này có tương tác lớn hơn nhiều lần nhóm tô màu (4,9 và 6,1 triệu views so với đỉnh 1.393 views của Lake trên TikTok). Khác biệt quy mô tài khoản (1–2 triệu so với 1–40 nghìn follower).

---

## 4. Note

**Giới hạn đã đo/kiểm:**
- **Ad Library:** không có chi tiêu, không có hiệu suất. Phép kiểm đối chứng với chính AA: Library US chỉ trả 11 quảng cáo của Artasy, tất cả bắt đầu từ 22/09/2026, trong khi file chi tiêu Meta theo ngày của AA có spend mỗi ngày từ 01/01/2026 (01–10/01/2026: 0,55–0,82 triệu VND/ngày). Quy tắc Meta lưu quảng cáo đã tắt chưa được xác minh; nên số quảng cáo trong cửa sổ là cận dưới và không so được giữa nhà quảng cáo. Happy Color mới lấy 150/2.738 nhóm.
- **Google Ads Transparency Center** bị chặn bằng captcha sau khoảng 60 lượt gọi; bảng công khai của Google trên BigQuery chỉ có vùng EEA và không ghi tên app → không có danh sách quảng cáo Google US cho đối thủ nào ngoài Pixite (3 quảng cáo, cho app Zinnia, 05–10/2026).
- **TikTok Ads:** thư viện chỉ phủ EU/UK/CH; Creative Center chỉ có kỳ 7/30/180 ngày → không có quảng cáo TikTok Noel 2025 cho US.
- **Facebook:** Graph API không cấp quyền đọc; cuộn trang công khai chỉ thấy ~10 bài gần nhất → chỉ Zen Color phủ đủ cửa sổ (4 bài).
- **Instagram:** `recolorapp`, `colorfy*`, `colorgoods`, `colorpopapp`, `happycolor.app`… trả "Invalid user id" → không đọc được; IG chỉ có like/comment.
- **Lịch sử phiên bản App Store** chỉ có 26 bản gần nhất mỗi app; Color Pop cập nhật quá dày nên bản Noel 2025 đã trôi khỏi danh sách; Infinity không có bản trong cửa sổ.
- **Bản lưu Wayback** là "thấy vào ngày X", không phải ngày bắt đầu/kết thúc ưu đãi.
- Reddit: truy cập trực tiếp bị chặn; dùng kho lưu trữ công khai (thứ cấp). Không có bài báo, gift guide hay deal-site (9to5Mac, MacStories) nêu ưu đãi/Noel của nhóm tô màu trong cửa sổ.
- Một số tóm tắt tìm kiếm nói Recolor có Advent Calendar 12/2025, Lake có "12 days of Christmas", Colorscapes có gói Christmas; trang gốc không xác nhận nên không đưa vào bảng (riêng "Advent Calendar" của Recolor có trong listing 18/11, T1).
- Cờ từ khoá: bản đầu khớp nhầm "self" và "adventure"; đã thay bằng cột `xmas_kw` chặt hơn trong `social_posts.csv`.

**Câu hỏi còn mở (có thể trả lời bằng dữ liệu, chưa kéo):**
1. Chi tiêu quảng cáo/ước lượng lượt tải đối thủ theo tuần 11/2025–01/2026: nguồn có thể là AppTweak (ước lượng downloads/revenue; các file `downloads__*`/`revenues__*` trong `_raw` hiện đều trả rỗng) hoặc Sensor Tower — chưa kéo cho cửa sổ này.
2. Quảng cáo Meta của Color Pop từ 18/11 có nhắc/hiển thị Noel ở các creative chưa xem không (mới xem 6/438).
3. `@colorpopai`, `@cozyhome_color`, `@colorfy` (YouTube) có thuộc đúng nhà phát hành không.
4. Lake/Recolor/Pigment có chạy quảng cáo Meta US trong cửa sổ không: Library không trả → cần nguồn khác (đối chiếu với data ASA/AppTweak keyword, hoặc người dùng thấy quảng cáo).
5. Ưu đãi Black Friday của Lake, Pigment, Color Pop, Zen Color trên email/thông báo trong app: chưa tìm được bản lưu newsletter công khai nào.
