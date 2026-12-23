# -*- coding: utf-8 -*-
"""Dựng digest_ios.json từ kết quả thu thập + kiểm chứng + số tính lại (ios_recompute_output.json).

Mọi số trong chuỗi văn bản lấy từ R (đầu ra ios_recompute.py) qua vn()/ints, có assert đối chiếu.
Chạy: python -I -X utf8 ios_build_digest.py   (sau ios_recompute.py)
"""
import json
import os

os.environ.setdefault("PROJECT_CODE", "AA")
SYN = "C:/QH/products/AA/Audited/research/colora_comms_20261013_20261031/synthesis"
R = json.load(open(SYN + "/_scripts/ios_recompute_output.json", encoding="utf-8"))
OUT = SYN + "/digest_ios.json"


def vn(x, nd=1):
    """Số kiểu Việt: dấu phẩy thập phân."""
    return f"{x:.{nd}f}".replace(".", ",")


def th(n):
    """Số nguyên có dấu chấm nghìn."""
    return f"{n:,}".replace(",", ".")


def yn(b):
    return "có" if b else "không"


def h(lst):
    """[138,14,3,3,0] -> '138/14/3/3/0'."""
    return "/".join(str(x) for x in lst)


V, RV, RT, SF, RK, RSS, IAP, CPPX = R["versions"], R["reviews"], R["ratings_us"], R["storefronts"], R["ranks_appgoblin_t3"], R["ranks_apple_rss_0311_t2"], R["iap"], R["cpp_pixel"]
AGW = R["appgoblin_weekly_t3"]
XADS = R["ads_meta_crossref_t4"]
US_F, US_G = RK["us_free_ipad"], RK["us_grossing_ipad"]

d_start, d_end, d_read = vn(V["latest_to_window_start_days"]), vn(V["latest_to_window_end_days"]), vn(V["latest_to_read_days"])
b = V["blocks_19d"]
inc = RT["increment_hist_5to1"]
URL_US = "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681"

TIER_SCALE = "Thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): T1 = đã tự mở xem ảnh/khung hình/trang; T2 = ngày/số/chú thích do nền tảng trả, chưa xem hình; T3 = bên thứ ba; T4 = suy luận của người viết."

# ------------------------------------------------------------------ KẾT LUẬN KÊNH
VERDICT = (
    f"Trong 13–31/10/2026 (UTC), App Store của Colora (iOS) không có hoạt động phát hành hay chỉnh trang nào quan sát được: không bản mới "
    f"({SF['n_with_app']}/{SF['n_with_app']} cửa hàng có app vẫn ở 1.0.27, phát hành 09/10 15:21Z, cách hết cửa sổ {d_end} ngày; nhịp phát hành {b['05-23/09']} → {b['24/09-12/10']} → {b['13-31/10']} bản qua ba khối 19 ngày liền kề), "
    f"không In-App Event, không Editors' Choice/thẻ Today, không phản hồi đánh giá nào của nhà phát triển; tên, phụ đề, dòng quảng bá giống hệt bản 13–17/10 và ảnh store mặc định (US) không thấy khác ở phần so được (T2; T1 cho đầu trang và ảnh). "
    f"Phần “mới” nằm ở người dùng và bảng xếp hạng: 2 đánh giá có chữ đều 1 sao (CA 15/10, ES 16/10); lượt chấm sao Mỹ {RT['baseline_1710']['n']} (17/10) → {RT['now_0311_page']['n']} (03/11) (+{RT['increment_page']}, {vn(RT['share_5star_of_increment_pct'])}% là 5 sao; không phân bổ được theo ngày); "
    f"hạng Lifestyle iPad ở {RK['n_countries_in_window']} cửa hàng, chạm top-10 ở {RK['n_countries_any_top10']} (Top Grossing iPad: PT #1 ngày 29/10, FI #2 ngày 27/10) theo trang theo dõi bên thứ ba (T3; hạng không phải doanh thu). "
    f"Kiểm chứng đảo hai kết luận ban đầu: Colora CÓ Custom Product Page (CPP, trang sản phẩm tuỳ biến; nhấn “Drawn by real artists, not AI.”; T1) và CÓ lịch sử hạng công khai (T3). "
    f"Giới hạn chính: “không đổi” nghĩa là không khác giữa các lần đọc 17/10, 27/10, 03/11 (Wayback không có bản lưu trang store); giá Premium Weekly 2,99 so 4,99 trong 15–17/10 chưa giải được. Mức tin: cao cho “không bản mới” và hai đánh giá, trung bình cho “không chỉnh trang”, thấp–trung bình cho hạng."
)

