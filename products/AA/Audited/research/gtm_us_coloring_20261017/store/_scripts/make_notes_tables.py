"""Generate markdown tables for notes.md from the finished CSVs and replace placeholders.
usage: python -I -X utf8 make_notes_tables.py <store_dir>
"""
import csv, os, sys, collections

S = sys.argv[1]
snap = list(csv.DictReader(open(os.path.join(S, "apps_us_snapshot_20261017.csv"), encoding="utf-8-sig")))
mat = {r["track_id"]: r for r in csv.DictReader(open(os.path.join(S, "app_rank_matrix_us_20261017.csv"), encoding="utf-8-sig"))}
sig = {r["track_id"]: r for r in csv.DictReader(open(os.path.join(S, "app_page_signals_us_20261017.csv"), encoding="utf-8-sig"))}
vel = {r["track_id"]: r for r in csv.DictReader(open(os.path.join(S, "velocity_proxy_us_20261017.csv"), encoding="utf-8-sig"))}
full = list(csv.DictReader(open(os.path.join(S, "charts_us_20261017_full.csv"), encoding="utf-8-sig")))

GN = {"ALL": "All", "6027": "Graphics&Design", "6016": "Entertainment", "6012": "Lifestyle", "6013": "Health&Fitness",
      "6018": "Books", "6014": "Games", "7012": "Puzzle"}


def ranks(r, dev):
    out = []
    for k, v in r.items():
        if not v or "__" not in k or ("_%s__" % dev) not in k:
            continue
        # k like grossing_ipad__6012  /  amt_free_iphone__ALL
        kind = k.split("__")[0].replace("_" + dev, "")
        g = k.split("__")[1]
        out.append("%s %s #%s" % (GN.get(g, g), kind, v))
    return "; ".join(out)


def esc(x):
    return str(x).replace("|", "/")


lines = ["| Nhóm | App | Nhà phát hành | Ra mắt | Đánh giá US (điểm) | Hạng iPad trong top-100 (RSS) | Hạng iPhone trong top-100 (RSS) | Badge trang store (iPhone free) | Đánh giá/tháng đời app (proxy T4) |",
         "|---|---|---|---|---|---|---|---|---|"]
for s in snap:
    t = s["track_id"]
    m = mat[t]
    ipad = ranks(m, "ipad") or "—"
    iph = ranks(m, "iphone") or "—"
    lines.append("| %s | %s | %s | %s | %s (%.2f) | %s | %s | %s | %s |" % (
        s["group"].split("_")[0], esc(s["app"][:36]), esc(s["seller"][:26]), s["release_date"], format(int(s["rating_count_us"]), ","),
        float(s["avg_rating"]), esc(ipad), esc(iph), s["chart_badge_page"] or "—", vel[t]["ratings_per_month_lifetime"]))
TABLE_APPS = "\n".join(lines)


def topn(chart, gid, n):
    lst = [r for r in full if r["chart"] == chart and r["genre_id"] == gid][:n]
    return "; ".join("%s %s (%s)" % (r["rank"], r["app"].split(":")[0][:24], r["seller"][:18]) for r in lst)


TOPS = []
for chart, gid, label in [("legacy_top_grossing_ipad", "6012", "iPad · Lifestyle · Top Grossing (top 12)"),
                          ("legacy_top_free_ipad", "6012", "iPad · Lifestyle · Top Free (top 12)"),
                          ("legacy_top_grossing_ipad", "6016", "iPad · Entertainment · Top Grossing (top 12)"),
                          ("legacy_top_free_ipad", "6016", "iPad · Entertainment · Top Free (top 6)"),
                          ("legacy_top_grossing_iphone", "6012", "iPhone · Lifestyle · Top Grossing (top 8)")]:
    n = 12 if "top 12" in label else (6 if "top 6" in label else 8)
    TOPS.append("- **%s**: %s" % (label, topn(chart, gid, n)))
TABLE_TOPS = "\n".join(TOPS)

# IAP ladder lines for group 1 + 2
iap = ["| App | Thang giá SKU hiển thị trên trang store (tối đa 10 SKU, có thể gồm SKU cũ) |", "|---|---|"]
for s in snap:
    if s["group"].startswith(("G1", "G2")):
        iap.append("| %s | %s |" % (esc(s["app"][:34]), esc(sig[s["track_id"]]["iap_price_ladder"][:420])))
TABLE_IAP = "\n".join(iap)

p = os.path.join(S, "notes.md")
txt = open(p, encoding="utf-8").read()
txt = txt.replace("<<TABLE_APPS>>", TABLE_APPS).replace("<<TABLE_TOPS>>", TABLE_TOPS).replace("<<TABLE_IAP>>", TABLE_IAP)
open(p, "w", encoding="utf-8", newline="\n").write(txt)
print(TABLE_APPS)
print()
print(TABLE_TOPS)
