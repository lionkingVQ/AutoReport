#!/usr/bin/env python3
"""Kênh earned — dựng digest_earned.json + section_earned.md từ (a) recompute_earned_output.json (số tính lại từ dữ liệu thô),
(b) kết quả thu thập (earned/result.json, items.csv) và (c) kết quả kiểm chứng (đã áp: confirmed/corrected/missed).
Mọi số phái sinh lấy từ R (đầu ra recompute); số gốc của mục (điểm, lượt xem...) lấy từ result.json / file kiểm chứng.
Chạy:  PROJECT_CODE=AA python -I -X utf8 synthesis/_scripts/build_digest_earned.py   (PYTHONIOENCODING=utf-8)
Không gọi mạng. Không sửa file của agent thu thập/kiểm chứng."""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SYN = HERE.parent
RES = SYN.parent
R = json.loads((HERE / "recompute_earned_output.json").read_text(encoding="utf-8"))
RJ = json.loads((RES / "earned" / "result.json").read_text(encoding="utf-8"))
ITEMS = {i["id"]: i for i in RJ["items"]}


def n(x) -> str:
    return f"{x:,}".replace(",", ".")


def d1(x) -> str:
    return f"{x:.1f}".replace(".", ",")


def d2(x) -> str:
    return f"{x:.2f}".replace(".", ",")


# ───────────────────────────── số dùng nhiều lần
L = R["reddit_listing"]
CP, CC = L["r/Coloring|posts"]["items"], L["r/Coloring|comments"]["items"]
AP, AC = L["r/AdultColoring|posts"]["items"], L["r/AdultColoring|comments"]["items"]
LIST_ALL = R["misc"]["reddit_listed_items_all"]
assert LIST_ALL == CP + CC + AP + AC == 6432
TT = R["tiktok_v01"]
FBD, FBC = R["fb_didi_reels"], R["fb_colora_reels"]
DS = R["reddit_didi_sample"]
NL, OA, FA = R["newsletter"], R["ohuhu_atom"], R["reddit_founder_account"]
EN = R["engines"]["by_engine"]
HN = R["hacker_news"]
TWO = R["two_read_dates"]
DL = R["deltas"]
RM = R["reddit_app_mentions"]
KW = R["reddit_keyword_sweeps"]
FD = R["feeds_0411"]
TD = R["tiktok_discover"]

# ───────────────────────────── MỐC THỜI GIAN
GIO = {"earned10": "9 giờ 1 phút", "earned11": "5 giờ 17 phút"}
assert DL["earned10_to_window_end"]["hms"].startswith("0d09h01m") and DL["earned11_to_window_end"]["hms"].startswith("0d05h17m")


def T(date_utc, in_window, actor, event, tier, refs, url, verification, colora_related, key, boundary=False, date_basis="", note="", metrics_read=""):
    return {"date_utc": date_utc, "in_window": in_window, "actor": actor, "event": event, "tier": tier, "refs": refs, "url": url,
            "verification": verification, "colora_related": colora_related, "same_event_key": key, "boundary_flag": boundary,
            "date_basis": date_basis, "metrics_read": metrics_read, "note": note}


IN = [
    T("2026-10-14T03:37:57Z", True, "third_party",
      "Creator nhỏ đăng video TikTok 7 giây tô một trang sách Didi Plums bằng marker Ohuhu, ghi công “Ilustradora: @didiplums” và “Marcadores: @Ohuhuart”; chú thích không nhắc Colora (chưa xem khung hình).",
      "T2", ["earned-v02"], "https://www.tiktok.com/@abotellod_crafts/video/7696362652431355142", "missed-by-collector", "indirect",
      "third_party-2026-10-14-0337-tiktok-post", date_basis="timestamp nền tảng (yt-dlp)",
      metrics_read="597 lượt xem · 47 thích · 5 bình luận · 2 chia sẻ (đọc 04/11, theo tóm tắt kiểm chứng; kênh tt_yt ghi 591 lượt xem ở 03/11 cho cùng video ttx-01)",
      note="Mục sót do kiểm chứng. Ngày và định danh khớp kênh tt_yt (ttx-01, cùng timestamp); số 04/11 chỉ có trong tóm tắt kiểm chứng, không có file thô. Giống nhóm “indirect”: nhắc Didi Plums/sách giấy, không nhắc app."),
    T("2026-10-14T19:53:28Z", True, "third_party",
      f"Creator nhỏ đăng video TikTok {TT['duration_s']} giây (chú thích tiếng Tây Ban Nha, lời thoại tiếng Anh) giới thiệu Colora là “a social network made for those who love coloring”: quay màn hình app (Página de hoy của Didi Plums, bảng tin Siguiendo/Para ti, Libros, Generador de paletas Ohuhu, Buddy Coloring, thử thách), “Disponible solo para Apple”, ghi công “Autora: @didiplums”; không #ad.",
      "T1", ["earned-v01"], "https://www.tiktok.com/@abotellod_crafts/video/7696614039245344018", "missed-by-collector", "yes",
      "third_party-2026-10-14-1953-tiktok-video", date_basis="timestamp nền tảng yt-dlp 1792007608 (id>>32 cho 19:53:20Z)",
      metrics_read=f"{n(TT['views'])} lượt xem · {n(TT['likes'])} thích · {TT['comments']} bình luận · {TT['shares']} chia sẻ · {TT['saves']} lưu (đọc 04/11; tuổi {d1(TT['age_days_at_read_0411'])} ngày)",
      note="Mục sót do kiểm chứng; người chốt đã mở lại bảng 41 khung + lời thoại whisper. Quan hệ thương mại giữa creator và Colora/Didi Plums không xác định (T4); kênh tt_yt ghi isAd=false, không #ad. Tên creator chỉ nằm trong URL (định vị bằng chứng)."),
    T("2026-10-14T21:13:37Z", True, "founder",
      "Didi Plums đăng reel Facebook 75,3 giây mở hộp Ohuhu Advent Calendar 2026: “Gifted by @ohuhuart”, mã DIDIPLUMS10 giảm giá trên website Ohuhu; chú thích không nhắc Colora (chưa xem video).",
      "T2", ["earned-v04"], "https://www.facebook.com/reel/1756362522084210/", "missed-by-collector", "no",
      "founder-2026-10-14-2113-reel", date_basis="creation_time epoch do trang reel Facebook trả",
      metrics_read="không đọc được lượt xem (trang không trả play_count)",
      note="Mục sót do kiểm chứng; cùng sự kiện với reel IG 14/10 21:13:30Z của kênh ig (đăng chéo). Trả lời một phần câu hỏi mở về Advent Calendar Ohuhu và Didi."),
    T("2026-10-15T14:43:25Z", True, "third_party",
      "Người dùng đăng gallery các trang đã tô trong sách giấy “Summer Cuties” của Didi Plums (bản phụ đề tiếng Phần Lan) bằng Ohuhu Honolulu (r/ColoringCozy); đã xem 4 ảnh: trang sách giấy tô marker, không có giao diện app.",
      "T1", ["earned-01"], ITEMS["earned-01"]["url"], "confirmed", "indirect",
      "third_party-2026-10-15-1443-reddit-post", date_basis="created-timestamp trên trang thread; khớp Arctic Shift",
      metrics_read="9 điểm · 6 bình luận (đọc 04/11 = 03/11)",
      note="Tầng T2 → T1 theo kiểm chứng (kiểm chứng xem 4 ảnh rồi xoá ảnh theo luật dữ liệu cá nhân; người chốt không mở lại). Bình luận tải được trên trang không có chữ Colora."),
    T("2026-10-16T19:24:31Z", True, "third_party",
      "Trang thư mục tự động của MWM về Colora (trang tự ghi “not an official page”): Downloads 10k+, User Rating 4,7/5, Total Ratings 424 (04/11; 411 ở 03/11), “Outside top 30 · US Free · Lifestyle”; FAQ “Colora is not affiliated with, endorsed, or sponsored by Ohuhu.” Ngày là metadata sửa trang, không phải ngày đăng.",
      "T1 (số: T3)", ["earned-02"], ITEMS["earned-02"]["url"], "corrected", "yes",
      "third_party-2026-10-16-1924-directory-page", date_basis="article:modified_time (metadata tự động; không đổi khi số ratings đổi từ 411 sang 424)",
      metrics_read=f"Total Ratings {TWO['mwm_total_ratings_0311']} (03/11) → {TWO['mwm_total_ratings_0411']} (04/11): +{TWO['mwm_delta']} (+{d1(TWO['mwm_delta_pct'])}%)",
      note="Đã sửa 411 → 424; in_window chỉ “theo metadata”. “Color Pop” ở chân trang MWM là mục “Our apps” của MWM, không phải của Colora. Người chốt đã mở lại ảnh trang."),
    T("2026-10-17T18:50:58Z", True, "third_party",
      "Bình luận trong thread “Picking color palettes” (r/AdultColoring): “didiplums has a palette generator for Ohuhu markers if you have those. You can even specify which set you have.” — không nhắc app.",
      "T1", ["earned-03"], ITEMS["earned-03"]["url"], "confirmed", "indirect",
      "third_party-2026-10-17-1850-reddit-comment", date_basis="thuộc tính ts của bình luận; khớp Arctic Shift",
      metrics_read="bình luận 2 điểm (kiểm chứng ghi 1 điểm ở Arctic); thread 4 điểm · 3 bình luận (04/11)",
      note=f"Thread đăng 10:10:36Z; bình luận sau {DL['reddit_thread_to_comment_earned03']['hms']}. Công cụ web của Didi; app có màn “Generador de paletas Ohuhu” (T1 qua video earned-v01)."),
    T("2026-10-18T18:11:18Z", True, "third_party",
      "Bình luận trong thread hỏi cách chọn marker cho palette (r/Coloring): “I enjoy Colora and Marker Muse…” — mục DUY NHẤT nêu tên app trong các bình luận/bài đã liệt kê của r/Coloring và r/AdultColoring.",
      "T1", ["earned-04"], ITEMS["earned-04"]["url"], "confirmed", "yes",
      "third_party-2026-10-18-1811-reddit-comment", date_basis="thuộc tính ts của bình luận; khớp Arctic Shift",
      metrics_read="bình luận 1 điểm; thread 2 điểm · 2 bình luận (04/11 = 03/11)",
      note=f"Thread đăng 17:57:09Z (người hỏi không nhắc app); bình luận sau {DL['reddit_thread_to_comment_earned04']['hms']}. Bản lưu Arctic không có cờ sửa nên là nguyên bản. Tài khoản thường, không lưu tên; liên hệ với Colora không xác định (T4)."),
    T("2026-10-19T14:55:22Z", True, "third_party",
      "Người dùng đăng gallery 3 ảnh trang sách giấy tô marker chủ đề mùa thu (r/Coloring); chữ “I’ve really been enjoying Didi Plums coloring books.”; không có giao diện app.",
      "T1", ["earned-05"], ITEMS["earned-05"]["url"], "confirmed", "indirect",
      "third_party-2026-10-19-1455-reddit-post", date_basis="created-timestamp trên trang thread",
      metrics_read="48 điểm · 1 bình luận (04/11 = 03/11)",
      note="Tầng T2 → T1 theo kiểm chứng (đã xem 3 ảnh)."),
    T("2026-10-21T03:06:36Z", True, "third_party",
      "Người dùng đăng ảnh một trang sách giấy tô marker (kẹp giấy, ống bút, bảng màu bên cạnh), tiêu đề “Galaxy Sky in Didi Plums Summer Cuties” (r/Coloring); không có giao diện app.",
      "T1", ["earned-06"], ITEMS["earned-06"]["url"], "confirmed", "indirect",
      "third_party-2026-10-21-0306-reddit-post", date_basis="created-timestamp trên trang thread",
      metrics_read="39 điểm · 0 bình luận (04/11 = 03/11)", note="Thu thập và kiểm chứng đều đã xem ảnh."),
    T("2026-10-21T16:25:00Z", True, "colora",
      "Page Facebook “Colora” (App Page, 9 follower; AF10 S.R.L. quản lý) đăng reel 25,3 giây “POV: you finally found a coloring app that doesn’t stress you out”: iPad, Apple Pencil chạm biểu tượng Colora, tô tranh ly pumpkin spice latte bằng dải màu và bánh xe màu; không lời, không CTA.",
      "T1", ["earned-07"], "https://www.facebook.com/reel/1108548268761499/", "confirmed", "yes",
      "colora-2026-10-21-1624-reel", date_basis="creation_time epoch 2026-10-21T16:25:00Z (khớp đổi UTC+7 → UTC của agent thu thập)",
      metrics_read=f"{FBC['views_seen_in_screenshot_0411']['2026-10-21']} lượt xem trên tab Reels (ảnh chụp 04/11; người chốt đọc từ ảnh); Page 9 follower (03/11 = 04/11)",
      note=f"Kênh của chính Colora (ngoài nhóm earned), ghi để tránh sót; cùng reel IG 21/10 16:24:53Z của kênh ig (chênh {DL['colora_ig_vs_fb_reel_21_10']['hms']}). Tầng T2 → T1 (đã xem 25 khung; whisper 0 đoạn). Tab Reels liệt kê 3 reel: sửa nhận định “chỉ thấy 1 bài”."),
    T("2026-10-21T20:39:50Z", True, "founder",
      "Didi Plums đăng reel Facebook 41,4 giây tô trang “pool party” trong sách giấy Spooky Nights (“available on Amazon”); chú thích không nhắc Colora (chưa xem video).",
      "T2", ["earned-v05"], "https://www.facebook.com/reel/2634175240387375/", "missed-by-collector", "no",
      "founder-2026-10-21-2039-reel", date_basis="creation_time epoch do trang reel Facebook trả",
      metrics_read="không đọc được lượt xem", note="Mục sót do kiểm chứng; cùng sự kiện với reel IG 21/10 20:39:44Z của kênh ig."),
    T("2026-10-29T08:48:43Z", True, "partner",
      "Ohuhu (IG @ohuhuart, 546K follower) công bố Ohuhu Art Advent Calendar 2026 có hàng ở EU/UK: ảnh bìa “NOW IN EU & UK … WHILE SUPPLIES LAST • NO RESTOCKS”, chú thích “Stock is limited, and there won’t be a restock.”; không nhắc Didi Plums hay Colora.",
      "T1", ["earned-08"], "https://www.instagram.com/p/DfEnWX4z8Kz/", "confirmed", "no",
      "partner-2026-10-29-0848-ig-post", date_basis="giải mã mã bài IG (media id → 08:48:43Z); khớp bài Verge cùng ngày",
      metrics_read=f"{TWO['ig_ohuhuart_likes_0411']} thích · {TWO['ig_ohuhuart_comments_0411']} bình luận (04/11); 03/11: {TWO['ig_ohuhuart_likes_0311']}/{TWO['ig_ohuhuart_comments_0311']} (+{TWO['likes_delta']} thích, +{TWO['comments_delta']} bình luận)",
      note="Người chốt đã mở lại ảnh bìa. 120 bình luận chưa đọc được (trang nhúng không hiện bình luận)."),
    T("2026-10-29T15:03:33Z", True, "third_party",
      "Verge Magazine (báo Anh) đăng bài PR “OHUHU LAUNCHES 2026 CHRISTMAS ADVENT CALENDAR WITH 72+ ART MARKERS AND FESTIVE DIY PROJECTS!” (24 hộp, £99.99); toàn văn không nhắc Didi Plums hay Colora; nhúng đúng bài IG @ohuhuart 29/10.",
      "T1", ["earned-09"], ITEMS["earned-09"]["url"], "confirmed", "no",
      "third_party-2026-10-29-1503-press", date_basis="article:published_time = JSON-LD datePublished = dateModified (+00:00)",
      metrics_read="0 bình luận trên trang (03/11; chưa kiểm lại 04/11)", note="Người chốt đã mở lại ảnh đầu trang. Verge đăng sau bài IG của Ohuhu 6 giờ 14 phút."),
    T("2026-10-30T16:24:28Z", True, "third_party",
      "Creator nhỏ đăng video TikTok tô tranh Halloween bằng “DidiPlums Ohuhu Generator Palette” (công cụ tạo bảng màu của Didi Plums); chú thích không nhắc Colora (chưa mở video ở kênh earned).",
      "T2", ["earned-v03"], "https://www.tiktok.com/@holly_hobby74/video/7702497578247523597", "missed-by-collector", "indirect",
      "third_party-2026-10-30-1625-tiktok-video", date_basis="id bài TikTok (id>>32); kênh tt_yt ghi timestamp nền tảng 16:25:04Z",
      metrics_read="32 thích (thẻ TikTok discover, 04/11)",
      note="Mục sót do kiểm chứng; kênh tt_yt (tt-08) đã mở video: không hiện app Colora. Không xác định công cụ là web colors.didiplums.com hay màn trong app (T4)."),
    T("2026-10-31T14:58:32Z", True, "third_party",
      "Người dùng đăng gallery 2 trang đầu tiên tô trong “90’s Cuties” của Didi Plums (r/Coloring); đã xem 2 ảnh: sách giấy (“ROLLER DISCO”, trang điện thoại bàn “1986”), không có giao diện app.",
      "T1", ["earned-10"], ITEMS["earned-10"]["url"], "confirmed", "indirect",
      "third_party-2026-10-31-1458-reddit-post", boundary=True, date_basis="created-timestamp trên trang thread",
      metrics_read="89 điểm · 11 bình luận (04/11 = 03/11; Arctic cũ: 82 điểm/6 bình luận)",
      note=f"Sát biên: cách hết cửa sổ {GIO['earned10']}. Tầng T2 → T1 theo kiểm chứng. 10/11 bình luận tải được không có chữ Colora."),
    T("2026-10-31T18:42:43Z", True, "founder",
      "Didi Plums đăng reel Facebook 41 giây “One last spooky night…” tô marker trang Spooky Nights (đã xem 41 khung: sách giấy, bút “Ohuhu Art Marker”, không có giao diện app); chú thích đầy đủ không nhắc Colora, kết bằng “available on Amazon”.",
      "T1", ["earned-11"], "https://www.facebook.com/reel/1454396256243395/", "corrected", "no",
      "founder-2026-10-31-1842-reel", boundary=True, date_basis="creation_time epoch 2026-10-31T18:42:43Z",
      metrics_read="Page Didi 3,6K follower (04/11 = 03/11)",
      note=f"Sát biên: cách hết cửa sổ {GIO['earned11']}. Đã sửa: mentions_colora unknown → no; T2 → T1; 18:42:00Z → 18:42:43Z. Cùng sự kiện với reel IG 31/10 18:42:41Z (kênh ig)."),
]

