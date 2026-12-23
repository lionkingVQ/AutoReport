#!/usr/bin/env python3
"""Dựng items.csv (UTF-8 có BOM) và result.json cho nhóm kênh ads_other từ MỘT nguồn dữ liệu duy nhất (dict RESULT bên dưới),
để hai tệp luôn khớp nhau và khớp với cấu trúc trả về cho điều phối viên.

Chạy:  python build_outputs.py
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADS = HERE.parent
ROOT = HERE.parents[6]
REL = "products/AA/Audited/research/colora_comms_20261013_20261031/ads_other"
MEDIA = "products/AA/scratchpad/colora-comms-20261103/media/ads_other"

APPLE_ASSETS = [
    f"{REL}/_raw/apple_repo/colora_app_LAST_YEAR.json",
    f"{REL}/_raw/apple_repo/colora_app_LAST_90_DAYS.json",
    f"{MEDIA}/raw_png/apple_repo_sel_colora/2_selected.png",
    f"{MEDIA}/apple_repo/sheet_colora_apple_ad_assets.png",
]
APPLE_TEXT = ('Subtitle "Cozy Pages, Real Marker Feel"; mô tả ngắn "Your creative time, anywhere you need it. Pick a cosy page and the day goes quiet. '
              'A new page to colour every day, drawn by a real artist."; chữ trên 3 ảnh quảng cáo: (1) "COSY DIGITAL COLOURING / Your creative break, anywhere. / '
              'Cosy pages that feel like real markers, right on your iPhone. No supplies, no mess." (2) "NO SKILLS NEEDED / Feel like a real artist. / '
              'Every tool, from alcohol markers to tap to fill, is made to give you a work of art, not a headache." (3) "TODAY\'S PAGE / A fresh cosy page every day. / '
              'Open the app and today\'s page is waiting, with yesterday\'s still there." (ảnh 3 hiện giao diện app: thẻ "The Candle Workshop by Didi Plums", '
              'mục "Premium pages", "Free pages")')


def apple_item(i, ad_id, first, last, extra_note):
    return {
        "id": f"ads-0{i}", "date_utc": first, "in_window": False, "kind": "ad_other",
        "url": f"https://adrepository.apple.com/ad-repository-ads/{ad_id}",
        "summary": ("Quảng cáo Apple Ads trong kho quảng cáo EU của Apple (DSA Điều 39) cho ứng dụng 'Colora: Adult Colouring Book' (App ID 6755427681), "
                    "nhà phát triển Ume Labs, tên pháp lý AF10 S.r.l.; vị trí Search Results, định dạng 'Icon + Asset Ad', nước Hà Lan; "
                    f"hiển thị {first} → {last}, tức trước cửa sổ nghiên cứu. Hình quảng cáo = icon + 3 ảnh chụp màn hình App Store. {extra_note}"),
        "text_seen": APPLE_TEXT,
        "metrics": (f"First Impression {first}, Latest Impression {last}; không có số lượt hiển thị/chi tiêu công khai; audienceRefinement tuổi/giới tính/vị trí/loại khách = false; "
                    "Parameters: None (đọc 03/11/2026; dữ liệu kho tới 29/10/2026)"),
        "mentions_colora": "yes",
        "cta_offer": "Nút 'Get' (App Store, có 'In-App Purchases'); không có giá/ưu đãi trong quảng cáo",
        "tier": "T1",
        "evidence_paths": APPLE_ASSETS,
        "date_basis": f"ngày bắt đầu chạy (First Impression); hiển thị cuối {last}",
        "boundary_flag": False,
        "note": f"adId {ad_id}; neo trước cửa sổ ({first} cách 13/10 hơn 12 giờ). 3 bản ghi (adId khác nhau) có cùng nội dung hiển thị.",
    }


ITEMS = [
    apple_item(1, "12a596b25d202353aded7dca12dc2f72", "2026-09-14", "2026-09-16", "URL = trang chi tiết quảng cáo của kho (đã mở từ nút 'View Ad Details')."),
    apple_item(2, "8d66ec4d0b32a49d4f44f80696f38d5f", "2026-09-15", "2026-09-16", "URL theo cùng mẫu với ads-01 (chưa mở riêng)."),
    apple_item(3, "1ccd3a774fd24b567c91fd537d67d22d", "2026-09-14", "2026-09-14", "URL theo cùng mẫu với ads-01 (chưa mở riêng)."),
    {
        "id": "ads-04", "date_utc": "2026-10-30", "in_window": True, "kind": "ad_other",
        "url": "https://ads.pinterest.com/ads-repository/",
        "summary": ("LOẠI — trùng tên, KHÔNG phải app Colora: nhà quảng cáo tên 'colora' trong kho Pinterest = hãng sơn/tư vấn màu nội thất colora.be (Bỉ); "
                    "6 pin quảng cáo ở Bỉ, bắt đầu 08–09/12/2025, kết thúc 30/10/2026, tuổi 25-44, tiếng Hà Lan/Pháp ('Binnenkijken bij Hannelore en Tim', "
                    "'Regard intérieur chez Astrid et Dries', 'Woonverhaal van Veerle en Teun'); link đích colora.be."),
        "text_seen": "Stadshuis met karakter en warmte · Thuiskomen in een oase van licht en rust · Une maison de ville empreinte de caractère et de chaleur · Meer ruimte, licht en verbondenheid",
        "metrics": "6 pin (Pin ID 512143788902286394, …286344, …289180, …289170, …286326, …289191); quét 30 nước, cửa sổ 13–31/10/2026: chỉ Bỉ có kết quả (đọc 03/11/2026)",
        "mentions_colora": "no",
        "cta_offer": "Link colora.be/nl/woonverhaal/…, colora.be/fr/realisations-inspirantes/…; không giá/ưu đãi thấy trong thẻ",
        "tier": "T1",
        "evidence_paths": [f"{REL}/_raw/pinterest_repo/pins_colora_BE.json", f"{REL}/_raw/pinterest_repo/scan_colora.json",
                           f"{MEDIA}/pinterest/sheet_colora_BE.png"],
        "date_basis": "ngày hiển thị cuối (End date của kho); bắt đầu 2025-12-08/09",
        "boundary_flag": False,
        "note": "Giữ trong sổ để tránh nhầm tên; điều phối viên loại khỏi thống kê Colora (mentions_colora = no).",
    },
    {
        "id": "ads-05", "date_utc": "2025-08-07", "in_window": False, "kind": "profile_snapshot",
        "url": "https://ads.x.com/ads-repository (POST /ads-repository/api/user-search {\"screenName\":\"getcolora\"})",
        "summary": ("Dấu vết (lead, không thuộc nhóm quảng cáo): kho quảng cáo X trả tài khoản X tên hiển thị 'Colora', handle @getcolora, id 1953451227267649536 "
                    "(ngày tạo ≈ 07/08/2025 suy từ mã id kiểu snowflake, T4). Chưa xác minh là tài khoản của app (chỉ biết handle trùng phần 'getcolora' của getcolora.com và bundle app.getcolora.ios — T4). "
                    "Các handle khác tên 'Colora': @Coloraapp (id 1813585227085697024 ≈ 17/07/2024), @colora_official (id 1398639266419200003 ≈ 29/05/2021), @colora_app (id 2270608608, id cũ), "
                    "@Colora (id 21163198, id cũ, tài khoản cá nhân); @UmeLabs (id 1239269551361015809 ≈ 15/03/2020)."),
        "text_seen": "",
        "metrics": "Không đọc được số theo dõi/bài đăng (x.com trả HTTP 403 cho trình duyệt không đăng nhập; syndication trả 'Rate limit exceeded'). Đọc 03/11/2026.",
        "mentions_colora": "unknown",
        "cta_offer": "",
        "tier": "T2",
        "evidence_paths": [f"{REL}/_raw/x_repo/user_search.json"],
        "date_basis": "ngày quan sát đầu tiên là 2026-11-03; ngày ghi ở date_utc là ngày tạo tài khoản suy từ id (T4)",
        "boundary_flag": False,
        "note": "Chuyển cho agent kênh mạng xã hội kiểm lại nếu cần; nhóm ads_other chỉ ghi nhận sự tồn tại của handle.",
    },
    {
        "id": "ads-06", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
        "url": "https://appgoblin.info/apps/6755427681",
        "summary": ("Trang tổng hợp AppGoblin (T3, số ước lượng mô hình hoá): 'Colora: Adult Coloring Book' — 9.3K installs, 186 ratings, 2.8K monthly active users, "
                    "$<10K monthly revenue est. (IAP 77% · Ad 23%), installs tuần +2K, tháng +5.8K; SDK quét ngày 2026-10-12: 3 ad networks (Google, Facebook, AdMob). "
                    "Đây là SDK quảng cáo TRONG app (kiếm tiền), không phải bằng chứng Colora mua quảng cáo."),
        "text_seen": "Colora: Adult Coloring Book is a free, ad-supported, with in-app purchases iOS app in Lifestyle by Ume Labs. Released in Mar 2026 (7 months ago).",
        "metrics": "9.3K installs; 186 ratings; 2.8K MAU; <$10K/tháng (ước lượng); IAP 77%/Ad 23%; đọc 03/11/2026",
        "mentions_colora": "yes",
        "cta_offer": "",
        "tier": "T3",
        "evidence_paths": [f"{REL}/_raw/probe_appgoblin_colora/text.txt"],
        "date_basis": "ngày quan sát đầu tiên",
        "boundary_flag": False,
        "note": "Cảnh báo độ phủ: số ước lượng bên thứ ba, không kiểm được phương pháp; trang không liệt kê creative quảng cáo.",
    },
    {
        "id": "ads-07", "date_utc": "2026-11-03", "in_window": False, "kind": "profile_snapshot",
        "url": "https://mwm.ai/apps/colora-coloring-community/6755427681",
        "summary": ("Trang tổng hợp mwm.ai (MWM Intelligence, T3): 'Colora: Adult Coloring Book' — hạng hiện tại '30+ Outside top 30 · US Free · Lifestyle', DOWNLOADS '10k+', "
                    "USER RATING 4.7/5, TOTAL RATINGS 411; nhà phát hành hiển thị 'AF10 S.r.l.'. Không có dữ liệu quảng cáo."),
        "text_seen": "The app shatters the lonely hobby stereotype. It provides a vibrant hub, letting users color, share, and connect with a dedicated art community.",
        "metrics": "rank 30+ (US Free Lifestyle); downloads 10k+; rating 4.7; 411 ratings; đọc 03/11/2026",
        "mentions_colora": "yes",
        "cta_offer": "",
        "tier": "T3",
        "evidence_paths": [f"{REL}/_raw/probe_mwm_colora/text.txt"],
        "date_basis": "ngày quan sát đầu tiên",
        "boundary_flag": False,
        "note": "Cảnh báo độ phủ: số liệu thị trường bên thứ ba ('Updated daily'), không phải nguồn chính; mwm.ai thuộc MWM (nhà phát hành app tô màu khác).",
    },
]

RESULT = {
    "channel": "ads_other",
    "scopes_checked": [
        "Apple Ad Repository (adrepository.apple.com, DSA Điều 39; 25 nước EU; tra theo App ID 6755427681 và Developer ID 1853816863; 90 ngày/180 ngày/1 năm; đối chứng NL)",
        "Google Ads Transparency Center (toàn cầu; 55 truy vấn tên nhà quảng cáo + 1 đối chứng, miền getcolora.com/www.getcolora.com; đối chứng Calm.com, Inc. và calm.com; FAQ chính thức)",
        "TikTok Commercial Content Library — Ad Library (33 vùng EU/EEA+GB+CH+TR; tên + 10 câu quảng cáo; 2 cửa sổ 'Last shown date'; đối chứng Duolingo)",
        "TikTok Commercial Content Library — Other commercial content (username didiplums, colora_app, colora.app, getcolora, colora)",
        "TikTok Creative Center Top Ads (US 7/30/180 ngày + GB, CA, AU, DE, FR, IT, ES, BR, MX, JP, VN; đối chứng finch)",
        "LinkedIn Ad Library (accountOwner / keyword / payer; đối chứng Duolingo)",
        "Snap Ads Gallery (API adsapi.snapchat.com ads_library; 9 tên; đối chứng Supercell)",
        "Pinterest Ads Repository (30 nước; gợi ý tên + quét cửa sổ 13–31/10/2026)",
        "Microsoft Ad Library (Bing, EU/EEA; Advertisers + Ads theo chữ 'Colora')",
        "X Ads Repository (EU; user-search + ads-search 27 nước)",
        "Reddit (tìm thư viện công khai: 3 URL + tìm kiếm trang trợ giúp chính thức)",
        "Trang tổng hợp: BigSpy, PiPiAds, Minea, SocialPeta (chặn/đăng nhập), mwm.ai, AppGoblin (app-intel, không có creative quảng cáo)",
        "Tài liệu chính thức về phạm vi thư viện: Google (Help + FAQ), Apple (trang DSA + chính trang kho), Microsoft Learn, Snap, Pinterest, X",
    ],
    "coverage": {
        "method": ("Playwright Chromium + API công khai do chính từng thư viện dùng (không đăng nhập, không trả phí), truy vấn theo tên nhà quảng cáo / miền / chữ quảng cáo / mã app, "
                   "mỗi thư viện kèm đối chứng (nhà quảng cáo thật) để biết 'không thấy' có ý nghĩa; xem thật trang/ảnh (T1) khi có kết quả. Không dùng AppTweak/Sensor Tower."),
        "listing_complete": False,
        "latest_item_date_seen": "2026-09-16 (quảng cáo Colora mới nhất thấy được: Apple Ad Repository, Hà Lan); dữ liệu kho Apple chỉ tới 2026-10-29",
        "items_total_seen": 7,
        "items_in_window": 1,
        "limits": ("(1) Chỉ Google Ads Transparency Center (toàn cầu theo FAQ) và TikTok Creative Center (chỉ top ads) cho thấy được quảng cáo ở Mỹ (LinkedIn có bộ lọc Country, phạm vi chưa kiểm); các kho DSA khác (Apple, TikTok CCL, Pinterest, Snap, Microsoft, X) chỉ phủ EU/EEA và vài nước — "
                   "không có cách công khai xem quảng cáo trả phí của Colora ở Mỹ ngoài Meta. (2) Tìm theo tên/miền: nhà quảng cáo có thể đăng ký dưới tên pháp lý khác; quảng cáo cài đặt app (UAC) không gắn miền. "
                   "(3) Kho Apple trễ: dữ liệu tới 29/10, không phủ 30–31/10. (4) 1 mục in_window là trùng tên (colora.be), không phải Colora. (5) X: không có đối chứng dương nên kết quả 0 không diễn giải được."),
    },
    "items": [],
    "absences": [
        {
            "claim": "Không thấy quảng cáo Apple Ads của Colora hiển thị trong 13/10–29/10/2026 ở 25 nước EU (kho chỉ có 3 quảng cáo, đều ở Hà Lan 14–16/09/2026)",
            "proof": ("Tra theo App ID 6755427681 với dateRange LAST_90_DAYS (dữ liệu 2026-07-31→2026-10-29), LAST_180_DAYS (2026-05-02→2026-10-29), LAST_YEAR (2025-10-29→2026-10-29) và theo Developer ID 1853816863 (Ume Labs; 90 ngày và 1 năm), country=[] (cả 25 nước): cùng 3 quảng cáo, 0 quảng cáo khác, không app nào khác của Ume Labs. "
                      "Đối chứng: lọc nước NL, 90 ngày → 106.605 quảng cáo, trang 1 có hiển thị cuối 2026-10-29 (kho có dữ liệu sát ngày cuối). Có thể bỏ sót: 30–31/10 (kho trễ), mọi nước ngoài 25 nước EU (Mỹ, Anh, Thụy Sĩ…), quảng cáo ngoài vị trí App Store của Apple."),
        },
        {
            "claim": "Không thấy nhà quảng cáo hay miền của Colora trong Google Ads Transparency Center (không có quảng cáo Google/YouTube/Play của Colora trong cửa sổ)",
            "proof": ("56 truy vấn SearchSuggestions (26 biến thể Colora/getcolora/colora.app, 10 Ume Labs/Ume, 9 AF10, 9 Didi Plums/Plums/Ohuhu/The Bright Agency, 1 'Cozy Pages', 1 đối chứng Calm.com, Inc.; 40–100 nhà quảng cáo/truy vấn): chỉ ra các nhà quảng cáo tên 'Colorado…', Colorauto, Colorama AB… (trang kết quả 'Showing 86 results for Colora'); "
                      "SearchCreatives theo miền getcolora.com và www.getcolora.com → 0 creative. Đối chứng cùng cách gọi: Calm.com, Inc. (US) 120 creative/3 trang, hiển thị cuối 2026-11-03; miền calm.com 80 creative. "
                      "Ba nhà quảng cáo tên gần giống đã mở xem ảnh và loại: Colora Limited (GB; thảm cầu nguyện, hiển thị cuối 2026-04-09), Colorasa corp (US; in ấn, 2026-07-01), COLORACK LLC (US; giá phông nền Amazon, 2026-02-18). "
                      "Có thể bỏ sót: tên pháp lý khác với các tên đã thử; nhà quảng cáo chưa xác minh danh tính ngoài châu Âu/Thổ Nhĩ Kỳ (FAQ chính thức); quảng cáo app (UAC) không gắn miền; chỉ hiển thị tối đa 5 biến thể/quảng cáo; trễ 48–72 giờ."),
        },
        {
            "claim": "Không thấy quảng cáo TikTok của Colora/Ume Labs/AF10 trong TikTok Commercial Content Library (EU/EEA+GB+CH+TR) cho 13/10–03/11/2026 và 01/01–12/10/2026",
            "proof": ("Tab Ad Library, region=all (33 vùng), ad_status=0 (mọi trạng thái), 'Last shown date' hai cửa sổ (A: 13/10–03/11; B: 01/01–12/10): 'getcolora' 0/0, 'colora.app' 0/0, 'AF10' 0 (A) và 5 (B; toàn quảng cáo máy gặt Case IH AF10), "
                      "'Colora' 9–21 kết quả (A) và 264 lấy được (B) đều là từ 'colora' trong tiếng Ý/Rô-ma-ni (động từ tô màu) hoặc hashtag, 'Ume Labs' 380 (A)/48 (B) kết quả mờ không khớp tên; 10 câu quảng cáo/mô tả Colora đã biết → không bản ghi nào mang tên Colora/Didi Plums/Ume Labs "
                      "(các khớp chữ là quảng cáo khác: 'Replace doomscrolling…' của Brainstash, 'Become a real artist with AR Drawing app' của META GAME, bút Ohuhu của nhà sáng tạo). "
                      "Gợi ý nhà quảng cáo: 'Colora' → COLORADO LIGHTING, COLORADO TOW BOYZ, COLORAID SERVICES, COLORARPAIA, Colorado L imited Liability Company; 'Ume Labs'/'getcolora'/'AF10 S.r.l.' → rỗng. Đối chứng: Duolingo trần 5.000 kết quả. "
                      "Có thể bỏ sót: thư viện không phủ Mỹ; quảng cáo Spark/creator mà chữ không chứa tên; tìm mờ không đảm bảo hết."),
        },
        {
            "claim": "Không thấy nội dung thương mại do nhà sáng tạo đánh dấu liên quan Colora trong TikTok Commercial Content Library (tab Other commercial content)",
            "proof": ("Tìm theo username 'didiplums', 'colora_app', 'colora.app', 'getcolora', 'Colora', 'colora' ở mọi nước, hai cửa sổ ngày đăng: 0 kết quả mỗi lần. Đối chứng cùng điểm cuối: truy vấn rỗng 4.525.300 bài trong 13/10–03/11; một username có thật → 32 bài. "
                      "Có thể bỏ sót: ô tìm chỉ theo username người sáng tạo; người sáng tạo ngoài các nước phủ hoặc không bật nhãn thương mại."),
        },
        {
            "claim": "Không thấy quảng cáo của Colora trong TikTok Creative Center Top Ads (Mỹ và 11 nước khác)",
            "proof": ("Từ khoá 'colora' ở US 7/30/180 ngày + GB, CA, AU, DE, FR, IT, ES, BR, MX, JP, VN: toàn 'Colorado Media School', 'Colorado QuitLine', mỹ phẩm… US/180 ngày báo total_count 54, xem được 36 quảng cáo duy nhất bằng 3 cách sắp xếp (For You, Reach, CTR): 0 là Colora; "
                      "'getcolora' 0; đối chứng 'finch' trả 4 quảng cáo gồm Finch: Self-Care Pet. Có thể bỏ sót: 18/54 kết quả cần đăng nhập (replay API trả code 40101 'no permission'); Top Ads chỉ là danh sách quảng cáo hiệu quả cao do nhà quảng cáo cho phép hiển thị, không phải toàn bộ."),
        },
        {
            "claim": "Không thấy quảng cáo của Colora trong LinkedIn Ad Library",
            "proof": ("accountOwner='Colora' → 1.521 quảng cáo của 'Colorado School of Public Health/Mines'; 'Colora app', 'Ume Labs', 'AF10', 'AF10 S.r.l.' → 'No results found'; keyword 'Colora' → 59 quảng cáo của nhà quảng cáo khác (Galen-N, Rippling, PromptArmor…); payer 'AF10'/'Ume Labs' → không kết quả. "
                      "Đối chứng: accountOwner='Duolingo' → 29 quảng cáo. Có thể bỏ sót: tên đăng ký khác; LinkedIn là kênh B2B nên khả năng thấp (T4)."),
        },
        {
            "claim": "Không thấy quảng cáo của Colora trong Snap Ads Gallery",
            "proof": ("API ads_library (paying_advertiser_name): 'Colora' → 35 quảng cáo của các tài khoản 'Colorado…' (Alliance for Sustainable Colorado, Chem-Dry of Colorado Springs…); 'Colora App', 'Colora: Adult Coloring Book', 'Ume Labs', 'AF10', 'AF10 S.r.l.', 'AF10 SRL', 'Didi Plums' → 0. "
                      "Đối chứng: 'Supercell' → 10 quảng cáo (Brawl Stars, Clash Royale iOS, Clash of Clans UTC). Có thể bỏ sót: kho chỉ phủ EU 'và các khu vực khác' trong 12 tháng; tìm theo tên nhà trả tiền, phải đúng chính tả."),
        },
        {
            "claim": "Không thấy quảng cáo của app Colora trong Pinterest Ads Repository và Microsoft Ad Library",
            "proof": ("Pinterest: gợi ý 'Colora' ra 46 tên (có 'colora' = colora.be, đã xem ảnh/loại), 'Colora App', 'Ume Labs', 'AF10', 'AF10 S.r.l.', 'getcolora', 'Didi Plums' → rỗng; quét 'colora' 30 nước cửa sổ 13–31/10/2026: chỉ Bỉ (colora.be). "
                      "Lưu ý: API trả rỗng cho cửa sổ ≥ ~92 ngày (đối chứng Temu.France: 5 và 31 ngày → 24 quảng cáo; 92 ngày và 12 tháng → 0) nên chỉ dùng cửa sổ hẹp. "
                      "Microsoft: Advertisers 'Colora' → 28 nhà quảng cáo (Colorauto, Colorama, 'Colorado …'), 'Ume Labs'/'AF10'/'getcolora' → 0; Ads theo chữ 'Colora' 13–31/10 → 132 quảng cáo/22 nhà quảng cáo và 01/01–12/10 → 408/36, không có quảng cáo nào trỏ tới getcolora/6755427681 (chủ yếu động từ tiếng Ý 'colora'; một quảng cáo cài đặt Happy Color của Roomatic Marketing LTD). "
                      "Có thể bỏ sót: phủ EU/EEA; Pinterest chỉ cửa sổ 13–31/10 được quét đủ 30 nước."),
        },
    ],
    "blocked": [
        {
            "what": "TikTok Creative Center Top Ads qua công cụ repo (competitor_ads_library_pull.py --tiktok 'colora:US' --must-match '(?i)colora' --label colora-20261103)",
            "tried": "(1) Chạy nguyên lệnh được giao → 0 dòng manifest vì lỗi tải trang (KHÔNG phải 0 quảng cáo); (2) viết lại bằng Playwright 'domcontentloaded' + gõ từ khoá + bắt JSON /top_ads/v2/list → chạy được (US 7/30/180 + 11 nước, đối chứng finch có kết quả).",
            "status": "partial",
            "why": "Script repo chờ 'networkidle' nên treo ở trang Creative Center; bản tự dựng thay thế.",
            "error_verbatim": "Page.goto: Timeout 60000ms exceeded. Call log: - navigating to \"https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en?period=180&region=US\", waiting until \"networkidle\"",
        },
        {
            "what": "TikTok Creative Center Top Ads — phần kết quả còn lại (18/54 cho 'colora' US 180 ngày) và phân trang",
            "tried": "(1) Replay API /top_ads/v2/list page=1..4 bằng fetch trong trang; (2) bấm 3 thẻ sắp xếp (For You/Reach/CTR) để lấy 3 trang đầu khác nhau → hợp nhất 36 ID.",
            "status": "blocked",
            "why": "Trang ghi 'Log in to access all Top Ads and more' — phần còn lại cần tài khoản; không đăng nhập theo luật.",
            "error_verbatim": "code=40101 msg=no permission (mọi page 1–4 khi gọi lại API bằng fetch)",
        },
        {
            "what": "TikTok Commercial Content Library — gọi API /api/v1/search trực tiếp",
            "tried": "(1) fetch trong trang không kèm tiêu đề x-ccl-str; (2) mở đúng URL kết quả để trang tự gọi; (3) bắt tiêu đề x-ccl-str do trang gửi rồi tái dùng trong fetch → chạy được, phân trang 12 bản ghi/trang.",
            "status": "partial",
            "why": "Máy chủ đòi tiêu đề x-ccl-str do trang sinh; thỉnh thoảng HTTP 500 rồi thành công khi thử lại. Thư viện không phủ Mỹ (33 vùng EU/EEA+GB+CH+TR).",
            "error_verbatim": "HTTP 421: system busy · Internal Server Error (HTTP 500, thoáng qua)",
        },
        {
            "what": "Apple Ad Repository — phủ địa lý và độ mới",
            "tried": "(1) GraphQL /graphql từ trong trang; (2) giãn nhịp 7 giây/lệnh sau khi bị chặn; (3) đối chứng lọc nước NL.",
            "status": "partial",
            "why": "Kho chỉ có 25 nước EU (không Mỹ, Anh, Thụy Sĩ; thiếu Litva, Malta), dữ liệu tới 2026-10-29, chỉ ngày/vị trí/định dạng/nước, không có số hiển thị/chi tiêu. Bị giới hạn tốc độ sau ~3 lệnh liên tiếp.",
            "error_verbatim": "HTTP 429 (phản hồi là trang HTML 'Ad Repository' thay vì JSON)",
        },
        {
            "what": "Pinterest Ads Repository — truy vấn khoảng ngày rộng và gọi API thiếu tiêu đề",
            "tried": "(1) fetch không có tiêu đề x-pinterest-pws-handler/x-app-version; (2) quét 12 tháng; (3) sửa tiêu đề + mã hoá URL đúng như trang, dùng cửa sổ ≤ 31 ngày, kiểm bằng đối chứng Temu.France.",
            "status": "partial",
            "why": "Cửa sổ ≥ ~92 ngày trả rỗng im lặng (phát hiện nhờ đối chứng) → lần quét 12 tháng cho kết quả 0 là vô giá trị và đã bỏ; chỉ cửa sổ 13–31/10/2026 được quét đủ 30 nước; các cửa sổ trước đó dừng sau Bỉ.",
            "error_verbatim": "HTTP 403: Invalid Resource Request · HTTP 429: {\"resource_response\":{\"error\":{\"status\":\"failure\",\"http_status\":429,\"code\":8,\"message\":\"You have exceeded your … (bị cắt ở 120 ký tự)",
        },
        {
            "what": "X Ads Repository (EU)",
            "tried": "(1) user-search tìm handle; (2) ads-search 27 nước cho 6 handle liên quan Colora + Ume Labs, 2 cửa sổ; (3) đối chứng 8 nhà quảng cáo lớn (amazon, AmazonDE, Booking, Spotify, SamsungMobile, McDonalds, Netflix, duolingo; 27/10–03/11, 1–5 nước); (4) tải 'Commercial Communications CSV'; (5) mở x.com/getcolora; (6) endpoint syndication.",
            "status": "partial",
            "why": "API chạy (HTTP 200) nhưng mọi đối chứng đều trả 0 quảng cáo → kết quả 0 cho Colora không diễn giải được; CSV chết; trang hồ sơ bị chặn.",
            "error_verbatim": "CSV: HTTP 404 · ads-search: HTTP 503 (duolingo, UmeLabs lần đầu) · x.com/getcolora: HTTP 403 · syndication: Rate limit exceeded",
        },
        {
            "what": "Reddit — thư viện quảng cáo công khai theo nhà quảng cáo",
            "tried": "(1) ads.reddit.com/library; (2) reddit.com/political-ads/; (3) adstransparency.reddit.com; (4) tìm trong trang trợ giúp chính thức (reddithelp.com): chỉ có chính sách quảng cáo và báo cáo quảng cáo.",
            "status": "blocked",
            "why": "Không tìm thấy thư viện công khai có tìm theo nhà quảng cáo thương mại; các URL chuyển về trang giới thiệu hoặc 'Page not found'. (Không suy diễn Colora có/không chạy trên Reddit.)",
            "error_verbatim": "reddit.com/political-ads/ → 'Page not found'; ads.reddit.com/library → chuyển về www.business.reddit.com; adstransparency.reddit.com → chuyển về trang chủ reddit.com",
        },
        {
            "what": "Trang tổng hợp quảng cáo thương mại (BigSpy, PiPiAds, Minea, SocialPeta)",
            "tried": "(1) BigSpy: URL tìm kiếm + trang chủ; (2) PiPiAds, Minea, SocialPeta: mở trang chủ/ứng dụng không đăng nhập.",
            "status": "blocked",
            "why": "Tìm kiếm cần đăng ký/đăng nhập hoặc trả phí (BigSpy chỉ có 'Try For Free', không có ô tìm; PiPiAds/Minea 'Login Sign Up'); không dùng tài khoản. Sensor Tower/AppTweak bị cấm theo luật dự án.",
            "error_verbatim": "BigSpy: 'Bad gateway Error code 502' (lần đầu, qua Cloudflare)",
        },
        {
            "what": "Apple Search Ads ngoài EU và Google UAC như một 'thư viện riêng'",
            "tried": "Đọc trang DSA của Apple, chính trang kho Apple, FAQ chính thức của Google Ads Transparency Center, trang trợ giúp Google Ads/Policy.",
            "status": "blocked",
            "why": "Apple chỉ có kho EU (25 nước); không thấy thư viện cho Mỹ/Anh. Google không có thư viện UAC riêng: quảng cáo app của nhà quảng cáo đã xác minh (Search, Play, Maps, Shopping, YouTube) nằm trong Ads Transparency Center, không lọc được theo loại chiến dịch. Không suy diễn Colora có/không chạy ở thị trường không có kho.",
            "error_verbatim": "Apple: 'Search and view Apple-delivered ads on the App Store in select European countries and regions.' · Google FAQ: 'We include ads from verified advertisers served across Search, Play, Maps, Shopping, and YouTube for one year from the date the ad was last displayed. We also include ads served from unverified advertisers in Europe and Türkiye.'",
        },
        {
            "what": "Tải video quảng cáo + digest (khung hình, OCR, lời thoại)",
            "tried": "Chưa thử (không có video quảng cáo nào của Colora để tải).",
            "status": "not_tried",
            "why": "Các thư viện của nhóm này không trả quảng cáo video của Colora; creative Apple Ads là ảnh tĩnh (icon + 3 ảnh chụp màn hình) đã được mở xem trực tiếp (T1).",
            "error_verbatim": "",
        },
        {
            "what": "Ad intelligence của Sensor Tower / AppTweak (chi tiêu, share of voice theo mạng)",
            "tried": "Chưa thử.",
            "status": "not_tried",
            "why": "Bị cấm theo luật dự án (không gọi API/phiên web của hai nguồn này); CSV đã có sẵn trong Raw Data/Market Metrics không thuộc nhóm kênh này.",
            "error_verbatim": "",
        },
        {
            "what": "Snap Ads Gallery — giới hạn tốc độ",
            "tried": "Gọi API ads_library nhiều tên liên tiếp; giãn nhịp.",
            "status": "partial",
            "why": "HTTP 429 sau khoảng chục lệnh liên tiếp; các tên chính đã chạy xong trước khi bị giới hạn (đối chứng Supercell dương).",
            "error_verbatim": "{\"request_status\":\"ERROR\",…,\"debug_message\":\"Too many requests\",\"display_message\":\"We're sorry, but the request cannot be processed\",\"error_code\":\"E10… (bị cắt)",
        },
    ],
    "headline": [
        "[T1] Kho quảng cáo EU của Apple (25 nước) có 3 quảng cáo Apple Ads của Colora (App 6755427681, pháp nhân AF10 S.r.l., vị trí Search Results, chỉ Hà Lan), hiển thị 14–16/09/2026; trong 365 ngày tới dữ liệu 29/10 kho không có quảng cáo Colora nào khác, nên 13–29/10 không thấy hiển thị ở EU.",
        "[T1] Google Ads Transparency Center: 55 truy vấn tên (Colora, Ume Labs, AF10, Didi Plums…) + 1 đối chứng và miền getcolora.com không ra nhà quảng cáo hay quảng cáo nào của Colora (đối chứng Calm.com, Inc.: 120 creative, hiển thị cuối 03/11); đây là 'không thấy', không phải 'không chạy' (UAC không gắn miền, tên pháp lý có thể khác).",
        "[T1] TikTok Commercial Content Library (33 vùng EU/EEA+GB+CH+TR) 0 quảng cáo Colora/Ume Labs/AF10/getcolora cho 13/10–03/11 và 01/01–12/10 (đối chứng Duolingo trần 5.000); Top Ads Creative Center: 36/54 kết quả 'colora' (US, 180 ngày) đều không phải Colora, 18 kết quả còn lại cần đăng nhập.",
        "[T1] LinkedIn Ad Library, Snap Ads Gallery, Pinterest Ads Repository, Microsoft Ad Library: không có quảng cáo của Colora; Pinterest có nhà quảng cáo 'colora' = colora.be (6 quảng cáo ở Bỉ, 08/12/2025–30/10/2026, hãng sơn/nội thất) — trùng tên, đã loại.",
        "[T2] Kho quảng cáo X không diễn giải được (CSV 404; 8 nhà quảng cáo đối chứng đều 0); tìm thấy tài khoản X tên 'Colora' @getcolora (id 1953451227267649536, ≈07/08/2025) chưa xác minh thuộc app (T4).",
        "Hiệu chỉnh tiền đề của đề bài: Apple Ads CÓ kho công khai (chỉ EU) và quảng cáo app trên Play/YouTube/Search nằm trong Google Ads Transparency Center; riêng Mỹ (thị trường có quảng cáo Meta từ 21/09 theo báo cáo nền) không có thư viện công khai nào kiểm được cho Apple/TikTok/Pinterest/Snap/Microsoft/X.",
    ],
    "profile_deltas": [
        {
            "what": "Google Ads Transparency Center — nhà quảng cáo khớp Colora",
            "baseline": "17/10/2026: 'Không tìm thấy nhà quảng cáo khớp cho … Colora …' (đọc 12 nhà quảng cáo khác ở cấp nhà phát hành)",
            "now": "03/11/2026: không có (55 truy vấn tên + 1 đối chứng + 2 miền; Colora Limited/Colorasa/COLORACK đã mở xem, không liên quan)",
            "source": "products/AA/Audited/research/gtm_us_coloring_20261017/paid/notes.md (mục 0 điểm 7) · products/AA/Audited/research/colora_comms_20261013_20261031/ads_other/_raw/gat_suggestions.json",
            "tier": "T1",
        },
        {
            "what": "Apple Ads (kho EU) — quảng cáo của Colora",
            "baseline": "Báo cáo 17/10: 'Apple Search Ads/App campaign không có thư viện' (dòng 316); báo cáo 15/10: 'Apple Search Ads/Google chưa kiểm được' (dòng 135, 242) — chưa có dữ liệu quảng cáo Apple của Colora",
            "now": "3 quảng cáo trong kho EU của Apple, Hà Lan, Search Results, 14–16/09/2026; không có quảng cáo mới 17/09–29/10",
            "source": "products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md (dòng 316) · products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261015_comms-lake-pigment-colora-colorpop_2026-04_2026-10.md (dòng 135, 242) · products/AA/Audited/research/colora_comms_20261013_20261031/ads_other/_raw/apple_repo/colora_app_LAST_YEAR.json",
            "tier": "T1",
        },
        {
            "what": "TikTok Creative Center Top Ads (Mỹ) — Colora",
            "baseline": "17/10/2026: không thấy Colora trong 1.146 quảng cáo; từ khoá 'Colora' ra quảng cáo Colorado",
            "now": "03/11/2026: không thấy; 'colora' US 180 ngày: total_count 54, xem 36, toàn Colorado/mỹ phẩm; 'getcolora' 0",
            "source": "products/AA/Audited/research/gtm_us_coloring_20261017/paid/notes.md (mục 5, mục 8) · products/AA/Audited/research/colora_comms_20261013_20261031/ads_other/_raw/tt_topads/sorts_colora_US_180.json",
            "tier": "T2",
        },
    ],
    "files_written": [],
}


def main():
    items = ITEMS
    RESULT["items"] = [{
        "id": it["id"], "date_utc": it["date_utc"], "in_window": it["in_window"], "kind": it["kind"], "url": it["url"],
        "summary": it["summary"], "tier": it["tier"], "text_seen": it["text_seen"], "metrics": it["metrics"],
        "mentions_colora": it["mentions_colora"], "cta_offer": it["cta_offer"], "evidence_paths": it["evidence_paths"],
        "date_basis": it["date_basis"], "boundary_flag": it["boundary_flag"], "note": it["note"],
    } for it in items]
    abs_ads = str(ROOT / REL.replace("/", "\\"))
    RESULT["files_written"] = [
        f"{abs_ads}\\items.csv", f"{abs_ads}\\result.json", f"{abs_ads}\\notes.md", f"{abs_ads}\\ttccl_query_summary.csv",
        f"{abs_ads}\\_scripts\\ ({len(list(HERE.glob('*.py')))} script một-lần)", f"{abs_ads}\\_raw\\ (JSON/văn bản thô, ~4 MB)",
        str(ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other") + "\\ (ảnh chụp màn hình, bảng ảnh creative Apple/Pinterest)",
        str(ROOT / "products" / "AA" / "Raw Data" / "UA" / "Competitor Ads" / "colora-20261103" / "manifest.csv") + " (manifest 0 dòng do script repo hết hạn tải trang)",
    ]
    cols = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
    with open(ADS / "items.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for it in items:
            row = {k: it.get(k, "") for k in cols}
            row["in_window"] = str(it["in_window"]).lower()
            row["evidence_paths"] = " | ".join(it["evidence_paths"])
            row["note"] = f"date_basis: {it['date_basis']}. boundary_flag: {str(it['boundary_flag']).lower()}. {it['note']}"
            w.writerow(row)
    (ADS / "result.json").write_text(json.dumps(RESULT, ensure_ascii=False, indent=1), encoding="utf-8")
    print("đã ghi items.csv + result.json;", len(items), "mục")


if __name__ == "__main__":
    main()
