"""HEAD cac tai nguyen tinh cua getcolora.com / cdn.getcolora.com de tim Last-Modified / ETag (moc cap nhat tai nguyen)."""
import json
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

URLS = [
    "https://getcolora.com/brand/app-icon.png", "https://getcolora.com/assets/colora-splash.png", "https://getcolora.com/assets/colora-intro.mp4",
    "https://getcolora.com/assets/colora-header-logo.png", "https://getcolora.com/brand/colora-wordmark.png", "https://getcolora.com/favicon.ico",
    "https://cdn.getcolora.com/site/intro/colora-intro-alpha-v1.mov", "https://cdn.getcolora.com/site/intro/colora-intro-alpha-v1.webm",
    "https://getcolora.com/og/u/colora.png", "https://getcolora.com/og/u/didiplums.png",
]
out = {}
for u in URLS:
    try:
        r = requests.get(u, headers={"User-Agent": W.UAS["chrome"], "Range": "bytes=0-0"}, timeout=40)
        h = {k: r.headers.get(k, "") for k in ("Last-Modified", "ETag", "Content-Length", "Content-Range", "Content-Type", "Cache-Control", "Age", "CF-Cache-Status", "Date")}
        out[u] = {"status": r.status_code, **h}
        print(r.status_code, u, "| LM:", h["Last-Modified"] or "-", "| ETag:", h["ETag"] or "-", "| len:", h["Content-Range"] or h["Content-Length"], "|", h["Content-Type"])
    except Exception as e:  # noqa: BLE001
        out[u] = {"error": f"{type(e).__name__}: {e}"}
        print("ERR", u, out[u]["error"][:120])
    time.sleep(0.5)
(W.WEB / "asset_headers.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