ANCHORS = [
    T("2026-08-22T23:04:55Z", False, "third_party",
      "[Mốc neo Reddit] Bình luận dưới thread tô màu rất nổi (1.747 điểm · 48 bình luận, r/Coloring): “Ples consider posting on colora app too for completed pages”. ĐÃ SỬA: 23:04:55Z là lúc đăng bình luận; câu nhắc Colora được thêm khi sửa sau đó (bản lưu Arctic 24 giây sau khi đăng không có câu này, cờ is_edited ở bản lưu thứ hai).",
      "T1 (thời điểm sửa: T3)", ["earned-21"], ITEMS["earned-21"]["url"], "corrected", "yes",
      "third_party-2026-08-22-2304-reddit-comment", date_basis="ts của bình luận (ngày đăng); câu nhắc Colora xuất hiện giữa 2026-08-22T23:05:19Z và 2026-08-24T11:05:09Z",
      note="Không xác định người viết có liên hệ Colora hay không (T4). Bản lưu dùng cho đường liệt kê không từ khoá có thể bỏ sót các bình luận được sửa để thêm Colora."),
    T("2026-09-02", False, "founder",
      "[Mốc neo bản tin] Bản tin Didi Plums “Colora is now on Android! PLUS: your coloring friends all in the same place” (02/09/2026).",
      "T2", ["earned-v10"], "https://didiplums.beehiiv.com/p/colora-is-now-on-android", "missed-by-collector", "yes",
      "founder-2026-09-02-newsletter", date_basis="nhãn ngày archive “Sep 02, 2026” + lastmod sitemap 2026-09-02 (không rõ giờ)",
      note="Mục sót do kiểm chứng (bài có tiêu đề nêu Colora, agent thu thập không liệt kê); chỉ đọc tiêu đề và ngày, chưa mở thân bài."),
    T("2026-09-07T06:45:22Z", False, "third_party",
      "[Mốc neo Reddit] Bình luận trong thread “Blending alcohol markers” (r/Ohuhu): “I use the Colora app”.",
      "T1", ["earned-20"], ITEMS["earned-20"]["url"], "confirmed", "yes",
      "third_party-2026-09-07-0645-reddit-comment", date_basis="ts của bình luận; khớp Arctic Shift", metrics_read="1 điểm; thread 9 điểm · 9 bình luận"),
    T("2026-09-07T13:49:24Z", False, "platform",
      "[Mốc neo Apple] Story biên tập “The Best Coloring Apps” (US) liệt kê 11 app (Lake, Disney Coloring World, Pigment, My Little Pony Color By Magic, Barbie Color Creations, Crayola Create and Play, Marvel: Color Your Own, Colorfy, Miyako Coloring Book, Colorgram, Colorest); không có Colora.",
      "T1", ["earned-19"], ITEMS["earned-19"]["url"], "confirmed", "no",
      "platform-2026-09-07-1349-apple-story", date_basis="JSON-LD datePublished = dateModified (không đổi tới 04/11)", note="Người chốt đã mở lại ảnh trang: 11 app, không có Colora."),
    T("2026-09-24T23:59:21Z", False, "colora",
      "[Mốc neo Page Facebook Colora] Reel 33,1 giây “My new evening routine: phone on silent, lights down, and Colora open”.",
      "T2", ["earned-v07"], "https://www.facebook.com/reel/928602029909525/", "missed-by-collector", "yes",
      "colora-2026-09-24-2359-reel", date_basis="creation_time epoch", metrics_read=f"{FBC['views_seen_in_screenshot_0411']['2026-09-24']} lượt xem trên tab Reels (ảnh chụp 04/11)",
      note="Mục sót do kiểm chứng (tab Reels công khai liệt kê 3 reel của Page)."),
    T("2026-09-26T16:31:52Z", False, "founder",
      "[Mốc neo bản tin] Bản tin “It’s Blending o’clock!”: Didi hợp tác Ohuhu cho thử thách #OhuhuColorAndBlend (trang tô miễn phí, giải Honolulu 2S 120 màu, công bố 10/10); thân bài không nhắc Colora (chữ Colora chỉ ở danh sách bài khác cuối trang).",
      "T1", ["earned-17"], ITEMS["earned-17"]["url"], "confirmed", "no",
      "founder-2026-09-26-1631-newsletter", date_basis="JSON-LD datePublished"),
    T("2026-09-29T17:20:42Z", False, "colora",
      "[Mốc neo Page Facebook Colora] Reel 43,5 giây “My little escape for tonight: Athens, headphones on, and Colora open” (ASMR).",
      "T2", ["earned-v06"], "https://www.facebook.com/reel/1372442934657659/", "missed-by-collector", "yes",
      "colora-2026-09-29-1720-reel", date_basis="creation_time epoch", metrics_read=f"{FBC['views_seen_in_screenshot_0411']['2026-09-29']} lượt xem trên tab Reels (ảnh chụp 04/11)",
      note="Mục sót do kiểm chứng; trùng độ dài (43,5 giây) với reel IG 29/09 17:20:33Z của kênh ig. Bác khẳng định “chỉ thấy 1 bài” của agent thu thập."),
    T("2026-09-30T09:14:00Z", False, "partner",
      "[Mốc neo blog Ohuhu] “Ohuhu Spooky Doors 2026: Create, Unlock & Win” (thử thách mạng xã hội, mở 01/10); không nhắc Colora/Didi.",
      "T1", ["earned-16"], ITEMS["earned-16"]["url"], "confirmed", "no",
      "partner-2026-09-30-0914-blog", date_basis="Atom feed published 02:14:00-07:00"),
    T("2026-10-01T04:05:52Z", False, "third_party",
      "[Mốc neo TikTok] Creator nhỏ đăng bài ảnh “Two cozy pages colored digitally in the Colora app by Didi Plums.” (#ColoraApp #DigitalColoring #DidiPlums).",
      "T2", ["earned-15"], ITEMS["earned-15"]["url"], "confirmed", "yes",
      "third_party-2026-10-01-0405-tiktok-photo", date_basis="id bài (id>>32 = 04:05:52Z); yt-dlp 04/11 ghi timestamp 04:06:12Z",
      metrics_read="153 lượt xem · 9 tim · 3 bình luận · 0 chia sẻ (04/11 = 03/11)", note="Chỉ tải được âm thanh (bài ảnh), chưa xem ảnh nên giữ T2."),
    T("2026-10-01T21:02:04Z", False, "founder",
      "[Mốc neo bản tin] Bản tin Didi “Your October’s free page is finally here”: trang tô miễn phí tháng 10, bình chọn bìa Winter Cuties và khối “Meet Colora, my digital coloring app…” kèm “Get Colora now on the App Store and start your first page today!”. Bài MỚI NHẤT của bản tin đến 04/11.",
      "T1", ["earned-14"], ITEMS["earned-14"]["url"], "confirmed", "yes",
      "founder-2026-10-01-2102-newsletter", date_basis="JSON-LD datePublished", note="Người chốt đã mở lại ảnh khối cuối thư."),
    T("2026-10-05T20:49:32Z", False, "third_party",
      "[Mốc neo Reddit] Bình luận của người đăng thread “Digital coloring” (r/Coloring; ảnh thread là giao diện app Colora trên máy tính bảng theo kiểm chứng) trả lời “What app is this?”: link App Store, “free or premium pages from Didi plum”, “I just pay the 2.99 weekly”, tải ảnh lên để tô.",
      "T1 (giá: T3)", ["earned-13"], ITEMS["earned-13"]["url"], "confirmed", "yes",
      "third_party-2026-10-05-2049-reddit-comment", date_basis="ts của bình luận", metrics_read="bình luận 3 điểm; thread 26 điểm · 6 bình luận",
      note="Giá “2.99 weekly” do người dùng nêu; IAP Weekly $4,99 ở store 17/10 và 03/11, nhưng báo cáo nội bộ 17/10 ghi $2,99 (kênh ios) — chưa giải thích được."),
    T("2026-10-12T10:27:46Z", False, "partner",
      "[Mốc neo blog Ohuhu] “Meet Ohuhu Honolulu 2S: The Chisel Tip, with a Softer Touch” — bài MỚI NHẤT của blog Ohuhu đến 04/11 (Atom 30 mục; 0 bài trong cửa sổ); không nhắc Colora/Didi.",
      "T1", ["earned-12"], ITEMS["earned-12"]["url"], "confirmed", "no",
      "partner-2026-10-12-1027-blog", date_basis=f"Atom feed published 03:27:46-07:00; cách đầu cửa sổ {DL['ohuhu_blog_last_to_window_start']['hms']} (> 12 giờ nên không gắn boundary_flag)"),
    T("2026-03-28T05:58:31Z", False, "third_party",
      "[Mốc neo TikTok] Creator nhỏ: “So recently, I found this app called Colora it’s a great app for coloring check out the apps creator @didiplums”.",
      "T2", ["earned-v08"], "https://www.tiktok.com/@nataliescoloring3/video/7622181872256306446", "missed-by-collector", "yes",
      "third_party-2026-03-28-0558-tiktok-video", date_basis="id bài (id>>32)", metrics_read="26 thích (thẻ TikTok discover, 04/11)",
      note="Mục sót do kiểm chứng; cho thấy creator ngoài nhắc Colora từ tháng 03 (10 ngày sau khi phát hành iOS)."),
    T("2026-05-19T15:18:14Z", False, "third_party",
      "[Mốc neo TikTok] Creator tiếng Tây Ban Nha: “Te enseño a utilizar Colora” (#colora #app #coloring).",
      "T2", ["earned-v09"], "https://www.tiktok.com/@albipalette/video/7641622540439309590", "missed-by-collector", "yes",
      "third_party-2026-05-19-1518-tiktok-video", date_basis="id bài (id>>32)", metrics_read="127 thích (thẻ TikTok discover, 04/11)", note="Mục sót do kiểm chứng."),
]
TIMELINE = IN + ANCHORS

# kiểm nhất quán đếm
inw = [t for t in TIMELINE if t["in_window"]]
anc = [t for t in TIMELINE if not t["in_window"]]
assert len(inw) == R["collector"]["n_in_window"] + R["verification"]["missed_in_window"] == 16, len(inw)
assert len(anc) == 14
by_actor = collections.Counter(t["actor"] for t in inw)
by_rel = collections.Counter(t["colora_related"] for t in inw)
assert dict(by_actor) == {"third_party": 11, "founder": 3, "partner": 1, "colora": 1}, by_actor
assert dict(by_rel) == {"indirect": 7, "yes": 4, "no": 5}, by_rel
assert sum(1 for t in inw if t["boundary_flag"]) == 2
per_day = collections.Counter(t["date_utc"][:10] for t in inw)
days_with = len(per_day)
days_without = R["misc"]["in_window_days_total"] - days_with
assert days_with == 10 and days_without == 9
anchors_by_src = {"Reddit": 3, "Bản tin Didi": 3, "TikTok người khác": 3, "Page Facebook Colora": 2, "Blog Ohuhu": 2, "Apple story": 1}
assert sum(anchors_by_src.values()) == len(anc)
assert all(len(set(t["same_event_key"] for t in TIMELINE if t["same_event_key"] == k)) == 1 for k in {t["same_event_key"] for t in TIMELINE})
assert len({t["same_event_key"] for t in TIMELINE}) == len(TIMELINE)   # không trùng khoá trong cùng kênh

