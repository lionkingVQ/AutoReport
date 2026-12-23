# -*- coding: utf-8 -*-
"""Dựng digest_play.json (kênh Google Play, Colora, cửa sổ 13-31/10/2026 UTC).

Đọc recompute_play_output.json (số tính lại từ dữ liệu thô), ASSERT mọi số đưa vào chữ, rồi ghi digest_play.json.
Chạy: PYTHONIOENCODING=utf-8 python -I -X utf8 build_digest_play.py
"""
import json
import os

ROOT = r"C:\QH\products\AA\Audited\research\colora_comms_20261013_20261031"
SYN = os.path.join(ROOT, "synthesis")
R = json.load(open(os.path.join(SYN, "_scripts", "recompute_play_output.json"), encoding="utf-8"))

# ----------------------------------------------------------------- ASSERT các số đã đưa vào chữ
iv = R["intervals_days"]


def near(a, b, tol=0.006):
    return abs(a - b) <= tol


# giá trị đầy đủ độ chính xác (tính riêng): 40.3387 | 59.3387 | 61.6517 | 48.1177 | 69.4308 | 7.7790 | 7.7393 | 4.2455 | 14.7545 | 17.0675 | 57.2333 phút
# chữ hiển thị làm tròn 1 chữ số thập phân từ giá trị đầy đủ: 40,3 | 59,3 | 61,7 | 48,1 | 69,4 | 7,8 | 7,7 | 4,2 | 14,8 | 17,1 | 57,2
assert near(iv["updated_to_window_start"], 40.34) and iv["updated_to_window_start_calendar_days"] == 41
assert near(iv["updated_to_window_end"], 59.34)
assert near(iv["updated_to_read_first"], 61.65)
assert near(iv["released_to_window_start"], 48.12) and iv["released_to_window_start_calendar_days"] == 49
assert near(iv["released_to_read_first"], 69.43)
assert near(iv["released_to_updated"], 7.78) and near(iv["released_to_newsletter"], 7.74)
assert near(iv["review_to_window_start"], 4.25) and near(iv["review_to_window_end"], 14.75)
assert near(iv["review_to_read_first"], 17.07)
assert near(R["intervals_minutes"]["newsletter_to_updated_minutes"], 57.23)
assert R["review_boundary"]["boundary_flag_le_12h"] is False and R["review_boundary"]["hours_from_window_start"] == 101.9
assert R["window"]["length_days_inclusive"] == 19
rc = R["reviews_collector"]
assert (rc["n_rows_calls"], rc["n_unique_pairs"], rc["n_pairs_returning_ge1"], rc["n_pairs_returning_0"],
        rc["n_calls_returning_ge1"], rc["n_calls_returning_0"]) == (29, 27, 8, 19, 10, 19)
rp = R["reviews_verifier_rpc"]
assert (rp["n_commands"], rp["n_distinct_hl_codes"], rp["n_commands_returning_1"], rp["n_commands_returning_0"],
        rp["unique_reviews"]) == (111, 88, 17, 94, 1)
assert len(rp["hl_codes_returning_1"]) == 9 and rp["n_distinct_hl_codes"] - len(rp["hl_codes_returning_1"]) == 79
assert R["review_text"]["text_len_chars"] == [384] and R["review_text"]["stars"] == [4]
p12 = R["pages_12"]
assert p12["n_pages"] == 12 and p12["distinct_updated_iso"] == ["2026-09-02T15:52:16Z"] and p12["distinct_version"] == ["1.0.2"]
assert p12["distinct_real_installs"] == ["2601"] and p12["rating_block_51_present_any"] is False and p12["promo_video_any"] is False
assert p12["pages_with_embedded_review"] == 5 and p12["n_distinct_screenshot_ids_across_pages"] == 8
assert p12["distinct_min_android_sdk"] == ["28"]
assert sorted(len(v) for v in p12["description_sha1_groups"].values()) == [1, 1, 1, 1, 2, 6]
sf = R["storefronts_60"]
assert sf["n_rows"] == 60 and sf["n_http_200"] == 60 and len(sf["distinct_updated_iso"]) == 1 and len(sf["distinct_version"]) == 1
le = R["listing_en_us"]
assert (le["title_len"], le["short_len"], le["description_len_chars"], le["total_title_short_desc_len"]) == (26, 80, 1903, 2009)
kc = le["keyword_counts_title_short_description"]
for k in ("digital", "brush", "canvas", "premium", "real (từ nguyên)", "AI (từ viết hoa)", "never", "daily", "every day",
          "PDF", "import", "paper", "screen", "studio"):
    assert kc[k] == 0, (k, kc[k])
assert kc["artist"] == 1 and kc["subscri"] == 1 and kc["purchase"] == 1 and kc["marker"] == 4 and kc["Ohuhu"] == 3 and kc["native ads"] == 1
ds = R["data_safety"]
assert (ds["shared_categories"], ds["collected_categories"], ds["collected_types_n"], ds["optional_flag_types_n"]) == (4, 8, 14, 6)
im = R["images"]
assert im["n_files_verifier"] == 10 and im["n_same_sha1_as_collector"] == 10 and im["n_with_last_modified_header"] == 0
sd = R["search_and_developer"]
assert sd["n_rank1"] == 5 and sd["queries_n"] == 8 and len(sd["developer_pages_http200_with_package"]) == 3 and len(sd["developer_pages_404"]) == 4
ar = R["archives_verifier"]
assert (ar["cdx_prefix_checks"], ar["cdx_prefix_http200_empty"], ar["cdx_prefix_http503"], ar["common_crawl_indices"],
        ar["common_crawl_404"], ar["common_crawl_504"], ar["wayback_availability_429"]) == (13, 12, 1, 8, 7, 1, 2)
ios = R["ios_release_cadence"]
assert ios["n_versions_total"] == 24 and ios["releases_after_android_update_to_last_ios"] == 12 and ios["n_releases_in_window"] == 0
assert near(ios["span_days_android_update_to_last_ios"], 36.98) and near(ios["mean_gap_days_between_those_releases"], 3.35) and near(ios["max_gap_days_between_those_releases"], 11.26) and ios["max_gap_between_versions"] == ["1.0.24", "1.0.25"]
assert near(ios["median_gap_days_between_those_releases"], 2.07)
assert near(ios["last_ios_to_window_start_days"], 3.36) and near(ios["last_ios_to_read_first_days"], 24.67)
assert ios["n_releases_after_window_to_read"] == 0 and ios["versions_after_android_update"][0] == "1.0.15" and ios["versions_after_android_update"][-1] == "1.0.27"
bl = R["baseline_17_10"]
assert bl["colora_days_since_update_at_17_10"] == 45 and bl["peers_n"] == 12 and bl["peers_median_days"] == 7.0
assert bl["peers_n_with_age_lt_colora"] == 11 and bl["peers_days_since_update_at_17_10_sorted"][-1] == 302
cmp_ = R["compare_17_10_vs_03_11"]
assert cmp_["n_fields"] == 10 and cmp_["n_same"] == 10
ic = R["input_counts"]
assert ic["collector_items"] == 5 and ic["collector_items_in_window"] == 1 and ic["collector_absences"] == 9 and ic["collector_blocked"] == 7
assert ic["verifier_verdicts"] == {"confirmed": 3, "corrected": 2} and ic["verifier_missed_items"] == 4
assert ic["verifier_absences_holds_true"] == 9 and ic["verifier_blocked_retried"] == 7

PLAY_URL = "https://play.google.com/store/apps/details?id=app.getcolora.android&hl=en&gl=us"
REL = "products/AA/Audited/research/colora_comms_20261013_20261031/"

# ----------------------------------------------------------------- meta
meta = {
    "channel_name": "Google Play",
    "product": "AA (Artasy); đối thủ Colora (iOS 6755427681; Android app.getcolora.android)",
    "window_utc": ["2026-10-13T00:00:00Z", "2026-10-31T23:59:59Z"],
    "window_length_days_inclusive": 19,
    "collected_on": "2026-11-03",
    "closed_on": "2026-11-04",
    "tier_scale": ("Thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): T1 = đã tự mở xem ảnh/khung hình/trang "
                   "và đọc nội dung; T2 = ngày/số/chữ do nền tảng trả mà chưa xem hình; T3 = bên thứ ba; T4 = suy luận của người viết."),
    "read_date_note": ("Lượt tải, điểm, đánh giá là số TẠI NGÀY ĐỌC 03/11/2026 (07:30–09:21Z), không phải số trong cửa sổ; "
                       "Play không có dòng thời gian công khai nên chỉ thấy trạng thái hiện tại + ngày “Updated on”/“Released on”."),
    "inputs": [REL + "synthesis/_inputs/collect_play.json", REL + "synthesis/_inputs/verify_play.json",
               REL + "play/ (items.csv, notes.md, các CSV/JSON bằng chứng)", REL + "play/verify/ (v1–v9, verify_result.json)",
               "products/AA/Audited/research/gtm_us_coloring_20261017/store/play_us_snapshot_20261017.csv (mốc nền 17/10)",
               "Raw Data/Market Metrics/art/2026/VersionHistory/ios_versionHistory_6755427681_us_2026-11-03.csv (chỉ để đối chiếu nhịp ra bản iOS; nguồn = trang App Store US)"],
    "recompute": REL + "synthesis/_scripts/recompute_play.py -> recompute_play_output.json (mọi số phái sinh)",
    "builder": REL + "synthesis/_scripts/build_digest_play.py (ASSERT số trong chữ khớp recompute)",
    "own_viewing_T1": [
        "scratchpad/colora-comms-20261103/media/play/shots/contact_sheet.png (bảng 8 ảnh + hồ sơ)",
        "…/shots/view_screenshot_03.png, view_screenshot_08.png (cỡ lớn)", "…/shots/feature_graphic.png",
        "…/shots/play_page_en_us_desktop.png, play_page_en_us_mobile.png (trang Play dựng bằng trình duyệt thật)",
        "…/verify/shots/v_about_dialog_bottom.png (hộp thoại About this app)", "…/verify/shots/v_app_support_mobile.png (khối App support)",
        "…/verify/shots/v_crop_claims_04_02.png (ảnh #4 và #2 cắt vùng chữ)"],
    "privacy_note": ("Không lưu tên/ảnh/username người dùng thường (đánh giá, bài trong ảnh #1, danh sách palette #7); "
                     "không ghi lại email/số điện thoại hiển thị ở khối App support (thông tin liên hệ doanh nghiệp) — chỉ giữ tên pháp nhân và địa chỉ."),
    "scope_note": ("Chỉ nguồn công khai, không đăng nhập; không dùng AppTweak/Sensor Tower; không dùng Meta Graph; "
                   "iOS và quảng cáo Meta/IG/Linktree chỉ được nhắc để đối chiếu, thuộc kênh khác."),
}

