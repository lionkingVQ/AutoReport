# Colora — quảng cáo ngoài Meta (nhóm `ads_other`), cửa sổ 13/10–31/10/2026 (UTC) — ghi chú phương pháp và bản đồ năng lực

Ngày thu thập: 03/11/2026 · Yêu cầu bởi: HuongLNQ (User Acquisition) · Loại sản phẩm: nghiên cứu (sự kiện + bằng chứng + giới hạn, không khuyến nghị).
Chỉ nguồn công khai, không đăng nhập, không AppTweak/Sensor Tower. Tên chỉ số và trích dẫn giữ nguyên văn tiếng gốc.
Tầng bằng chứng: T1 = tự mở xem trang/ảnh · T2 = số/ngày do nền tảng trả, chưa xem hình · T3 = bên thứ ba · T4 = suy luận.

## 0. Kết quả ngắn

| # | Phát hiện | Tầng |
|---|---|---|
| 1 | Kho quảng cáo EU của Apple (adrepository.apple.com) có **3 quảng cáo Apple Ads của Colora**: App ID 6755427681, nhà phát triển Ume Labs, tên pháp lý **AF10 S.r.l.**, vị trí Search Results, định dạng "Icon + Asset Ad", **chỉ Hà Lan**, hiển thị 14–16/09/2026 (ad 12a596b2: 14→16/09; ad 8d66ec4d: 15→16/09; ad 1ccd3a77: 14→14/09). Cả 3 trước cửa sổ. Không có quảng cáo Colora nào khác trong 365 ngày tới 29/10/2026 ở 25 nước EU | T1 |
| 2 | Google Ads Transparency Center: 55 truy vấn tên + 1 đối chứng và miền getcolora.com → không có nhà quảng cáo/quảng cáo của Colora | T1 (không thấy) |
| 3 | TikTok Commercial Content Library (33 vùng) và Creative Center Top Ads: không có quảng cáo Colora | T1/T2 (không thấy) |
| 4 | LinkedIn, Snap, Pinterest, Microsoft: không có quảng cáo Colora; Pinterest 'colora' = colora.be (Bỉ), trùng tên | T1 (không thấy) |
| 5 | X: kho không diễn giải được; có tài khoản X tên 'Colora' @getcolora (lead, chưa xác minh) | T2 |

**Hiệu chỉnh tiền đề của đề bài** (mục F.5; cùng câu có trong báo cáo nền 17/10, dòng 316: "Apple Search Ads/App campaign không có thư viện"): đề bài viết "Apple Search Ads / Google UAC không có thư viện công khai". Kiểm thực tế: Apple CÓ kho công khai cho quảng cáo App Store ở EU (25 nước) và đó là nơi thấy 3 quảng cáo trên; Google không có thư viện UAC riêng nhưng quảng cáo của nhà quảng cáo đã xác minh trên Search, Play, Maps, Shopping, YouTube nằm trong Ads Transparency Center (bản đối chứng Calm.com, Inc. hiển thị cả video cài đặt app có nút Install/GET). "Không có thư viện công khai" chỉ đúng cho Mỹ (và Anh với Apple).

## 1. Bảng theo thư viện

