# Nhánh 2 — Quảng cáo trả phí của đối thủ ở Mỹ (category app tô màu)

Ngày đọc: 17/10/2026 · Phạm vi: US, quảng cáo ĐANG CHẠY · Chỉ nguồn công khai (Meta Ad Library, TikTok Creative Center Top Ads, Google Ads Transparency Center). Không dùng Sensor Tower/AppTweak, không đọc dữ liệu Artasy.
Yêu cầu bởi: Nhánh 2 của nghiên cứu GTM Mỹ (hợp đồng chung `_BRIEF_COMMON.md`).

## 0. Chốt (TL;DR — đọc 30 giây)

1. **Meta Mỹ bị Nhóm 2 thống trị về khối lượng** [T1, độ tin Cao]. Oakever (Zen Color + Paint by Number) có ~1.600 kết quả đang chạy trên 4 page Zen Color và ~3.700 kết quả trên page Paint By Number, gần như 100% video, copy gần như không đổi (Zen Color: 1 bản copy duy nhất; Paint By Number: 340/350 quảng cáo không có chữ chính) → họ thử bằng VIDEO với nhịp "công xưởng". Happy Color chỉ ~23 quảng cáo (toàn bộ dẫn Google Play) → trong Nhóm 2 cũng rất lệch.
2. **Nhóm 1 gần như không chạy Meta Mỹ, ngoại trừ Color Pop** [T1, Cao]. Color Pop ~280 kết quả (tuổi trung vị 4 ngày, lâu nhất 29 ngày = thay creative theo tuần). Pigment chỉ 4 quảng cáo, trong đó 2 bản đã sống 192 và 260 ngày, 2 bản mới (14/10); Colora 3 quảng cáo mới (bắt đầu 07–08/10/2026). Lake và Recolor: không thấy quảng cáo [T1, độ tin Trung bình vì thư viện bị giới hạn tốc độ sau đó — xem bản đồ năng lực]. Colorfy, Infinity Coloring Book, Color Goods, Cozy Home (Abovegames), Pixel Art (Easybrain): KHÔNG tìm thấy trên Meta Mỹ.
3. **Công thức creative thấy ở cả 3 app Nhóm 1 còn chạy (Color Pop, Pigment, Colora) = video kiểu creator quay iPad + Apple Pencil** [T1 bản ghi + T4 mô tả khung hình, Trung bình-Cao]: Color Pop (over-the-shoulder, "app: ColorPop", thử thách 'same page. 5 minutes'), Pigment (desk-setup thẩm mỹ, chữ POV, 20–51s), Colora (giọng đọc + chữ nhấn từng từ 'Ever been scared to ruin a page you love?', 47–49s). Nhóm 2 = cận cảnh tay + Apple Pencil tô số/fill 'satisfying' và cuộn thư viện tranh; analog Finch = skit hài creator 7–38s với chữ đè mở đầu; Calm = DCO + ưu đãi + chữ trắng nền đen.
4. **Đích đến**: App Store/Google Play trực tiếp là chuẩn của Nhóm 1–2 (Oakever thêm AppsFlyer OneLink) [T1, Cao]. Phễu web chỉ thấy ở analog (Calm: quiz.calm.com 293/350; Finch: finchcare.com 166/386; Headspace: link Branch) và ở Color Pop (12/283 quảng cáo dẫn colorpop.ai tặng trang tô miễn phí qua email = lead magnet).
5. **Giá/ưu đãi gần như vắng** [T1, Cao]: chỉ Calm có ưu đãi rõ ('40% OFF a year', mã coupon theo kênh trong URL). Nhóm 1–2 dùng 'free/Install now/Play game', không thấy giá hay giảm giá trong chữ quảng cáo.
6. **TikTok Top Ads Mỹ (180 ngày) không có app tô màu nào trong danh sách** [T2, Trung bình — chỉ là danh sách đỉnh, không đại diện]; chỉ thấy Finch (1 PSA 9,6s, 14.707 like) và Coloring Match (game ghép màu, 318.383 like).
7. **Google (cấp nhà phát hành, không tách app)** [T2, Thấp-Trung bình]: X-FLOW (Happy Color) ~200–300, Easybrain ~200–300, MWM ~300–400, Wildlife Studios ~100–200, Calm ~700–800, Headspace ~300–400. Pixite (Pigment) chỉ 5 quảng cáo và là Zinnia/PartForge, không phải Pigment. Không tìm thấy nhà quảng cáo khớp cho Oakever, Lake, Recolor, Colora, Infinity, Cozy Home, Color Goods.

