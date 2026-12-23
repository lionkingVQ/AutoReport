"""Dựng items.csv (UTF-8 BOM) và result.json cho kênh "play" từ cùng một nguồn dữ liệu (tránh lệch giữa hai file).
Chỉ ghi nội dung đã kiểm ở các bước trước (xem notes.md). usage: python -I -X utf8 build_outputs.py
"""
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
REL = "products/AA/Audited/research/colora_comms_20261013_20261031/play"
MEDIA = "products/AA/scratchpad/colora-comms-20261103/media/play"
PAGE = "https://play.google.com/store/apps/details?id=app.getcolora.android&hl=en&gl=us"

HEADLINES = [
    "Không thấy bản phát hành Android nào trong 13–31/10/2026: trang Play đọc 03/11 vẫn ghi 'Updated on Sep 2, 2026' (2026-09-02T15:52:16Z), phiên bản 1.0.2, ghi chú 'Bug fixes and improvements.', trùng mốc 17/10 (T1 ngày hiển thị; T2 giờ và số phiên bản; chỉ một nguồn vì không lấy được lịch sử phiên bản bên thứ ba).",
    "10/10 trường listing có ở mốc 17/10 đều không đổi: 'Colora: Coloring Community', Ume Labs, nhóm tải 1K+, Contains ads, không IAP, SOCIAL, Teen, không điểm đánh giá (T1); mô tả và ảnh trước cửa sổ không có bản lưu (Wayback CDX 0 dòng, Common Crawl 404/504, archive.ph 404) nên không so được.",
    "Chỉ có 1 đánh giá công khai: 2026-10-17T05:53:30Z, 4 sao, bản 1.0.2, 0 thumbs-up, chưa được trả lời; quét 27 cặp ngôn ngữ/nước đều ra đúng 1 (T2). Play chưa hiển thị điểm trung bình; trường nhúng realInstalls = 2.601 trong nhóm '1K+' (T2, không có số cũ để so tăng trưởng).",
    "Listing Android định vị 'social app for color lovers': mô tả 1.903 ký tự và 8 ảnh dọc 1440×2560 nói về feed, hồ sơ Didi Plums, Buddy Coloring, thử thách tháng, Ohuhu Palette, kệ sách; 'free to use' kèm native ads, 'The Android version does not offer subscriptions or in-app purchases' (T1). Không có từ nào về tô trực tiếp, Premium, 'real', 'AI' hay 'never' như quảng cáo Meta (quét 0 lần xuất hiện; 'artists' chỉ xuất hiện trong 'Follow artists you love').",
    "Hồ sơ nhà phát hành trên Play: 'AF10 SRL', Viale Zara 133, 20159 Milano, Italy (T1), khớp seller iOS 'AF10 S.r.l.'; Ume Labs chỉ có 1 app trên Play; app Android 'Released on Aug 25, 2026' (T2); listing có bản địa hoá de/es/fr/ja/pt-BR (mô tả ngắn tiếng Việt), không biết ngày thêm.",
    "Lịch sử phiên bản bên thứ ba không lấy được: APKMirror 'No results found matching your query'; APKPure/AppBrain/APKFab bị Cloudflare 403/429; Aptoide 'Application ... not found'; apkcombo.com NXDOMAIN, apk.support và apkmonk không có địa chỉ DNS. Kết luận 'không có bản mới' dựa vào ngày 'Updated on' của chính Play.",
]

