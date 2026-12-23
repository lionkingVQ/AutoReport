"""Fetch a page (Wayback exact capture or live URL), save raw as .page.txt, print promo-term matches.
Usage: python -X utf8 -I fetch_text.py <label> <url> [pattern]
  url: full URL (for Wayback: https://web.archive.org/web/<14digit>id_/<orig>)
"""
import os, re, subprocess, sys, html, json, time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(BASE, "raw", "pages")
os.makedirs(OUT, exist_ok=True)

label, url = sys.argv[1], sys.argv[2]
pat = sys.argv[3] if len(sys.argv) > 3 else r"black friday|cyber monday|bfcm|\d+\s?% ?off|\d+%|months? free|free trial|days? free|limited time|save \d+|sale|discount|coupon|offer|holiday|christmas|new year|valentine|halloween|lifetime|annual|weekly|monthly|\$\d+"
dest = os.path.join(OUT, f"{label}.page.txt")
if not os.path.exists(dest) or os.path.getsize(dest) < 1000:
    r = subprocess.run(["curl", "-s", "--compressed", "-m", "150", "-L", "-o", dest, "-w", "%{http_code} %{url_effective}", url],
                       capture_output=True, text=True)
    print("fetch:", r.stdout[:200], os.path.getsize(dest) if os.path.exists(dest) else None)
    time.sleep(3)
raw = open(dest, encoding="utf-8", errors="replace").read()
# pull visible-ish text: drop script/style but keep json blobs separately
nd = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S)
txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
txt = re.sub(r"<[^>]+>", "\n", txt)
txt = html.unescape(txt)
lines = [re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")]
lines = [l for l in lines if l]
title = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
print("TITLE:", (title.group(1).strip() if title else None))
print("visible lines:", len(lines), "| next_data:", bool(nd))
seen = set()
n = 0
for l in lines:
    if re.search(pat, l, re.I) and l not in seen and len(l) < 400:
        seen.add(l)
        print("  >", l[:300])
        n += 1
        if n >= 60:
            break
if nd:
    blob = nd.group(1)
    hits = set(re.findall(r'"([^"]{0,160}(?:\d+\s?%|black friday|cyber monday|months? free|free trial|days? free|limited time)[^"]{0,160})"', blob, re.I))
    for h in list(hits)[:40]:
        print("  [next]", h[:320])
