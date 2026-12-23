"""Doc trang The Bright Agency (dai dien Didi Plums) tim nhac 'Colora' / app / ngay cap nhat. Chi doc cong khai."""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

for u in ["https://thebrightagency.com/us/licensing/artists/didi-plums", "https://thebrightagency.com/uk/licensing/artists/didi-plums"]:
    r = W.fetch(u, label="bright-agency", ua="chrome", timeout=60, tag="bright")
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    txt = W.html_text(t) if r["status"] == 200 else ""
    print(u, r["status"], len(t), "|", title.group(1).strip()[:100] if title else None)
    for kw in ("Colora", "app", "App", "Ume Labs", "AF10", "Ohuhu", "Last updated", "2026"):
        hits = [m.start() for m in re.finditer(re.escape(kw), txt)][:3]
        for h in hits[:2]:
            print("   [%s] ...%s" % (kw, txt[max(0, h - 80):h + 160].replace("\n", " ")))
    if r["status"] == 200:
        (W.PAGES / f"{W.slug(u)}__chrome.txt").write_text(txt, encoding="utf-8")
    time.sleep(1)