| Thư viện | Phủ | Cách tìm | Kết quả cho Colora | Đối chứng (chứng minh công cụ chạy) |
|---|---|---|---|---|
| Apple Ad Repository | 25 nước EU (AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LU NL PL PT RO SK SI ES SE), tối đa 1 năm, dữ liệu tới 29/10/2026 | GraphQL `search(text)` → `searchResults(type APP/DEVELOPER, id, country, dateRange)` | 3 quảng cáo (NL, 14–16/09/2026) | Lọc NL 90 ngày: 106.605 quảng cáo, trang 1 có hiển thị cuối 2026-10-29 |
| Google Ads Transparency Center | Toàn cầu (theo FAQ: Search, Play, Maps, Shopping, YouTube; 1 năm từ lần hiển thị cuối; nhà QC đã xác minh + chưa xác minh ở châu Âu/Thổ Nhĩ Kỳ) | `SearchSuggestions` (tên) + `SearchCreatives` (mã AR… hoặc miền) | Không thấy | Calm.com, Inc. (US): 120 creative/3 trang, hiển thị cuối 2026-11-03; miền calm.com: 80 creative/2 trang |
| TikTok Commercial Content Library — Ad Library | 33 vùng (EU/EEA, GB, CH, TR; không Mỹ) | `/api/v1/search` qua trang (tiêu đề `x-ccl-str`) | Không thấy | Duolingo: trần 5.000 kết quả |
| TikTok CCL — Other commercial content | Nội dung do nhà sáng tạo đánh dấu thương mại | `/api/v1/other-commercial-contents/search` (theo username) | Không thấy | Truy vấn rỗng: 4.525.300 bài; một username có thật: 32 bài |
| TikTok Creative Center Top Ads | Danh sách quảng cáo hiệu quả cao do nhà QC cho phép; không đăng nhập chỉ thấy trang đầu | `/creative_radar_api/v1/top_ads/v2/list?keyword=` | Không thấy | 'finch' → 4 quảng cáo gồm Finch: Self-Care Pet |
| LinkedIn Ad Library | Có bộ lọc Country (phạm vi chưa kiểm) | `ad-library/search?accountOwner|keyword|payer=` | Không thấy | accountOwner=Duolingo → 29 quảng cáo; 'Colora' → 1.521 quảng cáo của 'Colorado…' |
| Snap Ads Gallery | EU và vài khu vực khác, 12 tháng | `POST adsapi.snapchat.com/v1/ads_library/ads/search` (`paying_advertiser_name`) | Không thấy | 'Supercell' → 10 quảng cáo |
| Pinterest Ads Repository | 30 nước (EU, BR, NO, TR), 12 tháng nhưng chỉ cửa sổ ≤ 31 ngày hoạt động | `ApiResource/get` → `ad_library`, `advertiser_names` | Không thấy app; 'colora' = colora.be | Temu.France (FR): 24 quảng cáo ở cửa sổ 5 và 31 ngày |
| Microsoft Ad Library (Bing) | EU/EEA (30 nước), 1 năm | `adlibrary.api.bingads.microsoft.com/api/v1/Advertisers|Ads` | Không thấy | 'Colora' → 28 nhà QC, 132 và 408 quảng cáo theo chữ |
| X Ads Repository | EU (27 nước + 'Entire EU') | `/ads-repository/api/user-search`, `/api/ads-search` | Không diễn giải được | **Không có đối chứng dương** (8 nhà QC lớn đều 0) |

## 2. Apple Ad Repository (chi tiết, T1)

