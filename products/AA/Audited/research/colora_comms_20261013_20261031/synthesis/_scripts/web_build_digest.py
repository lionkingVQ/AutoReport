# -*- coding: utf-8 -*-
"""Kênh web + bản tin sở hữu: dựng digest_web.json và section_web.md từ kết quả thu thập + kiểm chứng.

Mọi số phái sinh lấy từ web_recompute_output.json (do web_recompute.py tính lại từ dữ liệu thô); mọi số viết tay được assert với đầu ra đó.
Chạy:  python -I -X utf8 web_build_digest.py   (sau web_recompute.py)
"""
import json
import os
from pathlib import Path

os.environ.setdefault("PROJECT_CODE", "AA")
HERE = Path(__file__).resolve().parent
SYN = HERE.parent

with open(HERE / "web_recompute_output.json", encoding="utf-8") as f:
    R = json.load(f)


def vn(x, nd=1):
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def vi(n):
    return f"{n:,}".replace(",", ".")


# ------------------------------------------------------------------ assert các số viết tay với đầu ra tính lại
RW = R["reels_in_window"]
NL = R["newsletter"]
NM = R["newsletter_colora_mentions"]
FC = R["fb_colora_page"]
FD = R["fb_didi_page"]
CARD = R["videos_card_views"]
assert R["collector_items"]["total"] == 30 and R["collector_items"]["in_window"] == 4
assert R["verifier"]["verdict_counts"] == {"confirmed": 25, "corrected": 5} and R["verifier"]["missed_items"] == 6
assert R["verifier"]["missed_in_window"] == 0 and R["verifier"]["absences_hold_true"] == 11
assert [RW[k]["views_ytdlp_0411"] for k in ("web-01", "web-02", "web-03", "web-04")] == [146, 108, 71, 41]
assert [CARD[k]["0411"] for k in ("web-01", "web-02", "web-03", "web-04")] == [390, 364, 218, 135]
assert CARD["web-01"]["0311"] == 389 and CARD["web-03"]["0311"] == 217 and CARD["web-04"]["0311"] == 131
assert RW["web-02"]["views_ytdlp_0311"] == 105 and RW["web-04"]["views_ytdlp_0311"] == 40
assert R["card_over_ytdlp_ratio_range"] == [2.67, 3.37]
assert R["web04_distance_to_window_end"] == "5 giờ 17 phút 16 giây"
assert FC["followers"] == 9 and FC["talking_about_0311_1105Z"] == 358 and FC["talking_about_0411_0222Z"] == 406 and FC["delta"] == 48
assert FC["talking_about_0311_0900Z_probe"] == 358 and FC["delta_pct"] == 13.4 and FC["hours_between_reads"] == 15.28
assert R["colora_page_visible_engagement_3reels"] == {"reactions": 2, "comments": 1, "total": 3}
assert FD["followers_0311"] == 3681 and FD["followers_0411"] == 3682 and FD["followers_ratio_didi_over_colora"] == 409.0
assert NL["n_issues"] == 54 and NL["in_window_issues"] == 0 and NL["last_issue_publish"] == "2026-10-01T21:02:04Z"
assert NL["after_last_issue_to_window_start_days"] == 11.12 and NL["silent_days_to_0411_0220Z"] == 33.2
assert NL["median_gap_days_all"] == 11.0 and NL["n_gaps_ge_silent_run"] == 7 and NL["n_gaps"] == 53
assert NL["empty_19d_windows_since_2025"] == [134, 632, 21.2] and NL["empty_19d_windows_2026"] == [78, 267, 29.2]
assert NL["max_gap_days_all"] == 63.8 and NL["issues_per_month_2026"]["09"] == 6
assert NM["issues_counted"] == 15 and NM["issues_with_colora"] == 6 and NM["since_0109_issues"] == 7 and NM["since_0109_with_colora"] == 4
assert R["getcolora_hash"]["comparisons"] == 13 and R["getcolora_hash"]["distinct_urls"] == 12 and R["getcolora_hash"]["same_as_0311"] == 13
assert R["getcolora_paths"] == {"attempts": 176, "distinct_paths": 171, "status_200": 12, "status_404": 164, "other": 0}
assert R["webapp_bundle"]["release_id_date"] == "2026-08-15T00:34:20.109Z" and R["webapp_bundle"]["chunks"] == 17 and list(R["webapp_bundle"]["release_id_files"].values()) == [3]
assert R["cert_log"]["n_in_window"] == 4 and R["cert_log"]["days_since_prev_same_names"] == 59.0
assert R["linktree"]["updatedAt"] == "2026-09-26T13:27:03Z" and R["linktree"]["n_links"] == 13 and R["linktree"]["colora_link_position"] == [1]
assert R["linktree"]["days_before_window_start"] == 16.44 and R["linktree"]["missing_positions"] == [6, 9]
assert R["didiplums_com"]["crawl_urls"] == 68 and R["didiplums_com"]["status_200"] == 61 and R["didiplums_com"]["pages_with_dates"] == 6 and R["didiplums_com"]["saved_pages"] == 59
assert R["cpp"]["screens_cpp"] == 8 and R["cpp"]["screens_default"] == 10
assert R["fetch_logs"] == {"collector": 507, "verifier_0311": 604, "verifier_0411": 88, "total": 1199}
assert R["share_pages_didi_followers_delta"] == {"0311": 837, "0411": 838, "pct": 0.12}
assert R["fb_colora_reel_gaps_days"]["29/09->21/10"] == 21.96 and R["didi_last_colora_mention_fb"]["days_before_window_start"] == 34.25
assert R["ios_version_notes_web_mentions"] == {"versions": 24, "web_mentions": 0}
assert R["share_pages_og_v"]["colora"] == "2026-09-19T16:46:00Z"
SMD = R["sitemaps_lastmod"]["www.didiplums.com"]
assert SMD["urls"] == 58 and SMD["with_lastmod"] == 47 and SMD["in_window"] == 0 and SMD["max_lastmod"] == "2026-09-15T17:06:28.205Z"
assert SMD["dates"] == {"2025-12-30": 4, "2026-08-24": 6, "2026-09-15": 37}

A = {k: vn(RW[k]["age_days_0411"]) for k in RW}                  # tuổi tại 04/11 02:22Z
RATIO = {k: vn(R["card_over_ytdlp_ratio_0411"][k], 2) for k in R["card_over_ytdlp_ratio_0411"]}
IG_VIEWS_0311 = 12763                                                # số của kênh ig (Graph, 03/11 08:11Z), tham chiếu chéo
ratio_a = round(RW["web-02"]["views_ytdlp_0411"] / IG_VIEWS_0311 * 100, 2)
ratio_b = round(CARD["web-02"]["0411"] / IG_VIEWS_0311 * 100, 2)

TIER = ("T1 = đã tự mở xem ảnh/khung hình/trang và đọc nội dung; T2 = ngày/số/chú thích do nền tảng trả, chưa xem hình; "
        "T3 = bên thứ ba (trang tổng hợp, nhật ký công khai qua trung gian); T4 = suy luận của người viết.")

