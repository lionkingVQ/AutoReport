## Quảng cáo ngoài Meta

> **Thang bằng chứng riêng của báo cáo truyền thông đối thủ (khác Cổng 2 của analysis-integrity):** **T1** = đã tự mở xem ảnh/trang và đọc nội dung · **T2** = ngày/số do nền tảng trả, chưa xem hình · **T3** = bên thứ ba · **T4** = suy luận của người viết (mọi câu “nhắm ai / vì sao / hiệu quả” là T4).
> **Quy ước:** *kho quảng cáo* = thư viện công khai của nền tảng (Apple, Google, TikTok…); riêng kho Apple, TikTok, Pinterest, Snap, Microsoft, X ra đời theo Luật Dịch vụ Kỹ thuật số của EU (DSA) nên chỉ phủ EU/EEA (27 nước EU + Na Uy, Iceland, Liechtenstein) cùng vài nước. “Không thấy” ≠ “không chạy”. Số công khai (lượt đánh giá, tải, xếp hạng) là số tại ngày đọc 03–04/11/2026, không phải số trong cửa sổ 13–31/10. Ngày theo UTC, kho chỉ ghi ngày.
> **Đã tự mở xem (agent chốt):** bảng icon + 3 ảnh quảng cáo Apple, danh sách 3 thẻ và trang chi tiết của kho Apple (04/11), trang Google Ads Transparency Center (miền getcolora.com “0 ads”; tên “Colora” “Showing 86 results”), trang TikTok Commercial Content Library (Germany + “Colora”: “Total ads: 0”), trang LinkedIn (“No results found”), trang Snap, bảng 6 pin Pinterest, trang chủ getcolora.com; đọc nguyên văn chính sách, cookies, app-ads.txt, ads.txt và mã nguồn trang chủ. Toàn bộ số đếm tính lại bằng `synthesis/_scripts/recompute_ads_other.py`; chi tiết ở `synthesis/digest_ads_other.json` (gọi tắt: digest).

### Kết luận kênh

**Trong 13–31/10/2026 không thấy hoạt động quảng cáo trả phí nào của Colora ngoài Meta (0 mục Colora có ngày trong cửa sổ).** Dấu vết ngoài Meta duy nhất là **3 quảng cáo Apple Ads ở Hà Lan, hiển thị 14–16/09/2026**, tức trước cửa sổ 27–29 ngày, vị trí “Search Results”, pháp nhân AF10 S.r.l. [T1, mức tin cao]. “Không thấy” chỉ ở **mức tin trung bình**: 9 nguồn công khai đều cho 0 và đều chứng minh được công cụ đang trả dữ liệu, nhưng kho Apple chỉ phủ tới 30/10 và các kho DSA không phủ Mỹ — cửa hàng có 255/502 lượt đánh giá (50,8%) — nơi chỉ Google và Top Ads của TikTok nhìn được, cả hai không thấy Colora [T1/T2]. Nguồn chính chủ cho thấy Colora vừa **bán** quảng cáo trong app (Google AdMob + Meta Audience Network) vừa đo cài đặt iOS bằng AppsFlyer có chuyển sự kiện cho Meta Ads; nhãn ngày chính sách vẫn 24/09 [T1].

### Mốc thời gian (UTC)

Không có mốc ngoài Meta nào của Colora nằm trong 13–31/10; bảng chỉ có mốc neo (trước cửa sổ) và ảnh chụp nguồn tại ngày đọc.