# ───────────────────────────── PHÁT HIỆN
FINDINGS = [
    {
        "claim": "Trong phạm vi các nguồn của kênh earned, 13–31/10/2026 (UTC) không thấy bài báo/PR/thông cáo, danh sách “best apps”, bài Hacker News/Product Hunt/Indie Hackers/Medium/Substack nào nhắc Colora; người ngoài tạo nội dung nêu tên app ở đúng 2 mục: 1 bình luận Reddit (18/10) và 1 video TikTok (14/10); thêm 1 trang thư mục tự động (MWM) và 1 reel Facebook của chính Colora.",
        "evidence": f"Đường đã chạy: Google News RSS (11 truy vấn thu thập + 4 truy vấn × 10 vùng/ngôn ngữ kiểm chứng) và Bing News: {R['news']['collector_rows']} dòng, {R['news']['collector_in_window_rows']} dòng có ngày trong cửa sổ, 0 dòng về app; {R['listicles']['n_pages']} trang danh sách best apps tải về ({R['listicles']['n_pages_dated_in_window']} trang có dấu ngày trong cửa sổ), 0 trang nêu Colora; Hacker News {n(HN['collector_total_fuzzy_hits'])} và {n(HN['verifier_total_fuzzy_hits'])} hit mờ ở hai lần quét, 0 trúng chữ; Atom Product Hunt {R['producthunt_atom']['n_entries']} mục; liệt kê Reddit {n(LIST_ALL)} mục (r/Coloring, r/AdultColoring). Hai mục người ngoài nêu tên app: bình luận Reddit 18/10 18:11Z (trang thread đã mở; 1 điểm) và video TikTok 14/10 19:53Z (đã xem 41 khung, OCR + whisper).",
        "tier": "T1 (nội dung từng mục) / T2 (số) / T3 (thư mục MWM)",
        "confidence": "trung bình",
        "confidence_note": "cao cho sự tồn tại, ngày và nội dung của từng mục đã thấy; trung bình cho phần phủ định (liệt kê đủ chỉ ở 2 subreddit; mạng cần đăng nhập không kiểm được); chỉ đúng cho kênh earned — kênh tt_yt ghi thêm bài TikTok khác của một creator khác nhắc Colora trong cửa sổ.",
        "alternative_explanations": "Báo sau tường phí, blog nhỏ chưa được lập chỉ mục, tin tiếng khác, bài trên X/Threads/Facebook nhóm/Pinterest (cần đăng nhập), bình luận Reddit được sửa sau khi đăng, subreddit chưa liệt kê.",
        "data_needed": "Danh sách đầy đủ bình luận Reddit có chữ Colora theo ngày ở r/Ohuhu, r/ColoringCozy, r/AlcoholMarkers (Arctic Shift liệt kê theo ngày, thử lại khi hết timeout); X/Threads/Facebook nhóm/Pinterest (cần đăng nhập — không có đường công khai).",
        "refs": ["earned-02", "earned-04", "earned-07", "earned-v01"],
    },
    {
        "claim": f"Video TikTok 14/10 của một creator nhỏ là mục có tiếp cận lớn nhất trong kênh earned: {n(TT['views'])} lượt xem · {n(TT['likes'])} thích · {TT['comments']} bình luận · {TT['shares']} chia sẻ · {TT['saves']} lưu ở 04/11, và là bản trình diễn app đầy đủ nhất do người ngoài làm.",
        "evidence": f"T1: đã xem 41 khung 1 giây, đọc OCR và lời thoại whisper — màn hình app (Página de hoy của Didi Plums, bảng tin Siguiendo/Para ti, Libros, “Generador de paletas Ohuhu”, Buddy Coloring, thử thách “Two toned challenge”, “Northern Lights Challenge”); lời thoại “it’s like a social network made for those who love coloring”; “Disponible solo para Apple”, ghi công “Autora: @didiplums”, không #ad. Tỷ lệ trên lượt xem: thích {d2(TT['like_per_view_pct'])}%, lưu {d2(TT['save_per_view_pct'])}%, chia sẻ {d2(TT['share_per_view_pct'])}%, bình luận {d2(TT['comment_per_view_pct'])}% (tuổi {d1(TT['age_days_at_read_0411'])} ngày; 03/11 theo kênh tt_yt: 8.493 → +{TT['delta_views_0311_to_0411']} lượt, +{d2(TT['delta_views_pct'])}%). Nền 17/10 không thấy video này: mẫu 217 dòng creator có 3 dòng Colora, cả 3 của người sáng lập; nay thấy ≥4 video TikTok bên thứ ba nêu Colora (28/03, 19/05, 01/10, 14/10).",
        "tier": "T1 (nội dung) / T2 (số tại 04/11)",
        "confidence": "cao",
        "confidence_note": "cao cho nội dung và số ngày đọc; thấp cho động cơ và quan hệ giữa creator với Colora/Didi Plums.",
        "alternative_explanations": "Nội dung có hỗ trợ không công bố (quà tặng/hợp đồng) hoặc người hâm mộ tự phát; không có #ad và cờ isAd=false (kênh tt_yt) không chứng minh không có quan hệ; Didi Plums được ghi công nên có thể đã chia sẻ lại (không kiểm được).",
        "data_needed": "57 bình luận và phản hồi/ghim của chủ video; danh sách video gần nhất của tài khoản (kiểm chứng ghi trong 40 video chỉ 1 video nhắc Colora — không có file thô); chuỗi lượt xem theo ngày.",
        "refs": ["earned-v01", "earned-v02", "earned-15", "earned-v08", "earned-v09"],
    },
    {
        "claim": "Nội dung của người ngoài xoay quanh Didi Plums (sách giấy, công cụ bảng màu) hơn là quanh app: trong cửa sổ, 7/11 mục bên thứ ba nhắc Didi Plums mà không nêu tên app; mẫu 89 mục Reddit nhắc Didi có 0 mục nêu tên Colora.",
        "evidence": f"Trong cửa sổ, 11 mục bên thứ ba: 3 nêu tên Colora (MWM, Reddit 18/10, TikTok 14/10), 7 nhắc Didi không nêu app (5 Reddit: 4 bài sách giấy 15/10, 19/10, 21/10, 31/10 + 1 bình luận công cụ bảng màu 17/10; 2 TikTok), 1 (Verge) không nhắc cả hai. Mẫu Reddit từ tìm kiếm ({DS['n_total']} mục: {DS['n_comments']} bình luận, {DS['n_posts']} bài; 07/2024–10/2026): {DS['n_flag_palette_generator']} bình luận gắn cờ palette generator ({DS['n_text_has_palette_word']} có chữ “palette” trong nội dung lưu), {DS['n_link_colors_didiplums']} mục dẫn colors.didiplums.com, 0 mục nêu Colora; riêng {DS['n_after_ios_launch_2026_03_18']} mục từ 18/03/2026 (ngày phát hành iOS): {DS['n_after_launch_palette_tool_union']} mục nhắc công cụ bảng màu của Didi ({DS['n_after_launch_flag_palette']} gắn cờ palette ∪ {DS['n_after_launch_link_colors']} dẫn link công cụ web, hợp sau khử trùng), {DS['n_after_launch_link_appstore']} mục dẫn App Store, {DS['n_after_launch_name_colora']} mục nêu Colora.",
        "tier": "T1 (từng mục) / T4 (diễn giải)",
        "confidence": "trung bình",
        "confidence_note": "mẫu từ tìm kiếm Reddit (tìm kiếm tự sửa “colora” thành “colors”), không ngẫu nhiên và không phải tổng thể.",
        "alternative_explanations": "Quy tắc tự quảng cáo của subreddit; app chỉ có iOS (Android từ 02/09 theo bản tin Didi) nên người dùng Android nhắc công cụ web miễn phí; công cụ web có từ 07/2025, trước app; mẫu 89 mục được chọn bằng cụm “didi plums” nên thiên về bài nhắc Didi.",
        "data_needed": "Danh sách đầy đủ bình luận Reddit có chữ Colora theo ngày để so với danh sách nhắc Didi cùng ngày (Arctic Shift liệt kê theo ngày, các subreddit chưa liệt kê).",
        "refs": ["earned-01", "earned-03", "earned-05", "earned-06", "earned-10", "earned-v02", "earned-v03", "earned-04"],
    },
    {
        "claim": "Quan hệ Ohuhu–Didi hiện công khai ở phía Didi (quà tặng và mã giảm giá cho Advent Calendar 2026, 14/10) nhưng không hiện ở phía Ohuhu và báo chí (29/10); mô tả App Store của Colora tuyên bố không liên kết với Ohuhu trong khi app có màn “Generador de paletas Ohuhu”.",
        "evidence": f"Didi (Facebook, T2): “Thank you @ohuhuart for this lovely Christmas surprise! … use our code DIDIPLUMS10 for a discount on the Ohuhu website! Gifted by @ohuhuart”. Ohuhu IG 29/10 08:48Z (T1, đã xem ảnh bìa) và Verge 29/10 15:03Z (T1, đọc toàn văn) không nêu Didi/Colora; cách reel của Didi {DL['didi_fb_unboxing_to_ohuhu_ig']['hms'].replace('d', ' ngày ').replace('h', ' giờ ').replace('m', ' phút ').replace('s', ' giây')} (IG) và {DL['didi_fb_unboxing_to_verge']['hms'].replace('d', ' ngày ').replace('h', ' giờ ').replace('m', ' phút ').replace('s', ' giây')} (Verge). Blog Ohuhu: Atom {OA['n_entries']} mục ({OA['oldest_utc'][:10]} → {OA['newest_utc'][:10]}), {OA['n_in_window']} mục trong cửa sổ, 0 chữ Colora/Didi trong toàn feed. App Store US (04/11): “Colora is not affiliated with, endorsed, or sponsored by Ohuhu.”; video 14/10 (T1) cho thấy màn “Generador de paletas Ohuhu” trong app.",
        "tier": "T1 / T2",
        "confidence": "cao",
        "confidence_note": "cao cho các sự kiện và câu chữ đã đọc; trung bình cho kết luận “không có phối hợp chiến dịch với app” (Stories, email, trang Amazon, bản EU chưa kiểm).",
        "alternative_explanations": "Phối hợp có thật nhưng nằm ở Stories/email/Amazon/bình luận chưa đọc; “Gifted” có thể là hàng gửi trước ngày bán EU/UK (T4).",
        "data_needed": "120 bình luận IG bài 29/10, Stories và email của Ohuhu, trang Amazon của Advent Calendar, eu.ohuhu.com (HTTP 429 → thử lại).",
        "refs": ["earned-v04", "earned-08", "earned-09", "earned-12", "earned-02"],
    },
    {
        "claim": f"Trong cửa sổ, các nguồn công khai của Didi Plums mà kênh earned đọc được không nêu Colora: 0/{FBD['n_in_window']} reel Facebook (lần gần nhất 08/09; {FBD['reels_after_last_colora_caption']} reel sau đó đều không), 0 bài bản tin (bài cuối 01/10), 0 hoạt động Reddit của u/didiplums (mới nhất 04/01/2026); Page Facebook của chính Colora đăng 1 reel (21/10) sau {FBC['gap_2'].replace('d', ' ngày ').replace('h', ' giờ ').replace('m', ' phút ').replace('s', ' giây')}.",
        "evidence": f"Tab Reels công khai của Didi: {FBD['n_listed']} reel ({FBD['oldest'][:10]} → {FBD['newest'][:10]}), {FBD['n_caption_names_colora']} reel nêu Colora trong chú thích ({', '.join(x[:10] for x in FBD['caption_names_colora_dates'])}); {FBD['n_in_window']} reel trong cửa sổ vs trung vị {FBD['prev_12_windows_median']:.0f} (dải {FBD['prev_12_windows_min']}–{FBD['prev_12_windows_max']}) của 12 cửa sổ 19 ngày liền trước; nhịp 2026: {', '.join(f'{k[5:]}/{v}' for k, v in FBD['by_month_2026'].items())} (tháng/số reel). Bản tin: sitemap {NL['n_urls']} URL ({NL['n_posts']} bài), 09/2026 có {NL['posts_2026_09']} bài, 10/2026 có {NL['posts_2026_10']} bài, {NL['posts_in_window']} bài trong cửa sổ; cách bài cuối {d1(NL['days_last_post_to_read_0411'])} ngày ở 04/11. u/didiplums (Arctic Shift): {FA['n_posts']} bài (mới nhất {FA['newest_post_utc'][:10]}), {FA['n_comments']} bình luận (mới nhất {FA['newest_comment_utc'][:10]}), {FA['n_in_window']} mục trong cửa sổ. Page Facebook Colora: {FBC['n']} reel (24/09, 29/09, 21/10), 9 follower, lượt xem {FBC['views_seen_in_screenshot_0411']['2026-09-24']}/{FBC['views_seen_in_screenshot_0411']['2026-09-29']}/{FBC['views_seen_in_screenshot_0411']['2026-10-21']} (ảnh chụp 04/11).",
        "tier": "T1 (bản tin, Reddit) / T2 (chú thích Facebook)",
        "confidence": "cao",
        "confidence_note": "cao cho các khẳng định vắng mặt đã liệt kê; thấp cho mọi suy ra về việc Colora/Didi “ngừng quảng bá” — Story, Linktree, Instagram, TikTok và quảng cáo Meta thuộc kênh khác và không nằm trong dữ liệu này.",
        "alternative_explanations": "Quảng bá chuyển sang Story/Linktree/IG hoặc quảng cáo trả phí (kênh ig, ads_meta); bản tin chỉ gửi email không đăng web; tab Reels không liệt kê bài ảnh/văn bản của Page.",
        "data_needed": "Tab Posts/Photos của Page Didi (cần đăng nhập); Story/Highlight (cần đăng nhập); email bản tin gửi đi (chỉ người đăng ký thấy).",
        "refs": ["earned-07", "earned-11", "earned-v04", "earned-v05", "earned-14", "earned-v06", "earned-v07"],
    },
    {
        "claim": f"Bình luận Reddit nêu tên Colora hiếm và nhỏ: {RM['n_total']} mục tìm thấy từ 22/04 đến 18/10 ({RM['n_pre_window']} trước cửa sổ, {RM['n_in_window']} trong), điểm bình luận 1–6; một mục (22/08) được thêm chữ “colora app” khi sửa sau lúc đăng.",
        "evidence": f"Ngày: {', '.join(RM['pre_dates'])} và 2026-10-18; khoảng cách giữa các mục trước cửa sổ {', '.join(d1(x) for x in RM['gaps_days_between_pre_mentions'])} ngày; mục cuối trước cửa sổ → mục trong cửa sổ: {d1(RM['gap_days_last_pre_to_in_window'])} ngày. Thread chứa chúng: 1.747 điểm (22/08), 9 (07/09), 26 (05/10), 2 (18/10). Mục 22/08: bản lưu Arctic 24 giây sau khi đăng chỉ có “I love seeing your coloring posts aahhh … inspoooo” kèm cờ is_edited ở bản lưu thứ hai (24/08 11:05:09Z); trang hiện tại có thêm “Ples consider posting on colora app too for completed pages”. Tốc độ tìm thấy: {d2(RM['pre_rate_per_30d'])}/30 ngày trước cửa sổ (n={RM['n_pre_window']}) so với {d2(RM['in_window_rate_per_30d'])}/30 ngày trong cửa sổ (n={RM['n_in_window']}).",
        "tier": "T1 (đếm mục tìm thấy) / T3 (ai viết, vì sao sửa)",
        "confidence": "trung bình",
        "confidence_note": "số mục là số tìm thấy, không phải tổng thể; phần trước cửa sổ chỉ qua tìm kiếm từ khoá nên có thể đếm thiếu, phần trong cửa sổ qua liệt kê nên đếm đủ hơn — n=5 và n=1 không đủ để nói tăng hay giảm.",
        "alternative_explanations": "Người viết có thể là người dùng thật hoặc có liên hệ với Colora (không xác định, T4); đường liệt kê dựa trên văn bản bản lưu sẽ bỏ sót các bình luận sửa sau đó để thêm Colora.",
        "data_needed": "Lịch sử bình luận của 3 tài khoản gần nhất (22/08, 07/09, 18/10) — hiện không lưu tên theo luật dữ liệu cá nhân, chỉ tra tạm; mốc sửa chính xác của bình luận 22/08.",
        "refs": ["earned-04", "earned-13", "earned-20", "earned-21"],
    },
    {
        "claim": "Độ mạnh của bằng chứng vắng mặt khác nhau theo đường tìm: đường liệt kê (Reddit 6.432 mục, Atom Ohuhu 30 mục, sitemap bản tin 57 URL, Atom Product Hunt 50 mục) có đối chứng dương và mạnh; máy tìm kiếm tổng quát yếu hơn, nên “không có báo chí/danh sách” ở mức tin trung bình.",
        "evidence": f"Kiểm chứng chạy {n(R['engines']['total_rows'])} dòng kết quả cho {R['engines']['distinct_queries']} truy vấn, chia bốn biến thể: Bing có lọc ngày {EN['bing_dated']['rows']} dòng, Bing {EN['bing_all']['rows']} dòng, Brave {EN['brave_range']['rows']} dòng ({EN['brave_range']['n_queries']}/29 truy vấn), Yahoo {EN['yahoo_pastmonth']['rows']} dòng ({EN['yahoo_pastmonth']['n_queries']}/29 truy vấn). Bing: 0/{EN['bing_dated']['rows'] + EN['bing_all']['rows']} dòng chứa Colora, Didi Plums, getcolora hay Ohuhu (trong tiêu đề, địa chỉ hoặc đoạn trích) ngay cả với truy vấn “getcolora.com” và “colora” “didi plums” (có dòng trả Google Dịch) — không có đối chứng dương; Brave {EN['brave_range']['rows_with_word_in_title_url_snippet']['colora']} dòng có chữ Colora, Yahoo {EN['yahoo_pastmonth']['rows_with_word_in_title_url_snippet']['colora']} dòng và trúng Page Facebook của Didi ({EN['yahoo_pastmonth']['positive_control_domain_hits']['facebook.com/didiplums']} dòng) — có đối chứng dương; Google News tìm ra bài Verge 29/10 — có đối chứng dương; GDELT 0 dòng (giới hạn tốc độ). Đoạn trích Yahoo ngày 08/10 của trang SaaSHub “Colora Alternatives”: “Colora is categorized as Color Tools, Color Picker, Photos & Graphics, and Color Palette Generator” — công cụ trùng tên, không phải app tô màu (T3).",
        "tier": "T1/T2 (mô tả công cụ)",
        "confidence": "cao",
        "confidence_note": "mô tả hiệu năng công cụ đã tính lại từ engine_results.csv; ảnh hưởng đến độ tin của các khẳng định vắng mặt về báo chí/danh sách.",
        "alternative_explanations": "Bing có thể trả kết quả theo ngôn ngữ/khu vực khiến truy vấn tiếng Anh không trúng (có dòng trả Google Dịch cho truy vấn “colora” “didi plums”).",
        "data_needed": "Chạy lại Bing/Brave/Yahoo với đầy đủ 29 truy vấn trên cùng một khu vực; hoặc nguồn tổng hợp tin có đối chứng dương.",
        "refs": ["earned-09"],
    },
]
assert len(FINDINGS) <= 8