# ------------------------------------------------------------------ timeline
URL_NL = "https://didiplums.beehiiv.com/p/"
timeline = [
    # ---- trong cửa sổ
    {"date_utc": "2026-10-14T21:13:37Z", "in_window": True, "actor": "founder",
     "event": (f"Page Facebook “Didi Plums Coloring” đăng reel 75 giây mở hộp “Christmas Art Advent Kit – 24 Days of Creative Joy” của Ohuhu (“Gifted by @ohuhuart”, "
               f"mã giảm giá DIDIPLUMS10 trên website Ohuhu); không nhắc và không hiển thị Colora ({RW['web-01']['views_ytdlp_0411']} lượt xem theo yt-dlp, {CARD['web-01']['0411']} theo thẻ Videos của Page, "
               f"5 reaction; đọc 04/11, tuổi bài {A['web-01']} ngày)."),
     "tier": "T1", "refs": ["web-01"], "url": "https://www.facebook.com/reel/1756362522084210/", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-10-14-2113-reel", "boundary_flag": False,
     "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC; khớp giờ hiển thị của Page đến phút)",
     "note": ("Cùng phút, cùng độ dài 75 giây và cùng chú thích với reel Instagram ig-01 (đăng chéo là suy luận T4; nội dung T1). “indirect” vì Ohuhu là đối tác của tính năng “Ohuhu Palette Generator” trong app (mốc nền); "
              "bài không nhắc Colora. Sửa sau kiểm chứng: khi trích lượt xem phải ghi nguồn đếm (146 theo yt-dlp so với 389 → 390 theo thẻ Videos, chênh ×2,7).")},
    {"date_utc": "2026-10-21T16:25:00Z", "in_window": True, "actor": "colora",
     "event": (f"Page Facebook “Colora” (9 người theo dõi; chủ Page AF10 S.R.L.) đăng reel 25 giây, chữ phủ “POV: you finally found a coloring app that doesn’t stress you out.”: cảnh quay bằng camera một iPad đặt trên bàn với Apple Pencil, "
               f"mở app từ màn hình chính, vào “Premium pages”, chọn và tô trang “Pumpkin Spice Latte”; không lời thoại, không CTA/link/badge cửa hàng "
               f"({RW['web-02']['views_ytdlp_0411']} lượt xem theo yt-dlp, {CARD['web-02']['0411']} theo thẻ Videos, 1 reaction, 1 bình luận; đọc 04/11, tuổi bài {A['web-02']} ngày)."),
     "tier": "T1", "refs": ["web-02"], "url": "https://www.facebook.com/reel/1108548268761499/", "verification": "corrected", "colora_related": "yes",
     "same_event_key": "colora-2026-10-21-1624-reel", "boundary_flag": False,
     "date_basis": "ngày đăng (dấu thời gian yt-dlp 16:25:00Z, Page hiển thị đến phút “16:25”)",
     "note": ("Sửa sau kiểm chứng và tự mở xem: đây là cảnh quay camera một iPad (thấy tay cầm Apple Pencil, giá bút marker phía sau), KHÔNG phải ghi màn hình như bản thu thập ghi. "
              "Cùng hook, cùng chú thích, cùng độ dài 25 giây và chênh 7 giây so với reel Instagram ig-02 (16:24:53Z) → same_event_key lấy theo ig-02 để khử trùng (đăng chéo là suy luận T4). "
              "Reaction/bình luận lấy từ bản nhúng chính thức của Facebook (1/1/0 = reaction/bình luận/chia sẻ).")},
    {"date_utc": "2026-10-21T20:39:50Z", "in_window": True, "actor": "founder",
     "event": (f"Page Facebook “Didi Plums Coloring” đăng reel 41 giây tô marker lên trang giấy “pool party” của sách Spooky Nights (chữ phủ “POV: You’re not ready for spooky season to end”, "
               f"chú thích “This page is from Spooky Nights, my Halloween coloring book available on Amazon.”); không nhắc và không hiển thị Colora "
               f"({RW['web-03']['views_ytdlp_0411']} lượt xem theo yt-dlp, {CARD['web-03']['0411']} theo thẻ Videos, 1 reaction, 1 bình luận; đọc 04/11, tuổi bài {A['web-03']} ngày)."),
     "tier": "T1", "refs": ["web-03"], "url": "https://www.facebook.com/reel/2634175240387375/", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-10-21-2039-reel", "boundary_flag": False,
     "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)",
     "note": "“indirect” theo cùng quy ước với kênh ig (app có gói chủ đề cùng tên “Spooky Nights”: so khớp tên T3, nội dung chưa kiểm). Cùng phút với reel Instagram ig-03 và bài Threads igv-04 (đăng chéo là suy luận T4)."},
    {"date_utc": "2026-10-31T18:42:43Z", "in_window": True, "actor": "founder",
     "event": (f"Page Facebook “Didi Plums Coloring” đăng reel 41 giây tô marker lên trang “HORROR” của Spooky Nights (chữ phủ “One last spooky night…”; khung đầu và khung cuối là bìa “Didi Plums – SPOOKY NIGHTS – halloween vibes coloring book”; "
               f"chú thích “… available on Amazon.”); không nhắc và không hiển thị Colora ({RW['web-04']['views_ytdlp_0411']} lượt xem theo yt-dlp, {CARD['web-04']['0411']} theo thẻ Videos, 1 reaction; đọc 04/11, tuổi bài {A['web-04']} ngày); cách hết cửa sổ {R['web04_distance_to_window_end']}."),
     "tier": "T1", "refs": ["web-04"], "url": "https://www.facebook.com/reel/1454396256243395/", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-10-31-1842-reel", "boundary_flag": True,
     "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)",
     "note": "boundary_flag: cách mốc cuối cửa sổ (31/10 23:59:59Z) 5,29 giờ. Bổ sung sau kiểm chứng và tự mở xem khung 0,3 giây + khung cuối: bìa sách xuất hiện ở CẢ khung đầu lẫn khung cuối (bản thu thập chỉ ghi khung cuối). Cùng phút với reel Instagram ig-04 và bài Threads igv-05."},
    # ---- mốc neo ngoài cửa sổ (≤ 3 mỗi nguồn)
    {"date_utc": "2026-10-01T21:02:04Z", "in_window": False, "actor": "founder",
     "event": ("[Mốc neo] Bản tin “Your October’s free page is finally here” (số cuối cùng trên web; “PLUS: pick your favorite cover for my next book”): trang tô miễn phí của sách Spooky Nights, bình chọn 3 bìa “Winter Cuties” và khối “Color my pages on your iPhone or iPad! "
               "Meet Colora, my digital coloring app…” kèm link App Store có mã ppid (Custom Product Page) và thẻ UTM."),
     "tier": "T1", "refs": ["web-05"], "url": URL_NL + "your-october-s-free-page-is-finally-here", "verification": "corrected", "colora_related": "yes",
     "same_event_key": "founder-2026-10-01-2102-newsletter", "boundary_flag": False,
     "date_basis": "ngày phát hành (beehiiv: override_scheduled_at / datePublished 21:02:04Z); created_at 20:33:07Z chỉ là lúc tạo bản nháp",
     "note": (f"Sửa sau kiểm chứng: ngày phát hành 21:02:04Z thay cho created_at 20:33:07Z. Cách cửa sổ {vn(NL['after_last_issue_to_window_start_days'])} ngày; từ đó tới 04/11 02:20Z ({vn(NL['silent_days_to_0411_0220Z'])} ngày) không có số mới. "
              "Cùng ngày 01/10 21:47Z Page Didi đăng bài ảnh “Which cover do you prefer?” (web-11, T2, 18 reaction · 29 bình luận ở 03/11).")},
    {"date_utc": "2026-09-26T16:31:52Z", "in_window": False, "actor": "founder",
     "event": "[Mốc neo] Bản tin “It’s Blending o’clock!”: hợp tác Ohuhu #OhuhuColorAndBlend (trang tô miễn phí; giải Honolulu 2S 120 màu + 3 bộ 48 màu; “no AI-generated or AI-edited images”; công bố trên Instagram 10/10); 0 lần nhắc Colora trong chữ và ảnh.",
     "tier": "T1", "refs": ["web-06"], "url": URL_NL + "it-s-blending-o-clock", "verification": "corrected", "colora_related": "indirect",
     "same_event_key": "founder-2026-09-26-1631-newsletter", "boundary_flag": False,
     "date_basis": "ngày phát hành (override_scheduled_at 16:31:52Z); created_at 16:17:48Z là lúc tạo nháp",
     "note": "Sửa sau kiểm chứng: ngày phát hành thay cho created_at; T1 nay hợp lệ cả chữ lẫn ảnh. Hạn nộp 30/09 (bản tin, reel) mâu thuẫn trang didiplums.com/ohuhu (“Enter by October 10”)."},
    {"date_utc": "2026-09-15T16:52:56Z", "in_window": False, "actor": "founder",
     "event": "[Mốc neo] Bản tin “New Release: Spooky Nights by Didi Plums”: sách tô màu Halloween 40 trang (Amazon + PDF); 0 lần nhắc Colora trong chữ và ảnh.",
     "tier": "T1", "refs": ["web-07"], "url": URL_NL + "new-release-spooky-nights-by-didi-plums-bf07", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-09-15-1652-newsletter", "boundary_flag": False,
     "date_basis": "ngày phát hành (override_scheduled_at 16:52:56Z); created_at 16:49:45Z",
     "note": "Verifier ghi lệch 3 phút giữa created_at và phát hành; dùng mốc phát hành cho nhất quán với web-05/06."},
    {"date_utc": "2026-09-29T17:20:42Z", "in_window": False, "actor": "colora",
     "event": "[Mốc neo] Page Facebook “Colora” đăng reel 44 giây, chữ phủ “POV: it’s 10pm and this is your therapy now”, chú thích “My little escape for tonight: Athens, headphones on, and Colora open…” (51 lượt xem theo yt-dlp, 272 theo thẻ Videos; đọc 04/11).",
     "tier": "T1", "refs": ["web-08"], "url": "https://www.facebook.com/reel/1372442934657659/", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "colora-2026-09-29-1720-reel", "boundary_flag": False, "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)",
     "note": "Verifier đã xem 44 khung: quay camera iPad + bút, trang đền Hy Lạp (Athens), nến “Salted Caramel”; khoảng cách tới reel 21/10 = 21,96 ngày."},
    {"date_utc": "2026-09-24T23:59:21Z", "in_window": False, "actor": "colora",
     "event": "[Mốc neo] Page Facebook “Colora” đăng reel 33 giây, chữ phủ “I replaced doomscrolling with this”, chú thích “My new evening routine: phone on silent, lights down, and Colora open…” (36 lượt xem theo yt-dlp, 246 theo thẻ Videos; đọc 04/11).",
     "tier": "T1", "refs": ["web-09"], "url": "https://www.facebook.com/reel/928602029909525/", "verification": "corrected", "colora_related": "yes",
     "same_event_key": "colora-2026-09-24-2359-reel", "boundary_flag": False, "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)",
     "note": "Sửa sau kiểm chứng: bổ sung chữ phủ “I replaced doomscrolling with this” (giây 0–2) và cảnh quay camera iPad + Apple Pencil mở Colora từ màn hình chính, tô máy bán nước “CUTE COLA / IN BOTTLES” tông xanh dương; T1 nay hợp lệ."},
    {"date_utc": "2026-09-14T14:18:00Z", "in_window": False, "actor": "colora",
     "event": "[Mốc neo] Page Facebook “Colora” đổi ảnh đại diện hai lần (14:11 và 14:18 UTC) — hoạt động sớm nhất khách thấy trên Page; kênh ads_meta đọc tab About của Ad Library ghi “Page created on 14 Sep 2026”.",
     "tier": "T1", "refs": ["web-10"], "url": "https://www.facebook.com/people/Colora/61594066603318/", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "colora-2026-09-14-1418-fbpage-profilepic", "boundary_flag": False, "date_basis": "ngày hiển thị trên trang (trình duyệt đặt UTC)",
     "note": "Ngày tạo Page là tham chiếu chéo từ kênh ads_meta (digest_ads_meta, T1 của họ), tôi chưa tự kiểm lại trong kênh web."},
    {"date_utc": "2026-09-08T17:53:00Z", "in_window": False, "actor": "founder",
     "event": "[Mốc neo] Page Facebook “Didi Plums Coloring” đăng reel 75 giây nhắc Colora trong chú thích (“✨ The app for coloring lovers! 🎨 Still haven’t tried Colora? 👀 …”): bài nhắc Colora gần nhất trên Page này, cách cửa sổ 34,25 ngày; trước đó 31/08 19:05Z (“THE BIGGEST Colora update EVER!”).",
     "tier": "T2", "refs": ["web-26"], "url": "https://www.facebook.com/didiplums", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "founder-2026-09-08-1753-reel", "boundary_flag": False, "date_basis": "ngày hiển thị trên trang và dấu thời gian yt-dlp (đến phút)",
     "note": "Khớp reel Instagram ig-12 cùng phút. Chưa xem khung hình của reel này trong kênh web nên giữ T2. Khách chỉ thấy danh sách bài tới 17/07/2026."},
    {"date_utc": "2026-09-26T13:34:48Z", "in_window": False, "actor": "founder",
     "event": "[Mốc neo] Page Facebook “Didi Plums Coloring” đăng reel 46 giây thông báo thử thách Didi Plums × Ohuhu #OhuhuColorAndBlend (“September 25-30 … Winners announced October 10”); 0 nhắc Colora (2.453 lượt xem theo yt-dlp, 5,7 nghìn theo thẻ Videos).",
     "tier": "T2", "refs": ["web-13"], "url": "https://www.facebook.com/reel/1789947662865484/", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-09-26-1334-reel", "boundary_flag": False, "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)", "note": "Chưa xem video; cùng phút với reel Instagram ig-10."},
    {"date_utc": "2026-09-28T16:15:09Z", "in_window": False, "actor": "founder",
     "event": "[Mốc neo] Page Facebook “Didi Plums Coloring” đăng reel 32 giây mở màn mùa Halloween bằng trang Spooky Nights (“Spooky coloring season has officially begun!”); 0 nhắc Colora (167 lượt xem theo yt-dlp, 537 theo thẻ Videos).",
     "tier": "T2", "refs": ["web-12"], "url": "https://www.facebook.com/reel/1755277005752162/", "verification": "confirmed", "colora_related": "indirect",
     "same_event_key": "founder-2026-09-28-1615-reel", "boundary_flag": False, "date_basis": "ngày đăng (dấu thời gian yt-dlp, UTC)", "note": "Chưa xem video; cùng phút với reel Instagram ig-09."},
    {"date_utc": "2026-09-26T13:27:03Z", "in_window": False, "actor": "founder",
     "event": f"[Mốc neo] Linktree của Didi (linktr.ee/didiplums) cập nhật lần cuối theo dữ liệu trang; {R['linktree']['n_links']} liên kết, link App Store “Colora: Cozy Coloring + Community App” ở vị trí thứ 2 (không UTM/ppid), không có link Google Play hay getcolora.com; #1 vẫn là thử thách Ohuhu.",
     "tier": "T2", "refs": ["web-17"], "url": "https://linktr.ee/didiplums", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "founder-2026-09-26-1327-linktree_update", "boundary_flag": False, "date_basis": "account.updatedAt do Linktree trả (UTC); đọc lại 04/11 02:20Z giống hệt",
     "note": (f"Cách cửa sổ {vn(R['linktree']['days_before_window_start'], 2)} ngày; vị trí 6 và 9 vắng (ẩn/lịch/đã xóa — không thấy). T4 (kiểm chứng): ID link App Store 552461316 nằm giữa ID của hai link tháng 01/2026 và 05/2026 → link tạo khoảng cuối tháng 03/đầu tháng 04/2026, "
              "khớp việc bản tin 30/03 (phát hành 02/04) dùng đường dẫn cũ “colora-coloring-community”; giải thích tiêu đề khác tên store hiện tại.")},
    {"date_utc": "2026-09-24", "in_window": False, "actor": "colora",
     "event": "[Mốc neo] getcolora.com: Privacy Policy và Terms of Service ghi “Effective date: February 8, 2026 / Last updated: September 24, 2026” (bên vận hành AF10 S.r.l.; IAP chỉ iOS; AppsFlyer, RevenueCat, Audience Network, AdMob, OpenAI kiểm duyệt); Cookies và DMCA ghi “Last updated: August 25, 2026”.",
     "tier": "T1", "refs": ["web-14", "web-16"], "url": "https://getcolora.com/legal/privacy", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "colora-2026-09-24-privacy_terms_label", "boundary_flag": False, "date_basis": "ngày “Last updated” do trang tự khai (không có Last-Modified/ETag)",
     "note": "Mã băm của 4 trang pháp lý giống hệt giữa 03/11 và 04/11. Nhãn ngày có thể không đổi khi sửa nhỏ. Cả hai nhãn đều trước cửa sổ (19,0 và 49,0 ngày)."},
    {"date_utc": "2026-09-02T11:43:02Z", "in_window": False, "actor": "colora",
     "event": "[Mốc neo] Tệp hoạt hình logo của trang chủ (cdn.getcolora.com/site/intro/colora-intro-alpha-v1.mov) có Last-Modified 02/09/2026 11:43:02Z (.webm 11:43:04Z), ổn định qua 3 lần đọc; cùng ngày bản tin “Colora is now on Android!” (nháp 11:51Z, phát hành 14:55Z).",
     "tier": "T2", "refs": ["web-15"], "url": "https://cdn.getcolora.com/site/intro/colora-intro-alpha-v1.mov", "verification": "confirmed", "colora_related": "yes",
     "same_event_key": "colora-2026-09-02-1143-cdn_intro_asset", "boundary_flag": False, "date_basis": "Last-Modified của tệp tĩnh (không phải của trang)",
     "note": "Sửa nhỏ của người chốt: bản thu thập ghi bản tin “11:51Z” — đó là created_at (nháp); phát hành 14:55:02Z (loader JSON). Chỉ cho biết ngày tệp được tải lên, không chứng minh trang chủ đổi cùng ngày."},
    {"date_utc": "2026-08-15T00:34:20Z", "in_window": False, "actor": "colora",
     "event": f"[Mốc neo — mục sót do kiểm chứng] Chuỗi releaseId “2026-08-15T00:34:20.109Z” (mã phiên bản dựng) nằm trong 3/{R['webapp_bundle']['chunks']} tệp mã giao diện của web app getcolora.com/app; các tệp cùng tên và trang /app/login cùng mã băm ở 03/11 11:04Z và 04/11 02:20Z → giao diện web app không được triển khai lại từ 15/08 (T2), tức không có lần triển khai giao diện nào trong 13–31/10.",
     "tier": "T2", "refs": ["web-v03"], "url": "https://getcolora.com/_next/static/chunks/1dq28cxtjrxz3.js", "verification": "missed-by-collector", "colora_related": "yes",
     "same_event_key": "colora-2026-08-15-0034-webapp_build", "boundary_flag": False, "date_basis": "mã phiên bản dựng nhúng trong tệp mã (không phải ngày ra mắt công khai)",
     "note": "Không áp cho trang chủ “/” (khác nhau theo thiết bị), dữ liệu hay phần máy chủ. Nếu có triển khai rồi quay lại đúng bản cũ thì không phát hiện được. Trả lời một phần câu hỏi mở 1 của collector: web app có từ ít nhất 15/08/2026."},
    {"date_utc": "2026-11-04", "in_window": False, "actor": "colora",
     "event": "[Mục sót do kiểm chứng] Tên miền phụ beta.getcolora.com phục vụ cùng web app (/app và /app/login cùng mã băm với getcolora.com); gốc “/” trả vỏ web app “Colora — Your coloring community” (10.643 B) chứ không phải trang chủ landing; nhật ký chứng chỉ có chứng chỉ riêng cho beta. và *.beta. từ 2026-07-10 (crt.sh), lượt cấp 2026-09-07 (certspotter).",
     "tier": "T2", "refs": ["web-v01"], "url": "https://beta.getcolora.com/", "verification": "missed-by-collector", "colora_related": "yes",
     "same_event_key": "colora-2026-11-04-beta_host", "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên (04/11/2026 02:31Z); mốc chứng chỉ từ nhật ký công khai",
     "note": "Không chứng minh thời điểm web app ra mắt; không đăng nhập; ngoài cửa sổ."},
    {"date_utc": "2026-11-04", "in_window": False, "actor": "colora",
     "event": "[Mục sót do kiểm chứng] Tên miền phụ admin.getcolora.com trả trang công khai tiêu đề “Colora Admin” (1.447 B); chỉ đọc trang gốc một lần, không dò thêm; nhật ký chứng chỉ: có chứng chỉ từ 2025-12-11 (crt.sh), 4 lượt cấp 2026-10-03 (certspotter, ngoài cửa sổ).",
     "tier": "T2", "refs": ["web-v02"], "url": "https://admin.getcolora.com/", "verification": "missed-by-collector", "colora_related": "yes",
     "same_event_key": "colora-2026-11-04-admin_host", "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên (04/11/2026 02:31Z)",
     "note": "Chỉ cho biết có bảng quản trị; không suy ra được hoạt động truyền thông."},
    {"date_utc": "2026-09-19T16:46:00Z", "in_window": False, "actor": "colora",
     "event": f"[Mục sót do kiểm chứng] Địa chỉ ảnh chia sẻ của hồ sơ @colora có tham số v = 1789836360 (= 2026-09-19T16:46:00Z), không đổi giữa 03/11 và 04/11; của @didiplums đổi từ 2026-11-02T22:40:26Z sang 2026-11-03T17:41:24Z đúng lúc người theo dõi tăng 837 → 838 (T4: v có thể là mốc cập nhật số liệu hồ sơ, chưa xác nhận).",
     "tier": "T2", "refs": ["web-v04"], "url": "https://getcolora.com/u/colora", "verification": "missed-by-collector", "colora_related": "yes",
     "same_event_key": "colora-2026-09-19-1646-og_image_v", "boundary_flag": False, "date_basis": "dấu thời gian Unix trong tham số URL do nền tảng trả",
     "note": "Số thô là T2; phần diễn giải là T4. Nếu v là mốc cập nhật thì hồ sơ @colora (3 bài, 321 người theo dõi) không đổi số liệu từ 19/09; một lần quan sát tương quan ở @didiplums chưa đủ để xác nhận."},
    {"date_utc": "2026-11-03", "in_window": False, "actor": "founder",
     "event": "[Mục sót do kiểm chứng] checkout.didiplums.com là trang “Coming soon | Didi Plums” (Fourthwall, “Join our mailing list”, trang mật khẩu): cửa hàng của người sáng lập đang chuẩn bị, chưa mở; không nhắc Colora; có chứng chỉ từ 2026-02-06.",
     "tier": "T2", "refs": ["web-v05"], "url": "https://checkout.didiplums.com/password", "verification": "missed-by-collector", "colora_related": "no",
     "same_event_key": "founder-2026-11-03-checkout_comingsoon", "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên (03/11/2026 10:43Z)",
     "note": "Bổ sung cho khẳng định vắng “không thấy cửa hàng mới”; không đăng ký email."},
    {"date_utc": "2026-11-03", "in_window": False, "actor": "colora",
     "event": "[Mục sót do kiểm chứng] Tên miền liên kết AppsFlyer OneLink colora.onelink.me phân giải (4 địa chỉ); không biết đường dẫn nào đang dùng hay có dùng trong cửa sổ; Privacy Policy nêu AppsFlyer cho iOS.",
     "tier": "T2", "refs": ["web-v06"], "url": "https://colora.onelink.me/", "verification": "missed-by-collector", "colora_related": "yes",
     "same_event_key": "colora-2026-11-03-onelink_domain", "boundary_flag": False, "date_basis": "ngày quan sát đầu tiên (03/11/2026 10:43Z)",
     "note": "Không liệt kê được link con; không có bằng chứng về chiến dịch."},
]
assert sum(1 for t in timeline if t["in_window"]) == 4 and len(timeline) == 18 + 4

