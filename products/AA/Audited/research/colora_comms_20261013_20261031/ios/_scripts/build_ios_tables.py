"""Dựng các bảng bằng chứng iOS (App Store) của Colora từ dữ liệu thô đã tải ngày 03/11/2026.
Đầu vào : media/ios/{lookup,web,reviews,charts,developer,screenshots}/ + các CSV nền 16-17/10 (đọc-chỉ) + Raw Data version history.
Đầu ra  : ios/ios_*_20261103.csv  (UTF-8 có BOM).  Không ghi tên người dùng (đánh giá/ảnh store): chỉ nội dung, ngày, sao, nước.
usage: python -I -X utf8 build_ios_tables.py
"""
import csv
import datetime as dt
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS = HERE.parent
AA = HERE.parents[4]
REPO = HERE.parents[6]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
BASE1017 = AA / "Audited" / "research" / "gtm_us_coloring_20261017" / "store"
APP = "6755427681"

WIN_START = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=dt.timezone.utc)
WIN_END = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=dt.timezone.utc)
READ_DATE = "2026-11-03"
NS = {"a": "http://www.w3.org/2005/Atom", "im": "http://itunes.apple.com/rss"}
GREET = re.compile(r"\b(Hi|Hello|Dear|Hey)\s+(?!there\b|all\b|everyone\b|team\b)[A-Za-z0-9_.\-]{5,40}(?=[,!])")


def write_csv(path, rows, cols=None):
    cols = cols or list(rows[0].keys())
    with Path(path).open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    print("wrote", Path(path).name, len(rows), "rows")


def load_page(path):
    t = Path(path).read_text(encoding="utf-8", errors="replace")
    m = re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', t, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))["data"][0]["data"]
    except Exception:
        return None


def load_lookup(cc):
    p = MEDIA / "lookup" / f"lookup_{cc}.json"
    try:
        rs = json.loads(p.read_text(encoding="utf-8")).get("results") or []
    except Exception:
        return None
    return rs[0] if rs else None


def iap_pairs(dd):
    sm = (dd or {}).get("shelfMapping") or {}
    for it in (sm.get("information") or {}).get("items", []):
        pairs = [(x["leadingText"], x["trailingText"]) for x in it.get("items", []) if x.get("$kind") == "textPair"]
        if pairs:
            return pairs
    return []


def to_utc(label):
    """nhãn RSS dạng 2026-10-14T22:43:14-07:00 -> UTC"""
    try:
        return dt.datetime.fromisoformat(label).astimezone(dt.timezone.utc)
    except Exception:
        return None


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else ""


def mask_greeting(s):
    return GREET.sub(r"\1 [đã lược]", s or "")


STORES = ["us", "gb", "ca", "au", "nz", "ie", "de", "at", "ch", "fr", "be", "es", "mx", "it", "nl", "se", "fi", "no",
          "dk", "br", "pt", "jp", "kr", "sg", "ph", "in", "za"]