ITEMS = [
    {
        "id": "play-01", "date_utc": "2026-10-17T05:53:30Z", "in_window": True, "kind": "other", "url": PAGE,
        "summary": "Đánh giá công khai duy nhất của app Android trên Google Play: 4 sao, bản 1.0.2, 0 lượt hữu ích, chưa có trả lời của nhà phát hành. Người dùng khen việc đăng ảnh, kết nối nghệ sĩ, lấy cảm hứng; góp ý hashtag/link chưa bấm được và đề nghị mở rộng công cụ marker cồn sang bút chì màu/marker acrylic. Không nhắc quảng cáo hay chương trình ưu đãi. Đây là nội dung của người dùng, không phải bài đăng của Colora.",
        "text_seen": "I’d give this 5 1/2 stars if I could, but some features like the non-clickable hashtags and links still need a little work. Other than that, it’s a great way to post your photos, connect with fellow artists, and get inspired by different mediums! Only suggestions I have is maybe trying to expand the tools for alcohol markers to other mediums like Colored Pencils or Acrylic Markers.",
        "metrics": "4 sao; thumbs-up 0; trả lời của nhà phát hành: không; app_version 1.0.2 (đọc 03/11/2026, tuổi 17 ngày)",
        "mentions_colora": "indirect", "cta_offer": "", "tier": "T2",
        "evidence_paths": [f"{REL}/play_reviews_20261103.csv", f"{REL}/play_reviews_coverage_20261103.csv", f"{REL}/play_embedded_review_en_us.json"],
        "note": "Lấy từ endpoint đánh giá công khai và JSON nhúng ds:10 (có chữ, ngày, sao); văn bản không nêu tên 'Colora' nhưng gắn với trang app. Trang Play dựng lại bằng Chromium không hiển thị mục 'Ratings and reviews'. Không lưu tên/ảnh người viết.",
        "date_basis": "ngày đăng", "boundary_flag": False,
    },
    {
        "id": "play-02", "date_utc": "2026-11-03T07:30:44Z", "in_window": False, "kind": "profile_snapshot", "url": PAGE,
        "summary": "Trạng thái listing Google Play tại ngày đọc (sau cửa sổ), bản en-US: tên 'Colora: Coloring Community', nhà phát hành Ume Labs (pháp nhân hiển thị AF10 SRL, Viale Zara 133, 20159 Milano, Italy), 1K+ lượt tải, Contains ads, không IAP, SOCIAL, Teen (Users Interact), 'Updated on Sep 2, 2026', phiên bản 1.0.2, 'What’s new: Bug fixes and improvements.', không điểm đánh giá hiển thị, không video quảng bá. Mô tả định vị app xã hội cho người mê tô màu (feed, đăng ảnh trang đã tô, Buddy Coloring, thử thách tháng, tìm nghệ sĩ/sách, Ohuhu Palette); miễn phí kèm quảng cáo native, bản Android không thuê bao/IAP. Có bản địa hoá de/es/fr/ja/pt-BR (vi chỉ dịch mô tả ngắn). Data safety tự khai: chia sẻ 4 nhóm dữ liệu, thu thập 8 nhóm.",
        "text_seen": "Colora is the social app for color lovers. | Share coloring pages, find creators, join challenges, and build marker palettes. | Colora is free to use and includes clearly labeled native ads. The Android version does not offer subscriptions or in-app purchases. | Colora is not affiliated with, endorsed by, or sponsored by Ohuhu. | Updated on Sep 2, 2026 | Bug fixes and improvements.",
        "metrics": "1K+ Downloads (trường nhúng realInstalls=2601, không hiển thị trên giao diện); điểm/số đánh giá: không hiển thị; 1 đánh giá có chữ; Data safety: chia sẻ Device or other IDs, Location, App activity, App info and performance; thu thập thêm Messages, Photos and videos, Personal info, Contacts (đọc 03/11/2026)",
        "mentions_colora": "yes", "cta_offer": "Install (miễn phí, có quảng cáo native; Android không thuê bao/IAP); liên kết getcolora.com/legal/terms và /legal/privacy",
        "tier": "T1",
        "evidence_paths": [f"{REL}/play_page_snapshot_20261103.csv", f"{REL}/play_listing_text_en_us.txt", f"{REL}/play_data_safety_en_us_20261103.json",
                           f"{MEDIA}/shots/play_page_en_us_desktop.png", f"{MEDIA}/shots/play_page_en_us_mobile.png", f"{MEDIA}/raw/app.getcolora.android_en_us.page.txt", f"{REL}/fetch_log.csv"],
        "note": "Quan sát SAU cửa sổ (03/11), dùng làm bằng chứng phủ cho 13–31/10. Trang đã mở bằng Chromium và đọc; phiên bản, ngày phát hành, realInstalls, Data safety lấy từ JSON/trang phụ (T2). Không có bản lưu mô tả trước cửa sổ.",
        "date_basis": "ngày quan sát (đọc 03/11, sau cửa sổ)", "boundary_flag": False,
    },
    {
        "id": "play-03", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot", "url": PAGE,
        "summary": "Bộ hình listing hiện tại (đã mở xem từng ảnh): icon chữ C trắng trên nền màu nước cầu vồng; feature graphic 1024×500 chữ 'colora' kiểu màu nước; 8 ảnh chụp dọc 1440×2560 nền gradient, mỗi ảnh có tiêu đề lớn, dòng phụ và khung điện thoại Android: feed, hồ sơ Didi Plums, Buddy Coloring, thử thách tháng (Rainbow), Ohuhu Palette Generator, chọn màu thủ công, palette cộng đồng, kệ sách tô màu. Không có ảnh màn hình tô trực tiếp, không giá/ưu đãi, không ảnh mặt người. Cùng 8 ID ảnh ở cả 12 trang quốc gia (ảnh không bản địa hoá).",
        "text_seen": "SHARE THE COLOR — Share your favorite creations. — Post finished spreads in a feed built for color lovers, not everyone else. | MEET YOUR PEOPLE — Find color people to follow. — Profiles turn every post into a path to new artists, styles, and books worth chasing. | COLOR TOGETHER — Have more fun with your buddies. — Invite friends, track progress together, and stay motivated until the reveal. | STAY CONSISTENT — Jump into monthly prompts. — Challenges give every month a theme, a deadline, and a clean reason to finish one more page. | OHUHU MATCHING — Build a palette in seconds. — Generate ready-to-use marker combos before you put color on paper. | FULL CONTROL — Pick every shade by hand. — Browse by family, code, or set when you want total control over the final look. | FROM THE COMMUNITY — Save palettes worth keeping. — See the color combos other artists love, then keep the ones you want for later. | YOUR BOOKSHELF — Track all your coloring books. — Keep your coloring shelf organized, discover new books, and add the next ones to your wishlist.",
        "metrics": "8 ảnh 1440×2560; feature graphic 1024×500; icon 512×512; không video. Ảnh #2 và #8 hiển thị hồ sơ trong app của Didi Plums: '786 FOLLOWERS / 27 FOLLOWING / 1.1k LIKES' (thời điểm chụp ảnh không rõ)",
        "mentions_colora": "yes", "cta_offer": "Không có CTA, giá hay ưu đãi trên ảnh", "tier": "T1",
        "evidence_paths": [f"{MEDIA}/shots/contact_sheet.png", f"{MEDIA}/shots/feature_graphic.png", f"{MEDIA}/shots/icon.png",
                           f"{MEDIA}/shots/screenshot_01.png", f"{MEDIA}/shots/screenshot_08.png", f"{REL}/play_images_manifest.csv", f"{REL}/play_image_urls.json", f"{REL}/play_screenshots_ocr_20261103.csv"],
        "note": "Không có bản lưu để so từng điểm ảnh với trước cửa sổ (Wayback 0 bản; mốc 17/10 không lưu ảnh) nên không kết luận 'đổi/không đổi' về ảnh. ID ảnh play-lh lưu trong play_image_urls.json để so lần sau. Ảnh #1 có bài của một người dùng thường (không ghi tên).",
        "date_basis": "ngày quan sát (đọc 03/11, sau cửa sổ)", "boundary_flag": False,
    },
    {
        "id": "play-04", "date_utc": "2026-09-02T15:52:16Z", "in_window": False, "kind": "store_release", "url": PAGE,
        "summary": "Bản cập nhật Android mới nhất (mục neo trước cửa sổ): phiên bản 1.0.2, ghi chú 'Bug fixes and improvements.', yêu cầu Android 9 trở lên. Không có mốc cập nhật nào mới hơn tới 03/11 theo trang Play.",
        "text_seen": "Updated on Sep 2, 2026 | Bug fixes and improvements.",
        "metrics": "phiên bản 1.0.2 (JSON nhúng); tuổi so với đầu cửa sổ 13/10: 41 ngày; không đổi giữa mốc 17/10 và 03/11",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T1",
        "evidence_paths": [f"{REL}/play_page_snapshot_20261103.csv", f"{MEDIA}/shots/play_page_en_us_desktop.png",
                           "products/AA/Audited/research/gtm_us_coloring_20261017/store/play_us_snapshot_20261017.csv"],
        "note": "Ngày hiển thị 'Sep 2, 2026' và ghi chú là T1 (đã xem trang); giờ chính xác 15:52:16Z (epoch 1788364336), số phiên bản 1.0.2 và yêu cầu Android 9+ (API 28) là T2 (JSON nhúng).",
        "date_basis": "ngày cập nhật", "boundary_flag": False,
    },
    {
        "id": "play-05", "date_utc": "2026-08-25T21:10:27Z", "in_window": False, "kind": "store_release", "url": PAGE,
        "summary": "Ngày 'Released on' của app Android trên Google Play (lần đầu có mặt): 25/08/2026 (mục neo trước cửa sổ). Báo cáo nền ghi bản tin Didi 'Colora is now on Android' ngày 02/09 (không kiểm lại ở đây).",
        "text_seen": "Aug 25, 2026",
        "metrics": "epoch 1787692227 trong JSON nhúng; tuổi so với đầu cửa sổ: 49 ngày",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T2",
        "evidence_paths": [f"{REL}/play_page_snapshot_20261103.csv", f"{MEDIA}/raw/app.getcolora.android_en_us.page.txt"],
        "note": "Trường 'released' nằm trong hộp thoại 'About this app' (không mở), lấy từ JSON nhúng nên T2.",
        "date_basis": "ngày phát hành", "boundary_flag": False,
    },
]