# ───────────────────────────── SO VỚI 15–17/10
VS = [
    {"status": "LẶP LẠI (thưa)", "what": "Bình luận Reddit nêu tên Colora (số tìm thấy)",
     "before": f"{RM['n_pre_window']} bình luận: 22/04, 02/06, 22/08, 07/09, 05/10 (≈{d2(RM['pre_rate_per_30d'])}/30 ngày; có thể đếm thiếu)",
     "now": f"{RM['n_in_window']} bình luận trong 19 ngày (18/10) ≈{d2(RM['in_window_rate_per_30d'])}/30 ngày — n={RM['n_pre_window']} so với n={RM['n_in_window']}, không đủ để nói tăng hay giảm", "tier": "T1 (đếm mục tìm thấy)",
     "note": "n=5 và n=1 không đủ để nói tăng hay giảm; nền chỉ qua tìm kiếm từ khoá, cửa sổ có thêm liệt kê nên nền có thể thấp hơn thực tế."},
    {"status": "MỚI trong dữ liệu (không chắc mới trong thực tế)", "what": "Nội dung creator bên thứ ba nêu Colora",
     "before": "Nền 17/10: mẫu 217 dòng creator có 3 dòng Colora, cả 3 của người sáng lập; không thấy chương trình creator/affiliate công khai",
     "now": "≥4 video TikTok bên thứ ba nêu Colora (28/03, 19/05, 01/10, 14/10) + 2 video nhắc Didi không nêu app (14/10, 30/10); video 14/10: không #ad. Nền đã bỏ sót (video 14/10 có trước ngày đọc nền); kênh tt_yt ghi thêm bài của creator khác", "tier": "T1/T2",
     "note": "Nền đã bỏ sót (không phải creator mới xuất hiện sau 17/10: video 14/10 có trước ngày đọc nền); kênh tt_yt ghi thêm bài của creator khác."},
    {"status": "DỪNG", "what": "Didi nêu Colora trong chú thích reel Facebook",
     "before": f"{FBD['n_caption_names_colora']}/{FBD['n_listed']} reel nêu Colora (26/03, 31/08, 08/09)",
     "now": f"0/{FBD['n_in_window']} reel trong cửa sổ; {FBD['reels_after_last_colora_caption']} reel sau 08/09 đều không nêu", "tier": "T2",
     "note": "Chú thích; chỉ 1/3 video đã xem (earned-11). Story/Linktree không kiểm được."},
    {"status": "DỪNG", "what": "Bản tin Didi Plums",
     "before": f"{NL['n_posts']} bài; 09/2026 có {NL['posts_2026_09']} bài; bài 01/10 có khối “Meet Colora…”",
     "now": f"Vẫn {NL['n_posts']} bài ở 04/11; 0 bài trong cửa sổ ({d1(NL['days_last_post_to_read_0411'])} ngày từ bài cuối)", "tier": "T1",
     "note": "Email chỉ gửi người đăng ký không lên web nên có thể sót."},
    {"status": "MỚI (+1 reel)", "what": "Page Facebook “Colora”",
     "before": "2 reel (24/09, 29/09)", "now": f"3 reel: +21/10 sau {FBC['gap_2'].replace('d', ' ngày ').replace('h', ' giờ ').replace('m', ' phút ').replace('s', ' giây')}; 9 follower; 364 lượt xem reel mới (04/11)", "tier": "T1/T2",
     "note": "Nền không ghi riêng Page này (agent ads_meta ghi Page tạo 14/09)."},
    {"status": "ĐỔI", "what": "Didi × Ohuhu",
     "before": "Thử thách #OhuhuColorAndBlend 26/09–10/10 (bản tin; không gắn Colora)",
     "now": "14/10 reel quà tặng Advent Calendar + mã DIDIPLUMS10 (T2); 29/10 Ohuhu IG + Verge không nêu Didi; blog Ohuhu 0 bài trong cửa sổ (mới nhất 12/10)", "tier": "T1/T2",
     "note": "Không bằng chứng Colora tham gia; App Store ghi không liên kết với Ohuhu."},
    {"status": "KHÔNG ĐỔI", "what": "Biên tập của Apple",
     "before": "17/10: không Editors’ Choice, featured_in 0 (T1)", "now": "04/11: trang App Store US không có “Editors’ Choice”; story 07/09 không sửa, 11 app không có Colora", "tier": "T1",
     "note": "Today/Apps We Love không có danh sách công khai."},
    {"status": "MỚI (phạm vi)", "what": "Phủ Reddit",
     "before": "Nền 17/10 ghi Reddit “chưa thử vì ngân sách lượt gọi”",
     "now": f"Liệt kê {n(LIST_ALL)} mục r/Coloring + r/AdultColoring ({n(CP)} bài + {n(CC)} bình luận r/Coloring; {n(AP)} bài + {n(AC)} bình luận r/AdultColoring)", "tier": "T1",
     "note": "Lần đầu có đường liệt kê Reddit; không so được với kỳ trước."},
    {"status": "ĐỐI CHIẾU CHÉO (kênh ios)", "what": "Số đánh giá",
     "before": f"App Store US: {TWO['appstore_us_baseline_1710_hist_sum']} lượt chấm sao (17/10, phân bố 5→1 sao {'/'.join(str(x) for x in TWO['appstore_us_baseline_hist'])})",
     "now": f"App Store US: {TWO['appstore_us_ratingCount_0411']} (03/11 = 04/11): +{TWO['appstore_us_delta_vs_baseline']} (+{d1(TWO['appstore_us_delta_pct'])}%); MWM Total Ratings {TWO['mwm_total_ratings_0311']} (03/11) → {TWO['mwm_total_ratings_0411']} (04/11): +{TWO['mwm_delta']} (+{d1(TWO['mwm_delta_pct'])}%)",
     "tier": "T1 (US) / T3 (MWM)",
     "note": f"MWM 424 không khớp App Store US ({TWO['appstore_us_ratingCount_0411']}) lẫn tổng toàn cầu {TWO['global_userRatingCount_0311_ios_channel']} theo kênh ios; phạm vi chưa rõ."},
]

# ───────────────────────────── VẮNG MẶT ĐÃ KIỂM CHỨNG (11/11 holds=true)
ABS = [
    {"claim": "Không thấy bài báo / PR / thông cáo nào nhắc Colora, Didi Plums, Ume Labs hay getcolora.com trong 13–31/10/2026.",
     "proof": f"Google News RSS (thu thập 11 truy vấn; kiểm chứng 4 truy vấn × 10 vùng/ngôn ngữ: chỉ {R['news']['verifier_gnews_locale_rows']} dòng, cả hai lạc đề), Bing News, Verge Magazine tìm “didi plums” = 0, WebSearch 25 truy vấn: {R['news']['collector_rows']} dòng tin, {R['news']['collector_in_window_rows']} dòng có ngày trong cửa sổ, 0 dòng về app; mục mới nhất liên quan Ohuhu là bài Verge 29/10 (đối chứng dương: đường này tìm ra bài Verge). Bing/Brave/Yahoo ({R['engines']['distinct_queries']} truy vấn, {n(R['engines']['total_rows'])} dòng gộp bốn biến thể): dòng có chữ Colora đều là trang store/thư mục/trùng tên. Có thể bỏ sót: báo sau tường phí, blog nhỏ chưa lập chỉ mục, tin tiếng khác; Bing 0/{EN['bing_dated']['rows'] + EN['bing_all']['rows']} dòng chứa Colora, Didi Plums, getcolora hay Ohuhu nên không phải bằng chứng mạnh; GDELT 0 dòng (bị giới hạn tốc độ). Mức tin trung bình."},
    {"claim": "Không thấy danh sách “best apps / alternatives” có Colora xuất bản hoặc sửa trong cửa sổ.",
     "proof": f"{R['listicles']['n_pages']} trang tải về ({R['listicles']['status']['200']} HTTP 200, {R['listicles']['status']['403']} HTTP 403), {R['listicles']['n_pages_dated_in_window']} trang có dấu ngày trong cửa sổ (agent thu thập: 12 trang tô màu), 0 trang nêu Colora ({R['listicles']['n_pages_word_hit']} trang là game cùng tên khác); 2 truy vấn mới của kiểm chứng (89 dòng Bing/Brave) 0 trang; AlternativeTo (mở bằng kênh Edge thật) “colora” = công cụ chọn màu cho Windows (theo báo cáo kiểm chứng, không có file thô); story Apple “The Best Coloring Apps” 11 app không có Colora (đã xem ảnh). SaaSHub “Colora Alternatives” (403, không mở được): đoạn trích Yahoo 08/10 xếp vào “Color Tools, Color Picker…” → trùng tên (T3). Có thể bỏ sót: 50 trang 403, nội dung nạp bằng JS."},
    {"claim": "Không thấy bài ĐĂNG Reddit nào nêu tên app Colora trong cửa sổ (chỉ có 1 bình luận, 18/10).",
     "proof": f"Liệt kê không dùng từ khoá (Arctic Shift, lọc chữ phía client): r/Coloring {n(CP)} bài (19/19 ngày) + {n(CC)} bình luận (18/19 ngày; 15/10 chỉ đọc {L['r/Coloring|comments']['partial_days'][0]['items_before_error']} bình luận trước khi lỗi), r/AdultColoring {n(AC)} bình luận (19/19 ngày) + {n(AP)} bài (13–24/10; 15–20/10 lấp thêm 103 bài) — tổng {n(LIST_ALL)} mục; trúng đúng các mục đã biết (1 mục nêu Colora, 4 mục nhắc Didi). Quét từ khoá 7 subreddit: {KW['verifier_sweep1_cmds'] + KW['verifier_sweep2_cmds']} lệnh, {KW['verifier_sweep1_timeout'] + KW['verifier_sweep2_timeout']} lệnh timeout. Có thể bỏ sót: bình luận sửa sau khi đăng (văn bản lấy từ bản lưu; ví dụ 22/08), r/Ohuhu, r/ColoringCozy, r/AlcoholMarkers (bình luận chỉ quét từ khoá), r/AdultColoring bài 25–31/10, phần sau 200 bình luận r/Coloring ngày 15/10."},
    {"claim": "Không có subreddit riêng của app Colora hay của Didi Plums.",
     "proof": "RSS không theo redirect: 7 tên (getcolora, colora_app, ColoraApp, coloraapp, DidiPlums, didiplums, DidiPlumsColoring) đều HTTP 302 về trang tìm kiếm giống tên giả đối chứng; r/Coloring HTTP 200 (đối chứng dương); r/Colora HTTP 200 là cộng đồng 2021 (1 bài 10/08/2021). Arctic Shift subreddits/search (thu thập): các tiền tố getcolora, didiplums, coloraapp… 0 subreddit. Bằng chứng thô của lượt kiểm chứng nằm ở nhật ký engines2/v18.log (file subreddit_exist_0411.csv ghi trong tóm tắt không có trên đĩa). Có thể bỏ sót: subreddit đặt tên khác hẳn."},
    {"claim": "Không thấy người sáng lập (u/didiplums) hay tài khoản chính thức của app đăng/bình luận nhắc Colora trong cửa sổ.",
     "proof": f"Arctic Shift theo tác giả: {FA['n_posts']} bài (mới nhất {FA['newest_post_utc'][:10]}) + {FA['n_comments']} bình luận (mới nhất {FA['newest_comment_utc'][:10]}), {FA['n_in_window']} mục trong cửa sổ, {FA['n_text_colora']} mục chứa chữ Colora (tính lại từ file thu thập); kiểm chứng chạy lại 04/11 cùng kết quả; 7 tên thử cho tài khoản app: 0 mục. Hồ sơ Reddit hiện “likes to keep their posts hidden” nên không kiểm được hoạt động trực tiếp; tên khớp thương hiệu, danh tính là T3."},
    {"claim": "Không thấy Hacker News nhắc Colora / Didi Plums / Ume Labs / getcolora trong cửa sổ.",
     "proof": f"Algolia theo ngày, phân trang đủ: thu thập {n(HN['collector_total_fuzzy_hits'])} hit mờ (8 cặp truy vấn × story/comment), kiểm chứng {n(HN['verifier_total_fuzzy_hits'])} hit mờ (6 truy vấn); 0 hit chứa đúng chữ trong tiêu đề/nội dung/URL ở cả hai lần. Có thể bỏ sót: bài nhắc app không dùng các từ khoá, nội dung đã xoá."},
    {"claim": "Không thấy trang/bài về Colora trên Product Hunt, Indie Hackers, Medium, Substack.",
     "proof": f"Product Hunt: Atom {FD['producthunt_feed_entries']} mục ({R['producthunt_atom']['oldest']} → {R['producthunt_atom']['newest']}) 0 Colora; trang web bị Cloudflare (HTTP 403). Indie Hackers: tìm kiếm HTTP 410. Medium: 5 feed thẻ (colora, coloraapp, colora-app, didiplums, coloring-app) 0 mục; adult-coloring {FD['medium_tag_items']['medium[adult-coloring]']} mục, mới nhất 16/10, không có Colora. Substack: “colora app coloring” 0 kết quả; “colora” {FD['substack_colora_n']} kết quả không liên quan; “didi plums” 1 kết quả không liên quan (04/07). Có thể bỏ sót: sản phẩm chưa lập chỉ mục, bài không gắn thẻ."},
    {"claim": "Không thấy hồ sơ/bài của The Bright Agency hoặc blog Ohuhu nhắc Colora.",
     "proof": f"Atom blog Ohuhu {OA['n_entries']} mục ({OA['oldest_utc'][:10]} → {OA['newest_utc'][:10]}): {OA['n_in_window']} mục trong cửa sổ, {OA['n_mention_colora_or_didi_in_feed_text']} chữ Colora/Didi trong toàn feed (tính lại); didiplums.com (trang chủ, /ohuhu): 0 chữ Colora; trang Didi trên thebrightagency.com (HTTP 200; đọc văn bản lưu): 0 chữ Colora/Ohuhu (cột colora_n=16 trong CSV thu thập không khớp file lưu). Có thể bỏ sót: IG/TikTok/Stories/email của Ohuhu, Amazon, bản EU (HTTP 429)."},
    {"claim": "Bài IG @ohuhuart 29/10 và bài Verge Magazine 29/10 về Advent Calendar 2026 không nhắc Didi Plums hay Colora.",
     "proof": "Chỉ đúng cho hai bài này: Verge đọc lại 04/11 (0 chữ Didi, 0 chữ Colora), ảnh bìa IG đã xem và chú thích/hashtag không có Didi/Colora. KHÔNG đúng cho toàn bộ nội dung Ohuhu–Didi: reel Facebook của Didi 14/10 có “Gifted by @ohuhuart” và mã DIDIPLUMS10 về cùng Advent Calendar. Chưa đọc 120 bình luận IG và Stories."},
    {"claim": "Bản tin Didi Plums không có bài nào trong 13–31/10.",
     "proof": f"Sitemap {NL['n_urls']} URL ({NL['n_posts']} bài; tính lại: 09/2026 có {NL['posts_2026_09']} bài, 10/2026 có {NL['posts_2026_10']} bài) và archive đọc 04/11: bài mới nhất 01/10 (lastmod {NL['last_post_lastmod']}); /feed và /rss không có. Có thể bỏ sót: email chỉ gửi người đăng ký không lên web."},
    {"claim": "Không thấy dấu hiệu Apple biên tập nhắc hoặc giới thiệu Colora.",
     "proof": "Story “The Best Coloring Apps” (đăng và sửa 07/09, không đổi đến 04/11): 11 app không có Colora (đã xem ảnh); văn bản trang App Store US của Colora (04/11) không có “Editors’ Choice” (ratingCount 259, 4,8); nền 17/10 cũng không có (featured_in 0). Có thể bỏ sót: thẻ Today/Apps We Love không có danh sách công khai, storefront ngoài US."},
]
assert len(ABS) == 11