# ------------------------------------------------------------------ 1. listing theo cửa hàng
def build_listing():
    rows = []
    for cc in STORES:
        lk = load_lookup(cc)
        dd = load_page(MEDIA / "web" / f"id{APP}_{cc}.page.txt")
        r = {"storefront": cc, "read_date": READ_DATE}
        if not lk and not dd:
            r.update({"available": "không (lookup resultCount=0; trang web không có dữ liệu)"})
            rows.append(r)
            continue
        r["available"] = "có"
        sm = (dd or {}).get("shelfMapping") or {}
        lock = (dd or {}).get("lockup") or {}
        desc = ""
        try:
            desc = sm["description"]["items"][0]["paragraph"]["text"]
        except Exception:
            pass
        pr = ((sm.get("productRatings") or {}).get("items") or [{}])[0]
        hist = pr.get("ratingCounts") or []
        iap = iap_pairs(dd)
        rib = (sm.get("informationRibbon") or {}).get("items", [])
        age_page = ""
        for x in rib:
            if x.get("type") == "contentRating":
                age_page = (x.get("content") or {}).get("contentRating", "")
        r.update({
            "name_lookup": (lk or {}).get("trackName", ""),
            "name_page": (dd or {}).get("title", ""),
            "subtitle_page": lock.get("subtitle", ""),
            "promo_line_page": desc.split("\n")[0][:300],
            "description_len": len(desc),
            "version_lookup": (lk or {}).get("version", ""),
            "current_version_date_lookup": (lk or {}).get("currentVersionReleaseDate", ""),
            "price_lookup": (lk or {}).get("formattedPrice", ""),
            "ratings_count_lookup": (lk or {}).get("userRatingCount", ""),
            "rating_avg_lookup": (lk or {}).get("averageUserRating", ""),
            "ratings_count_page": pr.get("totalNumberOfRatings", ""),
            "rating_avg_page": pr.get("ratingAverage", ""),
            "hist_5": hist[0] if len(hist) == 5 else "", "hist_4": hist[1] if len(hist) == 5 else "",
            "hist_3": hist[2] if len(hist) == 5 else "", "hist_2": hist[3] if len(hist) == 5 else "",
            "hist_1": hist[4] if len(hist) == 5 else "",
            "age_rating_lookup": (lk or {}).get("contentAdvisoryRating", ""),
            "age_rating_page": age_page,
            "genres_lookup": "|".join((lk or {}).get("genres") or []),
            "languages_n_lookup": len((lk or {}).get("languageCodesISO2A") or []),
            "screenshots_iphone_n": len((lk or {}).get("screenshotUrls") or []),
            "screenshots_ipad_n": len((lk or {}).get("ipadScreenshotUrls") or []),
            "iap_visible_n": len(iap),
            "iap_visible": " ; ".join(f"{a}={b}" for a, b in iap),
            "app_events_shelf": "có" if "appEvents" in sm else "không (không có shelf appEvents)",
            "editors_choice_or_featured": ("có" if (lock.get("isEditorsChoice") or "featuredIn" in sm
                                                   or "editorsChoiceProductReviews" in sm) else "không"),
            "reviews_embedded_n": len((sm.get("allProductReviews") or {}).get("items") or []),
            "source": f"https://itunes.apple.com/lookup?id={APP}&country={cc} ; https://apps.apple.com/{cc}/app/id{APP}",
            "tier": "T2",
        })
        rows.append(r)
    write_csv(IOS / "ios_listing_by_storefront_20261103.csv", rows)
    return rows


