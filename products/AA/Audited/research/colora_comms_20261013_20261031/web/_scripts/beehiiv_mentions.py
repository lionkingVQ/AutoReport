"""Dem so lan 'Colora' xuat hien trong cac so ban tin Didi Plums tu 2026-03 den 2026-10 (de biet nhip nhac Colora), dung link store/UTM.
Tai tung so (cham), luu text. Chay: python -X utf8 -I beehiiv_mentions.py -> web/beehiiv_mentions.csv
"""
import csv
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from beehiiv_posts import parse_post  # noqa: E402

pages = json.loads((W.WEB / "beehiiv_archive_pages.json").read_text(encoding="utf-8"))
rows = []
for slug_path, created in sorted(pages.items(), key=lambda x: x[1], reverse=True):
    if created < "2026-03-01":
        continue
    slug = slug_path.replace("/p/", "")
    r, meta, txt, ext, imgs = parse_post(slug)
    n = len(re.findall(r"colora", txt, re.I))
    store = [e["url"] for e in ext if "apps.apple.com" in e["url"] or "play.google.com" in e["url"] or "testflight" in e["url"] or "getcolora" in e["url"]]
    ppid = [re.search(r"ppid=([0-9a-f-]+)", u).group(1) for u in store if "ppid=" in u]
    rows.append({"created_utc": created, "slug": slug, "title": re.sub(r"&#x27;", "'", meta.get("title", "")), "colora_mentions": n,
                 "store_links": " | ".join(u.split("&utm_")[0].split("?utm_")[0] for u in store), "ppid": ",".join(ppid), "status": r["status"]})
    print(created, "|", slug[:60].ljust(60), "| Colora x", n, "|", len(store), "store links", "| ppid:", ppid)
    time.sleep(0.8)
with open(W.WEB / "beehiiv_mentions.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("issues since 2026-03-01:", len(rows), "| with Colora mention:", sum(1 for r in rows if r["colora_mentions"]))
