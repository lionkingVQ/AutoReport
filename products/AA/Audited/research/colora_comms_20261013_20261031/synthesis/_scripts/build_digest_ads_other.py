# -*- coding: utf-8 -*-
"""
Dựng synthesis/digest_ads_other.json (kênh ads_other = quảng cáo ngoài Meta) từ:
  - kết quả thu thập (ads_other/result.json, items.csv, notes.md),
  - kết quả kiểm chứng độc lập (verify/verify_verdicts_20261104.csv + _raw/v2/*),
  - số TỰ TÍNH LẠI từ dữ liệu thô: synthesis/_scripts/recompute_ads_other_output.json (chạy recompute_ads_other.py trước).
Mọi con số có trong câu chữ của digest lấy từ R (đầu ra recompute) để không gõ tay sai số.
Chạy:  PROJECT_CODE=AA python -I -X utf8 products/AA/Audited/research/colora_comms_20261013_20261031/synthesis/_scripts/build_digest_ads_other.py
(từ thư mục gốc repo C:\\QH).
"""
import datetime as dt
import json

ROOT = 'products/AA/Audited/research/colora_comms_20261013_20261031/'
RC = ROOT + 'synthesis/_scripts/recompute_ads_other_output.json'
OUT = ROOT + 'synthesis/digest_ads_other.json'

with open(RC, encoding='utf-8') as f:
    R = json.load(f)
assert R['checks_all_ok'], 'recompute có kiểm tra lệch'

A, G, T, P, X, L, F, B, H, I = (R['apple'], R['google_atc'], R['tiktok'], R['pinterest'], R['x'], R['other_libraries'],
                                R['first_party'], R['aggregators_and_store'], R['first_party'], R['baseline_and_cross_channel'])
AG = R['aggregators_and_store']
W0, W1 = dt.date(2026, 10, 13), dt.date(2026, 10, 31)


def vn(x, nd=0):
    s = f'{x:,.{nd}f}'
    return s.replace(',', '§').replace('.', ',').replace('§', '.')


def pc(x, nd=1):
    return vn(abs(x) * 100, nd) + '%'


def dm(iso):
    return iso[8:10] + '/' + iso[5:7]


ads = {a['short']: a for a in A['ads']}
a1, a2, a3 = ads['12a596b2'], ads['8d66ec4d'], ads['1ccd3a77']
IT = AG['itunes_0311']

TIERS = {'T1', 'T2', 'T3', 'T4'}
VERIF = {'confirmed', 'corrected', 'missed-by-collector', 'unverified'}
REL = {'yes', 'no', 'indirect'}
ACTORS = {'colora', 'founder', 'partner', 'third_party', 'platform'}

# ------------------------------------------------------------------ mốc thời gian
timeline = []
_src_count = {}


def row(date_utc, actor, event, tier, refs, url, verification, related, key, source):
    day = dt.date.fromisoformat(date_utc[:10])
    in_win = W0 <= day <= W1
    boundary = day in (W0 - dt.timedelta(days=1), W0, W1, W1 + dt.timedelta(days=1))
    assert tier in TIERS and verification in VERIF and related in REL and actor in ACTORS
    if not in_win:
        _src_count[source] = _src_count.get(source, 0) + 1
        assert _src_count[source] <= 3, f'quá 3 mốc neo cho nguồn {source}'
    timeline.append({
        'date_utc': date_utc, 'in_window': in_win, 'actor': actor, 'event': event, 'tier': tier, 'refs': refs, 'url': url,
        'verification': verification, 'colora_related': related, 'same_event_key': key, 'boundary_flag': boundary,
        '_source': source})


COMMON_AD = ('Quảng cáo Apple Ads của app “Colora: Adult Colouring Book” (App 6755427681; nhà phát triển Ume Labs; pháp nhân '
             'AF10 S.r.l.), Hà Lan, vị trí “Search Results”, định dạng “Icon + Asset Ad”, không tinh chỉnh đối tượng theo '
             'tuổi/giới/vị trí/loại khách')

row('2025-08-07T13:40:40Z', 'third_party',
    'Kho quảng cáo X trả một tài khoản có tên hiển thị “Colora”, handle @getcolora (id 1953451227267649536); ngày tạo ≈ '
    '07/08/2025 13:40Z suy từ mã id kiểu snowflake (T4, tính lại 04/11). Chủ tài khoản CHƯA xác minh là app: handle trùng phần '
    '“getcolora” của getcolora.com và bundle app.getcolora.ios, nhưng getcolora.com không có link mạng xã hội, mô tả App Store '
    'không nêu handle, x.com trả 403 khi không đăng nhập, Wayback không có bản lưu. Kho X không có dữ liệu sau 11/2025 cho bất kỳ '
    'nhà quảng cáo đối chứng nào nên “0 quảng cáo” của 5 handle ở 27 nước EU (13–31/10) không diễn giải được.',
    'T2', ['ads-05'], 'https://ads.x.com/ads-repository (user-search screenName=getcolora)', 'confirmed', 'indirect',
    'third_party-2025-08-07-1340-x_account_getcolora', 'x')
row('2026-09-14', 'colora',
    COMMON_AD + f': 12a596b2 bắt đầu hiển thị 14/09, hiển thị cuối 16/09 ({a1["days_inclusive"]} ngày). Mốc neo, trước cửa sổ '
    f'{a1["gap_first_to_window_start_days"]} ngày. Trang chi tiết mở 04/11 hiển thị “First Impression 14 September 2026 · '
    'Latest Impression 16 September 2026”; ảnh quảng cáo đã xem (xem mục nội dung).',
    'T1', ['ads-01'], 'https://adrepository.apple.com/ad-repository-ads/12a596b25d202353aded7dca12dc2f72', 'confirmed', 'yes',
    'colora-2026-09-14-apple_ad_nl-12a596b2', 'apple')
row('2026-09-14', 'colora',
    COMMON_AD + f': 1ccd3a77 hiển thị đúng {a3["days_inclusive"]} ngày (14/09 → 14/09); cùng mẫu quảng cáo với 12a596b2 (3 ảnh '
    'chụp màn hình và icon giống hệt từng điểm ảnh). Mốc neo, trước cửa sổ 29 ngày.',
    'T1', ['ads-03'], 'https://adrepository.apple.com/ad-repository-ads/1ccd3a774fd24b567c91fd537d67d22d', 'confirmed', 'yes',
    'colora-2026-09-14-apple_ad_nl-1ccd3a77', 'apple')
row('2026-09-15', 'colora',
    COMMON_AD + f': 8d66ec4d bắt đầu 15/09, hiển thị cuối 16/09 ({a2["days_inclusive"]} ngày); cùng mẫu quảng cáo. Mốc neo, trước '
    f'cửa sổ {a2["gap_first_to_window_start_days"]} ngày (bắt đầu) / {a2["gap_last_to_window_start_days"]} ngày (hiển thị cuối). '
    f'Sau 16/09 kho không có hiển thị nào khác của Colora đến hết dữ liệu ({dm(A["data_end_recheck_0411"])}/2026).',
    'T1', ['ads-02'], 'https://adrepository.apple.com/ad-repository-ads/8d66ec4d0b32a49d4f44f80696f38d5f', 'confirmed', 'yes',
    'colora-2026-09-15-apple_ad_nl-8d66ec4d', 'apple')
row('2026-09-24', 'colora',
    'Chính sách quyền riêng tư và Điều khoản của getcolora.com cập nhật lần cuối (“Last updated: September 24, 2026”; hiệu lực từ '
    '08/02/2026; chủ thể xử lý dữ liệu AF10 S.r.l., Milano). Nêu hạ tầng quảng cáo: AppsFlyer đo cài đặt iOS “including selected '
    'event postbacks to Meta Ads”; Google AdMob + Google User Messaging Platform + Meta Audience Network cho nội dung được tài trợ '
    'HIỂN THỊ TRONG app (Meta Audience Network hiện chỉ iOS); Firebase Analytics; RevenueCat; quảng cáo “house ad” của chính app. '
    'Không nêu Apple Ads, TikTok, Snap, Pinterest, Google Ads làm đối tác. Cookies và DMCA cập nhật 25/08. Nhãn ngày của 4 trang không đổi '
    'trong 13–31/10 (đọc 04/11 giống 03/11; sửa nhỏ không đổi nhãn thì không thấy được). Mốc neo, trước cửa sổ 19 ngày.',
    'T1', ['ao-v-01'], 'https://getcolora.com/legal/privacy', 'missed-by-collector', 'yes',
    'colora-2026-09-24-web_change-privacy_terms', 'web')
row('2026-11-01', 'third_party',
    '[LOẠI KHỎI THỐNG KÊ COLORA — trùng tên] Kho quảng cáo Pinterest hiển thị 6 pin của nhà quảng cáo “colora” ở Bỉ (bắt đầu '
    '08–09/12/2025; ngày hiển thị cuối trong kho = 01/11/2026 theo lần đọc 04/11). Ngày này tăng theo từng lần làm mới kho '
    '(30/10 → 31/10 → 01/11) nên KHÔNG phải ngày kết thúc quảng cáo; ngày kết thúc thật chưa biết (≥ 01/11). Nhà quảng cáo là hãng '
    'sơn/nội thất colora.be (tiếng Hà Lan/Pháp, tuổi 25-44, link colora.be), không phải app Colora; pin có mặt trong lần quét cửa sổ '
    '13–31/10. URL của kho là trang chung, không phải liên kết tới pin.',
    'T1', ['ads-04'], 'https://ads.pinterest.com/ads-repository/ (trang chung)', 'corrected', 'no',
    'third_party-2026-11-01-pinterest_namesake-colora_be', 'pinterest')
row('2026-11-03', 'colora',
    'getcolora.com/app-ads.txt khai 2 dòng: “google.com, pub-9680925885058728, DIRECT” và “facebook.com, 494529927589568, DIRECT”; '
    'ads.txt khai 1 dòng Google cùng mã; thẻ meta “google-adsense-account” của trang chủ cùng mã pub-9680925885058728. Đây là phía BÁN '
    'quảng cáo (kiếm tiền trong app/web), không phải bằng chứng Colora MUA quảng cáo. Khớp AppGoblin (T3; crawl 21/09 cùng hai dòng) '
    'và chính sách quyền riêng tư. Đọc 03/11 (kênh web, lượt kiểm trước) và 04/11 (kiểm chứng ads_other).',
    'T1', ['ao-v-02'], 'https://getcolora.com/app-ads.txt', 'missed-by-collector', 'yes',
    'colora-2026-11-03-web_snapshot-app_ads_txt', 'web')
row('2026-11-03', 'colora',
    'Trang chủ getcolora.com (04/11) chỉ nạp công cụ đo lượt truy cập Fathom và Cloudflare Insights; HTML không khớp 12 mẫu thẻ '
    'quảng cáo (gtag, Google Tag Manager, Meta Pixel, TikTok, Snap, Pinterest, X, AppsFlyer, Adjust, Branch…); Playwright thấy 4 host '
    'bên thứ ba (cdn.usefathom.com, static.cloudflareinsights.com, toolbox.marketingtools.apple.com, play.google.com). Trang '
    'cookies tự khai: “We do not use any analytics, advertising, or tracking cookies on these web pages.” Nghĩa là web không được '
    'gắn thẻ để đo hay nhắm lại lượt truy cập trả phí (T4: không loại trừ quảng cáo dẫn thẳng tới cửa hàng). Trang chủ chỉ có logo, '
    'hai huy hiệu cửa hàng và biểu mẫu “Notify Me”.',
    'T1', ['ao-v-03'], 'https://getcolora.com/', 'missed-by-collector', 'yes',
    'colora-2026-11-03-web_snapshot-no_ad_pixels', 'web')