| Ngày UTC | Ai | Việc | Tầng | Tham chiếu |
|---|---|---|---|---|
| 07/08/2025 (suy từ mã id) | Chưa rõ | Kho quảng cáo X trả tài khoản tên hiển thị “Colora”, @getcolora; ngày tạo ≈ 07/08/2025 13:40Z suy từ mã id (T4); chủ tài khoản chưa xác minh | T2 | ads-05 |
| 14/09 (neo) | Colora | Quảng cáo Apple Ads 12a596b2 bắt đầu hiển thị ở Hà Lan (“Search Results”, “Icon + Asset Ad”); hiển thị cuối 16/09 (3 ngày) | T1 | ads-01 |
| 14/09 (neo) | Colora | Quảng cáo Apple Ads 1ccd3a77, Hà Lan, chỉ hiển thị 1 ngày (14/09) | T1 | ads-03 |
| 15/09 (neo) | Colora | Quảng cáo Apple Ads 8d66ec4d, Hà Lan, 15–16/09 (2 ngày); sau 16/09 kho không có hiển thị nào khác của Colora tới hết dữ liệu (30/10) | T1 | ads-02 |
| 24/09 (neo) | Colora | getcolora.com: chính sách quyền riêng tư và Điều khoản “Last updated: September 24, 2026”; nêu AppsFlyer → Meta Ads, AdMob + Meta Audience Network trong app | T1 | ao-v-01 (kiểm chứng) |
| 01/11 (sát biên; LOẠI) | Bên thứ ba | Kho Pinterest hiển thị 6 pin của nhà quảng cáo “colora” (hãng sơn colora.be, Bỉ) tới 01/11 — không phải app; ngày này không phải ngày kết thúc | T1 | ads-04 |
| 03/11 | Colora | Tệp app-ads.txt (Google AdMob + Meta), ads.txt, thẻ AdSense: phía bán quảng cáo | T1 | ao-v-02 (kiểm chứng) |
| 03/11 | Colora | Trang chủ không có thẻ/pixel (đoạn mã đo) quảng cáo; chỉ Fathom và Cloudflare Insights | T1 | ao-v-03 (kiểm chứng) |
| 03/11 | Bên thứ ba | AppGoblin: “9.3K installs”, “<$10K monthly revenue”, “No ad creatives found” | T3 | ads-06 |
| 03/11 | Bên thứ ba | mwm.ai: “10k+” tải, hạng “30+ Outside top 30”, 411 → 424 lượt đánh giá (03 → 04/11) | T3 | ads-07 |

Mốc sát biên (≤ 12 giờ): chỉ dòng Pinterest 01/11, đã loại khỏi thống kê Colora. Dòng “kiểm chứng” = mục agent thu thập bỏ sót, agent kiểm chứng bổ sung.

### Nội dung và thông điệp đáng kể

**Quảng cáo Apple Ads (14–16/09, Hà Lan; T1, đã xem ảnh và trang chi tiết).** Ba bản ghi dùng chung **một mẫu**: icon (chữ C trắng trên nền màu nước cầu vồng) + 3 ảnh chụp màn hình App Store; 3 ảnh và icon giống hệt từng điểm ảnh giữa các bản ghi. Phụ đề: “Cozy Pages, Real Marker Feel”. Mô tả ngắn: “Your creative time, anywhere you need it. Pick a cosy page and the day goes quiet. A new page to colour every day, drawn by a real artist.”

- Ảnh 1: “COSY DIGITAL COLOURING / Your creative break, anywhere. / Cosy pages that feel like real markers, right on your iPhone. No supplies, no mess.” — màn hình tô một trang phòng cozy (thỏ trắng đọc sách cạnh mèo, cửa sổ tròn), thanh công cụ và hàng màu.
- Ảnh 2: “NO SKILLS NEEDED / Feel like a real artist. / Every tool, from alcohol markers to tap to fill, is made to give you a work of art, not a headache.” — cảnh một chú gấu và một chú gấu mèo dưới cây táo, đã tô kín, nền tím tối.
- Ảnh 3: “TODAY'S PAGE / A fresh cosy page every day. / Open the app and today's page is waiting, with yesterday's still there.” — trang chủ app: thẻ “The Candle Workshop by Didi Plums” + nút “Color now”, “Premium pages — See all 31”, “Free pages — See all 20”; dưới tiêu đề từng trang có chữ nhỏ “Didi Plums”.

Nút “Get”, nhãn “In-App Purchases”; **không giá, không ưu đãi, không câu “Never AI”** (câu này có ở quảng cáo Meta, kênh ads_meta). Ngôn ngữ mặc định en-GB (“Colora: Adult Colouring Book”), 0 biến thể ngôn ngữ và 0 biến thể icon trong bản ghi; 4/4 trường tinh chỉnh đối tượng theo tuổi/giới/vị trí/loại khách = false [T2]. So với trang App Store đọc 03/11 (kênh ios): ảnh 1 và 3 cùng câu chữ (khác chính tả cosy/cozy, colouring/coloring); ảnh 2 đổi tiêu đề thành “JUST UNWIND / Color like a real artist. It's easy.”, câu phụ giữ nguyên. Số “31” và “20” giống hệt trên ảnh 03/11 nên là ảnh làm sẵn, không phải số thư viện theo ngày [T4].