# ------------------------------------------------------------------ TIMELINE
TIMELINE = [
    {
        "date_utc": "2026-10-15T05:43:14Z", "in_window": True, "actor": "third_party",
        "event": "Người dùng cửa hàng Canada đăng đánh giá 1 sao cho bản 1.0.27: “its trash” / “i hate it” (không nêu lý do); chưa có phản hồi của nhà phát triển ở 03/11. Không phải truyền thông của Colora.",
        "tier": "T2", "refs": ["ios-01"], "url": "https://apps.apple.com/ca/app/colora-adult-coloring-book/id6755427681",
        "verification": "confirmed", "colora_related": "yes", "same_event_key": "third_party-2026-10-15-0543-appstore_review_ca",
        "boundary_flag": False, "date_basis": "ngày đăng đánh giá (trang App Store, UTC; RSS và đường đọc cũ khớp; isEdited=false)",
        "note": f"Một mẫu, không suy ra xu hướng. Cách đầu cửa sổ {vn(R['boundary_hours']['ca_review_1510'])} giờ. Đối chiếu độc lập: RSS XML CA ghi 2026-10-14T22:43:14-07:00 (= 05:43:14Z).",
    },
    {
        "date_utc": "2026-10-16T20:17:01Z", "in_window": True, "actor": "third_party",
        "event": "Người dùng cửa hàng Tây Ban Nha đăng đánh giá 1 sao cho bản 1.0.27: “Decepción” — “Es app de pago en apple y en Androide no existe , no perdáis el tiempo si no estáis dispuestos a pagar , porq para eso me compro un libro o busco e imprimo….”; chưa có phản hồi ở 03/11.",
        "tier": "T2", "refs": ["ios-02"], "url": "https://apps.apple.com/es/app/colora-libro-para-colorear/id6755427681",
        "verification": "confirmed", "colora_related": "yes", "same_event_key": "third_party-2026-10-16-2017-appstore_review_es",
        "boundary_flag": False, "date_basis": "ngày đăng đánh giá (trang App Store, UTC; RSS khớp; isEdited=false)",
        "note": "Chủ đề: phải trả tiền (phù hợp mô hình Premium + sách mua lẻ). Lời “en Androide no existe” là lời người dùng, chưa đối chiếu với kênh Android/web (không thuộc phạm vi iOS). Một mẫu.",
    },
    {
        "date_utc": "2026-10-17", "in_window": True, "actor": "colora",
        "event": "Dấu hiệu CHƯA CHỐT: giá Premium Weekly (US) đổi từ $2,99 lên $4,99 (+$2,00, +67%) trong 15–17/10. Phía “2,99”: báo cáo nội bộ 17/10 (“kéo 15/10”, không có bản thô) và bình luận Reddit 05/10 (“I just pay the 2.99 weekly”). Phía “4,99”: bảng store 17/10, bản chụp 27/10, trang 03/11. Monthly $9,99 và Annual $39,99 không đổi.",
        "tier": "T3", "refs": ["ios-v08", "ios-13"], "url": URL_US,
        "verification": "unverified", "colora_related": "yes", "same_event_key": "colora-2026-10-17-iap_price_weekly_signal",
        "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên của giá 4,99 (bảng store 17/10); nếu có đổi giá thì rơi vào 15–17/10",
        "note": "Mục sót do kiểm chứng (ios-v08), người chốt giữ ở T3 và hạ thành “chưa chốt”: (a) không có bản thô 15/10; (b) bộ giá 2,99/9,99 ghi cho Colora ở báo cáo 15/10 trùng đúng dòng giá của Lake trong bảng nội bộ 16/10 (“tuần 2,99; tháng 9,99”) — không loại trừ lẫn app; (c) không cửa hàng nào trong 115 trang hiện $2,99 cho Weekly; (d) nếu “2,99” ở Reddit là giá thật thì đổi giá có thể xảy ra từ 05/10 đến 17/10, chỉ phần 13–17/10 nằm trong cửa sổ.",
    },
    {
        "date_utc": "2026-10-19", "date_end_utc": "2026-10-31", "in_window": True, "actor": "platform",
        "event": (
            f"Theo AppGoblin (trang theo dõi công khai): ở bảng Lifestyle iPad Mỹ, Colora đứng Top Free #{US_F['min']}–#{US_F['max']} (trung vị #{vn(US_F['median'])}) và Top Grossing #{US_G['min']}–#{US_G['max']} (trung vị #{vn(US_G['median'])}) qua {US_F['n']} mốc ngày (19–31/10; thiếu 13–18/10 và 25/10); "
            f"iPhone Mỹ không có mốc (ngoài top-100). Phẳng so với 12/10 (#52/#17) và 02/11 (#40/#21); Apple RSS 03/11: #40/#23 (16/10: #37/#21)."
        ),
        "tier": "T3", "refs": ["ios-v02", "ios-17"], "url": "https://appgoblin.info/apps/6755427681/ranks",
        "verification": "missed-by-collector", "colora_related": "yes", "same_event_key": "platform-2026-10-19-appstore_rank_us_ipad_lifestyle",
        "boundary_flag": True, "date_basis": "ngày crawl của AppGoblin (nhãn theo ngày; múi giờ không rõ; mốc 31/10 coi là sát biên cuối)",
        "note": "Hạng không phải doanh thu. Đối chiếu Apple RSS 03/11 (T2, sau cửa sổ): US #40/#23 khớp mốc 02/11 #40/#21.",
    },
    {
        "date_utc": "2026-10-19", "date_end_utc": "2026-10-31", "in_window": True, "actor": "platform",
        "event": (
            f"Theo AppGoblin: Colora có hạng Lifestyle ở {RK['n_countries_in_window']} cửa hàng trong cửa sổ ({RK['n_points_in_window']} mốc); {RK['n_countries_any_top10']} cửa hàng chạm top-10. "
            "Top Grossing iPad: PT #1 (29/10), FI #2 (27/10), AT #3 (29/10), NL #3 (28/10), NZ #3 (21/10), SE #3 (30/10), FR #4 (31/10), BE #5 (31/10), CA #5 (19/10), AU #7 (27/10), NO #8 (20/10), DE #9 (24/10), ES #10 (29/10). "
            "Top Free iPad: PA #3 (26/10), FI #4 (22/10), VE #6 (23/10), CA #7 (30/10), CH #7 (19/10), SE #8 (22/10), FR #10 và UY #10 (19/10). "
            "Rất biến động ở cửa hàng nhỏ (PT: #30 ngày 26/10 → #1 ngày 29/10 → #4 → #11 → #39 ngày 02/11); FI ở #2–#4 trong 5/6 mốc từ 27/10 đến 02/11 (Apple RSS 03/11: #3)."
        ),
        "tier": "T3", "refs": ["ios-v03", "ios-v09", "ios-17"], "url": "https://appgoblin.info/apps/6755427681/ranks?country=PT",
        "verification": "missed-by-collector", "colora_related": "yes", "same_event_key": "platform-2026-10-19-appstore_rank_intl_ipad_lifestyle",
        "boundary_flag": True, "date_basis": "ngày crawl của AppGoblin (nhãn theo ngày; BE #5 và FR #4 rơi ngày 31/10, sát biên cuối; giờ không rõ)",
        "note": f"Đối chiếu Apple RSS 03/11 ({RSS['crosscheck_pairs']} cặp): chênh tuyệt đối trung vị {RSS['crosscheck_median_abs_diff']} hạng, tối đa {RSS['crosscheck_max_abs_diff']} → cùng cỡ hạng, không khớp từng vị trí. Chỉ là sự kiện hạng, không suy ra nguyên nhân (T4).",
    },
    {
        "date_utc": "2026-10-19", "in_window": True, "actor": "third_party",
        "event": (
            f"AppGoblin (ước lượng mô hình, không phải số của Colora): lượt cài/tuần tăng từ {AGW['2026-09-21']['installs_est']} (tuần 21/09) lên {AGW['2026-09-28']['installs_est']} → {th(AGW['2026-10-05']['installs_est'])} → {th(AGW['2026-10-12']['installs_est'])} → {th(AGW['2026-10-19']['installs_est'])} (tuần 19/10; gấp {vn(AGW['installs_ratio_1019_vs_0921'])} lần); "
            f"số sao theo tuần {AGW['2026-09-28']['ratings']} → {AGW['2026-10-05']['ratings']} → {AGW['2026-10-12']['ratings']} → {AGW['2026-10-19']['ratings']}."
        ),
        "tier": "T3", "refs": ["ios-v06"], "url": "https://appgoblin.info/apps/6755427681/trends",
        "verification": "missed-by-collector", "colora_related": "yes", "same_event_key": "third_party-2026-10-19-appgoblin_weekly_installs_est",
        "boundary_flag": False, "date_basis": "ngày đầu tuần của AppGoblin (chuỗi dừng ở tuần 19/10 dù crawl 30/10)",
        "note": "Độ tin thấp: mô hình; đếm sao cộng dồn 186 khác Apple (US 259; toàn cầu 509) nên phạm vi không rõ. Không dùng số doanh thu ước lượng của nguồn này.",
    },
    {
        "date_utc": "2026-10-27T17:54:51Z", "in_window": True, "actor": "platform",
        "event": "Bản chụp tài liệu sản phẩm App Store (đường đọc cũ của iTunes trả bộ nhớ đệm của nền tảng, mốc 17:54:51Z): dòng quảng bá và phụ đề y hệt 03/11; Premium Weekly $4,99 / Monthly $9,99 / Annual $39,99; 12 SKU (thêm “Cat Life”, “Lovely Places” so với 10 SKU trên web); bản mới nhất 1.0.27; không có huy hiệu Editors' Choice (app đối chứng Lake có).",
        "tier": "T2", "refs": ["ios-v07"], "url": "https://itunes.apple.com/WebObjects/MZStore.woa/wa/viewContentsUserReviews?id=6755427681&pageNumber=0&sortOrdering=4&type=Purple+Software",
        "verification": "missed-by-collector", "colora_related": "yes", "same_event_key": "platform-2026-10-27-1754-appstore_product_doc_snapshot",
        "boundary_flag": False, "date_basis": "mốc làm mới bộ nhớ đệm chung của nền tảng (cả 4 app đối chứng cùng 17:51–17:57Z), không phải mốc Colora đổi gì",
        "note": f"Giá trị: một bản chụp CÓ NGÀY trong cửa sổ. Cách đầu cửa sổ {vn(R['boundary_hours']['cache_snapshot_2710'])} giờ. Số ratingCount 259 trong tài liệu KHÔNG dùng làm mốc ngày (xem F5).",
    },
    # -------- mốc neo (ngoài cửa sổ; tối đa 3)
    {
        "date_utc": "2026-10-09T15:21:12Z", "in_window": False, "actor": "colora",
        "event": "Mốc neo: bản iOS 1.0.27 phát hành — “New: a color panel made for coloring! Tap the rainbow circle in your palette to pick any color on the hue ring, see lighter and darker shades of it, choose a harmony (complementary, analogous and more), type a hex code, or grab a color straight from your page with the Eyedropper. Plus bug fixes and polish.” Bản mới nhất đến 03/11.",
        "tier": "T2", "refs": ["ios-03", "ios-04", "ios-05"], "url": URL_US,
        "verification": "confirmed", "colora_related": "yes", "same_event_key": "colora-2026-10-09-1521-ios_release_1.0.27",
        "boundary_flag": False, "date_basis": "ngày phát hành (lịch sử phiên bản; Lookup 115/115 cửa hàng khớp)",
        "note": f"Cách đầu cửa sổ {d_start} ngày. Hai bản liền trước: 1.0.26 (03/10 19:12Z, “Thin start!”) và 1.0.25 (02/10 23:50Z, “draw over the lines!”).",
    },
    {
        "date_utc": "2026-10-10T22:23:20Z", "in_window": False, "actor": "colora",
        "event": "Mốc neo: nhà phát triển trả lời 2 đánh giá US trong 24 phút — 22:23:20Z cho đánh giá 4 sao 06/10 “Color picker doesn’t work”: “Bug fixed in the latest version :)”; 22:47:39Z cho đánh giá 2 sao 08/10: “our ads never promised a free page every day, and we never advertised on Google. The daily page is part of Premium … Every daily illustration is drawn by hand by Didi Plums …”. Phản hồi cuối cùng đọc được đến 03/11.",
        "tier": "T2", "refs": ["ios-06", "ios-11", "ios-v04"], "url": URL_US,
        "verification": "corrected", "colora_related": "yes", "same_event_key": "colora-2026-10-10-2223-appstore_review_replies",
        "boundary_flag": False, "date_basis": "ngày cập nhật (modified) của phản hồi nhà phát triển",
        "note": "ios-11 được kiểm chứng chỉnh (có phản hồi 22:23:20Z); phản hồi 22:23Z và 2 phản hồi US cũ hơn là mục sót ios-v04. Lời “never advertised on Google” là lời hãng tự khai, chưa đối chiếu với kênh Google Ads.",
    },
    {
        "date_utc": "2026-10-01T20:33:07Z", "in_window": False, "actor": "founder",
        "event": "Mốc neo: bản tin của Didi Plums số 01/10 (“Your October's free page is finally here”) dùng link App Store kèm ppid=3459465c-c00e-4233-88e8-c56a79ecfc96 + UTM → lộ Custom Product Page (CPP) của Colora: dòng quảng bá riêng và 8 ảnh iPhone + 8 ảnh iPad, nhấn “Drawn by real artists, not AI.”. Bản tin 10/09 dùng link không ppid.",
        "tier": "T1", "refs": ["ios-v01", "ios-20", "ios-14"], "url": URL_US + "?ppid=3459465c-c00e-4233-88e8-c56a79ecfc96",
        "verification": "corrected", "colora_related": "yes", "same_event_key": "founder-2026-10-01-2033-newsletter",
        "boundary_flag": False, "date_basis": "ngày đăng bản tin (beehiiv, 2026-10-01T20:33:07Z) — ngày tạo CPP không xác định",
        "note": "Bác kết luận ban đầu “không thấy CPP” (ios-20). CPP đang hiển thị ở 03/11 nên có mặt trong cửa sổ nhưng không loại trừ thay ảnh trong cửa sổ. Kênh web cũng độc lập thấy cùng ppid (web-05/web-27): khử trùng bằng same_event_key.",
    },
]

