"""Produce a readable digest of parsed app data. Usage: python -I digest.py [maxnote]"""
import json, os, sys

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
P = os.path.join(BASE, "raw", "parsed")
maxnote = int(sys.argv[1]) if len(sys.argv) > 1 else 350
allp = json.load(open(os.path.join(P, "_all.json"), encoding="utf-8"))
out = []
for aid, r in allp.items():
    lk, pg = r["lookup"], r["page"]
    out.append("=" * 100)
    out.append(f"{r['name']} | id {aid} | {lk.get('trackName')} | seller {lk.get('sellerName')} | bundle {lk.get('bundleId')}")
    out.append(f"  price {lk.get('formattedPrice')} | rating {lk.get('averageUserRating')} ({lk.get('userRatingCount')}) | v{lk.get('version')} updated {lk.get('currentVersionReleaseDate')} | first release {lk.get('releaseDate')}")
    out.append(f"  subtitle: {pg.get('subtitle')} | category {lk.get('primaryGenreName')}")
    seen = []
    for n, p in pg.get("iap_list", []):
        if (n, p) not in seen:
            seen.append((n, p))
    out.append("  IAP list (dedup): " + " ; ".join(f"{n} = {p}" for n, p in seen))
    out.append(f"  IAP count raw: {len(pg.get('iap_list', []))}")
    for e in pg.get("app_events", []):
        out.append(f"  APP EVENT: [{e.get('kind')}/{e.get('appEventBadgeKind')}] {e.get('title')} | {e.get('subtitle')} | {e.get('startDate')} -> {e.get('endDate')} | {(e.get('detail') or '')[:220]}")
    vh = pg.get("version_history", [])
    out.append(f"  VERSION HISTORY entries: {len(vh)}")
    for v in vh:
        t = (v.get("text") or "").replace("\n", " / ")
        out.append(f"    v{v.get('version')} {v.get('date')}: {t[:maxnote]}")
    if not vh and pg.get("latest_version"):
        v = pg["latest_version"]
        out.append(f"    (latest only) {v}")
open(os.path.join(P, "_digest.txt"), "w", encoding="utf-8").write("\n".join(out))
print("written", len(out), "lines")