# ───────────────────────────── BẢN ĐỒ NĂNG LỰC
CAP = [
    {"what": "Google News RSS, Bing News RSS, WebSearch (thu thập 11 + 4 + 25 truy vấn; kiểm chứng 4 truy vấn × 10 vùng)", "status": "chạy được", "note": f"{R['news']['collector_rows']} dòng, 0 về app; Google News chỉ chứa nguồn tin; WebSearch chỉ phủ Mỹ."},
    {"what": "Bing HTML, Brave, Yahoo (kiểm chứng)", "status": "một phần", "note": f"Bing {EN['bing_dated']['rows'] + EN['bing_all']['rows']} dòng, 0 dòng chứa Colora/Didi Plums/getcolora/Ohuhu (không có đối chứng dương), bỏ qua toán tử site:; Brave chỉ {EN['brave_range']['n_queries']}/29 truy vấn (hết lượt); Yahoo {EN['yahoo_pastmonth']['n_queries']}/29 truy vấn; DuckDuckGo HTTP 202 khi gọi dồn."},
    {"what": "GDELT", "status": "chặn-vì", "note": "‘rate-limited, waiting’ 3 lần → 0 dòng; ‘The specified phrase is too short.’ với “AF10 S.r.l.”."},
    {"what": "Hacker News (Algolia)", "status": "chạy được", "note": "Phân trang đủ cửa sổ; chỉ hit mờ, lọc đúng chữ phía client."},
    {"what": "Reddit: search.json, old.reddit, Redlib, PullPush", "status": "chặn-vì", "note": "HTTP 403 (thân ‘<body class=theme-beta>…’); redlib 429/503/403; PullPush 522; old Reddit: ‘To keep Reddit safe, accounts are required to access old Reddit.’"},
    {"what": "Reddit: RSS tìm kiếm, tìm kiếm web Playwright, mở trang thread", "status": "chạy được", "note": "RSS HTTP 429 khi gọi dồn (chờ 20/45/75 giây); tìm kiếm tự sửa ‘colora’ → ‘colors’; trang thread cho ngày chính xác."},
    {"what": "Reddit: Arctic Shift theo từ khoá", "status": "một phần", "note": f"Timeout {KW['collector_arctic_timeout']}/{KW['collector_arctic_cmds']} lệnh (thu thập) và {KW['verifier_sweep1_timeout'] + KW['verifier_sweep2_timeout']}/{KW['verifier_sweep1_cmds'] + KW['verifier_sweep2_cmds']} lệnh (kiểm chứng): HTTP 422 ‘Timeout. Maybe slow down a bit’."},
    {"what": "Reddit: Arctic Shift liệt kê theo ngày (không từ khoá)", "status": "chạy được", "note": f"{n(LIST_ALL)} mục; ngày 15/10 r/Coloring bình luận timeout sau 200; r/AdultColoring bài 25–31/10 chưa liệt kê; văn bản là bản lưu, không thấy bình luận sửa sau đó."},
    {"what": "Subreddit riêng của app/Didi tồn tại không", "status": "chạy được", "note": "RSS không theo redirect: 302 = không tồn tại (đối chứng giả + dương); CSV kết quả không có trên đĩa, có nhật ký v18.log."},
    {"what": "Product Hunt", "status": "một phần", "note": f"Trang: HTTP 403 ‘Just a moment…’ (kể cả kênh Edge thật), Wayback HTTP 429; Atom {FD['producthunt_feed_entries']} mục đọc được."},
    {"what": "Indie Hackers tìm kiếm", "status": "chặn-vì", "note": "HTTP 410 (trang tìm kiếm đã gỡ); chưa có endpoint công khai thay thế được biết."},
    {"what": "Medium, Substack, mastodon.social", "status": "chạy được", "note": "5 feed thẻ Medium 0 mục; API Substack; 5 thẻ mastodon.social 0 mục trong cửa sổ."},
    {"what": "Bluesky, mastodon.art", "status": "chặn-vì", "note": "Bluesky HTTP 403 ‘403 Forbidden’; mastodon.art HTTP 422 ‘This method requires an authenticated user’."},
    {"what": "X, Threads, Facebook (tìm kiếm/nhóm), Pinterest, Tumblr", "status": "chặn-vì", "note": "Cần đăng nhập: X HTTP 403 trang rỗng; Threads ‘No results. | Log in or sign up for Threads’; Facebook /search HTTP 404; Pinterest ‘You are signed out’ + API HTTP 403 ‘Invalid Resource Request’; Tumblr thẻ colora ra nghĩa khác."},
    {"what": "Facebook Page công khai (tab Reels)", "status": "chạy được", "note": f"Didi {FBD['n_listed']} reel, Colora {FBC['n']} reel; tab Posts/Photos chưa liệt kê; lượt xem đọc từ ảnh chụp tab Reels cho Page Colora, không đọc được cho Didi."},
    {"what": "Instagram: 1 bài qua trang nhúng; bình luận IG", "status": "chạy được / chặn-vì", "note": "Chú thích, ảnh, số thích đọc được; 120 bình luận không hiện ở trang nhúng (cần đăng nhập)."},
    {"what": "TikTok: yt-dlp, oEmbed, trang discover", "status": "một phần", "note": f"yt-dlp lần 1 ‘Could not resolve host: www.tiktok.com’ (tạm thời) → lần 2 chạy; oEmbed /photo/ HTTP 400, /video/ HTTP 200; bài ảnh chỉ tải được m4a; discover: 4/13 trang có dữ liệu, {TD['n_card_rows_on_disk']} dòng thẻ ({TD['n_unique_urls']} URL) trên đĩa, trong cửa sổ {len(TD['in_window_unique_urls'])} URL (tóm tắt kiểm chứng ghi 236 thẻ — không tái tạo được)."},
    {"what": "YouTube tìm theo ngày", "status": "một phần", "note": "ytsearchdate25: ‘Unsupported url scheme’; ytsearch30 và Playwright ‘This month’ (160 dòng, 6 truy vấn): 0 video về app."},
    {"what": "Thư mục app: AlternativeTo, chrome-stats, SaaSHub, apptopia, AppBrain, apkpure, MWM", "status": "một phần", "note": "AlternativeTo và chrome-stats mở được bằng kênh Edge thật; SaaSHub vẫn 403; MWM đọc được; apptopia chỉ teaser; archive.org HTTP 429."},
    {"what": "Blog Ohuhu, bản tin beehiiv", "status": "chạy được", "note": "Atom Ohuhu 30 mục đủ; bản EU HTTP 429; beehiiv sitemap + archive (không có /feed, /rss); email chỉ gửi người đăng ký."},
    {"what": "Apple Today / Apps We Love", "status": "chặn-vì", "note": "Apple không công bố danh sách công khai; 1 story tìm thấy; Bing site:apps.apple.com/us/story trả 0 URL story."},
    {"what": "Bình luận video TikTok 14/10 (57 bình luận); lịch sử video của creator", "status": "chưa-thử-vì", "note": "Lượt kiểm chứng chỉ lấy metadata + khung hình; chưa chạy đọc bình luận hay danh sách video."},
    {"what": "IG hashtag, Graph API Meta", "status": "chưa-thử-vì", "note": "Luật hạn mức Meta: Graph chỉ cho agent ig/ads_meta; cấm IG hashtag search."},
    {"what": "AppTweak, Sensor Tower", "status": "chặn-vì", "note": "Cấm theo luật dự án (không chạy, không gọi)."},
]

# ───────────────────────────── CÂU HỎI MỞ
OQ = [
    {"question": "Người làm video TikTok 14/10 (earned-v01) có quan hệ thương mại hoặc nhận hỗ trợ từ Colora/Didi Plums không?",
     "missing_field": "Cờ nội dung thương mại ở trang video (kênh tt_yt ghi isAd=false), 57 bình luận và phản hồi/ghim của chủ video, danh sách video gần nhất của tài khoản (kiểm chứng ghi 1/40 video nhắc Colora — không có file thô)",
     "source_to_get_it": "Trang video TikTok công khai (Playwright) hoặc yt-dlp đọc bình luận; yt-dlp liệt kê video của tài khoản; không có đường công khai cho hợp đồng/quà tặng."},
    {"question": "Ba bình luận Reddit nêu tên Colora gần nhất (22/08 sau khi sửa, 07/09, 18/10) do ai viết và có liên hệ Colora/Didi không?",
     "missing_field": "Lịch sử bình luận của 3 tài khoản (số lần nhắc Colora, tuổi tài khoản) — hiện không lưu tên theo luật dữ liệu cá nhân",
     "source_to_get_it": "Arctic Shift theo tác giả hoặc trang hồ sơ Reddit, tra tạm trong bộ nhớ và chỉ ghi kết quả đếm, không ghi tên."},
    {"question": "Câu “Ples consider posting on colora app too for completed pages” (earned-21) được thêm lúc nào chính xác?",
     "missing_field": "Mốc sửa chính xác (hiện chỉ biết giữa 22/08 23:05:19Z và 24/08 11:05:09Z)",
     "source_to_get_it": "Nhãn “edited” trên trang bình luận Reddit khi chưa đăng nhập; thêm bản lưu thứ ba của Arctic Shift (meta.retrieved_2nd_on)."},
    {"question": "Ohuhu có nêu Didi Plums hoặc Colora ở nơi nào khác của chiến dịch Advent Calendar 2026 (bình luận IG, Stories, email, Amazon, bản EU)?",
     "missing_field": "120 bình luận IG bài 29/10, Stories, email Ohuhu, trang Amazon của sản phẩm, eu.ohuhu.com (HTTP 429)",
     "source_to_get_it": "yt-dlp/Playwright đọc bình luận IG công khai (hiện embed không hiện); trang Amazon công khai; thử lại eu.ohuhu.com với giãn cách."},
    {"question": "Giá gói Weekly của Colora có đổi quanh 05–17/10 không (bình luận 05/10 “2.99 weekly”; báo cáo nội bộ 17/10 ghi $2,99 từ lần kéo 15/10; store 17/10 và 03/11 ghi $4,99)?",
     "missing_field": "Giá Weekly theo ngày từ 05/10 đến 17/10, theo storefront",
     "source_to_get_it": "Lịch sử giá IAP trong sổ extractor/App Store Connect của kênh ios; bản thô kéo 15/10 (không có theo ghi chú kênh ios)."},
    {"question": "“Total Ratings” của MWM (411 → 424) đo phạm vi nào, vì không khớp App Store US (259) và cũng không khớp tổng 115 storefront (509 theo kênh ios)?",
     "missing_field": "Định nghĩa trường và phạm vi nước của MWM; sổ rating theo từng storefront cùng ngày",
     "source_to_get_it": "Trang glossary/guides của MWM Intelligence (mwm.ai); bảng userRatingCount theo cửa hàng của kênh ios."},
    {"question": "Phần Reddit chưa liệt kê có mục nào nêu Colora không?",
     "missing_field": "Bình luận r/Ohuhu, r/ColoringCozy, r/AlcoholMarkers; bài r/AdultColoring 25–31/10; bình luận r/Coloring ngày 15/10 sau mục 200",
     "source_to_get_it": "Arctic Shift liệt kê theo ngày không từ khoá, chạy lại giãn cách khi hết timeout."},
    {"question": "Ảnh trong bài TikTok dạng ảnh 01/10 (earned-15) thể hiện giao diện Colora hay chỉ tranh đã tô?",
     "missing_field": "Ảnh của bài (yt-dlp chỉ tải được m4a; trang bài hiện captcha)",
     "source_to_get_it": "Chưa có đường công khai không vượt captcha; thử lại oEmbed/trang bài khi hết chặn."},
]

