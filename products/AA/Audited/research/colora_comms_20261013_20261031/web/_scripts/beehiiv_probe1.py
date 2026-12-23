"""Buoc 1 ban tin Didi Plums (beehiiv): tai trang chu + /archive + cac duong feed, in link /p/ va meta."""
import re, sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
B = "https://didiplums.beehiiv.com"
for p in ["/", "/archive", "/archive?page=1", "/feed", "/rss", "/rss.xml", "/feed.xml", "/sitemap.xml", "/robots.txt", "/sitemap-posts.xml", "/posts", "/subscribe"]:
    r = W.fetch(B + p, label="beehiiv-probe", ua="chrome", timeout=60, tag="bh")
    t = r["text"]
    plinks = sorted(set(re.findall(r'href="(/p/[^"#?]+)', t)))
    alts = re.findall(r'<link[^>]+rel="alternate"[^>]*>', t)
    print("==", p, r["status"], len(r["content"]), r["sha"][:12], r["final_url"], "| /p/ links:", len(plinks), "| alts:", alts[:3])
    if p in ("/robots.txt", "/rss", "/feed", "/rss.xml", "/sitemap.xml"):
        print(t[:600])
    time.sleep(0.8)
