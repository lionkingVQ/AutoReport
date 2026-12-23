"""Finalize branch-1 outputs: charts CSVs (curated flags), rank matrix, Play snapshot, publisher context.
usage: python -I -X utf8 finalize.py <store_dir>
All inputs are previously downloaded public data (parsed as text/JSON only).
"""
import json, re, os, sys, csv, glob, html

S = sys.argv[1]
RAW = os.path.join(S, "_raw")
READ_DATE = "2026-10-17"

# ---------------------------------------------------------------- tracked apps
SNAP = list(csv.DictReader(open(os.path.join(S, "apps_us_snapshot_20261017.csv"), encoding="utf-8-sig")))
TRACK = {r["track_id"]: (r["group"], r["app"]) for r in SNAP}
SHORT = {  # short labels for the matrix
    "1183717726": "Lake", "1062006344": "Pigment", "6752579720": "Infinity", "1517805311": "Color Pop",
    "1027352017": "Recolor", "1009442510": "Colorfy", "6741319460": "Cozy Home", "6745823845": "Color Goods",
    "6755427681": "Colora", "1407852246": "Happy Color", "1557392270": "Zen Color", "1274972321": "Pixel Art (Easybrain)",
    "1420058690": "Paint by Number (Oakever)", "1528595748": "Finch", "571800810": "Calm", "493145008": "Headspace",
    "1317978215": "Color by Number (Wildlife)", "1355384062": "Coloring Book for Adults - App", "1318233975": "Dazzly",
    "1360270159": "April - Oil Painting by Number", "6745960433": "Diamond Painting: Antistress",
    "1031002863": "Color Therapy Coloring Number", "1424916256": "Artbook - Paint by Number",
    "1241675283": "Colorgram", "1093108529": "Coloring Book for Me", "6810562342": "Santa Color By Number Games",
    "6761757565": "Colorever (Oakever)", "6759081967": "Jewel Coloring",
}
# coloring apps seen in charts but NOT looked up (kids / seasonal / tiny / AA public listing)
OTHER_COLORING = {
    "6744361460": "Artasy - Cozy Coloring Book",  # public listing only; AA internal data not used (constraint 3)
    "1156137053": "Coloring Book for Adults. (HobbyApps)", "1400326821": "Disney Coloring World (kids)",
    "6446950319": "Disney Frozen Royal Castle (kids)", "6621227599": "FillColor: Bliss Coloring Book",
    "1484750572": "Halloween Color by Number Game", "1140487708": "Hey Duggee Colouring (kids)",
    "6479971966": "Satisfying Coloring", "1568546440": "culur: Custom Color by Number",
    "1596254632": "Dark Color: Paint by Number", "6748826167": "Colorify: Coloring Book Maker",
    "1669217910": "Coloring ASMR",
}
GENRE_NAME = {"ALL": "All apps", "6027": "Graphics & Design", "6016": "Entertainment", "6012": "Lifestyle",
              "6013": "Health & Fitness", "6014": "Games", "7012": "Games>Puzzle(7012)",
              "7003": "Games>subgenre 7003 (label unverified)", "6018": "Books"}
FEED_NAME = {
    "topgrossingapplications": "legacy_top_grossing_iphone", "topfreeapplications": "legacy_top_free_iphone",
    "toppaidapplications": "legacy_top_paid_iphone", "topgrossingipadapplications": "legacy_top_grossing_ipad",
    "topfreeipadapplications": "legacy_top_free_ipad", "toppaidipadapplications": "legacy_top_paid_ipad",
}