channel_verdict = (
    "Trong 13–31/10/2026 (UTC) trang Google Play của Colora không hiện bản phát hành Android nào: vẫn “Updated on Sep 2, 2026” "
    "(2026-09-02T15:52:16Z), bản 1.0.2, “Bug fixes and improvements.” — bản mới nhất cách đầu cửa sổ 40,3 ngày và cách ngày đọc 03/11 "
    "61,7 ngày (T1 ngày hiển thị; T2 giờ). Độ tin cao cho “Play không hiện bản mới”, trung bình cho “Colora không phát hành gì” vì chỉ có "
    "một nguồn là chính Play (bản thử nghiệm và thay đổi từ xa không thấy được). Hoạt động duy nhất có ngày trong cửa sổ là 1 đánh giá "
    "của người dùng (17/10 05:53:30Z, 4 sao, bản 1.0.2, 0 lượt hữu ích, chưa có trả lời) (T2). 10/10 trường có thể so với mốc 17/10 không đổi "
    "(nhóm lượt tải vẫn 1K+, không hiện điểm); mô tả, ảnh, What’s new không có mốc 17/10 nên không biết có đổi hay không. "
    "Cùng nhà phát hành, iOS ra 12 bản trong 37,0 ngày (02/09→09/10) rồi 0 bản trong cửa sổ (T2)."
)

# ----------------------------------------------------------------- timeline
timeline = [
    {
        "date_utc": "2026-08-25T21:10:27Z", "in_window": False, "actor": "colora",
        "event": ("Trang Play ghi “Released on Aug 25, 2026” cho app Android (mốc neo trước cửa sổ, cách đầu cửa sổ 48,1 ngày). Ngày hiển thị "
                  "đọc được trong hộp thoại “About this app” (T1); giờ 21:10:27Z lấy từ trường nhúng (T2). Hiểu đây là lần đầu app có mặt "
                  "trên Play chỉ là suy luận (T4), vì Google không giải thích trường này."),
        "tier": "T1 (ngày hiển thị) · T2 (giờ)", "refs": ["play-05"], "url": PLAY_URL, "verification": "corrected",
        "colora_related": "yes", "same_event_key": "colora-2026-08-25-2110-play-released", "boundary_flag": False,
        "date_basis": "ngày phát hành (Play, trường “Released on”)",
        "note": ("Sửa sau kiểm chứng: collector gắn T2 và ghi “lần đầu có mặt”; kiểm chứng đọc thấy chữ “Released on Aug 25, 2026” trên giao diện → T1; "
                 "diễn giải “lần đầu” → T4. Tôi đã tự mở ảnh hộp thoại (v_about_dialog_bottom.png). Báo cáo nền 17/10 (CL-03) đã ghi chênh lệch "
                 "25/08 so với email 02/09 nên đây là mốc LẶP LẠI, nay nâng tầng.")
    },
    {
        "date_utc": "2026-09-02T14:55:02Z", "in_window": False, "actor": "founder",
        "event": ("Bản tin beehiiv của Didi Plums “Colora is now on Android!” (phụ đề “PLUS: your coloring friends all in the same place”) thông báo "
                  "“Colora is officially on Google Play!”: bản Android khởi đầu có feed, Buddy Coloring, thử thách tháng, Ohuhu Palette Generator, "
                  "“the coloring studio will follow as soon as it's ready”; nút “Get Colora on Google Play” kèm tham số theo dõi của beehiiv. "
                  "Đăng 7,7 ngày sau mốc “Released on” và 57,2 phút TRƯỚC mốc “Updated on” của Play."),
        "tier": "T2", "refs": ["play-v03"], "url": "https://didiplums.beehiiv.com/p/colora-is-now-on-android", "verification": "missed-by-collector",
        "colora_related": "yes", "same_event_key": "founder-2026-09-02-1455-newsletter", "boundary_flag": False,
        "date_basis": "ngày đăng (datePublished 14:55:02.106Z; kiểm chứng đọc trang bản tin 03/11 09:17Z)",
        "note": ("Thuộc kênh bản tin/web — ghi ở đây để đối chiếu mốc Play 02/09 và câu “coloring studio will follow”. Kiểm chứng: bài mới nhất trên trang chủ và "
                 "sitemap beehiiv của Didi lúc 03/11 là “Your October's free page is finally here” (2026-10-01T21:02:04Z) nên không thấy bài nào đăng 13–31/10 "
                 "trên trang web này (thư gửi riêng không đăng web thì không thấy).")
    },
    {
        "date_utc": "2026-09-02T15:52:16Z", "in_window": False, "actor": "colora",
        "event": ("Mốc “Updated on Sep 2, 2026” của Play = bản 1.0.2, yêu cầu Android 9 trở lên, ghi chú “Bug fixes and improvements.” — bản Android mới nhất "
                  "tính đến 03/11 (cách đầu cửa sổ 40,3 ngày; cách ngày đọc 61,7 ngày). Ngày, số bản, yêu cầu Android đọc được trong hộp thoại "
                  "“About this app” (T1); giờ 15:52:16Z từ trường nhúng (T2)."),
        "tier": "T1 (ngày, số bản, yêu cầu Android) · T2 (giờ)", "refs": ["play-04"], "url": PLAY_URL, "verification": "confirmed",
        "colora_related": "yes", "same_event_key": "colora-2026-09-02-1552-play-update", "boundary_flag": False,
        "date_basis": "ngày cập nhật (Play, “Updated on”)",
        "note": ("Giá trị lặp lại ở 12 cặp ngôn ngữ/nước, 60 nước và 4 lần đọc (07:30Z, 08:25Z, 09:10Z, 09:21Z). Collector ghi số bản/Android 9+ là T2 "
                 "(thấp hơn thực tế); hộp thoại cho T1.")
    },
    {
        "date_utc": "2026-09-24", "in_window": False, "actor": "colora",
        "event": ("Điều khoản và Chính sách riêng tư của getcolora.com (hai liên kết gắn trên trang Play) cùng ghi “Effective date: February 8, 2026” và "
                  "“Last updated: September 24, 2026”: theo ngày tự khai, không cập nhật trong 13–31/10. Điều khoản: “In-app purchases are currently available "
                  "only in the iOS app, sold through the Apple App Store; the Android version of Colora does not offer in-app purchases at this time.” "
                  "Chính sách nêu quảng cáo qua “Google AdMob, Google User Messaging Platform, and Meta Audience Network”."),
        "tier": "T2", "refs": ["play-v02"], "url": "https://getcolora.com/legal/privacy", "verification": "missed-by-collector",
        "colora_related": "yes", "same_event_key": "colora-2026-09-24-legal-pages", "boundary_flag": False,
        "date_basis": "ngày cập nhật tự khai trên trang (không có Last-Modified hay ETag; đọc 03/11 09:17Z)",
        "note": "Không có bản lưu để biết nội dung thay đổi ngày 24/09 nên chỉ ghi ngày tự khai. Thuộc kênh web nhưng gắn trực tiếp với trường Privacy Policy/Terms của trang Play."
    },
    {
        "date_utc": "2026-10-17T05:53:30Z", "in_window": True, "actor": "third_party",
        "event": ("Người dùng đăng đánh giá công khai duy nhất của app Android trên Play: 4 sao, bản 1.0.2, 0 lượt hữu ích, chưa có trả lời của nhà phát hành; "
                  "khen việc đăng ảnh, kết nối nghệ sĩ, lấy cảm hứng; góp ý hashtag/link chưa bấm được và đề nghị mở rộng công cụ marker cồn sang bút chì màu/"
                  "marker acrylic; không nhắc quảng cáo hay ưu đãi (nội dung người dùng, không phải bài của Colora)."),
        "tier": "T2", "refs": ["play-01"], "url": PLAY_URL, "verification": "confirmed", "colora_related": "yes",
        "same_event_key": "third_party-2026-10-17-0553-play-review", "boundary_flag": False,
        "date_basis": "ngày đăng (epoch 1792216410 trong dữ liệu nhúng ds:10; đường gọi trực tiếp khớp; cách đầu cửa sổ 4,2 ngày = 101,9 giờ)",
        "note": ("Văn bản không nêu tên “Colora” (collector gắn mentions_colora = indirect) nhưng nằm trên trang Play của app và khớp tính năng đăng ảnh/marker cồn "
                 "trong mô tả nên tôi gắn colora_related = yes. Trang Play dựng bằng trình duyệt thật không có mục “Ratings and reviews” (tôi đã xem hai bản chụp) "
                 "nên giữ T2. Không lưu tên/ảnh người viết.")
    },
    {
        "date_utc": "2026-11-03T07:30:44Z", "in_window": False, "actor": "colora",
        "event": ("Trạng thái trang Play tại ngày đọc (sau cửa sổ; dùng làm bằng chứng phủ cho 13–31/10; đọc 07:30–09:21Z): “Colora: Coloring Community” · Ume Labs · "
                  "“1K+ Downloads” · “Contains ads” · không IAP · Social · Teen (Users Interact) · “Updated on Sep 2, 2026” · “Bug fixes and improvements.” · không hiện điểm, "
                  "không video; pháp nhân hiển thị AF10 SRL (Milano); icon + feature graphic + 8 ảnh 1.440×2.560 (đã mở xem); bản địa hoá de/es/fr/ja/pt-BR "
                  "(vi-VN chỉ mô tả ngắn); Data safety tự khai: chia sẻ 4 loại, thu thập 14 loại (8 nhóm)."),
        "tier": "T1", "refs": ["play-02", "play-03"], "url": PLAY_URL, "verification": "corrected", "colora_related": "yes",
        "same_event_key": "colora-2026-11-03-0730-play-listing-snapshot", "boundary_flag": False,
        "date_basis": "ngày quan sát (03/11, sau cửa sổ)",
        "note": ("Sửa sau kiểm chứng (play-02): khối pháp nhân/địa chỉ chỉ T2 lúc thu thập, kiểm chứng mở khối “App support” → T1; bổ sung cờ “Optional” của 6/14 loại dữ liệu thu thập. "
                 "play-03 (ảnh) xác nhận, thêm tiêu đề ảnh #3 mà OCR bỏ sót. Không có bản lưu để so chữ/ảnh với trước cửa sổ.")
    },
    {
        "date_utc": "2026-11-03T09:02:34Z", "in_window": False, "actor": "platform",
        "event": ("Quét trang Play ở 60 nước (gian hàng theo nước): 60/60 trả HTTP 200, cùng tên “Colora: Coloring Community”, cùng “Updated” 2026-09-02T15:52:16Z, "
                  "cùng bản 1.0.2, cùng nhóm “1,000+”; tìm kiếm Play (en-US, 8 truy vấn): Colora hạng 1 ở 5/8 truy vấn (tên app và biến thể), không có trong 29–30 kết quả đầu "
                  "của “Ume Labs”, “didi plums”, “AF10”; trang nhà phát triển “Ume Labs” ở 3 nước (us, it, vn) chỉ liệt kê 1 app."),
        "tier": "T2", "refs": ["play-v01", "play-v04"], "url": "https://play.google.com/store/search?q=colora&c=apps&hl=en&gl=us",
        "verification": "missed-by-collector", "colora_related": "yes", "same_event_key": "platform-2026-11-03-0902-play-search-countries",
        "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên (03/11, sau cửa sổ)",
        "note": ("Thứ hạng tìm kiếm là ảnh chụp tại thời điểm đọc, không phải trong cửa sổ. Trang nhà phát triển theo mã số (/store/apps/dev?id=...) trả 404, có thể do sai dạng URL "
                 "nên không dùng làm bằng chứng. 60 nước chỉ được kiểm tên, ngày, bản, nhóm tải (không kiểm khối video).")
    },
]

