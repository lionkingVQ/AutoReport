"""Reddit qua Arctic Shift: (1) subreddit khop CHINH XAC colora/coloraapp/getcolora/colora_app; (2) cac bai cua tai khoan nguoi sang lap
didiplums (khong lay username nguoi dung thuong). Chay: python -X utf8 -I reddit_archive_parse.py
"""
import datetime as dt
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
BASE = "https://arctic-shift.photon-reddit.com/api"
for name in ("colora", "coloraapp", "getcolora", "colora_app", "ColoraApp"):
    r = W.fetch(f"{BASE}/subreddits/search?subreddit={name}&limit=5", label="reddit-archive-exact", ua=UA, timeout=90,
                tag=f"sub_{name}", headers={"Accept": "application/json"}, save=False)
    try:
        d = json.loads(r["text"])["data"]
    except Exception:
        d = None
    print(f"exact r/{name}: HTTP {r['status']} ->", (len(d) if d is not None else r["text"][:120]),
          [(s.get("display_name"), s.get("subscribers"), s.get("created_utc")) for s in (d or [])][:3])
    time.sleep(3)

r = W.fetch(f"{BASE}/posts/search?author=didiplums&limit=100&sort=desc", label="reddit-archive-didi", ua=UA, timeout=90,
            tag="didiposts", headers={"Accept": "application/json"}, save=False)
d = json.loads(r["text"])["data"]
print("didiplums posts:", len(d))
for p in d[:40]:
    print("  ", dt.datetime.fromtimestamp(p["created_utc"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "| r/" + str(p.get("subreddit")), "|",
          (p.get("title") or "")[:100].replace("\n", " "), "| score", p.get("score"), "| com", p.get("num_comments"))
if d:
    print("newest:", max(p["created_utc"] for p in d), dt.datetime.fromtimestamp(max(p["created_utc"] for p in d), dt.timezone.utc))
