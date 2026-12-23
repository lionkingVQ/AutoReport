"""Fetch selected Wayback captures of app store pages (raw, id_ flag) and parse embedded page data.
Usage: python -I fetch_wayback.py
Output: raw/wayback/<aid>_<ts>.page.txt and raw/wayback/<aid>_<ts>.parsed.json ; prints a digest.
"""
import json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch_apps import parse_page  # my own script  # noqa

BASE = os.path.abspath(os.path.join(HERE, ".."))
W = os.path.join(BASE, "raw", "wayback")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

U = {
    "1183717726": "https://apps.apple.com/us/app/lake-coloring-book-for-adults/id1183717726",
    "1062006344": "https://apps.apple.com/us/app/adult-coloring-book-pigment/id1062006344",
    "1517805311": "https://apps.apple.com/us/app/color-pop-ai-coloring-book/id1517805311",
    "1027352017": "https://apps.apple.com/us/app/recolor-adult-coloring-book/id1027352017",
    "1009442510": "https://apps.apple.com/us/app/colorfy-coloring-book-games/id1009442510",
    "1407852246": "https://apps.apple.com/us/app/happy-color-by-numbers-game/id1407852246",
    "1557392270": "https://apps.apple.com/us/app/zen-color-color-by-number/id1557392270",
    "1274972321": "https://apps.apple.com/us/app/pixel-art-color-by-number/id1274972321",
    "1420058690": "https://apps.apple.com/us/app/paint-by-number-coloring-game/id1420058690",
    "1528595748": "https://apps.apple.com/us/app/finch-self-care-pet/id1528595748",
    "571800810": "https://apps.apple.com/us/app/calm/id571800810",
    "493145008": "https://apps.apple.com/us/app/headspace-meditation-health/id493145008",
    "6745823845": "https://apps.apple.com/us/app/color-goods-coloring-games/id6745823845?uo=4",
}


def full(aid, ts):
    """resolve an 8-digit date to the full 14-digit capture timestamp using saved CDX listings"""
    if len(ts) == 14:
        return ts
    cands = []
    for fn in (f"cdx_{aid}.json", "hc_cdx.json", f"cdx2_{aid}.json"):
        pth = os.path.join(W, fn)
        if os.path.exists(pth):
            try:
                for row in json.load(open(pth)):
                    if isinstance(row, list) and row and str(row[0]).startswith(ts) and (len(row) < 2 or aid in str(row[1]) or fn.startswith("cdx_")):
                        cands.append(str(row[0]))
            except Exception:
                pass
    return sorted(set(cands))[0] if cands else ts


def fetch(aid, ts):
    url = U[aid]
    out = os.path.join(W, f"{aid}_{ts}.page.txt")
    if not os.path.exists(out) or os.path.getsize(out) < 5000:
        r = subprocess.run(["curl", "-s", "--compressed", "-m", "150", "-L", "-o", out, "-w", "%{http_code} %{url_effective}",
                            f"https://web.archive.org/web/{full(aid, ts)}id_/{url}"], capture_output=True, text=True)
        print("  fetch", aid, ts, r.stdout[:160], os.path.getsize(out) if os.path.exists(out) else None)
        time.sleep(4)
    try:
        pg = parse_page(out)
    except Exception as e:  # noqa
        pg = {"error": repr(e)}
    json.dump(pg, open(os.path.join(W, f"{aid}_{ts}.parsed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return pg


def show(name, aid, ts):
    pg = fetch(aid, ts)
    print("=" * 90)
    print(name, aid, ts, "| title:", pg.get("title"), "| subtitle:", pg.get("subtitle"))
    if "error" in pg:
        print("  ERROR", pg["error"])
        return
    print("  rating", pg.get("rating"), pg.get("ratingCount"), "| info", {k: v for k, v in (pg.get("information") or {}).items() if k in ("Price", "Seller")})
    seen = []
    for n, p in pg.get("iap_list", []):
        if (n, p) not in seen:
            seen.append((n, p))
    print("  IAP:", " ; ".join(f"{n}={p}" for n, p in seen))
    for sb in pg.get("subscriptions_shelf", []):
        print(f"  SUBPROMO: {sb.get('title')} | {sb.get('productDescription')} | {sb.get('price')} | {sb.get('productIdentifier')}")
    for e in pg.get("app_events", []):
        print(f"  EVENT [{e.get('kind')}] {e.get('title')} | {e.get('subtitle')} | {e.get('startDate')} -> {e.get('endDate')} | {(e.get('detail') or '')[:160]}")
    lv = pg.get("latest_version") or {}
    print("  latest version:", lv.get("version"), lv.get("date"), (lv.get("text") or "")[:200].replace("\n", " / "))
    d = pg.get("description") or ""
    hits = [x.strip()[:300] for x in re.split(r"\n+", d) if re.search(r"black friday|cyber|% off|percent off|months? free|free for|limited time|christmas|holiday|advent|santa|halloween|offer|special|sale|discount", x, re.I)]
    for h in hits[:8]:
        print("  DESC:", h)


if __name__ == "__main__":
    jobs = [a.split(":") for a in sys.argv[1:]]
    for j in jobs:
        name, aid, ts = j[0], j[1], j[2]
        show(name, aid, ts)