# ----------------------------------------------------------------- findings
findings = [
    {
        "claim": ("Trang Play của Colora không hiện bản phát hành Android nào trong 13–31/10/2026: “Updated on Sep 2, 2026” (2026-09-02T15:52:16Z), bản 1.0.2, "
                  "“Bug fixes and improvements.” — bản mới nhất cách đầu cửa sổ 40,3 ngày, cách cuối cửa sổ 59,3 ngày, cách ngày đọc 61,7 ngày."),
        "evidence": ("4 lần đọc cách nhau 1 giờ 50 phút (07:30Z, 08:25Z, 09:10Z, 09:21Z) cho cùng một giá trị; 12 trang cặp ngôn ngữ/nước và 60 nước (60/60 HTTP 200; 1 giá trị “Updated”, "
                     "1 số bản); hộp thoại “About this app” mở bằng trình duyệt thật: “Version 1.0.2”, “Updated on Sep 2, 2026”, “Requires Android 9 and up” (tôi đã mở xem ảnh hộp thoại); "
                     "mốc 17/10 (play_us_snapshot_20261017.csv) cũng “Sep 2, 2026”; đánh giá ngày 17/10 ghi bản 1.0.2 (cùng bản)."),
        "tier": "T1 (ngày hiển thị, số bản, yêu cầu Android) · T2 (giờ chính xác từ trường nhúng)",
        "confidence": "cao cho “Play không hiện bản mới nào sau 02/09 tại ngày đọc”; trung bình cho “Colora không phát hành gì cho Android trong cửa sổ” vì chỉ một nguồn (chính Play)",
        "alternative_explanations": ("Bản thử nghiệm kín/mở không hiện trên trang công khai; thay đổi từ xa (cấu hình phía máy chủ) không cần bản mới; bản đã gửi duyệt nhưng chưa phát hành; "
                                     "thay đổi chỉ ở chữ/ảnh trang Play không làm đổi “Updated on”; không có nguồn thứ ba hay bản lưu để đối chiếu độc lập."),
        "data_needed": ("Lịch sử bản dựng/track Android theo ngày — Play Console của chủ app (Ume Labs/AF10), hoặc trang bên thứ ba có lịch sử phiên bản Android "
                        "(hiện APKMirror/Aptoide/Uptodown/AppGoblin/APKFab không có Colora; APKPure/AppBrain/Chrome-Stats chặn bằng thử thách bot); đọc lại “Updated on” theo lịch từ nay để dựng chuỗi."),
        "refs": ["play-04", "play-v01", "play-02"],
    },
    {
        "claim": ("Cùng nhà phát hành, iOS có nhịp ra bản dày còn Android đứng yên: từ 02/09 đến 09/10 iOS ra 12 bản (1.0.15→1.0.27; khoảng cách trung vị 2,1 ngày) trong 37,0 ngày, Android 0 bản; "
                  "trong cửa sổ cả hai nền tảng đều 0 bản (bản iOS cuối 09/10 cách đầu cửa sổ 3,4 ngày; bản Android cuối cách 40,3 ngày)."),
        "evidence": ("Đếm lại từ ios_versionHistory_6755427681_us_2026-11-03.csv (24 dòng; cột nguồn = trang App Store US, đọc 03/11): 12 bản có ngày sau 2026-09-02T15:52:16Z (mốc Android), "
                     "bản cuối 1.0.27 ngày 2026-10-09T15:21:12Z; 0 bản trong 13–31/10; 0 bản sau cửa sổ đến 03/11 (24,7 ngày kể từ 09/10); khoảng cách trung bình 3,3 ngày, dài nhất 11,3 ngày (1.0.24 ngày 21/09 → 1.0.25 ngày 02/10). Android: 0 bản "
                     "sau 02/09 theo Play (xem phát hiện 1). Số bản iOS (1.0.27) và Android (1.0.2) đánh số độc lập nên không so với nhau."),
        "tier": "T2", "confidence": "cao cho số đếm; thấp cho lý do chênh lệch (T4)",
        "alternative_explanations": ("Android phát hành theo lịch khác hoặc chờ studio tô; iOS ra nhiều bản nhỏ vì mới phát hành studio tô (1.0.12 ngày 31/08) cần vá nhanh; "
                                     "đội nhỏ ưu tiên một nền tảng; chênh lệch có thể do cách ra bản chứ không do mức đầu tư."),
        "data_needed": "Kế hoạch phát hành Android và số bản dựng nội bộ — chỉ chủ app có; lịch sử phiên bản Android của bên thứ ba (đang bị chặn).",
        "refs": ["play-04"],
    },
    {
        "claim": ("Trang Play (03/11) định vị bản Android là “social app for color lovers”: mô tả và 8 ảnh nói về feed, hồ sơ Didi Plums, Buddy Coloring, thử thách tháng, Ohuhu Palette Generator "
                  "và kệ sách — không có câu nào mô tả công cụ tô màu trên màn hình trong app (riêng “Buddy Coloring” ghi “work on the same page” mà không nói rõ tô trong app hay nộp ảnh), "
                  "không giá/ưu đãi, không video; không có thông điệp “real artists / never AI / new page every day” của quảng cáo Meta."),
        "evidence": ("Đã mở xem bảng 8 ảnh 1.440×2.560, ảnh #3 và #8 cỡ lớn, feature graphic, trang desktop + mobile (T1): nhãn ảnh “SHARE THE COLOR”, “MEET YOUR PEOPLE”, “COLOR TOGETHER”, "
                     "“STAY CONSISTENT”, “OHUHU MATCHING”, “FULL CONTROL”, “FROM THE COMMUNITY”, “YOUR BOOKSHELF”; mô tả dài 1.903 ký tự mở bằng “Colora is the social app for color lovers.”; "
                     "quét từ khoá tôi tính lại trên tiêu đề + mô tả ngắn + mô tả dài (2.009 ký tự): 0 lần digital, brush, canvas, premium, real, AI, never, daily/every day, PDF, import, paper, screen, studio; "
                     "“artist” 1 lần (“Follow artists you love”); riêng phụ đề ảnh #5 có “paper” (“…before you put color on paper”). Mô tả dùng “Post photos of your finished pages” (đăng ảnh). "
                     "Đối chiếu: bản tin 02/09 “the coloring studio will follow as soon as it's ready” (T2); bình luận thương hiệu 30/09 trên IG “the coloring feature is only available on iOS at the moment” (T2, theo kênh ig)."),
        "tier": "T1 (trang, ảnh, chữ mô tả) · T2 (bản tin, bình luận IG)",
        "confidence": "cao cho nội dung trang Play tại 03/11; trung bình cho “bản Android chưa có tính năng tô trực tiếp” vì đó là chữ do nhà phát hành viết, chưa cài app và không biết ngày viết",
        "alternative_explanations": ("App có thể đã có tính năng mới (cập nhật từ xa) mà chữ trang chưa sửa; chữ trang cố ý ngắn gọn; chữ/ảnh có thể đã đổi trong cửa sổ (không có bản trước để so); "
                                     "“Buddy Coloring — work on the same page” có thể gồm cả tô trong app lẫn tô giấy rồi nộp ảnh (ảnh #3 hiển thị số bài “submitted”, chưa đủ để phân biệt)."),
        "data_needed": "Bản app Android đang chạy (tab/tính năng) — cần cài app, ngoài phạm vi nguồn công khai; “What’s new” của các bản kế tiếp; thông báo mới của Didi/Colora về studio trên Android.",
        "refs": ["play-02", "play-03", "play-v03"],
    },
    {
        "claim": ("10/10 trường của trang Play có thể so với mốc 17/10 đều không đổi (tên, nhà phát hành, nhóm lượt tải 1K+, điểm, số đánh giá, “Updated on”, quảng cáo, IAP, danh mục, độ tuổi US); "
                  "mô tả, ảnh, What’s new, bản địa hoá không có mốc 17/10 nên KHÔNG kết luận chúng có đổi hay không."),
        "evidence": ("So từng trường giữa dòng Colora của play_us_snapshot_20261017.csv (T1) và trang đọc 03/11: 10/10 trùng (tính lại). 6 trang (5 trang tiếng Anh + vi-VN) dùng chung một mô tả dài "
                     "(mã băm 7cd00d11b6c8); 8 ảnh + icon + feature graphic có mã băm trùng giữa lần tải của thu thập và của kiểm chứng (10/10), không có Last-Modified (chỉ ETag “v1”). "
                     "Bản lưu: Wayback Machine 13 truy vấn tiền tố (12 trả “[]”, 1 trả HTTP 503); Common Crawl 8 chỉ mục (7 trả 404 “No Captures found”, 1 trả 504); archive.ph “No results”."),
        "tier": "T1 (10 trường hiển thị) · T2 (mã băm, bản lưu)",
        "confidence": "cao cho “10/10 trường không đổi”; KHÔNG áp dụng cho chữ mô tả, ảnh, What’s new, bản địa hoá",
        "alternative_explanations": ("Chữ/ảnh có thể đã đổi trong cửa sổ mà không để lại dấu; nhóm lượt tải 1K+ rộng nên che mọi thay đổi nhỏ; tên/nhãn không đổi không nói gì về nội dung."),
        "data_needed": ("Bản chụp trang Play trước 13/10 (mô tả, ảnh, What’s new, tên) — chỉ chủ app hoặc kho lưu trữ có (hiện 0 bản); từ nay lưu bản chụp theo lịch "
                        "(mã ảnh trong play_image_urls.json, mã băm mô tả trong play_page_snapshot_20261103.csv đã ghi sẵn)."),
        "refs": ["play-02", "play-03", "play-04"],
    },
    {
        "claim": ("Quy mô công khai của Android rất nhỏ và gần như không có tiếng nói người dùng: chỉ 1 đánh giá có chữ (17/10 05:53:30Z, 4 sao, bản 1.0.2, 0 lượt hữu ích, chưa có trả lời), "
                  "Play không hiển thị điểm, nhóm lượt tải 1K+ ở cả 17/10 và 03/11; trường nhúng realInstalls = 2.601 (một điểm đọc, Google không công bố ý nghĩa)."),
        "evidence": ("Hai đường độc lập cho đúng 1 đánh giá duy nhất: google-play-scraper 29 lượt gọi (27 cặp ngôn ngữ/nước; 8 cặp tiếng Anh trả 1, 19 cặp khác trả 0) và đường gọi trực tiếp tới máy chủ "
                     "đánh giá của Play 111 lệnh (88 mã ngôn ngữ, 3 kiểu sắp xếp, lọc sao 1–5, lọc thiết bị 2–6; 17 lệnh trả 1, 94 lệnh trả 0; chỉ mức 4 sao và thiết bị điện thoại trả đánh giá). "
                     "Đối chứng cùng lúc: Colorfy (điểm 3,7629) và Recolor (3,5416) có khối điểm, IAP, video; Colora không có cả ba (12/12 trang). Histogram [0,0,0,0,0]; ld+json không có aggregateRating. "
                     "realInstalls = 2.601 ở 12/12 trang, bằng 2,6 lần mốc dưới của nhóm 1K+."),
        "tier": "T2", "confidence": "cao cho “chỉ 1 đánh giá có chữ qua mọi đường đã thử”; thấp cho suy ra số lượt cài và tốc độ tăng",
        "alternative_explanations": ("Đánh giá chỉ-sao không kèm chữ không lộ ra; đánh giá bị Google lọc/ẩn; Play ẩn điểm khi chưa đủ đánh giá (ngưỡng không công bố); realInstalls có thể là ước tính, không phải số cài thực."),
        "data_needed": "Lượt cài theo ngày/nước, điểm, phân bố sao, đánh giá chỉ-sao — Play Console của chủ app; ước lượng bên thứ ba (AppTweak/Sensor Tower: cấm trong đợt này).",
        "refs": ["play-01", "play-02"],
    },
    {
        "claim": ("Danh tính và mô hình kiếm tiền của bản Android: nhà phát hành hiển thị “Ume Labs” (chỉ 1 app trên Play), pháp nhân “AF10 SRL”, Viale Zara 133, 20159 Milano, Italy; "
                  "miễn phí kèm quảng cáo native, KHÔNG thuê bao/IAP — trong khi theo Điều khoản (cập nhật 24/09) mua trong app chỉ có ở iOS."),
        "evidence": ("Mở khối “App support” trên bản mobile: “About the developer: AF10 SRL / VIALE ZARA 133 / 20159 MILANO / Italy” (T1; tôi đã mở ảnh). Trang nhà phát triển “Ume Labs” ở 3 nước (us, it, vn) "
                     "chỉ liệt kê app.getcolora.android; trang theo tên “AF10”, “AF10 SRL”, “Didi Plums” trả 404. Mô tả: “Colora is free to use and includes clearly labeled native ads. The Android version does not offer "
                     "subscriptions or in-app purchases.” Điều khoản (Last updated: September 24, 2026) mục 18 nêu hợp đồng giữa người dùng và “AF10 S.r.l.”; Chính sách liệt kê “Google AdMob, Google User Messaging Platform, "
                     "and Meta Audience Network”; app-ads.txt khai google.com (pub-9680925885058728) và facebook.com (494529927589568), ads.txt chỉ Google (T2). Data safety tự khai: chia sẻ 4 loại với bên thứ ba, "
                     "mục đích đều gồm “Advertising or marketing”; thu thập 14 loại thuộc 8 nhóm, 6 loại gắn “Optional”."),
        "tier": "T1 (khối App support, mô tả) · T2 (Điều khoản, Chính sách, app-ads.txt, Data safety tự khai)",
        "confidence": "cao cho chữ hiển thị công khai; không biết ngày các dòng được thêm; quan hệ pháp nhân Didi Plums ↔ AF10/Ume Labs vẫn chưa xác nhận",
        "alternative_explanations": ("app-ads.txt khai hai mạng quảng cáo cho cả hệ app (không chứng minh bản Android dùng cả hai); Data safety do nhà phát hành tự khai, chưa kiểm bằng cài app; "
                                     "“at this time” trong Điều khoản không cho biết kế hoạch."),
        "data_needed": "Hồ sơ doanh nghiệp công khai của AF10 S.r.l. (đăng ký doanh nghiệp Ý, chưa thử) hoặc tuyên bố của Didi/Ume Labs về quan hệ; cài app Android để xem quảng cáo thật.",
        "refs": ["play-02", "play-v02", "play-v04"],
    },
    {
        "claim": ("Chuỗi ngày ra mắt Android trên Play: “Released on Aug 25, 2026” (21:10:27Z) → bản tin Didi 02/09 14:55:02Z (sau 7,7 ngày) → “Updated on” 02/09 15:52:16Z (57,2 phút sau bản tin); "
                  "từ đó đến 03/11 (61,7 ngày) không có mốc mới."),
        "evidence": ("Ngày “Released on” đọc trên hộp thoại About this app (T1; epoch 1787692227 = 2026-08-25T21:10:27Z, T2); bản tin đăng 2026-09-02T14:55:02.106Z (trang bản tin, T2); "
                     "“Updated on” epoch 1788364336 = 2026-09-02T15:52:16Z (T2). Báo cáo nền 17/10 (CL-03) đã ghi chênh lệch 25/08 với 02/09."),
        "tier": "T1 (ngày hiển thị) · T2 (giờ) · T4 (diễn giải)", "confidence": "cao cho thứ tự thời gian; thấp cho lý do (T4)",
        "alternative_explanations": ("Ra mắt mềm vài ngày rồi mới thông báo; “Released on” là ngày của bản thử nghiệm mở/đầu tiên; bản 1.0.2 là bản vá nhanh gửi ngay sau đợt thông báo; "
                                     "phát hành theo giai đoạn nên ngày hiển thị lệch so với thời điểm người dùng thấy bản."),
        "data_needed": "Lịch các track (nội bộ/kín/mở/production) và thời điểm mở production — Play Console của chủ app; phát biểu công khai của Didi/Ume Labs về ngày Android sẵn sàng.",
        "refs": ["play-04", "play-05", "play-v03"],
    },
]