row('2026-11-03', 'third_party',
    f'AppGoblin (T3, số mô hình hoá): “{AG["appgoblin_0411"]["installs"]} installs”, “{AG["appgoblin_0411"]["ratings"]} ratings” '
    f'(thấp hơn {pc(AG["appgoblin_ratings_vs_us_store_pct"])} so với {IT["us"]} của cửa hàng Mỹ đọc 03/11), '
    f'“{AG["appgoblin_0411"]["mau"]} monthly active users”, “{AG["appgoblin_0411"]["revenue"]} monthly revenue est.” '
    f'(IAP {AG["appgoblin_0411"]["iap_share"]}% · Ad {AG["appgoblin_0411"]["ad_share"]}%), SDK quảng cáo Google/Facebook/AdMob '
    f'(quét {dm(AG["appgoblin_0411"]["sdk_scan_date"])}); tab Ad Creatives: “No ad creatives found”. Số đọc 04/11 giống 03/11. '
    'SDK quảng cáo là quảng cáo TRONG app (kiếm tiền), không phải bằng chứng Colora mua quảng cáo.',
    'T3', ['ads-06'], 'https://appgoblin.info/apps/6755427681', 'confirmed', 'yes',
    'third_party-2026-11-03-appgoblin_snapshot', 'appgoblin')
row('2026-11-03', 'third_party',
    f'mwm.ai (T3): hạng “30+ Outside top 30 · US Free · Lifestyle”, DOWNLOADS “10k+”, USER RATING 4.7, TOTAL RATINGS '
    f'{AG["mwm_total_ratings_0311"]} (03/11) → {AG["mwm_total_ratings_0411"]} (04/11; +{AG["mwm_ratings_delta_0311_0411"]}, '
    f'+{pc(AG["mwm_ratings_delta_pct"])} do ngày đọc), nhà phát hành AF10 S.r.l.; không có dữ liệu quảng cáo.',
    'T3', ['ads-07'], 'https://mwm.ai/apps/colora-coloring-community/6755427681', 'confirmed', 'yes',
    'third_party-2026-11-03-mwm_snapshot', 'mwm')

timeline.sort(key=lambda e: (e['date_utc'], e['same_event_key']))
for e in timeline:
    e.pop('_source', None)

