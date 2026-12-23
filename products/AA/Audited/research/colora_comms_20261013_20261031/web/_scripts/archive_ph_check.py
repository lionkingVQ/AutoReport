"""Doc noi dung phan hoi archive.ph cho getcolora.com (lan 2 de xem chu nguoi dung thay)."""
import re, sys, html, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
for u in ["https://archive.ph/https://getcolora.com/", "https://archive.ph/newest/https://getcolora.com/support/",
          "https://archive.org/wayback/available?url=getcolora.com/legal/privacy",
          "https://web.archive.org/cdx/search/cdx?url=getcolora.com&matchType=domain&output=json&limit=50&fl=timestamp,original,statuscode"]:
    r = W.fetch(u, label="archive-ph-check", ua="chrome", timeout=60, save=True, tag="arch")
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    body = html.unescape(re.sub(r"\s+", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S)))
    print(u, r["status"], len(t), "| title:", title.group(1).strip() if title else None)
    print("   ", body[:500])
    time.sleep(1)