# ----------------------------------------------------------------- so với mốc nền
vs_baseline = [
    {"status": "KHÔNG ĐỔI (im lặng thêm)", "what": "“Updated on” và số bản của app Android",
     "before": "“Sep 2, 2026” (đọc 17/10; tuổi 45 ngày theo lịch)",
     "now": "“Sep 2, 2026” = 2026-09-02T15:52:16Z, bản 1.0.2, “Bug fixes and improvements.” (4 lần đọc 03/11); tuổi 61,7 ngày",
     "tier": "T1", "note": "Không có bản mới trong 17/10→03/11. Một nguồn (chính Play)."},
    {"status": "KHÔNG ĐỔI", "what": "Tên, nhà phát hành, nhóm lượt tải, điểm, số đánh giá, quảng cáo, IAP, danh mục, độ tuổi (US)",
     "before": "“Colora: Coloring Community” · Ume Labs · 1K+ · điểm và số đánh giá trống · Contains ads = Y · IAP = N · SOCIAL · Teen (17/10)",
     "now": "Cả 10 trường trùng (03/11)", "tier": "T1", "note": "10/10 trường (tính lại). Nhóm 1K+ rộng nên che thay đổi nhỏ."},
    {"status": "KHÔNG RÕ MỚI HAY CŨ", "what": "Đánh giá công khai",
     "before": "17/10: ô điểm và số đánh giá trống; mốc nền không ghi số đánh giá có chữ",
     "now": "1 đánh giá có chữ ngày 17/10 05:53:30Z (4 sao, bản 1.0.2); điểm vẫn không hiển thị",
     "tier": "T2", "note": "Đánh giá đăng cùng ngày 17/10 nên không biết lúc đọc mốc nền đã có hay chưa."},
    {"status": "CHƯA SO ĐƯỢC", "what": "Mô tả, ảnh (icon, feature graphic, 8 ảnh), What’s new, bản địa hoá",
     "before": "mốc 17/10 chỉ lưu các trường hiển thị, không lưu chữ mô tả hay ảnh", "now": "đã lưu toàn văn en-US + 7 bản dịch, 10 ảnh và mã ảnh/mã băm",
     "tier": "T1/T2", "note": "Từ nay có mốc để so ở lần đọc sau; bản lưu bên thứ ba: 0."},
    {"status": "LẶP LẠI (khớp một phần)", "what": "Định vị “social app for color lovers” và kiểu ảnh trên Play",
     "before": ("Báo cáo nền 17/10 (CL-04): “Google Play vẫn là ‘Colora: Coloring Community’, bản xã hội có quảng cáo”; ảnh store (App Store và Google Play): "
                "“nền gradient hồng-tím, tiêu đề chữ đen đậm, khung điện thoại; không có người thật”"),
     "now": ("Giữ nguyên tên và định vị; 8 ảnh Play đều nền gradient + khung điện thoại + tiêu đề đậm: 5 ảnh nền sáng chữ đen (#1, #3, #4, #6, #8), "
             "3 ảnh nền tối chữ trắng (#2, #5, #7); không thấy mặt người"),
     "tier": "T1", "note": "Mốc nền không lưu ảnh Play nên chỉ so được với mô tả bằng chữ; phần “hồng-tím, chữ đen” chỉ đúng với 5/8 ảnh."},
    {"status": "LẶP LẠI (nâng tầng) + MỚI (chi tiết)", "what": "Mốc “Released on” 25/08 so với thông báo 02/09",
     "before": "Báo cáo nền (CL-03): trang Play ghi ngày phát hành 25/08/2026, khác ngày email 02/09 (T2)",
     "now": "T1 (hộp thoại About this app); thêm: “Updated on” 02/09 15:52:16Z đến sau bản tin 14:55:02Z 57,2 phút",
     "tier": "T1/T2", "note": "Lý do chênh lệch chưa biết (T4)."},
    {"status": "KHÔNG ĐỔI (nhóm)", "what": "Quy mô lượt tải", "before": "1K+ (17/10)",
     "now": "1K+ (03/11); trường nhúng realInstalls = 2.601 (một điểm đọc)", "tier": "T2", "note": "Không có số cũ để tính tăng."},
    {"status": "KHÔNG ĐỔI (cả hai nền tảng) · nhịp iOS DỪNG từ 09/10", "what": "Bản mới nhất của hai nền tảng",
     "before": "17/10: iOS bản 1.0.27 (09/10); Android “Sep 2, 2026” (số bản 1.0.2 suy từ đánh giá 17/10, vì mốc nền không ghi số bản)",
     "now": "03/11: iOS vẫn 1.0.27 (0 bản trong 24,7 ngày sau 09/10); Android vẫn 1.0.2 (0 bản trong 61,7 ngày sau 02/09)",
     "tier": "T2", "note": "iOS ra 12 bản trong 37,0 ngày giữa mốc Android 02/09 và 09/10 rồi dừng (tính lại từ CSV trang App Store US); số bản hai nền tảng đánh số độc lập."},
    {"status": "KHÔNG ĐỔI trong cửa sổ", "what": "Điều khoản và Chính sách riêng tư (hai liên kết trên trang Play)",
     "before": "không có mốc nền", "now": "“Last updated: September 24, 2026” (ngày tự khai; đọc 03/11 09:17Z)", "tier": "T2",
     "note": "Không cập nhật theo ngày tự khai trong 13–31/10; không có bản lưu để so nội dung."},
]