# ------------------------------------------------------------------ phát hiện (≤ 8)
findings = [
    {
        'claim': 'Trong 13–31/10/2026 không thấy hoạt động quảng cáo trả phí nào của Colora ngoài Meta; dấu vết ngoài Meta DUY NHẤT đã '
                 f'xác nhận là {A["n_ads_rest_app_last_year"]} quảng cáo Apple Ads ở Hà Lan, hiển thị 14–16/09/2026, tức '
                 f'{A["gap_latest_last_to_window_start_days"]}–{A["gap_earliest_first_to_window_start_days"]} ngày TRƯỚC cửa sổ.',
        'evidence': 'Kho quảng cáo EU của Apple (DSA Điều 39; 25 nước): tra theo App 6755427681 và nhà phát triển Ume Labs 1853816863 '
                    '× 90 ngày/1 năm → đúng 3 quảng cáo (đường dữ liệu chính thức, 04/11; giao diện 03/11 cũng 3); quét từng nước '
                    f'{A["sweep_countries_n"]} × {len(A["sweep_types"])} loại thực thể = {A["sweep_pairs"]} truy vấn → chỉ Hà Lan > 0 (3 và 3). '
                    'Ba quảng cáo: 12a596b2 (14→16/09), 8d66ec4d (15→16/09), 1ccd3a77 (14→14/09); “Search Results”; “Icon + Asset Ad”; '
                    'pháp nhân AF10 S.r.l.; 4/4 trường tinh chỉnh đối tượng = false; “Parameters: None”. Đã mở xem danh sách giao diện '
                    '(“Showing 1-3 of 3 ads found”), trang chi tiết (ngày đúng) và ảnh (T1). Tổng cộng chỉ '
                    f'{A["impression_days_union_n"]} ngày khác nhau có hiển thị ({A["ad_days_sum"]} ngày-quảng cáo, tự tính). Kho phủ '
                    f'{A["window_days_covered_by_repo_0411"]}/{R["window"]["days_inclusive"]} ngày của cửa sổ '
                    f'({pc(A["window_days_covered_share"])}): dữ liệu tới {dm(A["data_end_recheck_0411"])} (đọc 04/11), ngày 31/10 chưa phủ, '
                    'ngày 30/10 có thể chưa đủ vì trang 1 các nước đối chứng vẫn có hiển thị cuối 29/10.',
        'tier': 'T1',
        'confidence': 'cao cho sự tồn tại, ngày và nội dung của 3 quảng cáo; trung bình cho “không có hiển thị mới 13–30/10” (chỉ EU, kho trễ 5 ngày)',
        'alternative_explanations': '(a) “Chỉ Hà Lan” là phạm vi của kho (25 nước EU): Apple Ads ở Mỹ, Anh, Canada, Úc có thể đã chạy mà không '
                                    'thấy được; (b) đợt Hà Lan có thể là một thử ngắn (3 ngày) hoặc một phần đợt lớn hơn ở nơi kho không phủ '
                                    '(T4); (c) kho trễ khoảng 5 ngày nên 31/10 chưa kiểm được.',
        'data_needed': 'Kho Apple khi dataEndDate ≥ 2026-10-31 (đọc lại từ ≈ 05–06/11/2026) để kiểm 30–31/10; Apple Ads ở Mỹ/Anh/Canada/Úc: '
                       'không có thư viện công khai (chỉ quan sát trực tiếp nhãn “Ad” khi tìm trên App Store từng nước, không có lịch sử).',
        'refs': ['ads-01', 'ads-02', 'ads-03'],
    },
    {
        'claim': 'Ba quảng cáo Apple dùng cùng MỘT mẫu quảng cáo (icon + 3 ảnh chụp màn hình App Store) nhân thành 3 bản ghi: thông điệp “cosy” + '
                 '“real markers” + “mỗi ngày một trang do nghệ sĩ thật vẽ”; không giá, không ưu đãi, không câu “Never AI”.',
        'evidence': 'Cả 3 bản ghi có cùng 3 tên tệp ảnh (01-before-after, 02-tap-to-fill, 03-daily-page), 3 ảnh và icon giống hệt từng điểm ảnh '
                    '(so bằng công cụ xử lý ảnh; băm byte của icon khác nhau do siêu dữ liệu nhúng trong tệp). Chữ trên ảnh (đã xem, T1): '
                    '(1) “COSY DIGITAL COLOURING / Your creative break, anywhere. / Cosy pages that feel like real markers, right on your iPhone. '
                    'No supplies, no mess.” (2) “NO SKILLS NEEDED / Feel like a real artist. / Every tool, from alcohol markers to tap to fill, is '
                    'made to give you a work of art, not a headache.” (3) “TODAY\'S PAGE / A fresh cosy page every day. / Open the app and today\'s '
                    'page is waiting, with yesterday\'s still there.” Phụ đề “Cozy Pages, Real Marker Feel”; mô tả ngắn “Your creative time, anywhere '
                    'you need it. Pick a cosy page and the day goes quiet. A new page to colour every day, drawn by a real artist.”; nút “Get”, nhãn '
                    '“In-App Purchases”. Ảnh 3 chụp giao diện app: thẻ “The Candle Workshop by Didi Plums”, “Premium pages — See all 31”, “Free pages — '
                    'See all 20”, tên “Didi Plums” dưới các tiêu đề trang (chữ nhỏ). Ngôn ngữ mặc định en-GB; 0 biến thể ngôn ngữ, 0 biến thể icon '
                    '(trường dữ liệu chính thức). So với trang App Store đọc 03/11 (kênh ios, T1): ảnh 1 và 3 cùng câu chữ (khác chính tả Anh/Mỹ), '
                    'ảnh 2 đổi tiêu đề từ “NO SKILLS NEEDED / Feel like a real artist.” sang “JUST UNWIND / Color like a real artist. It\'s easy.” (câu phụ giữ nguyên).',
        'tier': 'T1',
        'confidence': 'cao cho nội dung quảng cáo; thấp cho nguyên nhân khác biệt ảnh 2',
        'alternative_explanations': 'Khác biệt ảnh 2 giữa 14–16/09 và 03/11 phù hợp với (a) trang App Store đã đổi ảnh sau 16/09 và (b) bộ ảnh '
                                    'en-GB (dùng cho quảng cáo Hà Lan) khác bộ en-US; tên tệp cũng khác (01-before-after/02-tap-to-fill so với '
                                    '01-creative-break/02-real-artist) nhưng chưa phân biệt được (a) với (b).',
        'data_needed': 'Ảnh trang App Store cửa hàng GB/NL ngày 14–16/09 (không có bản lưu trên đĩa; Wayback apps.apple.com chưa thử vì thuộc kênh ios) '
                       'và ảnh chụp màn hình trang NL/GB hiện tại để so từng khung.',
        'refs': ['ads-01', 'ads-02', 'ads-03'],
    },
    {
        'claim': f'Quảng cáo Apple Hà Lan (bắt đầu 14/09) trùng ngày tạo Page Facebook “Colora” (14/09) và đứng trước mã Meta sớm nhất (18/09) '
                 f'{I["apple_first_to_meta_earliest_days"]} ngày — chỉ là thứ tự thời gian; không đủ để kết luận Apple là kênh trả phí đầu tiên.',
        'evidence': 'Apple: 14/09 (T1, kênh này). Page Facebook “Colora” tạo 14/09 (tab About của Ad Library, T1 theo kênh ads_meta, v-01; báo cáo '
                    'nền 15/10 cũng ghi “14/09 FB Page”). Meta Ads: ngày bắt đầu sớm nhất 18/09 (kênh ads_meta; báo cáo nền 15/10 “từ ít nhất '
                    '18/09”); hai mã Meta ở Mỹ bắt đầu 21/09 trong lần kéo 16/10 (Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv). Tính '
                    f'lại: Apple bắt đầu trước Meta sớm nhất {I["apple_first_to_meta_earliest_days"]} ngày; hiển thị cuối của Apple (16/09) '
                    f'trước Meta sớm nhất {I["apple_last_to_meta_earliest_days"]} ngày; cùng ngày với việc tạo Page ({I["apple_first_to_fb_page_days"]} ngày chênh).',
        'tier': 'T1 cho từng ngày; T4 cho cách đọc thứ tự',
        'confidence': 'thấp-trung bình',
        'alternative_explanations': '(a) Trùng ngày ngẫu nhiên; (b) Apple Ads Hà Lan là một thử nhỏ trước khi mở Meta (T4); (c) kênh khác ở Mỹ/Anh chạy '
                                    'sớm hơn mà không thấy được (kho Apple chỉ EU); Meta không thể sớm hơn 14/09 vì Page mới tạo ngày đó.',
        'data_needed': 'Ngày bắt đầu Apple Ads ở các nước ngoài EU (không công khai); lịch sử chiến dịch của chính Colora (không công khai).',
        'refs': ['ads-01', 'ads-02', 'ads-03'],
    },
    {
        'claim': 'Trong 13–30/10/2026 không thấy quảng cáo của app Colora ngoài Meta ở 9 nguồn công khai chạy được; mỗi nguồn đều chứng minh được công cụ '
                 'đang trả dữ liệu (đối chứng nhà khác hoặc kết quả cùng từ khoá); X không diễn giải được và Reddit không có thư viện nên không tính.',
        'evidence': f'Google Ads Transparency Center: {G["n_queries_unique"]} truy vấn tên (55 tên + 1 đối chứng) → {G["unique_advertiser_records_across_queries"]} '
                    f'bản ghi nhà quảng cáo, 0 khớp danh tính (ngoại lệ gần tên: Colora Limited, GB — đã mở xem, thảm cầu nguyện); 4 miền '
                    f'(getcolora.com, www.getcolora.com, colora.app, didiplums.com) → 0 mẫu quảng cáo, cả toàn cầu và lọc Mỹ; đối chứng calm.com 40 mẫu '
                    f'trang đầu (tổng báo 1.000). TikTok Commercial Content Library ({T["ccl_regions_n"]} vùng, không Mỹ): {T["full_queries_n"]} chuỗi × 2 cửa '
                    f'sổ = {T["full_rows"]} lượt + 20 lượt kiểm chứng → 0 khớp danh tính; “Colora” ra {T["recheck_0411_Colora_A_13oct_4nov"]["total_reported"]} bản ghi '
                    f'toàn là chữ “colora” tiếng Ý/Rô-ma-ni hoặc hashtag; đối chứng Duolingo {T["recheck_0411_control_Duolingo_23_31oct"]} (23–31/10). '
                    f'Top Ads TikTok (Mỹ, 180 ngày): {T["topads_US180_total_count"]} kết quả, xem được {T["topads_US180_unique_seen"]}, 0 Colora; '
                    f'{T["topads_US180_behind_login"]} cần đăng nhập. LinkedIn: “Colora” 13–31/10 = 205 quảng cáo (196 ở Mỹ) toàn “Colorado…”; “Colora app” = '
                    f'“No results found”. Snap: {L["snap_colora_family_n"]} tên → {L["snap_colora_family_zero_n"]} tên 0, 2 tên ra {L["snap_Colora_ads"]} quảng cáo của '
                    f'{L["snap_Colora_accounts_n"]} tài khoản “Colorado…”; đối chứng 60 quảng cáo × 4 nhà. Pinterest: {P["scan_colora_countries_n"]} nước → chỉ Bỉ '
                    '(colora.be, không phải app). Microsoft: 132 quảng cáo/22 nhà quảng cáo cho “Colora” (13–31/10), 0 trỏ tới app.',
        'tier': 'T1 (Apple, Google, TikTok, LinkedIn, Pinterest: đã xem trang) và T2 (Top Ads, Snap, Microsoft: dữ liệu trả về)',
        'confidence': 'trung bình',
        'alternative_explanations': 'Quảng cáo chạy dưới tên pháp lý/nhà trả tiền khác; quảng cáo cài đặt app của Google không gắn miền; chỉ phủ EU/EEA và vài nước; '
                                    'quảng cáo của nhà sáng tạo (Spark/branded) mà chữ không chứa tên; Snap hiện “N/A” cho quảng cáo bị gỡ nên không tìm được theo tên; '
                                    'Top Ads chỉ có quảng cáo hiệu quả cao do nhà quảng cáo cho phép.',
        'data_needed': 'Tên pháp lý/nhà trả tiền khác (không có nguồn công khai); danh sách username nhà sáng tạo có bài nhắc Colora (digest tt_yt/earned) để tra tab '
                       '“Other commercial content”; kho Apple khi dataEndDate ≥ 31/10.',
        'refs': ['ads-01', 'ads-04', 'ads-05', 'verify:absences_checked'],
    },
    {
        'claim': f'Mỹ là cửa hàng có nhiều lượt đánh giá nhất ({IT["us"]}/{IT["sum_userRatingCount"]} = {pc(IT["us_share"])} trên {IT["storefronts_with_count"]} cửa hàng có số, '
                 '03/11) nhưng chỉ 2 nguồn nhìn được Mỹ (Google Ads Transparency Center, Top Ads TikTok) và cả hai không thấy Colora; Apple, TikTok '
                 'Commercial Content Library, Pinterest, Snap, Microsoft và X không có kho cho Mỹ.',
        'evidence': f'iTunes lookup {IT["storefront_rows"]} cửa hàng đã tra (đọc 03/11 10:28Z), {IT["storefronts_with_count"]} có số: US {IT["us"]}, GB {IT["gb"]} '
                    f'({pc(IT["gb_share"])}), NL {IT["nl"]} ({pc(IT["nl_share"])}); phần EU-25 của kho Apple có trong tệp: ≥ {IT["eu25_sum_lower_bound"]} '
                    f'(≥ {pc(IT["eu25_share_lower_bound"])}, cận dưới vì chỉ {IT["eu25_present_n"]}/25 nước có trong tệp). Phạm vi: Apple 25 nước EU (không Mỹ, Anh, '
                    'Thụy Sĩ; thiếu Litva, Malta); TikTok CCL 33 vùng (không Mỹ); Pinterest 30 nước (EU + BR, NO, TR); Microsoft EU/EEA; X 27 nước EU; Snap EU + vài khu vực.',
        'tier': 'T1 cho phạm vi thư viện; T2 cho số lượt đánh giá (lượt đánh giá ≠ lượt cài)',
        'confidence': 'cao cho giới hạn phạm vi; trung bình cho “Mỹ là thị trường chính” (đo bằng lượt đánh giá)',
        'alternative_explanations': 'Lượt đánh giá phản ánh hành vi để lại đánh giá và thời điểm cài, không phải số lượt cài; nếu quảng cáo ngoài Meta ở Mỹ có chạy thì chỉ '
                                    'kênh không có thư viện công khai (Apple Ads, TikTok, Snap, Pinterest, Reddit…) mới che được.',
        'data_needed': 'Lượt cài theo nước (App Store Connect của chính Colora, không công khai); quan sát trực tiếp nhãn “Ad” trên App Store Mỹ.',
        'refs': ['ads-06', 'ads-07', 'verify:independent_method'],
    },
    {
        'claim': 'Nguồn chính chủ cho thấy Colora vừa BÁN quảng cáo trong app (Google AdMob + Meta Audience Network; app-ads.txt 2 dòng) vừa đo cài đặt iOS '
                 'bằng AppsFlyer có chuyển sự kiện sang Meta Ads; chính sách (24/09) không nêu Apple Ads dù Apple Ads Hà Lan đã chạy 14–16/09, nên danh sách '
                 'đối tác trong chính sách không dùng để suy ra đủ các kênh mua.',
        'evidence': 'Chính sách quyền riêng tư (đọc nguyên văn 04/11): “AppsFlyer — iOS installation attribution, campaign measurement and conversion reporting, '
                    'including selected event postbacks to Meta Ads”; “Google AdMob, Google User Messaging Platform, and Meta Audience Network — … measurement for '
                    'sponsored content shown inside feed surfaces, on both iOS and Android (Meta Audience Network currently on iOS only)”; “Last updated: September 24, 2026”. '
                    f'app-ads.txt {len(H["app_ads_txt_lines"])} dòng (Google pub-9680925885058728, Meta 494529927589568), ads.txt {len(H["ads_txt_lines"])} dòng; thẻ meta '
                    '“google-adsense-account” cùng mã Google. Web: HTML 04/11 không khớp 12 mẫu thẻ quảng cáo; chỉ có Fathom và Cloudflare Insights. Chính sách không nêu '
                    'Apple Ads, TikTok, Snap, Pinterest, Google Ads, AppLovin, Unity, Adjust (kiểm theo từ nguyên văn). Cập nhật gần nhất trước cửa sổ '
                    f'{H["privacy_updated_days_before_window"]} ngày, sau quảng cáo Apple cuối {H["privacy_updated_days_after_last_apple_ad"]} ngày.',
        'tier': 'T1',
        'confidence': 'cao cho nội dung đọc được; trung bình cho kết luận “danh sách đối tác không đủ để suy kênh mua” (T4)',
        'alternative_explanations': 'Apple Ads có thể được đo bằng cơ chế riêng của Apple không cần bên xử lý thứ ba nên không phải liệt kê; chính sách chỉ phải nêu bên xử lý dữ liệu '
                                    'cá nhân, không phải mọi kênh mua quảng cáo.',
        'data_needed': 'Bản lưu /legal/privacy trước 24/09/2026 để so danh sách đối tác (kênh web ghi “không có bản lưu cũ để so”; Wayback chưa thử ở kênh này).',
        'refs': ['ao-v-01', 'ao-v-02', 'ao-v-03', 'ads-06'],
    },
    {
        'claim': 'Nhà quảng cáo “colora” trong kho Pinterest là hãng sơn/nội thất colora.be (Bỉ), không phải app; ngày hiển thị cuối của kho tăng theo từng lần '
                 'làm mới (30/10 → 31/10 → 01/11) nên không đọc nó như ngày kết thúc; kho trả rỗng im lặng khi cửa sổ ≥ 61 ngày.',
        'evidence': f'{P["pins_n"]} pin (bắt đầu 08–09/12/2025), link colora.be, chữ Hà Lan/Pháp, tuổi 25-44, Bỉ (đã xem ảnh, T1: “Binnenkijken bij Hannelore en Tim”, '
                    '“Regard intérieur chez Astrid et Dries”, “Woonverhaal van Veerle en Teun in Mechelen”…). Ngày hiển thị cuối theo 3 lần đọc: 30/10 (03/11 ≈16:18Z, 6/6 pin) → '
                    '30–31/10 (03/11 ≈17:41Z) → 01/11 (04/11, 6/6 pin); độ trễ kho 4 → 3 ngày (tự tính); cửa sổ 03–04/11 trả '
                    f'{P["window_03_04nov_n_pins_0411"]} pin. Đối chứng Temu.France: cửa sổ 4 và 31 ngày → {P["window_threshold_Temu"]["31"]} quảng cáo; 61, 78, 92, 109, 184, 362 '
                    f'ngày → 0 (cùng quy luật với “colora” Bỉ: {P["window_threshold_colora"]["31"]} → 0). “Colora App” → 0 ở {P["scan_colora_countries_n"]} nước. Gợi ý tên “Colora”: '
                    f'{P["suggest_Colora_n_collector"]} (03/11) → {P["suggest_Colora_n_recheck_0411"]} (04/11).',
        'tier': 'T1',
        'confidence': 'cao',
        'alternative_explanations': 'Không có (đã xem trực tiếp ảnh và link đích); ngưỡng thật của cửa sổ nằm giữa 32 và 60 ngày, chưa dò.',
        'data_needed': 'Chỉ cần nếu quét các tháng trước 13/10: dò ngưỡng cửa sổ chính xác rồi quét ≈ 12 cửa sổ × 30 nước.',
        'refs': ['ads-04'],
    },
    {
        'claim': 'Nguồn phụ không đổi bức tranh: X có handle @getcolora (tên hiển thị “Colora”, tạo ≈ 07/08/2025 theo mã id) nhưng chủ tài khoản chưa xác minh và kho X '
                 'không trả quảng cáo của nhà quảng cáo nào sau 11/2025; AppGoblin (9.3K installs, “No ad creatives found”) và mwm.ai (10k+ lượt tải, hạng 30+) là số '
                 f'ước lượng bên thứ ba, thấp hơn lượt đánh giá của cửa hàng {pc(AG["appgoblin_ratings_vs_us_store_pct"])} (AppGoblin 186 so với US {IT["us"]}) và '
                 f'{pc(AG["mwm_0311_vs_store_sum_pct"])} (mwm.ai 411 so với tổng {IT["sum_userRatingCount"]}).',
        'evidence': f'X: user-search 04/11 trả cùng id/tên cho 5 handle; ads-search {X["collector_countries_n"]} nước EU × 5 handle (13–31/10) = 0; khảo sát điểm cắt '
                    f'({X["cutoff_series_n"]} bộ nhà quảng cáo–nước × 18 tháng): lần cuối có dữ liệu = {X["cutoff_latest_nonzero_month_any_series"]} (Amazon DE, 33 quảng cáo '
                    f'06–11/2025), sau đó {X["cutoff_months_zero_after_latest_for_amazon_DE"]} tháng liên tiếp bằng 0; tệp CSV chính thức trả 404 ở 3 địa chỉ. AppGoblin (04/11 = 03/11): '
                    '9.3K installs, 186 ratings, 2.8K MAU, <$10K/tháng, IAP 77%/Ad 23%, SDK quét 12/10; tab Ad Creatives “No ad creatives found”. mwm.ai: 424 ratings (04/11), '
                    '411 (03/11).',
        'tier': 'T2 (X) và T3 (AppGoblin, mwm.ai)',
        'confidence': 'cao cho “X không diễn giải được”; thấp cho quy mô ước lượng của bên thứ ba',
        'alternative_explanations': 'Handle @getcolora có thể do chính app/AF10 giữ chỗ hoặc người khác; số bên thứ ba lệch vì mô hình, độ trễ hoặc phạm vi nước khác nhau; kho X có thể thiếu dữ '
                                    'liệu vì lý do kỹ thuật của X chứ không vì nhà quảng cáo ngừng chạy.',
        'data_needed': 'Bio/website/bài đầu của x.com/getcolora (403 khi không đăng nhập); lý do và ngày cập nhật cuối của kho X (tài liệu trợ giúp của X).',
        'refs': ['ads-05', 'ads-06', 'ads-07'],
    },
]

