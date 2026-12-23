"""v12: dem lai so lan nhac 'Colora' (word boundary) trong MOI bai ban tin tu 2026-03 (theo danh sach JSON archive v09),
kem ngay dang thuc (JSON-LD datePublished), de doi chieu bang beehiiv_mentions.csv cua agent thu thap."""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

rows = json.loads((vlib.VERIFY / "v09_beehiiv_archive_json.json").read_text(encoding="utf-8"))["rows"]
since = [r for r in rows if r["created_at"] >= "2026-02-01"]
since.sort(key=lambda r: r["created_at"], reverse=True)
prev = {}
with open(vlib.WEB / "beehiiv_mentions.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        prev[r["slug"]] = int(r["colora_mentions"])
out = []
for r in since:
    s = r["slug"]
    url = f"https://didiplums.beehiiv.com/p/{s}"
    resp = vlib.fetch(url, label="v12_post", ua="chrome126", tag="m12")
    t = resp["text"]
    txt = vlib.html_text(t)
    n_text = len(re.findall(r"\bColora\b", txt))
    n_html = len(re.findall(r"\bcolora\b", t, re.I))
    ld = None
    for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            j = json.loads(blob)
        except Exception:
            continue
        if isinstance(j, dict) and j.get("datePublished"):
            ld = j["datePublished"]
    out.append({"slug": s, "created_at": r["created_at"], "datePublished": ld, "colora_text": n_text, "colora_html": n_html,
                "collector_count": prev.get(s), "match": prev.get(s) == n_text if s in prev else None, "status": resp["status"]})
    print(r["created_at"], ld, s[:60], "text:", n_text, "html:", n_html, "collector:", prev.get(s))
tot = [o for o in out if o["created_at"] >= "2026-03-01"]
print("posts since 2026-03-01:", len(tot), "with Colora mention:", sum(1 for o in tot if o["colora_text"] > 0))
(vlib.VERIFY / "v12_posts_mentions.json").write_text(json.dumps({"read_utc": vlib.now_utc(), "rows": out}, ensure_ascii=False, indent=1), encoding="utf-8")