# ----------------------------------------------------------------- vắng mặt đã kiểm chứng (9/9 holds = true)
verified_absences = [
    {"claim": "Không thấy bản phát hành Android (production) mới nào trong 13–31/10/2026.",
     "proof": ("Cùng một giá trị “Updated on” 2026-09-02T15:52:16Z, bản 1.0.2 ở 12 trang cặp ngôn ngữ/nước (07:30Z, tải lại 09:10Z), 60 nước (09:03–09:04Z, 60/60 HTTP 200), hộp thoại About this app "
               "mở bằng trình duyệt thật (T1) và 4 lần đọc cách nhau 1 giờ 50 phút; mốc 17/10 cũng “Sep 2, 2026”; đánh giá 17/10 ghi bản 1.0.2. Có thể bỏ sót: bản thử nghiệm kín/mở, thay đổi chỉ ở trang, "
               "cập nhật từ xa không đổi số bản; KẾT LUẬN MỘT NGUỒN (chính Play) — không lấy được lịch sử phiên bản bên thứ ba hay bản lưu.")},
    {"claim": "Không trường nào của trang Play đổi so với 17/10 (tên, nhà phát hành, nhóm tải, điểm/số đánh giá, Updated on, quảng cáo, IAP, danh mục, độ tuổi).",
     "proof": ("So 10 trường giữa play_us_snapshot_20261017.csv và trang đọc 03/11: 10/10 trùng (tính lại bằng recompute_play.py). Có thể bỏ sót: mô tả, ảnh, What’s new không có dữ liệu mốc 17/10 nên "
               "KHÔNG thể nói các phần này không đổi.")},
    {"claim": "Không có bản lưu nào (Wayback Machine, Common Crawl, archive.today) của trang Play Colora để so với trước cửa sổ.",
     "proof": ("Wayback CDX 13 truy vấn tiền tố (đảo tham số hl/gl/id, datasafety, developer “Ume+Labs” và “Ume%20Labs”, market.android.com, slug /details/Colora_Coloring_Community?id=, /dev?id=mã số): "
               "12 trả “[]”, 1 trả HTTP 503; CDX miền getcolora.com chỉ 3 bản lưu (02/05 và 07/05/2026: 1 ảnh OG + 2 trang hồ sơ người dùng thường), không có trang Play; availability 429 hai lần; "
               "Memento ConnectionError; Common Crawl 8 chỉ mục mới nhất: 7 trả 404 “No Captures found”, CC-MAIN-2026-17 trả 504; archive.ph “No results” cho URL Play và tên gói. "
               "Có thể bỏ sót: bản lưu chưa lập chỉ mục; chỉ mục -17 lỗi.")},
    {"claim": "Không thấy đánh giá công khai nào khác ngoài 1 đánh giá ngày 2026-10-17T05:53:30Z; không thấy điểm trung bình hiển thị.",
     "proof": ("google-play-scraper 29 lượt gọi/27 cặp ngôn ngữ-nước (8 cặp trả 1, 19 cặp trả 0) + đường gọi trực tiếp 111 lệnh (88 mã ngôn ngữ; 9 mã tiếng Anh (en + 8 biến thể vùng) và hl=en kèm gl DE/VN/JP trả 1; 79 mã khác trả 0; "
               "lọc sao: chỉ 4 sao; lọc thiết bị: chỉ điện thoại) → đúng 1 reviewId; dữ liệu nhúng ds:10 ở 5/12 trang (đều tiếng Anh) chỉ có 1; khối điểm [51] vắng 12/12; ld+json không có aggregateRating; "
               "đối chứng Colorfy 3,7629 và Recolor 3,5416 có đủ; histogram [0,0,0,0,0]. Đánh giá mới nhất 17/10 05:53:30Z. Có thể bỏ sót: đánh giá chỉ-sao không kèm chữ, đánh giá bị Google lọc/ẩn, ngôn ngữ ngoài 88 mã.")},
    {"claim": "Không thấy video quảng bá (promo video) trên trang Play.",
     "proof": ("Khối video [100] vắng 12/12 trang; trình duyệt thật desktop + mobile: 0 thẻ video, không có chữ trailer (tôi đã xem hai bản chụp trang); đối chứng Colorfy và Recolor có khối [100]. "
               "Có thể bỏ sót: video chỉ hiện ở nước khác ngoài 12 trang đã kiểm khối [100] (60 nước chỉ kiểm tên, ngày, bản, nhóm tải).")},
    {"claim": "Không thấy phản hồi của nhà phát hành cho đánh giá nào.",
     "proof": "Đánh giá duy nhất có trường trả lời rỗng (CSV thu thập và đường gọi trực tiếp: reply = False). Có thể bỏ sót: n = 1 nên không nói được thói quen trả lời."},
    {"claim": "Không thấy app Android nào khác của Ume Labs; tìm “colora” hoặc “colora coloring community” chỉ ra một app Colora.",
     "proof": ("Trang nhà phát triển “Ume Labs” ở 3 nước (us, it, vn) chỉ liệt kê app.getcolora.android; trang theo tên “AF10”, “AF10 SRL”, “Didi Plums” trả 404; tìm kiếm en-US 8 truy vấn (20–30 kết quả mỗi truy vấn): "
               "app.getcolora.android hạng 1 ở 5/8; “Ume Labs”, “didi plums”, “AF10” không trả Colora trong 29–30 kết quả đầu. Có thể bỏ sót: app ẩn hoặc theo vùng; thứ hạng là ảnh chụp 03/11.")},
    {"claim": "Không thấy thông điệp “real artists / never AI / new page every day / screen like markers” (đã dùng trong quảng cáo Meta) trên trang Play; mô tả không nhắc tô trực tiếp, Premium hay thuê bao ngoài câu loại trừ.",
     "proof": ("Tôi tính lại trên en-US (tiêu đề 26 + mô tả ngắn 80 + mô tả dài 1.903 = 2.009 ký tự): 0 lần digital, brush, canvas, premium, real, AI, never, daily/every day, PDF, import, paper, screen, studio; "
               "“artist” 1 lần; “subscri” 1 lần và “purchase” 1 lần (cùng câu “does not offer subscriptions or in-app purchases”). Kiểm chứng quét thêm 9 bản (en-US, en-GB và 7 bản dịch de, fr, es-ES, es-MX, pt-BR, ja, vi): "
               "0 lần cho AI/KI/IA, real/echte/vrai/reales, never/nie/jamais/nunca, daily/täglich/quotidien/diario, digital/brush/canvas/PDF/paper/print. Tám nhãn ảnh đã xem bằng mắt: không có “real artists” hay “AI”; "
               "phụ đề ảnh #5 có “paper” (“…before you put color on paper”). Lưu ý: “Buddy Coloring” ghi “work on the same page” — không nói rõ tô trong app hay nộp ảnh, nên câu “không mô tả tô trực tiếp” chỉ áp cho công cụ tô màu trên màn hình. "
               "Có thể bỏ sót: bản dịch chỉ quét theo từ khoá, không đọc từng câu; chữ nằm sâu trong hình điện thoại.")},
    {"claim": "Không thấy IAP hoặc thuê bao trên bản Android.",
     "proof": ("Khối IAP [19] vắng và giá = 0 ở 12/12 trang (đối chứng Colorfy và Recolor có khối [19]); hộp thoại About this app (T1) không có dòng “In-app purchases”; mô tả tự khai “The Android version does not offer "
               "subscriptions or in-app purchases.” (có bản dịch ở de/es/fr/ja/pt-BR); Điều khoản (Last updated September 24, 2026): “the Android version of Colora does not offer in-app purchases at this time”. "
               "Giới hạn: đây là khai báo của nhà phát hành, chưa kiểm bằng cài app.")},
]

