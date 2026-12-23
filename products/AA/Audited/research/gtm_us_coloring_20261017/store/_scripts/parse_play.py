"""Parse downloaded Google Play detail pages (untrusted data; text parsing only).
usage: python -I -X utf8 parse_play.py <play_raw_dir>
prints a digest table of every *.page.txt with HTTP-200 content.
"""
import re, sys, os, glob, json, html

d = sys.argv[1]
out = []
for f in sorted(glob.glob(os.path.join(d, "*.page.txt"))):
    pkg = os.path.basename(f)[:-len(".page.txt")]
    h = open(f, encoding="utf-8", errors="replace").read()
    if len(h) < 5000:
        out.append({"pkg": pkg, "status": "NOT_FOUND(404/short page)"})
        continue
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S)
    title = html.unescape(t.group(1)).replace(" - Apps on Google Play", "").strip() if t else ""
    dl = re.search(r'<div class="ClM7O">([^<]+)</div><div class="g1rdde">Downloads</div>', h)
    upd = re.search(r'<div class="lXlx5">Updated on</div><div class="xg1aie">([^<]+)</div>', h)
    ld = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)
    rv = rc = author = price = cat = crate = ""
    if ld:
        try:
            j = json.loads(ld.group(1))
            ar = j.get("aggregateRating") or {}
            rv = ar.get("ratingValue", "")
            rc = ar.get("ratingCount", "")
            author = (j.get("author") or {}).get("name", "")
            offers = j.get("offers") or [{}]
            price = offers[0].get("price", "")
            cat = j.get("applicationCategory", "")
            crate = j.get("contentRating", "")
        except Exception as e:
            pass
    ads = "Contains ads" in h
    iap = "In-app purchases" in h
    out.append({
        "pkg": pkg, "status": "OK", "title": title, "developer": author, "downloads_bracket": dl.group(1) if dl else "",
        "rating": round(float(rv), 2) if rv else "", "rating_count": rc, "updated_on": upd.group(1) if upd else "",
        "contains_ads": ads, "in_app_purchases": iap, "price": price, "category": cat, "content_rating": crate,
    })
for r in out:
    print(json.dumps(r, ensure_ascii=False))