rows = []
for f in sorted(glob.glob(os.path.join(RAW, "charts", "legacy_*.json"))):
    base = os.path.basename(f)[:-5]
    m = re.match(r"legacy_(\w+?)_(ALL|\d+)$", base)
    if not m or m.group(1) not in FEED_NAME:
        continue
    feed, g = m.group(1), m.group(2)
    fd = json.load(open(f, encoding="utf-8"))["feed"]
    upd = (fd.get("updated") or {}).get("label", "")
    ents = fd.get("entry") or []
    for i, e in enumerate(ents, 1):
        tid = (e.get("id") or {}).get("attributes", {}).get("im:id", "")
        rows.append({"chart": FEED_NAME[feed], "genre": GENRE_NAME[g], "genre_id": g, "rank": i,
                     "app": (e.get("im:name") or {}).get("label", ""), "seller": (e.get("im:artist") or {}).get("label", ""),
                     "track_id": tid, "feed_updated_pt": upd,
                     "source": "https://itunes.apple.com/us/rss/%s/limit=200%s/json" % (feed, "" if g == "ALL" else "/genre=" + g),
                     "tier": "T1", "confidence": "Cao"})
for feed in ("top-free", "top-paid"):
    p = os.path.join(RAW, "charts", "amt_us_%s_100.json" % feed)
    fd = json.load(open(p, encoding="utf-8"))["feed"]
    for i, e in enumerate(fd.get("results", []), 1):
        rows.append({"chart": "amt_%s_iphone" % feed.replace("-", "_"), "genre": "All apps", "genre_id": "ALL", "rank": i,
                     "app": e.get("name", ""), "seller": e.get("artistName", ""), "track_id": e.get("id", ""),
                     "feed_updated_pt": fd.get("updated", "") + " (UTC)",
                     "source": "https://rss.marketingtools.apple.com/api/v2/us/apps/%s/100/apps.json" % feed,
                     "tier": "T1", "confidence": "Cao"})
for r in rows:
    t = r["track_id"]
    r["tracked_group"] = TRACK[t][0] if t in TRACK else ""
    r["tracked_label"] = SHORT.get(t, "") if t in TRACK else ""
    r["other_coloring_app"] = "Y" if t in OTHER_COLORING else ""
    r["note"] = ""
    if t == "6744361460":
        r["note"] = "tên trùng sản phẩm nội bộ AA; chỉ ghi vị trí công khai, không đối chiếu số nội bộ (ràng buộc 3)"

cols = ["chart", "genre", "rank", "app", "seller", "track_id", "tracked_group", "tracked_label", "other_coloring_app",
        "genre_id", "feed_updated_pt", "source", "tier", "confidence", "note"]


def write(path, data, columns):
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=columns)
        w.writeheader()
        for r in data:
            w.writerow({c: r.get(c, "") for c in columns})


write(os.path.join(S, "charts_us_20261017_full.csv"), rows, cols)
main = [r for r in rows if r["rank"] <= 15 or r["tracked_group"] or r["other_coloring_app"]]
write(os.path.join(S, "charts_us_20261017.csv"), main, cols)
print("charts: full=%d main=%d" % (len(rows), len(main)))

# ---------------------------------------------------------------- rank matrix (apps x charts)
want = []
for dev in ("iphone", "ipad"):
    for kind in ("grossing", "free"):
        for g in ("ALL", "6027", "6016", "6012", "6013", "6018", "6014", "7012"):
            want.append(("legacy_top_%s_%s" % (kind, dev), g))
want += [("amt_top_free_iphone", "ALL"), ("amt_top_paid_iphone", "ALL")]
idx = {}
for r in rows:
    idx[(r["chart"], r["genre_id"], r["track_id"])] = r["rank"]
mat = []
for s in SNAP:
    d = {"group": s["group"], "app": s["app"], "track_id": s["track_id"], "page_badge_iphone_free_in_category": s.get("chart_badge_page", "")}
    for c, g in want:
        d["%s__%s" % (c.replace("legacy_top_", "").replace("amt_top_", "amt_"), g)] = idx.get((c, g, s["track_id"]), "")
    mat.append(d)
mcols = list(mat[0].keys())
write(os.path.join(S, "app_rank_matrix_us_20261017.csv"), mat, mcols)
print("matrix cols=%d rows=%d" % (len(mcols), len(mat)))

