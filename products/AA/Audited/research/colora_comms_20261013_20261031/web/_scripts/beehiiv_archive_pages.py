"""Duyet cac trang phan trang cua archive ban tin (page 1..6) + /posts, doi chieu voi sitemap (54 bai)."""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

B = "https://didiplums.beehiiv.com"
seen = {}
for pg in range(1, 7):
    r = W.fetch(f"{B}/?page={pg}", label="beehiiv-archive-page", ua="chrome", timeout=60, tag=f"pg{pg}")
    t = r["text"]
    links = []
    for l in re.findall(r'href="(/p/[^"#?]+)"', t):
        if l not in links:
            links.append(l)
    created = re.findall(r'"created_at"\s*:\s*"([^"]+)"', t)
    print(f"page {pg}: status {r['status']}, final {r['final_url']}, {len(links)} posts, created_at range:",
          (min(created), max(created)) if created else None)
    for l, c in zip(links, created):
        seen.setdefault(l, c)
    time.sleep(0.8)
print("unique posts across pages:", len(seen))
latest = sorted(seen.items(), key=lambda x: x[1], reverse=True)[:5]
print("latest 5:", latest)
# /posts
r = W.fetch(f"{B}/posts", label="beehiiv-posts-page", ua="chrome", timeout=60, tag="posts")
t = r["text"]
print("/posts:", r["status"], len(t), re.findall(r'"created_at"\s*:\s*"([^"]+)"', t)[:5])
(W.WEB / "beehiiv_archive_pages.json").write_text(json.dumps(seen, ensure_ascii=False, indent=1), encoding="utf-8")