# ------------------------------------------------------------------ FINDINGS
FINDINGS = [
    {
        "claim": (
            f"Trong 13–31/10/2026 (UTC) không thấy hoạt động phát hành hay chỉnh trang nào của Colora trên App Store iOS: không bản mới ({SF['n_with_app']}/{SF['n_with_app']} cửa hàng có app vẫn ở 1.0.27 phát hành 2026-10-09T15:21:12Z — cách đầu cửa sổ {d_start} ngày, cách hết cửa sổ {d_end} ngày, cách lúc đọc 03/11 {d_read} ngày), "
            f"không In-App Event, không Editors' Choice/thẻ Today, không phản hồi nhà phát triển dated trong cửa sổ; nhịp phát hành {b['05-23/09']} → {b['24/09-12/10']} → {b['13-31/10']} bản qua ba khối 19 ngày liền kề (05–23/09, 24/09–12/10, 13–31/10)."
        ),
        "evidence": (
            f"Lookup {SF['n_lookup']} mã cửa hàng ({SF['n_with_app']} có app): 115/115 version 1.0.27 + currentVersionReleaseDate 2026-10-09T15:21:12Z; lịch sử phiên bản {V['n_versions']} bản (trang US + đường đọc cũ) mới nhất 1.0.27; AppGoblin store_last_updated 2026-10-09 (T3). "
            f"{R['listing_audit_115']['n_pages']} trang listing: editors_choice, appEvents, featuredIn, editorsChoice đều 0 trang có; bản chụp 27/10 (T2) không có huy hiệu Editors' Choice trong khi app đối chứng Lake có. "
            f"Phản hồi: đọc đủ {RV['n_text_reviews']}/{RV['n_text_reviews']} đánh giá có chữ, {RV['dev_responses_n']} phản hồi, mới nhất {RV['dev_response_latest']}. Tính lại ios_recompute.py (số bản theo khối 19 ngày: {b['05-23/09']}/{b['24/09-12/10']}/{b['13-31/10']})."
        ),
        "tier": "T2", "confidence": "cao cho “không bản mới” (3 nguồn độc lập, 115 cửa hàng); trung bình cho “không chỉnh trang/không sự kiện” (chỉ so 3 lần đọc: 17/10, 27/10, 03/11)",
        "confidence_note": "In-App Event/thẻ Today chỉ hiện khi đang chạy; sự kiện bắt đầu và kết thúc trong cửa sổ không còn hiện.",
        "alternative_explanations": "Bản bị Apple từ chối hoặc đang chờ duyệt (không công khai); thay đổi tạm thời rồi hoàn lại giữa các lần đọc; In-App Event hoặc thẻ Today chạy rồi kết thúc trong cửa sổ; trước đó khoảng im lặng dài nhất là 116 ngày (07/05 → 31/08) nên im lặng không phải bất thường tuyệt đối.",
        "data_needed": "Lịch gửi duyệt/phát hành của chủ app (App Store Connect của Colora — chỉ chủ app thấy); bản lưu trang store 13–31/10 (Wayback: 0 bản; AppTweak/Sensor Tower bị luật dự án cấm).",
        "refs": ["ios-03", "ios-04", "ios-05", "ios-06", "ios-v04", "ios-v05", "ios-v07"],
    },
    {
        "claim": (
            "Trang store mặc định (US) giữ nguyên so với bản 13–17/10 ở phần so được: tên “Colora: Adult Coloring Book”, phụ đề “Cozy Pages, Real Marker Feel”, dòng quảng bá “… a fresh page every day, and a 7-day free trial on the annual plan.”, 10 ảnh iPhone + 10 ảnh iPad; "
            "không có chủ đề Halloween/mùa thu trong ảnh, phụ đề hay dòng quảng bá — “Spooky” chỉ nằm ở tên gói mua trong app (“Spooky Nights”, “Spooky Days”, $5,99)."
        ),
        "evidence": (
            "Đã mở xem ảnh đầu trang 03/11 và 20/20 ảnh gốc (collector + verifier; người chốt mở lại bảng iPhone #5–#6 và bảng so 6 ảnh iPad 17/10 với 03/11): 6/10 ảnh iPad (01, 02, 03, 04, 06, 08) trùng ảnh store trong báo cáo 17/10 (sai khác trung bình 2,5–6,3/255 so với ≥ 26 giữa ảnh khác); "
            "10/10 tiêu đề iPhone khớp mô tả 17/10; tên/phụ đề/dòng quảng bá giống hệt ở 17/10, 27/10 (bản chụp) và 03/11. 4/10 ảnh iPad và ảnh iPhone không có bản gốc 17/10 để so pixel."
        ),
        "tier": "T1/T2", "confidence": "cao cho US ở phần so được; chưa kiểm cho các cửa hàng khác (mã tài sản ảnh khác US ở 108/115 cửa hàng — nội dung chưa so)",
        "alternative_explanations": "Đổi rồi đổi lại giữa các lần đọc; phần thân mô tả không có bản thô 17/10 để so từng câu; ảnh bản địa hoá (DE, FR, GB…) có thể đã đổi chữ mà tên tệp vẫn giống.",
        "data_needed": "Bản thô trang store 13–17/10; ảnh store ở cửa hàng khác US (tải từ link công khai trong trang listing) để biết có chữ bản địa hoá không.",
        "refs": ["ios-12", "ios-14", "ios-15", "ios-v07"],
    },
    {
        "claim": (
            "Ngược với kết luận ban đầu “không thấy Custom Product Page”: Colora CÓ ít nhất 1 trang sản phẩm tuỳ biến (CPP, ppid=3459465c-c00e-4233-88e8-c56a79ecfc96), lộ qua link trong bản tin Didi Plums 01/10 20:33Z. "
            "CPP (đọc 03/11) có dòng quảng bá riêng “Your creative time, anywhere you need it. Pick a cozy page and the day goes quiet. A new page to color every day, drawn by a real artist.” và 8 ảnh iPhone + 8 ảnh iPad: "
            f"{CPPX['iphone']['n_same_as_default']} ảnh đầu dùng lại bộ mặc định, 5 ảnh mới (#4–#8) với tiêu đề “Drawn by real artists, not AI.”, “Blend like real alcohol markers.”, “Color the books and pages you already own.”, “On iPad too, with Apple Pencil.”, “Share it with people who get it.”; dòng quảng bá CPP có bản địa hoá ở GB/CA/DE/FR/ES (mỗi nơi 8+8 ảnh; chưa so chữ trên ảnh)."
        ),
        "evidence": (
            "Bản tin 01/10 chứa link …id6755427681?ppid=3459465c-…&utm_source=didiplums.beehiiv.com (bản tin 10/09 dùng link không ppid); trang ppid trả HTTP 200 với dòng quảng bá và bộ ảnh khác bản mặc định, còn ppid giả rơi về trang mặc định (đối chứng); "
            f"người chốt đã mở xem iPhone #3–#8 (T1), OCR tiêu đề các ảnh còn lại; tính lại pixel 8+8 ảnh CPP với 10+10 ảnh mặc định: iPhone #1–#3 sai khác {vn(CPPX['iphone']['rows'][0]['mean_abs_diff'], 2)}, iPad #1–#3 {vn(CPPX['ipad']['rows'][0]['mean_abs_diff'], 2)}–{vn(CPPX['ipad']['rows'][2]['mean_abs_diff'], 2)}; ảnh #4–#8 không khớp ảnh mặc định nào (gần nhất ≥ 9,7). Kênh web độc lập thấy cùng ppid."
        ),
        "tier": "T1", "confidence": "cao cho sự tồn tại và nội dung đang hiển thị ở 03/11; thấp cho ngày tạo, thời điểm thay ảnh và mục đích (T4)",
        "alternative_explanations": "CPP có thể được tạo hoặc thay ảnh trong cửa sổ (không loại trừ); có thể còn CPP khác chưa lộ link; quảng cáo Meta có thể dẫn về CPP khác hoặc trang mặc định (Ad Library không công bố URL đích).",
        "data_needed": "Ngày tạo/cập nhật CPP (Apple không công khai); ppid trong URL đích từng quảng cáo/bài (cần mở quảng cáo trên thiết bị hoặc App Store Connect của chủ app); các số bản tin khác (kênh web).",
        "refs": ["ios-v01", "ios-20", "ios-14"],
    },
    {
        "claim": (
            f"Có 2 đánh giá có chữ trong cửa sổ, cả hai 1 sao, bản 1.0.27: CA 15/10 05:43:14Z (“its trash” / “i hate it”) và ES 16/10 20:17:01Z (“Decepción”, chê phải trả tiền). Mỹ không có đánh giá có chữ nào 13–31/10 (liền trước {RV['us_last_before_window']}, liền sau {RV['us_first_after_window']}: trống {vn(RV['us_gap_days'])} ngày); "
            f"nhà phát triển không trả lời đánh giá nào trong cửa sổ ({RV['dev_responses_n']} phản hồi gom thành 3 đợt: 04/09, 24/09, 10/10; đợt cuối 22:23–22:47Z; {vn(RV['days_since_last_reply_at_read'])} ngày đến 03/11); cả hai đánh giá trong cửa sổ chưa có phản hồi."
        ),
        "evidence": (
            f"Đường đọc cũ của iTunes cho đủ {RV['n_text_reviews']}/{RV['n_text_reviews']} đánh giá có chữ (US {RV['by_storefront']['us']}, GB {RV['by_storefront']['gb']}, CA {RV['by_storefront']['ca']}, AU/NZ/DE/FR/BE/ES/NL 1 mỗi nước) + {RV['dev_responses_n']} phản hồi, khớp 100% với RSS và trang; "
            f"{R['listing_audit_115']['stores_with_ratings']}/{R['listing_audit_115']['stores_with_ratings']} cửa hàng có lượt chấm sao đã được đọc; 10 cửa hàng thêm (AR, CL, CO, CR, CZ, GR, LV, RO, SK, TH): 0 đánh giá có chữ. Ngày là ngày đăng gốc (isEdited=false cho CA và ES)."
        ),
        "tier": "T2", "confidence": "cao cho 2 đánh giá và “US không có đánh giá có chữ trong cửa sổ”; trung bình cho “không phản hồi” (đã đọc 8/8 phản hồi hiện có; phản hồi bị xoá thì không thấy)",
        "alternative_explanations": "Đánh giá bị xoá hoặc sửa ngày; phản hồi đăng sau 03/11; đánh giá không chữ (chỉ sao) không đọc được nội dung.",
        "data_needed": "Đọc lại sau 03/11 để biết CA 15/10, ES 16/10, US 01/11 có phản hồi chưa.",
        "refs": ["ios-01", "ios-02", "ios-06", "ios-11", "ios-19", "ios-v04"],
    },
    {
        "claim": (
            f"Lượt chấm sao US tăng {RT['baseline_1710']['n']} (17/10) → {RT['lookup_0311']['userRatingCount']} (tra cứu) / {RT['now_0311_page']['n']} (trang) ngày 03/11: +{RT['increment_lookup']}/+{RT['increment_page']} (+{vn(RT['pct_growth_lookup'])}%/+{vn(RT['pct_growth_page'])}%; trung bình {vn(RT['per_day_lookup'], 1)}–{vn(RT['per_day_page'], 1)} lượt/ngày trong ~17 ngày); "
            f"{vn(RT['share_5star_of_increment_pct'])}% mức tăng là 5 sao (+{inc[0]}/+{sum(inc)}), điểm trung bình {vn(RT['baseline_1710']['avg'], 3)} → {vn(RT['now_0311_page']['avg'], 3)}; chỉ 1 đánh giá có chữ mới (01/11) trên {RT['increment_page']} lượt chấm mới ({vn(RT['new_text_per_new_rating_pct'])}%, so với 17/{RT['baseline_1710']['n']} = {vn(RT['text_reviews_share_baseline_pct'])}% trước 17/10). "
            "Không phân bổ được mức tăng theo ngày nên không biết bao nhiêu rơi trong 13–31/10."
        ),
        "evidence": (
            f"Hist 5→1 sao: {h(RT['baseline_1710']['hist_5to1'])} → {h(RT['now_0311_page']['hist_5to1'])} (tăng {h(inc)}); trang, đường đọc cũ và tra cứu theo nhà phát triển cùng 259, tra cứu theo id 255 (chậm 4). Toàn cầu {SF['n_with_app']} cửa hàng: {SF['sum_userRatingCount']} lượt (US {vn(SF['us_share_pct_lookup'])}%), 25 cửa hàng của collector {SF['collector_subset_sum']} (+{SF['extra_ratings_from_unchecked']} từ 10 cửa hàng chưa kiểm). "
            f"Chuỗi tuần AppGoblin (T3, phạm vi đếm không rõ): {vn(AGW['2026-09-28']['ratings_per_day'], 1)} (tuần 28/09), {vn(AGW['2026-10-05']['ratings_per_day'], 1)} (05/10), {vn(AGW['2026-10-12']['ratings_per_day'], 1)} (12/10), {vn(AGW['2026-10-19']['ratings_per_day'], 1)} (19/10) lượt/ngày — cùng cỡ với tốc độ 17/10→03/11. "
            "Số 259 trong tài liệu mang dấu 27/10 KHÔNG dùng làm mốc ngày: trang 03/11 đã chứa đánh giá 01/11 (đến sau mốc đó) mà vẫn 259 nên số trong tài liệu không đóng băng ở 27/10."
        ),
        "tier": "T2", "confidence": "cao cho số tại ngày đọc; thấp cho việc xếp vào cửa sổ và cho nguyên nhân",
        "alternative_explanations": "Lời nhắc xin đánh giá trong app (nhiều 5 sao, ít chữ) — T4, chưa kiểm vì không xem trong app; quảng cáo Meta tại US (08/10; 9 mã mới 30/10) — T4; chuỗi T3 cho thấy tốc độ đã ~5–7/ngày từ đầu tháng 10 nên chưa có dấu hiệu tăng tốc sau 17/10.",
        "data_needed": "Chuỗi userRatingCount US theo ngày 17/10→03/11 (chỉ có nếu đọc theo lịch từ nay hoặc từ Sales/Ratings của chủ app); AppTweak/Sensor Tower bị luật dự án cấm.",
        "refs": ["ios-16", "ios-v05", "ios-v06", "ios-v07"],
    },
    {
        "claim": (
            f"Theo AppGoblin (T3; đối chiếu Apple RSS 03/11, T2): trong cửa sổ Colora có hạng ở bảng Lifestyle của {RK['n_countries_in_window']} cửa hàng ({RK['n_points_in_window']}/{RK['n_points_total']} mốc; 50 cửa hàng có mốc trong 07/09–02/11) và chạm top-10 ở {RK['n_countries_any_top10']}: "
            f"{RK['n_grossing_top10']} ở Top Grossing iPad (PT #1 29/10, FI #2 27/10, AT/NL/NZ/SE #3, FR #4, BE/CA #5…) và {RK['n_free_top10']} ở Top Free iPad (PA #3, FI #4, VE #6…). "
            f"Mỹ phẳng: Top Free iPad #{US_F['min']}–#{US_F['max']} (trung vị #{vn(US_F['median'])}), Top Grossing iPad #{US_G['min']}–#{US_G['max']} (trung vị #{vn(US_G['median'])}) so với 12/10 (#52/#17) và 02/11 (#40/#21); iPhone Mỹ không có mốc; chỉ {RK['iphone_chart_countries_in_window']['TOP_FREE_IOS: LIFESTYLE']}–{RK['iphone_chart_countries_in_window']['TOP_GROSSING_IOS: LIFESTYLE']} cửa hàng có hạng iPhone (tốt nhất FI #18 Grossing, 28/10)."
        ),
        "evidence": (
            f"v09_appgoblin_ranks_by_country.csv ({RK['n_points_total']} mốc, 19 ngày crawl; trong cửa sổ 12 ngày: 19–24/10, 26–31/10); tính lại top-10 theo cửa hàng. Apple RSS 03/11 (50 cửa hàng × 4 bảng = {RSS['n_queries']} truy vấn, HTTP 200 cả {RSS['n_queries']}): trong top-100 Free iPad Lifestyle ở {RSS['free_ipad_lifestyle_in_top100']} cửa hàng, Grossing iPad ở {RSS['grossing_ipad_lifestyle_in_top100']} (FI #3, SE #3), iPhone Grossing ở 1 (FI #25). "
            f"Đối chiếu {RSS['crosscheck_pairs']} cặp AppGoblin 02/11 với Apple 03/11: chênh tuyệt đối trung vị {RSS['crosscheck_median_abs_diff']} hạng, trung bình {vn(RSS['crosscheck_mean_abs_diff'], 1)}, tối đa {RSS['crosscheck_max_abs_diff']}. FI Top Grossing iPad ≤ #4 ở 5/6 mốc 27/10–02/11 và #3 ở Apple 03/11; PT: #30 → #1 → #4 → #11 → #39 trong 8 ngày."
        ),
        "tier": "T3", "confidence": "trung bình cho vị trí/ngày (nhãn ngày có thể lệch 1 ngày; mốc 31/10 sát biên); thấp cho ý nghĩa kinh doanh (hạng ≠ doanh thu)",
        "alternative_explanations": "Bảng Lifestyle iPad có ngưỡng thấp ở cửa hàng nhỏ (vài giao dịch đủ đổi hạng; PT biến động 38 hạng trong 1 ngày); quảng cáo Meta theo nước (xem Điều đáng chú ý, T4); kênh của Didi/TikTok/bài người dùng; nhiều iPad hơn iPhone trong tệp người dùng.",
        "data_needed": "Tải/doanh thu theo nước theo ngày (Sales/Trends của chủ app); AppMagic chỉ trả vỏ JS; hạng theo giờ.",
        "refs": ["ios-v02", "ios-v03", "ios-v09", "ios-17"],
    },
    {
        "claim": (
            "Giá US không đổi giữa ba lần đọc 17/10 (bảng store), 27/10 (bản chụp) và 03/11 (trang): Premium Annual $39,99, Weekly $4,99, Monthly $9,99, sách $5,99. Có dấu hiệu Weekly $2,99 → $4,99 trong 15–17/10 nhưng CHƯA CHỐT: "
            "“2,99” chỉ đến từ báo cáo nội bộ 17/10 (“kéo 15/10”, không có bản thô) và bình luận Reddit 05/10; “4,99” có 3 lần đọc store; bộ 2,99/9,99 trùng đúng dòng giá của Lake trong bảng nội bộ 16/10 (khả năng lẫn app, T4)."
        ),
        "evidence": (
            f"pricing_ladders_us.csv/app_page_signals (đọc 17/10): Weekly {IAP['baseline_csv_weekly']['price_usd'].replace('.', ',')} (tầng nguồn {IAP['baseline_csv_weekly']['tier']}); bản chụp 27/10: Weekly $4,99 (12 SKU); trang 03/11: $4,99; báo cáo imc 17/10 ghi “2,99 USD/tuần … kéo 15/10” (đã dò thấy câu này trong báo cáo: {yn(IAP['baseline_report_weekly_299_text_found'])}); bảng messaging-map 16/10 ghi Lake “tuần 2,99; tháng 9,99” (đã dò thấy dòng này trong bảng: {yn(IAP['lake_weekly_299_in_messaging_map'])}); Reddit {IAP['reddit_0510']['date_utc']}: “I just pay the 2.99 weekly.” "
            f"Không cửa hàng nào trong 115 trang hiện $2,99 cho Weekly (Weekly hiện ở {IAP['weekly_in_n_stores']} cửa hàng; US $4,99, GB £3,99, DE 3,99 €, NZ $4,99)."
        ),
        "tier": "T2/T3", "confidence": "cao cho “không đổi 17/10→03/11”; thấp cho “có đổi giá trong 15–17/10”",
        "alternative_explanations": "Đổi giá thật trong 15–17/10 (rơi trong cửa sổ) hoặc trước 13/10 (nếu Reddit đúng); giá khuyến mãi/giá theo vùng; lỗi đọc hoặc lẫn thang giá Lake ở lần kéo 15/10.",
        "data_needed": "Bản thô trang store ngày 13–17/10 (trường “Premium Weekly” trong danh sách mua trong app); lịch sử giá của chủ app (App Store Connect).",
        "refs": ["ios-v08", "ios-13", "ios-v07", "ios-v10"],
    },
    {
        "claim": (
            f"Sổ index RSS của repo (Raw Data/Market Metrics/art/2026/StoreReviews/rss_reviews_index.csv) ghi “khong co danh gia” cho Colora ở {R['repo_index_rss']['rows_zero_reviews']}/{R['repo_index_rss']['colora_rows']} nước là lỗi công cụ, không phải sự thật: có ít nhất {RV['n_text_reviews']} đánh giá có chữ (US {RV['by_storefront']['us']}) và {SF['sum_userRatingCount']} lượt chấm sao ở {SF['n_with_app']} cửa hàng."
        ),
        "evidence": "Feed RSS customerreviews của Apple trả HTTP 200 + body ~810–875 byte không có khoá “entry” thất thường (cả app đối chứng Lake/Pigment); 20/25 cửa hàng không có dữ liệu lần nào, 5/25 có và khớp 100% với trang; đường đọc cũ của iTunes cho đủ 30/30 đánh giá. Đối chiếu đủ 23 hàng của sổ index.",
        "tier": "T2", "confidence": "cao",
        "alternative_explanations": "Không có (đã đối chiếu bằng đường độc lập; sổ index và feed chỉ phản ánh feed rỗng).",
        "data_needed": "Không cần dữ liệu thêm; kết quả “0 đánh giá” của sổ này không dùng được cho Colora. Không sửa công cụ chung theo phạm vi nhiệm vụ.",
        "refs": ["ios-16", "ios-v04"],
    },
]

