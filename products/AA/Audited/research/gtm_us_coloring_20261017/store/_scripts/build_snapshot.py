"""Build iOS snapshot CSVs from raw Lookup JSON + App Store web page JSON (untrusted data; parsed only, never executed).
usage: python -I -X utf8 build_snapshot.py <store_dir>
reads:  <store_dir>/_raw/lookup/id_<id>.json , <store_dir>/_raw/web/id_<id>.page.txt
writes: apps_us_snapshot_20261017.csv, velocity_proxy_us_20261017.csv, app_page_signals_us_20261017.csv
"""
import json, re, os, sys, csv, datetime as dt

S = sys.argv[1]
READ_DATE = "2026-10-17"
TODAY = dt.date(2026, 10, 17)

APPS = [
    # group, label, id
    ("G1_freeform_subscription", "Lake", "1183717726"),
    ("G1_freeform_subscription", "Pigment", "1062006344"),
    ("G1_freeform_subscription", "Infinity Coloring Book", "6752579720"),
    ("G1_freeform_subscription", "Color Pop (MWM)", "1517805311"),
    ("G1_freeform_subscription", "Recolor", "1027352017"),
    ("G1_freeform_subscription", "Colorfy", "1009442510"),
    ("G1_freeform_subscription", "Cozy Home", "6741319460"),
    ("G1_freeform_subscription", "Color Goods", "6745823845"),
    ("G1_freeform_subscription", "Colora", "6755427681"),
    ("G2_color_by_number_pixel", "Happy Color", "1407852246"),
    ("G2_color_by_number_pixel", "Zen Color", "1557392270"),
    ("G2_color_by_number_pixel", "Pixel Art - Color by Number (Easybrain)", "1274972321"),
    ("G2_color_by_number_pixel", "Paint by Number Coloring Game (Oakever)", "1420058690"),
    ("G3_wellness", "Finch", "1528595748"),
    ("G3_wellness", "Calm", "571800810"),
    ("G3_wellness", "Headspace", "493145008"),
    ("GX_discovered_in_charts", "Color by Number (Wildlife)", "1317978215"),
    ("GX_discovered_in_charts", "Coloring Book for Adults - App (Advanced Studio)", "1355384062"),
    ("GX_discovered_in_charts", "Dazzly: Color by Number", "1318233975"),
    ("GX_discovered_in_charts", "April - Oil Painting by Number", "1360270159"),
    ("GX_discovered_in_charts", "Diamond Painting: Antistress", "6745960433"),
    ("GX_discovered_in_charts", "Color Therapy Coloring Number", "1031002863"),
    ("GX_discovered_in_charts", "Artbook - Paint by Number", "1424916256"),
    ("GX_discovered_in_charts", "Colorgram: Adult coloring book", "1241675283"),
    ("GX_discovered_in_charts", "Coloring Book for Me", "1093108529"),
    ("GX_discovered_in_charts", "Santa Color By Number Games", "6810562342"),
    ("GX_discovered_in_charts", "Colorever: Gem Art Puzzle (Oakever)", "6761757565"),
    ("GX_discovered_in_charts", "Jewel Coloring", "6759081967"),
]


def load_lookup(i):
    p = os.path.join(S, "_raw", "lookup", "id_%s.json" % i)
    if not os.path.exists(p):
        # bundle-resolved apps were saved by bundle id
        for fn in os.listdir(os.path.join(S, "_raw", "lookup")):
            if fn.startswith("bundle_"):
                j = json.load(open(os.path.join(S, "_raw", "lookup", fn), encoding="utf-8"))
                for r in j.get("results", []):
                    if str(r.get("trackId")) == i:
                        return r, "https://itunes.apple.com/lookup?bundleId=%s&country=us" % r.get("bundleId")
        return None, ""
    j = json.load(open(p, encoding="utf-8"))
    rs = j.get("results", [])
    return (rs[0] if rs else None), "https://itunes.apple.com/lookup?id=%s&country=us" % i


def load_page(i):
    p = os.path.join(S, "_raw", "web", "id_%s.page.txt" % i)
    if not os.path.exists(p):
        return None
    h = open(p, encoding="utf-8").read()
    m = re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))["data"][0]["data"]
    except Exception:
        return None


def ann(sm, title):
    """find annotation by title in information shelf"""
    info = sm.get("information") or {}
    for it in info.get("items", []):
        if it.get("title") == title:
            return it
    return None