# ----------------------------------------------------------------- bản đồ năng lực
capability_map = [
    {"what": "Đọc trang Play hiện tại: 12 cặp ngôn ngữ/nước (thu thập 07:30Z; kiểm chứng tải lại 09:10Z) + 60 nước", "status": "chạy được",
     "note": "HTTP 200 ở mọi lần tải; 1 giá trị “Updated”, 1 số bản. T1 cho phần hiển thị, T2 cho trường nhúng."},
    {"what": "Mở trang bằng trình duyệt thật (desktop 1.366 px + mobile 412 px), chụp trang, mở “About this app”, “App support”, Data safety", "status": "chạy được",
     "note": ("Lần đầu lỗi: “Page.goto: Timeout 60000ms exceeded” (networkidle) → dùng domcontentloaded + chờ cố định; “Locator.click: Timeout 5000ms exceeded” (App support) và "
              "“ds dialog text fail: TimeoutError” → đổi cách bấm, đọc được khối pháp nhân trên bản mobile và 12/12 mục Data safety.")},
    {"what": "Tải và xem icon, feature graphic, 8 ảnh (đuôi =s0)", "status": "chạy được",
     "note": "10/10 mã băm trùng giữa hai lần tải; OCR bỏ sót tiêu đề ảnh #3 (đọc bằng mắt); tôi đã mở bảng 8 ảnh, #3, #8, feature graphic."},
    {"what": "Đánh giá công khai (2 đường độc lập)", "status": "một phần",
     "note": ("Thấy 1 đánh giá (google-play-scraper 29 lượt gọi; đường gọi trực tiếp 111 lệnh). Không có điểm, số đánh giá, đánh giá chỉ-sao: “score: null; ratings: null; histogram: [0, 0, 0, 0, 0]”.")},
    {"what": "Data safety, tìm kiếm Play, trang nhà phát triển, Điều khoản/Chính sách/app-ads.txt/ads.txt/assetlinks của getcolora.com", "status": "chạy được",
     "note": "Data safety là tự khai của nhà phát hành; thứ hạng tìm kiếm là ảnh chụp 03/11; app-ads.txt không có Last-Modified."},
    {"what": "Lịch sử phiên bản Android từ bên thứ ba (độc lập với “Updated on” của Play)", "status": "chặn-vì",
     "note": ("APKPure “HTTP 403 Just a moment...” (requests, Playwright và .net); AppBrain “HTTP 429” rồi Playwright “HTTP 403 Just a moment...”; APKFab “HTTP 403 Just a moment...”, Playwright mở được "
              "nhưng kết quả không có Colora; Chrome-Stats “HTTP 403 Just a moment...”; APKMirror “No results found matching your query”; Aptoide “Application 'package:app.getcolora.android' not found” và \"total\":0; "
              "Uptodown “404 Not Found”; AndroidRank HTTP 404; APKSum “Error 404”; gplay.app HTTP 200 nhưng 114 byte; SimilarWeb HTTP 202/403; AppGoblin “HTTP 404 The app (store id: 'app.getcolora.android') you're looking for could not be found.” "
              "(chỉ có trang iOS); MWM.ai Android HTTP 404 (chỉ có trang iOS); Samsung Galaxy Store HTTP 404; Softonic HTTP 412; apkcombo.com không phân giải được (“getaddrinfo failed [Errno 11001]”; nslookup “Non-existent domain”; DNS-over-HTTPS Google/Cloudflare “Status 3” theo kiểm chứng, không kiểm lại); apkcombo.net SSLError; apk.support và apkmonk “getaddrinfo failed”; "
              "WebSearch 5 truy vấn không ra trang lịch sử phiên bản (theo kiểm chứng, không kiểm lại).")},
    {"what": "Bản lưu trang Play trước cửa sổ (so mô tả, ảnh, What’s new)", "status": "chặn-vì",
     "note": ("Wayback CDX “[]” (12/13 truy vấn), 1 lần “Internet Archive: Temporarily Offline” (HTTP 503); availability “429 Too Many Requests”; Memento “ConnectionError”; Common Crawl “No Captures found for: play.google.com/store/apps/details?id=app.getcolora.android” (7/8 chỉ mục), "
              "CC-MAIN-2026-17 “504 Gateway Time-out”; archive.ph “No results”.")},
    {"what": "So từng điểm ảnh/ngày làm ảnh và ngày thêm bản địa hoá với trước cửa sổ", "status": "chặn-vì",
     "note": "Không có bản lưu; máy chủ ảnh trả ETag \"v1\" và không có Last-Modified; PNG không có siêu dữ liệu thời gian (EXIF/tEXt rỗng). Cận dưới ngày làm ảnh (T3/T4, theo kiểm chứng): sau 18/05/2026, không có cận trên."},
    {"what": "Số lượt tải chính xác, phân bố sao, số đánh giá chỉ-sao", "status": "một phần",
     "note": "Chỉ nhóm “1K+” và trường nhúng realInstalls = 2.601 (đọc lại 3 lần ổn định); Google không công bố ý nghĩa trường này."},
    {"what": "Trang thử nghiệm mở (open beta) play.google.com/apps/testing/app.getcolora.android", "status": "chưa-thử-vì",
     "note": ("Cần đăng nhập Google, luật đợt này cấm: “HTTP 302 -> https://accounts.google.com/v3/signin/identifier?continue=https://play.google.com/apps/testing/app.getcolora.android ... title 'Sign in - Google Accounts'”. "
              "Trang listing có 0 dấu hiệu beta/early access/pre-regist/testing/join the.")},
    {"what": "Dữ liệu Play Console của Colora (cài đặt, đánh giá chi tiết)", "status": "chưa-thử-vì",
     "note": "Máy chủ play-console trong .mcp.json dùng khoá dịch vụ của team nên chỉ đọc được app thuộc tài khoản của team; gọi app đối thủ là truy cập có xác thực, bị cấm; Grep “getcolora.android” trong Raw Data: 0 tệp."},
    {"what": "Ước lượng lượt tải/doanh thu và lịch sử hạng của app Android", "status": "chưa-thử-vì", "note": "Chỉ có ở AppTweak/Sensor Tower — cấm trong đợt này (CSV đã có trong Raw Data/Market Metrics vẫn được đọc; không có CSV Android của Colora)."},
    {"what": "Cài app Android để kiểm quảng cáo/IAP/tính năng thực tế", "status": "chưa-thử-vì", "note": "Ngoài phạm vi nguồn công khai, không đăng nhập."},
    {"what": "Bảng xếp hạng Play (top charts)", "status": "chưa-thử-vì", "note": "Không thuộc yêu cầu của kênh Play; số lịch sử chỉ có ở nguồn bị cấm."},
    {"what": "Lập bản lưu mới (Save Page Now), giải thử thách Cloudflare, nối thẳng IP cho trang bên thứ ba", "status": "chưa-thử-vì",
     "note": "Save Page Now: ghi lên dịch vụ ngoài và chỉ lưu từ nay; giải thử thách bot: luật cấm vượt xác thực; đổi DNS: tên miền không tồn tại (NXDOMAIN) chứ không phải mạng chặn."},
]