# ------------------------------------------------------------------ 2. IAP so sánh
def build_iap(listing_rows):
    # nền 17/10 (bảng store nội bộ, đọc 17/10)
    base = {}
    with (BASE1017 / "app_page_signals_us_20261017.csv").open(encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            if r["track_id"] == APP:
                for part in r["iap_price_ladder"].split(" | "):
                    n, _, p = part.rpartition("=")
                    base[n] = p
    us = iap_pairs(load_page(MEDIA / "web" / f"id{APP}_us.page.txt"))
    now = {n: p for n, p in us}
    seen = {}
    for cc in STORES:
        dd = load_page(MEDIA / "web" / f"id{APP}_{cc}.page.txt")
        for n, p in iap_pairs(dd):
            seen.setdefault(n, []).append(f"{cc}:{p}")
    names = list(dict.fromkeys(list(base) + list(now) + sorted(seen)))
    claim_1510 = {"Premium Weekly": "$2.99 (báo cáo nội bộ 17/10 ghi 'kéo 15/10'; mâu thuẫn với bảng store 17/10)"}
    rows = []
    for n in names:
        b = base.get(n, "")
        c = now.get(n, "")
        if b and c:
            st = "giữ nguyên giá" if b == c else "ĐỔI GIÁ"
        elif b and not c:
            st = "không còn hiện trong danh sách US 03/11 (danh sách cắt 10 mục; vẫn thấy ở: %s)" % (
                ", ".join(x.split(":")[0] for x in seen.get(n, [])) or "không cửa hàng nào")
        elif c and not b:
            st = "mới hiện trong danh sách US (không có ở bảng 17/10; không xác định được ngày thêm)"
        else:
            st = "chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc)"
        rows.append({
            "iap_name": n, "us_price_2026_10_17": b, "us_price_2026_11_03": c, "status_us": st,
            "seen_storefronts_2026_11_03": " ".join(seen.get(n, [])),
            "internal_claim_15_10": claim_1510.get(n, ""),
            "note": "danh sách trang web chỉ cho 10 SKU, thứ tự và tập con khác nhau theo cửa hàng",
            "tier": "T2",
        })
    write_csv(IOS / "ios_iap_compare_20261017_vs_20261103.csv", rows)
    return base, now, seen


# ------------------------------------------------------------------ 3. đánh giá có chữ
def build_reviews():
    recs = {}   # key (cc, id) -> dict

    def upd(cc, rid, **kw):
        d = recs.setdefault((cc, rid), {"storefront": cc, "review_id": rid, "sources": set()})
        for k, v in kw.items():
            if k == "source":
                d["sources"].add(v)
            elif v not in (None, ""):
                d.setdefault(k, v)

    # (a) trang web từng cửa hàng + see-all US
    pages = [(cc, MEDIA / "web" / f"id{APP}_{cc}.page.txt", "page") for cc in STORES]
    pages.append(("us", MEDIA / "web" / f"id{APP}_us_seeall_reviews.page.txt", "page_seeall"))
    for cc, p, src in pages:
        dd = load_page(p) if p.exists() else None
        if not dd:
            continue
        for it in ((dd.get("shelfMapping") or {}).get("allProductReviews") or {}).get("items") or []:
            r = it["review"]
            resp = r.get("response") or {}
            upd(cc, str(r["id"]), source=src, date_utc=r.get("date", "").replace(".000Z", "Z"), rating=r.get("rating"),
                title=r.get("title"), content=r.get("contents"),
                dev_response_date_utc=(resp.get("date") or "").replace(".000Z", "Z"),
                dev_response_text=mask_greeting(resp.get("contents") or ""))
    # (b) RSS US XML (18 mục) + JSON phục hồi
    xml_us = MEDIA / "reviews" / "rss_us_xml_mostrecent.txt"
    if xml_us.exists():
        root = ET.fromstring(xml_us.read_text(encoding="utf-8"))
        for e in root.findall("a:entry", NS):
            if e.find("im:rating", NS) is None:
                continue
            g = lambda p: (e.find(p, NS).text if e.find(p, NS) is not None else "") or ""  # noqa: E731
            upd("us", g("a:id"), source="rss_xml", rss_label=g("a:updated"), rating=g("im:rating"),
                title=g("a:title"), content=g("a:content"), app_version=g("im:version"))
    for p in sorted((MEDIA / "reviews" / "robust").glob("*.json")):
        j = json.loads(p.read_text(encoding="utf-8"))
        for e in j["entries"]:
            upd(j["storefront"], e["review_id"], source="rss_" + j["variant"], rss_label=e["updated_label"],
                rating=e["rating"], title=e["title"], content=e["content"], app_version=e["version"])
    rows = []
    for (cc, rid), d in recs.items():
        du = d.get("date_utc") or iso(to_utc(d.get("rss_label", "")))
        dtv = dt.datetime.strptime(du, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc) if du else None
        rss_utc = to_utc(d.get("rss_label", "")) if d.get("rss_label") else None
        match = ""
        if rss_utc and d.get("date_utc"):
            match = "khớp" if abs((rss_utc - dtv).total_seconds()) < 2 else (
                "lệch %+.0f phút (nhãn RSS dùng offset -07:00 sau khi Mỹ đổi giờ 01/11)" % ((rss_utc - dtv).total_seconds() / 60))
        rows.append({
            "storefront": cc, "review_id": rid, "date_utc": du,
            "in_window": "true" if (dtv and WIN_START <= dtv <= WIN_END) else "false",
            "rating": d.get("rating", ""), "title": d.get("title", ""), "content": (d.get("content") or "").replace("\n", " "),
            "app_version": d.get("app_version", ""), "sources": "+".join(sorted(d["sources"])),
            "date_rss_vs_page": match,
            "dev_response_date_utc": d.get("dev_response_date_utc", ""),
            "dev_response_text": (d.get("dev_response_text") or "").replace("\n", " "),
            "tier": "T2",
        })
    rows.sort(key=lambda r: (r["date_utc"], r["storefront"]), reverse=True)
    write_csv(IOS / "ios_reviews_text_20261103.csv", rows)
    return rows


# ------------------------------------------------------------------ 4. độ phủ nguồn đánh giá
def build_review_coverage(listing_rows, review_rows):
    att = {}
    for fn, key in ((IOS / "fetch_log.csv", "stage1"), (IOS / "reviews_attempts_20261103.csv", "retry")):
        if not fn.exists():
            continue
        with fn.open(encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                if key == "stage1":
                    m = re.search(r"https://itunes\.apple\.com/(\w\w)/rss/customerreviews/.*id=" + APP, r["url"])
                    if not m:
                        continue
                    cc = m.group(1)
                    # feed rỗng ~850-1000 byte; có dữ liệu >> 3000 byte (nhật ký giai đoạn 1 không ghi số mục)
                    try:
                        n = 1 if int(r["bytes"]) > 3000 else 0
                    except ValueError:
                        n = 0
                else:
                    cc = r["storefront"]
                    n = int(r["entries"])
                a = att.setdefault(cc, {"attempts": 0, "populated": 0})
                a["attempts"] += 1
                if n and n > 0:
                    a["populated"] += 1
    rows = []
    by_cc = {}
    for r in review_rows:
        by_cc.setdefault(r["storefront"], []).append(r)
    for l in listing_rows:
        cc = l["storefront"]
        rv = by_cc.get(cc, [])
        ds = sorted(x["date_utc"] for x in rv if x["date_utc"])
        a = att.get(cc, {"attempts": 0, "populated": 0})
        rows.append({
            "storefront": cc, "available": l.get("available", ""),
            "ratings_count_lookup": l.get("ratings_count_lookup", ""), "ratings_count_page": l.get("ratings_count_page", ""),
            "text_reviews_found_n": len(rv), "newest_review_utc": ds[-1] if ds else "", "oldest_review_utc": ds[0] if ds else "",
            "in_window_n": sum(1 for x in rv if x["in_window"] == "true"),
            "reviews_embedded_on_page_n": l.get("reviews_embedded_n", ""),
            "rss_attempts_logged": a["attempts"], "rss_attempts_with_data": a["populated"],
            "note": "RSS trả feed rỗng thất thường; trang web chỉ nhúng tối đa 8-10 đánh giá",
            "tier": "T2",
        })
    write_csv(IOS / "ios_reviews_coverage_20261103.csv", rows)


# ------------------------------------------------------------------ 5. bảng xếp hạng
CHART_MAP = {
    "topfreeapplications": "legacy_top_free_iphone", "topfreeipadapplications": "legacy_top_free_ipad",
    "topgrossingapplications": "legacy_top_grossing_iphone", "topgrossingipadapplications": "legacy_top_grossing_ipad",
    "toppaidapplications": "legacy_top_paid_iphone", "toppaidipadapplications": "legacy_top_paid_ipad",
}
GENRE_NAME = {"6012": "Lifestyle", "6005": "Social Networking", "6027": "Graphics & Design", "ALL": "All apps"}


def build_charts():
    base_rank, base_rows = {}, {}
    p = BASE1017 / "charts_us_20261017_full.csv"
    with p.open(encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            k = (r["chart"], r["genre"])
            base_rows[k] = base_rows.get(k, 0) + 1
            if r["track_id"] == APP:
                base_rank[k] = (r["rank"], r["feed_updated_pt"])
    rows = []
    for f in sorted((MEDIA / "charts").glob("legacy_*.json")):
        m = re.match(r"legacy_(\w+?)_(\w+)\.json", f.name)
        feed, g = m.group(1), m.group(2)
        j = json.loads(f.read_text(encoding="utf-8"))["feed"]
        ent = j.get("entry") or []
        if isinstance(ent, dict):
            ent = [ent]
        rank = None
        for i, e in enumerate(ent, 1):
            if e["id"]["attributes"]["im:id"] == APP:
                rank = i
        k = (CHART_MAP[feed], GENRE_NAME[g])
        if k in base_rank:
            b = "#" + base_rank[k][0]
        elif k in base_rows:
            b = "không có trong top-%d (bảng 16/10)" % base_rows[k]
        else:
            b = "không kéo ở 16/10"
        rows.append({
            "chart": CHART_MAP[feed], "genre": GENRE_NAME[g], "genre_id": g if g != "ALL" else "",
            "rows_in_feed": len(ent), "feed_updated_label": (j.get("updated") or {}).get("label", ""),
            "colora_rank_2026_11_03": ("#%d" % rank) if rank else "không có trong top-%d" % len(ent),
            "colora_rank_2026_10_16": b,
            "label": "ẢNH CHỤP SAU CỬA SỔ (03/11), không phải trong cửa sổ 13-31/10",
            "source": f"https://itunes.apple.com/us/rss/{feed}/limit=200/" + (f"genre={g}/" if g != "ALL" else "") + "json",
            "tier": "T2",
        })
    for f in sorted((MEDIA / "charts").glob("amt_*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))["feed"]
        res = j.get("results") or []
        rk = [i for i, r in enumerate(res, 1) if r.get("id") == APP]
        rows.append({
            "chart": "apple_marketing_tools_" + f.stem.split("_")[2], "genre": "All apps", "genre_id": "",
            "rows_in_feed": len(res), "feed_updated_label": j.get("updated", ""),
            "colora_rank_2026_11_03": ("#%d" % rk[0]) if rk else "không có trong top-%d" % len(res),
            "colora_rank_2026_10_16": "không có trong top-100 (bảng 16/10)",
            "label": "ẢNH CHỤP SAU CỬA SỔ (03/11)", "source": "https://rss.applemarketingtools.com/api/v2/us/apps/%s/100/apps.json" % f.stem.split("_")[2],
            "tier": "T2",
        })
    # huy hiệu hạng trên chính trang store (ribbon chartPosition) ở mọi cửa hàng — chỉ xuất hiện khi app trong top ~200 của thể loại
    for cc in STORES:
        dd = load_page(MEDIA / "web" / f"id{APP}_{cc}.page.txt")
        for it in (((dd or {}).get("shelfMapping") or {}).get("informationRibbon") or {}).get("items", []):
            if it.get("type") == "chartPosition":
                rows.append({
                    "chart": f"page_badge_{cc}_iphone_top_free", "genre": it.get("caption", ""), "genre_id": "",
                    "rows_in_feed": "", "feed_updated_label": "trang đọc 2026-11-03",
                    "colora_rank_2026_11_03": "#" + str((it.get("content") or {}).get("position")),
                    "colora_rank_2026_10_16": "không có dữ liệu (chỉ kéo US ở 16/10)",
                    "label": "ẢNH CHỤP SAU CỬA SỔ (03/11): huy hiệu hạng trên trang store " + cc.upper(),
                    "source": f"https://apps.apple.com/{cc}/app/id{APP} (ribbon chartPosition)", "tier": "T2",
                })
    write_csv(IOS / "ios_charts_20261103.csv", rows)


# ------------------------------------------------------------------ 6. nhà phát triển
def build_developer():
    rows = []
    for cc in ("us", "gb", "de", "jp"):
        j = json.loads((MEDIA / "developer" / f"lookup_dev_{cc}.json").read_text(encoding="utf-8"))
        for r in j.get("results", []):
            if r.get("wrapperType") != "software":
                continue
            rows.append({
                "storefront": cc, "app": r.get("trackName"), "track_id": r.get("trackId"), "bundle_id": r.get("bundleId"),
                "seller": r.get("sellerName"), "developer_display": r.get("artistName"), "genre": r.get("primaryGenreName"),
                "release_date": (r.get("releaseDate") or "")[:10], "version": r.get("version"),
                "current_version_date": r.get("currentVersionReleaseDate"), "ratings_count": r.get("userRatingCount"),
                "seller_url": r.get("sellerUrl"), "price": r.get("formattedPrice"),
                "source": f"https://itunes.apple.com/lookup?id=1853816863&entity=software&country={cc}", "tier": "T2",
            })
    write_csv(IOS / "ios_developer_apps_20261103.csv", rows)


# ------------------------------------------------------------------ 7. ảnh chụp màn hình (mô tả do tôi xem trực tiếp)
CURATED = {
    ("iphone", 1): ("COZY DIGITAL COLORING", "Your creative break, anywhere.",
                    "Cozy pages that feel like real markers, right on your iPhone. No supplies, no mess.",
                    "Màn hình tô: trang phòng cozy (thỏ trắng đọc sách, mèo, cửa sổ tròn có chim vàng) đã tô một phần; thanh công cụ + hàng màu"),
    ("iphone", 2): ("JUST UNWIND", "Color like a real artist. It's easy.",
                    "Every tool, from alcohol markers to tap to fill, is made to give you a work of art, not a headache.",
                    "Màn hình tô: cảnh dã ngoại gấu-gấu mèo rừng dưới cây táo, đã tô kín; nền tím tối"),
    ("iphone", 3): ("TODAY'S PAGE", "A fresh cozy page every day.",
                    "Open the app and today's page is waiting, with yesterday's still there.",
                    "Trang chủ Color: 'The Candle Workshop' by Didi Plums + nút Color now; Premium pages (See all 31); Free pages (See all 20); mục Books"),
    ("iphone", 4): ("SHARE THE COLOR", "Share your favorite creations.",
                    "Post finished spreads in a feed built for color lovers, not everyone else.",
                    "Feed (Following/For You): bài của didiplums (dấu xác minh), ảnh trang đã tô, chú thích 'My favorite pages from last month'"),
    ("iphone", 5): ("MEET YOUR PEOPLE", "Find color people to follow.",
                    "Profiles turn every post into a path to new artists, styles, and books worth chasing.",
                    "Hồ sơ Didi Plums (xác minh): 187 followers / 14 following / 9 posts; bio 'Stress-relieving coloring books · Cozy Worlds OUT NOW! · 20+ Free Coloring Pages · linktr.ee/didiplums'"),
    ("iphone", 6): ("COLOR TOGETHER", "Have more fun with your buddies.",
                    "Invite friends, track progress together, and stay motivated until the reveal.",
                    "Buddy Coloring (Open/Revealing/Mine): lời mời 'Didi Plums invited… Tokyo Nights · expires in 48h' + Accept; phiên Tokyo Nights 1/6, Bears' sweet world 1/20, Star stencil pages 2/6, Cozy Worlds 3/6"),
    ("iphone", 7): ("STAY CONSISTENT", "Jump into monthly prompts.",
                    "Challenges give every month a theme, a deadline, and a clean reason to finish one more page.",
                    "Tab Challenges: thử thách 'Rainbow' ACTIVE 8 DAYS LEFT, 362 entries, nút Submit my entry; lưới Latest entries"),
    ("iphone", 8): ("OHUHU MATCHING", "Build a palette in seconds.",
                    "Generate ready-to-use marker combos before you put color on paper.",
                    "Ohuhu Palette Generator (Generate/Manual/Image/Popular/Saved): 5 colors, All Colors, Set 320, nút Generate; màu mang mã Ohuhu (BG3, B030, V020, E010)"),
    ("iphone", 9): ("FULL CONTROL", "Pick every shade by hand.",
                    "Browse by family, code, or set when you want total control over the final look.",
                    "Manual Palette: ô tìm theo mã/tên, nhóm họ màu (CGII, E, FY, G, GG, GY, MG), lưới màu G1…G110 có tên"),
    ("iphone", 10): ("FROM THE COMMUNITY", "Save palettes worth keeping.",
                     "See the color combos other artists love, then keep the ones you want for later.",
                     "Popular Palettes: các bảng màu do người dùng chia sẻ kèm 'Save N' và tuổi (3mo, 2w); tên người dùng trong ảnh không ghi lại"),
    ("ipad", 1): ("COZY DIGITAL COLORING", "Your creative break, anywhere.",
                  "Cozy pages that feel like real markers, right on your iPad. No supplies, no mess.",
                  "Canvas iPad 'Quiet Reading Nook' (thỏ đọc sách + mèo) với thanh công cụ dọc bên trái"),
    ("ipad", 2): ("JUST UNWIND", "Color like a real artist. It's easy.",
                  "Every tool, from alcohol markers to tap to fill, is made to give you a work of art, not a headache.",
                  "Canvas iPad: cảnh dã ngoại dưới cây táo đã tô kín"),
    ("ipad", 3): ("TODAY'S PAGE", "A fresh cozy page every day.",
                  "Open the app and today's page is waiting, with yesterday's still there.",
                  "Trang chủ Color với thanh điều hướng bên trái: 'The Candle Workshop' by Didi Plums; Premium pages (Pool Party, Bench by the Pond, Bubble Bath Evening, Quiet Reading Nook, Hammock Holiday); Free pages (Fruit Picking, Sunday Drive, Grocery Run, Flying the Kite, Springtime Bike Ride)"),
    ("ipad", 4): ("SHARE THE COLOR", "Share your favorite creations.",
                  "Post finished spreads in a feed built for color lovers, not everyone else.",
                  "Feed: bài của một người dùng (tranh màu nước nấm + chó), chú thích 'Wishing for fall during this heatwave', thẻ sách 'Fuzzy Tales by Vivi Tinta', '1d ago'; tên người dùng không ghi lại"),
    ("ipad", 5): ("MEET YOUR PEOPLE", "Find color people to follow.",
                  "Profiles turn every post into a path to new artists, styles, and books worth chasing.",
                  "Hồ sơ Didi Plums: 782 followers / 27 following / 1.1k likes; bio 'Stress-relieving coloring books · Fluffy Times Vol. 3 OUT NOW! · 20+ Free Coloring Pages · linktr.ee/didiplums'; lưới có 'NEW RELEASE FLUFFY TIMES', 'HOW TO COLOR ON COLORA', 'LOVE CUTIES'"),
    ("ipad", 6): ("COLOR TOGETHER", "Have more fun with your buddies.",
                  "Invite friends, track progress together, and stay motivated until the reveal.",
                  "Buddy Coloring: danh sách phiên đang chạy (Lets get started with Cozy Capybara 4/20, Huldrafolk whimsical workers 3/20, Neon effect 10/10, cooking with spells 5/20, Blueprint Effect 11/20, 2 colours lighting effect 20/20, Summer time !! 4/12)"),
    ("ipad", 7): ("STAY CONSISTENT", "Jump into monthly prompts.",
                  "Challenges give every month a theme, a deadline, and a clean reason to finish one more page.",
                  "Tab Challenges: thử thách Rainbow (362 entries), Latest entries, Past challenges (Polaroid effect…)"),
    ("ipad", 8): ("OHUHU MATCHING", "Build a palette in seconds.",
                  "Generate ready-to-use marker combos before you put color on paper.",
                  "Ohuhu Palette Generator iPad: 5 colors, All colors, Set 320, Generate; danh sách màu mã Ohuhu"),
    ("ipad", 9): ("FULL CONTROL", "Pick every shade by hand.",
                  "Browse by family, code, or set when you want total control over the final look.",
                  "Manual Palette iPad: họ màu B (xanh dương) với mã và tên"),
    ("ipad", 10): ("FROM THE COMMUNITY", "Save palettes worth keeping.",
                   "See the color combos other artists love, then keep the ones you want for later.",
                   "Popular Palettes iPad: tab Popular/Recent, bảng màu cộng đồng kèm 'Save 497/351/298'; tên người dùng không ghi lại"),
}


def build_screenshots():
    p = IOS / "ios_screenshots_20261103.csv"
    rows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
    out = []
    for r in rows:
        key = (r["device"], int(r["index"]))
        eyebrow, head, sub, ui = CURATED[key]
        out.append({
            "device": r["device"], "index": r["index"], "original_name": r["original_name"], "asset_uuid": r["asset_uuid"],
            "width": r["width"], "height": r["height"], "bytes": r["bytes"], "sha256": r["sha256"],
            "eyebrow_text": eyebrow, "headline_text": head, "subline_text": sub, "ui_shown": ui,
            "seasonal_theme_halloween_or_fall": "không (tiêu đề/phụ đề/nền không có Halloween hay mùa thu)",
            "viewed_by_agent": "có (đã mở xem bảng ghép + ảnh gốc, 03/11)", "tier": "T1",
            "local_file": r["local_file"], "url": r["url"],
        })
    write_csv(p, out)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    build_screenshots()
    lst = build_listing()
    build_iap(lst)
    rv = build_reviews()
    build_review_coverage(lst, rv)
    build_charts()
    build_developer()