# ------------------------------------------------------------------ findings (≤ 8)
findings = [
    {"claim": ("Trong 13–31/10/2026 (UTC) hệ Facebook của Colora có đúng 4 bài: 1 reel của Page “Colora” (21/10 16:25Z) và 3 reel của Page “Didi Plums Coloring” (14/10 21:13Z, 21/10 20:39Z, 31/10 18:42Z); "
               "chỉ 1/4 bài nhắc và hiển thị Colora."),
     "evidence": ("Liệt kê bằng 3 đường độc lập: luồng bài khách của hai Page (trình duyệt không đăng nhập), bản nhúng chính thức của Facebook (Page Plugin: Colora trả 5 mục, mới nhất 21/10; Didi không trả bài) và tab Videos (Colora 3 video, Didi liệt kê đúng 3 video trong cửa sổ); "
                  "yt-dlp đọc metadata 8 reel. T1: người kiểm chứng xem 182 khung 1 giây (25 + 75 + 41 + 41) và người chốt mở xem 4 bảng khung (25 + 38 + 21 + 20 ô) cùng khung đầu/cuối của reel 31/10: reel Colora có giao diện app; 3 reel Didi không có giao diện hay logo Colora. "
                  "Chú thích (T2) của 3 reel Didi không chứa “Colora”; whisper không ra lời thoại."),
     "tier": "T1 (nội dung) / T2 (liệt kê)", "confidence": "cao",
     "alternative_explanations": "Story, bài ẩn/giới hạn khu vực, bài đã xóa không thấy được qua tài khoản khách; chữ phủ dưới 1 giây có thể sót; riêng Page Didi chỉ có 2 đường (luồng bài + tab Videos) vì Page Plugin không trả bài.",
     "data_needed": "Story của hai Page ngày 13–31/10 (cần đăng nhập — không có đường công khai); tab Reels của Page Colora (trả 404 cho khách).",
     "refs": ["web-01", "web-02", "web-03", "web-04", "web-10"]},
    {"claim": (f"Reel 25 giây của Page “Colora” (21/10 16:25Z) là cảnh quay camera một iPad với Apple Pencil, KHÔNG phải ghi màn hình: hook “POV: you finally found a coloring app that doesn’t stress you out.”, mở app từ màn hình chính, vào “Premium pages”, tô “Pumpkin Spice Latte”; "
               f"không lời thoại, không CTA/link/badge cửa hàng. Quy mô rất nhỏ: {RW['web-02']['views_ytdlp_0411']} lượt xem theo yt-dlp ({CARD['web-02']['0411']} theo thẻ Videos), 1 reaction, 1 bình luận ở 04/11 (tuổi {A['web-02']} ngày), trên Page 9 người theo dõi."),
     "evidence": (f"T1: 25 khung 1 giây, bảng khung 1 giây của người kiểm chứng và bảng khung của người chốt: giây 0–1 màn hình chính iPad có biểu tượng Colora, bút chạm vào; giây 2 lưới thư viện “Premium pages”; giây 3–24 tô cốc đồ uống có bí ngô, lá phong, que quế rồi tô nền xanh lá; giây 19 bánh xe màu; "
                  f"khung đầu/cuối thấy giá bút marker phía sau; chữ phủ giây 0–2 (cụm “a coloring app” màu cam); không end-card. T2: chú thích “…Bringing this autumn scene to life in COLORA, one color at a time. Would you swap a few minutes of scrolling for this? ✨ #colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring” khớp nguyên văn chú thích reel Instagram cùng phút (kênh ig, 25 giây). "
                  f"Số: yt-dlp 105 (03/11) → {RW['web-02']['views_ytdlp_0411']} (04/11); thẻ Videos {CARD['web-02']['0411']} (04/11); bản nhúng 1/1/0 (reaction/bình luận/chia sẻ)."),
     "tier": "T1 (nội dung) / T2 (số)", "confidence": "cao về nội dung; thấp về so sánh số giữa nền tảng",
     "alternative_explanations": (f"Hai cách đếm lượt xem Facebook chênh ×{vn(R['card_over_ytdlp_ratio_range'][0], 1)}–×{vn(R['card_over_ytdlp_ratio_range'][1], 1)} (yt-dlp so với thẻ Videos) — chưa biết cách nào gần số người xem thật. Reel Instagram cùng nội dung có 12.763 lượt xem ở 03/11 (kênh ig, Graph; có thể là số gộp hai tài khoản): bản Facebook bằng {vn(ratio_a, 2)}%–{vn(ratio_b, 2)}% con số đó; "
                                  "chênh lệch có thể do quy mô Page (9 người theo dõi so với 1.007 của @colora_app) hoặc do cách phân phối — chưa tách được. “Đăng chéo” từ Instagram là suy luận từ trùng phút/hook/chú thích."),
     "data_needed": "Lượt xem và reach của reel theo nền tảng và tài khoản (Insights của chủ Page); định nghĩa của hai con số lượt xem Facebook (Trợ giúp Meta).",
     "refs": ["web-02"]},
    {"claim": (f"Bản tin của Didi không có số nào trong cửa sổ: số mới nhất phát hành 01/10 21:02:04Z (cách cửa sổ {vn(NL['after_last_issue_to_window_start_days'])} ngày) và tới 04/11 02:20Z vẫn chưa có số kế tiếp ({vn(NL['silent_days_to_0411_0220Z'])} ngày); {NL['n_issues']}/{NL['n_issues']} số khớp giữa các đường liệt kê. "
               f"Khoảng im này nằm trong nhịp lịch sử: trung vị khoảng cách giữa hai số {vn(NL['median_gap_days_all'])} ngày, nhưng {vn(NL['empty_19d_windows_since_2025'][2])}% cửa sổ 19 ngày trượt từ 01/2025 ({vn(NL['empty_19d_windows_2026'][2])}% trong 2026) không có số nào và {NL['n_gaps_ge_silent_run']}/{NL['n_gaps']} khoảng cách dài bằng hoặc hơn đợt im hiện tại. "
               f"Số 01/10 là lần gần nhất nhắc Colora; từ 13/03/2026 có {NM['issues_with_colora']}/{NM['issues_counted']} số nhắc Colora ({vn(NM['share_pct'])}%), từ 01/09 có {NM['since_0109_with_colora']}/{NM['since_0109_issues']} số."),
     "evidence": ("T2: 4 đường liệt kê — sitemap (57 URL, 54 bài, lastmod bài mới nhất 01/10), 5 trang archive (12+12+12+12+6 = 54 bài duy nhất; trang 6 rỗng), trang chủ/ /posts (12 bài đầu), loader JSON của archive (54 bài, 54/54 “published”, đối tượng “free”); đọc lại 04/11 02:20Z vẫn 54 bài; đoán đường dẫn số tháng 11 và “Winter Cuties” chuyển về trang chủ như đối chứng; không có RSS công khai. "
                  "Ngày dùng là ngày phát hành (override_scheduled_at, 54/54 số có), không phải created_at. T1: toàn văn 7 số và ảnh trang số 01/10; 15 số từ 13/03 đếm lại số lần nhắc “Colora” (tổng 28 lần trong 6 số)."),
     "tier": "T2 (liệt kê) / T1 (nội dung số 01/10)", "confidence": "cao cho “không có số trên web trong cửa sổ”; trung bình cho “không gửi số nào”",
     "alternative_explanations": "Số chỉ gửi email, nháp, lên lịch hoặc trả phí (0/54 trả phí) không thấy được; mẫu 15 số cho tỷ lệ 40,0% còn báo cáo nền đếm 6/54 (11,1%) trên toàn kho — hai mẫu số khác nhau, cùng tử số 6, 39 số trước 13/03 không đếm lại lần này; nhịp “free page” không đều theo tháng (06/2026 không có số nào).",
     "data_needed": "Hộp thư người đăng ký (cần email của team vào form — ngoài luật hiện tại); đọc lặp sau 04/11 để biết ngày số “November’s free page” và việc khối Colora có lặp lại không.",
     "refs": ["web-05", "web-06", "web-07"]},
    {"claim": (f"Không có tín hiệu nào cho thấy getcolora.com đổi trong cửa sổ, nhưng không chứng minh được “không đổi”: nhãn ngày tự khai mới nhất 24/09 (Privacy/Terms) và 25/08 (Cookies/DMCA); {R['getcolora_hash']['distinct_urls']} địa chỉ cộng bản iPhone của trang chủ giữ nguyên mã băm giữa 03/11 và 04/11 ({R['getcolora_hash']['same_as_0311']}/{R['getcolora_hash']['comparisons']} phép so khớp); "
               "mã dựng giao diện web app là 15/08/2026 (59 ngày trước cửa sổ) nên giao diện web app không triển khai lại trong cửa sổ (T2); nhật ký chứng chỉ chỉ có 4 lượt cấp ngày 31/10 11:14–11:36Z cùng bộ tên đã cấp 02/09 (cách 59,0 ngày: dạng gia hạn). Không có bản lưu quá khứ trước 03/11 để so nội dung."),
     "evidence": (f"T1/T2: {R['getcolora_paths']['attempts']} lượt thử đường dẫn ({R['getcolora_paths']['distinct_paths']} đường khác nhau): {R['getcolora_paths']['status_200']} trả 200, {R['getcolora_paths']['status_404']} trả 404; crawl 2 tầng chỉ 6 trang HTML; trang chủ trả bản khác nhau theo thiết bị (iPhone 11.888 B so với 13.024 B). "
                  "Kho lưu trữ Wayback (CDX tiền tố) chỉ có 3 bản lưu 02/05 và 07/05/2026 (2 trang /u/<người dùng thường> và 1 ảnh chia sẻ); availability 20/10 trống; archive.today, Common Crawl, urlscan.io không có bản nào. T3: nhật ký chứng chỉ (crt.sh 69 dòng, certspotter 24 dòng) chỉ là ngày cấp chứng chỉ bảo mật, không cho biết nội dung đổi."),
     "tier": "T1 / T2 (T3 cho nhật ký chứng chỉ)", "confidence": "trung bình-thấp cho “không đổi trong cửa sổ”; cao cho “không có nền so sánh”",
     "alternative_explanations": "Trang chủ chạy theo thiết bị và có thể đổi mà không để lại mã dựng hay nhãn ngày; nhãn “Last updated” không đổi khi sửa nhỏ; thay đổi rồi hoàn lại không thấy; hai lần đọc cách nhau chỉ ~16 giờ (03/11 → 04/11) nên không bao phủ 13–31/10.",
     "data_needed": "Bản lưu định kỳ của getcolora.com trong 13–31/10 (kho lưu trữ công khai không có); lịch sử triển khai của chủ web; đọc lặp theo lịch từ nay để dựng chuỗi (không hồi tố).",
     "refs": ["web-14", "web-16", "web-21", "web-22", "web-28", "web-v03"]},
    {"claim": ("getcolora.com có web app (/app, đăng nhập Google/Apple/email) và trang chia sẻ công khai /u/<tên> từ trước cửa sổ — đây là bề mặt MỚI VỚI cuộc kiểm tra, không phải mới trong thời gian: mã dựng 15/08/2026, chứng chỉ riêng cho beta.getcolora.com từ 10/07/2026 và admin.getcolora.com từ 11/12/2025 (T3), Wayback có 3 bản /u/ tháng 05/2026, ảnh đại diện của @colora trong app có Last-Modified 24/03/2026 (T2). "
               "Tài khoản chính thức @colora (“Your coloring world”) 3 bài, 321 người theo dõi (03/11 và 04/11 không đổi); @didiplums 13 bài, 837 → 838 người theo dõi. Web app chưa được giới thiệu ở nơi nào kiểm được: trang chủ không link tới /app, Terms/Cookies không nhắc web app, 0/24 ghi chú phiên bản iOS nhắc web."),
     "evidence": ("T1: ảnh trang đăng nhập đã xem — “WELCOME BACK / Continue your coloring story”, “YOUR COLORING COMMUNITY / Your colors, wherever you are.”, “The community you know from Colora, adapted for a focused desktop canvas and a familiar mobile experience.”, 3 ý “Share every finished page / Color together with Buddy / Build your next palette”, mockup điện thoại có bài của “didiplums” (tick xanh) “My favorite pages from last month”. "
                  "/app/feed, /app/challenges, /app/u/colora đều chuyển về đăng nhập (T2). Trang chia sẻ /u/<tên> có nút “Continue on web / Get the Colora app”. Nạp mã AdSense (ca-pub) trong cấu hình giao diện. Kiểm tra văn bản pháp lý (verifier): “web app” 0 lần trong Terms và Cookies (Privacy chỉ có 1 lần “web application security” của nhà cung cấp Cloudflare, không nói về web app của Colora); Cookies ghi “The Colora iOS app does not use browser cookies”."),
     "tier": "T1 (trang đăng nhập) / T2 (ngày) / T3 (nhật ký chứng chỉ)", "confidence": "cao cho sự tồn tại; thấp cho ngày ra mắt công khai",
     "alternative_explanations": "Web app có thể vẫn ở dạng beta (host “beta.” phục vụ cùng nội dung); mã dựng 15/08 là bản dựng giao diện cuối cùng chứ không phải ngày ra mắt; ảnh đại diện 24/03 cho biết tài khoản trong app tồn tại từ ít nhất ngày đó, không cho biết web app.",
     "data_needed": "Ngày ra mắt hoặc thông báo công khai của web app (không có ở bản tin, ghi chú phiên bản iOS, website); danh sách 3 bài của @colora (cần đăng nhập hoặc ID bài /p/<id>).",
     "refs": ["web-23", "web-24", "web-v01", "web-v02", "web-v03", "web-v04"]},
    {"claim": (f"Người sáng lập vẫn là đường truyền thông tự nhiên chính (Page Didi {vi(FD['followers_0411'])} người theo dõi, gấp {vi(int(FD['followers_ratio_didi_over_colora']))} lần Page Colora), nhưng trong cửa sổ không bài công khai nào của Didi trên Facebook, Linktree, bản tin hay didiplums.com nhắc Colora: 0/3 reel; bài nhắc Colora gần nhất trên Page này là 08/09 17:53Z ({vn(R['didi_last_colora_mention_fb']['days_before_window_start'], 2)} ngày trước cửa sổ); "
               f"Linktree không đổi từ 26/09 13:27:03Z (Colora ở link thứ 2, không UTM); didiplums.com 0 nhắc Colora trên mọi trang tải lại và sơ đồ trang tự khai 0/{SMD['with_lastmod']} lastmod trong cửa sổ (mới nhất 15/09/2026 17:06Z). Nội dung của Didi trong cửa sổ xoay quanh Ohuhu (quà tặng + mã DIDIPLUMS10; thử thách #OhuhuColorAndBlend hết hạn nộp 10/10) và sách giấy Spooky Nights (2/3 reel, “available on Amazon”)."),
     "evidence": (f"T1: 3 reel đã xem; T2: chú thích, Linktree (updatedAt 26/09 13:27:03Z, đọc lại 04/11 02:20Z giống hệt, 13 link, vị trí 6 và 9 vắng), sitemap didiplums.com {R['didiplums_com']['crawl_urls']} URL ({R['didiplums_com']['status_200']} trả 200); verifier tải lại 58 URL: 0 trùng khớp nguyên từ “Colora” (trang /ohuhu chỉ khớp chuỗi trong hashtag OhuhuColorAndBlend). "
                  f"Người chốt đọc thêm sơ đồ trang didiplums.com (T2): {SMD['urls']} URL, {SMD['with_lastmod']} có lastmod ({SMD['dates']['2026-09-15']} ngày 15/09/2026, {SMD['dates']['2026-08-24']} ngày 24/08/2026, {SMD['dates']['2025-12-30']} ngày 30/12/2025), mới nhất 2026-09-15T17:06:28Z (sau bản tin Spooky Nights 16:52Z cùng ngày), 0 trong cửa sổ; lastmod có thể là mốc dựng lại chứ không phải mốc sửa nội dung. "
                  "Tham chiếu chéo: kênh ig ghi 0/3 bài Instagram của @didiplums nhắc Colora trong cửa sổ."),
     "tier": "T1 / T2", "confidence": "cao cho sự kiện; “ý nghĩa” chỉ là T4",
     "alternative_explanations": "Chú thích 08/09 ghi “link in bio and in my stories”: Story (không thấy được) có thể là đường chính; email chỉ-gửi-thư; TikTok/YouTube/Instagram có dòng thời gian riêng (kênh tt_yt, ig).",
     "data_needed": "Story/Highlight của Didi 13–31/10; số bản tin gửi riêng bằng email (cần đăng ký — ngoài luật).",
     "refs": ["web-01", "web-03", "web-04", "web-17", "web-18", "web-26", "web-30"]},
    {"claim": (f"Page Facebook “Colora” hiển thị {FC['talking_about_0311_1105Z']} “talking about this” (03/11 09:00Z và 11:05Z) rồi {FC['talking_about_0411_0222Z']} (04/11 02:22Z): +{FC['delta']} (+{vn(FC['delta_pct'])}%) trong {vn(FC['hours_between_reads'])} giờ giữa hai lần đọc, trên 9 người theo dõi (không đổi) và chỉ 3 tương tác nhìn thấy được dưới 3 reel của Page (2 reaction + 1 bình luận). "
               "Phù hợp với giả thuyết (T4) rằng phần lớn tương tác nằm ở bài quảng cáo chạy từ Page này, không ở bài công khai trên Page."),
     "evidence": (f"T2: og:description và trang Page đọc 3 lần ({FC['times']['probe']}, {FC['times']['pw']}, {FC['times']['pw04']}); bản nhúng chính thức 04/11 02:28Z: reel 21/10 1/1/0, reel 29/09 0/0/0, reel 24/09 1/0/0, hai mục đổi ảnh đại diện 0/0/0. Chỉ số theo nguồn bên thứ ba cũ (T3, ~2011, chưa có định nghĩa hiện hành của Meta): số người khác nhau tạo “story” về Page trong 7 ngày gần nhất (thích Page, thích/bình luận/chia sẻ bài, check-in…) [https://www.klipfolio.com/kpis/social-media/facebook-people-talking-about-this-metric ; https://www.practicalecommerce.com/25-helpful-facebook-insights-definitions ; https://www.adweek.com/performance-marketing/people-talking-about-this-defined/]; "
                  f"Page Didi cùng lúc: {FD['talking_about_0311']} → {FD['talking_about_0411']} “talking about this” trên {vi(FD['followers_0411'])} người theo dõi. Tham chiếu chéo (kênh ads_meta, T1 của họ): 51 mã quảng cáo dưới Page “Colora” (31 Active, 20 Inactive) ở 03/11, Page tạo 14/09/2026."),
     "tier": "T2 (số) / T4 (nguyên nhân)", "confidence": "thấp-trung bình",
     "alternative_explanations": "(a) Tương tác trên bài quảng cáo chạy dưới Page (không nằm trên dòng thời gian của Page) — phù hợp nhưng chưa kiểm; (b) chỉ số là cửa sổ 7 ngày trượt nên tăng/giảm theo nấc và có độ trễ (hai lần đọc 03/11 cách 2,1 giờ cùng ra 358); (c) chỉ số có thể đếm hành động khác ngoài thích/bình luận/chia sẻ; (d) định nghĩa hiện hành của Meta chưa kiểm.",
     "data_needed": "Chuỗi theo ngày của “talking about this” và tương tác theo bài quảng cáo (Page Insights hoặc Ads Manager của chủ Page; Ad Library không công bố tương tác); đọc lặp theo giờ từ nay để dựng chuỗi (không hồi tố).",
     "refs": ["web-25", "web-26"]},
    {"claim": ("Link App Store của khối Colora trong bản tin 01/10 dẫn tới một Custom Product Page (CPP, trang App Store tùy chỉnh theo nguồn truy cập; mã ppid) khác trang mặc định: 8 màn ảnh thay vì 10, 3 màn đầu giống nhau; các màn 4–8 của CPP nhấn “Drawn by real artists, not AI.”, “Blend like real alcohol markers.”, “Color the books and pages you already own.”, “On iPad too, with Apple Pencil.”, “Share it with people who get it.”. "
               "Dòng mở đầu mô tả cũng khác (CPP: “Your creative time, anywhere you need it. Pick a cozy page and the day goes quiet. A new page to color every day, drawn by a real artist.” — mặc định: “New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan.”). "
               "Trong 15 số từ 13/03/2026, chỉ số 01/10 dùng link có ppid."),
     "evidence": ("T1: người chốt đã mở xem cả hai bảng ảnh (CPP 8 màn; mặc định 10 màn: các màn 4–10 nói về chia sẻ, “Find color people to follow”, “Have more fun with buddies”, “Jump into monthly prompts”, “Build a palette in seconds”, “Pick every shade by hand”, “Save palettes worth keeping”). T2: mô tả đọc từ mã trang (cả hai trang cùng chữ pháp lý gói thuê bao; “7-day” 0 lần ở đầu mô tả CPP). "
                  "Link trong bản tin: https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681?ppid=… kèm utm_source=didiplums.beehiiv.com, utm_medium=referral, utm_campaign=your-october-s-free-page-is-finally-here."),
     "tier": "T1 (ảnh) / T2 (mô tả)", "confidence": "cao cho khác biệt đọc 03/11; thấp cho “đúng là trang phục vụ lúc gửi bản tin 01/10”",
     "alternative_explanations": "CPP có thể đã được sửa sau 01/10 (đọc 03/11); phần store thuộc kênh ios; con số “6/20 màn khác nhau” của collector không tái lập được nên không dùng.",
     "data_needed": "Lịch sử nội dung CPP theo ngày (App Store Connect của chủ app; Wayback không có bản ppid); số lượt xem/cài của CPP (không công khai).",
     "refs": ["web-05", "web-27"]},
]
assert len(findings) == 8