ABSENCES = [
    {"claim": "Không thấy bản phát hành Android mới (bản production) nào trong 13–31/10/2026.",
     "proof": "Đọc 12 trang Play (hl/gl: en-US, en-GB, en-CA, en-AU, en-IN, de-DE, fr-FR, es-ES, es-MX, pt-BR, ja-JP, vi-VN) lúc 03/11 07:30–07:31Z: cả 12 đều ghi 'Updated on Sep 2, 2026' = 2026-09-02T15:52:16Z, phiên bản 1.0.2, 'Bug fixes and improvements.' (bản dịch tương ứng); mốc 17/10 (play_us_snapshot_20261017.csv) cũng 'Sep 2, 2026'. Có thể bỏ sót: ngày này chỉ phản ánh bản production, không thấy bản thử nghiệm kín/mở hay thay đổi chỉ ở listing; chỉ một nguồn vì không có lịch sử phiên bản bên thứ ba (xem blocked)."},
    {"claim": "Không thấy trường nào của listing đổi so với 17/10 (tên, nhà phát hành, nhóm lượt tải, điểm/số đánh giá, Updated on, nhãn quảng cáo, IAP, danh mục, độ tuổi).",
     "proof": "So 10 trường của play_us_snapshot_20261017.csv với trang đọc 03/11: 10/10 trùng ('Colora: Coloring Community', 'Ume Labs', '1K+', rating trống, rating_count trống, 'Sep 2, 2026', Contains ads=Y, IAP=N, SOCIAL, Teen). Có thể bỏ sót: mốc 17/10 không lưu mô tả, ảnh, feature graphic, What's new nên KHÔNG thể nói các phần này không đổi."},
    {"claim": "Không có bản lưu nào (Wayback Machine, Common Crawl, archive.today) của trang Play Colora để so với trước cửa sổ.",
     "proof": "Wayback CDX: khớp chính xác URL, tiền tố URL (gồm biến thể &hl=/&gl=), 9 biến thể URL thử tay (hl=en, hl=en_US, gl=us, slug Colora_Coloring_Community/Colora_Adult_Coloring_Book...), và tiền tố theo slug 'Colora_Coloring_Community' / 'Colora_Adult_Coloring_Book' / 'Colora_Coloring' có lọc 'getcolora' đều trả 0 dòng; availability API trả archived_snapshots rỗng (lần thủ công) rồi 429; Common Crawl CC-MAIN-2026-43 và -34: 404 'No Captures found', -39 và -30: 504; archive.ph/newest: 404. Có thể bỏ sót: bản lưu chưa kịp lập chỉ mục, URL có tham số khác, 2 chỉ mục Common Crawl lỗi 504."},
    {"claim": "Không thấy đánh giá công khai nào khác ngoài 1 đánh giá ngày 2026-10-17T05:53:30Z; không thấy điểm trung bình hiển thị.",
     "proof": "google-play-scraper reviews(): 27 cặp ngôn ngữ/nước × NEWEST (+ MOST_RELEVANT và RATING cho en-US), lọc sao 1–5 cho en-US → đúng 1 reviewId (4 sao); JSON nhúng ds:10 của 5 trang tiếng Anh chỉ 1 đánh giá; ld+json không có aggregateRating; khối điểm [1][2][51] vắng ở 12/12 trang (đối chứng: cùng khoá có mặt ở Colorfy, điểm 3,76, và Recolor, điểm 3,54, đọc cùng lúc nên không phải do đổi cấu trúc JSON); histogram [0,0,0,0,0]. Đánh giá mới nhất = 17/10. Có thể bỏ sót: đánh giá ngôn ngữ ngoài 27 cặp; xếp hạng chỉ-sao không kèm chữ không được endpoint trả; đánh giá bị Google lọc/ẩn."},
    {"claim": "Không thấy video quảng bá (promo video) trên listing Play.",
     "proof": "Khoá video [1][2][100] vắng ở 12/12 trang JSON (đối chứng: có mặt ở Colorfy và Recolor, đọc cùng lúc); trang en-US dựng lại bằng Chromium (desktop + mobile, 03/11) chỉ có ảnh trong thanh ảnh chụp. Có thể bỏ sót: video chỉ hiện ở thị trường khác ngoài 12 cặp đã kiểm."},
    {"claim": "Không thấy phản hồi của nhà phát hành cho đánh giá nào.",
     "proof": "Đánh giá duy nhất có replyContent/replyAt rỗng (CSV play_reviews_20261103.csv) và trường trả lời trong JSON nhúng rỗng. Có thể bỏ sót: mẫu n=1 nên không nói được thói quen trả lời."},
    {"claim": "Không thấy app Android nào khác của Ume Labs; tìm 'colora' hoặc 'colora coloring community' chỉ ra một app Colora.",
     "proof": "Trang nhà phát triển 'Ume Labs' (en-US) chứa đúng 1 gói app.getcolora.android; tìm kiếm Play en-US 15 kết quả mỗi truy vấn: kết quả #1 là 'Colora: Coloring Community — Ume Labs', 14 kết quả còn lại là app tô màu/tô theo số của hãng khác. Có thể bỏ sót: app ẩn hoặc theo vùng; thứ hạng tìm kiếm là tại thời điểm đọc (03/11)."},
    {"claim": "Không thấy thông điệp 'real artists / never AI / new page every day / screen like markers' (đã dùng trong quảng cáo Meta) trên listing Play; mô tả cũng không nhắc tô trực tiếp, Premium hay thuê bao ngoài câu 'does not offer subscriptions or in-app purchases'.",
     "proof": "Quét từ khoá (khớp cả dạng số nhiều) trên tiêu đề + mô tả ngắn + mô tả dài en-US (2.040 ký tự): 0 lần xuất hiện của 'digital', 'brush', 'canvas', 'premium', 'real', 'AI', 'never', 'daily', 'PDF', 'import', 'paper', 'screen'; 'artist' đúng 1 lần ('Follow artists you love'), 'subscri' đúng 1 lần (câu 'does not offer subscriptions or in-app purchases'). Đã đọc 8 tiêu đề ảnh chụp (OCR + mắt): ảnh #2 và #7 có 'artists' ('new artists', 'other artists love') nhưng không có 'real artists' hay 'AI'. Có thể bỏ sót: bản dịch de/es/fr/ja/pt chỉ đọc dòng về quảng cáo và Ohuhu, chưa quét từng từ."},
    {"claim": "Không thấy IAP hoặc thuê bao trên bản Android.",
     "proof": "Khoá IAP [1][2][19] vắng và giá = 0 ở 12/12 trang JSON (đối chứng: khoá [19] có mặt ở Colorfy và Recolor); trang en-US không có nhãn 'In-app purchases'; mô tả tự khai 'The Android version does not offer subscriptions or in-app purchases.' (có bản dịch ở de/es/fr/ja/pt). Có thể bỏ sót: đây là khai báo của nhà phát hành, chưa kiểm bằng cài app."},
]