# ───────────────────────────── SỐ DÙNG (nhãn = giá trị (nguồn, ngày đọc))
NUM = [
    f"Mục trong cửa sổ = {len(inw)} = {R['collector']['n_in_window']} (thu thập) + {R['verification']['missed_in_window']} (mục sót do kiểm chứng) (items.csv + verify_summary_0411.json; tính lại recompute_earned.py)",
    f"Theo người đăng: third_party {by_actor['third_party']} · founder {by_actor['founder']} · partner {by_actor['partner']} · colora {by_actor['colora']} (timeline đã áp kiểm chứng)",
    f"Theo quan hệ với Colora: nêu tên app (yes) {by_rel['yes']} (MWM, Reddit 18/10, TikTok 14/10, reel Page Colora) · nhắc Didi/sách/công cụ không nêu app (indirect) {by_rel['indirect']} (5 Reddit + 2 TikTok) · không nhắc (no) {by_rel['no']} (Ohuhu IG, Verge, 3 reel Facebook của Didi)",
    f"Người ngoài tạo nội dung nêu tên app trong cửa sổ = 2 (earned-04 Reddit, earned-v01 TikTok) — chỉ trong phạm vi kênh earned",
    f"Ngày có ≥1 mục = {days_with}/19; ngày không có mục = {days_without} (13/10, 20/10, 22–28/10 — chuỗi 7 ngày liền) (timeline, tính lại)",
    f"Mốc neo = {len(anc)} (Reddit 3 · bản tin 3 · TikTok người khác 3 · Page Colora 2 · blog Ohuhu 2 · story Apple 1; trần 3/nguồn; earned-18 bản tin 15/09 không đưa vào do trần)",
    f"Kiểm chứng: {R['verification']['n_items_checked']} mục → {R['verification']['confirmed']} confirmed · {R['verification']['corrected']} corrected ({', '.join(R['verification']['corrected_ids'])}) · {R['verification']['refuted']} refuted · {R['verification']['unverifiable']} unverifiable; mục sót {R['verification']['missed_in_window'] + 5} (5 trong cửa sổ + 5 neo); khẳng định vắng mặt 11/11 holds=true (verify_summary_0411.json + tóm tắt kiểm chứng, 04/11)",
    f"Tầng T2 → T1 theo kiểm chứng: {', '.join(R['verification']['tier_upgraded_to_T1_ids'])} (verify_summary_0411.json)",
    f"Reddit liệt kê không từ khoá = {n(LIST_ALL)} mục: r/Coloring {n(CP)} bài (19/19 ngày; {d1(L['r/Coloring|posts']['avg_items_per_day'])}/ngày) + {n(CC)} bình luận (18/19 ngày + 200 của 15/10; {d1(L['r/Coloring|comments']['avg_items_per_day'])}/ngày); r/AdultColoring {n(AC)} bình luận (19/19; {d1(L['r/AdultColoring|comments']['avg_items_per_day'])}/ngày) + {n(AP)} bài (13–24/10; {d1(L['r/AdultColoring|posts']['avg_items_per_day'])}/ngày) (arctic_fullscan_0411.csv; tính lại)",
    f"Liệt kê Reddit trúng chữ: {R['reddit_listing_hits']['n_hits']} mục = {R['reddit_listing_hits']['n_app_word']} nêu Colora (bình luận 18/10) + {len(R['reddit_listing_hits']['didi_only_hits'])} nhắc Didi (arctic_fullscan_hits_0411.csv)",
    f"Lấp khoảng trống bằng liệt kê: r/Coloring bài 20–22/10 = 70; r/AdultColoring bài 15–20/10 = 103; r/AlcoholMarkers bài 20–22/10 = 24 và 24–27/10 = 24 (0 mục nêu Colora; arctic_gaps_nolist_0411.csv)",
    f"Quét từ khoá Arctic: thu thập {KW['collector_arctic_returned']}/{KW['collector_arctic_cmds']} lệnh có kết quả; kiểm chứng {KW['verifier_sweep1_ok'] + KW['verifier_sweep2_ok']}/{KW['verifier_sweep1_cmds'] + KW['verifier_sweep2_cmds']} lệnh ok, {KW['verifier_sweep1_timeout'] + KW['verifier_sweep2_timeout']} timeout (arctic_sweep_status.csv + arctic_sweep2_status.csv)",
    f"Bình luận Reddit nêu tên Colora tìm thấy = {RM['n_total']} ({', '.join(RM['pre_dates'])} + 2026-10-18); khoảng cách giữa các mục trước cửa sổ = {', '.join(d1(x) for x in RM['gaps_days_between_pre_mentions'])} ngày; tốc độ {d2(RM['pre_rate_per_30d'])} → {d2(RM['in_window_rate_per_30d'])} mục/30 ngày (n={RM['n_pre_window']} → {RM['n_in_window']}; chỉ để mô tả, không so được) (reddit_colora_app_mentions.csv; tính lại)",
    f"Mẫu Reddit nhắc Didi = {DS['n_total']} mục ({DS['n_comments']} bình luận + {DS['n_posts']} bài; {DS['date_min'][:10]} → {DS['date_max'][:10]}); cờ palette {DS['n_flag_palette_generator']} (chữ ‘palette’ trong nội dung: {DS['n_text_has_palette_word']}); link colors.didiplums.com {DS['n_link_colors_didiplums']}; nêu Colora {DS['n_name_colora']}; từ 18/03/2026: {DS['n_after_ios_launch_2026_03_18']} mục = {DS['n_after_launch_palette_tool_union']} nhắc công cụ bảng màu (hợp của {DS['n_after_launch_flag_palette']} gắn cờ palette và {DS['n_after_launch_link_colors']} link web) + {DS['n_after_ios_launch_2026_03_18'] - DS['n_after_launch_palette_tool_union']} mục khác; {DS['n_after_launch_link_appstore']} link App Store · {DS['n_after_launch_name_colora']} nêu Colora (reddit_didi_mentions.csv; tính lại)",
    f"Bing: {EN['bing_dated']['rows'] + EN['bing_all']['rows']} dòng, số dòng chứa Colora/Didi Plums/getcolora/Ohuhu trong tiêu đề, địa chỉ hoặc đoạn trích = {sum(EN[k]['rows_with_word_in_title_url_snippet'][w] for k in ('bing_dated', 'bing_all') for w in ('colora', 'didi_plums', 'getcolora', 'ohuhu'))}; Brave {EN['brave_range']['rows']} dòng ({EN['brave_range']['rows_with_word_in_title_url_snippet']['colora']} có Colora, {EN['brave_range']['rows_with_word_in_title_url_snippet']['didi_plums']} có Didi Plums); Yahoo {EN['yahoo_pastmonth']['rows']} dòng ({EN['yahoo_pastmonth']['rows_with_word_in_title_url_snippet']['colora']} có Colora, {EN['yahoo_pastmonth']['rows_with_word_in_title_url_snippet']['didi_plums']} có Didi Plums) (engine_results.csv; tính lại)",
    f"Điểm/bình luận thread Reddit tại 04/11: earned-01 {R['reddit_threads_0411']['earned-01']['score']}/{R['reddit_threads_0411']['earned-01']['comments']} · 03 {R['reddit_threads_0411']['earned-03']['score']}/{R['reddit_threads_0411']['earned-03']['comments']} · 04 {R['reddit_threads_0411']['earned-04']['score']}/{R['reddit_threads_0411']['earned-04']['comments']} · 05 {R['reddit_threads_0411']['earned-05']['score']}/{R['reddit_threads_0411']['earned-05']['comments']} · 06 {R['reddit_threads_0411']['earned-06']['score']}/{R['reddit_threads_0411']['earned-06']['comments']} · 10 {R['reddit_threads_0411']['earned-10']['score']}/{R['reddit_threads_0411']['earned-10']['comments']} · 13 {R['reddit_threads_0411']['earned-13']['score']}/{R['reddit_threads_0411']['earned-13']['comments']} · 20 {R['reddit_threads_0411']['earned-20']['score']}/{R['reddit_threads_0411']['earned-20']['comments']} · 21 {n(R['reddit_threads_0411']['earned-21']['score'])}/{R['reddit_threads_0411']['earned-21']['comments']} (live_0411.json; = số 03/11)",
    f"TikTok earned-v01 = {n(TT['views'])} lượt xem · {n(TT['likes'])} thích · {TT['comments']} bình luận · {TT['shares']} chia sẻ · {TT['saves']} lưu; thích/xem {d2(TT['like_per_view_pct'])}% · lưu/xem {d2(TT['save_per_view_pct'])}% · chia sẻ/xem {d2(TT['share_per_view_pct'])}% · bình luận/xem {d2(TT['comment_per_view_pct'])}%; tuổi {d1(TT['age_days_at_read_0411'])} ngày; trung bình {TT['mean_views_per_day_over_age']} lượt/ngày theo tuổi (không phải chuỗi theo ngày) (yt-dlp info.json, đọc 04/11 ≈02:37Z)",
    f"TikTok earned-v01: 03/11 {n(TT['views_0311_from_tt_yt_digest'])} lượt xem (digest_tt_yt.json) → 04/11 {n(TT['views'])}: +{TT['delta_views_0311_to_0411']} (+{d2(TT['delta_views_pct'])}%) (hai lần đọc khác giờ)",
    f"TikTok discover = {TD['n_card_rows_on_disk']} dòng thẻ ({TD['n_unique_urls']} URL) từ 4/13 trang có dữ liệu; trong cửa sổ {len(TD['in_window_unique_urls'])} URL (earned-v01, earned-v03); tóm tắt kiểm chứng ghi 236 thẻ (không tái tạo được) (tiktok_discover_cards_0411.csv)",
    f"Facebook Didi Plums: {FBD['n_listed']} reel trên tab Reels ({FBD['oldest'][:10]} → {FBD['newest'][:10]}); {FBD['n_in_window']} trong cửa sổ; trung vị 12 cửa sổ 19 ngày liền trước = {FBD['prev_12_windows_median']:.0f} (dải {FBD['prev_12_windows_min']}–{FBD['prev_12_windows_max']}; chuỗi {FBD['prev_12_windows_19d_counts']}); reel 2026: {FBD['reels_2026_jan_oct']} (01–10); nêu Colora trong chú thích {FBD['n_caption_names_colora']}/{FBD['n_listed']} ({', '.join(x[:10] for x in FBD['caption_names_colora_dates'])}); {FBD['reels_after_last_colora_caption']} reel sau 08/09 (fb_reels_didiplums.csv; tính lại)",
    f"Facebook Page Colora = {FBC['n']} reel ({', '.join(x[:10] for x in FBC['dates'])}); khoảng cách {FBC['gap_1']} ({d2(FBC['gap_1_days'])} ngày) và {FBC['gap_2']} ({d2(FBC['gap_2_days'])} ngày); lượt xem tab Reels {FBC['views_seen_in_screenshot_0411']['2026-09-24']}/{FBC['views_seen_in_screenshot_0411']['2026-09-29']}/{FBC['views_seen_in_screenshot_0411']['2026-10-21']} (ảnh chụp 04/11 pw2/fb_colora_0_5073.png, người chốt đọc từ ảnh); 9 follower (03/11 = 04/11); Page Didi 3,6K follower",
    f"Bản tin Didi: sitemap {NL['n_urls']} URL = {NL['n_posts']} bài; 08/2026 {NL['posts_2026_08']} · 09/2026 {NL['posts_2026_09']} · 10/2026 {NL['posts_2026_10']}; bài cuối 2026-10-01T21:02:04Z cách đầu cửa sổ {d1(NL['days_last_post_to_window_start'])} ngày, cuối cửa sổ {d1(NL['days_last_post_to_window_end'])} ngày, lần đọc 04/11 {d1(NL['days_last_post_to_read_0411'])} ngày (beehiiv_sitemap.page 04/11; tính lại)",
    f"Blog Ohuhu: Atom {OA['n_entries']} mục ({OA['oldest_utc'][:10]} → {OA['newest_utc'][:10]}); {OA['n_in_window']} mục trong cửa sổ; {OA['n_mention_colora_or_didi_in_feed_text']} chữ Colora/Didi; mục mới nhất cách đầu cửa sổ {DL['ohuhu_blog_last_to_window_start']['hms']} (ohuhu_atom.page 04/11; tính lại)",
    f"Didi Plums FB 14/10 → Ohuhu IG 29/10 = {DL['didi_fb_unboxing_to_ohuhu_ig']['hms']} ({d2(DL['didi_fb_unboxing_to_ohuhu_ig']['days'])} ngày); → Verge 29/10 = {DL['didi_fb_unboxing_to_verge']['hms']}; IG Ohuhu → Verge = {DL['ohuhu_ig_to_verge']['hms']} (tính lại từ timestamp)",
    f"IG @ohuhuart bài 29/10: {TWO['ig_ohuhuart_likes_0311']} → {TWO['ig_ohuhuart_likes_0411']} thích (+{TWO['likes_delta']}, +{d2(TWO['likes_delta_pct'])}%), {TWO['ig_ohuhuart_comments_0311']} → {TWO['ig_ohuhuart_comments_0411']} bình luận (+{TWO['comments_delta']}) giữa 03/11 và 04/11; 546K follower (live_0411.json)",
    f"MWM Total Ratings {TWO['mwm_total_ratings_0311']} (03/11) → {TWO['mwm_total_ratings_0411']} (04/11): +{TWO['mwm_delta']} (+{d2(TWO['mwm_delta_pct'])}%); Downloads 10k+; 4,7/5 (recheck_20261104.json + ảnh trang)",
    f"App Store US ratings: {TWO['appstore_us_baseline_1710_hist_sum']} (17/10, app_page_signals_us_20261017.csv: {'/'.join(str(x) for x in TWO['appstore_us_baseline_hist'])}) → {TWO['appstore_us_ratingCount_0411']} (04/11; 03/11 cũng {TWO['appstore_us_ratingCount_0311']}): +{TWO['appstore_us_delta_vs_baseline']} (+{d1(TWO['appstore_us_delta_pct'])}%); điểm {TWO['appstore_us_ratingValue_0411'].replace('.', ',')} (đối chiếu chéo kênh ios)",
    f"Máy tìm kiếm (kiểm chứng): {n(R['engines']['total_rows'])} dòng/{R['engines']['distinct_queries']} truy vấn: bing_dated {EN['bing_dated']['rows']} · bing_all {EN['bing_all']['rows']} · brave_range {EN['brave_range']['rows']} ({EN['brave_range']['n_queries']} truy vấn) · yahoo_pastmonth {EN['yahoo_pastmonth']['rows']} ({EN['yahoo_pastmonth']['n_queries']} truy vấn); dòng có chữ Colora: {EN['bing_dated']['colora_word_rows'] + EN['bing_all']['colora_word_rows']}/{EN['bing_dated']['rows'] + EN['bing_all']['rows']} (Bing) · {EN['brave_range']['colora_word_rows']}/{EN['brave_range']['rows']} (Brave) · {EN['yahoo_pastmonth']['colora_word_rows']}/{EN['yahoo_pastmonth']['rows']} (Yahoo) (engine_results.csv; tính lại)",
    f"Tin tức (thu thập): {R['news']['collector_rows']} dòng (Google 165 + Bing 1), {R['news']['collector_in_window_rows']} dòng có ngày trong cửa sổ, {R['news']['collector_rows_naming_app_colora']} dòng nêu app Colora; kiểm chứng 4 truy vấn × 10 vùng = {R['news']['verifier_gnews_locale_rows']} dòng, cả hai lạc đề (news_rss_hits.csv, gnews_locales.csv; tính lại)",
    f"Danh sách best apps: {R['listicles']['n_pages']} trang, HTTP {', '.join(f'{k} ×{v}' for k, v in R['listicles']['status'].items())}; {R['listicles']['n_pages_dated_in_window']} trang có dấu ngày trong cửa sổ; {R['listicles']['n_pages_word_hit']} trang chứa chữ Colora (game khác) (listicle_probe.csv; tính lại); 195 URL tìm kiếm web ({R['web_search']['n_urls']} URL duy nhất, web_search_hits.csv)",
    f"Hacker News: thu thập {n(HN['collector_total_fuzzy_hits'])} hit mờ, kiểm chứng {n(HN['verifier_total_fuzzy_hits'])} hit mờ; trúng đúng chữ = {HN['collector_exact_word_hits']} và {HN['verifier_exact_word_hits']} (hn_window_full.json, hn_recheck.json; tính lại)",
    f"u/didiplums: {FA['n_posts']} bài + {FA['n_comments']} bình luận, mới nhất {FA['newest_comment_utc']}; cách đầu cửa sổ {d1(FA['days_newest_activity_to_window_start'])} ngày; 0 mục trong cửa sổ (reddit_didiplums_author.json, 03/11; kiểm chứng chạy lại 04/11)",
    f"Biên cửa sổ: earned-10 cách hết cửa sổ {DL['earned10_to_window_end']['hms']}; earned-11 {DL['earned11_to_window_end']['hms']}; mục gần đầu cửa sổ nhất ngoài cửa sổ (blog Ohuhu 12/10) cách {DL['ohuhu_blog_last_to_window_start']['hms']} (> 12 giờ)",
    f"Sửa bình luận earned-21: đăng 23:04:55Z → bản lưu đầu 23:05:19Z ({DL['earned21_post_to_first_capture']['hms']}, chưa có câu Colora) → bản lưu thứ hai 2026-08-24T11:05:09Z (cờ sửa; cách bản đầu {DL['earned21_first_capture_to_second_capture']['hms']}) (reddit_posts_ids_check/arctic; tính lại)",
]

