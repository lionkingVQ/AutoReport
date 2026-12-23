"""grep_reviews.py <regex> [--app A] [--n 40] [--ctx 90] [--band all|low|high]  -> print matches with context (case-insens.)"""
import csv, sys, pathlib, re, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
ap = argparse.ArgumentParser()
ap.add_argument("pattern"); ap.add_argument("--app", default=""); ap.add_argument("--n", type=int, default=40)
ap.add_argument("--ctx", type=int, default=90); ap.add_argument("--band", default="all"); ap.add_argument("--count", action="store_true")
a = ap.parse_args()
pat = re.compile(a.pattern, re.I)
rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
hits = []
for r in rows:
    if a.app and r["app"] != a.app: continue
    s = int(r["rating"])
    if a.band == "low" and s > 2: continue
    if a.band == "high" and s < 4: continue
    t = L.norm(r["title"] + " . " + r["content"])
    m = pat.search(t)
    if m: hits.append((r, t, m))
import collections
print("matches:", len(hits), dict(collections.Counter(r["app"] for r, _, _ in hits)))
if not a.count:
    for r, t, m in hits[: a.n]:
        s0 = max(0, m.start() - a.ctx); s1 = min(len(t), m.end() + a.ctx)
        print(f"- {r['review_id'][-6:]} {r['app']:9} {r['rating']}★ {r['updated'][:10]} | {t[s0:m.start()]}[[{t[m.start():m.end()]}]]{t[m.end():s1]}")