# ------------------------------------------------------------------ vs_baseline
vs_baseline = [
    {"status": "MỚI (1 bài)", "what": "Page Facebook “Colora”",
     "before": "15/10 (báo cáo nền): “Page ‘Colora’ (2 bài, trùng caption IG) kiêm trang nhà quảng cáo”; không đọc được số người theo dõi.",
     "now": f"03–04/11: 3 reel (thêm 21/10 16:25Z sau {vn(R['fb_colora_reel_gaps_days']['29/09->21/10'], 1)} ngày im); 9 người theo dõi; 358 → 406 “talking about this”; không bài mới từ 21/10 tới 04/11 02:28Z ({vn(R['fb_colora_reel_gaps_days']['21/10->04/11 read'], 1)} ngày).",
     "tier": "T1/T2", "note": "Reel mới là cảnh quay camera iPad + Apple Pencil, cùng khuôn với 24/09 và 29/09; đăng chéo reel Instagram cùng phút (T4)."},
    {"status": "DỪNG (không số mới sau 01/10)", "what": "Bản tin Didi (beehiiv)",
     "before": "6/54 số nhắc Colora; số mới nhất 01/10 (khối quảng bá chéo cố định ở 10/09 và 01/10).",
     "now": f"0 số trong cửa sổ; không số mới sau 01/10 tới 04/11 02:20Z ({vn(NL['silent_days_to_0411_0220Z'])} ngày); số “November’s free page” chưa có.",
     "tier": "T2", "note": f"Im lặng nằm trong nhịp lịch sử (trung vị {vn(NL['median_gap_days_all'])} ngày; {NL['n_gaps_ge_silent_run']}/{NL['n_gaps']} khoảng ≥ {vn(NL['silent_days_to_0411_0220Z'])} ngày)."},
    {"status": "MỚI (phát hiện, không phải hành động mới)", "what": "Đích link App Store trong bản tin 01/10",
     "before": "Báo cáo nền mô tả “nút App Store” trong khối 01/10 (không ghi ppid); 01/09, 02/09, 10/09 dùng link mặc định (id6755427681); 30/03 dùng đường dẫn cũ “colora-coloring-community”; 13/03 TestFlight.",
     "now": "01/10: link có ppid → CPP 8 màn (mặc định 10 màn); mở đầu mô tả khác; 3 màn đầu giống nhau.",
     "tier": "T1", "note": "Đọc 03/11; chưa biết CPP có đổi sau 01/10 không."},
    {"status": "MỚI VỚI KIỂM TRA (không mới trong thời gian)", "what": "Web app và trang chia sẻ công khai",
     "before": "Nền 15–17/10: web = trang chủ 1 màn hình + form email; không kiểm /app.",
     "now": "/app → đăng nhập; mã dựng 15/08; beta.getcolora.com phục vụ cùng nội dung; admin.getcolora.com “Colora Admin”; @colora 3 bài/321; @didiplums 13 bài/838.",
     "tier": "T1/T2", "note": "Chưa biết ngày ra mắt công khai; chưa có thông báo công khai."},
    {"status": "LẶP LẠI (cấu trúc) + MỚI (bản iPhone)", "what": "Trang chủ getcolora.com",
     "before": "“getcolora.com 1 màn hình + form email”; nền 17/10: “Notify Me” + 2 link store (nền không có mã băm).",
     "now": "Vẫn 1 màn hình: logo, 2 badge store, “Get Colora updates by email” + “Notify Me”, chân trang 3 link; khi giả lập iPhone, trang trả bản rút gọn (chỉ App Store, không form).",
     "tier": "T1", "note": "Không có mã băm nền → không chứng minh “không đổi”; bản iPhone là phát hiện mới."},
    {"status": "LẶP LẠI", "what": "Didi không nhắc Colora trong bài công khai",
     "before": "Báo cáo nền: 0/5 bài Instagram của Didi từ 09/09 nhắc Colora.",
     "now": "Facebook: 0/3 reel trong cửa sổ; bài nhắc gần nhất 08/09 17:53Z; Linktree không đổi từ 26/09 (Colora ở link thứ 2).",
     "tier": "T1/T2", "note": "Story và email chỉ-gửi-thư chưa kiểm được."},
    {"status": "DỪNG (kỳ nhận bài) / MỚI (quà tặng)", "what": "Hoạt động Ohuhu của Didi",
     "before": "Didi × Ohuhu #OhuhuColorAndBlend 26/09–10/10, không gắn Colora.",
     "now": "Kỳ nhận bài hết; 14/10 reel mở hộp Advent Calendar (quà tặng, mã DIDIPLUMS10); trang didiplums.com/ohuhu vẫn mở với “Enter by October 10” ở 03/11; không nhắc Colora.",
     "tier": "T1/T2", "note": "Hạn nộp 30/09 (bản tin, reel) mâu thuẫn 10/10 (trang web)."},
    {"status": "CHƯA XẢY RA", "what": "Sách mới “Winter Cuties”",
     "before": "01/10: “I’m getting ready to publish my next coloring book Winter Cuties” + bình chọn 3 bìa.",
     "now": "Tới 03/11 chưa thấy trên Amazon (19–21 mã sản phẩm, 0 Winter Cuties), didiplums.com/paperbacks (404), Linktree hay bản tin; checkout.didiplums.com là “Coming soon”.",
     "tier": "T2", "note": "Amazon trả 503/429 ngày 04/11 nên dùng bản đọc 03/11."},
    {"status": "LÀM RÕ MỘT PHẦN", "what": "Kênh riêng khác của Colora",
     "before": "TikTok/YouTube/X/Pinterest/Reddit/LinkedIn của app: không phân biệt được “không tồn tại” với “bị chặn” (hệ thống chống bot trả cùng một trang cho cả tên tài khoản bịa).",
     "now": "Pinterest (RSS có đối chứng dương): @getcolora, @colora_app không tồn tại; Reddit (kho lưu trữ): không có; LinkedIn: 3/4 địa chỉ trang công ty 404 như đối chứng (af10-srl trả 429); Mastodon: 404 như đối chứng; Bluesky: tài khoản khác; X @getcolora: có thật nhưng 0 bài, website “getcolora.app” (không phân giải) — chưa xác minh; Threads: vẫn mù.",
     "tier": "T2", "note": "TikTok/YouTube thuộc kênh tt_yt."},
    {"status": "MỚI (cách đọc)", "what": "Linktree của Didi",
     "before": "15/10: “linktr.ee không vào được”.",
     "now": f"Đọc được dữ liệu trang: cập nhật lần cuối 26/09 13:27:03Z ({vn(R['linktree']['days_before_window_start'], 1)} ngày trước cửa sổ), {R['linktree']['n_links']} link, App Store (không UTM) ở vị trí 2, không có Google Play/getcolora.com.",
     "tier": "T2", "note": "Không có bản lưu trước để so."},
    {"status": "CẦN KIỂM Ở KÊNH ios", "what": "Danh sách gói mua trong app (IAP) hiển thị trên trang App Store US",
     "before": "17/10: 3 gói Premium + 7 gói 5,99 USD (Spooky Nights, Spooky Days, Cozy Hygge, Fall Cuties, Cozy Shops, Family Moments, Fluffy Hygge).",
     "now": "03/11: 3 gói Premium + 7 gói (Spooky Nights, Spooky Days, Fall Cuties, Cozy Hygge, Fluffy Tales, Fluffy Hygge, Fluffy Times Vol. 2): không hiển thị Cozy Shops, Family Moments; thêm Fluffy Tales, Fluffy Times Vol. 2.",
     "tier": "T2", "note": "Trang store có thể chỉ hiển thị một phần danh mục — chưa phải bằng chứng thêm/bớt gói; thuộc kênh ios, tôi chỉ ghi lại."},
]

