"""Print random hits (or non-hits) of one theme with context, to estimate precision/recall by reading.
python -I audit_theme.py --theme paywall_price --n 25 [--seed 1] [--band low|high|mid|all] [--nonhits] [--ctx 70]
"""
import csv, sys, pathlib, random, argparse, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
ap = argparse.ArgumentParser()
ap.add_argument("--theme", required=True); ap.add_argument("--n", type=int, default=25); ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--band", default="all"); ap.add_argument("--nonhits", action="store_true"); ap.add_argument("--ctx", type=int, default=70)
ap.add_argument("--app", default=""); ap.add_argument("--minwords", type=int, default=0)
a = ap.parse_args()
random.seed(a.seed)
rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
pat = L.THEMES[a.theme]
pool = []
for r in rows:
    if a.app and r["app"] != a.app: continue
    s = int(r["rating"])
    if a.band == "low" and s > 2: continue
    if a.band == "high" and s < 4: continue
    if a.band == "mid" and s != 3: continue
    t = L.norm(r["title"] + " . " + r["content"])
    if len(t.split()) < a.minwords: continue
    m = pat.search(t)
    if bool(m) != (not a.nonhits): continue
    pool.append((r, t, m))
print(f"theme={a.theme} band={a.band} {'NON-' if a.nonhits else ''}hits in pool: {len(pool)}")
for r, t, m in random.sample(pool, min(a.n, len(pool))):
    if m:
        s0 = max(0, m.start() - a.ctx); s1 = min(len(t), m.end() + a.ctx)
        snip = t[s0:m.start()] + "[[" + t[m.start():m.end()] + "]]" + t[m.end():s1]
    else:
        snip = t[: 2 * a.ctx + 60]
    print(f"- {r['app']:9} {r['rating']}★ | {snip}")
