import csv, sys, pathlib, random, argparse
sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
ap = argparse.ArgumentParser()
ap.add_argument("--apps", default="")
ap.add_argument("--low", type=int, default=6)
ap.add_argument("--high", type=int, default=4)
ap.add_argument("--mid", type=int, default=0)
ap.add_argument("--chars", type=int, default=230)
ap.add_argument("--seed", type=int, default=7)
a = ap.parse_args()
random.seed(a.seed)
rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
apps = [x for x in a.apps.split(",") if x] or sorted({r["app"] for r in rows})
for app in apps:
    rs = [r for r in rows if r["app"] == app]
    low = [r for r in rs if int(r["rating"]) <= 2]; high = [r for r in rs if int(r["rating"]) >= 4]; mid = [r for r in rs if int(r["rating"]) == 3]
    print(f"\n===== {app} (n={len(rs)}) =====")
    for lab, pool, k in (("LOW", low, a.low), ("MID", mid, a.mid), ("HIGH", high, a.high)):
        for r in random.sample(pool, min(k, len(pool))):
            t = (r["title"] + " | " + r["content"])[: a.chars]
            print(f"[{lab} {r['rating']}★ {r['updated'][:10]}] {t}")