BLOCKED = [
    {"what": "Lịch sử phiên bản Android theo ngày từ trang bên thứ ba (độc lập với ngày 'Updated on' của Play)",
     "tried": "APKMirror (tìm theo gói và theo tên); APKPure .com (requests + Playwright) và .net; APKFab (requests + Playwright); AppBrain (requests + Playwright, trang app và trang nhà phát triển); Uptodown (tìm + đoán slug); Aptoide (API search + getMeta); APKCombo, apk.support, apkmonk (requests, APKCombo thêm Playwright); AndroidRank; APKSum; gplay.app; SimilarWeb; nslookup trần cho 4 tên miền",
     "status": "blocked",
     "why": "Colora không có trong APKMirror/Aptoide; APKPure/AppBrain/APKFab dùng Cloudflare (không giải CAPTCHA); Uptodown/AndroidRank/APKSum không có trang; apkcombo.com không tồn tại (NXDOMAIN), apk.support và apkmonk không có địa chỉ DNS",
     "error_verbatim": "APKPure: HTTP 403 title 'Just a moment...' (requests và Playwright; .net cũng 403) | AppBrain: HTTP 429 rồi Playwright HTTP 403 'Just a moment...' | APKFab: requests HTTP 403 'Just a moment...'; Playwright mở được 'Search results for: app.getcolora.android' nhưng kết quả không có Colora (đầu danh sách 'Guide for Android Auto Maps App') | APKMirror: 'No results found matching your query' | Aptoide: \"Application 'package:app.getcolora.android' not found\" và \"total\":0 | Uptodown: '404 Not Found The resource could not be found.' | AndroidRank: HTTP 404 | APKSum: 'Error 404 - APKSum.com' | gplay.app: HTTP 200 nhưng chỉ 114 byte, không có thông tin app | SimilarWeb: HTTP 202 'enable javascript' | apkcombo.com: NameResolutionError(\"HTTPSConnection(host='apkcombo.com', port=443): Failed to resolve 'apkcombo.com' ([Errno 11001] getaddrinfo failed)\") và nslookup '*** dns.google can't find apkcombo.com: Non-existent domain' | Playwright: net::ERR_NAME_NOT_RESOLVED at https://apkcombo.com/app/app.getcolora.android"},
    {"what": "Bản lưu trang Play Colora trước cửa sổ (để so mô tả, ảnh, What's new)",
     "tried": "Wayback CDX (chính xác, tiền tố, theo slug), Wayback availability API, Common Crawl (4 chỉ mục gần nhất), archive.today",
     "status": "blocked",
     "why": "Không có bản lưu nào được lập chỉ mục; hai chỉ mục Common Crawl lỗi 504; availability API giới hạn tốc độ",
     "error_verbatim": "CDX: [] | Common Crawl: {\"message\": \"No Captures found for: play.google.com/store/apps/details?id=app.getcolora.android\"} và '<title>504 Gateway Time-out</title>' | availability: '429 Too Many Requests You have sent too many requests in a given amount of time.' | CDX prefix ban đầu: 'Internet Archive: Temporarily Offline' (HTTP 503) | archive.ph/newest: HTTP 404"},
    {"what": "So từng điểm ảnh của icon, feature graphic, 8 ảnh chụp với bản trước cửa sổ",
     "tried": "Wayback/Common Crawl/archive.today (không có bản lưu); mốc 17/10 (CSV chỉ chữ, không lưu ảnh); đọc header ảnh play-lh tìm Last-Modified",
     "status": "blocked",
     "why": "Không tồn tại bản lưu ảnh; máy chủ ảnh không trả Last-Modified (chỉ ETag \"v1\" và Date)",
     "error_verbatim": "Header ảnh: ETag: \"v1\", Cache-Control: public, max-age=86400, no-transform; không có Last-Modified"},
    {"what": "Số lượt tải chính xác, phân bố sao và số đánh giá chỉ-sao",
     "tried": "Trang Play 12 cặp hl/gl; google-play-scraper app() và reviews(); JSON nhúng",
     "status": "partial",
     "why": "Play chỉ hiển thị nhóm '1K+' và ẩn điểm khi ít đánh giá; trường nhúng realInstalls=2601 đọc được nhưng không hiển thị trên giao diện và Google không công bố ý nghĩa/độ chính xác",
     "error_verbatim": "score: null; ratings: null; histogram: [0, 0, 0, 0, 0]"},
    {"what": "Trang thử nghiệm mở (open beta) https://play.google.com/apps/testing/app.getcolora.android",
     "tried": "Một GET công khai (không đăng nhập)",
     "status": "not_tried",
     "why": "Chuyển hướng sang trang đăng nhập Google; luật đợt này cấm đăng nhập nên không biết có thử nghiệm mở hay không",
     "error_verbatim": "HTTP 302 -> 302 -> https://accounts.google.com/v3/signin/identifier?continue=https://play.google.com/apps/testing/app.getcolora.android ... title 'Sign in - Google Accounts'"},
    {"what": "Dữ liệu Play Console của Colora (cài đặt, đánh giá chi tiết), ước lượng tải/doanh thu và lịch sử hạng",
     "tried": "Quét .mcp.json và tools/; đọc tools/play-mcp/src/index.ts: máy chủ 'play-console' dùng GOOGLE_SERVICE_ACCOUNT_KEY với phạm vi androidpublisher và thùng GCS của nhà phát hành của team, nên chỉ đọc được app thuộc tài khoản của team; không có khoá nào của Colora",
     "status": "not_tried",
     "why": "Không có quyền truy cập dữ liệu của đối thủ; ước lượng tải/doanh thu và lịch sử hạng chỉ có ở AppTweak/Sensor Tower (cấm trong đợt này)",
     "error_verbatim": ""},
    {"what": "Ngày thêm các bản địa hoá của listing (de/es/fr/ja/pt-BR, vi mô tả ngắn)",
     "tried": "Đọc 12 trang quốc gia; dò bản lưu (xem trên)",
     "status": "blocked",
     "why": "Chỉ có trạng thái hiện tại; không có bản lưu hay lịch sử thay đổi listing công khai",
     "error_verbatim": "CDX: []"},
]