# ------------------------------------------------------------------ SO VỚI 15–17/10
VS_BASELINE = [
    {"status": "LẶP LẠI (không đổi)", "what": "Phiên bản iOS mới nhất", "before": "1.0.27 (09/10 15:21Z) — mới nhất ở 17/10", "now": f"1.0.27 — mới nhất ở 03/11, {SF['n_with_app']}/{SF['n_with_app']} cửa hàng có app", "tier": "T2", "note": f"Không bản nào từ 10/10 đến 03/11 ({d_read} ngày từ 09/10)."},
    {"status": "DỪNG", "what": "Nhịp phát hành", "before": f"Tháng 09: 10 bản; 02/10, 03/10, 09/10: 3 bản ({b['05-23/09']} bản trong 05–23/09; {b['24/09-12/10']} bản trong 24/09–12/10)", "now": f"{b['13-31/10']} bản trong 13–31/10", "tier": "T2", "note": f"Khoảng im lặng dài nhất trong lịch sử là {vn(V['longest_gap']['days'], 0)} ngày (07/05 → 31/08): không suy ra nguyên nhân."},
    {"status": "LẶP LẠI (không đổi)", "what": "Tên, phụ đề, dòng quảng bá (US)", "before": "“Colora: Adult Coloring Book” / “Cozy Pages, Real Marker Feel” / “New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan.”", "now": "giống hệt (03/11; bản chụp 27/10 cũng giống)", "tier": "T1/T2", "note": "Mở xem ảnh đầu trang; chữ dòng quảng bá từ trang và bản chụp."},
    {"status": "LẶP LẠI (phần so được)", "what": "Ảnh store mặc định (US)", "before": "iPhone 10 + iPad 10 (mô tả 17/10 khớp tiêu đề; 6 ảnh iPad lưu ở báo cáo)", "now": "10 + 10; 6/10 ảnh iPad trùng bản 17/10 (sai khác TB 2,5–6,3/255); 10/10 tiêu đề iPhone khớp; không Halloween/mùa thu", "tier": "T1", "note": "4 ảnh iPad và ảnh iPhone không có bản gốc 17/10 để so pixel."},
    {"status": "MỚI (phát hiện mới)", "what": "Custom Product Page (CPP)", "before": "Báo cáo 15–17/10 không nêu CPP của Colora (báo cáo 17/10, mục kiểm khoảng trống, chỉ nói Color Pop có dấu hiệu dùng CPP từ 2023 — suy luận T4); ghi chú thu thập: “không thấy ppid”", "now": "≥1 CPP (ppid=3459465c-…): dòng quảng bá riêng, 8+8 ảnh (5 ảnh mới), dòng quảng bá bản địa hoá ở GB/CA/DE/FR/ES; đã dùng ở bản tin 01/10", "tier": "T1", "note": "Không phải thay đổi trong cửa sổ: ngày tạo không rõ; đang hiển thị ở 03/11."},
    {"status": "LẶP LẠI / MÂU THUẪN nội bộ", "what": "Giá Premium (US)", "before": "Bảng store 17/10: Annual 39,99 / Weekly 4,99 / Monthly 9,99; báo cáo nội bộ 16–17/10: Weekly 2,99 (“kéo 15/10”)", "now": "39,99 / 4,99 / 9,99 (03/11; cũng 27/10)", "tier": "T2/T3", "note": "Không đổi so với bảng 17/10; mâu thuẫn với báo cáo 15/10 chưa giải được (xem F7)."},
    {"status": "KHÔNG KẾT LUẬN (tập con)", "what": "Danh sách gói mua hiển thị (US, tối đa 10)", "before": "Premium×3 + Spooky Nights, Spooky Days, Cozy Hygge, Fall Cuties, Cozy Shops, Family Moments, Fluffy Hygge (17/10)", "now": f"Premium×3 + Spooky Nights, Spooky Days, Fall Cuties, Cozy Hygge, Fluffy Tales, Fluffy Hygge, Fluffy Times Vol. 2 (03/11); bản chụp 27/10: 12 SKU (thêm Cat Life, Lovely Places); hợp {SF['n_with_app']} trang: {IAP['n_names_union_115']} tên", "tier": "T2", "note": "Web cắt 10 mục, tập con khác nhau theo nước; “Cozy Worlds” (SKU ở danh sách 15/10) còn ở MX, MY → chưa kết luận thêm/gỡ."},
    {"status": "LẶP LẠI (không đổi)", "what": "In-App Event; Editors' Choice/thẻ Today", "before": "0 sự kiện; không huy hiệu (17/10)", "now": f"0 ở {R['listing_audit_115']['n_pages']} trang (03/11); bản chụp 27/10 không huy hiệu", "tier": "T2", "note": "Sự kiện/thẻ đã kết thúc không còn hiện."},
    {"status": "MỚI", "what": "Lượt chấm sao US", "before": f"{RT['baseline_1710']['n']} (17/10; hist {h(RT['baseline_1710']['hist_5to1'])}; TB {vn(RT['baseline_1710']['avg'], 3)})", "now": f"{RT['now_0311_page']['n']} trang / {RT['lookup_0311']['userRatingCount']} tra cứu (03/11; hist {h(RT['now_0311_page']['hist_5to1'])}; TB {vn(RT['now_0311_page']['avg'], 3)})", "tier": "T2", "note": f"+{RT['increment_page']}/+{RT['increment_lookup']}; không phân bổ theo ngày; toàn cầu {SF['sum_userRatingCount']} lượt ở {SF['n_with_app']} cửa hàng."},
    {"status": "MỚI", "what": "Đánh giá có chữ (mọi cửa hàng)", "before": "27 (US 17; RSS 27/03–08/10)", "now": f"{RV['n_text_reviews']} (US {RV['by_storefront']['us']})", "tier": "T2", "note": "+3: CA 15/10, ES 16/10, US 01/11. CA và ES đăng trước ngày ghi của bản nền 17/10 nhưng không có trong đó → bản 17/10 có thể đếm thiếu (RSS rỗng thất thường)."},
    {"status": "MỚI (phát hiện) / DỪNG", "what": "Phản hồi của nhà phát triển", "before": "Chưa đọc (bản nền không nêu)", "now": f"{RV['dev_responses_n']} phản hồi trong 3 đợt (04/09, 24/09, 10/10), mới nhất 10/10 22:47Z; 0 trong cửa sổ", "tier": "T2", "note": f"{vn(RV['days_since_last_reply_at_read'])} ngày từ phản hồi cuối đến 03/11; hai đợt trước cách nhau 20,0 và 16,0 ngày."},
    {"status": "LẶP LẠI", "what": "Hạng Lifestyle iPad (US)", "before": "16/10 (Apple RSS): Free #37, Grossing #21; 12/10 (AppGoblin): #52/#17; iPhone ngoài top-100", "now": f"Trong cửa sổ: Free #{US_F['min']}–#{US_F['max']}, Grossing #{US_G['min']}–#{US_G['max']}; 03/11: #40/#23; iPhone ngoài top-100", "tier": "T3/T2", "note": "Phẳng; 03/11 là ảnh chụp sau cửa sổ."},
    {"status": "MỚI", "what": "Hạng ngoài Mỹ", "before": "Bản nền chỉ kéo US", "now": f"{RK['n_countries_in_window']} cửa hàng có hạng; {RK['n_countries_any_top10']} chạm top-10 (PT #1 Grossing iPad 29/10)", "tier": "T3", "note": "Rất biến động ở cửa hàng nhỏ; hạng ≠ doanh thu."},
    {"status": "LẶP LẠI (không đổi)", "what": "Trang nhà phát triển Ume Labs", "before": "Bản nền chỉ nêu Colora", "now": "2 app: Colora + “Manna: Bible Trivia & Quiz” (Games, ra mắt 23/07/2026, v1.0.1, seller AF10 S.r.l.)", "tier": "T2", "note": "Không phải thay đổi theo thời gian; quan hệ pháp nhân với Didi Plums vẫn chưa xác nhận."},
    {"status": "MỚI (mở rộng phạm vi)", "what": "Phủ cửa hàng", "before": "Chỉ kiểm US (17/10)", "now": f"{SF['n_with_app']}/{SF['n_lookup']} cửa hàng đã tra có app; {SF['n_without_app']} không (gồm IN, ZA); tên/phụ đề dịch ở DE/AT/CH, FR, ES, MX, IT, NL, SE, BR/PT, JP (KR giữ tiếng Anh)", "tier": "T2", "note": "Ngày thêm bản địa hoá không xác định."},
]