# ----------------------------------------------------------------- câu hỏi mở
open_questions = [
    {"question": "Colora có phát hành bản Android nào (kể cả bản thử nghiệm kín/mở hoặc thay đổi từ xa) trong 13–31/10 không?",
     "missing_field": "Lịch sử bản dựng/track Android theo ngày (số bản, ngày, track)",
     "source_to_get_it": "Play Console của chủ app (Ume Labs/AF10); hoặc trang bên thứ ba có lịch sử phiên bản Android (hiện chưa trang nào có Colora hoặc bị chặn bot); tạm thời: đọc “Updated on” theo lịch từ nay."},
    {"question": "Mô tả, ảnh, “What’s new”, tên, bản địa hoá của trang Play có đổi trong 13–31/10 không?",
     "missing_field": "Bản chụp trang Play (chữ và ảnh) trước 13/10",
     "source_to_get_it": "Bản lưu của kho lưu trữ web (hiện 0 bản) hoặc nhật ký thay đổi của chủ app; từ nay có mốc để so (mã băm mô tả 7cd00d11b6c8, 8 mã ảnh trong play_image_urls.json)."},
    {"question": "Studio tô màu (Digital Coloring) đã có trên bản Android chưa?",
     "missing_field": "Màn hình/tab của app Android đang chạy; “What’s new” của các bản sau 1.0.2 (hiện chỉ “Bug fixes and improvements.”)",
     "source_to_get_it": "Cài app Android (ngoài phạm vi nguồn công khai); thông báo mới của Didi/Colora (bản tin, Instagram); ghi chú bản sau trên trang Play."},
    {"question": "Lượt cài thật của app Android và tốc độ tăng là bao nhiêu?",
     "missing_field": "Lượt cài theo ngày/nước, điểm sao, phân bố sao, đánh giá chỉ-sao (trang Play chỉ hiện “1K+”; realInstalls = 2.601 là một điểm đọc, không có số cũ)",
     "source_to_get_it": "Play Console của chủ app; ước lượng của AppTweak/Sensor Tower (cấm trong đợt này); đọc lại trường nhúng theo lịch để dựng chuỗi từ nay."},
    {"question": "“Released on Aug 25, 2026” nghĩa là gì, và vì sao “Updated on” (02/09 15:52:16Z) đến sau bản tin “now on Android” (14:55:02Z) 57,2 phút?",
     "missing_field": "Lịch các track của Play (nội bộ/kín/mở/production) và thời điểm mở production",
     "source_to_get_it": "Play Console của chủ app, hoặc phát biểu công khai của Didi/Ume Labs; bản tin trước 02/09 mà Didi nhắc (“In my last email…”) để biết ngày hứa Android."},
    {"question": "Ảnh trên trang Play (hồ sơ Didi “786 FOLLOWERS”, bio “Fluffy Times Vol. 3 OUT NOW!”) được tải lên ngày nào?",
     "missing_field": "Ngày tải ảnh và thời điểm chụp màn hình trong app",
     "source_to_get_it": "Play Console của chủ app; cận dưới gián tiếp (T3/T4, theo kiểm chứng, không kiểm lại): sau bản tin “New Release: Fluffy Times Vol. 3” đăng 2026-05-18T16:40:34Z; không có cận trên."},
    {"question": "Có chương trình thử nghiệm mở (open beta) hay đăng ký trước cho app Android không?",
     "missing_field": "Trạng thái trang play.google.com/apps/testing/app.getcolora.android (chuyển sang đăng nhập Google)",
     "source_to_get_it": "Cần tài khoản Google đăng nhập (luật đợt này cấm); trang listing có 0 dấu hiệu beta; hoặc thông báo công khai của chủ app."},
    {"question": "Quan hệ pháp nhân giữa Didi Plums và AF10 S.r.l./Ume Labs (trang Play chỉ ghi “AF10 SRL” là pháp nhân hiển thị; ảnh #2 và #8 dùng hồ sơ Didi làm ví dụ)?",
     "missing_field": "Cổ đông/hợp đồng hoặc tuyên bố công khai về quan hệ",
     "source_to_get_it": "Đăng ký doanh nghiệp công khai của Ý cho AF10 S.r.l. (chưa thử vì ngoài phạm vi kênh Play); trang pháp lý/“about” của Didi Plums; tuyên bố của các bên."},
]

# ----------------------------------------------------------------- numbers_used
numbers_used = [
    "Cửa sổ = 19 ngày (13/10 00:00Z → 31/10 23:59:59Z, gồm hai đầu) (quy ước đợt kiểm tra; tính lại)",
    "“Updated on” = Sep 2, 2026 = 2026-09-02T15:52:16Z (epoch 1788364336), bản 1.0.2, Android 9+ (Play: hộp thoại About + trường nhúng; 12/12 trang, 60/60 nước; đọc 03/11 07:30–09:21Z)",
    "Tuổi bản Android mới nhất = 40,3 ngày trước đầu cửa sổ (41 ngày theo lịch); 59,3 ngày trước cuối cửa sổ; 61,7 ngày tại 03/11 07:30:44Z (recompute_play.py)",
    "“Released on” = Aug 25, 2026 = 2026-08-25T21:10:27Z (epoch 1787692227); cách đầu cửa sổ 48,1 ngày (49 ngày theo lịch); cách 03/11: 69,4 ngày (tính lại)",
    "Released → Updated = 7,8 ngày; Released → bản tin 02/09 14:55:02Z = 7,7 ngày; bản tin → Updated = 57,2 phút (tính lại; bản tin đọc trang bản tin 03/11 09:17Z)",
    "Đánh giá công khai có chữ = 1: 2026-10-17T05:53:30Z (epoch 1792216410), 4 sao, bản 1.0.2, 0 lượt hữu ích, không trả lời, 384 ký tự; tuổi 17,1 ngày lúc đọc; cách đầu cửa sổ 4,2 ngày (101,9 giờ), cách cuối 14,8 ngày → không cờ biên (Play, 03/11)",
    "google-play-scraper = 29 lượt gọi / 27 cặp ngôn ngữ-nước: 8 cặp trả 1 (en-US, en-GB, en-CA, en-AU, en-IN, en-IE, en-NZ, en-PH), 19 cặp trả 0; theo lượt gọi 10 trả 1 và 19 trả 0 (play_reviews_coverage_20261103.csv, 03/11 08:05Z; tính lại)",
    "Đường gọi trực tiếp tới máy chủ đánh giá = 111 lệnh / 88 mã ngôn ngữ: 17 lệnh trả 1, 94 lệnh trả 0, 1 đánh giá duy nhất; 9 mã tiếng Anh (en + 8 biến thể vùng) trả 1, 79 mã khác trả 0; lọc sao chỉ 4 sao trả 1; lọc thiết bị chỉ mã 2 (điện thoại) trả 1 (v2_reviews_rpc_sweep.csv, 03/11 08:56–08:59Z; tính lại)",
    "Trang Play đọc = 12 cặp ngôn ngữ/nước + 60 nước: 60/60 HTTP 200; 1 giá trị Updated; 1 số bản; 1 nhóm “1,000+”; 5/12 trang có đánh giá nhúng (đều tiếng Anh) (play_page_snapshot_20261103.csv, v7_country_availability.csv; tính lại)",
    "Nhóm lượt tải = 1K+ (1.000+) ở 17/10 và 03/11; realInstalls = 2.601 ở 12/12 trang = 2,6 × mốc dưới 1.000 (trường nhúng, T2; đọc lại 07:30Z/08:25Z/09:10Z/09:21Z ổn định)",
    "Điểm/số đánh giá hiển thị = 0 trang trên 12 (khối điểm [51] vắng; ld+json không có aggregateRating; histogram [0,0,0,0,0]); đối chứng Colorfy 3,7629 và Recolor 3,5416 (v8_controls_and_scans.json, 03/11 09:09Z)",
    "Video quảng bá = 0 (khối [100] vắng 12/12; 0 thẻ video desktop + mobile); IAP = 0 (khối [19] vắng 12/12; About dialog không có dòng In-app purchases)",
    "Chữ en-US: tiêu đề 26 + mô tả ngắn 80 + mô tả dài 1.903 = 2.009 ký tự (tính lại; collector ghi 2.040 và kiểm chứng ghi 2.011 vì cách đếm khác — không đổi kết luận)",
    "Quét từ khoá en-US (tiêu đề + ngắn + dài): digital/brush/canvas/premium/real/AI/never/daily/every day/PDF/import/paper/screen/studio = 0; artist = 1; subscri = 1; purchase = 1; marker = 4; Ohuhu = 3; native ads = 1; phụ đề ảnh #5 có “paper” = 1 (đã xem) (tính lại)",
    "Bản địa hoá: 12 trang có 6 mô tả dài khác nhau (6 mã băm): en ×5 + vi-VN dùng chung bản tiếng Anh (mã băm 7cd00d11b6c8), es-ES = es-MX, de, fr, ja, pt-BR mỗi nước một bản; độ dài mô tả (ký tự): de 2.224, en 1.903, es 2.110, fr 2.338, ja 1.029, pt-BR 2.076; mô tả ngắn vi-VN bằng tiếng Việt, tiêu đề vi-VN giữ tiếng Anh (tính lại)",
    "Ảnh: icon 512×512, feature graphic 1.024×500, 8 ảnh 1.440×2.560; 8 mã ảnh + 1 icon + 1 feature graphic dùng chung ở 12 trang; 10/10 mã băm trùng giữa hai lần tải; 0/10 có Last-Modified (ETag “v1”) (v4_images_compare.csv; tính lại)",
    "Data safety (tự khai, en-US, 03/11 08:09Z): chia sẻ 4 nhóm/4 loại, mục đích đều gồm “Advertising or marketing”; thu thập 8 nhóm/14 loại; 6 loại gắn “Optional”; 12/12 mục xổ xuống đã mở (play_data_safety_en_us_20261103.json, v3d_datasafety_*; tính lại)",
    "Tìm kiếm Play en-US: Colora hạng 1 ở 5/8 truy vấn; “Ume Labs”, “didi plums”, “AF10” không trả Colora trong 29–30 kết quả đầu; trang nhà phát triển “Ume Labs” 3/3 nước (us, it, vn) chỉ có 1 app; 4 trang theo tên/mã trả 404 (v7_*.json, 03/11 09:02Z; tính lại)",
    "Bản lưu: Wayback CDX 13 truy vấn tiền tố (12 “[]”, 1 HTTP 503); CDX miền getcolora.com 3 bản lưu (không có trang Play); availability 429 ×2; Common Crawl 8 chỉ mục (7 “404”, 1 “504”); archive.ph “No results” (v5_archive_probe.json, 03/11 09:00Z; tính lại)",
    "So 17/10 ↔ 03/11 = 10/10 trường trùng (play_us_snapshot_20261017.csv vs trang đọc 03/11; tính lại)",
    "iOS (đối chiếu, không thuộc kênh): 24 bản trong CSV; 12 bản từ 02/09 15:52:16Z đến 09/10 15:21:12Z (1.0.15→1.0.27) trong 37,0 ngày; khoảng cách trung bình 3,3 ngày, trung vị 2,1 ngày, dài nhất 11,3 ngày (1.0.24 ngày 21/09 → 1.0.25 ngày 02/10); 0 bản trong 13–31/10 và 0 bản đến 03/11; bản cuối cách đầu cửa sổ 3,4 ngày và cách 03/11 24,7 ngày; Android 0 bản sau 02/09 (ios_versionHistory_6755427681_us_2026-11-03.csv, nguồn trang App Store US; tính lại)",
    "Mốc nền 17/10, 12 app có ngày “Updated on” trong cùng danh sách: trung vị tuổi bản = 7,0 ngày; Colora = 45 ngày (11/12 app mới hơn; Recolor 302 ngày) (play_us_snapshot_20261017.csv; tính lại; n = 12, nhóm hỗn hợp tô tự do/tô theo số/sức khoẻ tinh thần)",
    "Điều khoản/Chính sách: Effective February 8, 2026; Last updated September 24, 2026 (tự khai; đọc 03/11 09:17Z; v9_play_linked_pages.json)",
    "Đối chiếu kênh khác (đọc từ digest, KHÔNG tính lại): quảng cáo Meta nút “Install now” → App Store 51/51 mã; huy hiệu Google Play ở thẻ cuối 20/26 file (digest_ads_meta.json); 4/5 bình luận hiển thị dưới reel 21/10 hỏi tên/nền tảng, trong đó “I wish this was available on the Android app!” (6 like) (digest_ig.json)",
    "Linktree Didi (tôi đọc JSON trang, 03/11): khối #2 loại APPLE_APP_STORE_MOBILE_APP có tuỳ chọn googlePlay visible = true, URL = trang Play của app (web/pages/linktree_didiplums__next_data.json)",
    "Số mục đầu vào: thu thập 5 mục (1 trong cửa sổ), 9 khẳng định vắng mặt, 7 mục bị chặn; kiểm chứng 3 confirmed + 2 corrected, 4 mục sót (0 trong cửa sổ), 9/9 vắng mặt holds = true, 7 mục chặn thử lại",
]

