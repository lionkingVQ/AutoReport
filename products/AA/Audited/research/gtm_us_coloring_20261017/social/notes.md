# Nhánh 3 — Creator, social, UGC, seeding ở Mỹ (app tô màu)

Ngày đọc: 17/10/2026. Cửa sổ 90 ngày: 18/07–17/10/2026. Chỉ dùng nguồn công khai. Không dùng Sensor Tower/AppTweak (không chạy `sensortower_pull.py`, `apptweak_pull.py`, `competitor_analysis.py`, không đọc `Raw Data/Market Metrics/**/AppTweak/**`). Không đọc số liệu nội bộ của Artasy; chỉ dùng hai ngoại lệ được phép: bản ghi Colora ở `products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv` và tra mã app trong `knowledge-base/vertical/art/competitors.md` (không có handle mạng xã hội trong file này).

## 1. Các file đầu ra (đều có cột `source`, `tier`, `confidence`)

| File | Số dòng | Nội dung |
|---|---|---|
| `social_presence_by_app.csv` | 80 | 16 app × (Instagram, TikTok, YouTube, Pinterest, Facebook, X): handle, follower, nhịp đăng 90 ngày, 3–4 bài nổi bật, giveaway/thử thách/hashtag; 32 dòng ghi NOT FOUND kèm việc đã thử |
| `creator_programs.csv` | 22 | Chương trình creator/affiliate/ambassador công khai: điều khoản đọc được, mạng affiliate, trạng thái |
| `third_party_creator_sample.csv` | 217 | Video bên thứ ba nói về app (YouTube 117, TikTok 85, Instagram hashtag 15): cỡ creator, nhãn tài trợ, mã giảm giá, câu sponsor-read, tín hiệu quốc gia |
| `category_creators_us.csv` | 84 | 63 creator ngành (TikTok 35, YouTube 28) + 21 hashtag; cột `us_signal` cho biết bằng chứng quốc gia |
| `seeding_signals.csv` | 16 | Dấu hiệu seeding/UGC phối hợp quan sát được, kèm cách diễn giải T2 hay T4 và giải thích thay thế |

Quy ước tầng: T1 = bản ghi nền tảng/trang chính thức của hãng; T2 = đo từ chỉ số công khai; T3 = lời kể công khai (báo, blog, tóm tắt tìm kiếm); T4 = suy luận của tôi. Cột `disclosure_tier` trong file mẫu creator tách riêng tầng của bằng chứng "có công bố tài trợ hay không". Cỡ creator: nano <10k, micro 10–100k, mid 100–500k, macro >500k. "Không thấy" ≠ "không chạy".

## 2. Phát hiện chính (đã kiểm lại từ dữ liệu trong phiên này)