# ------------------------------------------------------------------ so với mốc 15–17/10
vs_baseline = [
    {
        'what': 'Apple Ads (kho quảng cáo EU của Apple)',
        'before': '15/10 và 17/10: nền không tra kho Apple; câu “Apple Search Ads/Google chưa kiểm được” ở dòng 135, 242, 316 viết cho Lake; không có dữ liệu quảng cáo Apple của Colora (grep 0 khớp)',
        'now': '3 quảng cáo Hà Lan, hiển thị 14–16/09; không có hiển thị mới 17/09–30/10',
        'tier': 'T1',
        'note': 'MỚI (phát hiện; sự kiện xảy ra trước ngày nền 15/10 nhưng nền chưa tra kho Apple) · DỪNG (hiển thị cuối 16/09)',
    },
    {
        'what': 'Google Ads Transparency Center — nhà quảng cáo khớp Colora',
        'before': '13/10 (báo cáo 17/10 dòng 927) và 17/10 (paid/notes.md mục 0 điểm 7): không tìm thấy nhà quảng cáo khớp',
        'now': f'03–04/11: {G["n_queries_unique"]} truy vấn tên + 4 miền → 0 (Colora Limited, Colorasa, COLORACK đã mở xem, loại)',
        'tier': 'T1',
        'note': 'LẶP LẠI (vắng mặt lặp lại, mở rộng phương pháp)',
    },
    {
        'what': 'TikTok Commercial Content Library (EU/EEA + GB, CH, TR)',
        'before': '13/10 (báo cáo 17/10 dòng 927): không thấy nhà quảng cáo Colora',
        'now': f'{T["ccl_regions_n"]} vùng, 2 cửa sổ ngày, {T["full_queries_n"]} chuỗi truy vấn + 20 lượt kiểm chứng: 0 khớp danh tính',
        'tier': 'T1/T2',
        'note': 'LẶP LẠI',
    },
    {
        'what': 'TikTok Creative Center Top Ads (Mỹ)',
        'before': '13/10 (báo cáo 17/10 dòng 927) và 17/10 (paid/notes.md dòng 115): không thấy nhà quảng cáo Colora; từ khoá “Colora” trên TikTok ra quảng cáo Colorado (nền kéo 1.146 quảng cáo duy nhất theo từ khoá ngành)',
        'now': f'“colora” 180 ngày: {T["topads_US180_total_count"]} kết quả, xem {T["topads_US180_unique_seen"]}, 0 Colora; “getcolora” 0',
        'tier': 'T2',
        'note': 'LẶP LẠI',
    },
    {
        'what': 'LinkedIn, Snap, Pinterest, Microsoft, X, Reddit',
        'before': 'Nền không tra các thư viện này',
        'now': '0 quảng cáo của app Colora; Pinterest “colora” = colora.be; X không diễn giải được; Reddit không thấy thư viện công khai',
        'tier': 'T1/T2',
        'note': 'MỚI (độ phủ), không phải hoạt động mới',
    },
    {
        'what': 'Hạ tầng quảng cáo chính chủ (chính sách, app-ads.txt, web)',
        'before': 'Hai báo cáo nền không nhắc AppsFlyer, AdMob, app-ads, ads.txt, AdSense (grep 0 khớp)',
        'now': 'AdMob + Meta Audience Network trong app; AppsFlyer → Meta Ads; app-ads.txt 2 dòng; web không thẻ quảng cáo; nhãn ngày chính sách 24/09, không đổi trong cửa sổ',
        'tier': 'T1',
        'note': 'MỚI (bằng chứng chính chủ; đứng trước cửa sổ)',
    },
    {
        'what': 'Phụ đề App Store “Cozy Pages, Real Marker Feel”',
        'before': 'Ghi nhận ngày 17/10 (đề bài mục A)',
        'now': 'Có trong bản ghi quảng cáo Apple từ 14/09',
        'tier': 'T1',
        'note': 'MỚI (mốc sớm nhất biết được lùi từ 17/10 về ≤ 14/09; bản lưu của kho quảng cáo, không phải ảnh chụp trang cửa hàng)',
    },
]