# ------------------------------------------------------------------ VẮNG MẶT ĐÃ KIỂM CHỨNG
ABS = [
    {"claim": "Không bản iOS nào phát hành 13–31/10/2026.", "proof": f"Liệt kê bằng 3 đường: Lookup {SF['n_lookup']} mã cửa hàng ({SF['n_with_app']} có app, 115/115 version 1.0.27 / 2026-10-09T15:21:12Z); lịch sử phiên bản {V['n_versions']} bản (trang US và đường đọc cũ) mới nhất 1.0.27; AppGoblin store_last_updated 2026-10-09 (T3). Có thể bỏ sót: bản đã thay trước 03/11 (Apple chỉ liệt kê bản đã phát hành; số hiệu 1.0.10, 1.0.11, 1.0.13, 1.0.17 vắng trong danh sách), bản không công khai."},
    {"claim": "Không In-App Event nào trong cửa sổ.", "proof": f"{R['listing_audit_115']['n_pages']} trang listing 03/11: 0 shelf appEvents (17/10: 0 sự kiện); tài liệu đường đọc cũ không có khoá sự kiện. Có thể bỏ sót: sự kiện bắt đầu và kết thúc trong 13–31/10 không còn hiện."},
    {"claim": "Không huy hiệu Editors' Choice, không thẻ Today (featuredIn) cho Colora.", "proof": f"{R['listing_audit_115']['n_pages']} trang: isEditorsChoice=false, không shelf editorsChoice/featuredIn; bản chụp 27/10 (trong cửa sổ) không có editorialBadgeInfo trong khi app đối chứng Lake có “Editors’ Choice”. Có thể bỏ sót: thẻ Today đã gỡ."},
    {"claim": "Mỹ không có đánh giá có chữ nào dated 13–31/10.", "proof": f"Đường đọc cũ: US totalNumberOfReviews=18, danh sách 18 mục khớp id/ngày/sao với RSS XML và trang; liền trước {RV['us_last_before_window']}, liền sau {RV['us_first_after_window']}. Có thể bỏ sót: đánh giá bị xoá hoặc đổi ngày; đánh giá chỉ có sao (không chữ)."},
    {"claim": "Không phản hồi của nhà phát triển dated 13–31/10.", "proof": f"Đọc phản hồi của cả {RV['n_text_reviews']} đánh giá có chữ (35 cửa hàng; {R['listing_audit_115']['stores_with_ratings']}/{R['listing_audit_115']['stores_with_ratings']} cửa hàng có lượt chấm sao): {RV['dev_responses_n']} phản hồi, mới nhất {RV['dev_response_latest']}; CA 15/10 và ES 16/10 chưa có phản hồi. Có thể bỏ sót: phản hồi đã xoá."},
    {"claim": "Không thấy đổi giá IAP US giữa 17/10 và 03/11 (10 SKU hiển thị; 12 SKU ở bản chụp 27/10).", "proof": "Giá Premium và sách giữ nguyên ở 17/10 (bảng store), 27/10 (bản chụp), 03/11 (trang): Annual $39,99, Weekly $4,99, Monthly $9,99, sách $5,99. Có thể bỏ sót: SKU ngoài 10–12 mục hiển thị; đổi rồi đổi lại; và KHÔNG loại trừ đổi giá 15→17/10 (xem F7)."},
    {"claim": "Không đổi tên, phụ đề, dòng quảng bá hay mô tả (US) so với 13–17/10.", "proof": "Ba lần đọc (17/10 bảng + trích báo cáo, 27/10 bản chụp, 03/11 trang) cho cùng tên/phụ đề/dòng quảng bá; Premium “15 artist brushes, all 322 marker colors” và dòng mở “Colora is the social app for color lovers.” trùng. Có thể bỏ sót: phần thân mô tả không có bản thô 17/10 để so từng câu."},
    {"claim": "Không thấy thay đổi bộ ảnh store mặc định (US).", "proof": "20 ảnh đã tải và mở xem; 6/10 ảnh iPad trùng ảnh store ở báo cáo 17/10 (sai khác TB 2,5–6,3/255 so với ≥ 26); 4 ảnh tải lại có sha256 trùng; 10/10 tiêu đề iPhone khớp mô tả 17/10; AppGoblin (T3) lưu cùng mã tài sản cho iPhone 1–3 và iPad 1–3. Có thể bỏ sót: 4 ảnh iPad và ảnh iPhone không có bản gốc; đổi rồi đổi lại. CPP là bộ ảnh riêng, không phải thay đổi bộ mặc định."},
    {"claim": "Colora không có trong top-100 (US) ở bảng iPhone, Social Networking, Graphics & Design, bảng tổng và bảng trả phí ngày 03/11 (ảnh chụp SAU cửa sổ).", "proof": "Kéo lại 03/11 08:54Z: chỉ iPad Lifestyle Free #40 và Grossing #23; mỗi bảng 99–100 dòng nên “không có trong top-100” khác “không xếp hạng”. Không có mốc iPhone Mỹ trong cửa sổ ở AppGoblin."},
    {"claim": "Không có đánh giá có chữ ở 10 cửa hàng chưa kiểm của collector (AR, CL, CO, CR, CZ, GR, LV, RO, SK, TH).", "proof": "Đường đọc cũ: totalNumberOfReviews = 0 ở cả 10 cửa hàng (tổng 14 lượt chấm sao: AR 1, CL 2, CO 2, CR 2, CZ 1, GR 1, LV 1, RO 1, SK 1, TH 2); trang listing không nhúng đánh giá."},
]

