"""Tim ngay dang/cap nhat (JSON-LD datePublished/dateModified, article:published_time, og:updated_time) trong cac trang didiplums.com da luu,
de biet co noi dung moi trong cua so 13-31/10/2026 khong. Doc file da luu; khong goi mang."""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

summary = json.loads((W.WEB / "didiplums_crawl.json").read_text(encoding="utf-8"))
print("urls:", len(summary), "| 200:", sum(1 for v in summary.values() if v["status"] == 200), "| 404:", sum(1 for v in summary.values() if v["status"] == 404))
rows = []
for f in sorted((W.RAW / "site").glob("www.didiplums.com*__chrome__dc__200.*")):
    t = f.read_text(encoding="utf-8", errors="replace")
    dp = re.findall(r'"datePublished"\s*:\s*"([^"]+)"', t)
    dm = re.findall(r'"dateModified"\s*:\s*"([^"]+)"', t)
    pt = re.findall(r'<meta property="article:published_time" content="([^"]+)"', t)
    ou = re.findall(r'<meta property="og:updated_time" content="([^"]+)"', t)
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    rows.append({"file": f.name[:90], "title": (title.group(1).strip() if title else "")[:80], "datePublished": ",".join(dp[:2]), "dateModified": ",".join(dm[:2]),
                 "published_time": ",".join(pt[:1]), "og_updated": ",".join(ou[:1])})
    if dp or dm or pt or ou:
        print(f.name[:70].ljust(70), "|", title.group(1).strip()[:50] if title else "", "| pub:", dp[:1], "| mod:", dm[:1], "| ptime:", pt[:1])
print("pages with any date meta:", sum(1 for r in rows if r["datePublished"] or r["dateModified"] or r["published_time"] or r["og_updated"]), "/", len(rows))
with open(W.WEB / "didiplums_page_dates.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
