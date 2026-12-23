"""Parse legacy iTunes RSS + Apple Marketing Tools RSS chart snapshots.
usage: python -I -X utf8 parse_charts.py <charts_raw_dir> <out_dir>
Writes: charts_us_20261017.csv (top15 + tracked + coloring-like), charts_us_20261017_full.csv (all ranks),
        and prints a verification table.
"""
import json, sys, os, glob, csv, re

raw = sys.argv[1]
out = sys.argv[2]

TRACKED = {
    "1183717726": ("G1", "Lake"),
    "1062006344": ("G1", "Pigment"),
    "6752579720": ("G1", "Infinity Coloring Book"),
    "1517805311": ("G1", "Color Pop"),
    "1027352017": ("G1", "Recolor"),
    "1009442510": ("G1", "Colorfy"),
    "6741319460": ("G1", "Cozy Home"),
    "6745823845": ("G1", "Color Goods"),
    "6755427681": ("G1", "Colora"),
    "1407852246": ("G2", "Happy Color"),
    "1557392270": ("G2", "Zen Color"),
    "1274972321": ("G2", "Pixel Art (Easybrain)"),
    "1420058690": ("G2", "Paint by Number (Oakever)"),
    "1528595748": ("G3", "Finch"),
    "571800810": ("G3", "Calm"),
    "493145008": ("G3", "Headspace"),
}
GENRE_NAME = {"ALL": "All apps", "6027": "Graphics & Design", "6016": "Entertainment", "6012": "Lifestyle",
              "6013": "Health & Fitness", "6014": "Games", "7012": "Games>Puzzle", "7003": "Games>Casual(7003)",
              "6018": "Books"}
FEED_NAME = {
    "topgrossingapplications": "legacy_top_grossing_iphone",
    "topfreeapplications": "legacy_top_free_iphone",
    "toppaidapplications": "legacy_top_paid_iphone",
    "topgrossingipadapplications": "legacy_top_grossing_ipad",
    "topfreeipadapplications": "legacy_top_free_ipad",
    "toppaidipadapplications": "legacy_top_paid_ipad",
}
COLOR_RX = re.compile(r"(coloring|colouring|colour|color|paint|pixel|by number|mandala|zen|bobbie|cozy)", re.I)

rows_full = []
verify = []

for f in sorted(glob.glob(os.path.join(raw, "legacy_*.json"))):
    base = os.path.basename(f)[:-5]
    m = re.match(r"legacy_(\w+?)_(ALL|\d+)$", base)
    if not m:
        continue
    feed, g = m.group(1), m.group(2)
    if feed not in FEED_NAME:
        continue
    try:
        j = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        verify.append((base, "PARSE-ERR", str(e)))
        continue
    fd = j["feed"]
    upd = (fd.get("updated") or {}).get("label", "")
    entries = fd.get("entry") or []
    if isinstance(entries, dict):
        entries = [entries]
    cats = {}
    for i, e in enumerate(entries, 1):
        cat = (e.get("category") or {}).get("attributes", {})
        cid = cat.get("im:id", "")
        cats[cid] = cats.get(cid, 0) + 1
        tid = (e.get("id") or {}).get("attributes", {}).get("im:id", "")
        name = (e.get("im:name") or {}).get("label", "")
        seller = (e.get("im:artist") or {}).get("label", "")
        rows_full.append({
            "chart": FEED_NAME[feed], "genre": GENRE_NAME.get(g, g), "genre_id": g, "rank": i,
            "app": name, "seller": seller, "track_id": tid, "category_in_feed": cat.get("label", ""),
            "feed_updated_pt": upd, "source": "https://itunes.apple.com/us/rss/%s/limit=200%s/json" % (feed, "" if g == "ALL" else "/genre=" + g),
        })
    verify.append((base, upd, len(entries), dict(sorted(cats.items(), key=lambda kv: -kv[1])[:4])))

# Apple Marketing Tools RSS (overall only)
for feed in ("top-free", "top-paid"):
    f = os.path.join(raw, "amt_us_%s_100.json" % feed)
    if not os.path.exists(f):
        continue
    j = json.load(open(f, encoding="utf-8"))
    fd = j["feed"]
    upd = fd.get("updated", "")
    res = fd.get("results", [])
    cats = {}
    for i, e in enumerate(res, 1):
        gs = e.get("genres") or []
        gid = gs[0]["genreId"] if gs else ""
        cats[gid] = cats.get(gid, 0) + 1
        rows_full.append({
            "chart": "amt_%s_iphone" % feed.replace("-", "_"), "genre": "All apps", "genre_id": "ALL", "rank": i,
            "app": e.get("name", ""), "seller": e.get("artistName", ""), "track_id": e.get("id", ""),
            "category_in_feed": (gs[0]["name"] if gs else ""), "feed_updated_pt": upd + " (UTC)",
            "source": "https://rss.marketingtools.apple.com/api/v2/us/apps/%s/100/apps.json" % feed,
        })
    verify.append(("amt_" + feed, upd, len(res), dict(sorted(cats.items(), key=lambda kv: -kv[1])[:4])))

# annotate
for r in rows_full:
    t = r["track_id"]
    if t in TRACKED:
        r["tracked_group"], r["tracked_label"] = TRACKED[t]
    else:
        r["tracked_group"], r["tracked_label"] = "", ""
    r["coloring_like_untracked"] = "Y" if (not r["tracked_group"] and COLOR_RX.search(r["app"])) else ""

cols = ["chart", "genre", "rank", "app", "seller", "track_id", "tracked_group", "tracked_label",
        "coloring_like_untracked", "category_in_feed", "genre_id", "feed_updated_pt", "source"]

def write(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})

write(os.path.join(out, "charts_us_20261017_full.csv"), rows_full)
main_rows = [r for r in rows_full if r["rank"] <= 15 or r["tracked_group"] or r["coloring_like_untracked"]]
write(os.path.join(out, "charts_us_20261017.csv"), main_rows)

print("rows_full=%d main_rows=%d" % (len(rows_full), len(main_rows)))
for v in verify:
    print(v)