# ------------------------------------------------------------------ verified_absences (11/11 holds=true)
verified_absences = [
    {"claim": "Bản tin Didi Plums không có số nào trong 13–31/10/2026 (số mới nhất phát hành 01/10/2026 21:02:04Z) và không số nào sau 01/10 nhắc Colora.",
     "proof": "Liệt kê bằng 4 cách: sitemap beehiiv (57 URL, 54 bài, lastmod bài mới nhất 01/10), 5 trang archive (12+12+12+12+6 = 54 bài duy nhất; trang 6 rỗng), trang chủ và /posts (12 bài đầu), loader JSON của archive (54 bài, 54/54 published, free; created_at mới nhất 01/10 20:33:07Z, phát hành 21:02:04Z); đọc lại 04/11 02:20Z vẫn 54 bài; đoán đường dẫn số tháng 11 và “Winter Cuties” chuyển về trang chủ như đối chứng; không có RSS công khai. Có thể sót: số chỉ gửi email, nháp, lên lịch, số đăng sau 04/11 02:20Z."},
    {"claim": "Không kết luận được getcolora.com “đổi” hay “không đổi” trong cửa sổ; không trang nào tự ghi ngày cập nhật nằm trong cửa sổ.",
     "proof": "Nhãn ngày: Privacy/Terms 24/09, Cookies/DMCA 25/08; HTML không có Last-Modified/ETag; tệp tĩnh 02/09. Bản lưu: Wayback CDX tiền tố chỉ 3 bản (02/05, 07/05/2026: 2 trang /u/ và 1 ảnh chia sẻ), 0 bản trang chủ/Support/legal/app, availability 20/10 trống, CDX domain “Internet Archive: Temporarily Offline”, archive.today “No results”, Common Crawl “No Captures”/504, urlscan.io 0 lượt quét. Có thêm: 12 địa chỉ + bản iPhone giống hệt mã băm giữa 03/11 và 04/11; mã dựng web app 15/08; chứng chỉ chỉ là gia hạn. Nền 17/10 chỉ mô tả bằng chữ."},
    {"claim": "getcolora.com không có blog, press, changelog, community, challenge, events, FAQ, help, about, news, download riêng (ngoài /support và /legal/*).",
     "proof": f"{R['getcolora_paths']['attempts']} lượt thử ({R['getcolora_paths']['distinct_paths']} đường khác nhau): {R['getcolora_paths']['status_200']} trả 200, {R['getcolora_paths']['status_404']} trả 404 (162 thân 9 byte giống đường đối chứng); verifier chạy lại 60 đường; crawl 2 tầng chỉ 6 trang HTML; chứng chỉ chỉ có admin., beta., cdn., www.; DNS blog., help., press., community., news., status. không có bản ghi. Có thể sót: đường không đoán được; mục sau đăng nhập. Ngoài khẳng định nhưng tồn tại: /app, /u/<tên>, beta., admin."},
    {"claim": "Website và Support của Colora không liên kết tới mạng xã hội/cộng đồng nào.",
     "proof": "8 trang (landing, support, 4 pháp lý, /app/login, /u/colora): liên kết ngoài chỉ Fathom, Cloudflare Insights, Apple, Google Play, copyright.gov, AdSense; Support chỉ có email hỗ trợ. beta.getcolora.com phục vụ cùng web app nên không có đường khác. Liên kết một chiều: IG @colora_app trỏ về getcolora.com (kênh ig). Có thể sót: liên kết trong app."},
    {"claim": "didiplums.com (website người sáng lập) không nhắc Colora ở trang nào.",
     "proof": f"Sitemap {R['didiplums_com']['crawl_urls']} URL ({R['didiplums_com']['status_200']} trả 200, {R['didiplums_com']['status_404']} URL đoán trả 404); verifier tải lại 58 URL: 0 trùng khớp nguyên từ “Colora”; /ohuhu chỉ khớp chuỗi trong hashtag OhuhuColorAndBlend (26 lần không ranh giới từ, 0 nguyên từ); colors., newsletter., community., 20pages., fluffytimes. 0 lần. Sơ đồ trang tự khai: 47/58 URL có lastmod, mới nhất 2026-09-15T17:06:28Z, 0 lastmod trong cửa sổ (người chốt đọc thêm; T2). Có thể sót: nội dung nạp bằng JS sau tương tác; trang ngoài sitemap; lastmod có thể là mốc dựng lại."},
    {"claim": "Không reel nào của Page Facebook “Didi Plums Coloring” trong cửa sổ nhắc Colora (chú thích hay hình).",
     "proof": "3 reel (14/10, 21/10, 31/10): chú thích đầy đủ không chứa “Colora”; xem 182 khung 1 giây (25 + 75 + 41 + 41, người kiểm chứng) và 4 bảng khung + khung đầu/cuối reel 31/10 (người chốt): không giao diện/logo Colora; whisper không lời. Tab Videos (03/11 10:23Z và 04/11 02:23Z) liệt kê đúng 3 video trong cửa sổ. Bài nhắc Colora gần nhất: 08/09 17:53Z và 31/08 19:05Z. Có thể sót: chữ phủ dưới 1 giây, Story, bài ẩn."},
    {"claim": "Page Facebook “Colora” chỉ có 1 bài trong cửa sổ (reel 21/10).",
     "proof": "3 đường cùng kết quả: luồng bài khách (5 mục), bản nhúng chính thức 04/11 02:28Z (5 mục: reel 21/10, 29/09, 24/09 và 2 mục đổi ảnh đại diện 14/09) và tab Videos (3 video: 21/10, 29/09, 24/09). Có thể sót: bài/reel ẩn với khách; tab Reels trả 404."},
    {"claim": "Link-in-bio Linktree của Didi không đổi trong cửa sổ.",
     "proof": f"account.updatedAt = 2026-09-26T13:27:03Z (trước cửa sổ {vn(R['linktree']['days_before_window_start'], 2)} ngày); đọc lại 04/11 02:20Z: cùng {R['linktree']['n_links']} link; ID link lớn nhất 600524613 (Ohuhu, khoảng 25/09) nên không có link tạo mới sau đó. Có thể sót: sửa link cũ không đổi ID và updatedAt có thể không đổi; vị trí 6 và 9 vắng."},
    {"claim": "Không thấy kênh chính thức riêng của Colora trên Threads, X, Pinterest, Reddit, Discord, LinkedIn, Bluesky, Mastodon (X @getcolora chưa xác minh; Threads chưa kiểm được).",
     "proof": "X @getcolora: 0 bài, 0 đang theo dõi, 0 người theo dõi, “Joined August 2025”, ô website “getcolora.app” (không phân giải) → chưa có dấu hiệu thuộc Colora; x.com/colora_app là tài khoản khác. Pinterest: RSS có đối chứng dương (200, 22.552 B) và 404 “User not found” cho didiplums, getcolora, colora_app. Bluesky colora.bsky.social tạo 04/2024, 0 người theo dõi (khác). Reddit (Arctic Shift còn mới: bài r/Ohuhu 03/11 06:20Z): không có r/coloraapp, r/getcolora. LinkedIn: 3/4 địa chỉ trang công ty (colora-app, getcolora, af10) trả 404 giống đối chứng (cùng 319.687 B), địa chỉ af10-srl trả HTTP 429 nên không phân biệt được (người chốt tính lại từ social_probe.json; bản thu thập và kiểm chứng đều ghi “4 địa chỉ đều 404”); Mastodon: 404 như đối chứng. Discord: không có link nào trong website/Support/store/Linktree/bản tin. Threads: điểm mù (HTTP trả cùng trang cho handle thật và giả)."},
    {"claim": "Tài khoản Reddit của người sáng lập (didiplums) không có bài mới trong kho lưu trữ kể từ 15/09/2025.",
     "proof": "Arctic Shift (03/11): 9 bài, mới nhất 2025-09-15T21:49:55Z; bình luận mới nhất 2026-01-04T22:34:56Z (18 bình luận) nên tài khoản không hoàn toàn im, nhưng khẳng định về BÀI đúng. Kho còn mới (bài r/Ohuhu mới nhất 03/11 06:20:38Z). PullPush (đường thứ hai) hỏng: HTTP 521."},
    {"claim": "Không thấy sách/cửa hàng mới của Didi Plums trong cửa sổ (Winter Cuties chưa phát hành tới 03/11).",
     "proof": "Amazon trang tác giả 03/11 (19–21 mã sản phẩm, 0 Winter Cuties); didiplums.com/paperbacks/winter-cuties 404; đường dẫn bản tin Winter Cuties đoán chuyển về trang chủ như đối chứng; Linktree không có link mới; checkout.didiplums.com là “Coming soon | Didi Plums” (cửa hàng chuẩn bị, chưa mở). Amazon trả 503/429 ngày 04/11 nên không đọc lại. Có thể sót: sách pre-order chưa lên trang."},
]
assert len(verified_absences) == 11

# ------------------------------------------------------------------ capability_map
capability_map = [
    {"what": "getcolora.com: tải trang, mã băm, crawl, ảnh chụp (3 UA), đường dẫn thử có đối chứng", "status": "chạy được",
     "note": f"{vi(R['fetch_logs']['total'])} yêu cầu có ghi nhật ký (thu thập {R['fetch_logs']['collector']} + kiểm chứng {R['fetch_logs']['verifier_0311']} + {R['fetch_logs']['verifier_0411']}); đối chứng 404 chuẩn (thân 9 byte)."},
    {"what": "Liệt kê bản tin beehiiv (sơ đồ trang, archive, dữ liệu archive nội bộ)", "status": "chạy được", "note": "54 bài khớp qua 4 đường; không có RSS công khai (/feed, /rss… trả trang chủ “The page you requested doesn’t exist”)."},
    {"what": "Linktree, didiplums.com và tên miền phụ, nhật ký chứng chỉ/DNS", "status": "chạy được",
     "note": "Linktree đọc được dữ liệu trang; didiplums.com 68 URL (61 trả 200); nhật ký chứng chỉ bảo mật công khai: crt.sh 69 dòng + certspotter 24 dòng (một truy vấn crt.sh ngày 03/11 trả “502 Bad Gateway”)."},
    {"what": "Nội dung web app (/app/*, beta.) và 3 bài của @colora", "status": "chặn-vì đăng nhập",
     "note": "“Sign in · Colora” (chuyển tới /app/login?next=%2Fapp%2Ffeed); beta. phục vụ cùng màn đăng nhập; không dùng tài khoản; trang chia sẻ /u/<tên> không liệt kê bài nên không có ID để mở /p/<id>."},
    {"what": "So sánh nội dung getcolora.com với bản lưu quá khứ", "status": "một phần",
     "note": "Wayback Machine chỉ có 3 bản lưu (02/05 và 07/05/2026); hỏi bản lưu gần 20/10 trả trống {\"archived_snapshots\": {}}; tra theo tên miền: “Internet Archive: Temporarily Offline” (503); trực tiếp: “Your request is being blocked because our system has flagged it as suspected abusive bot traffic that is degrading the performance of the Wayback Machine.”; archive.today “No results”; Common Crawl “No Captures found for: getcolora.com” (3 đợt) và “504 Gateway Time-out” (3 đợt); urlscan.io 0 lượt quét (cửa sổ 30 ngày) → vẫn chặn cho so sánh nội dung."},
    {"what": "Facebook (khách): bài, số liệu, ngày", "status": "một phần",
     "note": "Danh sách bị giới hạn (khách thấy tới 17/07/2026 ở Page Didi, 14/09/2026 ở Page Colora): “Log in or sign up for Facebook to connect with friends, family and people you know.”; HTTP thường 400 “Sorry, something went wrong. We're working on getting this fixed as soon as we can.”; tab /reels của Page Colora 404. Cải thiện: bản nhúng chính thức (Page Plugin), tab Videos, công cụ đọc video yt-dlp."},
    {"what": "Ngày tạo Page Facebook “Colora”", "status": "một phần", "note": "Kênh web không đọc được; kênh ads_meta đọc tab About của Ad Library: “Page created on 14 Sep 2026” (tham chiếu chéo, chưa tự kiểm lại)."},
    {"what": "Threads @colora_app", "status": "chặn-vì đăng nhập",
     "note": "“Threads • Log in” cho cả handle thật và đối chứng (cùng một trang ~263 KB); đường UA xem-trước bị cổng quyền từ chối: “Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Bot Check Circumvention].” → không dùng, không đi vòng."},
    {"what": "X @getcolora (dòng bài, bio)", "status": "một phần",
     "note": "HTML dựng sẵn: 0 posts / 0 Following / 0 Followers / “Joined August 2025”, website “getcolora.app” (không phân giải: “gaierror: [Errno 11001] getaddrinfo failed”); trình duyệt: trang trống (0 ký tự); đường nhúng bài của X (syndication.twitter.com) HTTP 429."},
    {"what": "Reddit", "status": "một phần", "note": "reddit.com: “You've been blocked by network security.” (403); kho lưu trữ Arctic Shift chạy được (kho còn mới); kho PullPush: HTTP 521 “Web server is down”."},
    {"what": "Pinterest (@getcolora, @colora_app, @didiplums)", "status": "chạy được", "note": "RSS công khai: đối chứng dương “pinterest” 200 (22.552 B); 3 handle và đối chứng giả: 404 “User not found”."},
    {"what": "LinkedIn (4 địa chỉ trang công ty: colora-app, getcolora, af10, af10-srl)", "status": "một phần", "note": "3/4 địa chỉ trang công ty trả 404 giống đối chứng (cùng 319.687 B); af10-srl trả HTTP 429 (bị giới hạn tốc độ) nên không phân biệt được; không thử lại dồn dập."},
    {"what": "Etsy (cửa hàng người sáng lập)", "status": "chặn-vì captcha", "note": "“etsy.com Please enable JS and disable any ad blocker” (HTTP 403) cho cả handle thật và đối chứng; đường trình duyệt bị cổng quyền từ chối ([Bot Check Circumvention]); Etsy không được liên kết trong nguồn sở hữu nào."},
    {"what": "Amazon trang tác giả Didi", "status": "một phần", "note": "03/11 đọc được 19–21 mã sản phẩm (ASIN); 04/11: “Sorry! Something went wrong!” (503) và 429 → dùng bản đọc 03/11."},
    {"what": "Số bản tin chỉ-email, thư từ form “Notify Me”, đăng ký beehiiv", "status": "chưa-thử-vì", "note": "Cần nhập email của team vào form (dữ liệu cá nhân; ngoài luật “không dùng tài khoản/không gửi dữ liệu”)."},
    {"what": "Story/Highlight, bài ẩn, tab Reels của hai Page Facebook", "status": "chặn-vì đăng nhập", "note": "Không có đường công khai; Page Plugin của Didi trả trống."},
    {"what": "Tương tác theo bài quảng cáo, Insights của Page (nguồn của “talking about this”)", "status": "chặn-vì", "note": "Chỉ chủ Page thấy; Ad Library không công bố tương tác."},
    {"what": "Đọc chữ trên hình (OCR) và nhận lời thoại (whisper) trên reel Facebook; nghe âm thanh bằng tai", "status": "một phần / chưa-thử-vì", "note": "OCR và whisper reel 21/10 rỗng (chữ đọc bằng mắt từ khung hình); không có công cụ nghe nên chưa nghe bằng tai."},
    {"what": "Hook chặn lệnh shell có tên tệp HTML; bộ phân loại quyền", "status": "một phần", "note": "Chặn nhầm lệnh chỉ đọc → chạy lại bằng công cụ đọc/ghi tệp; hai lệnh dùng trình duyệt tự động (Etsy, Pinterest @didiplums) bị từ chối [Bot Check Circumvention] và không chạy lại; Pinterest @didiplums được kiểm lại bằng RSS."},
]

# ------------------------------------------------------------------ open_questions
open_questions = [
    {"question": "Web app getcolora.com/app (và beta.getcolora.com) ra mắt công khai khi nào và được thông báo ở đâu?",
     "missing_field": "Ngày ra mắt/thông báo công khai; bài hoặc ghi chú nhắc web app (đã kiểm: 0/24 ghi chú phiên bản iOS, 0 lần trong Terms/Cookies, trang chủ không link /app).",
     "source_to_get_it": "Bản lưu của /app (Wayback: 0); thông báo trong app/Story/TikTok của chủ (không công khai); đọc lặp theo lịch từ nay; trang App Store khi có ghi chú mới (kênh ios)."},
    {"question": "Trang App Store (CPP) đọc 03/11 có đúng là trang đã hiển thị khi bản tin 01/10 được gửi không?",
     "missing_field": "Lịch sử nội dung CPP (ảnh, mô tả) theo ngày.", "source_to_get_it": "App Store Connect của chủ app (không truy cập được); bản lưu trang có ppid (Wayback: 0)."},
    {"question": "Số “talking about this” của Page “Colora” (358 → 406) đến từ đâu và tăng vào ngày nào?",
     "missing_field": "Chuỗi theo ngày của chỉ số; tương tác theo bài (kể cả bài quảng cáo); định nghĩa hiện hành của Meta.",
     "source_to_get_it": "Page Insights/Ads Manager của chủ Page; hoặc đọc lặp theo giờ từ nay để dựng chuỗi mới (không hồi tố); trang Trợ giúp Meta."},
    {"question": "3 bài của @colora trong web app là gì và đăng khi nào?", "missing_field": "ID bài (/p/<id>), nội dung, ngày đăng.", "source_to_get_it": "Web app (cần đăng nhập — ngoài luật) hoặc liên kết chia sẻ công khai /p/<id> khi có ID."},
    {"question": "Số “November’s free page” của bản tin Didi ra ngày nào và có lặp khối Colora không?", "missing_field": "Số bản tin kế tiếp sau 01/10.", "source_to_get_it": "Đọc lặp dữ liệu archive và sơ đồ trang (sitemap) của beehiiv sau 04/11 02:20Z."},
    {"question": "Có số bản tin gửi riêng bằng email, Story hoặc bài ẩn nhắc Colora trong 13–31/10 không?", "missing_field": "Nội dung email và Story của 13–31/10.",
     "source_to_get_it": "Hộp thư đăng ký (cần nhập email của team vào form — ngoài luật hiện tại); Story của hai Page (cần đăng nhập)."},
    {"question": "X @getcolora (0 bài, “Joined August 2025”, website “getcolora.app”) có phải của Colora không?", "missing_field": "Liên kết hai chiều: bio, bài đầu tiên, quyền sở hữu tên miền getcolora.app.", "source_to_get_it": "X (cần đăng nhập); lịch sử DNS/WHOIS của getcolora.app (hiện không phân giải)."},
    {"question": "Quan hệ pháp nhân giữa Didi Plums và AF10 S.r.l./Ume Labs là gì?", "missing_field": "Hợp đồng/sở hữu giữa người sáng lập và pháp nhân vận hành.",
     "source_to_get_it": "Hồ sơ doanh nghiệp công khai của AF10 S.r.l. (Milano; chưa thử vì thường tính phí theo hồ sơ); trang The Bright Agency không nhắc Colora."},
    {"question": "Danh sách IAP trên App Store ngày 03/11 khác 17/10 (thêm Fluffy Tales, Fluffy Times Vol. 2; không hiển thị Cozy Shops, Family Moments) là thay đổi thật hay cách trang hiển thị?",
     "missing_field": "Danh mục IAP đầy đủ theo ngày.", "source_to_get_it": "Kênh ios (App Store Connect/lịch sử IAP) hoặc đọc lặp trang store."},
    {"question": "Cách đếm lượt xem Facebook nào gần với số người xem thật (yt-dlp so với thẻ Videos, chênh ×2,7–×3,4)?", "missing_field": "Định nghĩa của hai con số lượt xem.", "source_to_get_it": "Page Insights của chủ Page hoặc trang Trợ giúp Meta về lượt xem Reel."},
]

