import csv, glob, sys, pathlib, collections, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
csv.field_size_limit(10_000_000)
TODAY = dt.date(2026, 10, 17); W0 = TODAY - dt.timedelta(days=91)  # 17/07 -> 17/10 ~ 90d window (brief: ~18/07-17/10)
W0 = dt.date(2026, 7, 18)
rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
print("total reviews:", len(rows))
by = collections.defaultdict(list)
for r in rows: by[r["app"]].append(r)
print(f"{'app':14} {'n':>4} {'in90d':>6} {'%90d':>5} {'1-2':>4} {'3':>4} {'4-5':>4} {'avg':>5} {'medlen':>6} {'first':>10} {'last':>10}")
for app, rs in by.items():
    ds = [dt.date.fromisoformat(r["updated"][:10]) for r in rs]
    in90 = sum(1 for d in ds if d >= W0)
    st = [int(r["rating"]) for r in rs]
    lens = sorted(len((r["title"] + " " + r["content"]).split()) for r in rs)
    print(f"{app:14} {len(rs):4} {in90:6} {in90/len(rs)*100:5.0f} {sum(1 for s in st if s<=2):4} {sum(1 for s in st if s==3):4} {sum(1 for s in st if s>=4):4} {sum(st)/len(st):5.2f} {lens[len(lens)//2]:6} {min(ds)} {max(ds)}")
# compare to tool output
tool = {}
for f in sorted((BASE / "rss_reviews_us").glob("rss_reviews_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            tool.setdefault(r["app_id"], set()).add(r["review_id"])
dated = {}
for r in rows: dated.setdefault(r["app_id"], set()).add(r["review_id"])
print("\noverlap tool vs dated pulls (ids):")
for a in tool:
    t, d = tool[a], dated.get(a, set())
    print(a, len(t), len(d), "overlap", len(t & d))