## 1. Phương pháp và nguồn

- **Meta Ad Library (US, active, mọi định dạng)**: (a) truy vấn từ khoá (thương hiệu + 12 cụm danh mục) bằng trình duyệt tự động; đọc JSON nhúng trong trang và phản hồi GraphQL khi cuộn (có `ad_archive_id`, ngày bắt đầu, định dạng, link đích, CTA, số biến thể `collation_count`); (b) với mỗi Page liên quan, mở view theo Library page_id để lấy "~N results" và cuộn tới 300–430 nhóm quảng cáo; (c) tải mp4 (6 cũ nhất + 3 mới nhất mỗi page, dùng hàm tải/đo độ dài của công cụ repo) và tự trích khung hình 0,2s/1,2s/2,4s/3,4s để xem hook. Page_id Library của app không xuất hiện trong kết quả từ khoá được suy từ HTML trang Facebook (id xuất hiện đúng 6 lần; đúng 4/4 ở Color Pop, Pigment, Finch, Headspace).
- **TikTok Creative Center Top Ads (US)**: 25 lượt (từ khoá × kỳ 30/180 ngày), 1.146 quảng cáo duy nhất; công cụ repo `competitor_ads_library_pull.py` (có `manifest.csv`) tải 12 mp4. Giao diện hiển thị 'Top X%' cho CTR nên trường `ctr` được đọc là hạng phần trăm (suy luận, T4).
- **Google Ads Transparency Center (vùng US)**: tìm nhà quảng cáo qua RPC công khai SearchSuggestions (khoảng số quảng cáo) và đọc 40 creative đầu mỗi nhà qua SearchCreatives (định dạng: 1=chữ, 2=ảnh, 3=video; ngày hiển thị đầu/cuối).
- Tuổi thọ quảng cáo = 17/10/2026 trừ ngày bắt đầu chạy ghi trong Library (proxy 'creative thắng', không phải hiệu quả đo được).
- Mọi mô tả khung hình là do tôi xem trực tiếp ảnh trích từ video đã tải (T4, độ tin Trung bình).
- File video: 183 mp4 Meta + 12 mp4 TikTok trong `products/AA/Raw Data/UA/Competitor Ads/gtm-us-20261017/` (thư mục `colora-20261007` không bị chạm).

## 2. Bảng chứng cứ theo app (Meta US, mẫu đã tải)

'Header' là "~N results" của Library (đơn vị nhóm creative, ước lượng). Tuổi = trung vị/lâu nhất (ngày) trên MẪU đã tải, không phải toàn bộ.