PROFILE_DELTAS = [
    {"what": "Ngày 'Updated on' của app Android", "baseline": "Sep 2, 2026 (đọc 17/10/2026)", "now": "Sep 2, 2026 = 2026-09-02T15:52:16Z, phiên bản 1.0.2 (đọc 03/11/2026): không đổi", "source": f"{REL}/play_page_snapshot_20261103.csv ; products/AA/Audited/research/gtm_us_coloring_20261017/store/play_us_snapshot_20261017.csv", "tier": "T1"},
    {"what": "Tên listing và nhà phát hành", "baseline": "'Colora: Coloring Community' / Ume Labs (17/10)", "now": "'Colora: Coloring Community' / Ume Labs; pháp nhân hiển thị 'AF10 SRL', Viale Zara 133, 20159 Milano, Italy (03/11): không đổi", "source": f"{REL}/play_page_snapshot_20261103.csv", "tier": "T1"},
    {"what": "Nhóm lượt tải", "baseline": "1K+ (17/10)", "now": "1K+ (1,000+; trường nhúng realInstalls=2601; 03/11): nhóm không đổi, không có số cũ để so", "source": f"{REL}/play_page_snapshot_20261103.csv", "tier": "T2"},
    {"what": "Điểm và số đánh giá", "baseline": "trống (không hiển thị điểm/số đánh giá, 17/10)", "now": "vẫn không hiển thị điểm; có 1 đánh giá có chữ đăng 2026-10-17T05:53:30Z (4 sao) khi đọc 03/11", "source": f"{REL}/play_reviews_20261103.csv", "tier": "T2"},
    {"what": "Nhãn quảng cáo, IAP, danh mục, độ tuổi", "baseline": "Contains ads=Y; IAP=N; SOCIAL; Teen (17/10)", "now": "Contains ads; không nhãn IAP, mô tả ghi không thuê bao/IAP; SOCIAL; Teen (Users Interact) (03/11): không đổi", "source": f"{REL}/play_page_snapshot_20261103.csv", "tier": "T1"},
]