# ───────────────────────────── CHỈNH SỬA ĐÃ ÁP
CORR = [
    "earned-02 (kiểm chứng: corrected): Total Ratings 411 → 424 (đọc 04/11). date_utc 2026-10-16T19:24:31Z chỉ là metadata sửa trang tự động (không đổi khi số ratings đổi) → ghi in_window “theo metadata”, không phải ngày đăng. Bỏ câu “nhà phát hành Color Pop theo báo cáo nền”: “Color Pop” ở chân trang MWM là mục “Our apps” của MWM (T1, file trang). MWM tự ghi trang không chính thức.",
    "earned-11 (corrected): mentions_colora unknown → no (chú thích đầy đủ không nhắc Colora; video là sách giấy); tầng T2 → T1 (đã xem 41 khung); date_utc 18:42:00Z → 2026-10-31T18:42:43Z (creation_time epoch).",
    "earned-21 (corrected): 2026-08-22T23:04:55Z là ngày đăng bình luận, không phải ngày chữ “colora app” xuất hiện: câu được thêm khi sửa sau 23:05:19Z và không muộn hơn 2026-08-24T11:05:09Z (cờ is_edited). Các bình luận earned-03/04/13/20 không có cờ sửa.",
    "Tầng T2 → T1 theo kiểm chứng (đã xem ảnh/khung hình): earned-01 (4 ảnh), earned-05 (3 ảnh), earned-07 (25 khung; caption đầy đủ; creation_time 16:25:00Z), earned-10 (2 ảnh). Ảnh Reddit đã bị kiểm chứng xoá sau khi xem theo luật dữ liệu cá nhân nên người chốt không mở lại; người chốt đã tự mở lại earned-07, earned-11, earned-v01, earned-08, earned-09, earned-02, earned-14, earned-19.",
    "earned-07: bác khẳng định “khi không đăng nhập chỉ thấy 1 bài” của agent thu thập — tab Reels công khai liệt kê 3 reel của Page Colora (24/09, 29/09, 21/10) và 93 reel của Page Didi (3 reel trong cửa sổ).",
    "Đã thêm mục sót do kiểm chứng: 5 mục trong cửa sổ (earned-v01..v05) và 5 mốc neo (earned-v06..v10); nguồn ghi ở trường verification = missed-by-collector.",
    "Khẳng định vắng mặt: 11/11 holds=true được giữ. Khẳng định “bài IG @ohuhuart và Verge 29/10 không nhắc Didi/Colora” giới hạn lại: chỉ đúng cho hai bài đó (reel Facebook 14/10 của Didi có “Gifted by @ohuhuart” + DIDIPLUMS10).",
    "[Tự kiểm của người chốt] Tóm tắt kiểm chứng ghi “Yahoo … 29 truy vấn (1.192 dòng)”: 1.192 là tổng dòng của 4 biến thể (bing_dated 455, bing_all 480, brave_range 194, yahoo_pastmonth 63) cho 29 truy vấn khác nhau; Yahoo chỉ 63 dòng/10 truy vấn, Brave 194/11. Bing 0/935 dòng chứa Colora/Didi → không tính là bằng chứng mạnh.",
    "[Tự kiểm] Bing (935 dòng): tính lại trên tiêu đề + địa chỉ + đoạn trích → 0 dòng chứa Colora, Didi Plums, getcolora hay Ohuhu, kể cả với truy vấn chứa đúng các từ đó (có dòng trả Google Dịch) → Bing không có đối chứng dương; các khẳng định vắng mặt về báo chí/danh sách được hạ xuống “mức tin trung bình”, dựa chủ yếu vào Google News (đối chứng dương: tìm ra bài Verge), Yahoo (đối chứng dương: Page Facebook của Didi), Verge và Hacker News.",
    "[Tự kiểm] SaaSHub “Colora Alternatives” (kiểm chứng: chưa xác định) — đoạn trích Yahoo 08/10 ghi “Colora is categorized as Color Tools, Color Picker, Photos & Graphics, and Color Palette Generator” → công cụ trùng tên (T3).",
    "[Tự kiểm] Tóm tắt kiểm chứng ghi “236 thẻ” TikTok discover; file trên đĩa tiktok_discover_cards_0411.csv có 47 dòng (42 URL), trong cửa sổ 2 URL — dùng số trên đĩa.",
    "[Tự kiểm] page_probe_partners.csv cột colora_n = 16 cho trang The Bright Agency không khớp file lưu (0 lần “colora” theo tìm kiếm trên file) — dùng file lưu.",
    "[Tự kiểm] subreddit_exist_0411.csv (liệt kê trong tóm tắt kiểm chứng) không có trên đĩa; kết quả (7 tên → HTTP 302 như tên giả; r/Colora = cộng đồng 2021) lấy từ nhật ký engines2/v18.log.",
    "[Tự kiểm] earned-v02: số 04/11 (597/47/5/2) chỉ có trong tóm tắt kiểm chứng, không có file thô; ngày 03:37:57Z và định danh khớp kênh tt_yt (ttx-01, 591 lượt xem ở 03/11) nên giữ T2.",
    "[Tự kiểm] Mốc neo bản tin: giữ earned-14 (01/10), earned-17 (26/09), earned-v10 (02/09); earned-18 (15/09, không nhắc Colora) không đưa vào do trần 3 mốc neo/nguồn (vẫn nằm trong earned/items.csv).",
    "[Tự kiểm] earned-v01 “trong 40 video gần nhất của creator chỉ video này nhắc Colora” (kiểm chứng): không có file thô trên đĩa — chỉ ghi như lời của kiểm chứng, chưa tính là T1/T2.",
]

CROSS = [
    "Khoá same_event_key trùng với kênh ig: founder-2026-10-14-2113-reel (earned-v04), colora-2026-10-21-1624-reel (earned-07), founder-2026-10-21-2039-reel (earned-v05), founder-2026-10-31-1842-reel (earned-11), neo colora-2026-09-29-1720-reel (earned-v06).",
    "Khoá trùng với kênh tt_yt: third_party-2026-10-14-0337-tiktok-post (earned-v02 = ttx-01), third_party-2026-10-14-1953-tiktok-video (earned-v01 = tt-04), third_party-2026-10-30-1625-tiktok-video (earned-v03 = tt-08).",
    "Phạm vi: “người ngoài nêu tên Colora = 2 mục” chỉ đúng cho kênh earned. Digest tt_yt ghi thêm 6 bài TikTok của một creator khác nêu Colora trong chú thích/hashtag (15/10, 17/10 ×2, 23/10, 25/10, 28/10) mà earned không thấy; tổng hợp toàn báo cáo phải gộp theo khoá, không lấy con số 2.",
    "Số khác ngày đọc: earned-v01 8.616 lượt xem (04/11) so với 8.493 (tt_yt, 03/11); earned-v02 597 (04/11) so với 591 (03/11); earned-v03 earned ghi 32 thích (04/11) còn tt_yt ghi 264 lượt xem (03/11) — không mâu thuẫn, khác chỉ số và ngày.",
    "Nền 15–17/10 (gtm_us_coloring_20261017) ghi 0 dòng creator bên thứ ba cho Colora và Reddit “chưa thử”; kênh earned/tt_yt đã tìm thấy nội dung bên thứ ba có trước ngày đọc nền (28/03, 19/05, 01/10, 14/10).",
    "Mâu thuẫn chưa giải (kênh ios giữ): Weekly $2,99 (bình luận Reddit 05/10; báo cáo nội bộ 17/10 ghi từ lần kéo 15/10) so với $4,99 (store 17/10, 03/11).",
]

# ───────────────────────────── KẾT LUẬN KÊNH
VERDICT = (
    f"Kênh earned không thấy bài báo, thông cáo, danh sách “best apps” hay bài Hacker News/Product Hunt/Indie Hackers/Medium/Substack nào nhắc Colora trong 13–31/10/2026 (UTC); người ngoài tạo nội dung nêu tên app ở đúng 2 mục: 1 bình luận Reddit (18/10, 1 điểm) và 1 video TikTok 41 giây (14/10; {n(TT['views'])} lượt xem · {n(TT['likes'])} thích · {TT['comments']} bình luận · {TT['shares']} chia sẻ lúc đọc 04/11) (T1 cho nội dung, T2 cho số; “không thấy” ≠ “không có”). "
    f"14 mục còn lại trong 16 mục của cửa sổ là: 7 mục người ngoài nhắc sách giấy hoặc công cụ bảng màu của Didi Plums mà không nêu app (5 Reddit, 2 TikTok), 5 mục của Didi/Ohuhu/Verge Magazine không nhắc Colora, 1 trang thư mục tự động của MWM và 1 reel Facebook của chính Colora (21/10; Page 9 follower). "
    f"Phù hợp với giả thuyết người ngoài nói về Didi Plums nhiều hơn về app: mẫu {DS['n_total']} mục Reddit nhắc Didi (07/2024–10/2026) có 0 mục nêu tên Colora, kể cả {DS['n_after_ios_launch_2026_03_18']} mục từ 18/03/2026 (ngày phát hành iOS; {DS['n_after_launch_palette_tool_union']} mục trong đó nhắc công cụ bảng màu của Didi) — mẫu từ tìm kiếm, mức tin trung bình. "
    f"Giới hạn chính: Reddit chỉ liệt kê đủ r/Coloring và r/AdultColoring ({n(LIST_ALL)} mục) và bình luận được sửa sau khi đăng lọt qua đường này (ví dụ 22/08); mạng cần đăng nhập (X, Threads, Facebook nhóm, Pinterest, bình luận IG/TikTok) không kiểm được; con số “2 mục” chỉ đúng cho kênh earned (kênh tt_yt ghi thêm bài TikTok khác nhắc Colora)."
)

# ───────────────────────────── GHI digest_earned.json
DIGEST = {
    "channel": "earned",
    "meta": {
        "channel_name": "Báo chí + cộng đồng + bên thứ ba",
        "product": "AA (Artasy); đối thủ Colora (iOS 6755427681)",
        "window_utc": ["2026-10-13T00:00:00Z", "2026-10-31T23:59:59Z"],
        "collected_on": "2026-11-03", "verified_on": "2026-11-04", "closed_on": "2026-11-04",
        "tier_scale": "Thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): T1 = đã tự mở xem ảnh/khung hình/trang và đọc nội dung; T2 = ngày/số/chú thích do nền tảng trả, chưa xem hình; T3 = bên thứ ba (báo, Reddit, creator khác, trang tổng hợp); T4 = suy luận của người viết.",
        "inputs": ["synthesis/_inputs/collect_earned.json (= earned/result.json)", "earned/items.csv (21 mục)", "earned/notes.md", "earned/verify/* (verify_summary_0411.json, recheck_20261104.json, live_0411.json, fb_*.csv|json, tiktok_discover_cards_0411.csv, arctic_*.csv, engine_results.csv, hn_recheck.json, gnews_locales.csv)", "Kết quả kiểm chứng JSON do agent kiểm chứng trả (21 verdict + 10 mục sót + 11 khẳng định vắng mặt + 8 dòng blocked_retried)", "scratchpad media earned_verify (info.json, sitemap, atom, ảnh chụp)"],
        "recompute": "synthesis/_scripts/recompute_earned.py → recompute_earned_output.json; build_digest_earned.py dựng digest + section từ đầu ra này và assert các đếm",
        "verifier_summary": f"{R['verification']['n_items_checked']} mục: {R['verification']['confirmed']} xác nhận, {R['verification']['corrected']} chỉnh, {R['verification']['refuted']} bác, {R['verification']['unverifiable']} không kiểm được; 10 mục sót (5 trong cửa sổ + 5 neo); 11/11 khẳng định vắng mặt holds=true",
        "closer_viewed_t1": "Người chốt đã tự mở xem: bảng khung 1 giây của video TikTok 14/10 (earned-v01, 41 khung + lời thoại whisper trong manifest), reel Facebook Colora 21/10 (earned-07, 25 khung), reel Facebook Didi 31/10 (earned-11, 41 khung), ảnh bìa IG Ohuhu (earned-08), đầu trang Verge (earned-09), story Apple (earned-19), khối cuối bản tin 01/10 (earned-14), trang MWM (earned-02), tab Reels + trang Facebook của Page Colora, văn bản trang Bright Agency. Không mở lại: ảnh gallery Reddit (kiểm chứng đã xem rồi xoá theo luật dữ liệu cá nhân).",
        "timeline_note": f"{len(inw)} mục trong cửa sổ (1 mục chỉ có ngày theo metadata: earned-02); {len(anc)} mốc neo (trần 3/nguồn). Mục sót do kiểm chứng đưa vào với verification = missed-by-collector.",
        "forbidden_check": "Không kết luận phủ định trơ trọi; không khuyến nghị; không lưu tên/ảnh/username người dùng thường (tên creator chỉ nằm trong URL định vị bằng chứng); không in/ghi token.",
    },
    "channel_verdict": VERDICT,
    "timeline": TIMELINE,
    "findings": FINDINGS,
    "vs_baseline": VS,
    "verified_absences": ABS,
    "capability_map": CAP,
    "open_questions": OQ,
    "numbers_used": NUM,
    "corrections_applied": CORR,
    "cross_channel_notes": CROSS,
}
(SYN / "digest_earned.json").write_text(json.dumps(DIGEST, ensure_ascii=False, indent=1), encoding="utf-8")
json.loads((SYN / "digest_earned.json").read_text(encoding="utf-8"))   # kiểm JSON hợp lệ

# ───────────────────────────── GHI section_earned.md
def vi_dur(hms: str) -> str:
    m = re.match(r"(\d+)d(\d+)h(\d+)m(\d+)s", hms)
    d, h, mi, s = (int(x) for x in m.groups())
    parts = []
    if d:
        parts.append(f"{d} ngày")
    parts.append(f"{h} giờ")
    parts.append(f"{mi} phút")
    return " ".join(parts)


def row(t, who, what, tier, ref, when=None):
    dd = t["date_utc"][8:10] + "/" + t["date_utc"][5:7]
    hh = t["date_utc"][11:16] if "T" in t["date_utc"] else ""
    return f"| {when or (dd + ' ' + hh).strip()} | {who} | {what} | {tier} | {ref} |"