| App | Nhóm | Mẫu | Header (page) | %video | Tuổi | Dài video (mẫu tải) | Biến thể copy | Đích | CTA |
|---|---|---|---|---|---|---|---|---|---|
| Lake | G1 | 0 | 0 (US) / 0 (toàn cầu) lúc kiểm tra — Library page_id 1091542294291659 (suy theo quy luật 6 lần); chưa bao quanh bằng đối chứng sau (xem caveat) |  | / |  (0) | 0 |  |  |
| Pigment | G1 | 4 | Pigment Adult Coloring Book: ~4 | 100% | 97.5/260 | 32.6 (4) | 4 | store_ios:4 | Install now:2;Download:2 |
| Infinity Coloring Book | G1 | 0 | NOT FOUND — 0 kết quả theo từ khoá; không có Page ID |  | / |  (0) | 0 |  |  |
| Color Pop | G1 | 283 | Color Pop: ~280 | 88% | 4/29 | 44.4 (9) | 8 | store_ios:229;store_android:42;web:colorpop.ai:12 | Install now:256;See details:27 |
| Recolor | G1 | 0 | 0 (US) / 0 (toàn cầu) lúc kiểm tra — Library page_id 221736171538325 (suy theo quy luật 6 lần); chưa bao quanh bằng đối chứng sau (xem caveat) |  | / |  (0) | 0 |  |  |
| Colorfy | G1 | 0 | NOT FOUND — không có page; từ khoá chỉ ra 'Colorify' (app khác) |  | / |  (0) | 0 |  |  |
| Cozy Home | G1 | 0 | NOT FOUND (page 'Cozy Home Color' là app khác) |  | / |  (0) | 0 |  |  |
| Color Goods | G1 | 0 | NOT FOUND — không có page; từ khoá ra nhiễu |  | / |  (0) | 0 |  |  |
| Colora | G1 | 3 | Colora: ~3 | 100% | 9/10 | 46.7 (3) | 1 | store_ios:3 | Install now:3 |
| Happy Color | G2 | 23 | Happy Color - Color by Number: ~23 | 100% | 38/93 | 30.1 (9) | 10 | store_android:23 | Install now:23 |
| Zen Color | G2 | 897 | Free Color Game: ~1,000; Coloring Game: ~12; Zen Color - color by number: ~63; Zen Color - Coloring Book for Adults: ~530 | 100% | 24/102 | 41.4 (35) | 1 | store_ios:584;attribution_link:app.appsflyer.com:199;store_android:114 | Play game:537;Install now:360 |
| Pixel Art (Easybrain) | G2 | 0 | NOT FOUND — page công ty Easybrain 0/0; không thấy page app |  | / |  (0) | 0 |  |  |
| Paint by Number (Oakever) | G2 | 396 | Paint By Number: ~3,700 | 96% | 31.0/74 | 41.6 (9) | 2 | store_ios:223;store_android:142;attribution_link:app.appsflyer.com:31 | Install now:365;Play game:31 |
| Finch | G3 | 386 | Finch: ~390 | 63% | 12.0/135 | 24.7 (9) | 6 | web:finchcare.com:166;store_ios:123;store_android:97 | Install now:220;Learn more:130 |
| Calm | G3 | 350 | Calm: ~570 | 63% | 6.5/80 | 52.5 (9) | 35 | web:quiz.calm.com:293;store_android:50;web:calm.com:3 | Learn more:250;Install now:50 |
| Headspace | G3 | 11 | Headspace: ~11 | 55% | 24/73 | 16.1 (6) | 9 | attribution_link:headspace-web.app.link:11 | Sign up:11 |
| (khác) Colorever: Gem Art Puzzle | khác (cùng category) | 160 |  | 100% | 4.0/5 |  (0) | 1 | store_ios:101;attribution_link:app.appsflyer.com:59 | Play game:160 |
| (khác) Colorever - Cozy Gems Sorting [com.oakever.gemcoloring] | khác (cùng category) | 147 |  | 100% | 5/14 | 40.6 (9) | 3 | store_android:147 | Play game:147 |
| (khác) Gems Flow: Pixel Color Art [com.gems.flow.pixel.color.art.free.games] | khác (cùng category) | 113 |  | 100% | 5/9 | 45.1 (9) | 0 | store_android:113 | Play game:65;Download:40 |
| (khác) Christmas Yarn: Pixel Art [com.christmas.yarn.pixel.art.free.games] | khác (cùng category) | 84 |  | 100% | 1.0/25 | 30.2 (9) | 0 | store_android:84 | Download:50;Play game:28 |
| (khác) Yarnscapes: Color by Number [com.yarn.scapes.color.by.number.free.games] | khác (cùng category) | 54 |  | 100% | 5.0/39 | 30.2 (9) | 0 | store_android:54 | Download:29;Play game:25 |
| (khác) Coloring Book -Color by Number | khác (cùng category) | 28 |  | 57% | 107.0/143 | 58.6 (6) | 2 | store_ios:28 | Install now:28 |
| (khác) Coloring Book - Color by Number [com.iceors.colorbook.release] | khác (cùng category) | 25 |  | 72% | 3/27 | 30.1 (3) | 2 | store_android:25 | Install now:25 |
| (khác) Cozy Home Color [com.colorgame.houseads] | khác (cùng category) | 15 |  | 100% | 5/5 | 30.2 (8) | 3 | store_android:15 | Install now:15 |

