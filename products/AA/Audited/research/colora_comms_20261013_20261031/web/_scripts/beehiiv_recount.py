"""Dem lai so lan 'Colora' (tu nguyen, phan biet hoa-thuong, bo qua '#OhuhuColorAndBlend') tu cac ban text da luu — khong goi mang."""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

p = W.WEB / "beehiiv_mentions.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8-sig")))
for r in rows:
    txt = (W.PAGES / f"beehiiv_{r['slug']}.txt").read_text(encoding="utf-8")
    r["colora_mentions"] = len(re.findall(r"\bColora\b", txt))
    print(r["created_utc"], "|", r["slug"][:58].ljust(58), "| Colora x", r["colora_mentions"])
with open(p, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("issues since 2026-03-01:", len(rows), "| with Colora mention:", sum(1 for r in rows if int(r["colora_mentions"]) > 0))