**Chính sách quyền riêng tư (nguyên văn, đọc 04/11; T1).** “AppsFlyer — iOS installation attribution, campaign measurement and conversion reporting, including selected event postbacks to Meta Ads;” · “Google AdMob, Google User Messaging Platform, and Meta Audience Network — … measurement for sponsored content shown inside feed surfaces, on both iOS and Android (Meta Audience Network currently on iOS only);”. Trang cookies: “We do not use any analytics, advertising, or tracking cookies on these web pages.” Chính sách không nêu Apple Ads, TikTok, Snap, Pinterest, Google Ads — nhưng Apple Ads Hà Lan đã chạy 14–16/09 trước ngày cập nhật 24/09 (8 ngày), nên danh sách đối tác **không phải danh sách đủ các kênh mua** [T4]. Tệp app-ads.txt (danh sách bên được phép bán quảng cáo trong app) khai đúng 2 dòng: Google (pub-9680925885058728) và Meta (494529927589568); ads.txt khai 1 dòng Google [T1].

### So với 15–17/10

| Hạng mục | 15–17/10 | 03–04/11 | Nhãn · Tầng |
|---|---|---|---|
| Apple Ads (kho EU) | Nền chưa tra kho Apple; câu “Apple Search Ads/Google chưa kiểm được” (dòng 135, 242, 316) viết cho Lake | 3 quảng cáo Hà Lan 14–16/09; 0 hiển thị mới 17/09–30/10 | MỚI (phát hiện; sự kiện xảy ra trước 15/10) · DỪNG (cuối 16/09) · T1 |
| Google Ads Transparency Center | 13/10 và 17/10: không thấy nhà quảng cáo khớp | 56 truy vấn tên + 4 miền: 0 | LẶP LẠI · T1 |
| TikTok Commercial Content Library (EU+) | 13/10: không thấy | 33 vùng, 2 cửa sổ, 16 chuỗi truy vấn + 20 lượt kiểm chứng: 0 khớp danh tính | LẶP LẠI · T1/T2 |
| TikTok Top Ads (Mỹ) | 13–17/10: không thấy Colora; từ khoá “Colora” ra quảng cáo Colorado | “colora” 180 ngày: 54 kết quả, xem 36, 0 Colora | LẶP LẠI · T2 |
| LinkedIn, Snap, Pinterest, Microsoft, X, Reddit | Nền không tra | 0 quảng cáo app Colora; Pinterest “colora” = colora.be; X không diễn giải được; Reddit không thấy thư viện | MỚI (độ phủ, không phải hoạt động mới) · T1/T2 |
| Hạ tầng quảng cáo chính chủ | Nền không nhắc AppsFlyer, AdMob, app-ads.txt | AdMob + Meta Audience Network trong app; AppsFlyer → Meta Ads; web không pixel; nhãn ngày chính sách 24/09 | MỚI (bằng chứng; trước cửa sổ) · T1 |
| Phụ đề “Cozy Pages, Real Marker Feel” | Ghi nhận 17/10 (đề bài mục A) | Có trong bản ghi quảng cáo Apple từ 14/09 | MỚI (mốc sớm hơn; bản lưu của kho, không phải ảnh chụp trang cửa hàng) · T1 |

Thứ tự thời gian (T1 từng ngày; cách đọc T4): Apple Hà Lan bắt đầu 14/09, cùng ngày tạo Page Facebook “Colora” (kênh ads_meta), 4 ngày trước mã Meta sớm nhất 18/09 (Mỹ: 21/09 ở lần kéo 16/10). Chỉ là thứ tự; kho Apple không phủ Mỹ/Anh nên không kết luận Apple là kênh trả phí đầu tiên.

### Vắng mặt đã kiểm chứng