MD = f"""## Báo chí + cộng đồng + bên thứ ba

> Thang T1–T4 dùng ở đây là thang riêng của báo cáo truyền thông đối thủ (KHÁC Cổng 2 của analysis-integrity): T1 = đã tự mở xem ảnh/khung hình/trang và đọc nội dung; T2 = ngày/số/chú thích do nền tảng trả, chưa xem hình; T3 = bên thứ ba (báo, Reddit, creator khác, trang tổng hợp); T4 = suy luận của người viết. Cửa sổ 13–31/10/2026 (UTC, gồm hai đầu). Điểm, lượt xem, thích, follower là số **tại ngày đọc** (03/11 của agent thu thập, 04/11 của kiểm chứng), không phải số trong cửa sổ. Nghiên cứu: sự kiện, bằng chứng, giới hạn — không khuyến nghị.

### Kết luận kênh

**{VERDICT.split(' (T1 cho nội dung')[0]}** (T1 cho nội dung, T2 cho số; “không thấy” ≠ “không có”). {VERDICT.split('“không thấy” ≠ “không có”). ')[1]}

### Mốc thời gian (13–31/10/2026, UTC)

| Ngày UTC | Ai | Việc | Tầng | Tham chiếu |
|---|---|---|---|---|
| 14/10 03:37 | Creator nhỏ (TikTok) | Video 7 giây tô trang sách Didi Plums bằng marker Ohuhu, ghi công “Ilustradora: @didiplums”, “Marcadores: @Ohuhuart”; không nhắc Colora (597 lượt xem · 47 thích · 5 bình luận, 04/11) | T2 | earned-v02 (kiểm chứng) |
| 14/10 19:53 | Creator nhỏ (TikTok) | **Video 41 giây giới thiệu Colora**: quay màn hình app (trang hôm nay của Didi, bảng tin, Libros, “Generador de paletas Ohuhu”, Buddy Coloring, thử thách); “Disponible solo para Apple”; không #ad ({n(TT['views'])} lượt xem · {TT['likes']} thích · {TT['comments']} bình luận · {TT['shares']} chia sẻ, 04/11) | T1 | earned-v01 (kiểm chứng) |
| 14/10 21:13 | Didi Plums (Facebook) | Reel 75 giây mở hộp Ohuhu Advent Calendar 2026: “Gifted by @ohuhuart”, mã DIDIPLUMS10; không nhắc Colora | T2 | earned-v04 (kiểm chứng) |
| 15/10 14:43 | Người dùng (r/ColoringCozy) | Gallery trang tô trong sách giấy “Summer Cuties” (bản Phần Lan) bằng Ohuhu Honolulu; không hiện app (9 điểm · 6 bình luận) | T1 | earned-01 |
| 16/10 19:24* | MWM (thư mục tự động) | Trang tóm tắt app do máy sinh: Downloads 10k+, 4,7/5, Total Ratings {TWO['mwm_total_ratings_0411']} (04/11; {TWO['mwm_total_ratings_0311']} ở 03/11), ngoài top 30 US Free Lifestyle. *Ngày = metadata sửa trang, không phải ngày đăng | T1 (số: T3) | earned-02 |
| 17/10 18:50 | Người dùng (r/AdultColoring) | Bình luận “didiplums has a palette generator for Ohuhu markers…”; không nhắc app (2 điểm; thread 4 điểm · 3 bình luận) | T1 | earned-03 |
| 18/10 18:11 | Người dùng (r/Coloring) | **Bình luận “I enjoy Colora and Marker Muse…”** (1 điểm; thread 2 điểm · 2 bình luận) | T1 | earned-04 |
| 19/10 14:55 | Người dùng (r/Coloring) | Gallery 3 ảnh trang sách giấy mùa thu, “I’ve really been enjoying Didi Plums coloring books.”; không hiện app (48 điểm · 1 bình luận) | T1 | earned-05 |
| 21/10 03:06 | Người dùng (r/Coloring) | Ảnh trang sách giấy tô marker, “Galaxy Sky in Didi Plums Summer Cuties”; không hiện app (39 điểm · 0 bình luận) | T1 | earned-06 |
| 21/10 16:25 | Colora (Page Facebook, 9 follower) | Reel 25,3 giây “POV: you finally found a coloring app that doesn’t stress you out”, trùng hook và độ dài với reel IG 16:24Z (kênh ig); {FBC['views_seen_in_screenshot_0411']['2026-10-21']} lượt xem trên tab Reels (04/11) | T1 | earned-07 |
| 21/10 20:39 | Didi Plums (Facebook) | Reel 41 giây tô trang “pool party” trong sách Spooky Nights, “available on Amazon”; không nhắc Colora | T2 | earned-v05 (kiểm chứng) |
| 29/10 08:48 | Ohuhu (IG @ohuhuart) | Công bố Advent Calendar 2026 “NOW IN EU & UK”, “Stock is limited, and there won’t be a restock”; không nhắc Didi/Colora ({TWO['ig_ohuhuart_likes_0411']} thích · {TWO['ig_ohuhuart_comments_0411']} bình luận, 04/11) | T1 | earned-08 |
| 29/10 15:03 | Verge Magazine (báo Anh) | Bài PR Ohuhu 2026 Christmas Advent Calendar (24 hộp, 72+ marker, £99.99); toàn văn không nhắc Didi/Colora | T1 | earned-09 |
| 30/10 16:24 | Creator nhỏ (TikTok) | Video tô tranh Halloween bằng “DidiPlums Ohuhu Generator Palette”; chú thích không nhắc Colora (32 thích, 04/11) | T2 | earned-v03 (kiểm chứng) |
| 31/10 14:58 (sát biên: còn {GIO['earned10']}) | Người dùng (r/Coloring) | Gallery 2 trang “90’s Cuties by Didi Plums!” (sách giấy); không hiện app (89 điểm · 11 bình luận; 10/11 bình luận tải được không có chữ Colora) | T1 | earned-10 |
| 31/10 18:42 (sát biên: còn {GIO['earned11']}) | Didi Plums (Facebook) | Reel 41 giây “One last spooky night…” tô marker trang Spooky Nights (sách giấy, bút Ohuhu); chú thích đầy đủ không nhắc Colora | T1 | earned-11 |

Ngày có ít nhất 1 mục: {days_with}/19; không có mục nào trong 7 ngày liền 22–28/10 (tính từ các mục tìm thấy). **Mốc neo ngoài cửa sổ ({len(anc)} mục, trần 3 mỗi nguồn):** Reddit 05/10 (bình luận kèm link App Store và “I just pay the 2.99 weekly”, T1; giá T3), 07/09 (“I use the Colora app”), 22/08 (“colora app” **thêm khi sửa** bình luận sau lúc đăng); bản tin Didi 01/10 (khối “Meet Colora…”), 26/09, 02/09 (“Colora is now on Android!”, T2); TikTok người khác 01/10, 19/05, 28/03 (T2); Page Facebook Colora 29/09 và 24/09 (T2); blog Ohuhu 12/10 và 30/09 (T1); story Apple 07/09 không có Colora (T1). **{len(inw) - R['collector']['n_in_window']} mục trong cửa sổ và 5 mốc neo là mục sót do kiểm chứng** (gắn “kiểm chứng” ở cột tham chiếu hoặc ghi chú).

### Nội dung và thông điệp đáng kể

**Video TikTok 14/10 (earned-v01)** — T1: đã xem 41 khung 1 giây, đọc OCR, nghe lời thoại (whisper)
- Lời thoại (tiếng Anh): “If you like coloring, you have to know this app. It’s called ColorA, and it’s like a social network made for those who love coloring.” · “You can also find pages to color and create your own color palette for each drawing.” · “And if you have markers or juggles [sic], you have a generator of palette specially designed for them.” · “And participate in community challenges.”
- Chú thích: “Si te gusta colorear pero a veces no sabes qué paleta elegir, Colora puede ser tu nuevo aliado … Disponible solo para Apple  Autora: @didiplums”. Không link, không mã giảm giá, không #ad.
- Hình (iPhone): biểu tượng mở app (giây 0); tab “Colorear” với “PÁGINA DE HOY — Shine Anyway por Didi Plums — Desbloquear hoy” và “Páginas premium” (giây 2); bảng tin “Siguiendo/Para ti” (giây 4–12); “Libros” gồm Fall Cuties, Fluffy Hygge, Cozy Shops, Lovely Places (giây 20); “Generador de paletas Ohuhu” và “Paleta manual” (giây 22–30, 38–40); “Buddy Coloring” với “Two toned challenge”, “Northern Lights Challenge” (giây 32–36). Bài của người dùng khác hiện trong bảng tin không được ghi lại.

**Reel Facebook của Colora 21/10 (earned-07)** — T1: đã xem 25 khung 1 giây; không lời thoại
- Chữ trên video “POV: you finally found a coloring app that doesn’t stress you out”; chú thích “… Bringing this autumn scene to life in COLORA, one color at a time. Would you swap a few minutes of scrolling for this?” kèm #colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring.
- Hình: iPad, Apple Pencil chạm biểu tượng Colora (giây 1), lưới trang thư viện (giây 2), tô ly pumpkin spice latte với lá phong và que quế bằng dải màu dưới đáy và bánh xe màu (giây 3–23), khung cuối nền xanh lá. Không CTA, không link. Trang: “App Page”, 9 follower, “AF10 S.R.L. is responsible for this Page”, “Not yet rated (0 reviews)”.

**Reddit** — T1: trang thread đã mở
- 18/10: “If I’m understanding you correctly there are a couple great apps for that. I enjoy Colora and Marker Muse. You can put in the vibe you want and pick how many colors and it’ll generate a palette for you and show you the colors together.” Tính năng mô tả (nhập “vibe”, chọn số màu) không rõ thuộc Colora hay Marker Muse (T4). Thread đăng 14 phút 9 giây trước, người hỏi không nhắc app.
- 17/10: “didiplums has a palette generator for Ohuhu markers if you have those. You can even specify which set you have.” Không nhắc app; app có màn “Generador de paletas Ohuhu” (T1 qua video earned-v01).
- Mốc neo 22/08 (đã chỉnh): câu “Ples consider posting on colora app too for completed pages” được thêm khi sửa; bản lưu 24 giây sau khi đăng không có câu này.

**Ohuhu, Verge, Didi** — Ohuhu và Verge T1 (đã xem ảnh/đọc trang), Didi T2 (chú thích; video chưa xem)
- Didi 14/10: “Thank you @ohuhuart for this lovely Christmas surprise! … And don’t forget to use our code DIDIPLUMS10 for a discount on the Ohuhu website! Gifted by @ohuhuart”.
- Ohuhu 29/10: ảnh bìa “Ohuhu Christmas Art Advent Calendar — NOW IN EU & UK — Shop Ohuhu.com & Ohuhu Amazon US · CA · UK · DE · FR · IT · ES · NL — WHILE SUPPLIES LAST • NO RESTOCKS”; Verge: “Priced at £99.99”. Cả hai không nêu Didi/Colora; Verge đăng sau bài IG {vi_dur(DL['ohuhu_ig_to_verge']['hms'])}.
- Tuyên bố không liên kết (T1: văn bản trang App Store US 04/11; MWM T3): “Colora is not affiliated with, endorsed, or sponsored by Ohuhu.” MWM thêm “The app provides tools compatible with Ohuhu products but operates independently.”

**Bản tin Didi 01/10 (mốc neo, T1)**: “Meet Colora, my digital coloring app. It’s a place where you can: Color Didi Plums pages with markers, pencils and brushes that feel like the real thing. Find a new page every day, with nothing to print.” CTA “Get Colora now on the App Store and start your first page today!”.

Đọc thế nào (T4): nội dung người ngoài về app (video 14/10) trình bày app như “mạng xã hội + bảng màu Ohuhu + thử thách”; phần còn lại của earned nói về sách giấy và công cụ bảng màu của Didi.

### So với 15–17/10

| Trạng thái | Việc | Trước | Nay | Tầng |
|---|---|---|---|---|
""" + "\n".join(f"| {v['status']} | {v['what']} | {v['before']} | {v['now']} | {v['tier']} |" for v in VS) + f"""

### Vắng mặt đã kiểm chứng

""" + "\n".join(f"- **{a['claim']}** {a['proof']}" for a in ABS) + f"""

### Giới hạn và bản đồ năng lực

Số tại hai ngày đọc: Reddit không đổi giữa 03/11 và 04/11; IG @ohuhuart +{TWO['likes_delta']} thích, +{TWO['comments_delta']} bình luận; MWM +{TWO['mwm_delta']} ratings; video TikTok 14/10 +{TT['delta_views_0311_to_0411']} lượt xem so với số của kênh tt_yt ở 03/11. Tuổi mục lúc đọc từ 4 đến 20,3 ngày nên mục mới bị lệch thấp. Người chốt chỉ mở lại các mục ghi ở meta.closer_viewed_t1; ảnh gallery Reddit do kiểm chứng xem rồi xoá (luật dữ liệu cá nhân). Không lưu tên người dùng thường; tên creator chỉ nằm trong URL của digest.

| Việc | Trạng thái | Ghi chú |
|---|---|---|
""" + "\n".join(f"| {c['what']} | {c['status']} | {c['note']} |" for c in CAP) + f"""

### Câu hỏi mở

""" + "\n".join(f"{i}. {q['question']} Thiếu: {q['missing_field']}. Nguồn: {q['source_to_get_it']}" for i, q in enumerate(OQ, 1)) + f"""

### Điều đáng chú ý (T4 — suy luận, không phải khuyến nghị)

- **T4:** Phù hợp với giả thuyết “người ngoài biết Didi Plums như tác giả sách và công cụ bảng màu, ít gắn với app”: trong cửa sổ có 5 mục Reddit nhắc Didi so với 1 nêu Colora; trong mẫu {DS['n_total']} mục, {DS['n_after_launch_flag_palette']} bình luận palette từ 18/03/2026 không có bình luận nào nêu app ({DS['n_after_launch_link_colors']} dẫn link công cụ web, {DS['n_after_launch_link_appstore']} dẫn App Store). Giả thuyết thay thế: quy tắc tự quảng cáo của subreddit, app chỉ có iOS, công cụ web miễn phí dùng được trên mọi máy, mẫu thiên về cụm “didi plums”. Kiểm được: nếu người ngoài biết app có bộ tạo bảng màu thì bình luận palette phải nêu Colora — hiện 0/{DS['n_after_launch_flag_palette']}.
- **T4:** Chuỗi Ohuhu lệch pha: Didi công bố quà tặng 14/10, Ohuhu và báo Anh công bố 29/10 (cách {vi_dur(DL['didi_fb_unboxing_to_ohuhu_ig']['hms'])} ở IG, {vi_dur(DL['didi_fb_unboxing_to_verge']['hms'])} ở Verge) mà không nêu Didi. Có thể là hàng gửi trước ngày bán EU/UK; không có bằng chứng Colora tham gia (App Store ghi không liên kết). Kiểm được: nếu có phối hợp chiến dịch thì Ohuhu/Verge phải nêu Didi hoặc Colora — hiện 0/2 bài.
- **T4:** Video TikTok 14/10 ({n(TT['views'])} lượt xem) là mục có tiếp cận lớn nhất của earned; chỉ 1 trong 40 video gần nhất của creator nhắc Colora (lời của kiểm chứng, không có file thô) nên chưa phải mẫu lặp lại. Không biết động cơ (quà tặng hay tự phát); không #ad và isAd=false không chứng minh không có quan hệ.
- **T4:** Số lượt đánh giá App Store US tăng {TWO['appstore_us_baseline_1710_hist_sum']} → {TWO['appstore_us_ratingCount_0411']} (+{TWO['appstore_us_delta_vs_baseline']}, +{d1(TWO['appstore_us_delta_pct'])}%; kênh ios) trong khi earned chỉ thấy 2 mục người ngoài nêu tên app (1 điểm Reddit, {n(TT['views'])} lượt xem TikTok). Phần earned nhìn thấy khó là nguồn chính, nhưng không loại được phần chưa thấy (Story, TikTok khác, quảng cáo); chưa có chuỗi theo ngày để kiểm.
- **T4:** Nhịp earned thưa và dồn cục: {days_with}/19 ngày có mục, 7 ngày liền 22–28/10 không có; Didi 3 reel Facebook/tháng từ 08/2026 và 3 reel trong cửa sổ (trung vị {FBD['prev_12_windows_median']:.0f}, dải {FBD['prev_12_windows_min']}–{FBD['prev_12_windows_max']} của 12 cửa sổ liền trước) — phù hợp với nhịp đăng của nguồn, không cần giải thích bằng sự kiện riêng.
"""
(SYN / "section_earned.md").write_text(MD, encoding="utf-8")
print("lines in section:", MD.count("\n") + 1)
print("timeline:", len(TIMELINE), "in-window:", len(inw), "anchors:", len(anc))
print("findings:", len(FINDINGS), "vs_baseline:", len(VS), "absences:", len(ABS), "capability:", len(CAP), "open_questions:", len(OQ), "numbers:", len(NUM), "corrections:", len(CORR))