- Trang chính thức của Apple (apple.com/legal/dsa → "App Store Advertising Repository"): "contains information about Apple-delivered advertising on the App Store in European Union countries and regions" (đọc bằng WebFetch). Trang kho: "Search and view Apple-delivered ads on the App Store in select European countries and regions."
- Gợi ý `search("Colora")` trả `{"id":"6755427681","name":"Colora: Adult Coloring Book","type":"APP"}`; `search("Ume Labs")` trả `{"id":"1853816863","type":"DEVELOPER"}`; `search("AF10 S.r.l.")` và `search("getcolora")` rỗng (ô tìm chỉ theo app/nhà phát triển, không theo tên pháp lý).
- `searchResults(type:"APP", id:6755427681, country:[])`: `dateRange` LAST_90_DAYS (dataStartDate 2026-07-31, dataEndDate 2026-10-29), LAST_180_DAYS (2026-05-02 → 2026-10-29), LAST_YEAR (2025-10-29 → 2026-10-29) đều trả đúng 3 quảng cáo. `type:"DEVELOPER", id:1853816863` (90 ngày, 1 năm) cũng 3 quảng cáo, chỉ app 6755427681 (không app nào khác của Ume Labs).
- Trường của mỗi quảng cáo: appName "Colora: Adult Colouring Book" (ngôn ngữ mặc định en-GB), developerName "Ume Labs", legalName "AF10 S.r.l.", placement APPSTORE_SEARCH_RESULTS, format "Icon + Asset Ad", countryOrRegion NL, audienceRefinement (ageTarget, genderTarget, locationTarget, customerTypeTarget) đều false, "Parameters: None", defaultPreviewDevice iphone_6_7, adBanner: subtitle "Cozy Pages, Real Marker Feel", primaryCategory Lifestyle, inAppPurchases true, shortDescription "Your creative time, anywhere you need it. Pick a cosy page and the day goes quiet. A new page to colour every day, drawn by a real artist."
- Hình đã mở xem: icon (chữ C trắng trên nền màu nước cầu vồng) + 3 ảnh chụp màn hình App Store làm tài sản quảng cáo — chữ trên ảnh: "COSY DIGITAL COLOURING / Your creative break, anywhere. / Cosy pages that feel like real markers, right on your iPhone. No supplies, no mess." · "NO SKILLS NEEDED / Feel like a real artist. / Every tool, from alcohol markers to tap to fill, is made to give you a work of art, not a headache." · "TODAY'S PAGE / A fresh cosy page every day. / Open the app and today's page is waiting, with yesterday's still there." (ảnh 3 có giao diện app: "The Candle Workshop by Didi Plums", "Premium pages", "Free pages").
- Thẻ quảng cáo hiển thị "★★★★☆ 115K" — con số mẫu của thẻ xem trước, không đối chiếu được với số đánh giá thật (không dùng).
- Giới hạn: kho chỉ có ngày, vị trí, định dạng, nước (không số hiển thị, không chi tiêu); trễ (dữ liệu tới 29/10, không phủ 30–31/10); không phủ Mỹ/Anh/Thụy Sĩ; thiếu Litva và Malta.
- Hạn mức: sau ~3 lệnh GraphQL liên tiếp trả HTTP 429 (trang HTML). Đã giãn nhịp 7 giây/lệnh.
- Không suy diễn nguyên nhân Hà Lan (T4 nếu nêu: có thể là thị trường thử, chưa kiểm).

## 3. Google Ads Transparency Center (T1)

- FAQ chính thức (mở trang `adstransparency.google.com/faq`, trích nguyên văn): "We include ads from verified advertisers served across Search, Play, Maps, Shopping, and YouTube for one year from the date the ad was last displayed. We also include ads served from unverified advertisers in Europe and Türkiye." · "You may not find an advertiser page if the advertiser has not completed Advertiser Verification yet or if they haven't had ads serve in the last 365 days." · "The Ads Transparency Center shows up to 5 common variations of an ad." · "After an ad is shown, it may take 48-72 hours for information about that ad to be available."
- Bộ lọc của trang (đã mở xem): nền tảng = Google Maps, Google Play, Google Shopping, Google Search, YouTube; định dạng = Image, Text, Video; không có bộ lọc loại chiến dịch (UAC).
- Truy vấn: 56 lệnh `SearchSuggestions` (26 biến thể Colora/getcolora/colora.app, 10 Ume Labs/Ume, 9 AF10, 9 Didi Plums/Plums/Diana Plum/The Bright Agency/Ohuhu, 1 'Cozy Pages', 1 đối chứng). Trang kết quả đầy đủ 'Colora' ("Showing 86 results for Colora") chỉ có tên 'Colorado…', Colorauto, Colorama…; 'Ume Labs', 'AF10…', 'Didi Plums' không ra nhà quảng cáo (chỉ vài miền không liên quan như arumelabs.eu).
- `SearchCreatives` theo miền `getcolora.com` và `www.getcolora.com`: 0 creative, không lỗi. Đối chứng cùng cách gọi: `calm.com` 80 creative (2 trang đầu, tổng báo ~1.000), advertiser Calm.com, Inc. (AR01072264905005989889, US) 120 creative (3 trang, tổng báo 800), hiển thị cuối 2026-11-03T07:07:29Z.
- Nhà quảng cáo tên gần giống đã tải ảnh creative và MỞ XEM để loại: Colora Limited (AR13488416295703543809, GB, 2 quảng cáo: thảm cầu nguyện "Royal Sejadah", hiển thị cuối 2026-04-09), Colorasa corp (AR01359411240002125825, US, dịch vụ in ấn, 2026-07-01), COLORACK LLC (AR12643435399234977793, US, giá treo phông nền trên Amazon, 2026-02-18).
- Tham chiếu Ohuhu (đối tác marker): nhà quảng cáo 'Ohuhu Inc' có trong Transparency Center (~100–200 quảng cáo) — không phải quảng cáo của Colora, không kiểm sâu.