- **Apple Ads: không thấy gì ngoài 3 quảng cáo Hà Lan trong 365 ngày tới 30/10 ở 25 nước EU** [T1]. Tra theo App 6755427681 và Ume Labs 1853816863 → đúng 3; quét 25 nước × 2 loại = 50 truy vấn → chỉ Hà Lan; mục Colora mới nhất: hiển thị cuối 16/09; đối chứng độ mới (lọc 90 ngày): Hà Lan 105.792, Đức 183.649, Pháp 154.098 quảng cáo. Có thể bỏ sót: 31/10 (chưa phủ), 30/10 (có thể chưa đủ), Mỹ/Anh/Thụy Sĩ/Litva/Malta, app khác của AF10 do nhà phát triển khác.
- **Google Ads Transparency Center: không thấy nhà quảng cáo hay miền của app** [T1]. 56 truy vấn tên → 539 bản ghi nhà quảng cáo, 0 khớp danh tính; 4 miền (getcolora.com, www.getcolora.com, colora.app, didiplums.com) → 0 mẫu quảng cáo, toàn cầu và lọc Mỹ; đã mở ảnh 3 tên gần giống (Colora Limited, Colorasa corp, COLORACK LLC) và loại; đối chứng calm.com 40 mẫu/trang đầu (tổng báo 1.000). Có thể bỏ sót: tên pháp lý khác, quảng cáo cài đặt app không gắn miền, nhà quảng cáo chưa xác minh ngoài châu Âu.
- **TikTok Commercial Content Library (33 vùng, không Mỹ): 0 quảng cáo Colora/Ume Labs/AF10/getcolora cho 13/10–03/11 và 01/01–12/10** [T1/T2]. “Colora” ra 33 → 34 bản ghi (13–31/10: 17 bản ghi, 9 nhà quảng cáo), toàn chữ “colora” tiếng Ý/Rô-ma-ni hoặc hashtag; đối chứng Duolingo 425 (23–31/10). Có thể bỏ sót: quảng cáo Spark Ads (đẩy bài của nhà sáng tạo) mà chữ không chứa tên.
- **TikTok “Other commercial content”: không thấy username dạng Colora/Didi** — chỉ đúng theo username [T2]: 98/98 bản ghi đầu của truy vấn rỗng (4.023.242 bài) có trường tên thương hiệu (brand_names) rỗng và từ khoá thật (“coloring”, “ohuhu”) trả 0; bài trả phí của nhà sáng tạo khác nói về Colora không tìm được bằng ô này.
- **TikTok Top Ads (Mỹ + 11 nước): 0 Colora** [T2]. Mỹ 180 ngày: 54 kết quả, xem 36 (3 cách sắp xếp), 18 cần đăng nhập; “getcolora” 0; đối chứng “finch” 4 quảng cáo. Top Ads chỉ gồm quảng cáo hiệu quả cao do nhà quảng cáo cho phép hiển thị.
- **LinkedIn: 0** [T1]. “Colora” 13–31/10 = 205 quảng cáo (196 ở Mỹ) của “Colorado…”; “Colora app” = “No results found”; đối chứng Duolingo 2 quảng cáo.
- **Snap: 0** [T2]. 17 tên → 15 tên 0, 2 tên ra 35 quảng cáo của 8 tài khoản “Colorado…”; đối chứng Supercell, Spotify, King, Calm = 60 mỗi tên. Quảng cáo bị gỡ (“Rejected”) hiện “N/A” nên không tìm được theo tên.
- **Pinterest: 0 quảng cáo của app** [T1]. 30 nước → chỉ Bỉ (6 pin colora.be); “Colora App” 0 ở 30 nước; chỉ cửa sổ ≤ 31 ngày hợp lệ nên các tháng trước 13/10 chưa quét.
- **Microsoft (EU/EEA): 0** [T2]. Quảng cáo theo chữ “Colora” 13–31/10 = 132 quảng cáo/22 nhà quảng cáo, 0 trỏ tới app; “coloring app” 240, “colouring app” 240, “adult coloring book” 144.
- **X: “0” không có giá trị** [T2]. 5 handle × 27 nước EU = 0, nhưng kho không trả quảng cáo của nhà quảng cáo nào sau 11/2025 (Amazon DE 33 quảng cáo 06–11/2025, rồi 12 tháng liên tiếp bằng 0; 5 bộ × 18 tháng).
- **Reddit: chưa tìm thấy thư viện công khai** (15 URL + 6 truy vấn trợ giúp); không suy ra Colora có hay không chạy ở Reddit.
- **Web getcolora.com: không có thẻ quảng cáo** [T1]. Mã nguồn trang chủ 04/11: 0/12 mẫu thẻ (Meta, TikTok, Google Ads/Tag Manager, Snap, Pinterest, X, AppsFlyer, Adjust, Branch…); không loại trừ quảng cáo dẫn thẳng tới cửa hàng.