# ---------------------------------------------------------------- Google Play snapshot
PLAY_MAP = {
    "1183717726": ("", "not_found", "com.lake.coloring=404; trang lakecoloring.com ghi 'app for iPad and iPhone' và không có link Play; tìm Play 'Lake Coloring...' top 12 không có Lake", "Trung bình"),
    "1062006344": ("", "not_found", "com.pixite.pigment=404; app.pigment.com (Braccet Co.) và com.catlaboratory.pigment (CatLaboratory) là nhà phát hành khác", "Trung bình"),
    "6752579720": ("", "not_found", "colorzoom=404; com.gizmotronsoftware.infinitycoloringbook (Gizmotron LLC) và com.infiniteColorbook (Amine Ben soltana) là nhà phát hành khác", "Trung bình"),
    "1517805311": ("com.mwm.procolor", "ok", "gói cho trong brief + link trên colorpop.ai", "Cao"),
    "1027352017": ("com.sumoing.recolor", "ok", "link trên recolor.com", "Cao"),
    "1009442510": ("com.fungamesforfree.colorfy", "ok", "nhà phát hành Wildlife Studios trùng iOS; tìm Play 'Colorfy' top 1 (com.fungames.colorfy=404)", "Trung bình"),
    "6741319460": ("com.abovegames.coloringcozyhome", "ok", "tên app + nhà phát hành Abovegames trùng iOS", "Cao"),
    "6745823845": ("com.DefaultCompany.ColorGoods", "ok", "link trên colorgoods.com (package mặc định Unity)", "Cao"),
    "6755427681": ("app.getcolora.android", "ok_name_differs", "link trên getcolora.com; nhà phát hành Ume Labs = artistName iOS; tiêu đề Play còn là 'Colora: Coloring Community'", "Cao"),
    "1407852246": ("com.pixel.art.coloring.color.number", "ok", "link trên xflowgames.com (X-FLOW); com.coloring.color.number=404", "Cao"),
    "1557392270": ("com.oakever.zencolor", "ok", "tìm Play 'Zen Color' top 1 + nhà phát hành Oakever Games (id brief happy.paint.color.coloring.number=404)", "Trung bình"),
    "1274972321": ("com.europosit.pixelcoloring", "ok", "package cho trong brief; nhà phát hành Easybrain", "Cao"),
    "1420058690": ("com.oakever.paintbynumber", "ok", "link trên oakevergames.com (id brief com.paint.bynumber=404)", "Cao"),
    "1528595748": ("com.finch.finch", "ok", "package = bundle iOS; nhà phát hành trùng", "Cao"),
    "571800810": ("com.calm.android", "ok", "nhà phát hành Calm.com, Inc.", "Cao"),
    "493145008": ("com.getsomeheadspace.android", "ok", "tên app Headspace: Sleep & Meditation trùng iOS", "Cao"),
}


def parse_play(pkg):
    p = os.path.join(RAW, "play", pkg + ".page.txt")
    if not os.path.exists(p):
        return None
    h = open(p, encoding="utf-8", errors="replace").read()
    if len(h) < 5000:
        return None
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S)
    title = html.unescape(t.group(1)).replace(" - Apps on Google Play", "").strip() if t else ""
    dl = re.search(r'<div class="ClM7O">([^<]+)</div><div class="g1rdde">Downloads</div>', h)
    upd = re.search(r'<div class="lXlx5">Updated on</div><div class="xg1aie">([^<]+)</div>', h)
    ld = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    o = {"title": title, "installs": dl.group(1) if dl else "", "updated": upd.group(1) if upd else "",
         "ads": "Y" if "Contains ads" in h else "N", "iap": "Y" if "In-app purchases" in h else "N"}
    if ld:
        try:
            j = json.loads(ld.group(1))
            ar = j.get("aggregateRating") or {}
            o["rating"] = round(float(ar["ratingValue"]), 2) if ar.get("ratingValue") else ""
            o["rcount"] = ar.get("ratingCount", "")
            o["dev"] = (j.get("author") or {}).get("name", "")
            o["cat"] = j.get("applicationCategory", "")
            o["crate"] = j.get("contentRating", "")
        except Exception:
            pass
    return o