def dedupe(seq):
    seen, out = set(), []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


snap, vel, sig = [], [], []
for grp, label, i in APPS:
    r, lsrc = load_lookup(i)
    d = load_page(i)
    if r is None:
        print("NO LOOKUP", i, label)
        continue
    langs = r.get("languageCodesISO2A") or []
    sup = r.get("supportedDevices") or []
    ipad_dev = any("iPad" in x for x in sup)
    ipad_ss = len(r.get("ipadScreenshotUrls") or [])
    ph_ss = len(r.get("screenshotUrls") or [])
    sm = (d or {}).get("shelfMapping", {})
    lock = (d or {}).get("lockup") or {}
    plats = (d or {}).get("appPlatforms") or []
    subtitle = lock.get("subtitle") or ""
    # when a developer sets no subtitle the store shows the (sub)genre instead; label it explicitly
    if subtitle and (subtitle in (r.get("genres") or []) or subtitle in ("Casual", "Puzzle", "Games", "Board")):
        subtitle = "(không đặt subtitle; store hiện thể loại '%s')" % subtitle
    tod = (d or {}).get("titleOfferDisplayProperties") or {}
    has_iap = tod.get("hasInAppPurchases")
    iap_ann = ann(sm, "In-App Purchases")
    iap_items = []
    iap_summary = ""
    if iap_ann:
        iap_summary = iap_ann.get("summary") or ""
        for it in iap_ann.get("items", []):
            if it.get("$kind") == "textPair":
                iap_items.append("%s=%s" % (it.get("leadingText"), it.get("trailingText")))
    iap_items = dedupe(iap_items)
    # ribbon -> editors choice
    rib = (sm.get("informationRibbon") or {}).get("items", [])
    editors = any(x.get("type") == "editorsChoice" for x in rib)
    badge = next((x for x in rib if x.get("type") == "chartPosition"), None)
    chart_badge = ("#%s in %s" % ((badge.get("content") or {}).get("position"), badge.get("caption"))) if badge else ""
    # ratings histogram
    pr = (sm.get("productRatings") or {}).get("items", [])
    hist = pr[0].get("ratingCounts") if pr else None
    page_rcount = pr[0].get("totalNumberOfRatings") if pr else None
    page_ravg = pr[0].get("ratingAverage") if pr else None
    # events
    evs = []
    for ev in (sm.get("appEvents") or {}).get("items", []):
        evs.append("%s [%s] %s -> %s" % (ev.get("title"), ev.get("kind"), (ev.get("startDate") or "")[:10], (ev.get("endDate") or "")[:10]))
    # featured in (Today cards etc.)
    feats = []
    for it in (sm.get("featuredIn") or {}).get("items", []):
        feats.append("%s | %s" % (it.get("heading") or "", it.get("title") or ""))
    sims = [x.get("title") for x in (sm.get("similarItems") or {}).get("items", []) if x.get("title")]
    # release / velocity
    rel = (r.get("releaseDate") or "")[:10]
    cur = (r.get("currentVersionReleaseDate") or "")[:10]
    cnt = r.get("userRatingCount")
    try:
        rd = dt.date.fromisoformat(rel)
        months = (TODAY - rd).days / 30.4375
    except Exception:
        rd, months = None, None
    rpm = (cnt / months) if (cnt is not None and months) else None
    src = "%s ; https://apps.apple.com/us/app/id%s ; read %s" % (lsrc, i, READ_DATE)
    # cross-check lookup vs page counts
    xcheck = ""
    if page_rcount is not None and cnt is not None:
        xcheck = "match" if page_rcount == cnt else "lookup=%s page=%s" % (cnt, page_rcount)
    snap.append({
        "group": grp, "app": r.get("trackName"), "track_id": i, "bundle_id": r.get("bundleId"),
        "seller": r.get("sellerName"), "price": r.get("price"), "primary_genre": r.get("primaryGenreName"),
        "release_date": rel, "current_version_date": cur, "languages_n": len(langs),
        "ipad_supported": "Y" if (ipad_dev or "pad" in plats) else "N", "ipad_screenshots_n": ipad_ss,
        "rating_count_us": cnt, "avg_rating": round(r.get("averageUserRating") or 0, 3),
        "rating_count_current": r.get("userRatingCountForCurrentVersion"), "subtitle": subtitle,
        "source": src, "tier": "T1", "confidence": "Cao",
        # extras
        "iphone_screenshots_n": ph_ss, "avg_rating_current": round(r.get("averageUserRatingForCurrentVersion") or 0, 3),
        "version": r.get("version"), "genres": "|".join(r.get("genres") or []),
        "content_rating": r.get("contentAdvisoryRating"),
        "offers_iap": ("Y" if (has_iap or iap_summary == "Yes") else ("N" if d else "unknown")),
        "iap_items_n": len(iap_items), "editors_choice_badge": "Y" if editors else "N",
        "min_os": r.get("minimumOsVersion"), "size_mb": round(int(r.get("fileSizeBytes") or 0) / 1048576),
        "seller_url": r.get("sellerUrl") or "", "developer_page": r.get("artistViewUrl") or "",
        "lookup_vs_page_rating_count": xcheck, "listing_name_full": r.get("trackName"),
        "chart_badge_page": chart_badge,
        "label": label,
    })
    vel.append({
        "group": grp, "app": r.get("trackName"), "track_id": i, "release_date": rel,
        "age_months": round(months, 1) if months else "", "rating_count_us": cnt,
        "ratings_per_month_lifetime": round(rpm, 1) if rpm else "",
        "age_flag": ("young_<12m: avg dominated by launch ramp" if (months is not None and months < 12) else
                     ("mature_>5y: lifetime avg understates current pace" if (months is not None and months > 60) else "")),
        "label_note": "proxy directional, T4 (ratings lifetime avg; NOT downloads/revenue)",
        "tier": "T4", "confidence": "Thấp", "source": src,
    })
    sig.append({
        "group": grp, "app": r.get("trackName"), "track_id": i, "offers_iap": ("Y" if (has_iap or iap_summary == "Yes") else "N"),
        "iap_price_ladder": " | ".join(iap_items), "editors_choice_badge": "Y" if editors else "N",
        "app_events_n": len(evs), "app_events": " || ".join(evs), "featured_in_n": len(feats), "featured_in": " || ".join(feats),
        "rating_hist_5to1": "/".join(str(int(round(x))) for x in hist) if hist else "",
        "pct_5star": round(100 * hist[0] / sum(hist), 1) if hist and sum(hist) else "",
        "pct_1star": round(100 * hist[4] / sum(hist), 1) if hist and sum(hist) else "",
        "similar_items_apple": " | ".join(sims[:10]),
        "tier": "T1", "confidence": "Cao", "source": "https://apps.apple.com/us/app/id%s ; read %s" % (i, READ_DATE),
    })