# ------------------------------------------------------------------ vắng mặt đã kiểm chứng (holds = true)
verified_absences = [
    {
        'claim': 'Không thấy quảng cáo Apple Ads của Colora ngoài 3 quảng cáo Hà Lan 14–16/09/2026 trong 365 ngày tới 30/10/2026 ở 25 nước EU (nên không thấy hiển thị 13–30/10)',
        'proof': f'Đường dữ liệu chính thức của Apple: App 6755427681 và Developer 1853816863 × 90 ngày/1 năm → đúng 3 quảng cáo (04/11); quét {A["sweep_countries_n"]} nước × 2 loại '
                 f'thực thể = {A["sweep_pairs"]} truy vấn → chỉ Hà Lan > 0; liệt kê thực thể: “Colora” → App 6755427681 (kèm vài app không liên quan), “Ume Labs” → Developer 1853816863, '
                 '“AF10”, “Didi Plums”, “getcolora”, “Cozy Pages” → không có. Mục mới nhất của Colora: hiển thị cuối 16/09. Đối chứng độ mới (lọc 90 ngày, 04/11): Hà Lan '
                 f'{vn(A["control_totals_0411"]["NL"])}, Đức {vn(A["control_totals_0411"]["DE"])}, Pháp {vn(A["control_totals_0411"]["FR"])} quảng cáo, trang 1 có hiển thị cuối 29/10; '
                 'dataEndDate 30/10. Có thể bỏ sót: ngày 31/10 (chưa phủ) và 30/10 (có thể chưa đủ); mọi nước ngoài 25 nước EU (Mỹ, Anh, Thụy Sĩ, Litva, Malta); ô tìm không nhận tên pháp '
                 'lý nên app khác của AF10 nhưng khác nhà phát triển sẽ không lộ; kho chỉ có ngày, vị trí, định dạng, nước (không số lần hiển thị, không chi tiêu).',
    },
    {
        'claim': 'Không thấy nhà quảng cáo hay miền của app Colora trong Google Ads Transparency Center (không thấy quảng cáo Google/YouTube/Play của app)',
        'proof': f'{G["n_queries_unique"]} truy vấn gợi ý tên (26 biến thể Colora/getcolora, 10 Ume Labs, 9 AF10, 9 Didi Plums/Ohuhu/The Bright Agency, 1 “Cozy Pages”, 1 đối chứng) → '
                 f'{G["unique_advertiser_records_across_queries"]} bản ghi nhà quảng cáo, 0 khớp danh tính; đọc lại 04/11: 15 truy vấn, 10 truy vấn cho 0 nhà quảng cáo, “Colora” → '
                 f'{G["recheck_0411_Colora_n_adv"]} nhà quảng cáo/{G["recheck_0411_Colora_n_dom"]} miền toàn Colorauto, Colorama, colora.be…; 4 miền ứng viên → 0 mẫu quảng cáo (toàn cầu và lọc Mỹ). '
                 'Đã xem trang: “getcolora.com — 0 ads — No ads found”; “Showing 86 results for Colora” (STATE OF COLORADO, Coloraauto…). Ba nhà quảng cáo tên gần giống đã mở ảnh và loại '
                 '(Colora Limited GB: thảm cầu nguyện; Colorasa corp US: in ấn; COLORACK LLC US: giá treo phông nền). Đối chứng: calm.com 40 mẫu/trang đầu (tổng báo 1.000; hiển thị cuối '
                 '04/11 00:31Z), beehiiv.com 40 (tổng 800). Có thể bỏ sót: tên pháp lý khác với 56 tên đã thử; nhà quảng cáo chưa xác minh danh tính ngoài châu Âu/Thổ Nhĩ Kỳ không hiện; quảng cáo cài '
                 'đặt app không gắn miền (miền apps.apple.com cũng 0); chỉ tối đa 5 biến thể/quảng cáo; trễ 48–72 giờ.',
    },
    {
        'claim': 'Không thấy quảng cáo TikTok của Colora/Ume Labs/AF10/getcolora trong TikTok Commercial Content Library (33 vùng, không Mỹ) cho 13/10–03/11 và 01/01–12/10/2026',
        'proof': f'Tab Ad Library, mọi trạng thái, “Last shown date” hai cửa sổ; {T["full_queries_n"]} chuỗi truy vấn × 2 cửa sổ = {T["full_rows"]} lượt (03/11) + {T["recheck_0411_runs"]} lượt '
                 f'kiểm chứng (04/11, ident_hits = {T["recheck_0411_ident_hits_total"]}): “getcolora”, “colora.app”, “AF10” (chỉ máy gặt Case IH AF10 ở cửa sổ B) → 0; “Colora” → '
                 f'{T["colora_A_0311"]["total_reported"]} (03/11, lấy được {T["colora_A_0311"]["retrieved"]}) và {T["recheck_0411_Colora_A_13oct_4nov"]["total_reported"]} (04/11, '
                 f'{T["recheck_0411_Colora_A_13oct_4nov"]["n_advertisers"]} nhà quảng cáo) bản ghi, 13–31/10: {T["recheck_0411_Colora_strict_13_31oct"]["total_reported"]} bản ghi/'
                 f'{T["recheck_0411_Colora_strict_13_31oct"]["n_advertisers"]} nhà quảng cáo — toàn chữ “colora” tiếng Ý/Rô-ma-ni hoặc hashtag; “Ume Labs” dao động 380 ↔ 5.000 vì khớp mờ; '
                 '10 câu quảng cáo/mô tả Colora đã biết và 25 cụm nội dung → không bản ghi mang danh tính Colora/Didi Plums/Ume Labs. Đã xem trang: Germany + “Colora” → “Total ads: 0”. Đối chứng: '
                 f'Duolingo {T["recheck_0411_control_Duolingo_23_31oct"]} (23–31/10), trần 5.000 ở cửa sổ rộng. Có thể bỏ sót: không phủ Mỹ; quảng cáo Spark/nhà sáng tạo mà chữ không chứa tên; tìm '
                 'mờ không đảm bảo hết. Mục mới nhất của Colora: không có.',
    },
    {
        'claim': 'Không thấy nội dung thương mại của nhà sáng tạo có username dạng Colora/Didi trong tab “Other commercial content” của TikTok (chỉ đúng theo username)',
        'proof': f'8 lượt (03/11) + 5 từ khoá (04/11: “Colora”, “colora”, “coloring”, “ohuhu”, “Ohuhu”) → 0; truy vấn rỗng 13–31/10 = {vn(T["other_probe_empty_query_total_0411"])} bài; '
                 f'{T["other_probe_brand_names_empty_in_first_98"][0]}/{T["other_probe_brand_names_empty_in_first_98"][0]} bản ghi đầu có brand_names rỗng và từ khoá thật (“coloring”, “ohuhu”) trả 0 → ô tìm '
                 'chỉ khớp username, không khớp theo tên thương hiệu. Có thể bỏ sót: bài hợp tác trả phí của nhà sáng tạo khác nói về Colora (không tìm được bằng công cụ này).',
    },
    {
        'claim': 'Không thấy quảng cáo của Colora trong TikTok Creative Center Top Ads (Mỹ và 11 nước khác)',
        'proof': f'“colora” Mỹ 7 ngày = 0, 30 ngày = 1 (không phải Colora), 180 ngày: total_count {T["topads_US180_total_count"]}, xem được {T["topads_US180_unique_seen"]} bằng 3 cách sắp xếp (For You, Reach, '
                 'CTR) → 0 Colora (Colorado Media School, Colorado QuitLine, mỹ phẩm…); “getcolora” 0; 24 truy vấn danh mục (coloring, colouring, color by number, adult coloring, cozy coloring, '
                 'alcohol markers, didi plums…) → 0; lệnh của repo (competitor_ads_library_pull.py --tiktok “colora:US”) chạy được ở lượt kiểm chứng: 20 quảng cáo, 6 video, 0 Colora. Đối chứng “finch” '
                 'Mỹ 180 ngày = 4 quảng cáo (gồm “Finch: Self-Care Pet”). Có thể bỏ sót: ' f'{T["topads_US180_behind_login"]}/{T["topads_US180_total_count"]} kết quả sau trang đầu cần đăng nhập '
                 '(“code=40101 msg=no permission”); Top Ads chỉ gồm quảng cáo hiệu quả cao do nhà quảng cáo cho phép hiển thị.',
    },
    {
        'claim': 'Không thấy quảng cáo của Colora trong LinkedIn Ad Library',
        'proof': 'Lọc ngày 13–31/10: nhà quảng cáo “Colora” → 205 quảng cáo (196 ở Mỹ) của “Colorado…”, 1 tên gần “Colorau Produções” (không phải Colora); “Colora Inc”, “Colora LLC”, '
                 '“Colora Coloring Community”, “Didi Plums”, “Colora app” → không kết quả (đã xem trang “No results found”); từ khoá “coloring app” 254 và “adult coloring” 35 quảng cáo → 0 khớp tên Colora; '
                 'đối chứng Duolingo 2 quảng cáo (lọc ngày). Có thể bỏ sót: tên đăng ký khác; LinkedIn là kênh B2B nên khả năng thấp (T4).',
    },
    {
        'claim': 'Không thấy quảng cáo của Colora trong Snap Ads Gallery',
        'proof': f'{L["snap_queries_n"]} truy vấn ({L["snap_colora_family_n"]} tên + 5 đối chứng): “Colora”/“colora” → {L["snap_Colora_ads"]} quảng cáo của {L["snap_Colora_accounts_n"]} tài khoản “Colorado…”; '
                 f'{L["snap_colora_family_zero_n"]} tên (Colora Inc/LLC/Labs/App/Coloring, getcolora, Ume Labs, AF10, AF10 S.R.L., Didi Plums…) → 0, không lỗi giới hạn tốc độ. Đối chứng dương: Supercell, '
                 'Spotify, King, Calm đều 60 quảng cáo; Duolingo 0 (không có trong kho EU của Snap) nên kho không đầy đủ. Đã xem trang tìm “Colora”: quảng cáo bị gỡ (“Rejected”) hiện “N/A” cho nhà '
                 'quảng cáo, không tìm được theo tên. Có thể bỏ sót: ngoài EU/vài khu vực; tên nhà trả tiền phải đúng chính tả.',
    },
    {
        'claim': 'Không thấy quảng cáo của app Colora trong Pinterest Ads Repository (nhà quảng cáo “colora” = colora.be)',
        'proof': f'Quét “colora” {P["scan_colora_countries_n"]} nước, cửa sổ 13–31/10 → chỉ Bỉ ({P["pins_n"]} pin colora.be, đã xem ảnh); “Colora App” → 0 ở {P["scan_colora_countries_n"]} nước; gợi ý tên “Colora App/Coloring/Labs/'
                 'Studio/Community/Adult/Inc/Social”, “Get Colora”, “Try Colora”, “Ume Labs”, “AF10”, “AF10 S.r.l.”, “getcolora”, “Didi Plums” → rỗng (gợi ý lấy từ chỉ mục tên nhà quảng cáo nên tên app sẽ hiện '
                 f'bất kể ngày). Đối chứng Temu.France {P["control_Temu_France_0411"]} quảng cáo (29/10–04/11). Có thể bỏ sót: chỉ cửa sổ ≤ 31 ngày chạy (61 ngày trở lên trả rỗng im lặng) nên các tháng trước 13/10 chưa quét; '
                 'phủ EU + BR, NO, TR.',
    },
    {
        'claim': 'Không thấy quảng cáo của app Colora trong Microsoft Ad Library (Bing, EU/EEA)',
        'proof': f'Nhà quảng cáo “Colora” → {L["msft_Advertisers_Colora_returned_0411"]}–{L["msft_Advertisers_Colora_collector"]} nhà (trần 24 mỗi lệnh; Colorauto, Colorama, “Colorado …”); {L["msft_Advertisers_zero_n"]} tên khác '
                 '(Colora: Adult Coloring Book, getcolora, getcolora.com, Ume Labs, AF10, Didi Plums, Ohuhu Palette Generator, “coloring app”…) → 0; quảng cáo theo chữ “Colora” 13–31/10 → 132 quảng cáo/22 nhà quảng cáo, 0 trỏ tới app; '
                 'chữ “coloring app” 240, “colouring app” 240, “adult coloring book” 144 → 0 dấu hiệu getcolora/6755427681. Có thể bỏ sót: chỉ EU/EEA; tìm theo chữ không theo đích.',
    },
    {
        'claim': 'Kết quả “0 quảng cáo” của X Ads Repository cho Colora/Ume Labs KHÔNG mang thông tin (không phải bằng chứng vắng mặt)',
        'proof': f'ads-search {X["collector_countries_n"]} nước EU × 5 handle (13–31/10) = 0, nhưng kho không trả quảng cáo của nhà quảng cáo đối chứng nào sau 11/2025: {X["cutoff_series_n"]} bộ × 18 tháng, lần cuối có dữ liệu '
                 f'{X["cutoff_latest_nonzero_month_any_series"]} (Amazon DE 5 quảng cáo/tháng 06–11/2025; từ 12/2025 đến 11/2026 = 0); 8 nhà quảng cáo lớn (Amazon, Booking, Spotify, SamsungMobile, McDonalds, Netflix, '
                 'duolingo…) cũng 0 ở 27/10–03/11; tệp CSV chính thức 404 ở ads.x.com, ton.x.com, ton.twitter.com; x.com trả 403.',
    },
    {
        'claim': 'Chưa tìm thấy thư viện quảng cáo công khai tìm theo nhà quảng cáo của Reddit (không suy diễn Colora có/không chạy ở Reddit)',
        'proof': '15 URL (reddit.com/ad-library, /ads-library, adlibrary.reddit.com, ads.reddit.com/transparency, redditinc.com/policies/digital-services-act, /policies/ad-transparency, '
                 'business.reddit.com/ads-transparency, redditinc.com/dsa…) → “Page not found”/404/chuyển về trang chủ; 6 truy vấn trong trợ giúp của Reddit không liệt kê được tiêu đề; tìm web: bài thương mại (01/2026) nói Reddit chưa có thư viện '
                 'công khai như Meta/Google (T3). Có thể bỏ sót: thư viện tồn tại ở địa chỉ chưa thử; đây là “không thấy”, không phải “không có”.',
    },
    {
        'claim': 'Trang chủ getcolora.com không gắn thẻ/pixel quảng cáo (Meta, TikTok, Google Ads/Tag Manager, Snap, Pinterest, X, AppsFlyer, Adjust, Branch…)',
        'proof': 'HTML trang chủ lưu 04/11 (13,1 KB): 0/12 mẫu thẻ khớp; chỉ 1 script bên thứ ba trong mã nguồn (Fathom); Playwright thấy 4 host bên thứ ba (Fathom, Cloudflare Insights, toolbox.marketingtools.apple.com, play.google.com); '
                 '/sitemap.xml 404; trang cookies tự khai không dùng cookie phân tích/quảng cáo/theo dõi. Có thể bỏ sót: quảng cáo dẫn thẳng tới cửa hàng không cần thẻ web; chỉ kiểm trang chủ và /support.',
    },
]

