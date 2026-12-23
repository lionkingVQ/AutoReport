"""In than phan hoi loi nguyen van (da loai the HTML) cho cac duong bi chan: Facebook HTTP 400, Reddit 403, LinkedIn 429, Etsy 403, Amazon 503."""
import html
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402


def plain(t):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return html.unescape(re.sub(r"\s+", " ", t)).strip()


# da luu: facebook 400 (khach UA trinh duyet)
for f in sorted((W.RAW / "site").glob("www.facebook.com_profile.php_id_1292076903990306__chrome__fb_colora_id_chrome__400.*")):
    print("FB 400 saved:", f.name, "|", plain(f.read_text(encoding="utf-8", errors="replace"))[:400])
for label, url, ua in [
    ("reddit 403", "https://www.reddit.com/r/colora/about.json", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-bot"),
    ("linkedin af10-srl 429", "https://www.linkedin.com/company/af10-srl/", "chrome"),
    ("etsy 403", "https://www.etsy.com/shop/didiplums", "chrome"),
    ("amazon author 503", "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV", "chrome"),
]:
    r = W.fetch(url, label="error-body", ua=ua, timeout=45, save=False)
    print(label, "|", r["status"], len(r["content"]), "|", plain(r["text"])[:420])
    time.sleep(1.5)