# ------------------------------------------------------------------ numbers_used
numbers_used = [
    "Cửa sổ = 13/10/2026 00:00:00Z → 31/10/2026 23:59:59Z = 19,0 ngày (tính lại web_recompute.py)",
    "Số đường liệt kê bản tin = 4 (sơ đồ trang sitemap; 5 trang archive; trang chủ + /posts; dữ liệu archive nội bộ của beehiiv) — cùng ra 54 bài",
    f"Mục thu thập = {R['collector_items']['total']}; trong cửa sổ = {R['collector_items']['in_window']} (web-01…04); T1 = {R['collector_items']['tier_counts']['T1']}, T2 = {R['collector_items']['tier_counts']['T2']} (result.json)",
    "Kiểm chứng = 30 dòng: 25 xác nhận, 5 chỉnh (web-02, 05, 06, 09, 29), 0 bác bỏ; 6 mục sót, 0 trong cửa sổ; 11/11 khẳng định vắng holds=true (verifier_result_20261104.json)",
    "Bài Facebook của hệ Colora trong cửa sổ = 4 (1 Page Colora + 3 Page Didi); nhắc/hiển thị Colora = 1/4 = 25% (yt-dlp, trang Page, Page Plugin; 03–04/11)",
    f"Lượt xem theo yt-dlp (04/11 02:22Z): web-01 {RW['web-01']['views_ytdlp_0411']} · web-02 {RW['web-02']['views_ytdlp_0411']} (03/11: 105) · web-03 {RW['web-03']['views_ytdlp_0411']} · web-04 {RW['web-04']['views_ytdlp_0411']} (03/11: 40)",
    f"Lượt xem theo thẻ Videos của Page (04/11 02:23–02:29Z): web-01 {CARD['web-01']['0411']} (03/11 10:23Z: 389) · web-02 {CARD['web-02']['0411']} · web-03 {CARD['web-03']['0411']} (03/11: 217) · web-04 {CARD['web-04']['0411']} (03/11: 131)",
    f"Thẻ Videos / yt-dlp (04/11): {RATIO['web-01']} · {RATIO['web-02']} · {RATIO['web-03']} · {RATIO['web-04']} (khoảng {vn(R['card_over_ytdlp_ratio_range'][0], 2)}–{vn(R['card_over_ytdlp_ratio_range'][1], 2)}; tính lại)",
    f"Tuổi bài tại 04/11 02:22Z: web-01 {A['web-01']} · web-02 {A['web-02']} · web-03 {A['web-03']} · web-04 {A['web-04']} ngày; tại 03/11 09:16:44Z: 19,5 · 12,7 · 12,5 · 2,6 ngày (tính lại)",
    f"web-04 cách hết cửa sổ = {R['web04_distance_to_window_end']} ({vn(R['web04_distance_to_window_end_hours'], 2)} giờ; 31/10 18:42:43Z so với 23:59:59Z; tính lại)",
    "Độ dài reel (yt-dlp): web-01 75,3 s · web-02 25,3 s · web-03 41,4 s · web-04 41,0 s",
    "Phản ứng nhìn thấy: web-01 5 reaction (thẻ Videos); web-02 1 reaction + 1 bình luận + 0 chia sẻ (bản nhúng 04/11 02:28Z); web-03 1 reaction + 1 bình luận; web-04 1 reaction (trang Page 03–04/11)",
    f"Page “Colora”: người theo dõi = {FC['followers']} (03/11 09:00Z, 11:05Z; 04/11 02:22Z); “talking about this” = {FC['talking_about_0311_0900Z_probe']} (03/11 09:00:31Z) · {FC['talking_about_0311_1105Z']} (11:05:12Z) · {FC['talking_about_0411_0222Z']} (04/11 02:22:17Z)",
    f"“talking about this” Page Colora: +{FC['delta']} (+{vn(FC['delta_pct'])}%) trong {vn(FC['hours_between_reads'])} giờ; /người theo dõi = {vn(FC['per_follower_0311'])} (03/11) → {vn(FC['per_follower_0411'])} (04/11); so với 3 tương tác nhìn thấy được = ×{int(FC['gap_vs_visible_engagement_x'])} (358/3) (tính lại)",
    f"Page “Didi Plums Coloring”: người theo dõi {vi(FD['followers_0311'])} (03/11) → {vi(FD['followers_0411'])} (04/11) (+1; +{vn(FD['delta_followers_pct'], 3)}%); “talking about this” {FD['talking_about_0311']} → {FD['talking_about_0411']}; gấp {vi(int(FD['followers_ratio_didi_over_colora']))} lần số người theo dõi Page Colora (tính lại)",
    f"3 reel của Page Colora trải trong {vn(R['fb_colora_reel_span_days'], 2)} ngày (24/09 23:59:21Z → 21/10 16:25:00Z; tính lại)",
    f"Khoảng cách reel Page Colora: 24/09 → 29/09 = {vn(R['fb_colora_reel_gaps_days']['24/09->29/09'], 2)} ngày; 29/09 → 21/10 = {vn(R['fb_colora_reel_gaps_days']['29/09->21/10'], 2)} ngày; 21/10 → 04/11 02:22Z = {vn(R['fb_colora_reel_gaps_days']['21/10->04/11 read'], 2)} ngày (tính lại)",
    f"Bài nhắc Colora gần nhất trên Page Didi = 08/09/2026 17:53Z, cách cửa sổ {vn(R['didi_last_colora_mention_fb']['days_before_window_start'], 2)} ngày (tính lại)",
    f"Bản tin: {NL['n_issues']} số (05/08/2024 → 01/10/2026), 54/54 published/free, ngày phát hành 54/54 từ override_scheduled_at; số mới nhất 2026-10-01T21:02:04Z; trong cửa sổ = {NL['in_window_issues']} (loader JSON 03/11 10:32Z, đọc lại 04/11 02:20Z)",
    f"Bản tin: cách cửa sổ {vn(NL['after_last_issue_to_window_start_days'], 2)} ngày; tới hết cửa sổ {vn(NL['after_last_issue_to_window_end_days'], 2)} ngày; tới 04/11 02:20Z {vn(NL['silent_days_to_0411_0220Z'])} ngày (tính lại)",
    f"Bản tin: khoảng cách giữa hai số liền kề = trung vị {vn(NL['median_gap_days_all'])} ngày (53 khoảng), lớn nhất {vn(NL['max_gap_days_all'])} ngày; ≥ {vn(NL['silent_days_to_0411_0220Z'])} ngày: {NL['n_gaps_ge_silent_run']}/{NL['n_gaps']}; ≥ 19 ngày: {NL['n_gaps_ge_19d']}/{NL['n_gaps']}; 2026 có 3 khoảng ≥ 30 ngày: 22/01→27/02 36,1 · 02/04→06/05 34,0 · 18/05→21/07 63,8 (tính lại)",
    f"Bản tin: cửa sổ 19 ngày trượt không có số nào = {NL['empty_19d_windows_since_2025'][0]}/{NL['empty_19d_windows_since_2025'][1]} ({vn(NL['empty_19d_windows_since_2025'][2])}%) từ 01/2025; {NL['empty_19d_windows_2026'][0]}/{NL['empty_19d_windows_2026'][1]} ({vn(NL['empty_19d_windows_2026'][2])}%) trong 2026 (tính lại)",
    "Bản tin: số số mỗi tháng 2026 (01→10) = 4 · 1 · 1 · 1 · 2 · 0 · 1 · 3 · 6 · 1 (tính lại từ ngày phát hành)",
    f"Bản tin nhắc Colora: {NM['issues_with_colora']}/{NM['issues_counted']} số từ 13/03/2026 = {vn(NM['share_pct'])}%; từ 01/09: {NM['since_0109_with_colora']}/{NM['since_0109_issues']}; tổng {NM['total_mentions']} lần nhắc trong 6 số (8+5+2+2+7+4); báo cáo nền 6/54 = {vn(NM['baseline_6_of_54_pct'])}% (mẫu số khác)",
    f"getcolora.com: {R['getcolora_hash']['comparisons']}/{R['getcolora_hash']['comparisons']} phép so khớp mã băm 03/11 so với 04/11 02:20Z giống hệt ({R['getcolora_hash']['distinct_urls']} địa chỉ + bản iPhone); trang chủ 13.024 B (desktop/curl) và 11.888 B (iPhone)",
    f"getcolora.com: {R['getcolora_paths']['attempts']} lượt thử đường dẫn = {R['getcolora_paths']['distinct_paths']} đường khác nhau; {R['getcolora_paths']['status_200']} trả 200, {R['getcolora_paths']['status_404']} trả 404 (tính lại site_summary.json + probe_paths2.json)",
    f"Nhãn ngày pháp lý: Privacy/Terms 24/09/2026 (cách cửa sổ {vn(R['time_gaps']['privacy_terms_label_0924_to_window_start_days'])} ngày); Cookies/DMCA 25/08/2026 ({vn(R['time_gaps']['cookies_dmca_label_0825_to_window_start_days'])} ngày)",
    f"Web app: releaseId 2026-08-15T00:34:20.109Z trong 3/{R['webapp_bundle']['chunks']} tệp (16 js + 1 css); cách cửa sổ {vn(R['webapp_bundle']['days_before_window_start'])} ngày (03/11 11:04Z; tính lại)",
    f"Nhật ký chứng chỉ: certspotter {R['cert_log']['certspotter_rows']} dòng, crt.sh {R['cert_log']['crtsh_rows']} dòng (04/11 02:27Z); trong cửa sổ {R['cert_log']['n_in_window']} lượt cấp (31/10 11:14:31Z, 11:16:44Z, 11:34:57Z, 11:36:16Z, tên *.www.getcolora.com/getcolora.com/www.getcolora.com), cách lượt cấp cùng bộ tên trước đó (02/09 10:50:46Z) {vn(R['cert_log']['days_since_prev_same_names'])} ngày (T3)",
    "Chứng chỉ: beta.getcolora.com từ 2026-07-10T12:13:43 (crt.sh), lượt cấp 2026-09-07 (certspotter); admin.getcolora.com từ 2025-12-11T12:10:19 (crt.sh), 4 lượt 2026-10-03 (certspotter)",
    "Wayback CDX tiền tố getcolora.com = 3 bản (07/05/2026 ×2, 02/05/2026 ×1: 2 trang /u/<người dùng thường> + 1 ảnh chia sẻ); CDX host beta. = 0; availability 20/10/2026 = {} (04/11)",
    f"Trang chia sẻ: @colora 3 bài · 321 người theo dõi (03/11 và 04/11); @didiplums 13 bài · {R['share_pages_didi_followers_delta']['0311']} → {R['share_pages_didi_followers_delta']['0411']} (+{vn(R['share_pages_didi_followers_delta']['pct'], 2)}%)",
    f"Tham số v của ảnh chia sẻ: @colora = {R['share_pages_og_v']['colora']} (không đổi); @didiplums = {R['share_pages_og_v']['didiplums_0311']} (đọc 03/11 10:34Z) → {R['share_pages_og_v']['didiplums_0411']} (đọc 04/11 02:20Z)",
    f"Linktree: updatedAt {R['linktree']['updatedAt']} (cách cửa sổ {vn(R['linktree']['days_before_window_start'], 2)} ngày; tới 04/11 {vn(R['linktree']['days_before_0411'])} ngày); {R['linktree']['n_links']} link, vị trí 6 và 9 vắng; link Colora ở vị trí 2 (ID 552461316, không UTM)",
    f"didiplums.com: {R['didiplums_com']['crawl_urls']} URL sitemap, {R['didiplums_com']['status_200']} trả 200, {R['didiplums_com']['status_404']} trả 404; {R['didiplums_com']['saved_pages']} trang đã lưu, {R['didiplums_com']['pages_with_dates']} có ngày ({vn(R['didiplums_com']['pages_with_dates_pct'])}%; cùng 24/08/2026)",
    f"Sơ đồ trang didiplums.com: {SMD['urls']} URL, {SMD['with_lastmod']} có lastmod = {SMD['dates']['2026-09-15']} (15/09/2026) + {SMD['dates']['2026-08-24']} (24/08/2026) + {SMD['dates']['2025-12-30']} (30/12/2025); mới nhất {SMD['max_lastmod']}; trong cửa sổ = {SMD['in_window']}; colors.didiplums.com lastmod 2025-01-24 (6 URL), newsletter.didiplums.com 2026-09-17 (1 URL) (tính lại từ tệp sitemap 03/11)",
    f"CPP so với mặc định: {R['cpp']['screens_cpp']} màn so với {R['cpp']['screens_default']} màn (đếm tệp ảnh); mã ảnh nguồn trong trang: {R['cpp']['image_ids_shared']} dùng chung · {R['cpp']['only_default']} chỉ mặc định · {R['cpp']['only_cpp']} chỉ CPP (cpp_compare.json); “6/20 màn khác nhau” của collector không tái lập → không dùng",
    f"Ghi chú phiên bản iOS: {R['ios_version_notes_web_mentions']['versions']} phiên bản, {R['ios_version_notes_web_mentions']['web_mentions']} lần nhắc web/browser/desktop/getcolora.com (ios_versionHistory_6755427681_us_2026-11-03.csv)",
    f"Nhật ký yêu cầu HTTP: thu thập {R['fetch_logs']['collector']} + kiểm chứng {R['fetch_logs']['verifier_0311']} (03/11) + {R['fetch_logs']['verifier_0411']} (04/11) = {vi(R['fetch_logs']['total'])}",
    "Tham chiếu chéo kênh ig: reel Instagram cùng nội dung 21/10 = 12.763 lượt xem (Graph, 03/11 08:11Z; có thể là số gộp hai tài khoản); " + f"Facebook/Instagram = {vn(ratio_a, 2)}% (yt-dlp) – {vn(ratio_b, 2)}% (thẻ Videos)",
    "Tham chiếu chéo kênh ads_meta (03/11): Page “Colora” có 51 mã quảng cáo (31 Active, 20 Inactive), Page tạo 14/09/2026, 9 người theo dõi",
    "Khung đã xem: người kiểm chứng 182 khung 1 giây (25 + 75 + 41 + 41); người chốt 4 bảng khung (25 + 38 + 21 + 20 = 104 ô) + khung đầu/cuối reel 31/10 + 2 bảng ảnh App Store + ảnh trang chủ, web app, Page, bản tin 01/10",
]