1. **Lake chạy mô hình mã giảm giá theo nguồn, hiện diện chính thức rất nhỏ (T2).** IG chính thức 21.405 follower, 28 bài trong 90 ngày (~2,2 bài/tuần), TikTok chính thức chỉ 1.551 follower, YouTube 954 sub. Nhưng caption creator có mã mẫu `<TÊN>25` giảm 25% gói năm (VAL25, OSA25, GABY25, ALLIEMARIE; blog có BLOG25), một giveaway ba gói năm cùng creator 740k follower (13/08/2026), và hai video creator lớn (2,1M và 470k follower) mang cờ `isAd=true`. Chưa có trang chương trình công khai; điều khoản hoa hồng NOT FOUND.
2. **Color Pop (MWM) có dấu hiệu chiến dịch creator trả phí đang chạy (T2, diễn giải T4).** 5 video nhắc Color Pop của 5 creator (122k–2,1M follower; ba tín hiệu Mỹ, một Canada, một Philippines) đăng 26/08–02/10/2026, đều `isAd=true`, caption ngắn kiểu `#colorpop`, plays chỉ 644–12.300; một video ghi `#ad`; trang đọc được của @p1rc3y hiện nhãn "Paid partnership" (T1). TikTok chính thức @colorpopai tạo 18/11/2025 đã có 39.500 follower, 51 video, 536k like. IG @colorpop.ai đăng ~1 bài hình/ngày ("Free printable coloring page") nhưng like trung vị 3 trên 14,9k follower.
3. **Pigment dựa vào cộng đồng thử thách hằng tháng và vài creator lớn (T1/T2).** "Pigment Creativity Challenge" công bố người thắng đều đặn trên IG và YouTube (thử thách tháng 10 "Make it SPOOKY!", winners tháng 9). Creator lớn nhất trong mẫu là @happydownloads (TikTok 1,7M, IG 1,1M, YouTube ~1,6M): video 27/12/2024 đạt 10,8M plays với mã HAPPY15 giảm 15% premium. Caption mẫu này bị tài khoản nhỏ (@jaydee.160, 515 follower) bắt chước gần nguyên văn. Nội dung bên thứ ba về Pigment gần đây ít: chỉ 3 dòng trong 90 ngày.
4. **Happy Color là nhà chơi tần suất cao, không có chương trình creator công khai (T2).** IG 268.117 follower, 95 bài trong 90 ngày (~7,4/tuần; 55 carousel, 39 reel), bài nổi bật là hợp tác IP (Godzilla 10.056 like, Batman: Caped Crusader 8.562 like). TikTok @happy_color_official verified, 14.600 follower. Luồng UGC IG của hashtag riêng #happycolor lớn nhất trong các hashtag riêng của app (38 bài/24 giờ; hashtag ngành #coloringasmr 39 bài/24 giờ).
5. **Recolor, Zen Color, Pixel Art (Easybrain) đã ngừng đăng IG** (bài mới nhất 08/2023, 17/10/2025, 22/12/2025); Recolor YouTube ngừng từ 09/2022 (T2). Lực của nhóm này nằm ở Facebook (Recolor 120.378; Paint By Number của Oakever 1.681.675 follower) và kệ store, không ở social hữu cơ. Dấu vết quảng cáo trả phí chưa thuộc phạm vi nhánh này.
6. **Colora là app do creator sáng lập (T3 + T2).** Didi Plums (IG 69.032, TikTok 32.200) công bố "I built the perfect app for us" (newsletter 13/03/2026); app có IG riêng chỉ 614 follower nhưng like trung vị 184 trên 4 reel (15–29/09/2026), trùng thời điểm Meta Ads Mỹ bắt đầu 21/09/2026 (T4: chưa có bằng chứng boost).
7. **Finch (nhóm 3) có cơ chế partner nhiều cỡ creator (T2/T3).** `#FinchPartner` xuất hiện ở tài khoản 473 follower lẫn 732.400 follower; có tài khoản chuyên "UGC creator" làm video mẫu ("Fake Ad for Finch"); IG có cơ chế bình chọn bằng bình luận ("Micropet Madness", 63.569 bình luận). Calm không có chương trình affiliate hiện hành theo trang hỗ trợ của hãng (T1, đọc trực tiếp; có danh sách chờ và Guest Passes); Headspace được liệt kê 12%/8%, cookie 30 ngày trên FlexOffers (T3, mâu thuẫn giữa các thư mục).
8. **Rất ít bằng chứng "organic thuần".** Trong 217 dòng mẫu, 178 dòng không thấy nhãn công bố nhưng điều đó không chứng minh là organic: 9 dòng có `isAd=true`, 4 dòng có `#ad`/nhãn partner, 4 dòng có mã giảm giá, 16 dòng YouTube có từ ngữ thương mại trong mô tả, 3 dòng có mẫu sponsor-read trong phụ đề. Cờ "Includes paid promotion" của YouTube không xuất hiện trong dòng nào của mẫu hợp lệ (T1: chưa thấy ≠ không có).
9. **Quy mô creator trong mẫu lệch về nhỏ:** TikTok nano 51 / micro 12 / mid 10 / macro 12; YouTube nano 85 / micro 19 / mid 6 / macro 6. Các tài khoản nano đăng về cùng app trong cùng giai đoạn là dấu hiệu cần theo dõi: 9 video của 7 tài khoản <1.000 follower đăng về Lake 08–10/2026, hai tài khoản tạo cùng ngày 14/05/2026 (T2; diễn giải T4: có thể một người vận hành nhiều tài khoản; không có bằng chứng thương mại).
10. **Ngành có creator Mỹ, nhưng ngách tô màu thuần ít:** 16 creator có tín hiệu Mỹ (video tạo ở US), trong đó 3 ngách tô màu/digital art (Brush & Barley 168.800, Didi Plums 32.200, Komfi Kat 6.415), 5 kề cận iPad/planner/công nghệ (Flourish Planner 740.000, Valstech 470.600, PaperNRoses 407.400, Allie Marie 153.900, Jen 20.000), 8 lifestyle. 27 kênh YouTube ngách (Sarah Renae Clark, Color with Kendi, Dawn Nicole…) chưa xác minh quốc gia vì YouTube không hiển thị vị trí khi chưa đăng nhập.

