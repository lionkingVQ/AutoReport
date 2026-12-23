"""v07: soi cau truc trang beehiiv (home) de tim du lieu/endpoint cong khai khac: script JSON, link, meta, remix/next data."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

r = vlib.fetch("https://didiplums.beehiiv.com/", label="v07_home", ua="chrome126", tag="home2")
t = r["text"]
print("len", len(t))
heads = re.findall(r"<(meta|link)\b([^>]*)>", t[:20000], re.I)
for tag, attrs in heads[:60]:
    print(tag, attrs[:200])
scripts = re.findall(r"<script\b([^>]*)>(.*?)</script>", t, re.S | re.I)
print("n scripts", len(scripts))
for attrs, body in scripts[:40]:
    print("SCRIPT", attrs[:140], "| body_len", len(body), "|", body[:140].replace("\n", " "))
for kw in ("__remixContext", "__NEXT_DATA__", "created_at", "publish_date", "sitemap", "/p/", "feeds", "api/", "graphql"):
    print(kw, len(re.findall(re.escape(kw), t)))
