"""Parse the 16 saved App Store US product pages into one structured JSON (store_listings.json) + a flat CSV.
Reads raw/store_pages/*  (public Apple product pages, fetched 2026-10-17). Writes raw/store_listings.json and raw/store_listings_flat.csv
"""
import re, json, sys, pathlib, csv
sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
D = BASE / "store_pages"

def txt(x):
    return x if isinstance(x, str) else ""

rows = []
full = {}
for f in sorted(D.glob("*_*")):
    name, appid = f.stem.rsplit("_", 1)
    h = f.read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', h, re.S)
    if not m:
        print("NO DATA", f.name); continue
    j = json.loads(m.group(1))
    dd = j["data"][0]["data"]
    sm = dd.get("shelfMapping", {})
    lockup = dd.get("lockup") or {}
    title = dd.get("title") or lockup.get("title") or ""
    subtitle = lockup.get("subtitle") or ""
    # description
    desc = ""
    try:
        desc = sm["description"]["items"][0]["paragraph"]["text"]
    except Exception:
        pass
    # information annotations
    info = {}
    iap = []
    for it in (sm.get("information", {}).get("items") or []):
        t = it.get("title"); s = it.get("summary")
        info[t] = s
        if t == "In-App Purchases":
            for sub in it.get("items", []):
                if sub.get("leadingText"):
                    iap.append(f"{sub['leadingText']} {sub.get('trailingText','')}".strip())
    # ratings
    ratings = {}
    try:
        r = sm["productRatings"]["items"][0]
        ratings = {"avg": r.get("ratingAverage"), "total": r.get("totalNumberOfRatings"), "counts_5to1": r.get("ratingCounts")}
    except Exception:
        pass
    # version
    ver = date = ""
    notes = ""
    try:
        mv = sm["mostRecentVersion"]["items"][0]
        ver = mv.get("primarySubtitle", ""); date = mv.get("secondarySubtitle", ""); notes = mv.get("text", "")
    except Exception:
        pass
    price_text = ""
    # offers (price / get)
    try:
        offers = lockup.get("offers") or []
        for o in offers:
            price_text = o.get("priceFormatted") or o.get("title") or price_text
    except Exception:
        pass
    # try the ribbon for age/category/etc
    ribbon = []
    try:
        for it in sm["informationRibbon"]["items"]:
            ribbon.append(f"{it.get('heading','')}|{it.get('caption','')}")
    except Exception:
        pass
    rec = dict(app=name, id=appid, title=title, subtitle=subtitle, seller=info.get("Seller", ""), category=info.get("Category", ""),
               iap_in_app=info.get("In-App Purchases", ""), iap_items=iap, price=price_text, age=info.get("Age Rating", ""), languages=info.get("Languages", ""),
               size=info.get("Size", ""), version=ver, version_date=date, rating_avg=ratings.get("avg"), rating_total=ratings.get("total"),
               rating_counts_5to1=ratings.get("counts_5to1"), ribbon=ribbon, desc_len=len(desc))
    full[name] = dict(rec, description=desc, whats_new=notes, info=info)
    rows.append(rec)
    print(name, appid, "|", title, "|", subtitle, "|", info.get("Seller"), "| IAP:", info.get("In-App Purchases"), iap[:6], "| ratings:", ratings.get("total"), ratings.get("counts_5to1"), "|", ver, date[:16])

(BASE / "store_listings.json").write_text(json.dumps(full, ensure_ascii=False, indent=1), encoding="utf-8")
with (BASE / "store_listings_flat.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    cols = list(rows[0].keys())
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in rows:
        r = dict(r)
        r["iap_items"] = " ; ".join(r["iap_items"])
        r["rating_counts_5to1"] = json.dumps(r["rating_counts_5to1"])
        r["ribbon"] = " ; ".join(r["ribbon"])
        w.writerow(r)
print("ok", len(rows))