# ------------------------------------------------------------------ bản đồ năng lực
capability_map = [
    {'what': 'Apple Ad Repository (25 nước EU; truy vấn theo App/Developer)', 'status': 'chạy được',
     'note': 'Đường dữ liệu chính thức không lỗi qua ≈ 60 lệnh (giãn 2 giây/lệnh); giao diện bị “HTTP 429” (trả trang HTML) sau ≈ 3 lệnh liên tiếp. Giới hạn: không Mỹ/Anh/Thụy Sĩ/Litva/Malta; dữ liệu tới 30/10 (trễ 5 ngày); chỉ ngày/vị trí/định dạng/nước.'},
    {'what': 'Apple Ads ngoài EU (Mỹ, Anh, Canada, Úc)', 'status': 'chặn-vì không có thư viện công khai',
     'note': 'Trang kho: “Search and view Apple-delivered ads on the App Store in select European countries and regions.”'},
    {'what': 'Google Ads Transparency Center (toàn cầu; tên + miền)', 'status': 'chạy được',
     'note': 'Gọi dữ liệu công khai từ trong trang + đọc giao diện; giới hạn: nhà quảng cáo đã xác minh (+ chưa xác minh ở châu Âu/Thổ Nhĩ Kỳ), tối đa 5 biến thể/quảng cáo, trễ 48–72 giờ.'},
    {'what': 'Google: lọc quảng cáo cài đặt app (UAC) theo loại chiến dịch / theo app', 'status': 'chặn-vì không có bộ lọc',
     'note': 'Bộ lọc chỉ có nền tảng và định dạng; quảng cáo app không gắn miền (miền apps.apple.com → 0).'},
    {'what': 'TikTok Commercial Content Library — Ad Library (33 vùng)', 'status': 'chạy được',
     'note': 'Cần tái dùng tiêu đề x-ccl-str do trang sinh; lỗi thoáng qua “HTTP 421: system busy”, “Internal Server Error (HTTP 500)”; không phủ Mỹ.'},
    {'what': 'TikTok Commercial Content Library — Other commercial content', 'status': 'một phần',
     'note': 'Chạy ổn định nhưng ô tìm chỉ khớp username, không khớp theo tên thương hiệu.'},
    {'what': 'TikTok Creative Center Top Ads', 'status': 'một phần',
     'note': 'Lệnh của repo lần đầu: “Page.goto: Timeout 60000ms exceeded … waiting until "networkidle"”; chạy lại ở lượt kiểm chứng được (20 quảng cáo, 6 video, 0 Colora) nên là lỗi thoáng qua; phần sau trang đầu (18/54): “code=40101 msg=no permission” (cần đăng nhập).'},
    {'what': 'LinkedIn Ad Library', 'status': 'chạy được', 'note': 'Lọc theo ngày và nước; đối chứng Duolingo 2 quảng cáo (lọc ngày).'},
    {'what': 'Snap Ads Gallery', 'status': 'chạy được',
     'note': '“Too many requests” (HTTP 429) sau ≈ chục lệnh; các tên chính đã xong trước đó; quảng cáo bị gỡ hiện “N/A” nên không tìm được theo tên.'},
    {'what': 'Pinterest Ads Repository', 'status': 'một phần',
     'note': '“HTTP 403: Invalid Resource Request” (thiếu tiêu đề), “HTTP 429”; cửa sổ ≥ 61 ngày trả rỗng im lặng (HTTP 200, n=0) nên chỉ cửa sổ ≤ 31 ngày hợp lệ.'},
    {'what': 'Microsoft Ad Library (Bing, EU/EEA)', 'status': 'chạy được', 'note': 'Trần 24 nhà quảng cáo mỗi lệnh; tìm theo chữ, không theo đích.'},
    {'what': 'X Ads Repository (EU)', 'status': 'một phần',
     'note': 'API trả HTTP 200 nhưng kho không có dữ liệu sau 11/2025 cho nhà quảng cáo nào; CSV “HTTP 404” (ads.x.com, ton.x.com, ton.twitter.com); x.com/getcolora “HTTP 403”; Wayback {"archived_snapshots": {}}.'},
    {'what': 'Reddit — thư viện quảng cáo công khai', 'status': 'chặn-vì không tìm thấy thư viện',
     'note': '“Page not found” / “Sorry, this page was not found.” / chuyển về trang chủ ở 15 URL; chưa chứng minh là không tồn tại.'},
    {'what': 'Trang tổng hợp quảng cáo thương mại (BigSpy, PiPiAds, Minea, SocialPeta, Similarweb, Semrush, AppMagic)', 'status': 'chặn-vì đăng nhập/trả phí',
     'note': 'BigSpy “Bad gateway Error code 502”; PiPiAds/Minea “Login Sign Up”; Similarweb “403 ERROR | The request could not be satisfied. | Request blocked.”; Semrush “It looks like this page doesn\'t exist.” (404); AppMagic “Log in to unlock”.'},
    {'what': 'AppGoblin, mwm.ai (số ước lượng, không có dữ liệu quảng cáo)', 'status': 'chạy được',
     'note': 'AppGoblin Ad Creatives: “No ad creatives found”; đường dẫn tab app-ads của AppGoblin lượt 04/11 trả 404 (sai địa chỉ), dùng bản lưu 03/11.'},
    {'what': 'Tín hiệu chính chủ getcolora.com (chính sách, cookies, app-ads.txt, ads.txt, HTML, mạng bên thứ ba)', 'status': 'chạy được', 'note': 'Đọc trực tiếp, không đăng nhập.'},
    {'what': 'Tải video quảng cáo + bóc khung hình/chữ/lời thoại', 'status': 'chưa-thử-vì không có quảng cáo video của Colora ngoài Meta',
     'note': 'Mẫu quảng cáo Apple là ảnh tĩnh, đã xem trực tiếp (T1).'},
    {'what': 'Ad intelligence của Sensor Tower / AppTweak (chi tiêu, share of voice theo mạng)', 'status': 'chưa-thử-vì bị cấm theo luật dự án',
     'note': 'Đã quét CSV có sẵn: Raw Data/Market Metrics 3.703 tệp, 0 tệp quảng cáo (chi tiêu/mẫu quảng cáo/share of voice) của Colora — 3 tệp “creatives” là của Nhật/Việt, không chứa “colora”; các tệp AppTweak nhắc “colora” là từ khoá/siêu dữ liệu ASO (theo tên tệp, ≤ 25/09); sổ manifests/data-lake.jsonl 0 dòng nhắc Colora/6755427681.'},
    {'what': 'Meta Ad Library', 'status': 'chưa-thử-vì thuộc kênh ads_meta', 'note': '—'},
    {'what': 'Hồ sơ X, YouTube, TikTok, Instagram của Colora', 'status': 'chưa-thử-vì thuộc kênh khác', 'note': 'Kênh này chỉ ghi nhận sự tồn tại của handle @getcolora.'},
]

# ------------------------------------------------------------------ câu hỏi mở
open_questions = [
    {'question': 'Colora có chạy Apple Ads ở Mỹ, Anh, Canada, Úc (và từ khi nào)?',
     'missing_field': 'ngày bắt đầu/kết thúc, vị trí và định dạng quảng cáo Apple theo nước ngoài EU (Apple chỉ công bố EU)',
     'source_to_get_it': 'Không có thư viện công khai; chỉ quan sát trực tiếp nhãn “Ad” trong kết quả tìm kiếm App Store từng nước (không có lịch sử). Dữ liệu Sensor Tower/AppTweak bị cấm theo luật dự án.'},
    {'question': 'Có quảng cáo Apple ở Hà Lan hoặc nước EU khác trong 30–31/10 và sau đó không?',
     'missing_field': 'bản ghi kho Apple cho ngày ≥ 2026-10-30 (kho trễ 5 ngày)',
     'source_to_get_it': 'adrepository.apple.com (đường dữ liệu chính thức): truy vấn lại App 6755427681 và Developer 1853816863 từ ≈ 05–06/11/2026, khi dataEndDate ≥ 2026-10-31 (kho trễ 5 ngày).'},
    {'question': 'Quảng cáo Apple Hà Lan 14–16/09 hiển thị bằng tiếng Anh hay tiếng Hà Lan, và bộ ảnh khi đó có phải bộ ảnh trang App Store cùng ngày không?',
     'missing_field': 'ngôn ngữ hiển thị thực tế; tên, phụ đề, ảnh của trang App Store NL/GB ngày 14–16/09 (kho chỉ có bản mặc định en-GB, 0 biến thể ngôn ngữ; trang NL ngày 03/11 đã có tên “Colora: Kleurboek Volwassenen”, phụ đề “Kleurplaten, echt markergevoel”)',
     'source_to_get_it': 'Bản lưu Wayback của apps.apple.com/nl/app/id6755427681 và /gb/ (chưa thử vì thuộc kênh ios); lịch sử siêu dữ liệu ASO của kênh ios.'},
    {'question': 'Colora có trả tiền cho nhà sáng tạo TikTok (Spark Ads, nhãn thương mại) để nói về app không?',
     'missing_field': 'nhãn thương mại và brand_names của bài do nhà sáng tạo đăng; ô tìm “Other commercial content” chỉ khớp username',
     'source_to_get_it': 'Danh sách username nhà sáng tạo có bài nhắc Colora trong digest tt_yt/earned → tra từng username ở tab “Other commercial content” của library.tiktok.com.'},
    {'question': '@getcolora trên X có phải tài khoản của app/AF10 S.r.l. không?',
     'missing_field': 'bio, website, bài đầu của hồ sơ; liên kết X trên getcolora.com (không có) hoặc trong mô tả cửa hàng (không nêu)',
     'source_to_get_it': 'x.com/getcolora (403 khi không đăng nhập) hoặc đoạn trích kết quả công cụ tìm kiếm/bản lưu cache; chưa thử vì thuộc kênh mạng xã hội.'},
    {'question': 'Số lượt hiển thị và chi tiêu của 3 quảng cáo Apple Hà Lan là bao nhiêu?',
     'missing_field': 'impressions, chi tiêu, CPI theo ngày của chiến dịch',
     'source_to_get_it': 'Không công khai (kho chỉ có ngày/vị trí/định dạng/nước); App Store Connect và Apple Search Ads của chính Colora (không truy cập); Sensor Tower/AppTweak bị cấm.'},
    {'question': 'Chính sách quyền riêng tư trước 24/09/2026 liệt kê hạ tầng quảng cáo khác không?',
     'missing_field': 'bản /legal/privacy trước 24/09/2026 để so danh sách đối tác (kênh web ghi “không có bản lưu cũ để so”)',
     'source_to_get_it': 'Wayback Machine getcolora.com/legal/privacy (chưa thử ở kênh này).'},
]