# ------------------------------------------------------------------ BẢN ĐỒ NĂNG LỰC
CAP = [
    {"what": "iTunes Lookup (173 mã cửa hàng; 115 có app)", "status": "chạy được", "note": "HTTP 200 ở 173/173; US trả 255 trong khi trang/nhà phát triển trả 259 (chậm 4)."},
    {"what": "Trang apps.apple.com (dữ liệu nhúng) ở 115 cửa hàng", "status": "chạy được", "note": "Chỉ nhúng 8–10 đánh giá và 10 SKU gói mua; hiện trạng thái hiện tại."},
    {"what": "RSS customerreviews của Apple (page=N)", "status": "một phần", "note": "HTTP 200 body 825–874 byte không có khoá “entry” ở 14/18 lượt; US có dữ liệu 2 lần (18 mục), 5/25 cửa hàng có dữ liệu; sổ index repo báo 0 đánh giá ở 23 nước là lỗi công cụ."},
    {"what": "Đường đọc cũ của iTunes (customer-reviews?dataOnly, MZStore userReviewsRow, viewContentsUserReviews)", "status": "chạy được", "note": "Giải được 30/30 đánh giá có chữ + 8 phản hồi + bản chụp 27/10 + 12 SKU. Lỗi khi sai mã ngôn ngữ: HTTP 400 body rỗng (X-Apple-Store-Front: 143455-1,29 cho CA; đúng 143455-6,29). Giới hạn 12 SKU."},
    {"what": "amp-api.apps.apple.com (danh sách đầy đủ + phản hồi)", "status": "chặn-vì", "note": "HTTP 401 size 0 (cần token); đường bù: đường đọc cũ ở trên."},
    {"what": "Token ẩn danh nhúng trong trang để gọi amp-api", "status": "chưa-thử-vì", "note": "Giữ đúng luật nguồn công khai, không đăng nhập; đã có đường thay giải được."},
    {"what": "Máy chủ RSS cũ ax.itunes.apple.com", "status": "chặn-vì", "note": "URLError <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'ax.itunes.apple.com'. (_ssl.c:1082)>; biến thể trên itunes.apple.com trả HTTP 200 feed rỗng 973 byte."},
    {"what": "Trình duyệt ẩn danh (Playwright): đầu trang US, ?see-all=reviews", "status": "một phần", "note": "Chụp đầu trang chạy được; See All chỉ ra 10 thẻ: scrollables: [], text_len 7625 không đổi sau 14 lần cuộn, 0 cuộc gọi mạng."},
    {"what": "Tải 20 ảnh store + 16 ảnh CPP, OCR, mở xem", "status": "chạy được", "note": "OCR hay đọc nhầm (“Al” thay “AI”, “anvwhere”); các kết luận về nội dung dựa vào mắt xem."},
    {"what": "Wayback CDX / availability / Common Crawl cho trang store, getcolora.com", "status": "chặn-vì", "note": "CDX HTTP 200 body '[]' (11/11 URL chính xác); availability {\"archived_snapshots\": {}} rồi HTTP 429; Common Crawl HTTP 404 {\"message\": \"No Captures found for: apps.apple.com/us/app/colora-adult-coloring-book/id6755427681\"} ×11 và HTTP 504 ×13."},
    {"what": "Bản thô trang 13–17/10 (giá Weekly, danh sách sách, ảnh)", "status": "chặn-vì", "note": "Không có bản thô trên đĩa, chỉ bảng dẫn xuất; hai nguồn nội bộ mâu thuẫn (2,99 so 4,99)."},
    {"what": "Danh mục IAP đầy đủ", "status": "một phần", "note": "Web cắt 10 mục, đường cũ 12 mục; hợp 115 trang = 19 tên; App Store Connect của Colora chỉ có cho app của nhóm."},
    {"what": "Lịch sử hạng theo ngày (AppGoblin, trang công khai không đăng nhập)", "status": "một phần", "note": "Chạy được cho hạng Lifestyle 50 cửa hàng và chuỗi tuần (T3); chuỗi dừng ở tuần 19/10; /keywords: HTTP 401 (cần đăng nhập, không dùng). Apple RSS bảng xếp hạng chỉ cho ảnh chụp top-100."},
    {"what": "Lịch sử số đánh giá/giá theo ngày chuẩn Apple", "status": "chặn-vì", "note": "Endpoint công khai không lưu lịch sử; AppTweak/Sensor Tower: chưa-thử-vì luật dự án cấm (CSV AppTweak sẵn có chỉ nhắc Colora ở ảnh chụp tìm kiếm ≤ 05/10, trước cửa sổ)."},
    {"what": "Trang theo dõi bên thứ ba khác (AppFollow, AppFigures, Similarweb, AppMagic, AppAdvice, apppricinglab, appbot, mwm.ai)", "status": "một phần", "note": "AppFollow TimeoutError('The read operation timed out'); AppFigures SSLCertVerificationError CERTIFICATE_VERIFY_FAILED; Similarweb HTTP 202 (2.008 byte, trang thử thách); AppMagic HTTP 200 vỏ JS không có số; AppAdvice URLError(gaierror(11001, 'getaddrinfo failed')); apppricinglab và appbot HTTP 404; mwm.ai đọc được: 411 ratings, 4,7, không mốc ngày."},
    {"what": "In-App Event/thẻ Today đã kết thúc trong cửa sổ", "status": "một phần", "note": "Trang chỉ liệt kê mục đang chạy; tài liệu đường cũ không có khoá sự kiện."},
    {"what": "Custom Product Page và URL đích quảng cáo", "status": "một phần", "note": "Tìm được 1 CPP qua link trong bản tin 01/10; Apple không liệt kê CPP; Ad Library không lưu URL đích nên không biết ppid của quảng cáo Meta; các số bản tin khác thuộc kênh web."},
    {"what": "Ảnh store ở cửa hàng khác US (nội dung chữ)", "status": "chưa-thử-vì", "note": "Không thu thập lại theo phạm vi người chốt; mã tài sản ảnh khác US ở 108/115 cửa hàng (tên tệp giống) nên chưa biết có bản địa hoá chữ trên ảnh không."},
    {"what": "Nội dung trong app (onboarding, paywall), App Store Connect của Colora", "status": "chưa-thử-vì", "note": "Luật nhiệm vụ: chỉ nguồn công khai, không tài khoản; App Store Connect chỉ có cho app của nhóm."},
]

# ------------------------------------------------------------------ CÂU HỎI MỞ
OQ = [
    {"question": "Giá Premium Weekly (US) thật sự là bao nhiêu trong 13–17/10 và có đổi $2,99 → $4,99 không?", "missing_field": "Trường “Premium Weekly” trong bản thô trang store ngày 13–17/10 (danh sách mua trong app)", "source_to_get_it": "Bản kéo gốc 15/10 (không còn trên đĩa); lịch sử giá trong App Store Connect của chủ app; không có đường công khai (Wayback 0 bản; AppTweak/Sensor Tower bị luật dự án cấm)."},
    {"question": "Phần nào của +101 lượt chấm sao US rơi trong 13–31/10, và rơi vào ngày nào?", "missing_field": "userRatingCount (và hist 5→1 sao) của US theo ngày từ 17/10 đến 03/11", "source_to_get_it": "Đọc Lookup theo lịch từ nay (không hồi tố); Sales/Ratings trong App Store Connect của chủ app; chuỗi theo ngày của tracker (AppGoblin chỉ có chuỗi tuần, dừng ở 19/10)."},
    {"question": "CPP ppid=3459465c-… tạo/đổi ngày nào, quảng cáo Meta hay bản tin nào dẫn về nó, và còn CPP khác không?", "missing_field": "Ngày tạo/cập nhật CPP; ppid trong URL đích của từng quảng cáo và bài (Ad Library không công bố)", "source_to_get_it": "Mở từng quảng cáo trên thiết bị để thấy URL đích; các số bản tin khác của Didi (kênh web); App Store Connect của chủ app (danh sách CPP)."},
    {"question": "Hạng iPad Lifestyle cao ở PT, FI, AT, NL, NZ, SE… tương ứng bao nhiêu lượt cài/doanh thu và do nguồn nào?", "missing_field": "Lượt tải và doanh thu theo nước theo ngày 13–31/10; nguồn lưu lượng theo nước", "source_to_get_it": "Sales/Trends và Analytics của chủ app; AppMagic (hiện chỉ trả vỏ JS); đối chiếu lịch quảng cáo từng nước ở kênh ads_meta."},
    {"question": "Ảnh store ở 108 cửa hàng có mã tài sản khác US (cùng tên tệp) có chữ bản địa hoá không, và đổi ngày nào?", "missing_field": "Nội dung chữ trên ảnh store DE/FR/GB/CA/MX…; ngày tải lên", "source_to_get_it": "Tải ảnh từ link công khai trong trang listing từng nước rồi mở xem (chưa làm vì không thu thập lại); ngày tải lên: không công khai."},
    {"question": "Các gói sách “Fluffy Tales”, “Fluffy Times Vol. 2”, “Cat Life”, “Lovely Places” (và 19 tên tổng) được thêm vào danh mục gói mua ngày nào; có thêm gói nào trong cửa sổ không?", "missing_field": "Ngày thêm từng SKU; SKU ngoài 10–12 mục hiển thị", "source_to_get_it": "Lịch sử danh sách gói mua của chủ app (App Store Connect); ngày ra sách của Didi (kênh IG/web, trang bán sách)."},
    {"question": "Có In-App Event hoặc thẻ Today nào chạy rồi kết thúc trong 13–31/10 không?", "missing_field": "Lịch sử shelf appEvents/featuredIn", "source_to_get_it": "Không công khai sau khi hết; chỉ chủ app (App Store Connect) hoặc bản lưu trang trong cửa sổ (Wayback 0 bản)."},
    {"question": "CA 15/10, ES 16/10 và US 01/11 có được nhà phát triển trả lời sau 03/11 không (chu kỳ các đợt trả lời 20,0 và 16,0 ngày)?", "missing_field": "Phản hồi nhà phát triển cho 3 đánh giá này sau 03/11", "source_to_get_it": "Đọc lại bằng đường đọc cũ của iTunes sau 03/11 (không hồi tố)."},
    {"question": "Lời nhà phát triển “we never advertised on Google” (10/10) có khớp dữ liệu quảng cáo Google 13–31/10 không?", "missing_field": "Danh sách quảng cáo Google của Colora/AF10 S.r.l. trong cửa sổ", "source_to_get_it": "Google Ads Transparency Center — kênh ads_other đã chốt riêng; đối chiếu ở bước tổng hợp."},
]