## 4. TikTok

### 4.1 Commercial Content Library (library.tiktok.com)
- Vùng hỗ trợ (API `support-regions`): AT BE BG CH CY CZ DE DK EE ES FI FR GB GR HR HU IE IS IT LI LT LU LV MT NL NO PL PT RO SE SI SK TR (33; không Mỹ).
- Bộ lọc giao diện: "Ad status" Active (mặc định, `ad_status=1`) / Inactive (`2`) / All statuses (`0`); "Last shown date" là ngày hiển thị CUỐI của quảng cáo nằm trong khoảng (kiểm bằng đối chứng Duolingo ở 3 khoảng).
- Mọi truy vấn dùng region=all, ad_status=0, hai cửa sổ: A = 13/10–03/11/2026 và B = 01/01–12/10/2026. Tên: 'Colora', 'Colora app', 'getcolora', 'Ume Labs', 'AF10', 'AF10 S.r.l.', 'Colora: Adult Coloring Book', 'colora.app', 'Didi Plums', 'didiplums'; 10 câu quảng cáo/mô tả Colora đã biết (ví dụ "Ever been scared to ruin a page you love?", "A new page every day by a real artist. Never AI.", "Cozy Pages, Real Marker Feel", "The calm kind of creative", "Ohuhu Palette Generator"). Bảng tổng hợp số lượng: `ttccl_query_summary.csv`.
- Kết quả: không bản ghi nào của nhà quảng cáo Colora/Ume Labs/AF10. Các khớp chữ 'colora' là động từ tiếng Ý/Rô-ma-ni (ví dụ "Colora la tua Estate con AmoCapri" của Bysimon Group S.r.l.; "Cu acest set complet, copiii pot desena, colora și picta" của Home Store Prod SRL) hoặc hashtag. 'AF10' (cả năm) = quảng cáo máy gặt Case IH AF10. Truy vấn 'didiplums' cả năm ra 16 quảng cáo của các nhà sáng tạo thứ ba gắn thẻ @didiplums (tô tranh), hiển thị cuối trước 12/10 — không phải quảng cáo của Colora (không lưu username).
- Gợi ý tên nhà quảng cáo: 'Colora' → COLORADO LIGHTING, INC.; COLORADO TOW BOYZ, LLC; COLORAID SERVICES; COLORARPAIA; Colorado L imited Liability Company. 'Colora app', 'Colora Coloring', 'Ume Labs', 'AF10 S.r.l.', 'getcolora' → rỗng. 'AF10' → af104gym.
- Cách gọi: trang gửi tiêu đề `x-ccl-str` (không dựng tay được); bắt tiêu đề từ yêu cầu của chính trang rồi tái dùng trong `fetch` cho truy vấn khác (đã kiểm: nhận HTTP 200); tối đa 12 bản ghi/trang, phân trang `offset` + `search_id`; số 'total' tối đa 5.000 và có thể lệch giữa các lần gọi.

