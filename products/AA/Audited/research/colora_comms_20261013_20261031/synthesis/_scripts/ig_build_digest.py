# -*- coding: utf-8 -*-
"""Dựng digest_ig.json (kênh Instagram, Colora 13–31/10/2026) từ kết quả thu thập + kiểm chứng + số tính lại.

Chạy (sau ig_recompute.py):  PYTHONIOENCODING=utf-8 python -I -X utf8 ig_build_digest.py
Mọi con số viết tay trong digest được ASSERT với ig_recompute_output.json trước khi ghi file.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYN = HERE.parent
R = json.load(open(HERE / "ig_recompute_output.json", encoding="utf-8"))
VERIFY = json.load(open(SYN / "_inputs" / "verify_ig.json", encoding="utf-8"))
COLLECT = json.load(open(SYN / "_inputs" / "collect_ig.json", encoding="utf-8"))

# ------------------------------------------------------------------ kiểm tra số viết tay với số tính lại
F, IT, B = R["followers"], R["items"], R["baselines"]
assert R["listing"]["rows"] == 239 and R["listing"]["by_account"] == {"colora_app": 5, "didiplums": 234}
assert R["listing"]["media_product_type_all"] == {"REELS": 187, "FEED": 52} and R["listing"]["story_rows"] == 0
assert R["listing"]["in_window_by_account"] == {"didiplums": 3, "colora_app": 1}
assert R["listing"]["latest_per_account"] == {"colora_app": "2026-10-21T16:24:53Z", "didiplums": "2026-10-31T18:42:41Z"}
assert (IT["ig-02"]["like"], IT["ig-02"]["comments"], IT["ig-02"]["views"]) == (245, 8, 12763)
assert (IT["ig-01"]["like"], IT["ig-01"]["comments"], IT["ig-01"]["views"]) == (364, 10, 13650)
assert (IT["ig-03"]["like"], IT["ig-03"]["comments"], IT["ig-03"]["views"]) == (290, 5, 10833)
assert (IT["ig-04"]["like"], IT["ig-04"]["comments"], IT["ig-04"]["views"]) == (157, 2, 5699)
assert [IT[i]["age_days_at_graph_read"] for i in ("ig-01", "ig-02", "ig-03", "ig-04")] == [19.5, 12.7, 12.5, 2.6]
assert IT["ig-04"]["time_to_window_end"] == "5 giờ 17 phút 18 giây" and IT["ig-04"]["boundary_flag_le_12h"] is True
assert not any(IT[i]["boundary_flag_le_12h"] for i in ("ig-01", "ig-02", "ig-03"))
assert (B["didi_reels12_median_like"], B["didi_reels12_median_comments"], B["didi_reels12_median_views"]) == (512.5, 6.0, 17219.0)
assert (B["didi_any12_median_like"], B["didi_any12_median_comments"]) == (629.0, 37.0)
assert (B["didi_prewindow_reels12_median_like"], B["didi_prewindow_reels12_median_comments"], B["didi_prewindow_reels12_median_views"]) == (635.5, 6.0, 23263.0)
assert IT["ig-01"]["x_vs_didi_reels12"] == {"like": 0.71, "comments": 1.67, "views": 0.79}
assert IT["ig-03"]["x_vs_didi_reels12"] == {"like": 0.57, "comments": 0.83, "views": 0.63}
assert IT["ig-04"]["x_vs_didi_reels12"] == {"like": 0.31, "comments": 0.33, "views": 0.33}
assert [IT[i]["x_vs_didi_prewindow_reels12"]["views"] for i in ("ig-01", "ig-03", "ig-04")] == [0.59, 0.47, 0.24]
assert [IT[i]["like_per_view_pct"] for i in ("ig-02", "ig-01", "ig-03", "ig-04")] == [1.92, 2.67, 2.68, 2.75]
assert (B["colora_all5_median_like"], B["colora_all5_median_comments"], B["colora_all5_median_views"]) == (224, 8, 12763)
assert (B["colora_prior4_median_like"], B["colora_prior4_median_comments"], B["colora_prior4_median_views"]) == (197.0, 12.0, 12776.0)
assert IT["ig-02"]["x_vs_colora_prior4_median"] == {"like": 1.24, "comments": 0.67, "views": 1.0}
assert IT["ig-02"]["rank_by_views_among_5_colora_reels"] == ["ig-06", "ig-11", "ig-02", "ig-05", "ig-07"]
assert IT["ig-02"]["views_per_colora_followers_1007"] == 12.7
assert R["colora_collab_vs_non"]["collab_views_min_max"] == [12505, 23642] and R["colora_collab_vs_non"]["non_collab_views"] == [1624]
assert R["reread_0927Z"]["view_delta_min_max"] == [0, 5]
assert F["colora_delta_vs_614_0733Z_graph"] == {"abs": 393, "pct": 64.01, "per_day": 23.1}
assert F["colora_delta_vs_614_0927Z_graph"] == {"abs": 395, "pct": 64.33, "per_day": 23.2}
assert F["colora_delta_vs_592_1007"] == {"abs": 415, "pct": 70.1} and F["colora_delta_vs_592_1009"] == {"abs": 417, "pct": 70.44}
assert F["colora_delta_15_17_10"] == {"abs": 22, "per_day": 11.0}
assert F["didi_followers_range_03_11"] == [69117, 69120]
assert F["didi_delta_vs_69032_0733Z_graph"]["abs"] == 87 and F["didi_delta_vs_69032_0733Z_graph"]["pct"] == 0.126
assert F["didi_delta_vs_69032_0811Z_graph"]["abs"] == 85 and F["didi_delta_vs_69032_0722Z_raw_data"]["abs"] == 88
assert F["didi_delta_vs_69010_69119"] == {"abs": 109, "pct": 0.158}
assert F["ratio_colora_to_didi_pct"] == {"15_10": 0.86, "17_10": 0.89, "03_11_1007_69119": 1.46}
assert F["colora_follows"] == {"15_10": 21, "03_11": 22, "delta": 1}
O = R["colora_old_reels_like_17_10_vs_03_11"]
assert (O["like_total_17_10"], O["like_total_03_11"], O["like_total_delta"], O["like_total_pct"]) == (883, 957, 74, 8.38)
assert (O["comments_total_17_10"], O["comments_total_03_11"]) == (41, 47)
C = R["colora_cadence"]
assert [g[2] for g in C["gaps_days"]] == [0.65, 8.41, 4.72, 21.96] and C["days_from_last_post_to_graph_read"] == 12.66 and C["window_day_of_post"] == 8.68
assert C["span_first_four_days"] == 13.78
D = R["didi_cadence"]
assert D["own_posts_in_window"] == 3 and D["prev_12_windows_median"] == 2.0 and D["prev_12_windows_min_max"] == [0, 5]
assert D["own_posts_by_month_2026"] == {"2026-01": 5, "2026-02": 2, "2026-03": 3, "2026-04": 3, "2026-05": 5, "2026-07": 4, "2026-08": 7, "2026-09": 4, "2026-10": 4}
assert D["biggest_gap_2026"]["days"] == 39.9
S = R["didi_caption_scan"]
assert S["captions_scanned"] == 50 and S["hits_n"] == 4 and S["last_hit_before_window"] == "2026-09-08T17:53:23Z" and S["hits_after_last"] == []
assert all(flag is False for _, flag in S["in_window_captions"]) and len(S["in_window_captions"]) == 3
P = R["partners_caption_scan"]
assert (P["ohuhuart"]["in_window"], P["the_bright_agency"]["in_window"], R["partners_in_window_total"], R["partners_mentions_in_window_total"]) == (21, 22, 43, 0)
assert R["threads_crosspost"]["thr_31oct"]["seconds_after_ig"] == 5 and R["threads_crosspost"]["thr_21oct"]["seconds_after_ig"] == 10
assert R["post_facts"]["location_USA"] == 11 and R["post_facts"]["n_posts"] == 11 and R["post_facts"]["is_paid_partnership_non_null"] == 0
M = R["media"]
assert M["in_window_frames_total"] == 182 and round(M["in_window_median_duration"], 1) == 41.2
assert [round(M["per_item"][i]["duration_sec"], 1) for i in ("ig-01", "ig-02", "ig-03", "ig-04")] == [75.3, 25.3, 41.4, 41.0]
CM = R["comments"]
assert (CM["ig-02_shown"], CM["ig-01_shown"], CM["ig-01_ask_price_or_where"], CM["ig-02_about_name_or_platform"]) == (5, 10, 3, 4)
assert R["cross_source_check"]["ytdlp_items_checked_vs_graph"] == 14 and R["cross_source_check"]["mismatches"] == []
SC = R["search_check"]
assert (SC["bing_queries"], SC["bing_result_rows"], SC["ddg_runs"], SC["instagram_dot_com_links_total"], SC["instagram_links_about_colora"]) == (19, 157, 10, 5, 0)
assert R["linktree"]["og_updated_time_utc"] == "2026-09-26T13:27:03Z" and R["linktree"]["account_updatedAt_equals_og"] is True
assert VERIFY["summary"].startswith("Đã soát 20 mục + 7 dòng profile_deltas: 0 bị bác bỏ")
assert sum(1 for v in VERIFY["verdicts"] if v["verdict"] == "corrected") == 7 and not any(v["verdict"] == "refuted" for v in VERIFY["verdicts"])
assert all(a["holds"] is True for a in VERIFY["absences_checked"]) and len(VERIFY["absences_checked"]) == 8
assert len(VERIFY["missed_items"]) == 6

URL = {
    "ig-01": "https://www.instagram.com/reel/DefUMnNCkR3/",
    "ig-02": "https://www.instagram.com/reel/Dew0NRcK7Ug/",
    "ig-03": "https://www.instagram.com/reel/DexSQiLOIVH/",
    "ig-04": "https://www.instagram.com/reel/DfK0wrtuCTv/",
    "ig-05": "https://www.instagram.com/reel/Dd4R6nMKhhi/",
    "ig-07": "https://www.instagram.com/reel/DdWdiLCqkQJ/",
    "ig-12": "https://www.instagram.com/reel/DdCQht0OA--/",
}

# ------------------------------------------------------------------ mốc thời gian
timeline = [
    {
        "date_utc": "2026-10-14T21:13:30Z", "in_window": True, "actor": "founder",
        "event": "Didi Plums đăng reel 75 giây mở hộp “Christmas Art Advent Kit – 24 Days of Creative Joy” của Ohuhu (chỉ thấy bàn tay; “Gifted by @ohuhuart”, mã DIDIPLUMS10; nhạc “Twinkling Lights (Reimagined)” – Auni); không nhắc và không hiển thị Colora (364 like, 10 bình luận, 13.650 lượt xem ở 03/11, tuổi bài 19,5 ngày).",
        "tier": "T1", "refs": ["ig-01"], "url": URL["ig-01"], "verification": "corrected", "colora_related": "indirect",
        "same_event_key": "founder-2026-10-14-2113-reel", "boundary_flag": False,
        "date_basis": "ngày đăng (Graph, UTC; khớp yt-dlp và trang nhúng)",
        "note": "Gắn “indirect” vì Ohuhu là đối tác của tính năng “Ohuhu Palette Generator” trong app Colora (mốc nền) — bài không nhắc Colora. Sửa sau kiểm chứng: chỉ 3/10 bình luận hỏi giá/nơi mua/khu vực bán, 7/10 là khen/biểu tượng/“I need it”. Không thấy nhãn “Paid partnership” (bản ẩn danh); có công bố bằng chữ “Gifted by @ohuhuart”.",
    },
    {
        "date_utc": "2026-10-19", "in_window": True, "actor": "third_party",
        "event": "Hai bình luận cùng ngày 19/10 dưới hai reel cũ của @colora_app nhắc một “pastel colouring app”: dưới reel 29/09 “The dreamy shades in this pastel colouring app are lovely for adult colouring.” và dưới reel 16/09 “I’ve seen Pastel Coloring app mentioned for digital coloring. Has anyone tried it ?”.",
        "tier": "T2", "refs": ["ig-05", "ig-07"], "url": URL["ig-05"], "verification": "unverified", "colora_related": "indirect",
        "same_event_key": "third_party-2026-10-19-comments-pastel", "boundary_flag": False,
        "date_basis": "ngày bình luận (yt-dlp, chỉ có ngày, không có giờ)",
        "note": "Người chốt tìm thấy khi đọc lại file kiểm chứng comments_text_only_anchors_20261103.json; chưa agent nào gắn cờ; chỉ một lần đọc. Chưa rõ “pastel colouring app” là Colora hay app khác, chưa rõ hai bình luận có liên quan nhau; không lưu tên người bình luận.",
    },
    {
        "date_utc": "2026-10-21T16:24:53Z", "in_window": True, "actor": "colora",
        "event": "@colora_app (đồng tác giả @didiplums) đăng reel 25 giây, hook “POV: you finally found a coloring app that doesn’t stress you out.”: tô trang “Pumpkin Spice Latte” trong app trên iPad, không lời thoại, không CTA/link/badge cửa hàng (245 like, 8 bình luận, 12.763 lượt xem ở 03/11, tuổi bài 12,7 ngày).",
        "tier": "T1", "refs": ["ig-02"], "url": URL["ig-02"], "verification": "corrected", "colora_related": "yes",
        "same_event_key": "colora-2026-10-21-1624-reel", "boundary_flag": False,
        "date_basis": "ngày đăng (Graph, UTC; khớp yt-dlp và tiêu đề trang nhúng “colora_app and didiplums”)",
        "note": "Sửa sau kiểm chứng và tự mở xem: giây 0–1 là màn hình chính của iPad có biểu tượng Colora và nhãn “Colora” (không phải màn hình khởi động; không có wordmark “colora” như reel 16/09); lưới thư viện giây 2–3 có tiêu đề “Premium pages” và mọi trang ghi tác giả “Didi Plums”. view_count có thể là số gộp hai tài khoản — chưa kiểm được công khai.",
    },
    {
        "date_utc": "2026-10-21", "in_window": True, "actor": "third_party",
        "event": "5/8 bình luận hiển thị dưới reel Colora 21/10 (đăng 21–27/10): “I wish this was available on the Android app! 😢” (6 like), “Is it for iOS or Android?” (22/10), “Qual app” (25/10), “What is the name?” (27/10), “Amazing application ❤️”; không thấy phản hồi của chủ bài trong số hiển thị.",
        "tier": "T2", "refs": ["ig-02"], "url": URL["ig-02"], "verification": "confirmed", "colora_related": "yes",
        "same_event_key": "third_party-2026-10-21-comments-ig02", "boundary_flag": False,
        "date_basis": "ngày của bình luận đầu tiên; các bình luận kéo đến 27/10",
        "note": "3/8 bình luận không hiển thị (ẩn hoặc là trả lời). Bình luận của một tài khoản thương hiệu ngày 30/09 dưới reel 29/09 đã nói tính năng tô “only available on iOS at the moment” (igv-03).",
    },
    {
        "date_utc": "2026-10-21T20:39:44Z", "in_window": True, "actor": "founder",
        "event": "Didi Plums đăng reel 41 giây tô marker trang “pool party” (ma, kẹo, bí ngô) trong sách Spooky Nights, hook “POV: You’re not ready for spooky season to end”, kết bằng bìa sách; CTA “available on Amazon”; không nhắc và không hiển thị Colora (290 like, 5 bình luận, 10.833 lượt xem ở 03/11, tuổi bài 12,5 ngày).",
        "tier": "T1", "refs": ["ig-03"], "url": URL["ig-03"], "verification": "confirmed", "colora_related": "indirect",
        "same_event_key": "founder-2026-10-21-2039-reel", "boundary_flag": False,
        "date_basis": "ngày đăng (Graph, UTC)",
        "note": "Sách “Spooky Nights” trùng tên một gói chủ đề 5,99 USD trong app Colora (mốc nền 17/10, chưa kiểm lại); bài không nối hai thứ. “Thank you.” của whisper là nhiễu không tái lập.",
    },
    {
        "date_utc": "2026-10-21T20:39:54Z", "in_window": True, "actor": "founder",
        "event": "Didi Plums đăng chéo lên Threads (@didiplums) cùng chú thích reel “pool party”, 10 giây sau bản Instagram; không nhắc Colora.",
        "tier": "T2", "refs": ["igv-04", "ig-03"], "url": "https://www.threads.com/@didiplums/post/DexSX1wER2-", "verification": "missed-by-collector",
        "colora_related": "indirect", "same_event_key": "founder-2026-10-21-2039-reel", "boundary_flag": False,
        "date_basis": "thẻ thời gian của trang Threads (đọc 03/11 09:41Z)",
        "note": "Ngoài kênh ig (Threads); chưa xem video Threads, chỉ chữ trang; là bản đăng chéo của reel đã xem ở ig-03.",
    },
    {
        "date_utc": "2026-10-22", "in_window": True, "actor": "third_party",
        "event": "Một bình luận dưới reel 21/10 của Didi xin thêm bộ marker Ohuhu “Maui” 160 cái vào công cụ: “Hi! Wondering if someone could add the Maui ohuhu markers (160 pack) to the Ohuhu Palette Generator?”; không thấy phản hồi trong số hiển thị.",
        "tier": "T2", "refs": ["ig-03"], "url": URL["ig-03"], "verification": "confirmed", "colora_related": "indirect",
        "same_event_key": "third_party-2026-10-22-comment-palette-generator", "boundary_flag": False,
        "date_basis": "ngày bình luận (yt-dlp, chỉ có ngày)",
        "note": "“Ohuhu Palette Generator” có trên Linktree của Didi (colors.didiplums.com) và theo mốc nền cũng là tính năng trong app Colora.",
    },
    {
        "date_utc": "2026-10-31T18:42:41Z", "in_window": True, "actor": "founder",
        "event": "Didi Plums đăng reel 41 giây tô marker trang phòng ngủ Halloween (nhân vật đọc sách “HORROR”, chó ngủ, đèn dầu, lọ ếch) trong sách Spooky Nights, hook “One last spooky night…”, bút có chữ Ohuhu, kết bằng bìa sách; CTA “available on Amazon”; không nhắc và không hiển thị Colora (157 like, 2 bình luận, 5.699 lượt xem ở 03/11, tuổi bài 2,6 ngày).",
        "tier": "T1", "refs": ["ig-04"], "url": URL["ig-04"], "verification": "confirmed", "colora_related": "indirect",
        "same_event_key": "founder-2026-10-31-1842-reel", "boundary_flag": True,
        "date_basis": "ngày đăng (Graph, UTC)",
        "note": "Cách hết cửa sổ 5 giờ 17 phút 18 giây (boundary_flag). Tuổi bài chỉ 2,6 ngày nên like/lượt xem chưa ổn định và bị lệch thấp khi so với bài lâu năm.",
    },
    {
        "date_utc": "2026-10-31T18:42:46Z", "in_window": True, "actor": "founder",
        "event": "Didi Plums đăng chéo lên Threads (@didiplums) cùng chú thích “One last spooky night…”, 5 giây sau bản Instagram; không nhắc Colora.",
        "tier": "T2", "refs": ["igv-05", "ig-04"], "url": "https://www.threads.com/@didiplums/post/DfK06yjDmw1", "verification": "missed-by-collector",
        "colora_related": "indirect", "same_event_key": "founder-2026-10-31-1842-reel", "boundary_flag": True,
        "date_basis": "thẻ thời gian của trang Threads (đọc 03/11 09:41Z)",
        "note": "Ngoài kênh ig (Threads); cách hết cửa sổ 5 giờ 17 phút 13 giây. Reel 14/10 (Ohuhu) không có bản Threads.",
    },
    # --- mốc neo (≤ 3) ---
    {
        "date_utc": "2026-09-29T17:20:33Z", "in_window": False, "actor": "colora",
        "event": "[Mốc neo] @colora_app (đồng tác giả @didiplums) đăng reel 43,5 giây, hook “POV: it’s 10pm and this is your therapy now” — bài cuối của tài khoản trước cửa sổ (cách cửa sổ 13,3 ngày; cách reel 21/10 là 22,0 ngày).",
        "tier": "T1", "refs": ["ig-05"], "url": URL["ig-05"], "verification": "corrected", "colora_related": "yes",
        "same_event_key": "colora-2026-09-29-1720-reel", "boundary_flag": False,
        "date_basis": "ngày đăng (Graph, UTC)",
        "note": "Sửa sau kiểm chứng: hook thuộc series organic CL-08, KHÔNG phải thông điệp quảng cáo Meta. 170 like, 18 bình luận, 12.505 lượt xem ở 03/11.",
    },
    {
        "date_utc": "2026-09-26T13:27:03Z", "in_window": False, "actor": "founder",
        "event": "[Mốc neo] Linktree của Didi (linktr.ee/didiplums) cập nhật lần cuối theo og:updated_time; link thử thách Ohuhu ở vị trí #1, link “Colora: Cozy Coloring + Community App” (App Store + tùy chọn Google Play) ở vị trí #2; trang giống hệt ở hai lần đọc 03/11 07:46Z và 09:28Z.",
        "tier": "T2", "refs": ["ig-18", "pd-07"], "url": "https://linktr.ee/didiplums", "verification": "confirmed", "colora_related": "yes",
        "same_event_key": "founder-2026-09-26-1327-linktree_update", "boundary_flag": False,
        "date_basis": "og:updated_time = account.updatedAt = 1790429223000 ms; thứ tự link đọc từ ảnh chụp + dữ liệu trang",
        "note": "Chưa chắc updatedAt phản ánh mọi loại chỉnh sửa (đổi thứ tự/xóa link); không có bản lưu trước 03/11 (Wayback availability rỗng, CDX HTTP 403).",
    },
    {
        "date_utc": "2026-09-08T17:53:23Z", "in_window": False, "actor": "founder",
        "event": "[Mốc neo] Reel 08/09 của @didiplums có “Colora” trong chú thích (“✨ The app for coloring lovers! 🎨 Still haven’t tried Colora?…”) — lần gần nhất một bài riêng của Didi nhắc Colora trước cửa sổ (cách cửa sổ 34,3 ngày).",
        "tier": "T2", "refs": ["ig-12"], "url": URL["ig-12"], "verification": "confirmed", "colora_related": "yes",
        "same_event_key": "founder-2026-09-08-1753-reel", "boundary_flag": False,
        "date_basis": "ngày đăng (Graph, UTC)",
        "note": "Chỉ chú thích + số liệu (chưa xem video). 584 like, 37 bình luận, 18.444 lượt xem ở 03/11. Chú thích có “Iink in bio and in my stories” nên Story có thể từng chứa nội dung Colora (không kiểm được).",
    },
    # --- mục sót do kiểm chứng (ngoài cửa sổ; không tính vào hạn mức mốc neo) ---
    {
        "date_utc": "2026-11-03T07:48:47Z", "in_window": False, "actor": "colora",
        "event": "[Mục sót — kiểm chứng] Thẻ og:description (bản lưu tạm của Instagram, không phải số trực tiếp) của hồ sơ @colora_app ghi “994 Followers, 22 Following, 5 Posts” trong khi trang hiển thị 1.008–1.009 follower; vì đã có 5 bài nên bản lưu tạm được lập sau 21/10 nhưng không rõ ngày.",
        "tier": "T2", "refs": ["igv-01"], "url": "https://www.instagram.com/colora_app/", "verification": "missed-by-collector", "colora_related": "yes",
        "same_event_key": "colora-2026-11-03-0748-profile_snapshot_cache994", "boundary_flag": False,
        "date_basis": "ngày quan sát đầu tiên; ngày lập bản lưu tạm không rõ (sau 2026-10-21)",
        "note": "Dùng làm mốc không rõ ngày cho chuỗi follower (592 @15/10, 614 @17/10, 994 @sau 21/10, 1.009 @03/11); không dùng làm số hiện tại; không suy ra nguyên nhân.",
    },
    {
        "date_utc": "2026-11-03", "in_window": False, "actor": "third_party",
        "event": "[Mục sót — kiểm chứng] Đoạn trích kết quả tìm kiếm (DuckDuckGo, lưu qua kênh earned) từng ghi hồ sơ @colora_app “424 Followers, 20 Following, 4 Posts”: bản từ lúc tài khoản mới có 4 bài (29/09 → trước 21/10) và 20 đang theo dõi (< 21 ở 15/10) nên nhiều khả năng trước 15/10.",
        "tier": "T3", "refs": ["igv-02"], "url": "https://www.instagram.com/colora_app/", "verification": "missed-by-collector", "colora_related": "yes",
        "same_event_key": "third_party-2026-11-03-search_snippet_424", "boundary_flag": False,
        "date_basis": "ngày quan sát đầu tiên (kênh earned, 03/11); ngày máy tìm lập chỉ mục không rõ",
        "note": "Bản chụp bên thứ ba không rõ ngày; người kiểm chứng không tái lập được (DuckDuckGo trả thử thách bot HTTP 202, Bing không lập chỉ mục hồ sơ này).",
    },
    {
        "date_utc": "2026-09-30T06:56:54Z", "in_window": False, "actor": "colora",
        "event": "[Mục sót — kiểm chứng] Bình luận cấp 1 của một tài khoản thương hiệu (@colora_app hoặc @didiplums; không lưu tên) dưới reel 29/09: “Forgot to mention in the video: the coloring feature is only available on iOS at the moment. Stay tuned for some Android news ❤️” (4 like).",
        "tier": "T2", "refs": ["igv-03"], "url": URL["ig-05"], "verification": "missed-by-collector", "colora_related": "yes",
        "same_event_key": "colora-2026-09-30-0656-comment", "boundary_flag": False,
        "date_basis": "ngày đăng bình luận (yt-dlp)",
        "note": "Nằm ngoài cửa sổ nhưng giải thích các bình luận xin bản Android / hỏi iOS-Android dưới reel 21/10. Chủ bình luận không xác định được là tài khoản nào trong hai tài khoản.",
    },
    {
        "date_utc": "2026-11-03T09:30:03Z", "in_window": False, "actor": "founder",
        "event": "[Mục sót — kiểm chứng; ngoài kênh ig] Hồ sơ @didiplums trên Threads: 2.963 follower, 85 bài, bio “Fluffy Tales OUT NOW on Amazon” (cũ hơn bio Instagram “Spooky Nights OUT NOW”), link linktr.ee/didiplums; không nhắc Colora. @colora_app trên Threads chuyển về trang đăng nhập giống hệt handle giả nên không xác định có tồn tại hay không.",
        "tier": "T2", "refs": ["igv-06"], "url": "https://www.threads.com/@didiplums", "verification": "missed-by-collector", "colora_related": "no",
        "same_event_key": "founder-2026-11-03-0930-threads_profile", "boundary_flag": False,
        "date_basis": "ngày quan sát đầu tiên",
        "note": "Ghi để kênh khác đối chiếu; không thuộc phạm vi kênh ig.",
    },
]
ORDER = [  # trong cửa sổ theo thời gian; sau đó mốc neo và mục sót theo thời gian
    "founder-2026-10-14-2113-reel", "third_party-2026-10-19-comments-pastel", "colora-2026-10-21-1624-reel",
    "third_party-2026-10-21-comments-ig02", "founder-2026-10-21-2039-reel", "third_party-2026-10-22-comment-palette-generator",
    "founder-2026-10-31-1842-reel",
    "founder-2026-09-08-1753-reel", "founder-2026-09-26-1327-linktree_update", "colora-2026-09-29-1720-reel",
    "colora-2026-09-30-0656-comment", "colora-2026-11-03-0748-profile_snapshot_cache994", "third_party-2026-11-03-search_snippet_424",
    "founder-2026-11-03-0930-threads_profile",
]
_o = {k: i for i, k in enumerate(ORDER)}
timeline.sort(key=lambda e: (_o[e["same_event_key"]], e["date_utc"]))
assert sum(1 for e in timeline if e["in_window"]) == 9 and len(timeline) == 16
assert [e["in_window"] for e in timeline] == [True] * 9 + [False] * 7
assert sum(1 for e in timeline if not e["in_window"] and "[Mốc neo]" in e["event"]) == 3

# ------------------------------------------------------------------ phát hiện (≤ 8)
findings = [
    {
        "claim": "Trong 13–31/10/2026 (UTC) hệ Instagram của Colora chỉ có 4 bài feed/reel: 1 reel của @colora_app (21/10 16:24:53Z, đồng tác giả @didiplums) và 3 reel riêng của @didiplums (14/10 21:13:30Z, 21/10 20:39:44Z, 31/10 18:42:41Z); chỉ 1/4 bài nhắc và hiển thị Colora.",
        "evidence": "Danh sách Graph đủ 239 bài = 5 (@colora_app) + 234 (@didiplums), 187 reel + 52 feed, 0 Story; bài mới nhất @colora_app 21/10 16:24:53Z, @didiplums 31/10 18:42:41Z. Lưới ẩn danh đếm lại: 5 ô (@colora_app) và 12 ô đầu (@didiplums; 4 bài trong cửa sổ). yt-dlp đọc 14 reel: ngày/like/bình luận khớp Graph 14/14. Chú thích 3/3 bài Didi không có “Colora”; đã mở xem 182 khung hình 1 giây của 4 reel (25 + 75 + 41 + 41) và bảng khung đầu/cuối.",
        "tier": "T1/T2", "confidence": "cao", "confidence_note": "áp dụng cho feed/reel/carousel; không áp dụng cho Story/Highlight/Live (không truy cập được)",
        "alternative_explanations": "Có thể có nội dung Colora trong Story/Highlight/Live (chú thích 08/09 của Didi ghi “link in bio and in my stories”); bài đã xóa trước 03/11; bài cộng tác thứ 5 của @didiplums (media_count 239 = 234 + 5) chưa xác định.",
        "data_needed": "Story và Highlight ngày 13–31/10 của hai tài khoản (cần đăng nhập — không có đường công khai); danh sách đầy đủ bài đồng tác giả của @didiplums.",
        "refs": ["ig-01", "ig-02", "ig-03", "ig-04", "ig-16", "ig-17", "ig-20"],
    },
    {
        "claim": "Reel Colora 21/10 (25 giây) dùng lại khuôn “chữ hook + tô trang trên iPad, không lời” của reel 24/09 và 29/09 (hook mới gọi tên “a coloring app”), không có CTA/link/badge cửa hàng; ở 03/11 đạt 12.763 lượt xem, 245 like, 8 bình luận (tuổi 12,7 ngày): hạng 3/5 theo lượt xem trong 5 reel của tài khoản và ×1,00 trung vị lượt xem 12.776 của 4 reel trước (like ×1,24; bình luận ×0,67).",
        "evidence": "T1: đã mở xem 25 khung 1 giây + khung 0,3 s/25,2 s + ảnh phóng to biểu tượng; chữ hook giây 0–2; màn hình chính iPad với biểu tượng và nhãn “Colora” (giây 0–1); lưới thư viện “Premium pages” toàn trang của “Didi Plums” (giây 2–3); trang “Pumpkin Spice Latte” tô lá phong, que quế, nền xanh lá; bánh xe màu giây 19; cuối video không có chữ nào. So sánh khuôn: đã mở xem bảng khung 24/09 và 29/09 (hook chỉ ở đầu video, không lời). T2: Graph 08:11Z (view_count 12.763 → 12.768 lúc 09:27Z); trung vị 4 reel trước tính lại (like 197 · bình luận 12 · lượt xem 12.776; dải lượt xem 1.624–23.642).",
        "tier": "T1 (nội dung) / T2 (số)", "confidence": "trung bình", "confidence_note": "cao về nội dung (T1); thấp-trung bình về so sánh số (n=4, dải rất rộng, tuổi bài khác nhau, view_count có thể là số gộp)",
        "alternative_explanations": "“Ngang trung vị” chỉ là vị trí giữa một dải rộng, không nói bài đạt hay không đạt; so với trung vị 5 reel thì ×1,00 là so sánh vòng tròn (chính bài này là trung vị). view_count của bài đồng tác giả có thể là số gộp hai tài khoản. 12.763 lượt xem = 12,7 lần số follower của @colora_app (1.007) nên lượt xem không thể chủ yếu đến từ follower riêng của tài khoản (T4: đồng tác giả, đề xuất reel hoặc quảng cáo — chưa phân biệt được). Like/lượt xem 1,92% thấp hơn 2,67–2,75% của ba reel Didi (số gộp, không suy luận).",
        "data_needed": "view_count và like tách theo tài khoản và theo thời gian (Insights của chủ tài khoản); lượt xem ở cùng tuổi bài (cần chuỗi theo ngày); nguồn phân phối của reel (reach theo follower/không follower).",
        "refs": ["ig-02", "ig-05", "ig-06", "ig-07", "ig-11"],
    },
    {
        "claim": "4/5 bình luận hiển thị dưới reel Colora 21/10 xoay quanh tên app hoặc nền tảng (“What is the name?”, “Qual app”, “Is it for iOS or Android?” và lời mong bản Android 6 like); bình luận thương hiệu 30/09 dưới reel 29/09 đã nói tính năng tô “only available on iOS at the moment”.",
        "evidence": "yt-dlp (thu thập và kiểm chứng, nguyên văn khớp) cho 5/8 bình luận hiển thị của reel 21/10, 3 bình luận còn lại không hiển thị; caption reel 16/09 “Digital coloring is only iOS for now”; reel 21/10 chỉ có tên app ở nhãn biểu tượng trên màn hình chính (giây 0–1) và ở chú thích/hashtag (T1/T2).",
        "tier": "T2", "confidence": "trung bình", "confidence_note": "5/8 bình luận hiển thị; người bình luận tự chọn; không thấy phản hồi của chủ bài",
        "alternative_explanations": "Người xem đọc chú thích có “COLORA” vẫn hỏi lại; câu hỏi đến từ người ngoài tệp follower; bản Android đang chờ nên câu hỏi nền tảng lặp lại không phụ thuộc nội dung video (T4).",
        "data_needed": "Đủ 8 bình luận và các trả lời của chủ bài (cần đăng nhập); bình luận đã bị ẩn; số nhấp link ở bio (Insights của chủ tài khoản).",
        "refs": ["ig-02", "ig-05", "igv-03"],
    },
    {
        "claim": "Follower @colora_app tăng từ 614 (17/10) lên 1.007–1.009 (03/11): +393…+395 (+64,0…+64,3%), bình quân ≈ +23/ngày trong 17 ngày; @didiplums cùng kỳ chỉ +85…+88 (+0,12…+0,13%, ≈ +5/ngày). Mức tăng này là số tại ngày đọc 03/11 so với mốc 17/10, không biết tăng vào ngày nào.",
        "evidence": "Số học tính lại từ 6 lần đọc 03/11 (1.007 lúc 07:22Z Raw Data và 07:33Z Graph; 1.008 lúc 07:48Z trang; 1.009 lúc 08:11Z Graph, 09:12Z trang, 09:27Z Graph) so với 592 (15/10) và 614 (17/10) trong báo cáo nền; tốc độ trước đó +22 trong 2 ngày (≈ +11/ngày); so với 592 là +415…+417 (+70,1…+70,4%). @didiplums dao động ±3 trong ngày đọc (69.117–69.120). Like của 4 reel cũ @colora_app tăng 883 → 957 (+74; +8,4%) từ 17/10 đến 03/11.",
        "tier": "T2", "confidence": "cao", "confidence_note": "cao về số học và về độ lớn (6 lần đọc cách nhau ≤ 2 người theo dõi); không áp dụng cho ngày tăng và nguyên nhân (xem phát hiện kế tiếp)",
        "alternative_explanations": "Chênh lệch giữa các lần đọc ±2 follower; số 614 và 592 lấy từ báo cáo nền (Graph 17/10 và 15/10) chưa đọc lại ở đợt này; số tại ngày đọc không phải số trong cửa sổ.",
        "data_needed": "Chuỗi follower theo ngày 17/10→03/11 để biết ngày tăng (chủ tài khoản hoặc bên thứ ba — chưa lấy được).",
        "refs": ["ig-16", "ig-17", "pd-01", "pd-04"],
    },
    {
        "claim": "Ngày tăng và nguyên nhân của mức +393…+395 follower @colora_app CHƯA xác định: có 5 giả thuyết cạnh tranh và chưa giả thuyết nào bị loại; không mốc trung gian nào cho thấy một bước nhảy có ngày.",
        "evidence": "Hai mốc không rõ ngày: 424 (đoạn trích máy tìm, T3, 4 bài + 20 đang theo dõi → nhiều khả năng trước 15/10) và 994 (bản lưu tạm og:description, T2, 5 bài + 22 đang theo dõi → sau 21/10); tài khoản đạt 592 sau khoảng 30 ngày kể từ reel đầu 15/09 (nếu bắt đầu từ 0 — chưa biết), rồi +22 trong 2 ngày 15–17/10, rồi ≈ +23/ngày trung bình 17/10→03/11. Wayback instagram.com/colora_app 01/08–03/11: 0 bản ghi; các tracker bên thứ ba bị Cloudflare chặn. Linktree của Didi chỉ có link Colora App Store/Google Play, không có link @colora_app; bio getcolora.com không có mạng xã hội; trong giai đoạn 17/10→03/11 Didi có 2 reel riêng (21/10, 31/10), không bài nào nhắc Colora.",
        "tier": "T4", "confidence": "thấp", "confidence_note": "đây là suy luận (T4) trên dữ liệu thiếu chuỗi theo ngày; không giả thuyết nào có bằng chứng trực tiếp",
        "alternative_explanations": "(a) Tiếp cận chéo từ reel cộng tác 21/10 (và 3 reel cộng tác trước) tới người theo dõi 69K của Didi — nếu đúng, mức tăng phải dồn sau 21/10 16:24Z. (b) Quảng cáo Meta (≥18/09, ≥19 library ID) dẫn sang hồ sơ. (c) Link từ app, bản tin, Linktree hoặc TikTok của Didi. (d) Tăng ảo/bot — không đo được công khai. (e) Tăng tự nhiên từ nhiều nguồn nhỏ. Like của reel cũ tăng +8,4% phù hợp với việc có thêm người xem hồ sơ nhưng không phân biệt được các giả thuyết (bài cũ vẫn tích lũy like theo thời gian).",
        "data_needed": "Chuỗi follower theo ngày 17/10→03/11; Insights “follow theo nguồn” và reach tách follower/không follower (chủ tài khoản); Ad Library: nền tảng Instagram + ngày chạy từng thẻ + thẻ có dùng bài IG làm creative không (kênh ads_meta); ảnh màn hình trong app có nút theo dõi IG không (kênh ios/web).",
        "refs": ["ig-16", "ig-17", "pd-01", "pd-02", "igv-01", "igv-02"],
    },
    {
        "claim": "3 reel riêng của @didiplums trong cửa sổ không nhắc và không hiển thị Colora: 14/10 mở hộp Ohuhu Advent Calendar (“Gifted by @ohuhuart”, mã DIDIPLUMS10), 21/10 và 31/10 tô trang sách Spooky Nights với CTA “available on Amazon”; lần gần nhất Didi nhắc Colora trong chú thích vẫn là 08/09/2026 (4/50 chú thích gần nhất: 26/03, 12/04, 31/08, 08/09).",
        "evidence": "T1: đã mở xem bảng 1 giây 75/41/41 khung + khung đầu/cuối (bìa Spooky Nights ở đầu/cuối reel 31/10, khung cuối reel 21/10; hộp Advent Calendar ở khung cuối reel 14/10); lời thoại whisper chạy 2 chế độ: không có lời thật. T2: chú thích 0/3 có “Colora” (quét regex trên 50 chú thích 05/11/2025→31/10/2026); like/bình luận/lượt xem so với 12 reel gần nhất (n=12; 28/05→31/10) lần lượt ×0,71/×1,67/×0,79, ×0,57/×0,83/×0,63, ×0,31/×0,33/×0,33; so với 12 reel ngay trước cửa sổ (21/04→28/09), lượt xem ×0,59/×0,47/×0,24. Số bài riêng trong cửa sổ = 3, cao hơn trung vị 2 (dải 0–5) của 12 cửa sổ 19 ngày liền trước.",
        "tier": "T1/T2", "confidence": "cao", "confidence_note": "cao về nội dung feed/reel; so sánh số với bài lâu năm chỉ trung bình-thấp (bài mới tuổi 2,6–19,5 ngày so với bài ≥ 35,7 ngày); Story/Highlight chưa kiểm",
        "alternative_explanations": "Story/Highlight có thể chứa nội dung Colora; tuổi bài khiến bài trong cửa sổ thấp hơn trung vị của bài lâu năm (không có chuỗi theo ngày để so cùng tuổi); “không nhắc” không có nghĩa không dẫn khách tới app (Linktree vẫn có Colora). Tên sách Spooky Nights trùng gói chủ đề trong app (mốc nền) nhưng hai bài không nối (T4: đó là hai sản phẩm cùng tên hay cùng nội dung chưa kiểm).",
        "data_needed": "Story/Highlight 13–31/10 (không công khai); mô tả/ảnh xem trước của 7 gói chủ đề trong app so với nội dung sách (kênh ios + trang Amazon).",
        "refs": ["ig-01", "ig-03", "ig-04", "ig-12", "igv-04", "igv-05"],
    },
    {
        "claim": "Nhịp của @colora_app: 4 reel trong 13,8 ngày (15/09 → 29/09), rồi 1 reel sau 22,0 ngày im (21/10, sau 8,7 ngày kể từ đầu cửa sổ), và 0 bài trong 12,7 ngày tính tới 03/11. 4/5 reel là bài cộng tác với @didiplums (12.505–23.642 lượt xem) còn reel không cộng tác duy nhất (16/09) có 1.624 lượt xem.",
        "evidence": "T2: khoảng cách giữa 5 bài tính từ Graph 0,65 · 8,41 · 4,72 · 21,96 ngày; JSON nhúng trang bài: coauthor_producers = didiplums ở 15/09, 24/09, 29/09, 21/10, rỗng ở 16/09; lượt xem 12.505 · 12.763 · 13.047 · 23.642 (cộng tác) và 1.624 (không cộng tác).",
        "tier": "T2", "confidence": "trung bình", "confidence_note": "trung bình-cao về nhịp (liệt kê đủ 5/5 bài); thấp về so sánh cộng tác vs không (n=4 vs 1; tương quan, chưa phải nhân quả; số có thể là số gộp)",
        "alternative_explanations": "Reel 16/09 là bài giới thiệu 75 giây có badge cửa hàng, đăng ngày thứ 2 của tài khoản, nên khác loại và khác quy mô tệp; view_count của bài cộng tác có thể là số gộp hai tài khoản nên chênh lượt xem có thể do cách tính chứ không do cộng tác.",
        "data_needed": "view_count theo tài khoản; số follower theo ngày 15–17/09; Insights reach của từng reel.",
        "refs": ["ig-02", "ig-05", "ig-06", "ig-07", "ig-11"],
    },
    {
        "claim": "Linktree của Didi ở 03/11 vẫn đặt Colora (App Store + tùy chọn Google Play) ở vị trí #2, sau link thử thách #OhuhuColorAndBlend (kỳ nhận bài 26/09–10/10 theo chú thích, đã qua ≈ 23 ngày); trang cập nhật lần cuối 26/09/2026 13:27:03Z theo og:updated_time, giống hệt ở hai lần đọc (07:46Z và 09:28Z).",
        "evidence": "T1: ảnh chụp và dữ liệu trang đã mở xem (thứ tự link; ID link tăng dần: Ohuhu 600524613 > Spooky Nights 597486127 > Colora 552461316 — suy luận thứ tự tạo là T4); T2: og:updated_time = account.updatedAt = 1790429223000 ms = 2026-09-26T13:27:03Z, trước cửa sổ 16,4 ngày.",
        "tier": "T1/T2", "confidence": "trung bình", "confidence_note": "thứ tự link là T1 (ảnh chụp); ngày cập nhật là T2 (meta trang); không có bản lưu trước 03/11",
        "alternative_explanations": "updatedAt có thể không phản ánh mọi chỉnh sửa (đổi thứ tự/xóa link); không có bản lưu Linktree trước 03/11 (Wayback availability rỗng, CDX HTTP 403) nên không loại trừ được chỉnh rồi hoàn lại trong cửa sổ; link thử thách còn ở #1 có thể chỉ do trang ít được dọn (T4).",
        "data_needed": "Bản lưu Linktree trước 03/11 (không có bản công khai); ngày thêm link Colora (ID 552461316) nếu có nhật ký công khai.",
        "refs": ["ig-18", "pd-07"],
    },
]
assert len(findings) == 8
assert all(f["confidence"] in ("cao", "trung bình", "thấp") for f in findings)

# ------------------------------------------------------------------ so với mốc 15–17/10
vs_baseline = [
    {"status": "MỚI", "what": "Follower @colora_app", "before": "592 (15/10) · 614 (17/10) — Graph business_discovery (báo cáo nền; social_presence_by_app.csv)",
     "now": "1.007 (07:22Z/07:33Z) → 1.009 (08:11Z–09:27Z) ngày 03/11; +393…+395 (+64,0…+64,3%) so với 17/10", "tier": "T2",
     "note": "Ngày tăng và nguyên nhân chưa xác định; mốc không rõ ngày: 424 (T3) và 994 (T2)."},
    {"status": "MỚI (1 bài) rồi lại im", "what": "Bài của @colora_app", "before": "4 reel 15–29/09; không bài mới trong 16 ngày đến 15/10; bài mới nhất 29/09",
     "now": "5 reel: thêm reel 21/10 16:24:53Z (sau 22,0 ngày); không bài nào từ 21/10 đến 03/11 08:11Z (12,7 ngày)", "tier": "T2", "note": "Kênh app vẫn rất thưa (1 bài trong 19 ngày của cửa sổ)."},
    {"status": "LẶP LẠI", "what": "Khuôn “chữ hook + tô trên iPad, không lời” (thẻ CL-08 trong báo cáo nền)",
     "before": "Báo cáo nền 17/10 ghi “đã kết thúc” sau 2 reel (24/09, 29/09; 33–44 giây; chữ đỏ rượu/hồng; nến + kệ marker)",
     "now": "Reel thứ 3 cùng khuôn ngày 21/10: 25 giây, chữ trắng–cam, kệ marker; trang mùa thu; hook gọi tên “a coloring app”", "tier": "T1",
     "note": "Khuôn xuất hiện lại sau 22 ngày; chưa đủ để gọi là series đều."},
    {"status": "MỚI (văn bản)", "what": "Hook của reel Colora",
     "before": "“I replaced doomscrolling with this” (24/09) · “POV: it’s 10pm and this is your therapy now” (29/09) — series organic CL-08, KHÔNG nằm trong 5 hook quảng cáo Meta A–E (CL-02)",
     "now": "“POV: you finally found a coloring app that doesn’t stress you out.” (21/10)", "tier": "T1",
     "note": "Đính chính nhãn của thu thập (xem corrections_applied): đây là đối chiếu giữa các bài organic, không phải trùng hook quảng cáo."},
    {"status": "MỚI (đổi bộ)", "what": "Hashtag của reel Colora",
     "before": "#colora #coloringapp #digitalcoloring #adultcoloringbook #alcoholmarkers (24/09) · … #asmrcoloring (29/09)",
     "now": "#colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring (21/10)", "tier": "T2",
     "note": "Giữ #colora, #digitalcoloring; bỏ #coloringapp, #adultcoloringbook và hashtag marker; thêm #cozycoloring, #colorwithme, #fallcoloring."},
    {"status": "LẶP LẠI", "what": "CTA/đường dẫn trong reel",
     "before": "24/09 và 29/09: không CTA trong chú thích, link ở bio; chỉ reel 16/09 có badge “Download on the App Store” + “getcolora.com”",
     "now": "21/10: không CTA/link/badge trong video; chú thích chỉ có câu hỏi “Would you swap a few minutes of scrolling for this?”", "tier": "T1", "note": "Đường dẫn duy nhất vẫn là link ở bio @colora_app (getcolora.com)."},
    {"status": "LẶP LẠI (+1)", "what": "Cộng tác @didiplums × @colora_app",
     "before": "Chưa ghi ở mốc nền (quét báo cáo 15/10, 17/10 và CSV GTM: 0 khớp); kiểm lại 03/11: 3/4 reel trước 21/10 (15/09, 24/09, 29/09) có đồng tác giả @didiplums",
     "now": "4/5 reel (thêm 21/10)", "tier": "T2", "note": "Bài hiện trên cả hai lưới; số liệu có thể là số gộp."},
    {"status": "KHÔNG ĐỔI", "what": "Bài riêng của Didi nhắc Colora trong chú thích",
     "before": "Gần nhất 08/09; 4 bài (26/03, 12/04, 31/08, 08/09) — báo cáo nền 15/10 ghi 4/232 bài",
     "now": "0/3 bài riêng trong cửa sổ; trong 50 chú thích gần nhất vẫn đúng 4 bài, lần gần nhất 08/09", "tier": "T2", "note": "Mẫu số khác nhau (232 bài vs 50 chú thích có sẵn); số bài nhắc không đổi."},
    {"status": "MỚI / DỪNG", "what": "Hoạt động Ohuhu của Didi",
     "before": "Thử thách #OhuhuColorAndBlend 26/09–10/10 (reel 26/09, đồng tác giả @ohuhuart; 1.254 like, 36.933 lượt xem ở 03/11)",
     "now": "Kỳ nhận bài đã hết; 14/10 reel mở hộp Advent Calendar (quà tặng + mã DIDIPLUMS10); link thử thách vẫn #1 trên Linktree", "tier": "T1/T2", "note": "Loại hoạt động đối tác khác (quà tặng + mã giảm giá cho website Ohuhu)."},
    {"status": "KHÔNG ĐỔI (theo meta)", "what": "Linktree của Didi", "before": "Không có bản chụp trước 03/11 để so",
     "now": "Colora ở #2; og:updated_time 26/09/2026 13:27:03Z; hai lần đọc 03/11 giống hệt", "tier": "T1/T2", "note": "Không có mốc 17/10 nên “không đổi” chỉ dựa trên og:updated_time."},
    {"status": "KHÔNG ĐỔI", "what": "Bio/website @colora_app và @didiplums; đang theo dõi @colora_app",
     "before": "Bio @colora_app “🎨 Cozy coloring app / 👥 Coloring community / 🌈 One new page every day ⬇️”, getcolora.com; đang theo dõi 21 (15/10)",
     "now": "Bio không đổi; đang theo dõi 22 (+1); bio @didiplums không đổi (“Spooky Nights OUT NOW!”, không nhắc Colora)", "tier": "T2", "note": "Sửa sau kiểm chứng: mốc 21 đang theo dõi có trong báo cáo nền."},
    {"status": "LẶP LẠI (tăng chậm)", "what": "Follower @didiplums", "before": "69.010 (15/10) · 69.032 (17/10)",
     "now": "69.117–69.120 (03/11); +85…+88 (+0,12…+0,13%) so với 17/10", "tier": "T2", "note": "≈ +5/ngày; dao động ±3 trong ngày đọc."},
    {"status": "MỚI (số tích lũy)", "what": "Like/bình luận của 4 reel cũ @colora_app",
     "before": "883 like · 41 bình luận (17/10; báo cáo nền)", "now": "957 like · 47 bình luận (03/11): +74 like (+8,4%), +6 bình luận", "tier": "T2",
     "note": "Không tách được phần tăng tự nhiên do tuổi bài với phần do tiếp cận mới."},
    {"status": "MỚI", "what": "media_count", "before": "@didiplums 236 (17/10) · @colora_app 4 (17/10)",
     "now": "@didiplums 239 (+3 = 2 bài riêng + 1 bài cộng tác 21/10) · @colora_app 5", "tier": "T2",
     "note": "Phép tính 239 = 234 + 5 không chứng minh được bài cộng tác thứ 5 (xem corrections_applied)."},
]

# ------------------------------------------------------------------ vắng mặt đã kiểm chứng (chỉ holds=true)
verified_absences = [
    {"claim": "@colora_app không đăng bài feed/reel nào khác ngoài reel 21/10 16:24:53Z trong 13–31/10/2026 (và không có bài nào đến 03/11 08:11Z).",
     "proof": "Liệt kê bằng 3 cách: Graph business_discovery (media_count 5; 5 bài, mới nhất 21/10 16:24:53Z, bài kế trước 29/09 17:20:33Z; đọc 07:33Z, 08:11Z, 09:27Z); lưới web ẩn danh đếm lại 09:12Z đúng 5 ô, cả 5 là /colora_app/reel/; yt-dlp đọc đủ 5 reel (timestamp đúng). Tôi tính lại từ danh sách 239 bài: 1/4 bài trong cửa sổ thuộc @colora_app. Có thể bỏ sót: Story/Highlight/Live (không truy cập được; hồ sơ không có highlight), bài đã xóa trước 03/11, bài của chủ khác mà @colora_app là đồng tác giả (nếu có thì media_count đã lớn hơn 5; thực tế 5 = 5)."},
    {"claim": "Không bài riêng nào của @didiplums trong 13–31/10 nhắc Colora (chú thích, hashtag, chữ trên màn hình, lời thoại, giao diện app).",
     "proof": "3/3 bài riêng (14/10, 21/10, 31/10): chú thích 0/3 có “Colora” (regex trên Graph, đọc lại bằng yt-dlp và trang nhúng); đã mở xem toàn bộ khung 1 giây (75/41/41) + khung đầu/cuối: không có màn hình app, logo hay URL Colora; whisper chạy lại 2 chế độ: không có lời thật (“Thank you.” là nhiễu, no_speech_prob 0,85); bài Threads đăng chéo 21/10 và 31/10 cùng chú thích, không nhắc Colora. Có thể bỏ sót: Story/Highlight, chữ chớp dưới 1 giây giữa hai khung, lời thoại bị nhạc che; OCR chỉ đọc được 1 khung có chữ mỗi reel nên “không thấy” dựa vào việc mở xem khung hình."},
    {"claim": "Lần gần nhất một bài riêng của @didiplums nhắc Colora trong chú thích trước cửa sổ là 08/09/2026; không có bài nào sau đó đến 31/10.",
     "proof": "Quét regex “colora” (loại “ColorAndBlend”) trên 50 chú thích gần nhất (05/11/2025 → 31/10/2026): đúng 4 bài (26/03, 12/04, 31/08, 08/09); chú thích 3 bài trong cửa sổ đọc lại: 0 khớp. Giới hạn: 184 bài cũ hơn trong danh sách Graph chỉ có trường nhẹ (không có chú thích); chú thích không phản ánh nội dung video."},
    {"claim": "Không thấy nhãn “Paid partnership”/“Sponsored” hay cờ đối tác trả phí trên 4 bài trong cửa sổ.",
     "proof": "JSON nhúng trang bài (11 bài đã đọc) không có khóa is_paid_partnership/sponsor_tags có giá trị (0/11); trang nhúng của 4 bài (09:26Z) không chứa “partnership/sponsor/branded/paid”. Giới hạn: bản ẩn danh có thể không trả cờ này; bài 14/10 công bố bằng chữ “Gifted by @ohuhuart” + mã DIDIPLUMS10 (không phải nhãn của nền tảng)."},
    {"claim": "Không tìm thấy tài khoản Instagram chính thức khác của Colora/Ume Labs/AF10 ngoài @colora_app.",
     "proof": "Dò bằng web ẩn danh có đối chứng giả (zq_colora_x7k4w9 ở lần thu thập; qx_colora_v3m8t2 đọc nhiều lần ở lần kiểm chứng, đều “Profile isn’t available”) và đối chứng dương (colora_app): getcolora, coloraapp, getcolora.app không tồn tại; colora_community (66 follower/26 bài), colora.coloring (6 follower/0 bài), umelabs (0 follower; website không phân giải) tồn tại nhưng không có bằng chứng liên hệ; dò thêm 19 handle: 17 không tồn tại, colora_official (may mặc Nhật) và usecolora (phụ kiện trẻ em Brazil) không liên quan. Graph không phân biệt được (7/7 handle, kể cả handle giả, trả “110/2207013: Invalid user id”). Website getcolora.com và Linktree không có link mạng xã hội của app. Giới hạn: không dò hết không gian tên; tài khoản riêng tư."},
    {"claim": "Linktree của Didi không có chỉnh sửa trong cửa sổ (theo meta của trang).",
     "proof": "og:updated_time = account.updatedAt = 2026-09-26T13:27:03Z, trước cửa sổ 16,4 ngày; thứ tự 13 link giống hệt ở hai lần đọc 07:46Z và 09:28:32Z. Giới hạn: chưa biết updatedAt có phản ánh mọi loại chỉnh sửa; không có bản lưu trước 03/11 (Wayback availability rỗng; CDX HTTP 403)."},
    {"claim": "Bài Instagram của hai đối tác @ohuhuart và @the_bright_agency trong cửa sổ không nhắc Colora, Didi Plums hay Palette Generator (theo chú thích).",
     "proof": "Graph business_discovery 2 lệnh: @ohuhuart 50 bài (07/09→31/10; 21 bài trong cửa sổ), @the_bright_agency 50 bài (03/09→02/11; 22 bài trong cửa sổ); quét chú thích bằng mã: 0/43 khớp trong cửa sổ; chỉ 1 bài ngoài cửa sổ (26/09, thử thách 5 nghệ sĩ của @ohuhuart) nêu “didiplums”. Giới hạn: chỉ chú thích, chưa xem hình; mỗi tài khoản chỉ 50 bài gần nhất."},
    {"claim": "Không tìm thấy (qua máy tìm công khai) bài Instagram của bên thứ ba về Colora.",
     "proof": "Bing RSS 19 truy vấn (157 hàng kết quả): 5 liên kết instagram.com, cả 5 là trang chung của Instagram (đăng nhập/giới thiệu), 0 về Colora/Didi; WebSearch 4 lệnh (theo kiểm chứng; kết quả không lưu file) cũng 0; DuckDuckGo 10 lệnh trả HTTP 202 (thử thách bot) nên dừng. Giới hạn nặng: máy tìm lập chỉ mục Instagram rất kém; tab “được gắn thẻ” cần đăng nhập; IG hashtag search bị cấm theo luật hạn mức — đây KHÔNG phải bằng chứng rằng không có bài của người khác."},
]

# ------------------------------------------------------------------ bản đồ năng lực
capability_map = [
    {"what": "Graph business_discovery: hồ sơ, danh sách bài (239), like, bình luận, view_count, chú thích", "status": "chạy được",
     "note": "22/60 lệnh của kênh (17 thu thập + 5 kiểm chứng); không gặp lỗi (#4/#17/#32/#613); không dùng children{}. view_count chỉ một nguồn nhưng ổn định (+0…+5 sau 1 giờ 16 phút). media_url vắng ở 3 reel Didi dùng nhạc có bản quyền và reel 15/09 nên các video đó tải bằng yt-dlp."},
    {"what": "yt-dlp: metadata công khai, bình luận hiển thị, tải reel (không đăng nhập)", "status": "chạy được",
     "note": "9/9 reel thu thập + 14 reel kiểm chứng (14/14 khớp Graph về ngày/like/bình luận); carousel lỗi “No video formats found!” → dùng social_extract.py (chạy được, 4/4 ảnh). Bình luận chỉ gồm phần hiển thị: ig-02 5/8, ig-05 9/18, ig-06 3/8, ig-07 2/5."},
    {"what": "Khung hình 1 giây + OCR (tesseract) + lời thoại whisper “small” (CPU)", "status": "một phần",
     "note": "Khung hình mở xem được đầy đủ; OCR kém chữ cách điệu (mỗi reel chỉ 1 khung có chữ); whisper nhận sai tên riêng (“Kalora/getkalora.com”) và bịa câu ở đoạn nhạc (“Thank you.”, “Thanks for watching.”); chưa nghe bằng tai."},
    {"what": "Playwright (trình duyệt mặc định, ẩn danh): hồ sơ, lưới, trang bài, trang nhúng, Linktree, dò handle, Threads", "status": "chạy được",
     "note": "Hộp thoại đăng nhập phủ lên nhưng nội dung dưới vẫn đọc được; không đóng/vượt hộp thoại. “Show more posts from didiplums” → hộp thoại đăng nhập nên lưới chỉ thấy 12 ô đầu."},
    {"what": "JSON nhúng trang bài: đồng tác giả, nhạc, thẻ vị trí, tag, cờ trả phí", "status": "chạy được",
     "note": "Không có play_count; không có khóa is_paid_partnership/sponsor_tags có giá trị; thẻ vị trí “USA” có trên 11/11 bài (kể cả bài không liên quan Colora)."},
    {"what": "Đối tác @ohuhuart và @the_bright_agency (chú thích 100 bài)", "status": "chạy được", "note": "Graph 2 lệnh; chỉ chú thích, chưa xem hình."},
    {"what": "Máy tìm công khai (Bing RSS, WebSearch, DuckDuckGo)", "status": "một phần",
     "note": "Bing RSS 19 truy vấn chạy được (0 bài IG về Colora); DuckDuckGo chặn-vì thử thách bot: “Unfortunately, bots use DuckDuckGo too…” (HTTP 202, 10/10 lệnh)."},
    {"what": "Story và nội dung Highlight (13–31/10) của hai tài khoản", "status": "chặn-vì",
     "note": "Cần đăng nhập: yt-dlp “ERROR: [instagram:story] You need to log in to access this content”; trang /stories/<tên>/ “See this story before it disappears… Sign Up / Log in”; yt-dlp instagram:user “Unable to extract data”; trình xem Story bên thứ ba bị cổng quyền chặn (“Walled Content from a Copy”); Graph không có cạnh Story. Highlight: chỉ đọc được tên (5 highlight của @didiplums; @colora_app không có highlight)."},
    {"what": "Live của hai tài khoản", "status": "chặn-vì",
     "note": "Không có đường công khai: Graph không có cạnh Live, hồ sơ không có tab Live, Bing RSS 0 kết quả; chỉ thấy nếu được đăng lại thành reel (đã nằm trong danh sách)."},
    {"what": "Insights: reach, lưu, chia sẻ, nguồn follow; view_count tách theo tài khoản", "status": "chặn-vì",
     "note": "Insights chỉ chủ tài khoản thấy; Graph business_discovery chỉ trả like_count, comments_count, view_count; trang bài/trang nhúng không hiện lượt xem."},
    {"what": "Chuỗi follower theo ngày của @colora_app (17/10→03/11)", "status": "chặn-vì",
     "note": "Wayback CDX instagram.com/colora_app: HTTP 200 nội dung [] (0 bản ghi); Social Blade HTTP 403 “Attention Required! | Cloudflare”; imginn/trackalytics/hypeauditor HTTP 403 “Just a moment…”; picuki → tikvib 403; không vượt Cloudflare theo luật. Chỉ thêm được 2 mốc không rõ ngày (424, 994)."},
    {"what": "Bản lưu Linktree trước 03/11", "status": "chặn-vì", "note": "Wayback availability {} và CDX HTTP 403; so sánh dựa vào account.updatedAt."},
    {"what": "Tab “được gắn thẻ” và bài người dùng khác nhắc/gắn @colora_app (UGC)", "status": "chặn-vì",
     "note": "Tab /tagged/ của cả hai tài khoản chuyển về “Log into Instagram”; IG hashtag search chưa thử vì luật hạn mức Meta (cấm); máy tìm 0 kết quả."},
    {"what": "Xác minh reel 15/09 của @colora_app có trên lưới @didiplums (cho media_count 239)", "status": "một phần",
     "note": "Lưới 12 ô đầu không có reel 15/09 ở vị trí kỳ vọng; cuộn tiếp cần đăng nhập; yt-dlp instagram:user “Unable to extract data”; Graph không liệt kê bài cộng tác của chủ khác → bài cộng tác thứ 5 chưa xác định."},
    {"what": "Bình luận ẩn/trả lời của reel 21/10 (8 theo số đếm, hiển thị 5)", "status": "một phần", "note": "Bình luận trả lời hoặc bị ẩn không hiện ở bản ẩn danh."},
    {"what": "Dò handle IG khác bằng Graph business_discovery", "status": "một phần",
     "note": "7/7 handle (kể cả handle giả) trả “110/2207013: Invalid user id” nên không phân biệt được; bù bằng web ẩn danh có đối chứng giả/dương (chạy được)."},
    {"what": "Threads @colora_app", "status": "một phần",
     "note": "threads.com/@colora_app chuyển về trang đăng nhập giống hệt handle giả — không phân biệt được “không tồn tại” với “cần đăng nhập”; Threads @didiplums đọc được (2.963 follower, 85 bài)."},
    {"what": "Nghe âm thanh bằng tai", "status": "chưa-thử-vì", "note": "Không có công cụ nghe trong môi trường; lời thoại dựa vào whisper + mức âm lượng."},
]

# ------------------------------------------------------------------ câu hỏi mở
open_questions = [
    {"question": "Ngày nào và từ nguồn nào @colora_app tăng +393…+395 follower giữa 17/10 và 03/11?",
     "missing_field": "Chuỗi follower theo ngày 17/10→03/11 (đặc biệt quanh 21/10 16:24Z); “follow theo nguồn”; reach của reel 21/10 tách follower/không follower",
     "source_to_get_it": "Instagram Insights của chủ tài khoản (Ume Labs/AF10/Didi); chuỗi theo ngày của bên thứ ba (hiện bị Cloudflare chặn); hoặc đọc Graph theo lịch để tạo chuỗi mới từ thời điểm bắt đầu (không hồi tố)"},
    {"question": "Quảng cáo Meta có phân phối trên Instagram và dẫn về hồ sơ @colora_app không?",
     "missing_field": "Nền tảng “Instagram” của từng thẻ + ngày chạy + thẻ nào dùng bài IG làm creative (partnership ad / boosted)",
     "source_to_get_it": "Meta Ad Library (kênh ads_meta)"},
    {"question": "view_count, like, bình luận của reel đồng tác giả là số gộp hay riêng từng tài khoản?",
     "missing_field": "Cách tính view_count/like cho bài đồng tác giả; số riêng của @colora_app và @didiplums",
     "source_to_get_it": "Trang Trợ giúp Instagram về bài Collab (công khai) hoặc Insights của chủ tài khoản"},
    {"question": "Story/Highlight 13–31/10 của @colora_app và @didiplums có nhắc hoặc dẫn link tới Colora không?",
     "missing_field": "Nội dung Story + Highlight ngày 13–31/10 (chú thích 08/09 của Didi: “link in bio and in my stories”)",
     "source_to_get_it": "Tài khoản đăng nhập hoặc bản lưu của chủ tài khoản — không có đường công khai; luật đợt này cấm đăng nhập"},
    {"question": "Bài cộng tác thứ 5 của @didiplums (cho media_count 239 = 234 + 5) là bài nào; reel 15/09 của @colora_app có nằm trên lưới Didi không?",
     "missing_field": "Danh sách bài đồng tác giả của @didiplums ngoài 12 ô đầu lưới",
     "source_to_get_it": "Lưới @didiplums cuộn sâu hoặc tab Collab (cần đăng nhập)"},
    {"question": "“Pastel Coloring app” trong hai bình luận 19/10 là app nào, và có liên quan Colora không?",
     "missing_field": "Định danh sản phẩm tên “Pastel Coloring”; hồ sơ người bình luận (không lưu theo luật dữ liệu cá nhân)",
     "source_to_get_it": "Tìm tên trên App Store/Google Play (công khai) — kênh ios/play"},
    {"question": "Gói chủ đề “Spooky Nights” (5,99 USD) trong app có cùng nội dung với sách Spooky Nights mà Didi quảng bá ngày 21/10 và 31/10 không?",
     "missing_field": "Mô tả/ảnh xem trước của 7 gói chủ đề so với nội dung sách",
     "source_to_get_it": "Trang IAP trên App Store (kênh ios) + trang Amazon của sách"},
    {"question": "App có dẫn người dùng tới @colora_app (nút theo dõi/liên kết Instagram) không?",
     "missing_field": "Màn hình trong app (hồ sơ/cài đặt/cộng đồng); website getcolora.com không có link mạng xã hội",
     "source_to_get_it": "Ảnh chụp màn hình App Store (kênh ios) hoặc cài app iOS"},
]

# ------------------------------------------------------------------ số đã dùng
numbers_used = [
    "Số bài IG hệ Colora trong cửa sổ = 4 (1 @colora_app + 3 @didiplums) (Graph business_discovery + lưới ẩn danh 5 và 12 ô; đọc 03/11 07:33–09:27Z; tính lại ig_recompute.py)",
    "Danh sách Graph = 239 bài = 5 (@colora_app) + 234 (@didiplums); 187 REELS + 52 FEED; 0 STORY (graph_media_listing_20261103.csv; 03/11 07:33–07:42Z)",
    "Bài mới nhất: @colora_app 2026-10-21T16:24:53Z; @didiplums 2026-10-31T18:42:41Z (Graph; 03/11)",
    "Số bài riêng @didiplums trong cửa sổ = 3 so với trung vị 2 (dải 0–5) của 12 cửa sổ 19 ngày liền trước (danh sách Graph; tính lại)",
    "Số bài riêng @didiplums theo tháng 2026 (01→10) = 5 · 2 · 3 · 3 · 5 · 0 · 4 · 7 · 4 · 4; khoảng trống lớn nhất 39,9 ngày (28/05→07/07) (danh sách Graph; tính lại)",
    "ig-04 cách hết cửa sổ = 5 giờ 17 phút 18 giây (2026-10-31T18:42:41Z so với 23:59:59Z; tính lại)",
    "Tuổi bài tại lần đọc Graph 08:11:45Z: ig-01 19,5 ngày · ig-02 12,7 · ig-03 12,5 · ig-04 2,6 (tính lại)",
    "ig-02: like 245 · bình luận 8 · view_count 12.763 (Graph 08:11Z) → 12.768 (09:27Z), đọc 03/11",
    "ig-01: like 364 · bình luận 10 · view_count 13.650 (Graph 08:11Z và 09:27Z), đọc 03/11",
    "ig-03: like 290 · bình luận 5 · view_count 10.833 (Graph 08:11Z và 09:27Z), đọc 03/11",
    "ig-04: like 157 · bình luận 2 · view_count 5.699 (Graph 08:11Z) → 5.703 (09:27Z), đọc 03/11",
    "view_count của 12 reel đọc lại cách 1 giờ 16 phút = +0…+5 (Graph 08:11Z → 09:27Z; tính lại)",
    "Trung vị 12 reel gần nhất @didiplums (28/05→31/10, n=12) = like 512,5 · bình luận 6,0 · lượt xem 17.219 (metrics_20261103.csv; tính lại)",
    "Trung vị 12 bài gần nhất mọi loại @didiplums (22/08→31/10, n=12) = like 629 · bình luận 37 (tính lại)",
    "Trung vị 12 reel ngay trước cửa sổ @didiplums (21/04→28/09, n=12, tuổi 35,7–195,6 ngày) = like 635,5 · bình luận 6,0 · lượt xem 23.263 (JSON Graph thô; tính lại)",
    "ig-01 so với 12 reel gần nhất = like ×0,71 · bình luận ×1,67 · lượt xem ×0,79; ig-03 = ×0,57 · ×0,83 · ×0,63; ig-04 = ×0,31 · ×0,33 · ×0,33 (tính lại)",
    "Lượt xem so với 12 reel ngay trước cửa sổ: ig-01 ×0,59 · ig-03 ×0,47 · ig-04 ×0,24 (tính lại; bài mới tuổi 2,6–19,5 ngày vs bài ≥35,7 ngày nên lệch thấp)",
    "like/view_count: ig-02 1,92% · ig-01 2,67% · ig-03 2,68% · ig-04 2,75% (tính lại)",
    "Trung vị 5 reel @colora_app = like 224 · bình luận 8 · lượt xem 12.763 (chính reel 21/10 là trung vị lượt xem — so sánh vòng tròn; tính lại)",
    "Trung vị 4 reel @colora_app trước cửa sổ (15/09, 16/09, 24/09, 29/09) = like 197 · bình luận 12 · lượt xem 12.776 (dải lượt xem 1.624–23.642; tính lại)",
    "ig-02 so với 4 reel trước = like ×1,24 · bình luận ×0,67 · lượt xem ×1,00; hạng 3/5 theo lượt xem (24/09 23.642 > 15/09 13.047 > 21/10 12.763 > 29/09 12.505 > 16/09 1.624) (tính lại)",
    "ig-02 view_count / follower @colora_app = 12.763 / 1.007 = 12,7 lần (tính lại)",
    "Lượt xem 4 reel cộng tác = 12.505 · 12.763 · 13.047 · 23.642 (trung vị 12.905); reel không cộng tác 16/09 = 1.624 (Graph 08:11Z; tính lại)",
    "Follower @colora_app = 592 (15/10, API) · 614 (17/10, API) · 1.007 (03/11 07:22Z Raw Data và 07:33Z Graph) · 1.008 (07:48Z trang) · 1.009 (08:11Z Graph, 09:12Z trang, 09:27Z Graph)",
    "Δ follower @colora_app so với 17/10 = +393 (+64,0%) tại 1.007; +395 (+64,3%) tại 1.009; ≈ +23,1…+23,2/ngày trong 17 ngày (tính lại)",
    "Δ follower @colora_app so với 15/10 = +415 (+70,1%) tại 1.007; +417 (+70,4%) tại 1.009; 592 → 614 trong 2 ngày = +22 (≈ +11/ngày) (tính lại)",
    "Follower @didiplums = 69.010 (15/10) · 69.032 (17/10) · 69.120 (07:22Z) · 69.119 (07:33Z) · 69.117 (08:11Z) · 69.118 (09:27Z), đọc 03/11",
    "Δ follower @didiplums so với 17/10 = +85…+88 (+0,12…+0,13%); +87 (+0,126%) tại 69.119; ≈ +5/ngày; so với 15/10 = +109 (+0,16%) (tính lại)",
    "Follower @colora_app / @didiplums = 0,86% (15/10) · 0,89% (17/10) · 1,46% (03/11, 1.007/69.119) (tính lại)",
    "Mốc không rõ ngày: 994 follower (bản lưu tạm og:description, 5 bài/22 đang theo dõi, sau 21/10; T2) · 424 follower (đoạn trích máy tìm, 4 bài/20 đang theo dõi; T3)",
    "Đang theo dõi @colora_app = 21 (15/10) → 22 (03/11) = +1 (báo cáo nền; Graph)",
    "Like 4 reel cũ @colora_app = 883 (17/10) → 957 (03/11) = +74 (+8,4%); bình luận 41 → 47 (social_presence_by_app.csv; Graph; tính lại)",
    "media_count: @colora_app 4 (17/10) → 5 (03/11); @didiplums 236 (17/10) → 239 (03/11) = 234 + 5 (Graph; tính lại)",
    "Khoảng cách bài @colora_app (15/09 22:38Z → 16/09 14:09Z → 24/09 23:59Z → 29/09 17:20Z → 21/10 16:24Z) = 0,65 · 8,41 · 4,72 · 21,96 ngày; 4 reel đầu trong 13,8 ngày; reel 21/10 đăng sau 8,7 ngày kể từ đầu cửa sổ; 12,7 ngày không bài đến 03/11 08:11Z (tính lại)",
    "Mốc neo cách cửa sổ: 29/09 13,3 ngày · 24/09 18,0 · 16/09 26,4 · 01/10 11,1 · 28/09 14,3 · 26/09 16,4 · 08/09 34,3 (tính lại)",
    "Thời lượng 4 reel trong cửa sổ = 75,3 · 25,3 · 41,4 · 41,0 giây (trung vị 41,2); 182 khung 1 giây đã có bảng khung (tính lại từ manifest)",
    "Chú thích @didiplums: 4/50 chú thích gần nhất (05/11/2025→31/10/2026) có “Colora” (26/03, 12/04, 31/08, 08/09); 0/3 trong cửa sổ (Graph thô; tính lại)",
    "Đối tác: @ohuhuart 21 bài + @the_bright_agency 22 bài trong cửa sổ = 43; 0/43 chú thích nhắc Colora/Didi/Palette Generator; 1 bài ngoài cửa sổ (26/09) nhắc “didiplums” (Graph, verify/_graph; tính lại)",
    "Threads: bài đăng chéo của Didi sau reel IG 10 giây (21/10 20:39:54Z) và 5 giây (31/10 18:42:46Z); Threads @didiplums 2.963 follower · 85 bài (03/11 09:30Z)",
    "Bình luận hiển thị: ig-02 5/8; ig-01 10/10 (3 hỏi giá/nơi mua/khu vực; 7 khác); ig-03 5/5; ig-04 2/2; ig-05 9/18; ig-06 3/8; ig-07 2/5 (yt-dlp, 03/11)",
    "Bình luận ig-02 về tên/nền tảng = 4/5 (3 câu hỏi + 1 lời mong bản Android, 6 like) (tính lại)",
    "Thẻ vị trí “USA” = 11/11 bài đọc JSON nhúng; cờ trả phí/sponsor có giá trị = 0/11 (post_facts_20261103.json; tính lại)",
    "Đối chiếu nguồn: yt-dlp khớp Graph 14/14 reel về ngày/like/bình luận; trang nhúng khớp like 4/4 (tính lại)",
    "Graph kênh ig = 22/60 lệnh (17 thu thập + 5 kiểm chứng); lỗi hạn mức 0 (graph_call_log.csv; graph_call_log_verify.csv; competitor_manifest)",
    "Máy tìm: Bing RSS 19 truy vấn → 157 hàng kết quả, 5 liên kết instagram.com (cả 5 là trang chung), 0 về Colora/Didi; DuckDuckGo 10/10 lệnh HTTP 202 (tính lại)",
    "Linktree: og:updated_time = account.updatedAt = 1790429223000 ms = 2026-09-26T13:27:03Z (đọc 03/11 07:46Z và 09:28:32Z); trước cửa sổ 16,4 ngày; kỳ nhận bài Ohuhu hết 10/10 (theo chú thích), ≈ 23 ngày trước lần đọc (tính lại)",
    "Dò handle: 6 handle + 19 handle thêm với đối chứng giả/dương; 17/19 không tồn tại, 2 tồn tại không liên quan; Graph 7/7 handle trả 110/2207013 (kể cả handle giả) (handle_probe_*.json)",
]

# ------------------------------------------------------------------ đính chính đã áp
corrections_applied = [
    "ig-01 (kiểm chứng: corrected): bỏ câu “phần lớn hỏi giá/nơi mua” → chỉ 3/10 bình luận hỏi giá/nơi mua/khu vực bán; 7/10 là khen/biểu tượng/“I need it”.",
    "ig-02 (corrected): “màn hình khởi động có biểu tượng và chữ colora (giây ~1–2)” → giây 0–1 là màn hình chính của iPad với biểu tượng Colora và nhãn “Colora” (tôi đã mở xem ảnh phóng to); reel này không có wordmark “colora” (chỉ reel 16/09 có).",
    "ig-02 (corrected): bổ sung T1 — lưới thư viện giây 2–3 có tiêu đề “Premium pages”, mọi trang ghi tác giả “Didi Plums”, trang đang tô “Pumpkin Spice Latte” (tôi đã mở xem khung 2 s); không xác nhận trang nằm trong mục Premium.",
    "ig-02 (corrected): “view_count là số gộp hai tài khoản” không kiểm được công khai → ghi “có thể là số gộp; chưa kiểm được” và hạ mức tin của các so sánh số.",
    "ig-02 (tự phân xử): ×1,00 lượt xem so với “trung vị 5 reel” là so sánh vòng tròn (chính bài là trung vị) → dùng trung vị 4 reel trước (like ×1,24 · bình luận ×0,67 · lượt xem ×1,00) và hạng 3/5.",
    "ig-02 (tự phân xử): bỏ câu “khác ở chỗ bản này không có chữ nào ngoài hook” — bảng khung 24/09 (mốc 2,5 s) và 29/09 (mốc 3 s) tôi đã mở xem cũng chỉ có chữ hook ở đầu video, không lời.",
    "ig-05 + ig-06 (corrected): bỏ nhãn “trùng nguyên văn một thông điệp quảng cáo Meta đã ghi ở mốc nền” — hai hook là series organic CL-08 (báo cáo nền 17/10 dòng 661 và 777–784), không nằm trong 5 hook quảng cáo A–E (CL-02, dòng 687–698); grep 0 khớp trong ads_meta 03/11 và Raw Data/UA/Competitor Ads. Mục B của đầu vào đợt này xếp hai hook đó vào “thông điệp quảng cáo” là chưa đúng loại.",
    "ig-05 (corrected): bổ sung bình luận thương hiệu 30/09 “Forgot to mention in the video: the coloring feature is only available on iOS at the moment…” (T2; igv-03).",
    "ig-20 + pd-05 (corrected): phép tính 239 = 234 + 5 không chứng minh bài cộng tác thứ 5 là reel 15/09 (reel đó không có trong 12 ô đầu lưới Didi); chỉ thấy 3 bài @colora_app + 1 bài @ohuhuart → bài cộng tác thứ 5 chưa xác định; kết luận “không sót bài trong cửa sổ” dựa vào lưới 12 ô + danh sách Graph, không dựa vào phép tính này.",
    "pd-03 (corrected): “đang theo dõi 22 (không có mốc trước)” → có mốc 21 (15/10; báo cáo nền) nên +1.",
    "pd-01 (confirmed kèm bổ sung): thêm hai mốc không rõ ngày 424 (T3) và 994 (T2); chưa có bằng chứng bước nhảy; giữ “nguyên nhân chưa xác định”.",
    "ig-16 (confirmed kèm bổ sung): số 994 ở og:description/trang nhúng là bản lưu tạm cũ, không dùng làm số hiện tại (số thật 1.007–1.009).",
    "ig-11 (confirmed kèm lưu ý): reel 15/09 của @colora_app không nằm ở vị trí kỳ vọng trên lưới @didiplums (xem ig-20).",
    "Whisper: “Thank you.” (ig-03, ig-04), “Don’t forget to like, subscribe, and share!” (ig-05), “Thanks for watching.” là nhiễu không tái lập (no_speech_prob 0,59–0,85); “It’s called Kalora” (ig-07) là nhận sai tên; lời bài hát (ig-09) — không dùng làm lời thoại.",
    "ig-08 (confirmed, ghi chú làm tròn): “cách cửa sổ 11 ngày” là 11,1 ngày; các mốc neo dùng số ngày lẻ tính lại (13,3 · 18,0 · 26,4 · 11,1 · 14,3 · 16,4).",
    "Mục sót đưa vào mốc thời gian (nguồn: kiểm chứng): igv-01, igv-02, igv-03, igv-04, igv-05, igv-06 (4 mục nằm ngoài cửa sổ được giữ làm ngữ cảnh, không tính vào hạn mức 3 mốc neo).",
    "Mục do người chốt thêm: hai bình luận 19/10 nhắc “pastel colouring app” (đọc từ file kiểm chứng; chưa agent nào gắn cờ; verification = unverified).",
]

meta = {
    "channel_name": "Instagram",
    "product": "AA (Artasy); đối thủ Colora (iOS 6755427681)",
    "window_utc": ["2026-10-13T00:00:00Z", "2026-10-31T23:59:59Z"],
    "collected_on": "2026-11-03", "closed_on": "2026-11-04",
    "tier_scale": "Thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): T1 = đã tự mở xem ảnh/khung hình/trang; T2 = ngày/số/chú thích do nền tảng trả, chưa xem hình; T3 = bên thứ ba; T4 = suy luận của người viết.",
    "inputs": ["synthesis/_inputs/collect_ig.json", "synthesis/_inputs/verify_ig.json", "ig/items.csv (20 mục)", "ig/notes.md", "ig/verify/*", "ig/graph_media_listing_20261103.csv", "ig/metrics_20261103.csv"],
    "recompute": "synthesis/_scripts/ig_recompute.py → ig_recompute_output.json; ig_build_digest.py assert mọi số viết tay với đầu ra này",
    "verifier_summary": "27 dòng kiểm (20 mục + 7 dòng hồ sơ): 0 bác bỏ, 20 xác nhận, 7 chỉnh; 6 mục sót; 8/8 khẳng định vắng mặt holds=true",
    "closer_viewed_t1": "Người chốt đã mở xem: bảng 1 giây của 4 reel trong cửa sổ, bảng khung của 3 reel neo Colora (16/09, 24/09, 29/09), khung đầu/cuối của ig-01/03/04, khung 2 s và 19 s + ảnh phóng to biểu tượng của ig-02.",
    "timeline_note": "9 mục trong cửa sổ; 3 mốc neo (29/09, 26/09, 08/09) và 4 mục sót ngoài cửa sổ do kiểm chứng (không tính vào hạn mức mốc neo). Hai bài Threads (igv-04, igv-05) dùng chung same_event_key với reel IG tương ứng.",
    "forbidden_check": "Không kết luận phủ định trơ trọi; không khuyến nghị; không lưu tên người dùng thường; không in/ghi token hay URL ký.",
}

channel_verdict = (
    "Trong 13–31/10/2026 (UTC), Instagram của hệ Colora chỉ có 4 bài feed/reel: 1 reel của @colora_app (21/10 16:24Z, đồng tác giả @didiplums) và 3 reel riêng của @didiplums (14/10, 21/10, 31/10); "
    "3/4 bài không nhắc Colora (T1: đã xem 182 khung hình 1 giây; T2: chú thích). Reel Colora duy nhất (25 giây, hook “POV: you finally found a coloring app that doesn’t stress you out.”) dùng lại khuôn iPad của 24/09–29/09, "
    "không CTA/link/badge, đạt 12.763 lượt xem · 245 like · 8 bình luận ở 03/11 (tuổi 12,7 ngày; hạng 3/5, ×1,00 trung vị 4 reel trước). Follower @colora_app tăng 614 (17/10) → 1.007–1.009 (03/11), +393…+395 (+64%), "
    "trong khi @didiplums chỉ +87 (+0,13%); ngày tăng và nguyên nhân chưa xác định (độ tin thấp). Giới hạn chính: Story/Highlight/Live không truy cập được, số tương tác là số ngày đọc 03/11 và view_count của bài đồng tác giả có thể là số gộp."
)

digest = {
    "channel": "ig",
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

out = SYN / "digest_ig.json"
out.write_text(json.dumps(digest, ensure_ascii=False, indent=1), encoding="utf-8")
chk = json.load(open(out, encoding="utf-8"))   # kiểm tra JSON hợp lệ
print("OK", out.name, "| timeline", len(chk["timeline"]), "(in_window", sum(1 for e in chk["timeline"] if e["in_window"]), ") | findings", len(chk["findings"]),
      "| vs_baseline", len(chk["vs_baseline"]), "| absences", len(chk["verified_absences"]), "| capability", len(chk["capability_map"]),
      "| open_questions", len(chk["open_questions"]), "| numbers", len(chk["numbers_used"]), "| corrections", len(chk["corrections_applied"]))