# ------------------------------------------------------------------ số đã dùng
numbers_used = [
    f'Số quảng cáo Apple Ads của Colora trong kho EU (App 6755427681, 365 ngày) = {A["n_ads_rest_app_last_year"]} (đường dữ liệu chính thức, đọc 04/11; giao diện 03/11 cũng {A["n_ads_graphql_0311"]})',
    f'Số quảng cáo theo Developer 1853816863 (Ume Labs) = {A["n_ads_rest_dev_last_year"]}, cùng 3 mã quảng cáo với App (tự so; đọc 04/11)',
    f'Ngày hiển thị: 12a596b2 14/09→16/09 ({a1["days_inclusive"]} ngày); 8d66ec4d 15/09→16/09 ({a2["days_inclusive"]} ngày); 1ccd3a77 14/09→14/09 ({a3["days_inclusive"]} ngày) (kho Apple, đọc 04/11)',
    f'Số ngày khác nhau có hiển thị (hợp 3 quảng cáo) = {A["impression_days_union_n"]}; tổng ngày-quảng cáo = {A["ad_days_sum"]} (tự tính)',
    f'Khoảng cách tới đầu cửa sổ 13/10: hiển thị cuối 16/09 = {A["gap_latest_last_to_window_start_days"]} ngày; hiển thị đầu 14/09 = {A["gap_earliest_first_to_window_start_days"]} ngày (tự tính)',
    f'Phủ cửa sổ của kho Apple = {A["window_days_covered_by_repo_0411"]}/{R["window"]["days_inclusive"]} ngày ({pc(A["window_days_covered_share"])}); dataEndDate {A["data_end_recheck_0411"]} (04/11; 03/11: {A["data_end_collector_0311"]}); độ trễ kho = {A["repo_lag_days_0411_read"]} ngày (tự tính)',
    f'Quét theo nước: {A["sweep_countries_n"]} nước × {len(A["sweep_types"])} loại thực thể = {A["sweep_pairs"]} truy vấn; dương: APP|NL = 3, DEVELOPER|NL = 3 (đọc 03/11)',
    f'Đối chứng độ mới Apple (lọc 90 ngày, 04/11): NL {vn(A["control_totals_0411"]["NL"])}; DE {vn(A["control_totals_0411"]["DE"])}; FR {vn(A["control_totals_0411"]["FR"])} quảng cáo; trang 1 hiển thị cuối {A["control_max_last_page1_0411"]["NL"]}',
    f'Ảnh tài sản: 3/3 quảng cáo cùng 3 tên tệp; 3 ảnh chụp màn hình và icon giống hệt từng điểm ảnh (so bằng công cụ xử lý ảnh); băm byte icon khác nhau do siêu dữ liệu nhúng (tự tính)',
    f'Google Ads Transparency Center: {G["n_queries_unique"]} truy vấn tên (26 Colora/getcolora, 10 Ume, 9 AF10, 9 Didi/Ohuhu/Bright Agency, 1 “Cozy Pages”, 1 đối chứng) → {G["unique_advertiser_records_across_queries"]} bản ghi nhà quảng cáo (03/11; tự đếm)',
    f'Google ATC đọc lại 04/11: {G["recheck_0411_queries"]} truy vấn, {len(G["recheck_0411_queries_with_zero_advertisers"])} cho 0 nhà quảng cáo; “Colora” → {G["recheck_0411_Colora_n_adv"]} nhà quảng cáo/{G["recheck_0411_Colora_n_dom"]} miền',
    'Google ATC: 4 miền ứng viên (getcolora.com, www.getcolora.com, colora.app, didiplums.com) = 0 mẫu quảng cáo, toàn cầu và lọc Mỹ (04/11); đối chứng calm.com 40 mẫu/trang đầu, tổng báo 1.000; beehiiv.com 40, tổng 800',
    f'TikTok CCL: {T["ccl_regions_n"]} vùng; {T["full_queries_n"]} chuỗi × 2 cửa sổ = {T["full_rows"]} lượt (03/11): {T["full_rows_total_reported_capped_5000"]} chạm trần 5.000, {T["full_rows_total_reported_zero"]} bằng 0; {T["recheck_0411_runs"]} lượt kiểm chứng 04/11, ident_hits = {T["recheck_0411_ident_hits_total"]}',
    f'TikTok CCL “Colora” (chữ trong quảng cáo): tổng báo cáo {T["colora_A_0311"]["total_reported"]} (03/11; lấy được {T["colora_A_0311"]["retrieved"]}) → {T["recheck_0411_Colora_A_13oct_4nov"]["total_reported"]} (04/11; {T["recheck_0411_Colora_A_13oct_4nov"]["n_advertisers"]} nhà quảng cáo); 13–31/10 = {T["recheck_0411_Colora_strict_13_31oct"]["total_reported"]} bản ghi/{T["recheck_0411_Colora_strict_13_31oct"]["n_advertisers"]} nhà quảng cáo',
    f'TikTok CCL đối chứng Duolingo 23–31/10 = {T["recheck_0411_control_Duolingo_23_31oct"]} (04/11)',
    f'TikTok “Other commercial content”: truy vấn rỗng 13–31/10 = {vn(T["other_probe_empty_query_total_0411"])} bài (04/11); 5 từ khoá = 0; 98/98 bản ghi đầu có brand_names rỗng',
    f'TikTok Top Ads (Mỹ, “colora”, 180 ngày): total_count {T["topads_US180_total_count"]}; xem được {T["topads_US180_unique_seen"]}; cần đăng nhập {T["topads_US180_behind_login"]} (= {T["topads_US180_total_count"]} − {T["topads_US180_unique_seen"]}; tự tính); 0 Colora; 7 ngày = 0, 30 ngày = 1; “finch” = 4',
    'LinkedIn (13–31/10): nhà quảng cáo “Colora” 205 quảng cáo (196 lọc Mỹ), 0 Colora; “coloring app” 254; “adult coloring” 35; “Colora app” = No results found (03/11)',
    f'Snap: {L["snap_queries_n"]} truy vấn = {L["snap_colora_family_n"]} tên + 5 đối chứng; {L["snap_colora_family_zero_n"]} tên = 0; “Colora” = {L["snap_Colora_ads"]} quảng cáo/{L["snap_Colora_accounts_n"]} tài khoản “Colorado…”; Supercell, Spotify, King, Calm = 60; Duolingo = 0 (tự đếm từ JSON, 03/11)',
    f'Pinterest: {P["scan_colora_countries_n"]} nước; “colora” chỉ Bỉ = {P["pins_n"]} pin (bắt đầu 08–09/12/2025); “Colora App” = 0; Temu.France {P["control_Temu_France_0411"]}; ngày hiển thị cuối 30/10 (03/11 ≈16:18Z) → 30–31/10 (≈17:41Z) → 01/11 (04/11); độ trễ {P["lag_days_collector_0311"]} → {P["lag_days_verify_0411"]} ngày (tự tính)',
    'Pinterest cửa sổ: 4 và 31 ngày → Temu 24, “colora” BE 6; 61, 78, 92, 109, 184, 362 ngày → 0 (04/11 và 03/11)',
    f'Microsoft: nhà quảng cáo “Colora” {L["msft_Advertisers_Colora_returned_0411"]} (trần 24; kiểm chứng) – {L["msft_Advertisers_Colora_collector"]} (thu thập); quảng cáo theo chữ “Colora” 13–31/10 = 132/22 nhà quảng cáo, 0 trỏ tới app; “coloring app” 240; “colouring app” 240; “adult coloring book” 144',
    f'X: 5 handle × {X["collector_countries_n"]} nước × cửa sổ 13–31/10 = 0; khảo sát điểm cắt {X["cutoff_series_n"]} bộ × 18 tháng: lần cuối có dữ liệu {X["cutoff_latest_nonzero_month_any_series"]}; Amazon DE 33 quảng cáo (06–11/2025), {X["cutoff_months_zero_after_latest_for_amazon_DE"]} tháng sau = 0 (tự tính từ nhật ký)',
    f'X: @getcolora id 1953451227267649536 → ngày tạo ≈ {X["handles"]["getcolora"]["created_from_id_T4"]} (T4; tính lại từ mã snowflake); @Coloraapp ≈ {X["handles"]["Coloraapp"]["created_from_id_T4"]}; @colora_official ≈ {X["handles"]["colora_official"]["created_from_id_T4"]}; @UmeLabs ≈ {X["handles"]["UmeLabs"]["created_from_id_T4"]}; @colora_app id cũ (không suy được ngày)',
    f'AppGoblin (04/11 = 03/11): {AG["appgoblin_0411"]["installs"]} installs; {AG["appgoblin_0411"]["ratings"]} ratings; {AG["appgoblin_0411"]["mau"]} MAU; {AG["appgoblin_0411"]["revenue"]}/tháng; IAP {AG["appgoblin_0411"]["iap_share"]}% / Ad {AG["appgoblin_0411"]["ad_share"]}%; tuần {AG["appgoblin_0411"]["weekly"]}, tháng {AG["appgoblin_0411"]["monthly"]}; SDK quét {AG["appgoblin_0411"]["sdk_scan_date"]}; app-ads crawl 2026-09-21: 2 dòng (T3)',
    f'mwm.ai: TOTAL RATINGS {AG["mwm_total_ratings_0311"]} (03/11) → {AG["mwm_total_ratings_0411"]} (04/11): +{AG["mwm_ratings_delta_0311_0411"]} (+{pc(AG["mwm_ratings_delta_pct"])}; tự tính); hạng 30+ Outside top 30 · US Free · Lifestyle; DOWNLOADS 10k+; USER RATING 4.7 (T3)',
    f'iTunes lookup {IT["storefront_rows"]} cửa hàng (03/11 10:28Z): {IT["storefronts_with_count"]} có số; tổng {IT["sum_userRatingCount"]}; US {IT["us"]} ({pc(IT["us_share"])}); GB {IT["gb"]} ({pc(IT["gb_share"])}); NL {IT["nl"]} ({pc(IT["nl_share"])}); EU-25 có trong tệp ({IT["eu25_present_n"]}/25 nước) ≥ {IT["eu25_sum_lower_bound"]} (≥ {pc(IT["eu25_share_lower_bound"])}) (tự tính)',
    f'AppGoblin 186 so với US {IT["us"]}: {pc(AG["appgoblin_ratings_vs_us_store_pct"])} thấp hơn; mwm.ai 411 so với tổng {IT["sum_userRatingCount"]}: {pc(AG["mwm_0311_vs_store_sum_pct"])} thấp hơn (tự tính; T3 so với T2)',
    f'Chính sách quyền riêng tư/Điều khoản: Last updated {H["privacy"]["last_updated"]} (hiệu lực {H["privacy"]["effective"]}); Cookies/DMCA {H["cookies"]["last_updated"]}; cập nhật trước cửa sổ {H["privacy_updated_days_before_window"]} ngày (Cookies/DMCA {H["cookies_updated_days_before_window"]} ngày), sau quảng cáo Apple cuối {H["privacy_updated_days_after_last_apple_ad"]} ngày (tự tính; đọc 04/11)',
    f'app-ads.txt = {len(H["app_ads_txt_lines"])} dòng (Google pub-9680925885058728; Meta 494529927589568); ads.txt = {len(H["ads_txt_lines"])} dòng; HTML trang chủ 0/12 mẫu thẻ quảng cáo; mạng bên thứ ba 4 host (04/11)',
    f'So thứ tự: Apple bắt đầu 14/09; Page Facebook tạo 14/09; Meta sớm nhất 18/09 → Apple trước Meta {I["apple_first_to_meta_earliest_days"]} ngày; Apple hiển thị cuối trước Meta {I["apple_last_to_meta_earliest_days"]} ngày (tự tính; nguồn Meta: kênh ads_meta)',
    'Meta Mỹ theo manifest kéo 16/10: 2 mã bắt đầu 21/09; manifest 17/10: 3 mã bắt đầu 07–08/10 (Raw Data/UA/Competitor Ads)',
    f'Cửa sổ nghiên cứu = {R["window"]["days_inclusive"]} ngày (13–31/10/2026, gồm hai đầu)',
]