# ------------------------------------------------------------------ NUMBERS USED
NUM = [
    f"Cửa sổ = {vn(R['window_days'], 1)} ngày (13/10 00:00Z → 31/10 23:59:59Z) (quy ước nhiệm vụ)",
    f"Số bản iOS trong cửa sổ = 0; bản mới nhất 1.0.27 = 2026-10-09T15:21:12Z (lịch sử phiên bản {V['n_versions']} bản — Raw Data/Market Metrics/art/2026/VersionHistory/ios_versionHistory_6755427681_us_2026-11-03.csv; Lookup {SF['n_with_app']}/{SF['n_with_app']} cửa hàng, 03/11; tính lại ios_recompute.py)",
    f"Khoảng cách từ 1.0.27 đến đầu cửa sổ / hết cửa sổ / giờ đọc 03/11 07:34Z = {d_start} / {d_end} / {d_read} ngày (tính lại)",
    f"Số bản theo khối 19 ngày: 05–23/09 = {b['05-23/09']}; 24/09–12/10 = {b['24/09-12/10']}; 13–31/10 = {b['13-31/10']} (lịch sử phiên bản, 03/11)",
    f"Số bản theo tháng 2026 = 03: {V['by_month']['2026-03']}; 05: {V['by_month']['2026-05']}; 08: {V['by_month']['2026-08']}; 09: {V['by_month']['2026-09']}; 10: {V['by_month']['2026-10']} (đến 09/10) (lịch sử phiên bản, 03/11)",
    f"Khoảng cách dài nhất giữa hai bản = {vn(V['longest_gap']['days'], 2)} ngày ({V['longest_gap']['from']} → {V['longest_gap']['to']}); trung vị khoảng cách 31/08→09/10 = {vn(V['median_gap_aug31_to_oct9_days'], 1)} ngày (tính lại)",
    f"Đánh giá có chữ = {RV['n_text_reviews']} (US {RV['by_storefront']['us']}, GB {RV['by_storefront']['gb']}, CA {RV['by_storefront']['ca']}, AU/NZ/DE/FR/BE/ES/NL 1 mỗi nước); trong cửa sổ = {RV['n_in_window']}: CA 2026-10-15T05:43:14Z 1★ và ES 2026-10-16T20:17:01Z 1★, cả hai bản 1.0.27, isEdited=false (v13_legacy_reviews_all.csv, đường đọc cũ iTunes, 03/11)",
    f"US: đánh giá có chữ trong cửa sổ = {RV['us_in_window']}; liền trước {RV['us_last_before_window']}, liền sau {RV['us_first_after_window']}; trống {vn(RV['us_gap_days'])} ngày (tính lại)",
    f"Phản hồi nhà phát triển = {RV['dev_responses_n']} (04/09 ×{RV['dev_bursts']['2026-09-04']}, 24/09 ×{RV['dev_bursts']['2026-09-24']}, 10/10 ×{RV['dev_bursts']['2026-10-10']}); mới nhất {RV['dev_response_latest']}; trong cửa sổ = {RV['dev_responses_in_window']}; cách nhau {vn(RV['dev_burst_gap_days'][0])} và {vn(RV['dev_burst_gap_days'][1])} ngày; {vn(RV['days_since_last_reply_at_read'])} ngày đến 03/11 07:34Z",
    f"Tỷ lệ có phản hồi = {RV['dev_responses_n']}/{RV['n_text_reviews']} = {vn(RV['dev_reply_share_all'])}% đánh giá có chữ (tính lại)",
    f"Đánh giá ≤3 sao có chữ từ 22/09 = {RV['low_star_since_0922']['n']} (GB 22/09, US 26/09, US 08/10, CA 15/10, ES 16/10, US 01/11); nêu tiền/paywall = {RV['low_star_since_0922']['n_money_theme']}/{RV['low_star_since_0922']['n']} (đọc tay nội dung)",
    f"Lượt chấm sao US: {RT['baseline_1710']['n']} (17/10; hist 5→1 {h(RT['baseline_1710']['hist_5to1'])}; TB {vn(RT['baseline_1710']['avg'], 3)}) → {RT['now_0311_page']['n']} (trang 03/11; hist {h(RT['now_0311_page']['hist_5to1'])}; TB {vn(RT['now_0311_page']['avg'], 3)}) / {RT['lookup_0311']['userRatingCount']} (Lookup 03/11)",
    f"Tăng US = +{RT['increment_page']} (+{vn(RT['pct_growth_page'])}%) theo trang; +{RT['increment_lookup']} (+{vn(RT['pct_growth_lookup'])}%) theo Lookup; trung bình {vn(RT['per_day_page'], 2)}/{vn(RT['per_day_lookup'], 2)} lượt/ngày trong 17 ngày (giờ đọc 17/10 không rõ → ±1 ngày) (tính lại)",
    f"Tăng theo sao 5→1 = +{'/+'.join(str(x) for x in inc)}; 5 sao = {vn(RT['share_5star_of_increment_pct'])}% mức tăng; tỷ lệ ≤2 sao {vn(RT['le2star_share_baseline_pct'])}% → {vn(RT['le2star_share_now_pct'])}% tổng (tính lại)",
    f"Đánh giá có chữ/lượt chấm sao US = 17/{RT['baseline_1710']['n']} = {vn(RT['text_reviews_share_baseline_pct'])}% (17/10) → 18/{RT['now_0311_page']['n']} = {vn(RT['text_reviews_share_now_pct'])}% (03/11); mức tăng 1/{RT['increment_page']} = {vn(RT['new_text_per_new_rating_pct'])}%",
    f"Tốc độ sao theo tuần của AppGoblin (T3, phạm vi đếm không rõ) = {vn(AGW['2026-09-28']['ratings_per_day'], 2)} (tuần 28/09), {vn(AGW['2026-10-05']['ratings_per_day'], 2)} (05/10), {vn(AGW['2026-10-12']['ratings_per_day'], 2)} (12/10), {vn(AGW['2026-10-19']['ratings_per_day'], 2)} (19/10) lượt/ngày (v09_appgoblin_weekly_metrics.csv)",
    f"Lượt chấm sao toàn cầu = {SF['sum_userRatingCount']} ({SF['n_with_app']} cửa hàng có app; {SF['n_with_ratings']} cửa hàng có số; US {vn(SF['us_share_pct_lookup'])}% theo Lookup); 25 cửa hàng của collector = {SF['collector_subset_sum']}; +{SF['extra_ratings_from_unchecked']} từ 10 cửa hàng thêm (v03_allstores_lookup.csv, 03/11)",
    f"Cửa hàng: {SF['n_lookup']} mã tra cứu → {SF['n_with_app']} có app, {SF['n_without_app']} không (gồm IN, ZA); cả {SF['n_with_app']} đều 1.0.27 / 2026-10-09T15:21:12Z (03/11)",
    f"AppGoblin: {RK['n_points_total']} mốc, {RK['n_countries_total']} cửa hàng (07/09–02/11); trong cửa sổ {RK['n_points_in_window']} mốc ở {RK['n_countries_in_window']} cửa hàng, 12 ngày có dữ liệu (19–24/10, 26–31/10) (v09_appgoblin_ranks_by_country.csv; tính lại)",
    f"US iPad Lifestyle trong cửa sổ ({US_F['n']} mốc): Free #{US_F['min']}–#{US_F['max']} (trung vị #{vn(US_F['median'])}); Grossing #{US_G['min']}–#{US_G['max']} (trung vị #{vn(US_G['median'])}); 12/10 #52/#17; 02/11 #40/#21; Apple RSS 03/11 #40/#23; Apple RSS 16/10 (mốc nền) #37/#21",
    f"Chạm top-10 trong cửa sổ = {RK['n_grossing_top10']} cửa hàng ở Top Grossing iPad, {RK['n_free_top10']} ở Top Free iPad, hợp {RK['n_countries_any_top10']} cửa hàng (AppGoblin, tính lại)",
    "FI Top Grossing iPad = #2 (27/10), #4 (28/10), #2 (30/10), #2 (31/10), #2 (02/11), Apple RSS 03/11 #3; PT = #30 (26/10) → #1 (29/10) → #4 (30/10) → #11 (31/10) → #39 (02/11) (AppGoblin; Apple RSS)",
    f"Apple RSS 03/11 ({RSS['n_queries']} truy vấn, 50 cửa hàng × 4 bảng): Colora trong top-100 Free iPad Lifestyle ở {RSS['free_ipad_lifestyle_in_top100']} cửa hàng, Grossing iPad Lifestyle ở {RSS['grossing_ipad_lifestyle_in_top100']}, iPhone Grossing Lifestyle ở 1 (FI #25) (v14_charts_intl_20261103.csv)",
    f"Đối chiếu AppGoblin 02/11 với Apple RSS 03/11 = {RSS['crosscheck_pairs']} cặp; chênh tuyệt đối trung vị {RSS['crosscheck_median_abs_diff']}, trung bình {vn(RSS['crosscheck_mean_abs_diff'], 2)}, tối đa {RSS['crosscheck_max_abs_diff']}; Apple có số hạng cao hơn ở {RSS['crosscheck_apple_worse_n']}/{RSS['crosscheck_pairs']} cặp (tính lại)",
    f"Hạng iPhone trong cửa sổ (AppGoblin) = {RK['iphone_chart_countries_in_window']['TOP_FREE_IOS: LIFESTYLE']} cửa hàng Free, {RK['iphone_chart_countries_in_window']['TOP_GROSSING_IOS: LIFESTYLE']} cửa hàng Grossing; tốt nhất FI Grossing #18 (28/10)",
    f"CPP: 8 iPhone + 8 iPad; {CPPX['iphone']['n_same_as_default']}+{CPPX['ipad']['n_same_as_default']} ảnh đầu giống bộ mặc định (sai khác TB iPhone {vn(CPPX['iphone']['rows'][0]['mean_abs_diff'], 2)}; iPad {vn(CPPX['ipad']['rows'][0]['mean_abs_diff'], 2)}–{vn(CPPX['ipad']['rows'][2]['mean_abs_diff'], 2)} sau thu nhỏ), 5+5 ảnh mới (sai khác gần nhất ≥ 9,7) (tính lại pixel)",
    f"Ảnh store mặc định: 10 iPhone + 10 iPad; 6/10 ảnh iPad trùng ảnh 17/10 (sai khác 2,5–6,3/255 so với ≥ 26); mã tài sản trùng US ở {R['screens_115']['n_same_asset_uuid_as_us']}/{R['screens_115']['n_stores']} cửa hàng ({', '.join(c.upper() for c in R['screens_115']['stores_same_asset_uuid_as_us'])}), khác ở {R['screens_115']['n_different_asset_uuid']}; tên tệp giống ở {R['screens_115']['n_same_file_names_as_us']}/{R['screens_115']['n_stores']}",
    f"Gói mua: {IAP['n_names_union_115']} tên ({IAP['n_premium']} Premium + {IAP['n_books']} sách) trên {SF['n_with_app']} trang; Weekly hiện ở {IAP['weekly_in_n_stores']} cửa hàng, Annual {IAP['annual_in_n_stores']}, Monthly {IAP['monthly_in_n_stores']}; US web 10 SKU, bản chụp 27/10 {IAP['legacy_1027_n_addons']} SKU (v06b_iap_union.csv; v12_legacy_endpoint_cache_test.json)",
    "Giá US = Annual $39,99; Weekly $4,99; Monthly $9,99; sách $5,99 — 17/10 (CSV store), 27/10 (bản chụp), 03/11 (trang)",
    f"Weekly “2,99”: báo cáo nội bộ 17/10 (“kéo 15/10”) (đã dò thấy: {yn(IAP['baseline_report_weekly_299_text_found'])}); Reddit {IAP['reddit_0510']['date_utc']}; Lake cũng “tuần 2,99; tháng 9,99” trong bảng nội bộ 16/10 (đã dò thấy: {yn(IAP['lake_weekly_299_in_messaging_map'])})",
    f"Sổ index RSS repo: {R['repo_index_rss']['rows_zero_reviews']}/{R['repo_index_rss']['colora_rows']} hàng Colora ghi 0 đánh giá; thực tế {RV['n_text_reviews']} đánh giá có chữ (rss_reviews_index.csv; đường đọc cũ)",
    f"AppGoblin lượt cài ước lượng (T3, mô hình) = {AGW['2026-09-21']['installs_est']} (tuần 21/09) → {AGW['2026-09-28']['installs_est']} → {th(AGW['2026-10-05']['installs_est'])} → {th(AGW['2026-10-12']['installs_est'])} → {th(AGW['2026-10-19']['installs_est'])} (tuần 19/10), gấp {vn(AGW['installs_ratio_1019_vs_0921'])} lần",
    f"Đối chiếu lịch quảng cáo Meta (digest ads_meta; T4): {len(XADS['top10_with_ads'])}/{RK['n_grossing_top10']} cửa hàng chạm top-10 Top Grossing iPad có mã quảng cáo ({', '.join(XADS['top10_with_ads'])}); {', '.join(XADS['top10_without_ads_seen'])} không thấy mã",
    f"Đỉnh Top Grossing iPad sau ngày dừng mã quảng cáo Meta của nước đó (digest ads_meta; T4) = NZ {XADS['peak_after_stop_days']['NZ']} ngày (dừng 15/10, đỉnh 21/10); ES {XADS['peak_after_stop_days']['ES']} ngày (dừng 27/10, đỉnh 29/10); SE {XADS['peak_after_stop_days']['SE']} ngày (dừng 28/10, đỉnh 30/10)",
    f"Số mục: result.json = {R['input_counts']['collect_items_in_result_json']} (trong cửa sổ {R['input_counts']['collect_items_in_window_result_json']}); items.csv = {R['input_counts']['items_csv_rows']} (trong cửa sổ {R['input_counts']['items_csv_in_window']}); kiểm chứng {R['input_counts']['verdicts']['confirmed']} confirmed, {R['input_counts']['verdicts']['corrected']} corrected, 0 refuted; {R['input_counts']['missed_items']} mục sót ({R['input_counts']['missed_in_window']} trong cửa sổ); vắng mặt {R['input_counts']['absences_hold']}/{R['input_counts']['absences_checked']} holds",
    f"Khoảng cách tới biên cửa sổ = CA {vn(R['boundary_hours']['ca_review_1510'])} giờ; ES {vn(R['boundary_hours']['es_review_1610'])} giờ; bản chụp 27/10 {vn(R['boundary_hours']['cache_snapshot_2710'])} giờ; không mục nào ≤ 12 giờ (mốc AppGoblin 31/10 giờ không rõ → gắn boundary_flag)",
]