# ------------------------------------------------------------------ corrections_applied
corrections_applied = [
    "web-02 (corrected): “quay màn hình iPad” → cảnh quay BẰNG CAMERA một iPad (thấy bút/tay, giá bút marker phía sau); người chốt đã tự mở bảng 25 khung và xác nhận (phân xử collector ≠ verifier theo bằng chứng); bổ sung chuỗi: màn hình chính có biểu tượng Colora → “Premium pages” (trang ghi tác giả “Didi Plums”) → “Pumpkin Spice Latte” → bánh xe màu → tranh nền xanh lá; không end-card/CTA/logo; âm thanh “Colora – Original audio”; số: yt-dlp 105 → 108, thẻ Videos 364, bản nhúng 1/1/0.",
    "web-05 (corrected): date_utc 2026-10-01T20:33:07Z (created_at, lúc tạo nháp) → 2026-10-01T21:02:04Z (phát hành, override_scheduled_at/datePublished); đã đối chiếu loader JSON: 54/54 số có override_scheduled_at; nhãn date_basis của collector sai.",
    "web-06 (corrected): date_utc 16:17:48Z → 16:31:52Z (phát hành); T1 nay hợp lệ cả chữ lẫn ảnh; số lần nhắc “Colora” trong chữ = 0 (đếm không ranh giới từ ra 2 vì hashtag #OhuhuColorAndBlend).",
    "web-07 (confirmed): dùng mốc phát hành 16:52:56Z (created_at 16:49:45Z) cho nhất quán với web-05/06.",
    "web-09 (corrected): bổ sung chữ phủ “I replaced doomscrolling with this” (0–2 s) và mô tả quay camera iPad + Apple Pencil tô máy bán nước; T1 nay hợp lệ; lượt xem yt-dlp 36 so với thẻ Videos 246.",
    "web-29 (corrected): “x.com/getcolora trùng tên miền” → handle chỉ trùng tên; HTML ghi 0 posts/0 Following/0 Followers, “Joined August 2025”, ô website “getcolora.app” (không phải getcolora.com và không phân giải); không có bằng chứng thuộc Colora.",
    "web-01 (confirmed + bổ sung): khi trích lượt xem phải ghi nguồn đếm — yt-dlp 146 so với thẻ Videos 389 → 390 (×2,7); hai cách đếm khác nhau, không phải sai số. Đã áp cho web-02/03/04 (×3,4 / ×3,1 / ×3,3).",
    "web-03 (confirmed + bổ sung): thẻ Videos 217 → 218; yt-dlp 71 không đổi.",
    "web-04 (confirmed + bổ sung): khung đầu (0,3 s) CŨNG là bìa sách (collector chỉ ghi khung cuối) — người chốt đã mở xem first_0p3s.png và last.png; yt-dlp 40 → 41; thẻ Videos 131 → 135.",
    "web-08 (confirmed + bổ sung): lượt xem 50 → 51 (yt-dlp), thẻ Videos 272; đã xem 44 khung (dài 43,5 s).",
    "web-17 (confirmed + bổ sung T4): ID link App Store 552461316 nội suy → tạo khoảng cuối tháng 03/đầu tháng 04/2026; ID lớn nhất 600524613 nên không có link mới hơn.",
    "web-23 (confirmed + bổ sung): màn đăng nhập “WELCOME BACK / Continue your coloring story”; beta.getcolora.com phục vụ cùng web app; releaseId 15/08/2026 (người chốt đã mở xem ảnh trang đăng nhập).",
    "web-24 (confirmed + cập nhật số): /u/didiplums 838 follower ở 04/11 (837 ở 03/11); /u/colora vẫn 3 bài, 321 follower.",
    "web-25 (confirmed + cập nhật số): “talking about this” 358 → 406 ở 04/11 02:22Z (người theo dõi vẫn 9); nguyên nhân (quảng cáo?) vẫn T4.",
    "web-26 (confirmed + cập nhật số): Page Didi 3.682 người theo dõi, 24 “talking about this” ở 04/11 (03/11: 3.681 và 23).",
    "web-27 (confirmed, tiểu ý hạ mức tin): phần 8 màn so với 10 màn và câu chữ đã được xem T1 và người chốt mở xem lại; con số “6/20 shelf khác nhau” của collector KHÔNG tái lập được (verifier không tự suy lại; tính lại từ cpp_compare.json cho 11 mã ảnh dùng chung/20 chỉ mặc định/16 chỉ CPP) → không dùng làm số kết luận.",
    "web-30 (confirmed + chỉnh số): số ASIN lệch theo cách đếm (collector 19; verifier 03/11 đọc 20 và 21); “Winter Cuties” = 0 ở mọi lần; Amazon trả 503/429 ngày 04/11.",
    "web-15 (nhận xét của người chốt): “cùng ngày bản tin Colora is now on Android (11:51Z)” — 11:51:56Z là created_at; phát hành 14:55:02Z (loader JSON); vẫn cùng ngày 02/09.",
    "Mọi ngày bản tin trong mục dùng ngày phát hành (override_scheduled_at), không dùng created_at: ví dụ số “April’s free page” tạo 30/03 nhưng phát hành 02/04/2026 (khớp báo cáo nền “02/04”).",
    "Mục sót được đưa vào (ghi nguồn: kiểm chứng): web-v01 (beta.getcolora.com), web-v02 (admin.getcolora.com), web-v03 (releaseId 15/08), web-v04 (tham số v ảnh chia sẻ), web-v05 (checkout.didiplums.com “Coming soon”), web-v06 (OneLink) — cả 6 đều ngoài cửa sổ (T2).",
    "Khẳng định vắng mặt: 11/11 holds=true (verifier) → đưa cả 11 vào verified_absences; không khẳng định nào bị bác nên không có phát hiện ngược lại; khẳng định 9 (kênh riêng khác) áp thêm chỉnh web-29.",
    "Người chốt kiểm lại tệp thô social_probe.json: collector và verifier đều ghi “LinkedIn 4 địa chỉ đều 404 như đối chứng”, nhưng 1/4 địa chỉ (af10-srl) trả HTTP 429 → sửa thành 3/4 địa chỉ trang công ty 404 (khẳng định vắng mặt vẫn giữ nhưng yếu hơn cho LinkedIn, vì địa chỉ của pháp nhân AF10 chưa phân biệt được).",
    "Người chốt tự tìm thấy khi đọc lại tệp thô (chưa agent nào gắn cờ, chỉ 1 lần đọc): sơ đồ trang didiplums.com có 47/58 URL kèm lastmod, mới nhất 2026-09-15T17:06:28Z, 0 trong cửa sổ — thêm vào bằng chứng của phát hiện 6 và khẳng định vắng mặt về didiplums.com (T2; lastmod có thể là mốc dựng lại).",
    "Người chốt tự tìm thấy khi đọc lại file kiểm chứng (chưa agent nào gắn cờ, chỉ 1 lần đọc): 4 lượt cấp chứng chỉ 31/10 11:14–11:36Z cho getcolora.com/www (dạng gia hạn, T3) — đưa vào phát hiện và ghi chú, KHÔNG đưa vào mốc thời gian vì không phải hoạt động truyền thông.",
    "Tham chiếu chéo đã dùng (không sửa file kênh khác): ngày tạo Page “Colora” 14/09/2026 và 51 mã quảng cáo (kênh ads_meta); 12.763 lượt xem reel Instagram (kênh ig); same_event_key của reel Facebook lấy theo reel Instagram cùng phút để agent tổng hợp khử trùng.",
    "Không có mục nào bị bác bỏ (refuted = 0) nên không loại mục nào khỏi mốc thời gian; không có mục “unverifiable” (hai tiểu ý chưa kiểm: “6/20 shelf” và đọc lại Amazon 04/11 đã hạ mức tin).",
]

# ------------------------------------------------------------------ meta + verdict
channel_verdict = (
    f"Trong phạm vi kiểm được, kênh web + bản tin của Colora rất thưa trong 13–31/10/2026 (UTC): 0 số bản tin của Didi Plums (số mới nhất phát hành 01/10 21:02Z, cách cửa sổ {vn(NL['after_last_issue_to_window_start_days'])} ngày; 54/54 bài khớp qua 4 đường liệt kê), "
    "không trang nào của getcolora.com tự ghi ngày cập nhật trong cửa sổ (nhãn mới nhất 24/09), và đúng 4 bài Facebook — 1 reel của Page “Colora” (21/10 16:25Z) và 3 reel của Page “Didi Plums Coloring” (14/10, 21/10, 31/10); chỉ 1/4 bài nhắc Colora "
    "(T1 cho nội dung đã xem; T2 cho việc liệt kê). Reel Colora duy nhất (25 giây) là cảnh quay camera iPad + Apple Pencil, không lời, không CTA, đạt "
    f"{RW['web-02']['views_ytdlp_0411']} lượt xem theo yt-dlp ({CARD['web-02']['0411']} theo thẻ Videos) và 1 reaction ở 04/11 trên Page 9 người theo dõi, trong khi chỉ số “talking about this” của Page lại là {FC['talking_about_0311_1105Z']} → {FC['talking_about_0411_0222Z']} (nguyên nhân chưa biết, T4). "
    "Giới hạn chính: số công khai là số ngày đọc 03–04/11; Story (bài chỉ hiện 24 giờ), email chỉ-gửi-thư, bài ẩn và nội dung trong web app (bản chạy trên trình duyệt) không kiểm được; không có bản lưu trước 03/11 nên không chứng minh được website “không đổi”."
)
meta = {
    "channel_name": "Web + bản tin sở hữu", "product": "AA (Artasy); đối thủ Colora (iOS 6755427681)",
    "window_utc": ["2026-10-13T00:00:00Z", "2026-10-31T23:59:59Z"], "collected_on": "2026-11-03", "verified_on": "2026-11-03 và 2026-11-04", "closed_on": "2026-11-04",
    "tier_scale": "Thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): " + TIER,
    "inputs": ["synthesis/_inputs/collect_web.json (= web/result.json)", "web/items.csv (30 mục)", "web/notes.md", "web/verify/verifier_result_20261104.json (+ verdicts, missed_items, v01…v47)",
               "web/beehiiv_mentions.csv", "web/fb_reel_meta.json", "scratchpad media/web/{fb,shots,cpp,verify}"],
    "recompute": "synthesis/_scripts/web_recompute.py → web_recompute_output.json; web_build_digest.py assert mọi số viết tay với đầu ra này",
    "verifier_summary": "30 dòng kiểm: 25 xác nhận, 5 chỉnh (web-02, 05, 06, 09, 29), 0 bác bỏ; 6 mục sót (đều ngoài cửa sổ); 11/11 khẳng định vắng mặt holds=true; 10 đường chặn kiểm lại",
    "closer_viewed_t1": ("Người chốt đã mở xem: bảng khung của 4 reel trong cửa sổ (25 + 38 + 21 + 20 ô), khung 0,3 giây + khung cuối của reel 31/10, ảnh trang Page “Colora” (04/11), ảnh trang chủ getcolora.com, ảnh trang đăng nhập web app, ảnh trang bản tin 01/10, "
                         "bảng ảnh App Store của CPP (8 màn) và trang mặc định (10 màn)."),
    "timeline_note": ("4 mục trong cửa sổ; 13 mốc neo ngoài cửa sổ (≤ 3 mỗi nguồn: bản tin 3, Page Colora 3, Page Didi 3, getcolora.com 3, Linktree 1) và 5 mục sót do kiểm chứng (web-v03 nằm trong nhóm getcolora.com). "
                      "same_event_key của reel Facebook dùng chung khóa với reel Instagram cùng phút (kênh ig) để khử trùng. Không đưa 4 lượt cấp chứng chỉ 31/10 vào mốc thời gian vì không phải hoạt động truyền thông (xem finding 4)."),
    "forbidden_check": "Không kết luận phủ định trơ trọi; không khuyến nghị; không lưu tên/ảnh/username người dùng thường; không in/ghi token hay khóa.",
}

digest = {"channel": "web", "meta": meta, "channel_verdict": channel_verdict, "timeline": timeline, "findings": findings, "vs_baseline": vs_baseline,
          "verified_absences": verified_absences, "capability_map": capability_map, "open_questions": open_questions, "numbers_used": numbers_used,
          "corrections_applied": corrections_applied}
