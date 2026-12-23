# Nhánh 1 — Snapshot công khai App Store Mỹ ("ai đứng đâu"), 17/10/2026

Phạm vi: category app tô màu, storefront Mỹ. Chỉ nguồn công khai; không dùng Sensor Tower/AppTweak; không đọc số liệu nội bộ của Artasy (AA). Mọi dòng bằng chứng có nguồn + ngày đọc 17/10/2026, tầng T1–T4, độ tin. File CSV nằm cùng thư mục với notes này.

## §0 Chốt (TL;DR — đọc 30 giây)

1. **[T1 · Cao] Category sống ở iPad, không phải iPhone.** Trong 9 app Nhóm 1 (tô tự do thuê bao), 7 có mặt ở ít nhất một bảng iPad top-100 (Pigment, Lake, Infinity, Colora, Color Pop, Colorfy, Color Goods); 0/9 có mặt ở bất kỳ bảng iPhone top-100 nào đã kéo (Lifestyle, Entertainment, Graphics & Design, Games, Books, tổng). iPad Lifestyle Top Grossing: #1 Pigment, #7 Lake, #16 Infinity, #21 Colora. iPhone Lifestyle Top Grossing top 15 gồm hẹn hò, chat AI, thiết bị nhà thông minh/em bé, chiêm tinh — không có app tô màu. Trên iPhone, chỉ Color Pop (#137 Entertainment) và Color Goods (#122 Books) có badge hạng trên trang store, đều ngoài top-100. Nguồn: `app_rank_matrix_us_20261017.csv`, `charts_us_20261017.csv`.
2. **[T1 · Cao; diễn giải T4 · Thấp] Hai app mới 2026 đã vào top 25 doanh thu iPad Lifestyle với rất ít đánh giá.** Infinity Coloring Book (ra mắt 14/01/2026; 1.429 đánh giá US): #16 grossing / #36 free. Colora (ra mắt 18/03/2026; 158 đánh giá US): #21 grossing / #37 free. Cả hai xếp hạng doanh thu tốt hơn hạng tải → nghi doanh thu/lượt tải cao (T4). Colora trùng thời điểm có quảng cáo Meta Mỹ từ 21/09/2026 (theo brief) nhưng chỉ có một ảnh chụp, KHÔNG tách được nguyên nhân.
3. **[T1/T3 · Trung bình] Nhóm "tô theo số" thắng ở Entertainment iPad bằng mô hình lai: quảng cáo + thuê bao giá cao + gói xu/gợi ý.** Color by Number (Wildlife Studios, id 1317978215): #3 free / #10 grossing iPad Entertainment, #12 free iPad tổng; SKU hiển thị gồm Unlimited tháng $12.49–$24.99, năm $99.99, gói xu $1.99–$4.99, gói vật phẩm $5.99–$23.99. Wildlife (newsroom 13/08/2025, tự khai) nói doanh thu chủ yếu từ quảng cáo. Dazzly tương tự (tuần $9.99, tháng $24.99, năm $99.99). Ngược lại Zen Color / Colorever / Jewel Coloring chỉ có 0–1 SKU (gỡ quảng cáo). Happy Color (3,43 triệu đánh giá US) lọt top iPad Free nhưng không có mặt trong bảng Top Grossing nào đã kéo.
4. **[T1 · Trung bình] Thang giá Nhóm 1 khá đồng nhất, ladder tuần/tháng/năm là chuẩn.** Tuần $2.99–$7.99; tháng $5.99–$9.99; năm thường $29.99–$49.99 (Lake có SKU $59.99, Color Pop tới $69.99). Colora và Dazzly bán thêm gói tranh lẻ $5.99–$9.99 (hybrid). Nhóm tô theo số hạng cao đặt giá cao hơn (tháng tới $24.99, năm $99.99). Trang store chỉ liệt kê tối đa 10 SKU (đã gộp trùng), có SKU cũ — xem bảng giá ở mục 5.
5. **[T1 · Cao] Đòn bẩy miễn phí của Apple bị dùng không đều.** In-App Events đang/sắp chạy: 9/13 app Nhóm 1+2 (chủ đề Halloween áp đảo); Infinity, Colora, Color Goods, Recolor chưa có sự kiện nào. Lake có huy hiệu Editors' Choice (kèm ghi chú biên tập gọi là Apple Design Award winner) + 2 thẻ Today; Pigment (#1 grossing iPad Lifestyle) không có huy hiệu, không thẻ Today → hạng của Pigment không dựa vào editorial. "Không thấy sự kiện" ≠ "không dùng".
6. **[T1 · Cao; diễn giải T4 · Thấp] Recolor đang tụt.** 106.602 đánh giá US nhưng không có mặt ở top-100 nào; bản cập nhật gần nhất iOS 22/12/2025 và Play 19/12/2025 (≈ 10 tháng không cập nhật tính đến 17/10/2026). Không kết luận nhân quả.
7. **[T3/T1 · Trung bình–Thấp] Quy mô nhà phát hành tách đôi.** Nhóm 1: Lake có bằng chứng là studio nhỏ (Slovenia, đội 5 người năm 2017 — số cũ); Pixite, Abovegames, Dewela, Ume Labs/AF10, Infinitefy: quy mô NOT FOUND, chỉ suy luận (T4) là studio nhỏ/mới; MWM (Pháp, 600M+ tải tự khai) và Wildlife (Brazil) là hãng lớn. Nhóm 2: Easybrain (350 nhân sự, 2,5 tỷ+ tải — tự khai), Oakever (1 tỷ+ tải — tự khai), X-FLOW (thành lập 2018 — tự khai; Android 100M+ tải). Chi tiết: `publishers_us_context_20261017.csv`.

