"""Thin wrapper around scripts/google_trends_pull.py functions (imported, NOT modified): the repo CLI crashes at its final print when --out is outside the repo,
before it writes gt_related_queries.csv. This wrapper calls the same pull_keywords() and writes interest + related CSVs to raw/google_trends_all/.
"""
import sys, csv, pathlib, time, importlib
sys.stdout.reconfigure(encoding="utf-8")
SCRIPTS = pathlib.Path(r"D:/eUp Workspace/arch/scripts")
sys.path.insert(0, str(SCRIPTS))
gt = importlib.import_module("google_trends_pull")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw/google_trends_all")
OUT.mkdir(parents=True, exist_ok=True)
GROUPS = {
    "head": ["color by number", "paint by number", "adult coloring book", "coloring app", "coloring book app"],
    "b1": ["coloring app", "cozy coloring", "Happy Color", "Colorfy", "Recolor"],
    "b2": ["coloring app", "Lake coloring", "Pigment coloring", "Color Pop AI", "Zen Color"],
}
WINDOW = "today 5-y"
interest_all, related_all = [], []
for gname, kws in GROUPS.items():
    for attempt in range(3):
        try:
            gt.warm("US")
            inter, rel = gt.pull_keywords("US", "US", kws, WINDOW, want_related=True)
            break
        except Exception as exc:
            print(gname, "attempt", attempt + 1, "failed:", repr(exc)[:200]); time.sleep(10 * (attempt + 1))
    else:
        print(gname, "FAILED all attempts"); continue
    for r in inter: r["call_group"] = gname
    for r in rel: r["call_group"] = gname
    interest_all.extend(inter); related_all.extend(rel)
    print(gname, "interest rows", len(inter), "related rows", len(rel))
    time.sleep(6)

def write(path, cols, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols + ["call_group"], extrasaction="ignore"); w.writeheader(); w.writerows(rows)
write(OUT / "gt_interest_over_time.csv", gt.INTEREST_COLS, interest_all)
write(OUT / "gt_related_queries.csv", gt.RELATED_COLS, related_all)
print("written to", OUT, "| interest", len(interest_all), "| related", len(related_all))