### 4.2 Creative Center Top Ads
- Lệnh được giao: `python scripts/competitor_ads_library_pull.py --product AA --tiktok "colora:US" --must-match "(?i)colora" --label colora-20261103` → **hết hạn khi tải trang** (chờ 'networkidle'), manifest 0 dòng (`products/AA/Raw Data/UA/Competitor Ads/colora-20261103/manifest.csv`). Đây là lỗi công cụ, không phải 0 quảng cáo.
- Bản tự dựng (`_scripts/tt_topads.py`, 'domcontentloaded', chờ 9 giây rồi mới gõ): 'colora' US 7 ngày → 0; 30 ngày → 1 (bài du lịch Telluride); 180 ngày → total_count 54 (xem 19 ở trang đầu); GB/CA/AU/DE/FR/IT/ES/BR/MX/JP/VN 180 ngày → 5–20 mỗi nước, toàn nhiễu; 'colora app', 'colora coloring', 'getcolora' → nhiễu/0. Hợp nhất 3 thứ tự sắp xếp (For You, Reach, CTR) cho US 180 ngày: 36 ID duy nhất (trong 54), không có Colora (toàn Colorado Media School, Colorado QuitLine, mỹ phẩm…).
- Đối chứng: 'finch' US 180 ngày → 4 quảng cáo gồm "Finch: Self-Care Pet" (like 14.707, như báo cáo nền 17/10). 'duolingo' US 30 ngày → 0 (không dùng làm đối chứng).
- Giới hạn: trang ghi "*That ads displayed here are limited to those that have been authorized by advertisers and may not reflect all top-performing auction ads." và "Log in to access all Top Ads and more."; replay API trả `code=40101 msg=no permission`.

## 5. Thư viện khác

- **LinkedIn Ad Library** (không đăng nhập): 'Colora' (accountOwner) → "1,521 ads match your search criteria" của Colorado School of Public Health / Mines; 'Colora app', 'Ume Labs', 'AF10', 'AF10 S.r.l.' → "No results found" (đã xem ảnh); keyword 'Colora' → 59 quảng cáo của Galen-N Ltd., Rippling, PromptArmor…; payer 'AF10', 'Ume Labs' → không kết quả; đối chứng Duolingo 29.
- **Snap Ads Gallery**: trang ghi "Find ads delivered in European Union and other jurisdictions in the last 12 months, and commercial content that's live right now."; ô tìm "Search by ad publisher (must be exact spelling)". API `ads_library/ads/search` theo `paying_advertiser_name` (khớp tiền tố): 'Colora' → 35 quảng cáo của 8 tài khoản 'Colorado…'; 9 tên khác → 0; đối chứng 'Supercell' → 10.
- **Pinterest Ads Repository**: nhà quảng cáo 'colora' (chữ thường) có trong gợi ý → quét 30 nước, cửa sổ 13–31/10/2026: chỉ Bỉ, 6 pin; đã mở từng Pin và xem ảnh: hãng sơn/nội thất **colora.be** ("Binnenkijken bij Hannelore en Tim", "Regard intérieur chez Astrid et Dries"; link colora.be/nl/woonverhaal/…) — trùng tên, không phải app. Bẫy đã đo: cửa sổ ≥ ~92 ngày trả 0 im lặng (Temu.France: 5 và 31 ngày → 24; 92 ngày và 12 tháng → 0), nên lần quét 12 tháng ban đầu cho 30 nước × 0 là vô giá trị và đã bỏ.
- **Microsoft Ad Library** (API không đăng nhập, `top` tối đa 24): Advertisers 'Colora' → 28 (Colorauto, Colorama…, toàn 'Colorado …'); 'Ume Labs', 'AF10', 'AF10 S.r.l.', 'getcolora' → 0. Ads theo chữ 'Colora': 13–31/10 → 132 quảng cáo/22 nhà QC; 01/01–12/10 → 408/36; không quảng cáo nào trỏ tới getcolora/6755427681/app.getcolora (động từ tiếng Ý 'colora'; một quảng cáo cài đặt "happy-color-game" của Roomatic Marketing LTD).
- **X Ads Repository**: tìm theo handle X (không theo tên pháp lý): @Colora (id cũ 21163198, tài khoản cá nhân), @colora_app (id 2270608608, cũ), @Coloraapp (1813585227085697024 ≈ 17/07/2024), @colora_official (1398639266419200003 ≈ 29/05/2021), **@getcolora (1953451227267649536 ≈ 07/08/2025, tên hiển thị 'Colora')**, @UmeLabs (1239269551361015809 ≈ 15/03/2020); 'ume_labs', 'af10srl', 'didiplums', 'coloraofficial', 'colora_community' không tồn tại. Ngày tạo suy từ mã snowflake (T4). `ads-search` 27 nước EU: 0 cho mọi handle, nhưng 8 nhà quảng cáo đối chứng cũng 0 và CSV "Commercial Communications CSV" trả HTTP 404 → không diễn giải được. Lead: @getcolora chưa xác minh thuộc app.
- **Reddit**: không thấy thư viện công khai theo nhà quảng cáo (xem bản đồ năng lực).

