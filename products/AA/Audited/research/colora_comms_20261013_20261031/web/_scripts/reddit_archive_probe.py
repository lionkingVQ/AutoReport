"""Kiem tra Reddit qua kho luu tru cong khai Arctic Shift (tien le cua repo: reddit.com tra 403): co subreddit/tai khoan
cua Colora khong. Chay cham, in loi nguyen van. Chay: python -X utf8 -I reddit_archive_probe.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
BASE = "https://arctic-shift.photon-reddit.com/api"
calls = [
    ("subreddits prefix colora", f"{BASE}/subreddits/search?subreddit_prefix=colora&limit=25"),
    ("subreddits prefix getcolora", f"{BASE}/subreddits/search?subreddit_prefix=getcolora&limit=25"),
    ("posts by author Colora_App", f"{BASE}/posts/search?author=Colora_App&limit=10&sort=desc"),
    ("posts by author getcolora", f"{BASE}/posts/search?author=getcolora&limit=10&sort=desc"),
    ("posts by author didiplums", f"{BASE}/posts/search?author=didiplums&limit=10&sort=desc"),
    ("posts by author DidiPlums", f"{BASE}/posts/search?author=DidiPlums&limit=10&sort=desc"),
]
out = []
for label, url in calls:
    r = W.fetch(url, label="reddit-archive", ua=UA, timeout=90, save=False, headers={"Accept": "application/json"})
    rec = {"label": label, "url": url, "status": r["status"], "bytes": len(r["content"]), "error": r["error"], "head": r["text"][:700]}
    out.append(rec)
    print(label, "->", r["status"], len(r["content"]), r["error"][:100], "|", r["text"][:500].replace("\n", " "))
    time.sleep(3.0)
(W.WEB / "reddit_archive_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