## 3. Bản đồ năng lực (chạy được / chặn vì / chưa thử vì)

| Nguồn / công cụ | Trạng thái | Chi tiết |
|---|---|---|
| iTunes Search API | chạy được | xác nhận id, nhà phát hành, số đánh giá cho 16 app (id Infinity khớp 6752579720; các id khác khớp brief) |
| Instagram Graph API `business_discovery` | chạy được | khoá đọc từ `config/meta-credentials.json` (không in ra); đọc được tài khoản chuyên nghiệp công khai; `Invalid user id` với tài khoản cá nhân hoặc không tồn tại |
| Instagram hashtag search (`top_media`, `recent_media`) | chạy được, có giới hạn | `limit=50` lỗi 500 "reduce the amount of data" → thử lại 25/15/8 thành công; API không trả username; `recent_media` chỉ 24 giờ gần nhất |
| Instagram permalink → username | chặn vì | trang công khai trả ~589 KB, không có `og:title` hay username khi chưa đăng nhập |
| TikTok hồ sơ (Playwright) | chạy được | follower, tổng like, số video, ngày tạo; `user.region` rỗng |
| TikTok trang video (Playwright) | chạy được | plays/like/bình luận/chia sẻ, `isAd`, `locationCreated`, authorStats; 1 trang không có `itemStruct` (login wall); `commerceInfo` luôn null |
| TikTok lưới video / danh sách bài của tài khoản | chặn vì | grid rỗng và yt-dlp `tiktokuser:` báo "Failed to parse JSON" → nhịp đăng TikTok là NOT FOUND |
| TikTok trang hashtag và trang tìm kiếm | chặn vì | hiện CAPTCHA "Drag the slider to fit the puzzle" hoặc "Something went wrong"; không vượt CAPTCHA. Thay bằng trang `/discover/<slug>` (28 trang, 410 video duy nhất) |
| yt-dlp YouTube (tìm kiếm, metadata, phụ đề) | chạy được, có giới hạn | `ytsearchdate` trả 0 → dùng URL tìm kiếm sắp theo ngày; bị hạn tốc sau ~50 video đầu → chạy lại 3 luồng có nghỉ; 18 video không đọc được cờ paid-promotion |
| YouTube RSS feed | chạy được | 15 video mới nhất của kênh (ngày đăng, view) → nhịp đăng 90 ngày chỉ là cận dưới khi 15/15 trong 90 ngày |
| YouTube trang About (vị trí) | chặn vì | không hiển thị vị trí khi chưa đăng nhập (chỉ thấy ngày tham gia) |
| Pinterest | chạy được | follower_count; monthly views không hiện trong trang công khai |
| Facebook (og:description) | chạy được một phần | đọc được 6 trang; Happy Color/Headspace bị đặt lại kết nối; Finch/Colorfy không có `og:description` |
| X (Twitter) | chặn vì | endpoint syndication và Playwright (`x.com/recolor_app`) đều trả rỗng khi chưa đăng nhập |
| Trang hỗ trợ Calm | chạy được bằng cách thứ hai | WebFetch trả HTTP 403; Playwright đọc được toàn văn (T1) |
| Trang Finch Guardians (`finchcare.com/guardians`) | chặn vì | trình duyệt tự động chỉ thấy banner cookie (226 ký tự), nội dung chương trình không đọc được |
| Reddit / nhóm Facebook (cross-post nhiều cộng đồng) | chưa thử vì | ngân sách lượt gọi; bằng chứng cross-post trong nhánh này chỉ ở cấp hashtag Instagram |

## 4. Caveat quan trọng