# ------------------------------------------------------------------ hiệu chỉnh đã áp
corrections_applied = [
    'ads-04 (Pinterest): bỏ khẳng định “kết thúc 30/10/2026”. Ngày hiển thị cuối trong kho tăng theo từng lần làm mới: 30/10 (thu thập 03/11 ≈16:18Z, 6/6 pin) → 30–31/10 (kiểm chứng 03/11 ≈17:41Z) → 01/11 (04/11, 6/6 pin); độ trễ kho 4 → 3 ngày (tự tính). Ngày kết thúc thật chưa biết (≥ 01/11). Dòng mốc thời gian đặt date_utc = 2026-11-01, in_window = false, boundary_flag = true.',
    'ads-04: nhà quảng cáo “colora” = hãng sơn/nội thất colora.be (Bỉ), mentions_colora = no → loại khỏi mọi thống kê Colora; coverage.items_in_window = 1 của agent thu thập thực tế là 0 mục Colora. Giữ đúng 1 dòng mốc thời gian với colora_related = no để agent tổng hợp thấy lý do loại.',
    'ads-04: URL https://ads.pinterest.com/ads-repository/ là trang chung của kho, không phải liên kết tới pin — ghi rõ trong dòng mốc thời gian.',
    'Ngưỡng cửa sổ rỗng im lặng của kho Pinterest: “≥ ~92 ngày” → cửa sổ 31 ngày còn chạy, 61 ngày trở lên trả 0 (Temu.France 24 → 0; “colora” Bỉ 6 → 0); ngưỡng thật nằm trong 32–60 ngày, chưa dò (tính lại từ v_pinterest_window.json).',
    'Phủ thời gian của kho Apple: “tới 29/10” (đọc 03/11) → dataEndDate 2026-10-30 (đọc 04/11): phủ 18/19 ngày của cửa sổ; ngày 30/10 có thể chưa đủ (trang 1 các nước đối chứng vẫn có hiển thị cuối 29/10); 31/10 chưa phủ. Kết luận “không thấy 13–29/10” mở rộng thành “13–30/10”; độ trễ kho 5 ngày (tự tính).',
    'Tiền đề “Meta từ 21/09 theo báo cáo nền” (headline cuối của agent thu thập): hai báo cáo nền ghi “từ ít nhất 18/09” (comms 15/10 dòng 63, 114, 137; imc 17/10 dòng 927; “18-21/09” ở dòng 869 là một khoảng ngày, không phải ngày bắt đầu). 21/09 là ngày bắt đầu của 2 mã Meta Mỹ trong lần kéo 16/10 (manifest colora-20261007, tự đọc lại). Dùng: Meta sớm nhất 18/09 (mọi nước), Mỹ 21/09; Apple Hà Lan (14–16/09) đứng trước cả hai.',
    'profile_deltas[1]: nguồn dòng 135, 242 (báo cáo 15/10) và 316 (báo cáo 17/10) nói về Lake, không phải Colora; câu “Apple Search Ads/App campaign không có thư viện” là giới hạn chung. Ý “nền không có dữ liệu quảng cáo Apple của Colora” vẫn đúng (grep 0 khớp trong 2 báo cáo) — dùng ý này, không dùng dòng dẫn.',
    'TikTok Commercial Content Library, truy vấn “Colora” (chữ trong quảng cáo): “9–21 kết quả” của agent thu thập → tổng báo cáo 33 (03/11; chỉ lấy được 9) và 34 (04/11; lấy đủ, 13 nhà quảng cáo); riêng 13–31/10: 17 bản ghi/9 nhà quảng cáo. Mọi bản ghi là chữ “colora” tiếng Ý/Rô-ma-ni/Tây Ban Nha hoặc hashtag; 0 khớp danh tính trong 20 lượt kiểm chứng.',
    'TikTok CCL, “Ume Labs”: số kết quả dao động 380 ↔ 5.000 vì khớp mờ theo từ — không dùng làm số đếm quảng cáo của Ume Labs.',
    'TikTok “Other commercial content”: kết luận “không thấy” hạ xuống “không thấy theo username” (98/98 bản ghi đầu của truy vấn rỗng có brand_names rỗng; từ khoá thật “coloring”, “ohuhu” trả 0 → ô tìm chỉ khớp username).',
    'ads-02 và ads-03: “URL chưa mở riêng” → đã mở 04/11, hai trang chi tiết hiển thị đúng ngày; ba quảng cáo dùng chung 3 tên tệp ảnh, 3 ảnh chụp màn hình và icon giống hệt từng điểm ảnh (tự so bằng công cụ xử lý ảnh; băm byte của icon khác nhau do siêu dữ liệu nhúng). Ảnh chụp trang chi tiết 03/11 chỉ là vòng xoay tải (lỗi tải khi chụp).',
    'ads-07 (mwm.ai): TOTAL RATINGS 411 (03/11) → 424 (04/11), +13 (+3,2%) do ngày đọc; các trường khác không đổi.',
    'ads-06 (AppGoblin): số 04/11 giống 03/11; “186 ratings” thấp hơn lượt đánh giá cửa hàng Mỹ (255, 03/11) 27,1% → số mô hình hoá/trễ (T3).',
    'Mục sót đưa vào từ kiểm chứng: ao-v-01 (chính sách/Điều khoản 24/09), ao-v-02 (app-ads.txt/ads.txt), ao-v-03 (web không pixel quảng cáo). Ngày của ao-v-02 và ao-v-03 đặt 03/11 (ngày quan sát đầu tiên do lượt kiểm trước và kênh web đã đọc) thay vì 04/11 trong bản kiểm chứng.',
    'X: “0 quảng cáo cho 5 handle ở 27 nước EU” từ “chưa diễn giải” thành “không diễn giải được” có nguyên nhân (kho X không trả quảng cáo của nhà quảng cáo đối chứng nào sau 11/2025: Amazon DE 33 quảng cáo 06–11/2025, 0 trong 12 tháng liên tiếp tới 11/2026; 5 bộ × 18 tháng) → không đưa vào vắng mặt như bằng chứng.',
    'Reddit: 3 URL → 15 URL + 6 truy vấn trong trợ giúp: không thấy thư viện công khai; giữ “chưa tìm thấy”, không “không tồn tại”.',
    'Microsoft Ad Library, số nhà quảng cáo “Colora”: 28 (thu thập) so với 24 (kiểm chứng; trần top = 24 mỗi lệnh) — ghi “24–28”; không đổi kết luận (toàn “Colorado…”, Colorauto, Colorama…).',
    'Pinterest, số gợi ý tên “Colora”: 46 (03/11) → 48 (04/11); không đổi kết luận.',
    'Snap: tóm tắt kiểm chứng ghi “20 tên”; đếm lại từ JSON: 22 truy vấn (17 tên + 5 đối chứng); 15/17 tên cho 0, 2 tên cho 35 quảng cáo của 8 tài khoản “Colorado…”. Thêm điều chưa ai ghi: quảng cáo bị gỡ (“Rejected”) hiện “N/A” cho nhà quảng cáo nên không tìm được theo tên (đã xem trang).',
    'iTunes: tóm tắt kiểm chứng ghi “US 259/≈480”; tệp iTunes lookup 03/11 trên đĩa cho US 255 và tổng 502 trên 38 cửa hàng có số (45 cửa hàng đã tra) → dùng 255/502 = 50,8% (259 là số đọc 04/11, không có tệp trên đĩa; “≈480” không tái hiện được).',
    'Lệnh của repo competitor_ads_library_pull.py (--tiktok “colora:US”): “0 dòng manifest vì hết hạn” của agent thu thập → chạy lại được ở lượt kiểm chứng (20 quảng cáo, 6 video: Colorado Media School ×3, LandApp ×2, 1 quảng cáo phòng đập đồ ở Denver; 0 Colora); lỗi “networkidle” là thoáng qua, không phải chặn cứng.',
    'Đề bài ghi “Apple Search Ads / Google UAC không có thư viện công khai”: đính chính (theo thu thập, được kiểm chứng): Apple CÓ kho công khai cho EU (25 nước); Google đưa quảng cáo app của nhà quảng cáo đã xác minh vào Ads Transparency Center; “không có thư viện” chỉ đúng cho Mỹ (và Anh với Apple).',
    'Dữ liệu cá nhân: tài khoản X id cũ 21163198 là tài khoản cá nhân — đã loại, không nêu trong digest.',
]

digest = {
    'channel': 'ads_other',
    'meta': {
        'agent': 'chốt kênh ads_other (Quảng cáo ngoài Meta)',
        'window_utc': '2026-10-13T00:00:00Z .. 2026-10-31T23:59:59Z',
        'read_date_collector': '2026-11-03',
        'read_date_verifier': '2026-11-04',
        'closed_on': '2026-11-04',
        'date_basis': 'Mốc thời gian có độ phân giải ngày (kho Apple, Pinterest, chính sách ghi ngày, không ghi giờ); mốc cách biên cửa sổ ≤ 12 giờ ở độ phân giải ngày gồm 12/10, 13/10, 31/10, 01/11 → boundary_flag. Số công khai (lượt đánh giá, tải, xếp hạng) là số tại ngày đọc 03–04/11, không phải số trong cửa sổ.',
        'tier_scale': 'T1 đã tự mở xem ảnh/trang và đọc nội dung; T2 ngày/số do nền tảng trả, chưa xem hình; T3 bên thứ ba; T4 suy luận (khác Cổng 2 của analysis-integrity)',
        'closer_opened': [
            'Bảng icon + 3 ảnh chụp màn hình của quảng cáo Apple (apple_repo/sheet_colora_apple_ad_assets.png)',
            'Apple Ad Repository: danh sách 90 ngày (“Showing 1-3 of 3 ads found”, 3 thẻ) và trang chi tiết quảng cáo 12a596b2 (04/11)',
            'Google Ads Transparency Center: trang miền getcolora.com (“0 ads”, “No ads found”) và trang kết quả tên “Colora” (“Showing 86 results for Colora”)',
            'TikTok Commercial Content Library (giao diện): Germany + “Colora” → “Total ads: 0”',
            'LinkedIn Ad Library: “Colora app” → “No results found”',
            'Snap Ads Gallery: tìm “Colora”',
            'Bảng 6 pin Pinterest của colora.be',
            'Trang chủ getcolora.com (04/11); văn bản chính sách quyền riêng tư, Điều khoản, cookies, DMCA, app-ads.txt, ads.txt, robots.txt, HTML trang chủ',
            'Văn bản AppGoblin (tổng quan, Ad Creatives, app-ads) và mwm.ai; JSON kho Apple, X, Pinterest, Microsoft, Snap, LinkedIn, TikTok CCL/Top Ads',
        ],
        'scripts': ['synthesis/_scripts/recompute_ads_other.py', 'synthesis/_scripts/build_digest_ads_other.py'],
        'recompute_output': 'synthesis/_scripts/recompute_ads_other_output.json',
    },
    'channel_verdict': 'Trong 13–31/10/2026 không thấy hoạt động quảng cáo trả phí nào của Colora ngoài Meta (0 mục Colora có ngày trong cửa sổ; kho Apple phủ tới 30/10) '
                       '[T1; mức tin trung bình ở EU/EEA, không kiểm được ở Mỹ ngoài Google và Top Ads]. Dấu vết ngoài Meta duy nhất: 3 quảng cáo Apple Ads ở Hà Lan, hiển thị '
                       '14–16/09/2026, trước cửa sổ 27–29 ngày [T1; cao]. Nguồn chính chủ: Colora bán quảng cáo trong app (AdMob + Meta Audience Network) và đo cài đặt iOS bằng '
                       'AppsFlyer có chuyển sự kiện cho Meta Ads; nhãn ngày cập nhật của chính sách vẫn là 24/09 trong cửa sổ [T1].',
    'timeline': timeline,
    'findings': findings,
    'vs_baseline': vs_baseline,
    'verified_absences': verified_absences,
    'capability_map': capability_map,
    'open_questions': open_questions,
    'numbers_used': numbers_used,
    'corrections_applied': corrections_applied,
}

# ------------------------------------------------------------------ kiểm tra hình thức trước khi ghi
for k in ('timeline', 'findings', 'vs_baseline', 'verified_absences', 'capability_map', 'open_questions', 'numbers_used', 'corrections_applied'):
    assert digest[k], k
assert len(findings) <= 8
assert all(f['claim'] and f['evidence'] and f['tier'] and f['confidence'] and f['alternative_explanations'] and f['data_needed'] for f in findings)
assert all(set(e) >= {'date_utc', 'in_window', 'actor', 'event', 'tier', 'refs', 'url', 'verification', 'colora_related', 'same_event_key'} for e in timeline)
assert len({e['same_event_key'] for e in timeline}) == len(timeline), 'same_event_key trùng'
assert not any(e['in_window'] for e in timeline), 'kênh này không có mục trong cửa sổ — kiểm lại'
assert all(c['status'] and c['what'] for c in capability_map)
assert all(q['question'] and q['missing_field'] and q['source_to_get_it'] for q in open_questions)
for e in timeline:
    assert e['tier'] in TIERS
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(digest, f, ensure_ascii=False, indent=1)
print('OK ->', OUT)
print('timeline', len(timeline), '| findings', len(findings), '| vs_baseline', len(vs_baseline), '| absences', len(verified_absences),
      '| capability', len(capability_map), '| open_q', len(open_questions), '| numbers', len(numbers_used), '| corrections', len(corrections_applied))