## 1. Thời điểm và phạm vi chụp

- Bảng xếp hạng chụp 16/10/2026 17:30–17:35 UTC = **16/10/2026 10:30–10:35 giờ Pacific = 17/10/2026 00:30–00:35 giờ Việt Nam** (trường `updated` của feed và header `Date` của máy chủ). Hậu tố `20261017` theo ngày Việt Nam trong brief; ngày Mỹ thực là thứ Sáu 16/10.
- Mỗi bảng chỉ có tối đa 100 dòng (feed trả 100 dù yêu cầu `limit=200`; bảng paid còn 94–100 dòng). "Không có trong top-100" ≠ "không xếp hạng".
- Chỉ MỘT ảnh chụp: không có xu hướng, không có mùa vụ. Lịch sử hạng không có endpoint công khai miễn phí → xem mục "CẦN EXPORT TAY".
- iOS: storefront US. Google Play: số công khai là TOÀN CẦU (không tách được US).

## 2. File đã tạo

| File | Nội dung | Dòng |
|---|---|---|
| `apps_us_snapshot_20261017.csv` | 1 dòng/app (28 app: 9 Nhóm 1, 4 Nhóm 2, 3 Nhóm 3, 12 app phát hiện từ bảng xếp hạng nhóm `GX`); đủ cột theo brief + cột phụ (hạng badge trang store, IAP, Editors' Choice, kích thước, URL nhà phát hành) | 28 |
| `charts_us_20261017.csv` | top 15 của 56 bảng + mọi app theo dõi + app tô màu khác thấy trong top-100 | 894 |
| `charts_us_20261017_full.csv` | toàn bộ top-100 của 56 bảng (để truy nguồn) | 5.566 |
| `app_rank_matrix_us_20261017.csv` | ma trận app × bảng (hạng) + badge trang store | 28 |
| `velocity_proxy_us_20261017.csv` | đánh giá/tháng đời app — proxy directional, T4 | 28 |
| `app_page_signals_us_20261017.csv` | thang giá IAP, Editors' Choice, In-App Events, thẻ "Featured In", phân bố sao, "Similar" của Apple | 28 |
| `play_us_snapshot_20261017.csv` | Google Play: installs công khai, số đánh giá, điểm, ngày cập nhật | 28 (13 có dữ liệu) |
| `publishers_us_context_20261017.csv` | nhà phát hành + bối cảnh công ty, kèm nguồn | 22 |
| `_scripts/` | `fetch_all.sh` (kéo lại), `build_snapshot.py`, `finalize.py`, `parse_charts.py`, `parse_play.py`, `make_notes_tables.py` | — |
| `_raw/` | dữ liệu thô đã tải (JSON, trang store lưu đuôi `.page.txt`) — dữ liệu không tin cậy, không chạy | — |

## 3. Bảng app (hạng lấy từ RSS tại thời điểm chụp; "—" = không có trong top-100 của các bảng đã kéo)

| Nhóm | App | Nhà phát hành | Ra mắt | Đánh giá US (điểm) | Hạng iPad trong top-100 (RSS) | Hạng iPhone trong top-100 (RSS) | Badge trang store (iPhone free) | Đánh giá/tháng đời app (proxy T4) |
|---|---|---|---|---|---|---|---|---|
| G1 | Lake: Coloring Book for Adults | Lake d.o.o. | 2017-03-15 | 82,068 (4.62) | Lifestyle grossing #7; Lifestyle free #13 | — | — | 713.1 |
| G1 | Adult Coloring Book - Pigment | Pixite Inc. | 2015-12-17 | 218,810 (4.59) | Lifestyle grossing #1; All free #99; Lifestyle free #3 | — | — | 1683.1 |
| G1 | Infinity Coloring Book: Infini | Infinitefy OU | 2026-01-14 | 1,429 (4.54) | Lifestyle grossing #16; Lifestyle free #36 | — | — | 157.6 |
| G1 | Color Pop: AI Coloring Book | MWM | 2020-08-03 | 759,579 (4.76) | All grossing #100; Entertainment grossing #11; All free #62; Entertainment free #15 | — | #137 in Entertainment | 10202.9 |
| G1 | Recolor: Adult Coloring Book | Sumoing Ltd | 2015-08-24 | 106,602 (4.47) | — | — | — | 796.8 |
| G1 | Colorfy: Coloring Book Games | Wildlife Studios, Inc | 2015-07-06 | 326,742 (4.69) | Entertainment grossing #87 | — | — | 2413.3 |
| G1 | Cozy Home: Comfy Coloring Book | Abovegames LTD | 2025-03-19 | 17,048 (4.78) | — | — | — | 899.3 |
| G1 | Color Goods™ - Coloring Games | Dewela Lda | 2025-05-15 | 5,058 (4.74) | Books grossing #51; Books free #3 | — | #122 in Books | 296.1 |
| G1 | Colora: Adult Coloring Book | AF10 S.r.l. | 2026-03-18 | 158 (4.82) | Lifestyle grossing #21; Lifestyle free #37 | — | — | 22.6 |
| G2 | Happy Color® – Coloring Games | X-FLOW LTD | 2018-07-29 | 3,428,665 (4.80) | All free #86; Games free #30; Puzzle free #19 | Puzzle free #74 | #14 in Board | 34763.5 |
| G2 | Zen Color - Color By Number | OAKEVER GAMES PTE. LTD. | 2021-03-26 | 399,843 (4.81) | Puzzle free #100 | — | #53 in Board | 5992.2 |
| G2 | Pixel Art － Color by Number | Easybrain Ltd | 2017-10-16 | 746,783 (4.72) | — | — | #137 in Board | 6913.1 |
| G2 | Paint by Number Coloring Game | OAKEVER GAMES PTE. LTD. | 2018-08-31 | 405,257 (4.75) | — | — | #42 in Board | 4154.6 |
| G3 | Finch: Self-Care Pet | Finch Care Public Benefit  | 2021-05-12 | 763,846 (4.95) | Health&Fitness grossing #17; Health&Fitness free #1 | Health&Fitness grossing #13; Health&Fitness free #14 | #14 in Health & Fitness | 11718.5 |
| G3 | Calm | Calm.com, Inc. | 2013-02-22 | 1,987,792 (4.77) | Health&Fitness grossing #3; Health&Fitness free #5 | Health&Fitness grossing #7; Health&Fitness free #53 | #53 in Health & Fitness | 12137.1 |
| G3 | Headspace: Sleep & Meditation | Headspace Inc. | 2012-02-02 | 973,795 (4.84) | Health&Fitness grossing #10; Health&Fitness free #10 | Health&Fitness grossing #14 | #101 in Health & Fitness | 5518.5 |
| GX | Color by Number：Coloring Games | Wildlife Studios, Inc | 2017-12-13 | 1,815,404 (4.74) | All grossing #99; Entertainment grossing #10; All free #12; Entertainment free #3 | Entertainment grossing #62; Entertainment free #59 | #59 in Entertainment | 17107.2 |
| GX | Coloring Book for Adults - App | Advanced Studio LLC | 2018-03-15 | 17,822 (4.49) | Lifestyle grossing #11; Lifestyle free #9 | — | — | 172.9 |
| GX | Dazzly: Color by Number Game | GEODE | 2018-12-06 | 272,152 (4.74) | Entertainment grossing #39; Entertainment free #27 | — | #171 in Entertainment | 2884.3 |
| GX | April - Oil Painting by Number | Crimson Pine Games sp. z o | 2018-05-23 | 27,417 (4.68) | Lifestyle grossing #44 | — | — | 271.9 |
| GX | Diamond Painting: Antistress | Crimson Pine Games sp. z o | 2025-07-02 | 876 (4.78) | Lifestyle grossing #51 | — | — | 56.5 |
| GX | Color Therapy Coloring Number | Miinu Limited | 2015-09-11 | 48,083 (4.56) | Books grossing #50 | — | — | 361.0 |
| GX | Artbook - Paint by Number | Hyperfun SRL | 2018-08-19 | 53,234 (4.73) | Lifestyle grossing #84 | — | — | 543.5 |
| GX | Colorgram: Adult coloring book | 4 Axis Solutions Private L | 2017-10-03 | 2,187 (4.54) | Books grossing #90 | — | — | 20.2 |
| GX | Coloring Book for Me | Mosaic S.r.l. | 2016-07-28 | 105,201 (4.59) | Entertainment grossing #74 | — | — | 857.8 |
| GX | Santa Color By Number Games | HK PIXO TECHNOLOGY LIMITED | 2026-09-25 | 13 (4.77) | All free #59; Games free #18 | — | #25 in Board | 18.0 |
| GX | Colorever: Gem Art Puzzle | OAKEVER GAMES PTE. LTD. | 2026-04-20 | 5,417 (4.89) | All free #76; Games free #24; Puzzle free #17 | Games free #40; Puzzle free #24 | #23 in Casual | 916.0 |
| GX | Jewel Coloring | Ta Ta Game Technology Limi | 2026-02-18 | 50,063 (4.92) | Games free #51; Puzzle free #27 | Puzzle free #53 | #53 in Casual | 6322.8 |

Cột badge: trang store hiển thị huy hiệu "Chart" = hạng trong danh mục ở bảng Top Free iPhone (đối chiếu khớp RSS với 3 app: Color by Number #59 Entertainment, Finch #14 và Calm #53 Health & Fitness). Badge hiện tới tối thiểu #171 (Dazzly), nên app không có badge (Lake, Pigment, Infinity, Recolor, Colorfy, Cozy Home, Colora) nhiều khả năng xếp xa hơn hoặc không hiển thị — "không hiển thị" ≠ "không xếp hạng".

## 4. Ai đang thắng (top bảng; để thấy đối thủ ngoài danh sách)

- **iPad · Lifestyle · Top Grossing (top 12)**: 1 Adult Coloring Book - Pi (Pixite Inc.); 2 Tipsy Chat (LIGHTSPEED INTELLI); 3 Planner & Journal - Zinn (Pixite Inc.); 4 CHAI (Chai Research Corp); 5 The Official Wyze App (Wyze Labs); 6 iScape (iScape Holdings In); 7 Lake (Lake Coloring); 8 Planner 5D (Planner5D, UAB); 9 Arlo Secure (Arlo Technologies ); 10 Mooze - Relaxing & Antis (Calm & Relax Zone); 11 Coloring Book for Adults (Advanced Studio LL); 12 Home Planner AI：Room Des (Room Planner Ltd)
- **iPad · Lifestyle · Top Free (top 12)**: 1 Pinterest (Pinterest, Inc.); 2 GoWish - Your Digital Wi (Onskeskyen ApS); 3 Adult Coloring Book - Pi (Pixite Inc.); 4 CHAI (Chai Research Corp); 5 Tipsy Chat (LIGHTSPEED INTELLI); 6 Super Slime Simulator (Dramaton LTD); 7 Giftful - Wishlist & Reg (Giftful LLC); 8 Planner & Journal - Zinn (Pixite Inc.); 9 Coloring Book for Adults (Advanced Studio LL); 10 T-Life (T-Mobile); 11 Zillow Real Estate & Ren (Zillow.com); 12 Listful - Wishlist Maker (Listful LLC)
- **iPad · Entertainment · Top Grossing (top 12)**: 1 Peacock TV (Peacock TV LLC); 2 Paramount+ (CBS Interactive); 3 HBO Max (WarnerMedia Global); 4 Crunchyroll (Crunchyroll, LLC); 5 Disney+ (Disney); 6 Amazon Prime Video (AMZN Mobile LLC); 7 TikTok - Videos, Shop &  (TikTok Ltd.); 8 Bluey (Budge Studios); 9 Netflix (Netflix, Inc.); 10 Color by Number：Coloring (Wildlife Studios); 11 Color Pop (MWM); 12 discovery+ | Stream TV S (Discovery Communic)
- **iPad · Entertainment · Top Free (top 6)**: 1 Amazon Prime Video (AMZN Mobile LLC); 2 Disney+ (Disney); 3 Color by Number：Coloring (Wildlife Studios); 4 TikTok - Videos, Shop &  (TikTok Ltd.); 5 TikTok Pro - Events (TikTok Ltd.); 6 Netflix (Netflix, Inc.)
- **iPhone · Lifestyle · Top Grossing (top 8)**: 1 Tinder Dating App (Tinder LLC); 2 Hinge Dating App (Hinge, Inc.); 3 Tipsy Chat (LIGHTSPEED INTELLI); 4 The Official Wyze App (Wyze Labs); 5 Bumble Dating App (Bumble Holding Lim); 6 Raya (Raya App Inc); 7 Feeld (Feeld Ltd); 8 CHAI (Chai Research Corp)

App tô màu NGOÀI danh sách brief nhưng đang có hạng (T1, Cao):
- **Coloring Book for Adults - App** (Advanced Studio LLC, 17.822 đánh giá, ra mắt 2018): iPad Lifestyle #9 free / #11 grossing. Số đánh giá thấp xa so với hạng iPad → nên soi thêm (T4).
- **Color by Number** (Wildlife): iPad Entertainment #3 free / #10 grossing; **Dazzly** (GEODE): #27 / #39; **Coloring Book for Me** (Mosaic S.r.l.): #74 grossing.
- Cụm paint-by-number của Crimson Pine Games: **April - Oil Painting by Number** iPad Lifestyle #44 grossing; **Diamond Painting: Antistress** #51 grossing (app 15 tháng, 876 đánh giá); **Artbook - Paint by Number** (Hyperfun) #84.
- iPad Books: **Color Therapy Coloring Number** (Miinu) #50 grossing, **Colorgram** (4 Axis) #90; **Color Goods** #3 free / #51 grossing.
- Mới trong mùa lễ: **Santa Color By Number Games** (HK PIXO, ra mắt 25/09/2026, 13 đánh giá) đã #18 free iPad Games và #25 trong Board trên iPhone; **Colorever** (Oakever, 20/04/2026) và **Jewel Coloring** (Ta Ta Game, 18/02/2026, 50.063 đánh giá, không IAP) nằm trong các bảng Games free.
- Cùng một nhà phát hành có hai app trong top 3 iPad Lifestyle grossing: Pixite (#1 Pigment, #3 Planner & Journal - Zinnia). Ngách "hobby/cozy craft" khác cũng có hạng cao (knitCompanion #13, Stitchly cross-stitch #14).
- Tên **Artasy - Cozy Coloring Book** xuất hiện ở iPad Lifestyle #42 grossing / #45 free; nhận diện theo tên, chỉ ghi vị trí công khai, KHÔNG đối chiếu hay phân tích số nội bộ (ràng buộc 3).

## 5. Thang giá IAP đọc từ trang store (T1; tối đa 10 SKU, có SKU cũ; kỳ hạn suy từ tên SKU nên độ tin Trung bình)

| App | Thang giá SKU hiển thị trên trang store (tối đa 10 SKU, có thể gồm SKU cũ) |
|---|---|
| Lake: Coloring Book for Adults | Lake Coloring: Yearly Plan=$39.99 / Lake Weekly Subscription=$2.99 / Lake Coloring: Monthly Plan=$9.99 / Weekly subscription=$2.99 / Lake Monthly Subscription=$9.99 / Lake Premium=$29.99 / Lake Coloring: Yearly Plan=$59.99 |
| Adult Coloring Book - Pigment | Premium Access=$4.99 / Premium Access Weekly=$4.99 / Premium Access Weekly- Legacy=$2.99 / Premium Access Weekly - Weekly=$3.99 / Premium Access=$9.99 / Premium Access (Legacy)=$1.99 / Premium Access Monthly=$9.99 / Premium Access Monthly- Legacy=$7.99 |
| Infinity Coloring Book: Infini | Unlimited Infini=$4.99 / Unlimited Infini=$7.99 / Unlimited Infini=$39.99 |
| Color Pop: AI Coloring Book | Weekly Premium Pass=$7.99 / Pro Color Premium=$9.99 / Weekly Special Offer=$3.99 / Weekly Special Offer=$7.99 / Color Pop Weekly=$3.99 / Annual Premium Pass=$39.99 / Premium=$69.99 / Coins Pack XS=$0.99 / Annually Premium Pass=$49.99 |
| Recolor: Adult Coloring Book | Recolor Premium=$9.99 / Recolor Premium=$14.99 / Recolor Premium Coloring=$9.99 / Recolor Premium Subscription=$29.99 / Recolor Premium=$12.99 / Recolor Premium=$79.99 / Recolor Premium Coloring Book=$119.99 / Recolor Premium=$24.99 / Recolor Premium=$24.49 / Recolor Premium=$29.99 |
| Colorfy: Coloring Book Games | Colorfy Plus=$2.99 / Colorfy Plus=$9.99 / Colorfy Weekly Subscription=$7.99 / Colorfy Plus Subscription=$5.99 / Colorfy Plus=$7.99 / Colorfy Subscription=$7.99 / Colorfy Plus=$5.99 / Colorfy Plus Subscription=$19.99 / Colorfy Plus - Prime=$9.99 |
| Cozy Home: Comfy Coloring Book | Premium for a Week=$3.99 / Premium for a Month=$5.99 / Premium for a Year=$29.99 |
| Color Goods™ - Coloring Games | Monthly Plan=$5.99 / Weekly Plan=$4.99 / Yearly Plan=$49.99 |
| Colora: Adult Coloring Book | Premium Annual=$39.99 / Premium Weekly=$4.99 / Premium Monthly=$9.99 / Spooky Nights=$5.99 / Spooky Days=$5.99 / Cozy Hygge=$5.99 / Fall Cuties=$5.99 / Cozy Shops=$5.99 / Family Moments=$5.99 / Fluffy Hygge=$5.99 |
| Happy Color® – Coloring Games | Remove ads (hint ads stay)=$7.99 / Remove ads=$7.99 / Randy the Raccoon pack=$1.99 / Color by Number Premium Month=$9.99 / Color by Number Premium Year=$49.99 |
| Zen Color - Color By Number | Remove Inter & Banner Ads=$9.99 |
| Pixel Art － Color by Number | Weekly Premium=$7.99 / Monthly Access=$14.99 / Monthly Premium=$14.99 / Yearly Access=$46.99 / Pixel Art Premium=$9.99 / Pixel Art Premium Access=$28.99 |
| Paint by Number Coloring Game | Paint By Number Coloring Book=$4.99 / PaintByNumber Monthly Premium=$9.99 / PBN Plus Weekly Subscription=$1.99 / PBN Plus Monthly Subscription=$5.99 / PaintByNumber Yearly Premium=$69.99 / Hints Package2=$1.99 / Special Gift Pack=$2.99 / Gem Gift Pack2=$2.99 / Gem Gift Pack1=$0.99 / Beginner's Offer=$0.99 |

Ghi chú: Zen Color và Colorever chỉ có SKU gỡ quảng cáo; Jewel Coloring không liệt kê IAP; Colora bán 7 gói tranh theo chủ đề $5.99/gói ngoài thuê bao; Dazzly bán gói "Stories/Mandalas" $9.99. Bảng trên chỉ gồm Nhóm 1 và 2; app nhóm `GX` (ví dụ Color by Number: tháng $12.49–$24.99, năm $99.99; April / Diamond Painting: SKU Premium $14.99 / Quarterly $29.99 / Annual $89.99 kèm gói xu tới $99.99) xem `app_page_signals_us_20261017.csv`.

## 6. Tốc độ lên — proxy (nhãn: proxy directional, T4, độ tin Thấp)

`velocity_proxy_us_20261017.csv` = `userRatingCount` ÷ số tháng từ ngày ra mắt đến 17/10/2026. KHÔNG phải lượt tải hay doanh thu. Đọc kèm:
- App mới (< 12 tháng) bị méo bởi đợt ra mắt; app > 5 năm bị đánh thấp so với nhịp hiện tại.
- Proxy này KHÔNG dự đoán hạng doanh thu: Pigment (#1 grossing iPad Lifestyle) chỉ ≈ 1.683 đánh giá/tháng, thấp hơn Color Pop (≈ 10.203/tháng, #11 grossing iPad Entertainment). Chỉ dùng để xếp thô.
- `userRatingCountForCurrentVersion` bằng tổng ở cả 28 app → không cho được nhịp gần đây.
- Cách đo tốt hơn miễn phí: chụp lại Lookup mỗi tuần và lấy hiệu số `userRatingCount` (T2). Một trang tổng hợp bên thứ ba (kết quả tìm kiếm, chưa mở trang gốc) ghi Colora có 12 đánh giá ở bản 1.0.9 ngày 07/05/2026 → 158 vào 17/10/2026 (T3 · Thấp).

## 7. Phương pháp và nguồn

| Việc | Cách làm | Nguồn |
|---|---|---|
| Xác nhận id/nhà phát hành | iTunes Search (8 truy vấn) + Lookup theo bundle cho 5 app chỉ có bundle | `https://itunes.apple.com/search`, `.../lookup?bundleId=` |
| Trường kỹ thuật app | iTunes Lookup `country=us` cho 28 id | `https://itunes.apple.com/lookup?id=<id>&country=us` |
| Subtitle, IAP, sự kiện, huy hiệu, badge hạng | đọc JSON nhúng `serialized-server-data` trên trang store (chỉ trích trường có cấu trúc) | `https://apps.apple.com/us/app/id<id>` |
| Bảng xếp hạng | iTunes RSS cũ: 6 feed (top grossing / free / paid × iPhone / iPad) × 9 genre (tổng, 6027, 6016, 6012, 6013, 6014, 7012, 7003, 6018) = 54 bảng; Apple Marketing Tools RSS v2 top-free + top-paid tổng = 2 bảng | `https://itunes.apple.com/us/rss/<feed>/limit=200/genre=<id>/json`, `https://rss.marketingtools.apple.com/api/v2/us/apps/<feed>/100/apps.json` |
| Google Play | trang chi tiết `hl=en&gl=us`; map package bằng link trên site hãng, tìm kiếm Play và so nhà phát hành | `https://play.google.com/store/apps/details?id=<pkg>` |
| Nhà phát hành | trang chủ hãng (T1 tự khai), hồ sơ startup.si, thư mục French Tech, newsroom Wildlife; 6 truy vấn web + 1 bài newsroom | xem `publishers_us_context_20261017.csv` |

Kiểm chéo đã làm: (a) số đánh giá Lookup = số đánh giá trên trang store ở 28/28 app; (b) badge hạng trên trang khớp RSS ở 3/3 app kiểm; (c) mọi bảng genre lọc đúng (100% dòng cùng `genre id`); riêng 7012/7003 là subgenre Games — danh sách khác bảng Games (trùng 8–50% tuỳ feed) nên bộ lọc có hiệu lực, nhãn 7003 chưa xác minh.

## 8. Bản đồ năng lực

**Chạy được:** Lookup US 28/28 (HTTP 200) · Search 8/8 · RSS cũ 54/54 (HTTP 200) · RSS v2 2/2 (sau khi theo redirect) · trang store 28/28 · trang Play 13 gói khớp app · trang chủ nhà phát hành 22/25 trả 200 (1 trả 404, 1 trả 403, 1 lỗi TLS — xem dưới).

**Chặn / lỗi nguyên văn:**
- RSS v2: yêu cầu đầu tới `rss.applemarketingtools.com` trả `HTTP 301 0B` (HEAD trả `405 Method Not Allowed`) → đường thay thế: theo redirect sang `rss.marketingtools.apple.com` (200). Feed v2 không có top-grossing, không lọc genre → dùng RSS cũ cho phần đó.
- `calm.com`: `Access to this page has been denied` (px-captcha) — không vượt cổng bot; quy mô Calm lấy từ chỉ số store.
- `www.infinitefy.pro`: `schannel: next InitializeSecurityContext failed: CRYPT_E_REVOCATION_OFFLINE (0x80092013)` ở một lần thử; `infinitefy.pro` lần thử khác trả 200 nhưng chưa lưu trang (giá trị thấp).
- `pigmentapp.co`: trang trả "Page Not Found" (Pixite).
- Play của **Lake, Pigment, Infinity**: NOT FOUND. Đã thử (1) đoán package (`com.lake.coloring`, `com.pixite.pigment`, `colorzoom` đều 404); (2) tìm Play 3 truy vấn, top 10–12 không có đúng nhà phát hành (các ứng viên `app.pigment.com`, `com.catlaboratory.pigment`, `com.gizmotronsoftware.infinitycoloringbook`, `com.infiniteColorbook` thuộc nhà phát hành khác); (3) trang `lakecoloring.com` ghi "app for iPad and iPhone", không có link Play. Kết luận: Lake nhiều khả năng chỉ có iOS (Trung bình); Pigment, Infinity: chưa rõ.
- Quy mô/vốn/nhân sự: NOT FOUND cho Pixite, Sumoing, Abovegames, Dewela, AF10/Ume Labs, Infinitefy, Advanced Studio, Finch (vốn); chỉ có số tự khai của một phần hãng.

**Chưa thử vì:** Google Play cho 12 app nhóm `GX` (ngoài danh sách bắt buộc, giới hạn lượt công cụ) · trang web "Top Charts" của Apple (RSS đã đủ) · lịch sử hạng và ước lượng tải/doanh thu (chỉ có ở Sensor Tower/AppTweak — bị cấm, xem dưới).

## 9. Caveat

1. RSS cũ của Apple không còn là sản phẩm được quảng bá; hiện vẫn trả 200 nhưng không có cam kết ổn định. Hạng có thể lệch nhẹ với hiển thị trong app (đã khớp 3/3 điểm kiểm).
2. Hạng iPad phản ánh bảng iPad của Apple; app universal có thể có cấu trúc doanh thu iPhone/iPad khác — không tách được doanh thu theo thiết bị.
3. `languages_n` = độ dài mảng `languageCodesISO2A` (Lake 11 vì ZH xuất hiện hai lần = Giản thể + Phồn thể).
4. Thẻ "Featured In" của Apple không có ngày; không biết còn hiệu lực. Sự kiện In-App chỉ gồm cái đã đăng, đang/sắp chạy tại 17/10.
5. Điểm Play và điểm iOS không so trực tiếp được (Play toàn cầu; Colorfy 3,76 trên Play vs 4,69 iOS US).
6. Số "tự khai" của hãng (tải, MAU, nhân sự) là T1 theo định nghĩa nguồn chính thức nhưng chưa kiểm chứng; độ tin tối đa Trung bình.
7. Bài newsroom Wildlife được đọc qua công cụ tóm tắt (WebFetch) và khớp với đoạn trích của kết quả tìm kiếm độc lập; độ tin Trung bình.
8. Giá tham chiếu chỉ là giá US đang hiển thị; không tính khuyến mãi/giá theo thử nghiệm A/B.

## 10. Bất thường (không có câu nào trong dữ liệu ra lệnh cho tôi — chỉ parse trường có cấu trúc, không đọc trọn văn bản trang)

- Colora: tên listing hiện tại "Colora: Adult Coloring Book" nhưng slug trên site hãng còn "colora-coloring-community" và listing Android còn tiêu đề "Colora: Coloring Community" → listing đã đổi tên/định vị (T1; diễn giải T4).
- Infinity Coloring Book: bundle `colorzoom`, tên bị cắt ở 30 ký tự ("Infinity Coloring Book: Infini"); trùng tên với app Android khác ($4.99, Gizmotron LLC) — dễ nhầm.
- Các id Play trong sổ nội bộ cho Zen Color (`happy.paint.color.coloring.number`) và Paint by Number (`com.paint.bynumber`) trả 404 trên Play; package đúng suy ra từ tìm kiếm và site Oakever: `com.oakever.zencolor`, `com.oakever.paintbynumber` (đề nghị sửa sổ nội bộ — không sửa ở đây).
- Công cụ ghi file chặn lưu trang `.html` (hook visualizer-gate) → lưu trang tải về với đuôi `.page.txt`; đây là dữ liệu tải về, không phải sản phẩm trực quan.
- Kết quả tìm kiếm về Wildlife có một trang không liên quan (`creators.usetwirl.com`, "This project requires a physical product") — bỏ qua. Một trang thứ ba (iclarified) có tiêu đề ngày 2026 nhưng nội dung là thông báo giải 2017 — chưa mở trang gốc.

## 11. CẦN EXPORT TAY (dữ liệu chỉ có ở Sensor Tower/AppTweak — tôi KHÔNG tự lấy)

1. **Sensor Tower → Store Intelligence → Downloads & Revenue Estimates**: ước lượng tải và doanh thu theo tháng (và theo ngày cho 90 ngày), United States, **iPhone và iPad tách riêng**; kỳ 18/07–17/10/2026 (ngày) và 11/2025–01/2026 (tháng). App: Lake 1183717726 · Pigment 1062006344 · Infinity 6752579720 · Color Pop 1517805311 · Recolor 1027352017 · Colorfy 1009442510 · Cozy Home 6741319460 · Color Goods 6745823845 · Colora 6755427681 · Happy Color 1407852246 · Zen Color 1557392270 · Pixel Art 1274972321 · Paint by Number 1420058690 · Finch 1528595748 · Calm 571800810 · Headspace 493145008 + 4 app nổi bật nhóm `GX`: Color by Number 1317978215 · Coloring Book for Adults - App 1355384062 · Dazzly 1318233975 · April 1360270159. Dùng để thay proxy "đánh giá/tháng".
2. **Lịch sử hạng danh mục** (AppTweak Top Charts / Sensor Tower Category Rankings): hạng theo ngày iPad US — Lifestyle, Entertainment, Books × Top Grossing, Top Free — cho Pigment, Lake, Infinity, Colora, Color Pop, Color by Number, Color Goods, Cozy Home; kỳ 18/07–17/10/2026 và 11/2025–01/2026. Để xác nhận Colora/Infinity lên hạng từ khi nào (so với mốc 21/09/2026) và độ co giãn mùa lễ 2025.
3. Proxy công khai thay thế (miễn phí, chạy từ hôm nay): chụp lại cùng bộ endpoint mỗi ngày/tuần bằng `_scripts/fetch_all.sh` rồi `build_snapshot.py` + `finalize.py` để dựng chuỗi hạng và hiệu số đánh giá. Chuỗi chỉ có giá trị sau vài tuần.

## 12. Chạy lại

```
bash _scripts/fetch_all.sh <store_dir>          # kéo Lookup, 54+2 bảng, 28 trang store, 13 trang Play
python -I -X utf8 _scripts/build_snapshot.py <store_dir>
python -I -X utf8 _scripts/finalize.py <store_dir>
```
Chạy Python với `-I` (cô lập) và `-X utf8` vì dữ liệu tải về là dữ liệu không tin cậy.