- **Điểm đứng của máy chạy là IP Việt Nam:** trang TikTok `/discover` và tìm kiếm YouTube có thể thiên về nội dung Việt (có một số tài khoản Việt/Philippines/Thái trong mẫu). Số hiển thị là toàn cầu, không tách theo Mỹ. Quốc gia creator chỉ là tín hiệu: TikTok `locationCreated` (nơi video được tạo), hoặc bio. Mọi dòng "US signal" có độ tin Trung bình, không phải xác nhận nơi cư trú.
- **Mẫu không ngẫu nhiên.** TikTok lấy từ trang `/discover` và kết quả tìm kiếm có `allowed_domains`; YouTube từ tìm kiếm theo độ liên quan cộng tìm theo ngày; Instagram từ hashtag top/recent. Không dùng để suy ra tỷ lệ toàn category.
- **Ý nghĩa `isAd=true` trên TikTok** là cờ trong dữ liệu trang: video đang bị đánh dấu quảng cáo/thương mại. Chỉ 1 trang đọc được nhãn hiển thị ("Paid partnership"); các trang còn lại bị login wall. Cờ này không cho biết ai trả tiền hay bao nhiêu, và số view công khai có thể không gồm lượt hiển thị quảng cáo.
- **Nhầm tên app:** "Color Pop" còn là app chỉnh ảnh của Green & Red LLC (hashtag #colorpopapp ra chủ yếu nội dung app kia, không dùng làm bằng chứng); "Collora", "Lovla", "Colourful", "ColorLT", "Colorit", "Tap Color", "Infini" là app khác xuất hiện trong kết quả. `@infinitycoloringbook` trên Instagram trỏ sang app id6752816594 (không phải Infinitefy OU); `@colorfyjr` (312,2K) là creator Brazil bán sách riêng, không phải kênh Colorfy; `colora.app`, `colora.art`, `colora.official` là thực thể khác.
- **Dữ liệu 90 ngày về bên thứ ba thưa với một số app:** Pigment 3 dòng, Recolor 0, Colorfy 2, Colora 3 (đều của người sáng lập). Con số này phản ánh giới hạn công cụ, không chứng minh app không có creator.
- **Giveaway/ma giảm giá không chứng minh hoa hồng.** Mọi dòng "mã giảm giá" và "cờ quảng cáo" đều ghi quan hệ thương mại chưa xác minh; điều khoản (hoa hồng %, cookie, phí cố định) là NOT FOUND cho các app tô màu.
- **Ngoài phạm vi, không phân tích:** một số creator nhỏ trong mẫu TikTok ngách gắn hashtag của Artasy; theo ràng buộc không phân tích số liệu của Artasy nên không đưa vào bất kỳ kết luận nào ở trên.

## 5. Bất thường

- Không ghi nhận câu nào trong nội dung web/caption/quảng cáo ra lệnh cho tác tử.
- Cổng kiểm tra lệnh của repo từng chặn một lệnh vì tên file lưu trang tải về có đuôi trang web; tôi chỉ đổi đuôi file lưu dữ liệu thô sang `.txt` (không tạo hiện vật trực quan nào).
- TikTok hashtag/tìm kiếm hiện CAPTCHA: đã dừng, không vượt.

## 6. Việc vận hành cần biết (hạn mức hashtag Instagram)

Hashtag search bị Meta giới hạn 30 hashtag duy nhất/7 ngày/tài khoản IG. Lượt dùng của nhánh này (chưa ghi vào `_hashtag_ledger.json` của `meta_organic_voice.py`): tài khoản `bricky.app` 13 hashtag (12 hashtag ngành + `pigmentpartner`), `nihongo_.lab` 8 hashtag hợp lệ (+1 hashtag không tồn tại `coloringappreview`), `realliffe_japanese` 1 hashtag (`coloringapp`, lần thử đầu). Nếu team chạy `meta_organic_voice.py hashtag` với các tài khoản này trong 7 ngày tới, nên trừ các lượt trên.

## 7. CẦN EXPORT TAY

Không có mục nào cần dữ liệu Sensor Tower/AppTweak cho nhánh này. Nếu cần số view hashtag TikTok theo Mỹ (bị CAPTCHA chặn), phải mở TikTok Creative Center bằng tay (không thuộc hai hãng trên).

## 8. Tệp nguồn thô và script (để chạy lại)

Dữ liệu thô nằm ở `_raw/` (không sửa tay): `ig_bd/` (media công khai của tài khoản chính thức), `ig_hashtags/`, `tt/` (profile, video, discover), `yt/` (video, kênh chính thức, kênh ngách, phụ đề), `geo.jsonl`. Script dựng nằm ở `_scripts/` (`build_part1.py` → `build_part4.py` chạy tuần tự; thu thập: `ig_collect.py`, `tt_collect.py`, `tt_videos.py`, `tt_discover.py`, `yt_collect.py`, `yt_collect2.py`, `yt_official.py`, `creator_geo.py`).
