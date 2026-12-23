"""Doc trang tac gia Didi Plums tren Amazon (neu tai duoc): liet ke ten sach, tim 'Winter Cuties', 'pre-order', ngay phat hanh. Cham, mot lan thu + mot lan lai."""
import html
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

URL = "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV"
r = None
for attempt in (1, 2, 3):
    r = W.fetch(URL, label=f"amazon-author-{attempt}", ua="chrome", timeout=60, tag=f"amz_author{attempt}")
    print("attempt", attempt, r["status"], len(r["content"]))
    if r["status"] == 200 and len(r["content"]) > 100000:
        break
    time.sleep(10)
t = r["text"]
plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S)))
(W.PAGES / "amazon_author_didiplums__chrome.txt").write_text(plain, encoding="utf-8")
print("title:", re.findall(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)[:1])
for kw in ("Winter Cuties", "Pre-order", "preorder", "Spooky Nights", "Fall Cuties", "Cozy Shops", "Followers", "followers"):
    hits = [m.start() for m in re.finditer(re.escape(kw), plain)][:2]
    for h in hits:
        print(f"  [{kw}] ...{plain[max(0, h - 80):h + 140]}")
titles = re.findall(r'aria-label="([^"]*(?:Coloring|Cuties|Nights|Hygge|Times|Life|Worlds|Places|Quotes)[^"]*)"', t)
print("aria titles:", list(dict.fromkeys(titles))[:30])
asins = sorted(set(re.findall(r"/dp/(B0[A-Z0-9]{8})", t)))
print("asins:", len(asins), asins[:30])