with open(SYN / "digest_web.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(digest, f, ensure_ascii=False, indent=1)

# ================================================================== section_web.md
L = []
w = L.append
w("## Web + bản tin sở hữu")
w("")
w("> Thang T1–T4 dùng ở đây là thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): " + TIER + " Cửa sổ 13–31/10/2026 (UTC, gồm hai đầu); thu thập 03/11, kiểm chứng độc lập 03–04/11. "
  "Người theo dõi (follower), lượt xem, “talking about this” là số **tại ngày đọc**, không phải số trong cửa sổ. "
  "**Hai cách đếm lượt xem Facebook:** A = số do công cụ đọc video công khai (yt-dlp) trả; B = số hiển thị ở thẻ Videos của Page (B cao gấp ×2,7–×3,4 so với A; không phải sai số). "
  "“Sát biên” = cách 31/10 23:59:59Z dưới 12 giờ. CPP = Custom Product Page (trang App Store tùy chỉnh theo nguồn truy cập, nhận diện bằng mã ppid). CTA = lời kêu gọi hành động. UTM = thẻ gắn nguồn trong link. Mã băm (hash) = dấu vân tay nội dung của một trang: hai lần đọc cùng mã băm nghĩa là nội dung giống hệt. Reaction = lượt phản ứng (thích, thả tim…) dưới bài.")
w("")
w("### Kết luận kênh")
w("")
w("**" + channel_verdict.split(" (UTC): ", 1)[0] + " (UTC):** " + channel_verdict.split(" (UTC): ", 1)[1])
w("")
w("### Mốc thời gian (13–31/10/2026, UTC)")
w("")
w("| Ngày UTC | Ai | Việc | Tầng | Tham chiếu |")
w("|---|---|---|---|---|")
w(f"| 14/10 21:13 | Didi Plums (người sáng lập; Page “Didi Plums Coloring”) | Reel 75 giây mở hộp “Christmas Art Advent Kit – 24 Days of Creative Joy” của Ohuhu (“Gifted by @ohuhuart”, mã DIDIPLUMS10); không nhắc và không hiển thị Colora ({RW['web-01']['views_ytdlp_0411']} lượt xem A / {CARD['web-01']['0411']} B · 5 reaction; đọc 04/11, tuổi {A['web-01']} ngày) | T1 | web-01 |")
w(f"| 21/10 16:25 | Colora (Page “Colora”, chủ Page AF10 S.R.L.) | Reel 25 giây, hook “POV: you finally found a coloring app that doesn’t stress you out.”: cảnh quay camera iPad + Apple Pencil, tô trang “Pumpkin Spice Latte”; không lời, không CTA ({RW['web-02']['views_ytdlp_0411']} A / {CARD['web-02']['0411']} B · 1 reaction · 1 bình luận; đọc 04/11, tuổi {A['web-02']} ngày) | T1 | web-02 |")
w(f"| 21/10 20:39 | Didi Plums | Reel 41 giây tô marker trang “pool party” của sách Spooky Nights, “available on Amazon”; không nhắc Colora ({RW['web-03']['views_ytdlp_0411']} A / {CARD['web-03']['0411']} B · 1 reaction · 1 bình luận; tuổi {A['web-03']} ngày) | T1 | web-03 |")
w(f"| 31/10 18:42 (sát biên: còn 5 giờ 17 phút) | Didi Plums | Reel 41 giây tô marker trang “HORROR” của Spooky Nights, bìa sách ở khung đầu và cuối, “available on Amazon”; không nhắc Colora ({RW['web-04']['views_ytdlp_0411']} A / {CARD['web-04']['0411']} B · 1 reaction; tuổi {A['web-04']} ngày) | T1 | web-04 |")
w("")
w("Ngoài cửa sổ (mốc neo, không phải hoạt động trong cửa sổ): **bản tin** 01/10 21:02Z (số cuối; khối Colora + CPP; T1), 26/09 (Ohuhu), 15/09 (Spooky Nights) — hai số sau 0 nhắc Colora; **Page Colora** reel 29/09 17:20Z và 24/09 23:59Z, đổi ảnh đại diện 14/09 14:11–14:18Z; **Page Didi** reel nhắc Colora gần nhất 08/09 17:53Z (T2), reel Ohuhu 26/09 và Halloween 28/09 (T2); **Linktree** cập nhật lần cuối 26/09 13:27Z (T2); **website** Privacy/Terms ghi 24/09, tệp hoạt hình logo 02/09, mã dựng web app 15/08. "
  "**Mục sót do kiểm chứng (đều ngoài cửa sổ, T2):** tên miền phụ beta.getcolora.com (cùng web app) và admin.getcolora.com (“Colora Admin”), mã dựng web app 15/08, tham số v của ảnh chia sẻ hồ sơ @colora = 19/09 16:46Z, trang “Coming soon” của cửa hàng checkout.didiplums.com, tên miền liên kết colora.onelink.me.")
w("")
w("### Nội dung và thông điệp đáng kể")
w("")
w("**Reel Colora 21/10** (T1: đã mở xem 25 khung 1 giây, bảng khung và khung đầu/cuối)")
w("- Chữ phủ giây 0–2: “POV: you finally found a coloring app that doesn’t stress you out.” (cụm “a coloring app” màu cam). Chú thích (T2): “Just a cozy fall page, warm colors, and a little moment for yourself. Bringing this autumn scene to life in COLORA, one color at a time. Would you swap a few minutes of scrolling for this? ✨ #colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring”.")
w("- Hình: cảnh quay bằng camera một iPad đặt trên bàn màu đào, Apple Pencil, giá bút marker phía sau (khung đầu và cuối). Giây 0–1: màn hình chính iPad có biểu tượng Colora, bút chạm vào; giây 2: lưới thư viện “Premium pages” (người kiểm chứng đọc thấy các trang ghi tác giả “Didi Plums”); giây 3–24: tô cốc đồ uống có bí ngô, lá phong, que quế rồi tô nền xanh lá; giây 19: bánh xe chọn màu. Không lời thoại; không màn hình kết, CTA, địa chỉ web hay biểu tượng tải app (badge cửa hàng).")
w("- Đây là sửa so với bản thu thập (ghi “quay màn hình”): người kiểm chứng và người chốt đều thấy bút, tay và giá marker trong khung nên là quay camera.")
w("")
w("**Ba reel của Didi** (T1 cho hình và chữ phủ; T2 cho chú thích; cả ba không nhắc và không hiển thị Colora)")
w("- 14/10: “Christmas came a little early this year! 🎄🎁 The Ohuhu Advent Calendar 2026 is here, and I couldn’t resist taking a little peek inside!” … “don’t forget to use our code DIDIPLUMS10 for a discount on the Ohuhu website!” … “Gifted by @ohuhuart”. Hình: mở hộp “Christmas Art Advent Kit – 24 Days of Creative Joy” (24 hộp đánh số, marker, thiệp, giấy tô, ví ếch nhồi bông); không chữ phủ.")
w("- 21/10: chữ phủ “POV: You’re not ready for spooky season to end”; tô marker trang “pool party” (chó trong phao, ma, sọ, kẹo, bí ngô) của sách giấy; chú thích “Spooky season is almost over, but nobody’s leaving this pool party yet! … This page is from Spooky Nights, my Halloween coloring book available on Amazon.”")
w("- 31/10: chữ phủ “One last spooky night…” (trăng, dơi); khung đầu và cuối là bìa “Didi Plums – SPOOKY NIGHTS – halloween vibes coloring book”; tô trang “HORROR” (nhân vật đọc sách, chó ngủ có sừng, ếch trong lọ) bằng bút Ohuhu; chú thích “One last spooky night… can we make it last a little longer? 🎃🌙 … This page is from Spooky Nights, my Halloween coloring book available on Amazon.”")
w("")
w("**Bản tin 01/10 và trang App Store dẫn tới** (mốc neo, lần gần nhất nhắc Colora; T1: đã xem ảnh trang và hai bảng ảnh App Store)")
w("- “Color my pages on your iPhone or iPad! Meet Colora, my digital coloring app. It’s a place where you can: Color Didi Plums pages with markers, pencils and brushes that feel like the real thing. / Find a new page every day, with nothing to print. / Color anywhere: on the couch, on the train, in bed, and pick up right where you left off. … Get Colora now on the App Store and start your first page today!” — kèm bình chọn 3 bìa “Winter Cuties” (“1 - Christmas Tree”, “2 - Christmas Carols”, “3 - A Gift For My Friend”).")
w("- Link có mã ppid → CPP 8 màn; 3 màn đầu giống trang mặc định (“Your creative break, anywhere.” / “Color like a real artist. It’s easy.” / “A fresh cozy page every day.”); các màn 4–8: “Drawn by real artists, not AI.” (“Every page in Colora is drawn by an artist, never generated.”) · “Blend like real alcohol markers.” · “Color the books and pages you already own.” · “On iPad too, with Apple Pencil.” · “Share it with people who get it.”. Trang mặc định có 10 màn (thay các màn 4–8 bằng “Share your favorite creations.”, “Find color people to follow.”, “Have more fun with buddies.”, “Jump into monthly prompts.”, “Build a palette in seconds.”, “Pick every shade by hand.”, “Save palettes worth keeping.”).")
w("- Mở đầu mô tả — CPP: “Your creative time, anywhere you need it. Pick a cozy page and the day goes quiet. A new page to color every day, drawn by a real artist.” · mặc định: “New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan.”")
w("")
w("**Website và web app** (T1: đã xem ảnh trang, đọc 03–04/11)")
w("- Trang chủ: logo “colora”, hai badge App Store/Google Play, “Get Colora updates by email” + nút “Notify Me”, chân trang “Colora is a coloring app and community: color cozy pages, share your art and discover other color lovers.” + 3 link (Privacy Policy, Terms of Service, Support). Bản iPhone chỉ có badge App Store, không form. Không blog, không link mạng xã hội, không link tới /app.")
w("- Page Facebook “Colora” (04/11): “Cozy coloring on iPhone and iPad. Color, share your art and find inspiration every day.” · “Page · App Page” · “AF10 S.R.L. is responsible for this Page” · website “getcolora.com” · “Not yet rated (0 reviews)”; ảnh đại diện là logo “colora” chữ màu nước (đổi 14/09).")
w("- Support: “Need help with your account, the feed, buddy coloring, monthly challenges, or the Ohuhu palette generator? This is the official support page for Colora users.” — không nhắc giá, sự kiện hay quy tắc thử thách.")
w("- Web app (đăng nhập): “WELCOME BACK — Continue your coloring story”; “YOUR COLORING COMMUNITY — Your colors, wherever you are.”; “The community you know from Colora, adapted for a focused desktop canvas and a familiar mobile experience.”; “Share every finished page / Color together with Buddy / Build your next palette”; ảnh minh họa giao diện (mockup) có bài của “didiplums” (tick xanh) “My favorite pages from last month”.")
w("")
w("### So với 15–17/10")
w("")
w("| Trạng thái | Việc | Trước (15–17/10) | Nay (03–04/11) | Tầng |")
w("|---|---|---|---|---|")
for v in vs_baseline:
    w(f"| {v['status']} | {v['what']} | {v['before']} | {v['now']} | {v['tier']} |")
w("")
w("### Vắng mặt đã kiểm chứng")
w("")
ab_short = [
    f"- **Bản tin Didi không có số nào trong cửa sổ** (số mới nhất phát hành 01/10 21:02:04Z; không số nào sau 01/10). Liệt kê bằng 4 cách (sơ đồ trang sitemap 54 bài, 5 trang archive 12+12+12+12+6 = 54, trang chủ, dữ liệu archive nội bộ của beehiiv 54/54 published); đọc lại 04/11 02:20Z vẫn 54; đường dẫn đoán chuyển về trang chủ như đối chứng; không có RSS công khai. Có thể sót: số chỉ gửi email, nháp, lên lịch, số sau 04/11 02:20Z.",
    "- **Không kết luận được getcolora.com “đổi” hay “không đổi”**: không trang nào ghi ngày trong cửa sổ; 13/13 phép so khớp mã băm 03/11 so với 04/11 giống hệt; mã dựng web app 15/08; chứng chỉ chỉ gia hạn; bản lưu quá khứ không có (Wayback 3 bản tháng 05/2026, 0 bản trang chủ).",
    f"- **getcolora.com không có blog, press, changelog, community, challenge, events, FAQ, help, about, news, download riêng** (ngoài /support và /legal/*): {R['getcolora_paths']['attempts']} lượt thử ({R['getcolora_paths']['status_200']} trả 200, {R['getcolora_paths']['status_404']} trả 404 như đối chứng), verifier chạy lại 60 đường, tra tên miền (DNS) blog./help./press./community. không có bản ghi. Sót: đường không đoán được; mục sau đăng nhập; ngoài khẳng định nhưng tồn tại: /app, /u/<tên>, beta., admin.",
    "- **Website và Support không liên kết tới mạng xã hội/cộng đồng nào** (8 trang; liên kết ngoài chỉ công cụ đo, Apple, Google Play, AdSense). Sót: liên kết trong app.",
    f"- **didiplums.com không nhắc Colora ở trang nào**: sitemap {R['didiplums_com']['crawl_urls']} URL ({R['didiplums_com']['status_200']} trả 200), verifier tải lại 58 URL: 0 trùng khớp nguyên từ (trang /ohuhu chỉ khớp chuỗi trong hashtag OhuhuColorAndBlend); sơ đồ trang tự khai 0/47 lastmod trong cửa sổ (mới nhất 15/09/2026 17:06Z; người chốt đọc thêm, T2). Sót: nội dung nạp bằng mã chạy sau tương tác; lastmod có thể là mốc dựng lại.",
    "- **Không reel nào của Page Didi trong cửa sổ nhắc Colora** (chú thích 0/3; 182 khung 1 giây + 4 bảng khung + khung đầu/cuối reel 31/10: không giao diện/logo; công cụ nhận lời thoại whisper không ra lời). Sót: chữ phủ dưới 1 giây, Story, bài ẩn.",
    "- **Page “Colora” chỉ có 1 bài trong cửa sổ**: luồng bài khách (5 mục), bản nhúng chính thức (5 mục, mới nhất 21/10) và tab Videos (3 video) cùng kết quả. Sót: bài ẩn; tab Reels trả 404.",
    f"- **Linktree không đổi trong cửa sổ**: cập nhật lần cuối 26/09 13:27:03Z ({vn(R['linktree']['days_before_window_start'], 2)} ngày trước cửa sổ), đọc lại 04/11 giống hệt. Sót: sửa link cũ không đổi ID/updatedAt.",
    "- **Không thấy kênh riêng khác của Colora** trên Threads, X, Pinterest, Reddit, Discord, LinkedIn, Bluesky, Mastodon: Pinterest có đối chứng dương, Reddit qua kho lưu trữ còn mới, LinkedIn 3/4 địa chỉ trang công ty 404 như đối chứng (địa chỉ af10-srl trả 429, không phân biệt được), Mastodon 404 như đối chứng; X @getcolora có thật nhưng 0 bài và website “getcolora.app” không phân giải (chưa có dấu hiệu thuộc Colora); Threads là điểm mù.",
    "- **Tài khoản Reddit của Didi không có bài mới kể từ 15/09/2025** (Arctic Shift: 9 bài; bình luận mới nhất 04/01/2026 nên không hoàn toàn im; PullPush hỏng 521).",
    "- **Không thấy sách/cửa hàng mới của Didi trong cửa sổ** (Winter Cuties chưa lên Amazon/didiplums.com/Linktree/bản tin tới 03/11; checkout.didiplums.com “Coming soon”). Sót: sách pre-order chưa lên trang.",
]
for a in ab_short:
    w(a)
w("")
w("### Giới hạn và bản đồ năng lực")
w("")
w(f"Nguồn số: trình duyệt khách không đăng nhập, bản nhúng chính thức của Facebook, yt-dlp, beehiiv, nhật ký chứng chỉ công khai; {vi(R['fetch_logs']['total'])} yêu cầu có ghi nhật ký. Mọi số phái sinh tính lại bằng `web_recompute.py`. Tuổi bài lúc đọc 3,3–20,2 ngày nên bài mới bị lệch thấp khi so với bài cũ. Số của Page “Colora” chỉ có 9 người theo dõi nên mọi tỷ lệ trên Page này nhạy với vài hành động. Chưa nghe âm thanh bằng tai. Định nghĩa “talking about this” (số người khác nhau tạo “story” về Page trong 7 ngày gần nhất) lấy từ nguồn bên thứ ba cũ (T3: klipfolio.com, practicalecommerce.com, adweek.com), chưa có định nghĩa hiện hành của Meta.")
w("")
w("| Việc | Trạng thái | Ghi chú |")
w("|---|---|---|")
for c in capability_map:
    w(f"| {c['what']} | {c['status']} | {c['note']} |")
w("")
w("### Câu hỏi mở")
w("")
for i, q in enumerate(open_questions, 1):
    w(f"{i}. {q['question']} Thiếu: {q['missing_field']} Nguồn: {q['source_to_get_it']}")
w("")
w("### Điều đáng chú ý (T4 — suy luận, không phải khuyến nghị)")
w("")
w(f"- **T4:** Page Facebook “Colora” trông giống “trang nhà” của quảng cáo hơn là kênh để đăng: 9 người theo dõi, 3 reel trong {vn(R['fb_colora_reel_span_days'])} ngày (24/09, 29/09, 21/10) với 0–1 reaction mỗi reel, nhưng {FC['talking_about_0311_1105Z']}–{FC['talking_about_0411_0222Z']} “talking about this”. Phù hợp với giả thuyết tương tác nằm ở bài quảng cáo (kênh ads_meta: 51 mã quảng cáo dưới Page này). Giả thuyết kiểm chứng được: nếu tương tác đến từ quảng cáo thì chỉ số phải tăng sau các lô quảng cáo mới (30/10 và 02/11 theo kênh ads_meta) dù Page không đăng bài; đứng yên hoặc giảm sau các lô đó sẽ làm giả thuyết yếu đi; cần chuỗi theo ngày (chưa có).")
w(f"- **T4:** Colora xuất hiện trong bản tin theo hai kiểu: số riêng gắn với sự kiện sản phẩm (13/03 beta, 01/09 “coloring studio”, 02/09 Android) và khối quảng bá trong số “free page” hằng tháng (02/04, 10/09, 01/10; hai số “free page” 06/05 và 03/08 không có khối này). Từ 10/09 Colora chỉ được nhắc trong số “free page” (2/2 số “free page” có khối; 0/2 số khác: 15/09, 26/09) — phù hợp với giả thuyết khối cố định là cách bản tin nhắc app sau đợt ra mắt (n nhỏ). Khoảng im {vn(NL['silent_days_to_0411_0220Z'])} ngày nằm trong biên độ lịch sử (trung vị {vn(NL['median_gap_days_all'])} ngày; {NL['n_gaps_ge_silent_run']}/{NL['n_gaps']} khoảng dài hơn), nên chưa đọc được là “dừng chủ động”; số “free page” tháng 11 sẽ cho biết khối có lặp lại không.")
w("- **T4:** Trong cửa sổ, nội dung của Didi xoay quanh Ohuhu và sách giấy Spooky Nights trong khi app có gói chủ đề cùng tên (so khớp tên T3); 0/3 bài nối hai thứ. Phù hợp với giả thuyết Didi dùng kênh của mình cho sách giấy và chỉ nhắc app ở số bản tin “free page”; Story và Linktree (Colora ở link thứ 2) là đường chưa quan sát đủ.")
w("- **T4:** Web app (mã dựng 15/08, chứng chỉ beta từ 10/07), tài khoản @colora trong app (ảnh đại diện 24/03) và trang chia sẻ /u/<tên> cho thấy Colora có một mặt cộng đồng chạy ngoài App Store, nhưng trang chủ không link tới /app và Terms/Cookies (ghi 24/09, 25/08) không nhắc web app. Phù hợp với giả thuyết web app đang ở dạng beta/hỗ trợ chia sẻ hơn là kênh được quảng bá; bị bác nếu có thông báo công khai về web app ở kênh khác (Story, TikTok, ghi chú phiên bản).")
w("- **T4:** Thông điệp “không AI/nghệ sĩ thật” xuất hiện ở điểm chuyển đổi dành riêng cho người đọc bản tin (CPP: “Drawn by real artists, not AI.”) và trong quảng cáo trả tiền theo kênh ads_meta (“A new page every day by a real artist. Never AI.”), nhưng KHÔNG có trong chữ hay hình của 4 bài Facebook trong cửa sổ. Phù hợp với giả thuyết lớp “không AI” dùng ở store/quảng cáo hơn ở nội dung tự nhiên (không trả tiền); một cửa sổ và 4 bài là mẫu nhỏ.")
w("")
md = "\n".join(L) + "\n"
with open(SYN / "section_web.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(md)
print("digest_web.json:", len(json.dumps(digest, ensure_ascii=False)), "chars;", "timeline", len(timeline), "findings", len(findings), "vs_baseline", len(vs_baseline),
      "absences", len(verified_absences), "capability", len(capability_map), "open_questions", len(open_questions), "numbers", len(numbers_used), "corrections", len(corrections_applied))
print("section_web.md: lines =", md.count("\n"), "chars =", len(md))