CORR = [
    "ios-11 (kiểm chứng: corrected) → áp: đánh giá 4 sao 06/10 “Color picker doesn’t work” CÓ phản hồi công khai của nhà phát triển 10/10 22:23:20Z “Bug fixed in the latest version :)” (đọc qua đường đọc cũ; trang web không nhúng). Giữ lưu ý của collector: thứ tự thời gian (bản 1.0.27 ngày 09/10 thêm bảng chọn màu) không chứng minh nhân quả; đây là lời tự khai của hãng (T2), không phải kiểm tra kỹ thuật độc lập.",
    "ios-17 (corrected) → áp: bỏ ý “không có lịch sử hạng công khai”; AppGoblin (T3) có hạng theo ngày cho 50 cửa hàng (500 mốc trong cửa sổ, 45 cửa hàng), đối chiếu Apple RSS 03/11 cùng cỡ hạng; bảng Mỹ chỉ là một phần: FI và SE đứng #3 Top Grossing iPad Lifestyle ở 03/11.",
    "ios-20 (corrected) + vắng mặt “Không thấy Custom Product Page” (holds=false) → áp: bác; chuyển thành phát hiện F3 “Colora CÓ CPP” (ppid trong bản tin 01/10). Collector chỉ quét 4 trang và manifest quảng cáo, chưa quét từng bản tin.",
    f"Phạm vi mở rộng (kiểm chứng): 27 → {SF['n_lookup']} mã cửa hàng ({25} → {SF['n_with_app']} có app); tổng lượt chấm sao {SF['collector_subset_sum']} → {SF['sum_userRatingCount']} (+{SF['extra_ratings_from_unchecked']} từ 10 cửa hàng chưa kiểm); tên gói mua 18 → {IAP['n_names_union_115']} (thêm “Cozy Worlds” ở MX, MY).",
    "profile_deltas “đánh giá có chữ 27 → 30 (+3)” của collector → diễn giải lại: chỉ US 01/11 chắc chắn đăng sau 17/10; CA 15/10 và ES 16/10 đã đăng trước ngày ghi của bản nền 17/10 nhưng không có trong đó, nên bản 17/10 có thể đếm thiếu (nhất quán với RSS rỗng thất thường) — T4.",
    "Vắng mặt “Không có bộ ảnh store bản địa hoá riêng ở 115 cửa hàng” (verifier bổ sung, holds=true) → HẠ, không đưa vào vắng mặt đã kiểm chứng: bằng chứng chỉ là tên tệp giống nhau ở 115/115 trang, trong khi mã tài sản ảnh khác US ở 108/115 cửa hàng (v06_screens_by_store.csv; trùng US chỉ ở US, RU, CN, HK, KR, MO, TW); nội dung ảnh chưa được so → chuyển thành câu hỏi mở.",
    "Số ratingCount 259 trong tài liệu đường cũ mang dấu 27/10 (kiểm chứng ghi ratingCount nhưng không nêu như mốc) → KHÔNG dùng làm mốc ngày: trang 03/11 đã chứa đánh giá 01/11 (đến sau mốc 27/10) mà vẫn 259, nên số trong tài liệu không đóng băng ở 27/10 (kiểm tra lại từ page_us_scrubbed.json: id đánh giá 01/11 xuất hiện 5 lần).",
    "ios-v08 (kiểm chứng, T3) → giữ nhưng verification = unverified, hạ thành “chưa chốt”; thêm kiểm tra trực tiếp: dòng giá của Lake trong bảng nội bộ 16/10 (“tuần 2,99; tháng 9,99; năm 39,99–59,99”) trùng bộ 2,99/9,99 ghi cho Colora ở 15/10 (khả năng lẫn app, T4); không cửa hàng nào trong 115 trang hiện Weekly $2,99.",
    "Số mục in-window: collector 2 + kiểm chứng 5 (ios-v02, v03, v06, v07, v08) = 7 mục trong cửa sổ; 5 mục sót ngoài cửa sổ (v01, v04, v05, v09, v10) được dùng làm mốc neo (v01, v04), phát hiện/số (v05, v09, v10); mốc neo giữ 3.",
    f"Mốc AppGoblin: nhãn ngày có thể lệch múi giờ (Apple RSS 03/11 so với AppGoblin 02/11: chênh trung vị {RSS['crosscheck_median_abs_diff']} hạng, tối đa {RSS['crosscheck_max_abs_diff']}) → mốc 31/10 gắn boundary_flag, không đọc là mốc theo giờ UTC.",
    "Phân xử mâu thuẫn collector–verifier: không có mục nào bị bác (0 refuted); 3 mục chỉnh (ios-11, ios-17, ios-20) đều được áp; verdict “holds=false” của vắng mặt CPP được áp thành phát hiện ngược.",
]

META = {
    "channel_name": "App Store (iOS)",
    "product": "AA (Artasy); đối thủ Colora (iOS 6755427681)",
    "window_utc": ["2026-10-13T00:00:00Z", "2026-10-31T23:59:59Z"],
    "collected_on": "2026-11-03", "closed_on": "2026-11-04",
    "tier_scale": TIER_SCALE,
    "inputs": ["synthesis/_inputs/collect_ios.json", "synthesis/_inputs/verify_ios.json", "ios/items.csv (67 mục)", "ios/notes.md", "ios/verify/* (v01–v17, verify_verdicts.csv)", "ios/ios_*_20261103.csv", "Raw Data/Market Metrics/art/2026/VersionHistory/ios_versionHistory_6755427681_us_2026-11-03.csv", "Raw Data/Market Metrics/art/2026/StoreReviews/rss_reviews_index.csv", "digest_ads_meta.json (chỉ để đối chiếu lịch quảng cáo, T4)"],
    "recompute": "synthesis/_scripts/ios_recompute.py → ios_recompute_output.json (assert các số gốc); ios_build_digest.py lấy mọi số trong văn bản từ đầu ra này",
    "verifier_summary": "19 mục: 16 confirmed, 3 corrected (ios-11, ios-17, ios-20), 0 refuted; 10 mục sót (5 trong cửa sổ: ios-v02, v03, v06, v07, v08; 5 ngoài); 12 dòng vắng mặt: 11 holds=true, 1 holds=false (CPP). Người chốt hạ thêm 1 holds=true (ảnh bản địa hoá) vì bằng chứng chỉ là tên tệp.",
    "closer_viewed_t1": "Người chốt đã mở xem: ảnh đầu trang listing US 03/11 (page_top_us_20261103.png); bảng CPP iPhone #3–#4, #5–#6, #7–#8; bảng ảnh mặc định iPhone #5–#6; bảng so 6 ảnh iPad 17/10 với 03/11; tính lại pixel 8+8 ảnh CPP với 10+10 ảnh mặc định (ios_recompute.py). Collector và verifier đã mở 20/20 ảnh mặc định và 8+8 ảnh CPP (OCR cho phần còn lại).",
    "timeline_note": "7 mục trong cửa sổ (2 thu thập + 5 sót do kiểm chứng) và 3 mốc neo (01/10 bản tin lộ CPP; 09/10 bản 1.0.27; 10/10 phản hồi đánh giá). Các ảnh chụp 03/11 (listing, giá, ảnh, hạng, trang nhà phát triển) và đánh giá US 01/11 nằm ngoài cửa sổ nên không đưa vào mốc; dùng ở phát hiện/so với 15–17/10. Mốc hạng AppGoblin ghi theo khoảng ngày (date_end_utc).",
    "forbidden_check": "Không kết luận phủ định trơ trọi (mỗi vắng mặt kèm cách liệt kê, số mục, mục mới nhất, chỗ có thể sót); không khuyến nghị cho Artasy; không lưu tên/ảnh/username người dùng thường (chỉ nội dung, ngày, sao, nước); không in/ghi token; số tại ngày đọc luôn gắn ngày đọc 03/11.",
}

DIGEST = {
    "channel": "ios",
    "meta": META,
    "channel_verdict": VERDICT,
    "timeline": TIMELINE,
    "findings": FINDINGS,
    "vs_baseline": VS_BASELINE,
    "verified_absences": ABS,
    "capability_map": CAP,
    "open_questions": OQ,
    "numbers_used": NUM,
    "corrections_applied": CORR,
}

# ------------------------------------------------------------------ KIỂM TRA
assert len([t for t in TIMELINE if t["in_window"]]) == 7 and len([t for t in TIMELINE if not t["in_window"]]) == 3
assert all(k in t for t in TIMELINE for k in ("date_utc", "in_window", "actor", "event", "tier", "refs", "url", "verification", "colora_related", "same_event_key"))
assert all(t["actor"] in ("colora", "founder", "partner", "third_party", "platform") for t in TIMELINE)
assert all(t["verification"] in ("confirmed", "corrected", "missed-by-collector", "unverified") for t in TIMELINE)
assert len({t["same_event_key"] for t in TIMELINE}) == len(TIMELINE)
assert len(FINDINGS) <= 8
for f in FINDINGS:
    for k in ("claim", "evidence", "tier", "confidence", "alternative_explanations", "data_needed", "refs"):
        assert f[k], k
assert R["input_counts"]["missed_in_window"] == 5 and R["reviews"]["n_in_window"] == 2

with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(DIGEST, fh, ensure_ascii=False, indent=1)
json.load(open(OUT, encoding="utf-8"))  # hợp lệ
print("OK", OUT, os.path.getsize(OUT), "bytes;",
      "timeline", len(TIMELINE), "findings", len(FINDINGS), "vs_baseline", len(VS_BASELINE), "absences", len(ABS),
      "capability", len(CAP), "open_questions", len(OQ), "numbers", len(NUM), "corrections", len(CORR))
