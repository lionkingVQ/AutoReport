"""Trich lien ket ngoai + van ban dau/cuoi cua trang chu, /subscribe, /authors ban tin Didi Plums (beehiiv)."""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

B = "https://didiplums.beehiiv.com"
for path in ["/", "/subscribe", "/authors"]:
    r = W.fetch(B + path, label="beehiiv-home-links", ua="chrome", timeout=60, tag="bh2")
    t = r["text"]
    ext = []
    for L in W.links_of(t, B + path):
        host = re.sub(r"^https?://([^/]+).*", r"\1", L["url"])
        if "beehiiv.com" in host and "didiplums" not in host:
            continue
        if host.endswith("didiplums.beehiiv.com"):
            continue
        ext.append((host, L["url"][:200], L["text"][:60]))
    seen = set()
    print("=====", path, r["status"], len(t))
    for h, u, tx in ext:
        if u in seen:
            continue
        seen.add(u)
        if any(k in h for k in ("instagram", "tiktok", "youtube", "facebook", "pinterest", "twitter", "x.com", "threads", "linktr", "amazon", "etsy", "patreon", "colora", "apple", "google", "ohuhu", "didi", "bright", "discord", "reddit")):
            print("  EXT", h, "|", u, "|", tx)
    txt = W.html_text(t)
    lines = txt.split("\n")
    print("  text lines:", len(lines))
    print("  HEAD:", " | ".join(lines[:25])[:1200])
    print("  TAIL:", " | ".join(lines[-25:])[:1500])
    for m in re.findall(r"rss\.beehiiv\.com[^\"'<> ]*", t)[:5]:
        print("  RSS-ref:", m)
    for m in re.findall(r"[\d,\.]+\s*(?:K|k|M)?\+?\s*(?:subscribers|readers)", t)[:5]:
        print("  count-ref:", m)
    time.sleep(0.8)