### Giới hạn và bản đồ năng lực

| Việc | Trạng thái | Ghi chú |
|---|---|---|
| Kho Apple (25 nước EU) | chạy được | Đường chính thức không lỗi qua ≈ 60 lệnh; giao diện “HTTP 429” sau ≈ 3 lệnh. Dữ liệu tới 30/10 (trễ 5 ngày); chỉ ngày/vị trí/định dạng/nước, không có lượt hiển thị hay chi tiêu |
| Apple Ads ngoài EU (Mỹ, Anh, Canada, Úc) | chặn-vì không có thư viện | “…in select European countries and regions.” |
| Google Ads Transparency Center | chạy được | Chỉ nhà quảng cáo đã xác minh (+ chưa xác minh ở châu Âu/Thổ Nhĩ Kỳ), tối đa 5 biến thể, trễ 48–72 giờ; không lọc được quảng cáo cài đặt app |
| TikTok Commercial Content Library | chạy được | “HTTP 421: system busy”, “HTTP 500” thoáng qua; không phủ Mỹ. Tab “Other commercial content”: một phần (chỉ khớp username) |
| TikTok Top Ads | một phần | Lệnh repo lần đầu: “Page.goto: Timeout 60000ms exceeded”, chạy lại được; sau trang đầu “code=40101 msg=no permission” (18/54) |
| LinkedIn, Snap, Microsoft | chạy được | Snap: “Too many requests” sau ≈ chục lệnh; Microsoft: trần 24 nhà quảng cáo mỗi lệnh |
| Pinterest | một phần | “HTTP 403: Invalid Resource Request”, “HTTP 429”; cửa sổ ≥ 61 ngày trả rỗng im lặng |
| X Ads Repository | một phần | Kho không có dữ liệu sau 11/2025; tệp CSV chính thức “HTTP 404” ×3; x.com/getcolora “HTTP 403” |
| Reddit | chặn-vì không tìm thấy thư viện | “Page not found” / chuyển về trang chủ (15 URL); chưa chứng minh là không tồn tại |
| Trang tổng hợp thương mại (BigSpy, PiPiAds, Minea, SocialPeta, Similarweb, Semrush, AppMagic) | chặn-vì đăng nhập/trả phí | “Bad gateway Error code 502”; “403 ERROR … Request blocked.”; “Log in to unlock” |
| Chi tiêu và tỷ trọng hiện diện quảng cáo theo mạng (Sensor Tower, AppTweak) | chưa-thử-vì bị cấm theo luật dự án | Đã quét CSV có sẵn ở Raw Data/Market Metrics (3.703 tệp): 0 tệp chi tiêu/mẫu quảng cáo của Colora (tệp nhắc “colora” là từ khoá ASO, theo tên tệp); sổ data-lake 0 dòng |
| Video quảng cáo ngoài Meta | chưa-thử-vì không có video | Mẫu quảng cáo Apple là ảnh tĩnh, đã xem |
| Meta Ad Library; hồ sơ X/YouTube/TikTok/IG của Colora | chưa-thử-vì thuộc kênh khác | — |

**Đã sửa so với bản thu thập (kiểm chứng 04/11):** (1) Pinterest “colora” là colora.be, không phải app; ngày “kết thúc 30/10” là ngày dữ liệu của kho (30/10 → 31/10 → 01/11 qua 3 lần đọc), ngày kết thúc thật chưa biết; (2) kho Apple phủ tới 30/10, không phải 29/10; (3) TikTok “Colora” là 33–34 bản ghi, không phải 9–21; (4) “Meta từ 21/09 theo báo cáo nền” → báo cáo nền ghi ≥ 18/09 (21/09 là ngày bắt đầu của 2 mã Mỹ ở lần kéo 16/10); (5) thêm 3 mục chính chủ bị bỏ sót (chính sách, app-ads.txt, web không pixel); (6) số “≈480” lượt đánh giá trong tóm tắt kiểm chứng không tái hiện được — dùng 255/502 từ tệp 03/11. Danh sách đủ ở `corrections_applied` của digest.

### Câu hỏi mở