play_rows = []
for s in SNAP:
    tid = s["track_id"]
    if tid in PLAY_MAP:
        pkg, status, evid, conf = PLAY_MAP[tid]
        o = parse_play(pkg) if pkg else None
        play_rows.append({
            "group": s["group"], "app": s["app"], "track_id": tid, "play_package": pkg, "status": status,
            "title_on_play": (o or {}).get("title", ""), "developer_on_play": (o or {}).get("dev", ""),
            "installs_bracket": (o or {}).get("installs", ""), "rating": (o or {}).get("rating", ""),
            "rating_count_global": (o or {}).get("rcount", ""), "updated_on": (o or {}).get("updated", ""),
            "contains_ads": (o or {}).get("ads", ""), "offers_iap": (o or {}).get("iap", ""),
            "play_category": (o or {}).get("cat", ""), "content_rating": (o or {}).get("crate", ""),
            "ios_rating_count_us": s["rating_count_us"], "mapping_evidence": evid,
            "scope_note": "Play: số công khai là TOÀN CẦU (không tách US); iOS: storefront US",
            "source": ("https://play.google.com/store/apps/details?id=%s&hl=en&gl=us ; read %s" % (pkg, READ_DATE)) if pkg else "n/a",
            "tier": "T1", "confidence": conf if pkg else conf,
        })
    else:
        play_rows.append({
            "group": s["group"], "app": s["app"], "track_id": tid, "play_package": "", "status": "not_tried",
            "mapping_evidence": "chưa thử: app ngoài danh sách bắt buộc (phát hiện từ bảng xếp hạng) + giới hạn lượt công cụ",
            "ios_rating_count_us": s["rating_count_us"], "scope_note": "", "source": "n/a", "tier": "T1", "confidence": "n/a",
        })
pcols = ["group", "app", "track_id", "play_package", "status", "title_on_play", "developer_on_play", "installs_bracket",
         "rating", "rating_count_global", "updated_on", "contains_ads", "offers_iap", "play_category", "content_rating",
         "ios_rating_count_us", "mapping_evidence", "scope_note", "source", "tier", "confidence"]
write(os.path.join(S, "play_us_snapshot_20261017.csv"), play_rows, pcols)
print("play rows", len(play_rows), "ok=", sum(1 for r in play_rows if r["status"].startswith("ok")))

