"""Fetch iTunes lookup (US) + apps.apple.com US page for each app; parse the embedded page data.
Usage: python -I fetch_apps.py [--refetch]
Writes into ../raw/{lookup,appstore_pages,parsed}. Public sources only (no Sensor Tower / AppTweak).
Downloaded pages are stored as .page.txt (data, never executed).
"""
import json, re, sys, time, subprocess, os, datetime

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW = os.path.join(BASE, "raw")
for d in ("lookup", "appstore_pages", "parsed"):
    os.makedirs(os.path.join(RAW, d), exist_ok=True)

APPS = [
    ("Lake", "1183717726"),
    ("Pigment", "1062006344"),
    ("Infinity Coloring Book", "6752579720"),
    ("Color Pop", "1517805311"),
    ("Recolor", "1027352017"),
    ("Colorfy", "1009442510"),
    ("Cozy Home", "6741319460"),
    ("Color Goods", "6745823845"),
    ("Colora", "6755427681"),
    ("Happy Color", "1407852246"),
    ("Zen Color", "1557392270"),
    ("Pixel Art Easybrain", "1274972321"),
    ("Paint by Number Oakever", "1420058690"),
    ("Finch", "1528595748"),
    ("Calm", "571800810"),
    ("Headspace", "493145008"),
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"


def curl(url, out):
    r = subprocess.run(["curl", "-s", "-m", "60", "-L", "-A", UA, "-o", out, "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    return r.stdout.strip()


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in ("actionMetrics", "impressionMetrics")}
    if isinstance(o, list):
        return [strip(x) for x in o]
    return o


def parse_date(s):
    # "Tue Sep 22 2026 07:54:47 GMT+0000 (Coordinated Universal Time)"
    m = re.match(r"\w{3} (\w{3}) (\d{2}) (\d{4})", s or "")
    if not m:
        return s
    return datetime.datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%b %d %Y").strftime("%Y-%m-%d")


def parse_old(h):
    """Older App Store web format (before ~Nov 2025): data in fastboot shoebox 'shoebox-media-api-cache-apps'."""
    m = re.search(r'<script type="fastboot/shoebox" id="shoebox-media-api-cache-apps">(.*?)</script>', h, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(1))
    except Exception:
        return None
    evs, seen, title, canonical = [], set(), None, None

    def walk(o):
        nonlocal title
        if isinstance(o, dict):
            if o.get("type") == "app-events":
                a = o.get("attributes") or {}
                eid = o.get("id")
                if eid not in seen:
                    seen.add(eid)
                    desc = a.get("description")
                    if isinstance(desc, dict):
                        desc = desc.get("standard")
                    evs.append({"appEventId": eid, "title": a.get("name"), "subtitle": a.get("subtitle"), "detail": desc,
                                "startDate": a.get("startDate"), "endDate": a.get("endDate"), "appEventBadgeKind": a.get("badgeKind"),
                                "kind": a.get("kind"), "promotionStartDate": a.get("promotionStartDate")})
            if o.get("type") == "apps" and title is None:
                title = (o.get("attributes") or {}).get("name")
            for x in o.values():
                walk(x)
        elif isinstance(o, list):
            for x in o:
                walk(x)

    for k, v in d.items():
        try:
            inner = json.loads(v) if isinstance(v, str) else v
        except Exception:
            continue
        walk(inner)
    return {"format": "old", "title": title, "canonical": None, "app_events": evs, "version_history": [], "iap_list": []}


def parse_page(path):
    h = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', h, re.S)
    if not m:
        old_fmt = parse_old(h)
        if old_fmt is not None:
            return old_fmt
        return {"error": "no serialized-server-data"}
    d = json.loads(m.group(1))
    if isinstance(d, dict):
        root = d["data"][0]["data"]
    else:  # older page format: top-level list
        root = d[0]["data"]
    sh = root["shelfMapping"]
    out = {"title": root.get("title"), "canonical": root.get("canonicalURL")}
    lk = root.get("lockup") or {}
    out["subtitle"] = lk.get("subtitle") or lk.get("developerTagline")
    out["rating"] = lk.get("rating")
    # information annotations
    info = {}
    iaps = []
    for it in (sh.get("information") or {}).get("items", []):
        t = it.get("title")
        info[t] = it.get("summary")
        if t == "In-App Purchases":
            for x in it.get("items", []):
                if x.get("$kind") == "textPair":
                    iaps.append([x.get("leadingText"), x.get("trailingText")])
                for tp in (x.get("textPairs") or []):
                    iaps.append([tp[0], tp[1]])
    out["information"] = info
    out["iap_list"] = iaps
    subs = []
    for it in ((sh.get("subscriptions") or {}).get("items") or []):
        odp = it.get("offerDisplayProperties") or {}
        subs.append({"title": it.get("title"), "productDescription": it.get("productDescription"),
                     "price": odp.get("priceFormatted"), "hasDiscount": odp.get("hasDiscount"),
                     "productIdentifier": (it.get("buttonAction") or {}).get("productIdentifier")})
    out["subscriptions_shelf"] = subs
    # ratings
    rb = (sh.get("informationRibbon") or {}).get("items", [])
    for b in rb:
        if b.get("type") == "rating":
            out["ratingCount"] = (b.get("content") or {}).get("ratingCount")
    # description
    ds = (sh.get("description") or {}).get("items", [])
    out["description"] = ds[0]["paragraph"]["text"] if ds and ds[0].get("paragraph") else None
    # app events
    ev = []
    for it in (sh.get("appEvents") or {}).get("items", []) or []:
        ev.append({k: it.get(k) for k in ("appEventId", "title", "subtitle", "detail", "startDate", "endDate",
                                          "appEventBadgeKind", "kind")})
    out["app_events"] = ev
    # most recent version + full version history
    mrv = sh.get("mostRecentVersion") or {}
    items = mrv.get("items") or []
    if items:
        out["latest_version"] = {"version": items[0].get("primarySubtitle"),
                                 "date": parse_date(items[0].get("secondarySubtitle")),
                                 "text": items[0].get("text")}
    vh = []
    sa = mrv.get("seeAllAction") or {}
    pd = sa.get("pageData") or {}
    for shelf in pd.get("shelves", []) or []:
        for it in shelf.get("items", []) or []:
            if it.get("primarySubtitle") is not None:
                vh.append({"version": it.get("primarySubtitle"), "date": parse_date(it.get("secondarySubtitle")),
                           "text": it.get("text")})
    out["version_history"] = vh
    return out


def main(refetch=False):
    summary = {}
    for name, aid in APPS:
        lp = os.path.join(RAW, "lookup", f"{aid}.json")
        pp = os.path.join(RAW, "appstore_pages", f"{aid}.page.txt")
        if refetch or not os.path.exists(lp) or os.path.getsize(lp) < 200:
            code = curl(f"https://itunes.apple.com/lookup?id={aid}&country=us", lp)
            print(name, "lookup", code, os.path.getsize(lp) if os.path.exists(lp) else None)
            time.sleep(1.2)
        if refetch or not os.path.exists(pp) or os.path.getsize(pp) < 5000:
            code = curl(f"https://apps.apple.com/us/app/id{aid}", pp)
            print(name, "page", code, os.path.getsize(pp) if os.path.exists(pp) else None)
            time.sleep(1.5)
        try:
            lk = json.load(open(lp, encoding="utf-8"))["results"][0]
        except Exception as e:  # noqa
            lk = {"error": str(e)}
        try:
            pg = parse_page(pp)
        except Exception as e:  # noqa
            pg = {"error": repr(e)}
        rec = {"name": name, "id": aid,
               "lookup": {k: lk.get(k) for k in ("trackName", "sellerName", "bundleId", "version", "currentVersionReleaseDate",
                                                 "releaseDate", "price", "formattedPrice", "averageUserRating",
                                                 "userRatingCount", "primaryGenreName", "trackViewUrl",
                                                 "releaseNotes", "fileSizeBytes")},
               "page": pg,
               "read_date": datetime.date.today().isoformat()}
        with open(os.path.join(RAW, "parsed", f"{aid}.json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        summary[aid] = rec
    with open(os.path.join(RAW, "parsed", "_all.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    print("done", len(summary))


if __name__ == "__main__":
    main("--refetch" in sys.argv)