## 3. Thống kê tag góc theo app (suy luận T4 từ chữ quảng cáo; video không chữ không có tag)

| App | Số quảng cáo | Tag nổi bật (% quảng cáo của app) |
|---|---|---|
| Pigment | 4 | ipad_pencil 75%; ugc_creator 50%; calm_relax 25%; offer_discount 25%; game_puzzle 25% |
| Color Pop | 283 | ai 79%; self_care_wellness 79%; ugc_creator 74%; game_puzzle 74%; calm_relax 20% |
| Colora | 3 | calm_relax 100%; artist_quality 100%; ipad_pencil 100% |
| Happy Color | 23 | calm_relax 48%; game_puzzle 22%; free_to_try 13% |
| Zen Color | 897 | calm_relax 100% |
| Paint by Number (Oakever) | 396 | game_puzzle 3% |
| Finch | 386 | self_care_wellness 99%; game_puzzle 98%; ugc_creator 96% |
| Calm | 350 | calm_relax 68%; self_care_wellness 67%; social_proof 19%; satisfying_reveal 7%; game_puzzle 2% |
| Headspace | 11 | free_to_try 73%; calm_relax 36%; self_care_wellness 27% |

Nhận xét: Color Pop mạnh ở `ai`, `self_care_wellness`, `ugc_creator` (giọng 'Okay but…', thử thách/streak, cộng đồng); Zen Color 100% `calm_relax` ('Find Your Inner Peace') dù là app tô theo số; Happy Color pha `calm_relax` với IP bản quyền; Finch gần như toàn `ugc_creator` + `self_care_wellness`; Calm pha `calm_relax`, `social_proof` và ưu đãi. Không app nào dùng `nostalgia_childhood` hay `gift_mom` đáng kể trong chữ quảng cáo Meta Mỹ ở mẫu này; `asmr_timelapse`/`satisfying_reveal` nổi ở các game tô/xếp mới (Colorever, ~25%).

## 4. Công thức creative theo app (hook 3 giây đầu, độ dài, format)