# ----------------------------------------------------------------- corrections_applied
corrections_applied = [
    ("play-02 (kiểm chứng: corrected): khối pháp nhân/địa chỉ “AF10 SRL, VIALE ZARA 133, 20159 MILANO, Italy” không có trong chữ/ảnh hiển thị của collector (khối “App support” đang đóng) nên lúc thu thập "
     "chỉ là T2 dù headline gắn T1; kiểm chứng mở khối trên bản mobile → T1, tôi đã mở ảnh v_app_support_mobile.png xác nhận. Bổ sung: 6/14 loại dữ liệu thu thập trong Data safety gắn “Optional” (JSON của collector không ghi cờ này)."),
    ("play-05 (kiểm chứng: corrected): ngày “Released on Aug 25, 2026” nâng T2 → T1 (đọc được trong hộp thoại About this app; tôi đã mở ảnh v_about_dialog_bottom.png); giờ 21:10:27Z giữ T2; "
     "bỏ cách diễn giải “lần đầu có mặt” → T4 (Google không giải thích trường “Released on”)."),
    "play-04 (kiểm chứng: confirmed): số bản 1.0.2 và “Requires Android 9 and up” nâng T2 → T1 (hộp thoại About this app); giờ 15:52:16Z giữ T2.",
    ("play-01 (kiểm chứng: confirmed): giữ T2 — trang Play dựng bằng trình duyệt thật không có mục “Ratings and reviews” (tôi đã xem hai bản chụp trang). Tôi gắn colora_related = yes "
     "(đánh giá nằm trên trang Play của app) trong khi collector gắn mentions_colora = indirect vì văn bản không nêu tên app."),
    ("play-03 (kiểm chứng: confirmed): bổ sung tiêu đề ảnh #3 “COLOR TOGETHER / Have more fun with your buddies.” mà OCR bỏ sót; tôi đã tự mở ảnh #3, #8 cỡ lớn, bảng 8 ảnh, feature graphic và đoạn cắt "
     "ảnh #4 (“CLOSED / 362 Entries / 0 Days Left”) và #2 (bio “Fluffy Times Vol. 3 OUT NOW!”)."),
    ("Headline thu thập “quét 27 cặp ngôn ngữ/nước đều ra đúng 1” bỏ: 8/27 cặp (toàn tiếng Anh) trả 1, 19/27 trả 0; số đánh giá duy nhất = 1. KHÔNG dùng “10 cặp / 17 cặp” trong bản kiểm chứng: "
     "tôi đếm lại play_reviews_coverage_20261103.csv → 8 cặp / 19 cặp (theo lượt gọi: 10/29 trả 1 và 19/29 trả 0, vì en-US có thêm MOST_RELEVANT và RATING). Kết luận “đúng 1 đánh giá” không đổi."),
    ("Common Crawl: collector ghi “-39 và -30: 504”; kiểm chứng đọc lại cả hai là 404 “No Captures found”; chỉ CC-MAIN-2026-17 còn 504 → dùng 7 chỉ mục 404 + 1 chỉ mục 504 (tôi đếm lại v5_archive_probe.json)."),
    ("Quét từ khoá: collector ghi 2.040 ký tự; tôi đếm 2.009 (26 + 80 + 1.903) và kiểm chứng ghi 2.011 (có ký tự xuống dòng) — kết quả quét không đổi. Bổ sung: “paper” có 1 lần trong phụ đề ảnh #5 "
     "(không có trong chữ mô tả), nên câu “0 lần paper” chỉ áp cho tiêu đề + mô tả."),
    ("Cờ has_in_app_purchases_text = true trong v3_playwright_summary.json là dương tính giả của biểu thức tìm chữ (khớp câu “does not offer subscriptions or in-app purchases” trong mô tả); "
     "hộp thoại About không có dòng “In-app purchases” (tôi đã xem ảnh) → giữ kết luận “không IAP”."),
    ("play-v01…play-v04 (mục sót của kiểm chứng, in_window = false): đưa vào mốc thời gian, nguồn “kiểm chứng”; play-v01 và play-v04 gộp thành một dòng trạng thái 03/11 và play-02/play-03 thành một dòng khác "
     "để giữ tối đa 3 mốc neo cho nguồn trang Play."),
    ("Khẳng định vắng mặt: cả 9/9 holds = true được giữ; “không có bản mới” vẫn ghi là kết luận MỘT nguồn (chính Play); “video” chỉ kiểm khối [100] ở 12 trang (60 nước chỉ kiểm tên/ngày/bản/nhóm tải)."),
    ("Hạ về T4: diễn giải của collector “Released on = lần đầu có mặt” và “Play ẩn điểm khi ít đánh giá” (ngưỡng ẩn không được Google công bố); realInstalls = 2.601 chỉ là tín hiệu thô T2."),
    ("Dữ liệu đầu vào: _inputs/collect_play.json khác play/result.json ở câu “đọc lại lúc 08:25Z vẫn y nguyên” trong khẳng định vắng mặt #1 (bản _inputs mới hơn, khớp control_check_json_keys_20261103.json: 08:25:38Z); "
     "_inputs/verify_play.json thiếu khoá verified_at_utc 09:21:13Z so với bản gốc. Không ảnh hưởng nội dung."),
]

digest = {
    "channel": "play",
    "meta": meta,
    "channel_verdict": channel_verdict,
    "timeline": timeline,
    "findings": findings,
    "vs_baseline": vs_baseline,
    "verified_absences": verified_absences,
    "capability_map": capability_map,
    "open_questions": open_questions,
    "numbers_used": numbers_used,
    "corrections_applied": corrections_applied,
}

# ----------------------------------------------------------------- kiểm cấu trúc
need = ["channel", "timeline", "findings", "vs_baseline", "verified_absences", "capability_map", "open_questions", "numbers_used", "corrections_applied"]
assert all(k in digest for k in need)
for t in timeline:
    for k in ("date_utc", "in_window", "actor", "event", "tier", "refs", "url", "verification", "colora_related", "same_event_key"):
        assert k in t, (k, t["same_event_key"])
    assert t["actor"] in ("colora", "founder", "partner", "third_party", "platform")
    assert t["verification"] in ("confirmed", "corrected", "missed-by-collector", "unverified")
    assert t["colora_related"] in ("yes", "no", "indirect")
assert sum(1 for t in timeline if t["in_window"]) == 1
assert len(findings) <= 8
for f in findings:
    for k in ("claim", "evidence", "tier", "confidence", "alternative_explanations", "data_needed", "refs"):
        assert k in f
for q in open_questions:
    assert q["missing_field"] and q["source_to_get_it"]
for c in capability_map:
    assert c["status"] in ("chạy được", "một phần", "chặn-vì", "chưa-thử-vì")
ids = {r for t in timeline for r in t["refs"]}
assert ids >= {"play-01", "play-02", "play-03", "play-04", "play-05", "play-v01", "play-v02", "play-v03", "play-v04"}, ids

path = os.path.join(SYN, "digest_play.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(digest, f, ensure_ascii=False, indent=1)
back = json.load(open(path, encoding="utf-8"))
print("OK", path, os.path.getsize(path), "bytes;",
      {k: (len(v) if isinstance(v, (list, dict)) else 1) for k, v in back.items()})