def write(path, rows, cols=None):
    cols = cols or list(rows[0].keys())
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


snap_cols = ["group", "app", "track_id", "bundle_id", "seller", "price", "primary_genre", "release_date",
             "current_version_date", "languages_n", "ipad_supported", "ipad_screenshots_n", "rating_count_us",
             "avg_rating", "rating_count_current", "subtitle", "source", "tier", "confidence",
             "iphone_screenshots_n", "avg_rating_current", "version", "genres", "content_rating", "offers_iap",
             "iap_items_n", "editors_choice_badge", "min_os", "size_mb", "seller_url", "developer_page",
             "lookup_vs_page_rating_count", "chart_badge_page"]
write(os.path.join(S, "apps_us_snapshot_20261017.csv"), snap, snap_cols)
write(os.path.join(S, "velocity_proxy_us_20261017.csv"), vel)
write(os.path.join(S, "app_page_signals_us_20261017.csv"), sig)
print("snap rows", len(snap), "vel", len(vel), "sig", len(sig))
# console digest
for s, v, g in zip(snap, vel, sig):
    print("%-26s | %-34s | %-22s | rel=%s | cnt=%-8s | rpm=%-8s | sub=%r | iap=%s n=%s | EC=%s | ev=%s feat=%s | ipad=%s/%s ph=%s | xchk=%s" % (
        s["group"][:2], (s["app"] or "")[:34], (s["seller"] or "")[:22], s["release_date"], s["rating_count_us"],
        v["ratings_per_month_lifetime"], s["subtitle"], s["offers_iap"], s["iap_items_n"], s["editors_choice_badge"],
        g["app_events_n"], g["featured_in_n"], s["ipad_supported"], s["ipad_screenshots_n"], s["iphone_screenshots_n"],
        s["lookup_vs_page_rating_count"]))