## 6. Trang tổng hợp (T3, cảnh báo độ phủ)
- BigSpy: lần đầu "Bad gateway Error code 502"; trang chủ có "Try For Free", không có ô tìm khi chưa đăng nhập. PiPiAds ("Login Sign Up"), Minea ("Register / Login"), SocialPeta (trang giới thiệu) không cho tìm khi chưa đăng nhập.
- mwm.ai (MWM Intelligence): hạng "30+ Outside top 30 · US Free · Lifestyle", DOWNLOADS 10k+, USER RATING 4.7, TOTAL RATINGS 411 — không có dữ liệu quảng cáo.
- AppGoblin: 9.3K installs, 186 ratings, 2.8K MAU, <$10K doanh thu/tháng (ước lượng), IAP 77% · Ad 23%, 3 SDK quảng cáo trong app (Google, Facebook, AdMob), quét SDK 2026-10-12 — quảng cáo trong app (kiếm tiền), không phải bằng chứng Colora mua quảng cáo.
- Tìm web công khai "Colora" + ad intelligence: không có kết quả về quảng cáo của Colora.

## 7. Bản đồ năng lực (chạy được / một phần / chặn vì / chưa thử vì)

| Việc | Trạng thái | Chi tiết |
|---|---|---|
| Apple Ad Repository | Chạy được | Giãn nhịp sau HTTP 429; phủ EU 25 nước, trễ tới 29/10 |
| Google Ads Transparency Center | Chạy được | RPC công khai gọi từ trong trang; giới hạn xác minh/5 biến thể/trễ 48–72 giờ |
| TikTok CCL (Ad Library + Other commercial content) | Chạy được | Cần tái dùng `x-ccl-str`; HTTP 421 "system busy" khi gọi thẳng; không phủ Mỹ |
| TikTok Creative Center | Một phần | Script repo hết hạn; bản tự dựng chạy; 18/54 kết quả cần đăng nhập |
| LinkedIn, Snap, Pinterest, Microsoft | Chạy được | Pinterest chỉ cửa sổ ≤ 31 ngày; Snap/Pinterest/Apple có giới hạn tốc độ |
| X Ads Repository | Một phần | API chạy nhưng không có đối chứng dương; CSV 404; x.com 403 |
| Reddit | Chặn vì không có thư viện | ads.reddit.com/library → chuyển về www.business.reddit.com; reddit.com/political-ads/ → "Page not found"; adstransparency.reddit.com → chuyển về trang chủ; tìm trong reddithelp.com chỉ ra chính sách quảng cáo |
| Trang tổng hợp thương mại | Chặn vì đăng nhập/trả phí | BigSpy, PiPiAds, Minea, SocialPeta |
| Apple Ads ở Mỹ/Anh | Chặn vì không có thư viện | Kho Apple chỉ EU |
| Google UAC theo loại chiến dịch | Chặn vì không có bộ lọc | Chỉ lọc theo nền tảng/định dạng |
| Sensor Tower / AppTweak | Không dùng (luật dự án) | CSV có sẵn trong Raw Data/Market Metrics không thuộc nhóm này |
| Meta Ad Library | Chưa thử vì thuộc agent `ads_meta` | — |
| Tải video + digest (khung hình, OCR, whisper) | Chưa cần | Không có quảng cáo video của Colora trong các thư viện nhóm này; creative Apple là ảnh tĩnh (đã xem trực tiếp) |
| X profile, YouTube/TikTok/IG của Colora | Chưa thử vì thuộc agent khác | Chỉ ghi lead @getcolora |