- **Color Pop (MWM)** [T1+T4]: 250 video/33 ảnh; video 14–59s (trung vị mẫu 44s). Hook: góc quay vai/bàn của người đang tô trên iPad, chữ đè 'app: ColorPop', hoặc thử thách hai iPad ('same page. 5 minutes. loser does the dishes'). Copy giọng đời thường 'Okay but have you tried Color Pop AI yet?' (~74% quảng cáo). Đòn bẩy: AI đổi ảnh thành trang tô, self-care, thử thách hằng ngày/streak, cộng đồng; ~20 quảng cáo Halloween (mùa vụ đang chạy). Lead magnet web colorpop.ai (12 quảng cáo). Không giá/ưu đãi.
- **Pigment (Pixite)** [T1+T4]: 4 quảng cáo; 3 video + 1 DCO; 20–51s. Hook: 'POV: it's time to unwind and get cozy on your iPad' (setup bàn thẩm mỹ, vỏ iPad/bút), 'POV: The Spring rain blues were CURED…'; hai bài creator mới (14/10) 'color with me on my iPad' và 'turning aesthetic pics into coloring pages' (thẻ đầu hiển thị dạng hợp tác với creator). 2 bản đã sống 192 và 260 ngày = proxy 'winner'. Đích App Store.
- **Colora** [T1+T4]: 3 quảng cáo, 47–49s. Hook 0–3s: giọng đọc + chữ nhấn từng từ 'Ever been scared to ruin a page you love?' trên trang giấy + bút; chuyển sang iPad 'No books, no markers'. Họa sĩ thật, bút Apple Pencil, 'alcohol markers'. Mới bắt đầu 07–08/10 → giai đoạn thử.
- **Zen Color / Paint by Number (Oakever)** [T1+T4]: video 22–82s (trung vị mẫu ~41s). Hook: cận cảnh tay móng đỏ + Apple Pencil tô số trên iPad (clip này dùng lại cho cả hai app, chỉ đổi logo), cuộn thư viện tranh thời trang, chữ 'The best Coloring Game of 2026' trên tranh Giáng sinh (từ 04/08), cảnh game show trông như AI-gen 82s, chữ tiếng Bồ Đào Nha 'Projetado para adultos'. Copy cố định 'Zen Color - Your Coloring Book 2026 / Find Your Inner Peace…'. CTA 'Play game'/'Install now'. Nhịp thay creative nhanh (trung vị 9 ngày ở page Zen Color - Coloring Book for Adults).
- **Happy Color** [T1+T4]: 22 video + 1 DCO (15–60s; trung vị 30s). Hook: màn hình thư viện tranh cuộn (mandala/chân dung chi tiết) + 'Take a moment to relax' (có bản tiếng Tây Ban Nha); bản IP bản quyền Star Wars/Marvel/Disney dạng DCO 60s. Không UGC/creator. Toàn bộ dẫn Google Play (Meta dùng để kéo Android).
- **Finch (analog)** [T1+T4]: 245 video + 133 ảnh; video 7–38s (trung vị mẫu 25s). Hook 0–2s: chữ đè nêu tình huống ('Them: it's impossible to clean your bathroom in 30 minutes / Me … self care bird'; 'Habits that have made me unrecognizable'); app chỉ lộ ngắn; hài tự giễu 'OF COURSE I needed to take care of a pet…'. Đích: web finchcare.com 166, App Store 123, Google Play 97.
- **Calm (analog)** [T1+T4]: 231 DCO + 74 video + 45 ảnh; trung vị 6,5 ngày (xoay rất nhanh), 35 biến thể copy. Hook: chữ trắng nền đen cảm xúc ('Post-breakup loneliness…', 'EMDR-inspired audio'), pattern interrupt 'Stop what you're doing… mindlessly scrolling?', cảnh mưa rừng + chữ tiếng Bồ Đào Nha, thẻ ưu đãi '40% OFF a year of Calm' (8s). Đích: quiz.calm.com (phễu web) 293/350; mã coupon theo kênh trong URL.
- **Headspace (analog)** [T1]: chỉ ~11 quảng cáo Meta (DCO, CTA 'Sign up', link Branch); sức nặng nằm ở Google (~300–400, chủ yếu quảng cáo chữ).

**Khác biệt giữa các nhóm**: Nhóm 1 = ít quảng cáo, mỗi bản sống lâu hoặc mới thử, nội dung do creator quay trên iPad, định vị thư giãn/AI/họa sĩ; Nhóm 2 = hàng nghìn video gần trùng nhau, không chữ, cận cảnh 'satisfying' và cuộn thư viện, tái chế asset giữa app, định vị 'adult coloring' bằng chữ; analog Calm = DCO + ưu đãi + phễu web quiz, analog Finch = skit creator + cả store lẫn web.

## 5. TikTok Top Ads (US) và Google Transparency — tóm tắt

- TikTok: trong 1.146 quảng cáo duy nhất chỉ có 6 quảng cáo mục tiêu app-install và chỉ 2 thuộc category (Coloring Match, 22,4s và 30s: màu trộn/ghép, chữ 'Harder than you think', 318.383 và 65.476 like, CTR thuộc nhóm top 11% và 16%). Quảng cáo khác khớp từ khoá là sách tô vật lý (berrybookspress 33,6s), bộ tô sơn theo số (paintbynumbersart 30s), creator giới thiệu sách tô mini (32s). Finch: 'Your new self care best friend', PSA chữ đè 'there's an app that turns cleaning into a game', 9,6s, 14.707 like. Không thấy Lake, Pigment, Recolor, Colorfy, Color Pop, Happy Color, Zen Color, Cozy Home, Color Goods, Colora, Calm, Headspace. Danh sách đỉnh không đại diện cho toàn bộ quảng cáo TikTok.
- Google: xem `google_transparency.csv` (12 nhà quảng cáo). Mẫu trang đầu quan sát được: X-FLOW chạy video 'Happy Color: Color by Number' (Google Play), Easybrain chạy video 'Pixel Art' cùng Sudoku/Jigsaw/Brick Blast, Wildlife Studios chạy 'Color by Number: Coloring Games' (app khác Colorfy), MWM có creative 'COLOR NOW!' dạng tô hình, Finch Care PBC ~45 quảng cáo nhưng hiển thị cuối trong mẫu là 21/08/2026.

## 6. Bản đồ năng lực (chạy được / chặn vì / chưa thử vì)

| Việc | Trạng thái |
|---|---|
| Meta Library tìm theo từ khoá (DOM + JSON nhúng + GraphQL) | Chạy được. Giới hạn: tìm theo chữ quảng cáo, KHÔNG theo URL/store id (thử '1517805311' và 'id1183717726' → 0 kết quả); từ khoá ngắn ra nhiễu (Color Pop 13.000 kết quả, Calm 50.000). |
| Meta Library view theo Page ID | Chạy được cho ~33 page. SAU ~60 lượt tải liên tiếp thư viện bắt đầu trả 'No ads match your search criteria' cho mọi page, kể cả page đang chạy (đối chứng Pigment ~4 → 0 ở hai lần thử cách nhau vài chục phút). Lỗi nguyên văn: 'No ads match your search criteria'. Mất: 8 page mid-tail (Jewelscapes, Sort Art, Colorai, Artistly.ai, Drawsy, Coloring Your Own, Color Oasis, Reveal Coloring), việc đọc lại Pigment (trường branded_content) và việc đọc lại Lake/Recolor có đối chứng bao quanh. |
| Gợi ý nhà quảng cáo (typeahead) của Meta | Không chạy trong trình duyệt headless (ô tìm là div, không bật dropdown): 'Locator.click: Timeout 8000ms exceeded'. Thay bằng suy page_id từ HTML trang Facebook. |
| Công cụ repo `competitor_ads_library_pull.py` | TikTok: chạy được (12 mp4 + manifest.csv). Meta theo từ khoá: chỉ lọc video, chỉ ~1 màn hình, bỏ lỡ page không chứa từ khoá → dùng riêng hàm tải/đo độ dài của công cụ trong script tự viết (thư mục `_work`). |
| iTunes Search API | Chạy được; HTTP 429 sau ~16 lượt liên tiếp → gộp nhiều id một lượt `lookup`. Finch/Calm/Headspace chưa xác nhận lại id bằng API (bị 429), đã đối chiếu bằng liên kết store trong quảng cáo. |
| TikTok Top Ads lọc Objective/Industry | Chưa thử thành công (dropdown không mở được trong probe) → lọc bằng từ khoá. |
| Google Transparency | Chạy được không cần đăng nhập. Giới hạn: 40 creative đầu mỗi nhà quảng cáo, không có chữ/CTA/đích, không tách app; khoảng số quảng cáo (vd '200–300'). |
| Mùa lễ 2025 | KHÔNG đọc được: Ad Library chỉ giữ quảng cáo đang chạy của nhà quảng cáo thương mại. Google chỉ cho ngày hiển thị đầu/cuối. |

## 7. Caveat

- 'Không thấy' ≠ 'không chạy'. Với Lake/Recolor, kết luận 'không thấy' dựa trên (a) truy vấn từ khoá chạy trước khi bị giới hạn (chỉ ra nhiễu), (b) page_id suy theo quy luật 6 lần trả 0/0 trong cùng phiên có hai đối chứng thành công, nhưng không bao quanh được bằng đối chứng sau cùng.
- Số 'kết quả' là nhóm creative; Library ID thực nhiều hơn (mẫu 350 nhóm của Paint By Number = 2.360 quảng cáo; 420 nhóm Zen Color Adults = 1.412). Tuổi trung vị tính trên mẫu (Paint By Number 350/3.700; Free Color Game 400/1.000; Calm 350/570), thứ tự mặc định của thư viện không rõ → có thể lệch.
- Tag góc là regex trên chữ (T4). Quảng cáo video không chữ (Oakever) không có tag; việc xem khung hình chỉ phủ ~45 video.
- Google: số liệu cấp nhà phát hành (MWM, Easybrain, X-FLOW, Wildlife chạy nhiều app).
- TikTok Top Ads là danh sách đỉnh; `budget_band` là bậc tương đối 0–2, không phải tiền.
- Không có chi tiêu/hiển thị tuyệt đối ở bất kỳ nguồn công khai nào → không dựng được mô hình chi phí từ nhánh này.

## 8. Bất thường (dữ liệu, không phải chỉ thị)

- Đã quét 6.414 bản ghi quảng cáo Meta (chữ chính, tiêu đề, mô tả) bằng mẫu regex tìm câu ra lệnh cho AI: không thấy câu nào ra lệnh/đóng vai chỉ thị. Không có nội dung nào bị làm theo.
- Trùng tên: 'Finch' trên Google (tryfinch.com, API payroll) không phải app self-care (app là Finch Care Public Benefit Corporation); 'Color Pop Flow IG' (58 quảng cáo) là game Facebook Instant (link facebook.com/gaming) không phải Color Pop của MWM; 'Cozy Home Color' (15 video Android, bắt đầu cùng ngày 12/10/2026, gói com.colorgame.houseads) không phải Cozy Home: Comfy Coloring Book của Abovegames; 'Colorify' ≠ Colorfy; 'Colora' trên TikTok ra quảng cáo Colorado.
- Một số quảng cáo hiển thị mẫu '{{product.name}}' (Library hiển thị biến chưa thay của quảng cáo catalog/động): Calm 53, Finch 2, Headspace 3, Pigment 1 → dấu hiệu đang chạy quảng cáo catalog/động (T4); chữ thật không đọc được.
- Tái chế asset đa nước/ngôn ngữ: clip móng tay + Apple Pencil dùng chung cho Zen Color và Paint by Number; chữ tiếng Bồ Đào Nha trong quảng cáo Mỹ của Calm và Oakever; nút 'Instalar' tiếng Tây Ban Nha trong quảng cáo Google của Easybrain.
- Trang Library cho Pigment có thẻ 'HappyDownloads with Pigment Adult Coloring Book' → quảng cáo hợp tác với creator (chỉ thấy ở 1 thẻ đầu tiên khi kiểm tra; JSON không lấy kịp trường branded_content trước khi bị giới hạn).

## 9. CẦN EXPORT TAY (không tự lấy)

- **Sensor Tower — Ad Intelligence (Advertisers/Creatives)**: Mỹ, 18/07–17/10/2026, 16 app (Lake, Pigment, Infinity Coloring Book, Color Pop, Recolor, Colorfy, Cozy Home, Color Goods, Colora, Happy Color, Zen Color, Pixel Art, Paint by Number, Finch, Calm, Headspace): ước lượng chi tiêu và share of voice theo mạng (Meta, TikTok, Google/UAC, Apple Search Ads), số creative mới mỗi tuần.
- **AppTweak — Advertising Intelligence (nếu có)**: cùng phạm vi, để so chéo.
- Cần cho nhánh này vì nguồn công khai không có chi tiêu; không lấy số của hai hãng này ở bất cứ bài blog nào.

## 10. File

- `ads_inventory_20261017.csv` — 3.299 dòng (Meta 2.979; Google 317; TikTok 3). Cột bổ sung cuối: group, page_id, display_format, collation_count, store_id, android_pkg, link_domain, language, title_en_15w, body_en_15w.
- `paid_summary_by_app.csv` — tóm tắt theo app (gồm ghi chú tay + bằng chứng 'không thấy').
- `tiktok_top_ads_us.csv` — 16 dòng quảng cáo TikTok liên quan category/analog.
- `google_transparency.csv` — 12 nhà quảng cáo.
- `_work/` — script và dữ liệu thô trung gian (JSON, log, ảnh trang Transparency, contact sheet).
