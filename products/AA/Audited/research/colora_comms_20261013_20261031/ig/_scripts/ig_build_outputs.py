#!/usr/bin/env python3
"""Dựng đầu ra cuối của kênh "ig": items.csv, result.json, graph_media_listing_20261103.csv, metrics_20261103.csv,
và sắp lại graph_call_log.csv (gộp các lệnh probe của meta_organic_voice.py).

Số like/bình luận/lượt xem lấy từ Graph business_discovery (đọc 03/11 ~08:11Z); trung vị và tỷ số tính bằng code.
Nội dung mô tả (xem tận mắt) viết tay ở khối ITEMS bên dưới.
"""
from __future__ import annotations

import csv
import json
import statistics as st
import sys
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
IG = HERE.parent
MEDIA = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig"
RAW = MEDIA / "_raw"
SP = "products/AA/scratchpad/colora-comms-20261103/media/ig"
AU = "products/AA/Audited/research/colora_comms_20261013_20261031/ig"

READ_VIEWS = datetime(2026, 11, 3, 8, 11, 45, tzinfo=timezone.utc)
W0 = datetime(2026, 10, 13, tzinfo=timezone.utc)
W1 = datetime(2026, 11, 1, tzinfo=timezone.utc)


def ts(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")


def vn(n, dec: int = 0) -> str:
    """Định dạng kiểu Việt: dấu chấm hàng nghìn, dấu phẩy thập phân."""
    if n is None:
        return "n/a"
    s = f"{n:,.{dec}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


# ----------------------------------------------------------------- dữ liệu Graph
def latest(glob: str) -> Path:
    return sorted(RAW.glob(glob))[-1]


views = {u: load_json(latest(f"bd_views_{u}_*.json"))["business_discovery"] for u in ("colora_app", "didiplums")}
posts = {u: sorted(d["media"]["data"], key=lambda m: m["timestamp"], reverse=True) for u, d in views.items()}
by_code = {}
for u, lst in posts.items():
    for m in lst:
        by_code[m["permalink"].rstrip("/").split("/")[-1]] = (u, m)

# danh sách đầy đủ didiplums (p1..p5) + colora_app
full_didi = {}
for f in sorted(RAW.glob("bd_didiplums_p*.json"), key=lambda p: int(p.name.split("_p")[1].split("_")[0])):
    for m in load_json(f)["business_discovery"]["media"]["data"]:
        full_didi[m["id"]] = m
caps_didi = {m["id"]: (m.get("caption") or "") for m in full_didi.values()}
colora_first = load_json(latest("bd_colora_app_*.json"))["business_discovery"]
full_colora = {m["id"]: m for m in colora_first["media"]["data"]}


def med(lst, key):
    v = [(m.get(key) or 0) for m in lst]
    return st.median(v) if v else None


def baselines(user: str):
    lst = posts[user]
    rec12 = lst[:12]
    reels = [m for m in lst if m["media_product_type"] == "REELS"]
    r12 = reels[:12]
    return {
        "n_all": len(rec12), "like_all": med(rec12, "like_count"), "cm_all": med(rec12, "comments_count"),
        "n_reel": len(r12), "like_reel": med(r12, "like_count"), "cm_reel": med(r12, "comments_count"),
        "views_reel": med([m for m in r12 if m.get("view_count") is not None], "view_count"),
    }


BASE = {u: baselines(u) for u in posts}


def age_days(m) -> float:
    return (READ_VIEWS - ts(m["timestamp"])).total_seconds() / 86400


def ratio(a, b):
    return (a / b) if (a is not None and b) else None


def fx(r, dec=2):
    return "n/a" if r is None else "×" + vn(r, dec)


def metrics_str(code: str) -> str:
    user, m = by_code[code]
    b = BASE[user]
    like, cm, vw = m.get("like_count"), m.get("comments_count"), m.get("view_count")
    parts = [f"like {vn(like)}, bình luận {vn(cm)}"]
    if vw is not None:
        parts[0] += f", lượt xem (view_count) {vn(vw)}"
    parts[0] += f" (đọc 03/11 ~08:12Z; tuổi bài {vn(age_days(m), 1)} ngày)."
    if m["media_product_type"] == "REELS":
        parts.append(
            f"Trung vị {b['n_reel']} reel gần nhất của @{user} (n={b['n_reel']}): like {vn(b['like_reel'], 1)} · bình luận {vn(b['cm_reel'], 1)} · lượt xem {vn(b['views_reel'], 0)}"
            f" → {fx(ratio(like, b['like_reel']))} · {fx(ratio(cm, b['cm_reel']))} · {fx(ratio(vw, b['views_reel']))}.")
    parts.append(
        f"Trung vị {b['n_all']} bài gần nhất mọi loại (n={b['n_all']}): like {vn(b['like_all'], 1)} · bình luận {vn(b['cm_all'], 1)}"
        f" → {fx(ratio(like, b['like_all']))} · {fx(ratio(cm, b['cm_all']))}.")
    return " ".join(parts)


def short_metrics(code: str) -> str:
    user, m = by_code[code]
    vw = m.get("view_count")
    s = f"like {vn(m.get('like_count'))}, bình luận {vn(m.get('comments_count'))}"
    if vw is not None:
        s += f", lượt xem {vn(vw)}"
    return s + f" (đọc 03/11 ~08:12Z; tuổi {vn(age_days(m), 1)} ngày)"


def ev(user_dir: str, folder: str, code: str, sheets=("sheet_1.jpg",)):
    base = f"{SP}/{user_dir}/{folder}"
    out = [f"{base}/{folder}.mp4", f"{base}/manifest.json"] + [f"{base}/{s}" for s in sheets] + [f"{base}/first_last.jpg", f"{base}/info_scrubbed.json"]
    if (REPO / base / 'dense_1fps.jpg').exists():
        out.insert(2, f"{base}/dense_1fps.jpg")
    out += [f"{AU}/post_facts_20261103.json"]
    out += [f"{SP}/_raw/{latest('bd_views_' + ('colora_app' if user_dir == 'colora_app' else 'didiplums') + '_*.json').name}"]
    return out


# ----------------------------------------------------------------- ITEMS (xem tận mắt — viết tay)
ITEMS: list[dict] = []


def add(**kw):
    ITEMS.append(kw)


# ------- TRONG CỬA SỔ
add(id="ig-01", code="DefUMnNCkR3", kind="ig_reel", in_window=True, boundary=False, tier="T1", mentions="no",
    summary=("Reel 75 giây trên kênh nghệ sĩ @didiplums: mở hộp 'Christmas Art Advent Kit – 24 Days of Creative Joy' của Ohuhu, quay từ trên xuống, chỉ thấy bàn tay; "
             "lần lượt lấy ra thiệp Giáng sinh, khay thông kèm chốt gỗ hình sao, các hộp đánh số, bộ bút marker, phong bì tranh tô, bút hai đầu và ví nhồi bông hình ếch; "
             "phía sau là kệ marker và chồng sách Didi Plums (bìa có chữ 'CUTIES', nhiều khả năng 'Fall Cuties', thấy ở giây 0 và 72–75). Không thấy giao diện/logo Colora, không nhắc Colora. "
             "Caption ghi 'Gifted by @ohuhuart' kèm mã DIDIPLUMS10 (website Ohuhu, Amazon). Nhạc 'Twinkling Lights (Reimagined)' – Auni (JSON nhúng trang bài)."),
    text_seen=("Không có lớp chữ do tác giả chèn; chỉ chữ in trên hộp \"Christmas Art Advent Kit / 24 Days of Creative Joy\" và thiệp viết tay \"Merry Christmas\". "
               "Caption: \"Christmas came a little early this year! 🎄🎁 The Ohuhu Advent Calendar 2026 is here, and I couldn’t resist taking a little peek inside!\" … "
               "\"Thank you @ohuhuart for this lovely Christmas surprise!\" … \"You can find the Advent Calendar on the Ohuhu website and Amazon! And don’t forget to use our code DIDIPLUMS10 for a discount on the Ohuhu website!\" … "
               "\"Gifted by @ohuhuart\" · \"#ohuhu #ohuhumarkers #adventcalendar #christmas2026 #coloring\". Lời thoại: không có (whisper 0 đoạn)."),
    cta=("Mua Ohuhu Advent Calendar 2026 trên website Ohuhu hoặc Amazon; mã giảm giá DIDIPLUMS10 (website Ohuhu); nhãn 'Gifted by @ohuhuart'."),
    note=("Nhãn hợp tác: 'Gifted by @ohuhuart' trong caption + tag @ohuhuart (usertags); JSON nhúng trang bài không có khoá is_paid_partnership/sponsor_tags (không thấy nhãn 'Paid partnership'; "
          "giới hạn: bản xem ẩn danh có thể không hiện nhãn). Thẻ vị trí 'USA'. 10 bình luận hiển thị (đã bỏ username): phần lớn hỏi giá/nơi mua "
          "('Where can I get that I need it and how much it cost', 'WoW, How much is it ?', 'I want it ! But but possible in Europe ...'). Bài này không phải nội dung Colora. Đã xem toàn bộ 75 khung 1 fps (dense_1fps.jpg) + bảng mốc 4 giây: không có màn hình ứng dụng nào."),
    folder=("didiplums", "20261014_DefUMnNCkR3"), sheets=("sheet_1.jpg", "sheet_2.jpg"))

add(id="ig-02", code="Dew0NRcK7Ug", kind="ig_reel", in_window=True, boundary=False, tier="T1", mentions="yes",
    summary=("Reel 25 giây của kênh app @colora_app, đồng tác giả với @didiplums (header 'colora_app and didiplums'; JSON nhúng: coauthor_producers = tài khoản didiplums; bài cũng hiện trên lưới của @didiplums). "
             "Cảnh máy tính bảng đặt trên bàn, bút cảm ứng tô trang mùa thu (cốc đồ uống có bí ngô, lá phong, que quế) rồi tô nền xanh lá; kệ marker ở phông nền. "
             "Thấy giao diện app Colora: màn hình khởi động có biểu tượng và chữ 'colora' (giây ~1–2), thư viện trang dạng lưới (giây ~2–3), dải bảng màu dưới đáy, thanh công cụ bên trái, bánh xe chọn màu (giây ~19–20). "
             "Không có lời thoại; trong cả 25 khung 1 fps đã xem không thấy chữ CTA, link hay badge cửa hàng — chỉ có dòng chữ hook ở giây 0–2."),
    text_seen=("Chữ trên màn hình (giây 0–2): \"POV: you finally found a coloring app that doesn’t stress you out.\" "
               "Caption: \"POV: you finally found a coloring app that doesn’t stress you out 🍂☕️ Just a cozy fall page, warm colors, and a little moment for yourself. Bringing this autumn scene to life in COLORA, one color at a time. "
               "Would you swap a few minutes of scrolling for this? ✨ #colora #cozycoloring #digitalcoloring #colorwithme #fallcoloring\". "
               "Lời thoại: không có (whisper 0 đoạn; âm thanh gốc 'Original audio' của colora_app, mean_volume −22,8 dB)."),
    cta=("Không có CTA tải app trong video hay caption; chỉ câu hỏi tương tác 'Would you swap a few minutes of scrolling for this?'. Link nằm ở bio @colora_app (getcolora.com)."),
    note=("5/8 bình luận hiển thị (đã bỏ username): \"What is the name?\" (27/10), \"Qual app\" (25/10), \"Is it for iOS or Android?\" (22/10), "
          "\"I wish this was available on the Android app! 😢\" (21/10, 6 like), \"Amazing application ❤️\" (21/10); không thấy phản hồi của chủ bài trong số hiển thị; 3 bình luận còn lại không hiển thị. "
          "Cùng dạng 'chữ hook + tô trên máy tính bảng' với hai reel neo 24/09 và 29/09 (T1); khác ở chỗ bản này không có chữ nào ngoài hook. "
          "Thẻ vị trí 'USA'; tag @didiplums. Số liệu của bài cộng tác là số gộp, không tách được phần của từng tài khoản (T2). Đã xem toàn bộ 25 khung 1 fps (dense_1fps.jpg) và bảng mốc 2 giây."),
    folder=("colora_app", "20261021_Dew0NRcK7Ug"), sheets=("sheet_1.jpg",))

add(id="ig-03", code="DexSQiLOIVH", kind="ig_reel", in_window=True, boundary=False, tier="T1", mentions="no",
    summary=("Reel 41 giây của @didiplums: tô marker trên giấy một trang 'pool party' (ma, kẹo, bí ngô) trong sách Spooky Nights, kết bằng cảnh bìa sách. "
             "Không thấy giao diện/logo Colora, không nhắc Colora; CTA là sách bán trên Amazon. Nhạc 'With The Morning Light' – The_Mountain (JSON nhúng trang bài)."),
    text_seen=("Chữ trên màn hình (giây 0,3): \"POV: You’re not ready for spooky season to end 👻🎃\". "
               "Caption: \"Spooky season is almost over, but nobody’s leaving this pool party yet! 👻🎃 Still time for a little swim and way too much candy. 🍬 This page is from Spooky Nights, my Halloween coloring book available on Amazon. "
               "#didiplums #adultcoloring #coloringbookforadults #halloweencoloring #spookycoloring\". "
               "Lời thoại: whisper trả \"Thank you.\" (0–2 giây) — nghi nhiễu trên nền nhạc, chưa xác nhận bằng nghe."),
    cta="Sách Spooky Nights 'available on Amazon'.",
    note=("Một bình luận (22/10) hỏi: \"Hi! Wondering if someone could add the Maui ohuhu markers (160 pack) to the Ohuhu Palette Generator?\" — nhắc công cụ 'Ohuhu Palette Generator' "
          "(có trên Linktree của Didi: colors.didiplums.com; theo mốc nền cũng là tính năng trong app Colora). Không thấy phản hồi của chủ bài trong số hiển thị. Thẻ vị trí 'USA'. Đã xem toàn bộ 41 khung 1 fps (dense_1fps.jpg) + bảng mốc 3 giây: không có màn hình ứng dụng nào."),
    folder=("didiplums", "20261021_DexSQiLOIVH"), sheets=("sheet_1.jpg",))

add(id="ig-04", code="DfK0wrtuCTv", kind="ig_reel", in_window=True, boundary=True, tier="T1", mentions="no",
    summary=("Reel 41 giây của @didiplums: tô marker một trang phòng ngủ Halloween (nhân vật đọc sách 'HORROR', chó ngủ, đèn dầu, lọ ếch) trong sách Spooky Nights, kết bằng cảnh bìa sách; "
             "thấy bút có chữ 'Ohuhu' trên thân (giây 3). Không thấy giao diện/logo Colora, không nhắc Colora; CTA là sách bán trên Amazon."),
    text_seen=("Chữ trên màn hình (giây 0,3–3): \"One last spooky night…\". "
               "Caption: \"One last spooky night… can we make it last a little longer? 🎃🌙 Just one more scary story and a few extra treats before Halloween is over. 🍬 This page is from Spooky Nights, my Halloween coloring book available on Amazon. ✨ "
               "#didiplums #adultcoloring #coloringbookforadults #halloweencoloring #spookycoloring\". Lời thoại: không có. Âm thanh: 'Original audio' của didiplums."),
    cta="Sách Spooky Nights 'available on Amazon'.",
    note=("Đăng 2026-10-31T18:42:41Z — cách biên cuối cửa sổ 5 giờ 17 phút (boundary_flag). Tuổi bài chỉ 2,6 ngày khi đọc nên like/lượt xem chưa ổn định; so sánh với bài lâu năm bị lệch thấp. "
          "2 bình luận hiển thị là biểu tượng/khen ngắn. Thẻ vị trí 'USA'. Đã xem toàn bộ 41 khung 1 fps (dense_1fps.jpg) + bảng mốc 3 giây: không có màn hình ứng dụng nào."),
    folder=("didiplums", "20261031_DfK0wrtuCTv"), sheets=("sheet_1.jpg",))

# ------- NEO (3 bài ngay trước cửa sổ mỗi tài khoản)
add(id="ig-05", code="Dd4R6nMKhhi", kind="ig_reel", in_window=False, boundary=False, tier="T1", mentions="yes",
    summary=("[Neo @colora_app] Reel 43,5 giây, đồng tác giả @didiplums: tô trang Hy Lạp (đền cột, nhân vật thú đội mũ lưỡi trai, biển 'SOUVENIRS') trên máy tính bảng, thấy bảng màu của app; "
             "hook 'POV: it's 10pm and this is your therapy now' trùng nguyên văn một thông điệp quảng cáo Meta đã ghi ở mốc nền."),
    text_seen=("Chữ trên màn hình (giây 0,3–4): \"POV: it's 10pm and this is your therapy now\". Caption: \"My little escape for tonight: Athens, headphones on, and Colora open 🎨🏛️ Coloring one detail at a time with the ASMR sounds is the perfect way to switch off ✨ "
               "#colora #coloringapp #digitalcoloring #adultcoloringbook #asmrcoloring\". whisper trả \"Don't forget to like, subscribe, and share!\" (giây 30) — nghi nhiễu, chưa xác nhận."),
    cta="Không có CTA tải trong caption; link ở bio.",
    note="Bình luận hiển thị (đã bỏ username) gồm lời xin bản Android và lời phàn nàn về chi phí. Cách cửa sổ 14 ngày; cách reel kế tiếp (21/10) 22 ngày.",
    folder=("colora_app", "20260929_Dd4R6nMKhhi"), sheets=("sheet_1.jpg",))

add(id="ig-06", code="DdsHUK-K9Ba", kind="ig_reel", in_window=False, boundary=False, tier="T1", mentions="yes",
    summary=("[Neo @colora_app] Reel 33 giây, đồng tác giả @didiplums: thư viện trang trong app (giây 2,5) rồi tô trang 'CUTE COLA' tông xanh dương/vàng; không lời thoại. "
             "Hook 'I replaced doomscrolling with this' trùng nguyên văn một thông điệp quảng cáo Meta đã ghi ở mốc nền. Reel nhiều lượt xem nhất trong 5 reel của tài khoản."),
    text_seen=("Chữ trên màn hình (giây 0–3): \"I replaced doomscrolling with this\". Caption: \"My new evening routine: phone on silent, lights down, and Colora open 🎨 Filling in one color at a time is the most calming thing of my evening ✨ "
               "#colora #coloringapp #digitalcoloring #adultcoloringbook #alcoholmarkers\"."),
    cta="Không có CTA tải trong caption; link ở bio.", note="Cách cửa sổ 19 ngày.",
    folder=("colora_app", "20260924_DdsHUK-K9Ba"), sheets=("sheet_1.jpg",))

add(id="ig-07", code="DdWdiLCqkQJ", kind="ig_reel", in_window=False, boundary=False, tier="T1", mentions="yes",
    summary=("[Neo @colora_app] Reel 75 giây, người kể ngôi thứ nhất (nhiều khả năng Didi: 'Well, I built one', 'remember my Ohuhu palette generator?') giới thiệu app như mạng xã hội chỉ có trang tô ('no food pics, no selfies'; 'every single person who follows you sees it. Not some of them, all of them.'), tô màu kỹ thuật số trên iPhone/iPad, Buddy Coloring, hồ sơ, thử thách hằng tháng, thư viện/wishlist sách, Ohuhu Palette Generator; "
             "kết bằng màn 'colora' + badge App Store. Không phải bài cộng tác (header chỉ có colora_app); ít lượt xem nhất trong 5 reel của tài khoản."),
    text_seen=("Chữ trên màn hình: \"WHAT IF COLORING HAD…\" · \"IT'S CALLED COLORA getcolora.com\" · \"JUST COLORED PAGES CREATIVITY\" · \"INVITE SOMEONE COLOR IT\" · \"NEW CHALLENGE\" · \"OHUHU PALETTE GENERATOR\" · \"SEE YOUR PAGES IN THERE\". "
               "Caption: \"✨ The app for coloring lovers! 🎨 Still haven’t tried Colora? 👀 Here’s what you missed since launch (now also on Android): …(Digital coloring is only iOS for now)\". "
               "Lời thoại (whisper): \"What if coloring had its own app? Well, I built one. It's called Kalora.\" … \"Just go to getkalora.com and get it.\" — whisper nhận sai tên; chữ trên màn hình ghi 'COLORA' / 'getcolora.com'."),
    cta="Tải app: link ở bio; màn cuối có badge 'Download on the App Store'; 'Colora is free' (lời thoại, qua whisper).",
    note="Caption 'Digital coloring is only iOS for now' (T2) — khớp bình luận xin bản Android ở reel 29/09 và 21/10. Cách cửa sổ 27 ngày.",
    folder=("colora_app", "20260916_DdWdiLCqkQJ"), sheets=("sheet_1.jpg", "sheet_2.jpg"))

add(id="ig-08", code="Dd96LK4AGd8", kind="ig_post", in_window=False, boundary=False, tier="T1", mentions="no",
    summary=("[Neo @didiplums] Carousel 4 ảnh 'Which cover do you prefer?': bình chọn bìa A/B/C của sách mới 'Winter Cuties – cute friends coloring book'. Không nhắc Colora."),
    text_seen="Ảnh 1: \"Which cover do you prefer? Swipe ->\"; ảnh 2–4: \"A\" / \"B\" / \"C\" (bìa Winter Cuties). Caption: \"Which cover do you prefer? 🎄 Tell me in the comments and let me know why! ❄️\".",
    cta="Bình chọn bằng bình luận (không có link).",
    note="Dạng 'chọn bìa' lặp lại: 05/01, 03/08, 31/08, 01/10 (caption cùng mẫu; T2). Không có view_count cho carousel. Cách cửa sổ 11 ngày.",
    folder=None, sheets=())

add(id="ig-09", code="Dd1lqwIOg4R", kind="ig_reel", in_window=False, boundary=False, tier="T1", mentions="no",
    summary="[Neo @didiplums] Reel 32 giây: tô trang 'taxi' Halloween trong Spooky Nights, kết bằng bìa sách; nhạc 'A Little Time to Stay' – EMMA JAZZ; không nhắc Colora.",
    text_seen="Chữ trên màn hình (giây 0): \"33 days to Halloween... Spooky mood ON!\". Caption: \"Spooky coloring season has officially begun! 🎃✨ … This page is from Spooky Nights, my new coloring book available on Amazon.\"",
    cta="Sách Spooky Nights 'available on Amazon'.", note="Cách cửa sổ 15 ngày.",
    folder=("didiplums", "20260928_Dd1lqwIOg4R"), sheets=("sheet_1.jpg",))

add(id="ig-10", code="DdwJeUqu2u0", kind="ig_reel", in_window=False, boundary=False, tier="T1", mentions="no",
    summary=("[Neo @didiplums] Reel 46 giây thử thách Ohuhu #OhuhuColorAndBlend, đồng tác giả @ohuhuart: tô trang miễn phí của Didi, kêu gọi tải trang ở link bio và dùng hashtag; giải 'Ohuhu Honolulu 2S 120-Color Set'. Không nhắc Colora."),
    text_seen=("Chữ trên màn hình: \"COLOR THIS PAGE FOR A CHANCE TO WIN AN OHUHU MARKER SET!\" · \"Download this free page – Link in bio\" · \"Use #ohuhublendingweek\" · \"THE WINNER GETS AN OHUHU HONOLULU 2S 120-COLOR SET!\" · \"Full details in caption\". "
               "Caption: \"🎨 Didi Plums x Ohuhu #OhuhuColorAndBlend Challenge! … 1️⃣ Download my FREE coloring page from the link in bio … 📅 September 26- October 10\"."),
    cta="Tải trang tô miễn phí ở link bio; thi tô màu 26/09–10/10 có giải marker Ohuhu.",
    note="Cách cửa sổ 17 ngày. Link thử thách vẫn là link đầu tiên trong Linktree ở 03/11 dù kỳ nhận bài kết thúc 10/10.",
    folder=("didiplums", "20260926_DdwJeUqu2u0"), sheets=("sheet_1.jpg",))

# ------- CHỈ CÓ TRONG items.csv (ngữ cảnh, không đưa vào result.json)
EXTRA = []


def add_extra(**kw):
    EXTRA.append(kw)


add_extra(id="ig-11", code="DdUyqWzKSBw", kind="ig_reel", date_override=None, tier="T2", mentions="yes",
          summary="[Ngữ cảnh] Reel đầu tiên của @colora_app (15/09), đồng tác giả @didiplums (JSON nhúng trang bài). Chưa xem hình/video, chỉ có caption + số liệu.",
          text_seen="Caption: \"I made the app I always wanted for coloring. 🎨 Colora lets you cozy color on your iPhone or iPad, with the same color shades and the same soothing sound you already love on paper. Pick a page, pick a color, and just start. Getting nice results is so easy. Try it today and show me what you make 💛 #coloringapp #digitalcoloring #adultcoloringbook #ipadcoloring #alcoholmarkers\"",
          cta="'Try it today and show me what you make' (không có link trong caption).", note="Không nằm trong lưới 12 ô đầu của @didiplums ở bản xem ẩn danh (vị trí kỳ vọng giữa 24/09 và 15/09); có tính vào media_count của @didiplums theo phép tính (xem notes.md).")
for code, label in (("DdCQht0OA--", "08/09"), ("Dctyr97uHgq", "31/08"), ("DXC8bdkDoGB", "12/04"), ("DWW2WG_jN7G", "26/03")):
    add_extra(id=f"ig-{12 + ['DdCQht0OA--','Dctyr97uHgq','DXC8bdkDoGB','DWW2WG_jN7G'].index(code)}", code=code, kind="ig_reel", tier="T2", mentions="yes",
              summary=f"[Ngữ cảnh] Reel {label}/2026 trên feed @didiplums có nhắc Colora trong caption (bài Colora gần nhất trước cửa sổ trên feed riêng của Didi là 08/09). Chưa xem hình/video, chỉ caption + số liệu Graph.",
              text_seen="", cta="", note="Một trong 4 bài/50 bài gần nhất của @didiplums có từ 'Colora' trong caption (03/26, 04/12, 08/31, 09/08).")


# ----------------------------------------------------------------- dựng bản ghi
def build_item(spec: dict) -> dict:
    code = spec["code"]
    user, m = by_code[code]
    date = ts(m["timestamp"]).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    in_w = W0 <= ts(m["timestamp"]) < W1
    rec = {
        "id": spec["id"], "date_utc": date, "in_window": in_w if spec.get("in_window") is None else spec["in_window"],
        "kind": spec["kind"], "url": m["permalink"],
        "summary": spec["summary"], "text_seen": spec.get("text_seen", ""),
        "metrics": metrics_str(code) if spec["id"] <= "ig-10" else short_metrics(code),
        "mentions_colora": spec["mentions"], "cta_offer": spec.get("cta", ""), "tier": spec["tier"],
        "date_basis": "ngày đăng (Graph timestamp, UTC)",
        "boundary_flag": bool(spec.get("boundary", False)),
        "note": spec.get("note", ""),
    }
    if spec.get("folder"):
        u, f = spec["folder"]
        rec["evidence_paths"] = ev(u, f, code, spec.get("sheets", ("sheet_1.jpg",)))
    elif code == "Dd96LK4AGd8":
        rec["evidence_paths"] = [f"{SP}/didiplums/20261001_Dd96LK4AGd8/carousel_montage.jpg", f"{SP}/didiplums/20261001_Dd96LK4AGd8/imgs/instagram_01.jpg",
                                 f"{SP}/didiplums/20261001_Dd96LK4AGd8/social_extract.json", f"{AU}/post_facts_20261103.json"]
    else:
        rec["evidence_paths"] = [f"{AU}/graph_media_listing_20261103.csv", f"{SP}/_raw/{latest('bd_views_didiplums_*.json').name}"]
    return rec


items = [build_item(s) for s in ITEMS]
extras = [build_item({**s, "in_window": False}) for s in EXTRA]
# caption đầy đủ cho extra từ Graph p1
for s, rec in zip(EXTRA, extras):
    if not rec["text_seen"]:
        for m in full_didi.values():
            if m["permalink"].rstrip("/").split("/")[-1] == s["code"]:
                rec["text_seen"] = "Caption: \"" + (m.get("caption") or "").replace("\n", " / ")[:420] + "\""
                break

# ------ dòng ảnh chụp hồ sơ / Linktree / probe / đối chiếu (chỉ items.csv)
SNAP = [
    dict(id="ig-16", date_utc="2026-11-03T07:33:10Z", kind="profile_snapshot", url="https://www.instagram.com/colora_app/",
         summary="Hồ sơ @colora_app đọc 03/11: 1.007 follower (Graph 07:33Z; 1.008 trang web 07:48Z; 1.009 Graph 08:11Z), đang theo dõi 22, 5 bài (đủ 5 reel), bio '🎨 Cozy coloring app / 👥 Coloring community / 🌈 One new page every day ⬇️', website getcolora.com. Lưới công khai hiện đúng 5 ô; không thấy highlight.",
         text_seen="Bio: \"🎨 Cozy coloring app 👥 Coloring community 🌈 One new page every day ⬇️\" · getcolora.com",
         metrics="followers 1.007 / follows 22 / media_count 5 (Graph 07:33:10Z). Mốc: 592 (15/10), 614 (17/10) → +393 (+64,0%) so với 17/10.",
         mentions="yes", cta="getcolora.com", tier="T2", ev=[f"{AU}/graph_call_log.csv", f"{SP}/_web/web_ig_colora_app.png", f"{SP}/_web/web_ig_colora_app.json"],
         note="Ảnh chụp trang đã xem (T1) cho phần bio/lưới/highlight; số follower là T2. Nguyên nhân tăng follower chưa xác định."),
    dict(id="ig-17", date_utc="2026-11-03T07:33:10Z", kind="profile_snapshot", url="https://www.instagram.com/didiplums/",
         summary="Hồ sơ @didiplums đọc 03/11: 69.119 follower (Graph 07:33Z; 69.117 lúc 08:11Z), đang theo dõi 829, 239 bài; bio nêu 'Represented by @the_bright_agency', 'Spooky Nights OUT NOW!', '20+ Free Coloring Pages', link linktr.ee/didiplums; không nhắc Colora trong bio; 5 highlight tên sách (Family Moments, FluffyChristmas, Cozy Hygge, Spooky Times, Fluffy Times).",
         text_seen="Bio: \"💫 Represented by @the_bright_agency 🎨 Stress-relieving coloring books 🔥 Spooky Nights OUT NOW! ⬇️ 💕 20+ Free Coloring Pages 👇 Download below\" · linktr.ee/didiplums",
         metrics="followers 69.119 / follows 829 / media_count 239. Mốc: 69.010 (15/10), 69.032 (17/10) → +87 (+0,13%) so với 17/10.",
         mentions="no", cta="linktr.ee/didiplums", tier="T2", ev=[f"{AU}/graph_call_log.csv", f"{SP}/_web/web_ig_didiplums.png", f"{SP}/_web/web_ig_didiplums.json"],
         note="Bio không đổi so với mốc 17/10 (theo bản đã có). Có huy hiệu Threads cạnh tên (kênh Threads @didiplums — ngoài phạm vi kênh này)."),
    dict(id="ig-18", date_utc="2026-11-03T07:48:10Z", kind="profile_snapshot", url="https://linktr.ee/didiplums",
         summary="Linktree của Didi đọc 03/11: link #1 'Didi Plums x Ohuhu Coloring Page – #OhuhuColorAndBlend Challenge' (utm_campaign=ohuhu); link #2 'Colora: Cozy Coloring + Community App' (App Store id6755427681 + tuỳ chọn Google Play app.getcolora.android); sau đó 8 link sách (mybook.to), 'Digital Books – Buy 3 Get 1 Free', 'Didi Plums’ Ohuhu Palette Generator' (colors.didiplums.com), 'Get 20+ free coloring pages' (newsletter.didiplums.com), khối Shop 21 sản phẩm.",
         text_seen="Link #2: \"Colora: Cozy Coloring + Community App\" (App Store) — https://apps.apple.com/app/colora-coloring-community/id6755427681",
         metrics="og:updated_time = 2026-09-26T13:27:03Z (trước cửa sổ); ID link tăng dần theo thời gian tạo: Ohuhu challenge 600524613 (mới nhất), Spooky Nights 597486127, Colora 552461316.",
         mentions="yes", cta="Colora (App Store/Google Play), newsletter 20+ trang miễn phí", tier="T1",
         ev=[f"{AU}/linktree_didiplums_20261103.txt", f"{SP}/_web/linktree_didiplums.png", f"{SP}/_web/linktree_didiplums.json"],
         note="Không có bản chụp trước 03/11 để so (Wayback CDX linktr.ee trả HTTP 403). Theo og:updated_time, không thấy chỉnh sửa sau 26/09; chưa chắc phản ánh mọi loại chỉnh sửa."),
    dict(id="ig-19", date_utc="2026-11-03T07:44:03Z", kind="other", url="https://www.instagram.com/colora_community/",
         summary="Dò handle IG khác: getcolora, coloraapp, getcolora.app → 'Profile isn't available' (giống handle giả đối chứng). colora_community (66 follower/26 bài; logo 'COLORA community', nội dung sự kiện/cộng đồng địa phương, chữ trên ảnh lưới có vẻ là tiếng Indonesia) = thực thể khác. colora.coloring (6 follower, 0 bài, bio 'Welcome to Colora… Color your calm.', logo anh đào–nơ hồng) = chưa xác định liên hệ. umelabs ('Umelabs Technologies – Digital Transformation Expert', 0 follower, website không phân giải) = chưa xác định. colora.app/colora.art/colora.official = thực thể khác.",
         text_seen="Tiêu đề trang: \"Profile isn't available • Instagram\" (getcolora, coloraapp, getcolora.app, đối chiếu giả zq_colora_x7k4w9); \"COLORA🎀🍒 (@colora.coloring)\"; \"Umelabs Technologies (@umelabs)\".",
         metrics="Graph business_discovery: 7/7 handle (gồm handle giả) trả '110/2207013: Invalid user id' → không phân biệt được; đường web ẩn danh phân biệt được (đối chứng dương colora_app, đối chứng giả).",
         mentions="unknown", cta="", tier="T1", ev=[f"{AU}/_probe/competitor_profiles_20261103.csv", f"{AU}/web_snapshots_20261103.json", f"{SP}/_web/web_ig_colora.coloring.png"],
         note="Không tìm thấy tài khoản IG chính thức khác của Colora/Ume Labs/AF10 bằng cách dò này; không phủ nhận được tài khoản có handle khác hoặc không công khai."),
    dict(id="ig-20", date_utc="2026-11-03T07:52:25Z", kind="other", url="https://www.instagram.com/didiplums/",
         summary="Đối chiếu media_count @didiplums = 239: Graph liệt kê đủ 234 bài riêng (5 trang; cũ nhất 2024-07-02); 5 bài còn lại là bài cộng tác thuộc tài khoản khác mà didiplums là đồng tác giả — 4 bài của @colora_app (15/09, 24/09, 29/09, 21/10) + 1 bài của @ohuhuart (26/09). Khớp ở cả hai mốc: 236 (17/10) = 232 + 4; 239 (03/11) = 234 + 5.",
         text_seen="Header trang bài: \"colora_app and didiplums\" (15/09, 24/09, 29/09, 21/10); lưới @didiplums 12 ô đầu có 3 bài colora_app + 1 bài ohuhuart.",
         metrics="234 + 5 = 239 (03/11); 232 + 4 = 236 (17/10).",
         mentions="yes", cta="", tier="T2", ev=[f"{AU}/graph_media_listing_20261103.csv", f"{AU}/post_facts_20261103.json", f"{SP}/_web/web_ig_didiplums.png"],
         note="Bài 15/09 của colora_app có coauthor_producers = didiplums nhưng không thấy trong 12 ô đầu của lưới ẩn danh — chưa kiểm được trực tiếp việc nó nằm ở lưới Didi (cần đăng nhập để cuộn); phép tính chỉ khớp khi tính bài này."),
]

# ----------------------------------------------------------------- ghi items.csv
COLS = ["id", "date_utc", "in_window", "kind", "url", "summary", "text_seen", "metrics", "mentions_colora", "cta_offer", "tier", "evidence_paths", "note"]
with (IG / "items.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS)
    w.writeheader()
    for rec in items + extras:
        r = {k: rec.get(k, "") for k in COLS}
        r["in_window"] = str(bool(rec["in_window"])).lower()
        r["evidence_paths"] = " ; ".join(rec.get("evidence_paths", []))
        w.writerow(r)
    for s in SNAP:
        w.writerow({"id": s["id"], "date_utc": s["date_utc"], "in_window": "false", "kind": s["kind"], "url": s["url"], "summary": s["summary"],
                    "text_seen": s["text_seen"], "metrics": s["metrics"], "mentions_colora": s["mentions"], "cta_offer": s["cta"], "tier": s["tier"],
                    "evidence_paths": " ; ".join(s["ev"]), "note": s["note"]})

# ----------------------------------------------------------------- graph_media_listing
with (IG / "graph_media_listing_20261103.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["account", "media_id", "timestamp_utc", "media_type", "media_product_type", "permalink", "like_count_0733Z", "comments_count_0733Z", "caption_first160"])
    for u, d in (("colora_app", full_colora), ("didiplums", full_didi)):
        for m in sorted(d.values(), key=lambda m: m["timestamp"], reverse=True):
            cap = (m.get("caption") or "").replace("\n", " ")[:160]
            w.writerow([u, m["id"], m["timestamp"], m["media_type"], m.get("media_product_type", ""), m["permalink"], m.get("like_count", ""), m.get("comments_count", ""), cap])

# ----------------------------------------------------------------- metrics CSV (12 bài gần nhất + bài trong cửa sổ)
with (IG / "metrics_20261103.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["account", "timestamp_utc", "type", "code", "like", "comments", "view_count", "age_days_at_read", "in_window", "in_last12_any", "in_last12_reels"])
    for u, lst in posts.items():
        reels12 = {m["id"] for m in [m for m in lst if m["media_product_type"] == "REELS"][:12]}
        last12 = {m["id"] for m in lst[:12]}
        for m in lst[:20]:
            w.writerow([u, m["timestamp"], m["media_product_type"], m["permalink"].rstrip("/").split("/")[-1], m.get("like_count"), m.get("comments_count"), m.get("view_count", ""),
                        f"{age_days(m):.1f}", str(W0 <= ts(m["timestamp"]) < W1).lower(), str(m["id"] in last12).lower(), str(m["id"] in reels12).lower()])
    w.writerow([])
    w.writerow(["baseline", "account", "n_all12", "median_like_all12", "median_comments_all12", "n_reels12", "median_like_reels12", "median_comments_reels12", "median_views_reels12"])
    for u, b in BASE.items():
        w.writerow(["baseline", u, b["n_all"], b["like_all"], b["cm_all"], b["n_reel"], b["like_reel"], b["cm_reel"], b["views_reel"]])

# ----------------------------------------------------------------- sổ lệnh Graph (gộp probe)
log = IG / "graph_call_log.csv"
rows = list(csv.DictReader(log.open(encoding="utf-8-sig", newline="")))
if not any("meta_organic_voice" in (r.get("agent_script") or "") for r in rows):
    probe_time = "2026-11-03T07:44:03Z"
    rows.append({"seq": "", "utc_time": probe_time, "agent_script": "meta_organic_voice.py compet --probe", "purpose": "probe: tìm kênh IG đọc được (me/accounts)", "node": "me/accounts", "fields": "id,name,access_token,instagram_business_account{id,username,name}", "http": "200", "error_code": "", "error_message": "", "rows_returned": ""})
    for u in ("getcolora", "coloraapp", "colora_community", "colora.coloring", "umelabs", "getcolora.app", "zq_colora_x7k4w9"):
        rows.append({"seq": "", "utc_time": probe_time, "agent_script": "meta_organic_voice.py compet --probe", "purpose": f"probe handle IG: {u}" + (" (đối chứng giả)" if u.startswith("zq_") else ""),
                     "node": "17841435896891283", "fields": f"business_discovery.username({u}){{username,name,followers_count,follows_count,media_count,biography,website}}",
                     "http": "400", "error_code": "110/2207013", "error_message": "Invalid user id", "rows_returned": ""})
rows.sort(key=lambda r: r["utc_time"])
for i, r in enumerate(rows, 1):
    r["seq"] = i
with log.open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["seq", "utc_time", "agent_script", "purpose", "node", "fields", "http", "error_code", "error_message", "rows_returned"])
    w.writeheader()
    w.writerows(rows)

# ----------------------------------------------------------------- in tóm tắt kiểm tra
print("graph calls logged:", len(rows))
for rec in items:
    print(rec["id"], rec["date_utc"], rec["in_window"], rec["url"].split(".com")[1])
    print("   ", rec["metrics"])
(IG / "_items_preview.json").write_text(json.dumps({"items": items}, ensure_ascii=False, indent=2), encoding="utf-8")