# ---------------------------------------------------------------- publisher context
PUB = [
    ("Lake d.o.o. (Kranj, Slovenia)", "Lake", "indie/studio nhỏ, có giải thưởng",
     "Hồ sơ startup.si: công ty ở Kranj, CEO Anja Renko; kết quả tìm kiếm trích thông báo Apple Design Award 2017 (iclarified) nói đội 5 người tại Slovenia (số năm 2017, chưa mở trang gốc, hiện tại NOT FOUND); trang App Store đọc 17/10/2026 có huy hiệu Editors' Choice kèm ghi chú biên tập gọi Lake là 'Apple Design Award winner'",
     "https://www.startup.si/en-us/startup-map/startups-scaleups/lake-coloring ; https://www.iclarified.com/60915/2017-apple-design-award-winners-announced ; https://apps.apple.com/us/app/id1183717726", "T3/T1", "Trung bình"),
    ("Pixite Inc.", "Pigment", "chưa rõ quy mô",
     "Site chính thức mô tả 'Digital Coloring & Journal | Productivity Apps' (pigmentapp.co chuyển về Pixite); quy mô/nhân sự: NOT FOUND", "http://pigmentapp.co (404 trang con, tiêu đề Pixite)", "T1", "Thấp"),
    ("Infinitefy OÜ", "Infinity Coloring Book", "mới/tí hon (suy luận)",
     "App đầu ra mắt 14/01/2026, 1.429 đánh giá US; pháp danh OÜ (công ty TNHH Estonia — suy luận từ hậu tố); quy mô: NOT FOUND", "https://itunes.apple.com/lookup?id=6752579720&country=us", "T4", "Thấp"),
    ("MWM", "Color Pop: AI Coloring Book", "nhà phát hành lớn (Pháp)",
     "Danh bạ French Tech: thành lập 2012, 50+ app, 600M+ lượt tải, trụ sở Boulogne-Billancourt, gọi Color Pop là app AI; colorpop.ai tự nhận 100M+ lượt tải & 1,39M+ đánh giá toàn cầu",
     "https://frenchtech120.numeum.fr/voir/195941-mwm ; https://colorpop.ai/", "T3/T1", "Trung bình"),
    ("Sumoing Ltd", "Recolor", "vừa/nhỏ, có dấu hiệu ngừng cập nhật",
     "recolor.com tự nhận 35 triệu lượt tải (tự khai); bản cập nhật gần nhất iOS 22/12/2025 và Play 19/12/2025 (~10 tháng không cập nhật tính đến 17/10/2026)",
     "https://www.recolor.com ; https://play.google.com/store/apps/details?id=com.sumoing.recolor", "T1", "Trung bình"),
    ("Wildlife Studios", "Colorfy; Color by Number", "hãng game lớn (thành lập 2011 tại Brazil; văn phòng US/BR/AR/IE/IL)",
     "Newsroom 13/08/2025 'The Bobbie Goods Effect': 3 game tô màu (Colorfy 2015, Color by Number 2017, Paint by Number 2018) ~950.000 MAU toàn cầu tháng 6/2025; hãng nói cả ba thường nằm top 10 app iPad tải nhiều nhất ở App Store Mỹ; doanh thu chủ yếu từ quảng cáo; không có kế hoạch game tô màu mới — mở rộng 3 game hiện có (số tự khai của hãng)",
     "https://newsroom.wildlifestudios.com/news/efeito-bobbie-goods-jogos-de-colorir-da-wildlife-alcancam-1-milhao-de-usuarios-mensais/", "T1 (tự khai)", "Trung bình"),
    ("Abovegames LTD", "Cozy Home", "studio nhỏ/vừa, nhiều app 'cozy coloring'",
     "Site: 'video games development and publishing'; kết quả tìm Play có ≥3 package cozy-coloring của hãng (coloringcozyhome, coloringcozyfriends, coloringbynumberscozy); Android 500K+ tải",
     "https://abovegames.com/ ; Play search 17/10/2026", "T1/T2", "Trung bình"),
    ("Dewela Lda / Dewela Games", "Color Goods", "studio nhỏ (suy luận từ hậu tố Lda)",
     "App ra mắt 15/05/2025; Android 1M+ tải; site colorgoods.com; quy mô: NOT FOUND", "https://www.colorgoods.com", "T4", "Thấp"),
    ("AF10 S.r.l. / Ume Labs", "Colora", "startup mới (suy luận)",
     "Seller pháp lý AF10 S.r.l., nhà phát triển hiển thị Ume Labs; newsletter người sáng lập mô tả app giai đoạn beta/TestFlight rồi lên App Store; slug store còn 'colora-coloring-community' nhưng tên hiện tại 'Colora: Adult Coloring Book' (đã đổi tên listing); Android 1K+ tải; thông tin AF10: NOT FOUND",
     "https://getcolora.com/ ; https://didiplums.beehiiv.com/p/what-if-there-was-a-place-made-only-for-color-lovers", "T3/T1", "Trung bình"),
    ("X-FLOW LTD", "Happy Color", "hãng game lớn (thành lập 2018 — tự khai)", "xflowgames.com: 'founded in 2018'; Happy Color có 3,43 triệu đánh giá trên iOS US; Android (toàn cầu) hiển thị 100M+ lượt tải", "https://xflowgames.com/", "T1", "Trung bình"),
    ("OAKEVER GAMES PTE. LTD.", "Zen Color; Paint by Number; Colorever", "nhà phát hành lớn (Singapore; tự khai 30+ game, 1B+ tải)",
     "oakevergames.com tự nhận 30+ game, 230+ quốc gia/vùng, 300M+ MAU, 1B+ lượt tải (tự khai, chưa kiểm)", "https://oakevergames.com/", "T1", "Thấp"),
    ("Easybrain Ltd", "Pixel Art - Color by Number", "hãng game lớn", "easybrain.com tự nhận thành lập 2016, 350 nhân sự, 2,5 tỷ+ lượt tải (tự khai)", "https://easybrain.com", "T1", "Trung bình"),
    ("Finch Care Public Benefit Corporation", "Finch", "startup tư nhân Mỹ (pháp danh PBC)",
     "Hồ sơ bên thứ ba: công ty tư nhân; trụ sở mâu thuẫn giữa nguồn (Santa Clara vs Menlo Park); vốn huy động: NOT FOUND", "https://www.caplight.com/company/finchcare ; https://simplify.jobs/c/Finch-Care", "T3", "Thấp"),
    ("Calm.com, Inc.", "Calm", "hãng wellness lớn (suy luận từ 1,99M đánh giá US)", "Trang calm.com bị chặn bot ('Access to this page has been denied', px-captcha) — không vượt; quy mô lấy từ chỉ số store", "https://apps.apple.com/us/app/id571800810", "T4", "Thấp"),
    ("Headspace Inc.", "Headspace", "hãng wellness lớn", "headspace.com: thành lập 2010; 973.795 đánh giá US", "https://www.headspace.com/", "T1", "Trung bình"),
    ("Advanced Studio LLC", "Coloring Book for Adults - App", "indie (US LLC)", "Site coloringbookforadults.com; quy mô: NOT FOUND", "https://coloringbookforadults.com", "T1", "Thấp"),
    ("GEODE", "Dazzly", "studio Pháp (tự mô tả)", "geode.com: studio Pháp làm app giải trí xoay quanh đá quý", "https://geode.com", "T1", "Trung bình"),
    ("Crimson Pine Games sp. z o.o.", "April; Diamond Painting", "studio độc lập (tự mô tả)", "crimsonpine.com: 'truly independent mobile games & apps studio'", "http://www.crimsonpine.com", "T1", "Trung bình"),
    ("Mosaic S.r.l.", "Coloring Book for Me", "thuộc/liên kết Bending Spoons (suy luận)", "sellerUrl trỏ bendingspoons.com; trang Bending Spoons tự mô tả 'since 2014 we've been acquiring digital products'", "https://bendingspoons.com/ ; https://itunes.apple.com/lookup?id=1093108529&country=us", "T4", "Thấp"),
    ("HK PIXO TECHNOLOGY LIMITED", "Santa Color By Number Games", "nhà phát hành danh mục paint-by-number hàng loạt (suy luận)", "site home.xlearning.group liệt kê nhiều package Play dạng *.paint.color.by.numbers; app ra 25/09/2026, 13 đánh giá", "https://home.xlearning.group/", "T2/T4", "Thấp"),
    ("Ta Ta Game Technology Limited", "Jewel Coloring", "studio mới (thành lập 2022 — tự khai)", "tatagame.ltd: founded 2022, chuyên game puzzle casual; Jewel Coloring ra 18/02/2026, 50.063 đánh giá US, trang store không liệt kê IAP", "http://tatagame.ltd", "T1", "Trung bình"),
    ("Miinu Limited / Hyperfun SRL / 4 Axis Solutions Pvt Ltd", "Color Therapy; Artbook; Colorgram", "studio nhỏ/vừa (tự mô tả)", "Chỉ có trang chủ tự mô tả; quy mô: NOT FOUND", "http://www.colortherapy.app ; http://hyperfun.com ; https://4axis.com/", "T1", "Thấp"),
]
pub_cols = ["publisher", "apps_in_scope", "size_class", "evidence", "source", "tier", "confidence"]
write(os.path.join(S, "publishers_us_context_20261017.csv"),
      [dict(zip(pub_cols, p)) for p in PUB], pub_cols)
print("publishers", len(PUB))