- **Colora có chạy Apple Ads ở Mỹ, Anh, Canada, Úc, từ khi nào?** Thiếu: ngày, vị trí, định dạng quảng cáo Apple ngoài EU. Lấy từ: không có thư viện công khai; chỉ quan sát trực tiếp nhãn “Ad” khi tìm trên App Store từng nước (không có lịch sử); Sensor Tower/AppTweak bị cấm.
- **Có quảng cáo Apple nào ở EU trong 30–31/10 và sau đó?** Thiếu: bản ghi kho Apple cho ngày ≥ 30/10. Lấy từ: adrepository.apple.com, truy vấn lại App 6755427681 / Developer 1853816863 từ ≈ 05–06/11, khi kho có dữ liệu tới ≥ 31/10 (kho trễ 5 ngày).
- **Quảng cáo Hà Lan hiển thị tiếng Anh hay tiếng Hà Lan, và bộ ảnh có phải ảnh trang cửa hàng cùng ngày?** Thiếu: tên, phụ đề, ảnh trang App Store NL/GB ngày 14–16/09 (kho chỉ có bản en-GB; trang NL 03/11 đã có tên “Colora: Kleurboek Volwassenen”). Lấy từ: bản lưu Wayback (kho lưu trang web) của apps.apple.com/nl/app/id6755427681 và /gb/ (chưa thử vì thuộc kênh ios).
- **Colora có trả tiền cho nhà sáng tạo TikTok (Spark Ads, nhãn thương mại) không?** Thiếu: nhãn thương mại và tên thương hiệu của bài nhà sáng tạo; ô tìm chỉ khớp username. Lấy từ: danh sách username nhà sáng tạo trong digest tt_yt/earned → tra từng username ở library.tiktok.com.
- **@getcolora trên X có phải của app/AF10 S.r.l.?** Thiếu: bio, website, bài đầu của hồ sơ. Lấy từ: x.com/getcolora (403 khi không đăng nhập) hoặc đoạn trích công cụ tìm kiếm; chưa thử vì thuộc kênh mạng xã hội.
- **Lượt hiển thị và chi tiêu của 3 quảng cáo Apple?** Thiếu: lượt hiển thị và chi tiêu theo ngày. Lấy từ: không công khai; App Store Connect/Apple Search Ads của chính Colora (không truy cập).
- **Chính sách trước 24/09 liệt kê hạ tầng quảng cáo khác không?** Thiếu: bản /legal/privacy trước 24/09. Lấy từ: Wayback getcolora.com/legal/privacy (chưa thử ở kênh này).

### Điều đáng chú ý (T4, không phải khuyến nghị)

- **Đợt Apple ngắn, rồi Meta (T4).** 3 bản ghi cùng mẫu, tổng 3 ngày hiển thị, đứng trước Meta 4 ngày — phù hợp giả thuyết thử nhỏ trước khi mở Meta; cũng phù hợp với việc Apple Ads chạy rộng hơn ở nước kho không phủ. Chưa phân biệt được vì không có dữ liệu Mỹ/Anh.
- **Mẫu Apple dùng lại trang cửa hàng (T4).** Thông điệp “real markers”, “tap to fill”, “mỗi ngày một trang do nghệ sĩ thật vẽ” là lời của trang cửa hàng, không có góc “sợ làm hỏng trang” hay “Never AI” của loạt video Meta — phù hợp với việc kênh tìm kiếm dùng ảnh cửa hàng, kênh bảng tin dùng video; cũng phù hợp với việc chưa làm mẫu riêng cho Apple Ads.
- **Đo lường xoay quanh Meta nhưng không loại trừ kênh khác (T4).** AppsFlyer chuyển sự kiện cho Meta Ads và web không có pixel phù hợp với Meta là kênh mua được tối ưu theo sự kiện cài đặt; chính sách không nêu Apple Ads dù đã chạy, nên không dùng để loại trừ kênh khác.
- **Quy mô bên thứ ba chỉ là bậc độ lớn (T4).** AppGoblin “9.3K installs” và mwm.ai “10k+” thấp hơn lượt đánh giá của cửa hàng 27,1% (186 so với 255 ở Mỹ) và 18,1% (411 so với 502); cho biết app còn nhỏ nhưng không cho biết chi tiêu quảng cáo.