FILES_WRITTEN = [
    f"{REL}/items.csv", f"{REL}/result.json", f"{REL}/notes.md",
    f"{REL}/play_page_snapshot_20261103.csv", f"{REL}/play_listing_text_en_us.txt",
    f"{REL}/play_listing_text_de_de.txt", f"{REL}/play_listing_text_es_es.txt", f"{REL}/play_listing_text_es_mx.txt",
    f"{REL}/play_listing_text_fr_fr.txt", f"{REL}/play_listing_text_ja_jp.txt", f"{REL}/play_listing_text_pt_br.txt", f"{REL}/play_listing_text_vi_vn.txt",
    f"{REL}/play_data_safety_en_us_20261103.json", f"{REL}/play_image_urls.json", f"{REL}/play_images_manifest.csv", f"{REL}/play_screenshots_ocr_20261103.csv",
    f"{REL}/play_reviews_20261103.csv", f"{REL}/play_reviews_coverage_20261103.csv", f"{REL}/play_embedded_review_en_us.json",
    f"{REL}/play_embedded_review_en_gb.json", f"{REL}/play_embedded_review_en_ca.json", f"{REL}/play_embedded_review_en_au.json", f"{REL}/play_embedded_review_en_in.json",
    f"{REL}/fetch_log.csv", f"{REL}/third_party_fetch_log.csv", f"{REL}/third_party_fetch_log2.csv", f"{REL}/playwright_third_party_log.csv",
    f"{REL}/archive_probe_result.json", f"{REL}/archive_probe_slug_result.json", f"{REL}/control_check_json_keys_20261103.json", f"{REL}/misc_checks_20261103.json",
    f"{REL}/_scripts/control_check_json_keys.py", f"{REL}/_scripts/misc_checks.py", f"{REL}/_scripts/redact_reviewer_pii.py", f"{REL}/_scripts/fetch_play_pages.py", f"{REL}/_scripts/rename_raw_pages.py", f"{REL}/_scripts/parse_play_pages.py", f"{REL}/_scripts/parse_data_safety.py",
    f"{REL}/_scripts/download_play_images.py", f"{REL}/_scripts/make_contact_sheet.py", f"{REL}/_scripts/ocr_play_screenshots.py", f"{REL}/_scripts/render_play_page.py",
    f"{REL}/_scripts/collect_play_reviews.py", f"{REL}/_scripts/archive_probe.py", f"{REL}/_scripts/fetch_third_party.py", f"{REL}/_scripts/playwright_third_party.py",
    f"{REL}/_scripts/build_outputs.py",
    f"{MEDIA}/raw/", f"{MEDIA}/shots/",
]

