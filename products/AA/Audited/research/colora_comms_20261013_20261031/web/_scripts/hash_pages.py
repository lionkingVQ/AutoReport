"""Bam (sha256 day du) cac trang cua getcolora.com + kiem tra on dinh (tai 2 lan) + header Last-Modified/ETag/Cache-Control.
Chay: python -X utf8 -I hash_pages.py  -> web/page_hashes.json
"""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

BASE = "https://getcolora.com"
PAGES = ["/", "/support", "/legal/privacy", "/legal/terms", "/legal/cookies", "/legal/dmca", "/app/login", "/robots.txt",
         "/ads.txt", "/app-ads.txt", "/.well-known/apple-app-site-association", "/.well-known/assetlinks.json"]
out = {"collected_utc": W.now_utc(), "pages": {}}
for p in PAGES:
    recs = []
    for i in range(2):
        r = W.fetch(BASE + p, label=f"hash-{i}", ua="chrome", timeout=45, tag=f"h{i}", save=(i == 0))
        recs.append(r)
        time.sleep(4 if i == 0 else 1)
    a, b = recs
    txt = W.html_text(a["text"]) if "html" in a["headers"].get("Content-Type", "") else a["text"]
    last = re.findall(r"(?:Last updated|Effective date)\s*:?\s*([A-Z][a-z]+ \d{1,2}, \d{4})", txt)
    out["pages"][p] = {
        "status": a["status"], "bytes": len(a["content"]), "sha256": a["sha"], "sha256_text": hashlib.sha256(txt.encode("utf-8")).hexdigest(),
        "stable_between_2_fetches": a["sha"] == b["sha"], "sha2": b["sha"][:16],
        "last_modified": a["headers"].get("Last-Modified", ""), "etag": a["headers"].get("ETag", ""),
        "cache_control": a["headers"].get("Cache-Control", ""), "date_hdr": a["headers"].get("Date", ""),
        "doc_dates": last, "final_url": a["final_url"], "saved": a["saved"],
    }
    print(p, a["status"], len(a["content"]), a["sha"][:16], "stable:", a["sha"] == b["sha"], "| LM:", a["headers"].get("Last-Modified", "-"),
          "| ETag:", a["headers"].get("ETag", "-"), "| CC:", a["headers"].get("Cache-Control", "-"), "| dates:", last)
(W.WEB / "page_hashes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
