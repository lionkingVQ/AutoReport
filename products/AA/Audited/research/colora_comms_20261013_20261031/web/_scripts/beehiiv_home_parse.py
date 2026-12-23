"""Doc trang chu + archive ban tin (beehiiv): trich the bai (tieu de, ngay, link) tu DOM/JSON nhung."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

site = W.RAW / "site"
files = sorted(site.glob("didiplums.beehiiv.com_*bh__200.*")) + sorted(site.glob("didiplums.beehiiv.com__*bh__200.*"))
for p in files:
    if p.suffix not in (".html",):
        continue
    t = p.read_text(encoding="utf-8")
    print("=====", p.name, len(t))
    links = re.findall(r'href="(/p/[^"#?]+)"', t)
    seen = []
    for l in links:
        if l not in seen:
            seen.append(l)
    print("p-links in order:", seen)
    dates = re.findall(r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{1,2}, 20\d\d', t)
    print("date strings:", dates[:30])
    for key in ("web_published_at", "published_at", "publish_date", "datePublished", "created_at", "scheduled_at"):
        ms = re.findall(r'"%s"\s*:\s*"([^"]+)"' % key, t)
        if ms:
            print(key, len(ms), ms[:15])
    hs = re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", t, re.S)
    print("headings:", [re.sub(r"<[^>]+>", "", h).strip()[:100] for h in hs][:40])