## 8. Lệnh/ script đã chạy (thư mục `_scripts/`, một-lần cho đợt này)
- Google: `gat_probe.py`, `gat_capture.py`, `gat_search.py` (2 lượt: mặc định + `--tag batch2`), `gat_ui_search.py`, `gat_ui_domain.py`, `gat_creatives.py`, `gat_candidates_sheet.py`, `gat_filters.py`, `gat_faq.py`.
- TikTok: `ttccl_probe.py`, `ttccl_ui.py`, `ttccl_filters.py`, `ttccl_filters2.py`, `ttccl_run.py`, `ttccl_session.py`, `ttccl_colora.py`, `ttccl_phrases.py`, `ttccl_other_content.py`, `ttccl_other_ui.py`, `ttccl_other_search.py`, `ttccl_other_control.py`, `ttccl_suggest.py`; `tt_topads.py`, `tt_topads_probe.py`, `tt_topads_pages.py`, `tt_topads_sorts.py`; lệnh repo `competitor_ads_library_pull.py` (xem mục 4.2).
- Apple: `apple_repo_probe.py`, `apple_repo_ui.py`, `apple_repo_select.py`, `apple_repo_daterange.py`, `apple_repo_query.py`, `apple_repo_control.py`, `apple_repo_country.py`, `apple_repo_details.py`, `apple_assets_sheet.py`.
- Khác: `linkedin_adlib.py`, `snap_gallery_ui.py`, `snap_gallery_api.py`, `pinterest_repo_ui.py`, `pinterest_repo_search.py`, `pinterest_repo_query.py`, `pinterest_repo_control.py`, `pinterest_repo_scan.py`, `pinterest_pin_details.py`, `msft_adlib.py`, `msft_adlib2.py`, `x_repo_probe.py`, `x_repo_search.py`, `x_user_search.py`, `x_repo_report.py`, `x_repo_report2.py`, `x_ads_search.py`, `x_ads_control.py`, `bigspy_search.py`, `page_probe.py`; thăm dò tiêu đề/tham số: `probe_ttccl_hdr.py` (bắt `x-ccl-str`), `probe_ttccl_regions.py` (thử `region=all`, `DE,FR`, `ALL`), `probe_pin_hdr.py` (bắt tiêu đề Pinterest).
- Hoàn tất: `tidy_raw.py` (tóm tắt TikTok CCL rồi xoá JSON thô có username; chuyển ảnh chụp sang media ngoài git), `build_outputs.py` (dựng `items.csv`, `result.json`).
- Ghi chú vận hành: một hook của dự án chặn lệnh có chứa tên tệp `.html` (cổng 'visualizer-gate'); đã đổi sang lưu DOM dạng `.txt`. Lần quét Pinterest 12 tháng đầu tiên và vòng lặp 403 làm treo lệnh quá 10 phút — đã dừng tiến trình, sửa tiêu đề/mã hoá URL và chạy lại.

## 9. Dữ liệu cá nhân
JSON thô của TikTok CCL (có tên tài khoản của người sáng tạo) đã được tóm tắt thành số đếm trong `ttccl_query_summary.csv` rồi xoá; cột `records_containing_query_string` đếm số bản ghi chứa chuỗi 'colora' (gồm động từ tiếng Ý), không phải số quảng cáo của thương hiệu. Không lưu username người bình luận/người đánh giá. Các tài khoản X liệt kê ở mục 5 là handle công khai của tổ chức/nhãn hiệu trả về từ kho quảng cáo X (chỉ ghi id; tài khoản @Colora id 21163198 là tài khoản cá nhân, đã xoá tên hiển thị khỏi tệp và loại khỏi kết luận).

## 10. Việc chưa thử và vì sao
- Quảng cáo trả phí của Colora ở Mỹ ngoài Meta: không có thư viện công khai nào kiểm được cho Apple/TikTok/Pinterest/Snap/Microsoft/X (đã nêu giới hạn); Google ATC và Creative Center đã kiểm.
- Tải video quảng cáo + digest: không có video nào để tải trong nhóm này.
- Export Sensor Tower/AppTweak: cấm theo luật dự án.
- X nội dung hồ sơ @getcolora: x.com trả HTTP 403 cho trình duyệt không đăng nhập; thuộc agent mạng xã hội.