RESULT = {
    "channel": "play",
    "scopes_checked": [
        "Google Play, trang chi tiết app.getcolora.android, 12 cặp hl/gl: en-US, en-GB, en-CA, en-AU, en-IN, de-DE, fr-FR, es-ES, es-MX, pt-BR, ja-JP, vi-VN (tải 03/11 07:30Z; en-US còn mở bằng Chromium desktop + mobile và chụp trang)",
        "Google Play, trang Data safety (en-US)",
        "Google Play, trang nhà phát triển Ume Labs (en-US)",
        "Google Play, đánh giá công khai: 27 cặp ngôn ngữ/nước × NEWEST (+ MOST_RELEVANT, RATING cho en-US) và lọc sao 1–5 cho en-US",
        "Google Play, tìm kiếm 'colora' và 'colora coloring community' (en-US, 15 kết quả mỗi truy vấn)",
        "Hình listing hiện tại: icon, feature graphic, 8 ảnh chụp màn hình (đã tải và mở xem, OCR tiêu đề)",
        "Bản lưu: Wayback Machine (CDX, availability), Common Crawl (4 chỉ mục gần nhất), archive.today",
        "Bên thứ ba về phiên bản Android: APKMirror, APKPure (.com/.net), APKFab, AppBrain, Uptodown, Aptoide, APKCombo, apk.support, apkmonk, AndroidRank, APKSum, gplay.app, SimilarWeb",
        "getcolora.com: liên kết Play trên trang chủ, app-ads.txt, ads.txt",
    ],
    "coverage": {
        "method": "Tải trang Play công khai bằng requests (12 cặp hl/gl) rồi bóc JSON AF_initDataCallback (ds:5 chi tiết app, ds:10 đánh giá nhúng); mở thật trang en-US bằng Playwright Chromium (desktop + mobile) và chụp trang; tải và mở xem icon/feature graphic/8 ảnh chụp, OCR tiêu đề; đánh giá qua google-play-scraper (endpoint đánh giá công khai) 27 cặp ngôn ngữ/nước; trang Data safety và trang nhà phát triển; so với mốc 17/10 (play_us_snapshot_20261017.csv); dò bản lưu (Wayback CDX/availability, Common Crawl, archive.today) và 13 trang bên thứ ba về lịch sử phiên bản.",
        "listing_complete": False,
        "latest_item_date_seen": "2026-10-17T05:53:30Z (đánh giá, mục mới nhất trong cửa sổ); bản phát hành Android mới nhất 2026-09-02T15:52:16Z; ngày đọc 2026-11-03",
        "items_total_seen": len(ITEMS),
        "items_in_window": sum(1 for i in ITEMS if i["in_window"]),
        "limits": "Play không có dòng thời gian công khai: chỉ thấy trạng thái hiện tại và một ngày cập nhật gần nhất. Không thấy được: thay đổi chữ/ảnh của listing trong cửa sổ (không có bản lưu), bản thử nghiệm kín/mở, xếp hạng chỉ-sao, lượt tải chính xác (chỉ nhóm 1K+ và trường nhúng 2.601, T2). Endpoint đánh giá lọc theo ngôn ngữ (đã quét 27 cặp). Mô tả/ảnh ở mốc 17/10 không được lưu nên không so được.",
    },
    "items": [{k: v for k, v in it.items()} for it in ITEMS],
    "absences": ABSENCES,
    "blocked": BLOCKED,
    "headline": HEADLINES,
    "files_written": FILES_WRITTEN,
    "profile_deltas": PROFILE_DELTAS,
}

if __name__ == "__main__":
    # result.json
    (PLAY_DIR / "result.json").write_text(json.dumps(RESULT, ensure_ascii=False, indent=1), encoding="utf-8")
    # items.csv (UTF-8 có BOM), cột đúng theo yêu cầu
    cols = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
    with open(PLAY_DIR / "items.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for it in ITEMS:
            row = {c: it.get(c, "") for c in cols}
            row["in_window"] = "true" if it["in_window"] else "false"
            row["evidence_paths"] = "; ".join(it["evidence_paths"])
            row["note"] = f"{it['note']} [date_basis: {it['date_basis']}; boundary_flag: {str(it['boundary_flag']).lower()}]"
            w.writerow(row)
    print("items:", len(ITEMS), "in_window:", RESULT["coverage"]["items_in_window"], "| headline:", len(HEADLINES), "| absences:", len(ABSENCES), "| blocked:", len(BLOCKED))
