"""V5 (kiểm chứng độc lập, kênh Google Play): dò bản lưu của trang Play Colora bằng các đường MÀ AGENT THU THẬP CHƯA DÙNG:
  - Wayback CDX với nhiều thứ tự tham số URL (hl/gl/id đảo chỗ), trang datasafety, trang developer (Ume+Labs / Ume%20Labs), host cũ market.android.com,
    kiểu slug /details/<Tên>?id=..., ở cả giao thức http/https; lọc theo "getcolora" thay vì chỉ khớp tiền tố
  - Wayback timemap, Wayback availability (thử lại có giãn cách)
  - Memento TimeTravel (tổng hợp nhiều kho lưu)
  - Common Crawl: lấy danh sách chỉ mục mới (collinfo) và hỏi cả 8 chỉ mục mới nhất, thử lại khi 504
  - archive.ph dạng /<URL> và /search
Chỉ ĐỌC (không "Save Page Now", không ghi lên dịch vụ ngoài). Ghi: verify/v5_archive_probe.json
usage: python -I -X utf8 v5_archive_probe.py
"""
import json
import pathlib
import time
import urllib.parse
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
PKG = "app.getcolora.android"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get(url, tries=2, wait=4, timeout=40):
    last = None
    for t in range(tries):
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=timeout, allow_redirects=True)
            last = (r.status_code, r.text[:600].replace("\n", " "), len(r.text), r.url)
            if r.status_code not in (429, 502, 503, 504):
                return last
        except Exception as e:  # noqa: BLE001
            last = ("EXC", f"{type(e).__name__}: {str(e)[:160]}", 0, url)
        time.sleep(wait)
    return last


def cdx(url, match="prefix", extra="", limit=30):
    q = "http://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode(
        {"url": url, "matchType": match, "output": "json", "fl": "timestamp,statuscode,original,mimetype,length", "limit": str(limit)}) + extra
    return q


res = {"probed_at_utc": now(), "checks": []}


def rec(name, url, out):
    status, head, n, final = out
    rows = None
    if isinstance(head, str) and status == 200 and head.startswith("[["):
        try:
            rows = max(len(json.loads(requests.get(url, headers={"User-Agent": UA}, timeout=40).text)) - 1, 0)
        except Exception:  # noqa: BLE001
            rows = None
    res["checks"].append({"name": name, "url": url, "http": status, "bytes": n, "head": head[:300], "cdx_rows": rows})
    print(name, status, n, head[:140], flush=True)


variants = [
    f"play.google.com/store/apps/details?id={PKG}",
    f"play.google.com/store/apps/details?hl=en_US&id={PKG}",
    f"play.google.com/store/apps/details?hl=en&id={PKG}",
    f"play.google.com/store/apps/details?gl=US&hl=en&id={PKG}",
    f"play.google.com/store/apps/details?hl=en_US&gl=US&id={PKG}",
    f"play.google.com/store/apps/datasafety?id={PKG}",
    f"play.google.com/store/apps/developer?id=Ume+Labs",
    f"play.google.com/store/apps/developer?id=Ume%20Labs",
    f"market.android.com/details?id={PKG}",
    f"play.google.com/store/apps/details/Colora_Coloring_Community?id={PKG}",
    f"play.google.com/store/apps/details/Colora?id={PKG}",
    f"play.google.com/store/apps/dev?id=7905836397841384596",
    f"play.google.com/store/search?q=colora",
]
for v in variants:
    rec("cdx_prefix:" + v, cdx(v), get(cdx(v)))
    time.sleep(1.5)
# domain-level, lọc theo getcolora, giới hạn nhỏ
for dom_q in ("getcolora.com/*", "*.getcolora.com/*"):
    u = "http://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode({"url": dom_q, "output": "json", "fl": "timestamp,statuscode,original", "limit": "60", "collapse": "urlkey"})
    rec("cdx_domain:" + dom_q, u, get(u))
    time.sleep(1.5)
# timemap + availability
for u in (f"http://web.archive.org/web/timemap/json?url=play.google.com/store/apps/details?id={PKG}&matchType=prefix&limit=20",
          f"https://archive.org/wayback/available?url=play.google.com/store/apps/details?id={PKG}&timestamp=20261020",
          f"https://archive.org/wayback/available?url=play.google.com/store/apps/details?id={PKG}&timestamp=20261101"):
    rec("wayback_misc", u, get(u, tries=3, wait=8))
    time.sleep(3)
# Memento aggregator
for u in (f"http://timetravel.mementoweb.org/timemap/json/https://play.google.com/store/apps/details?id={PKG}",
          f"http://timetravel.mementoweb.org/api/json/20261020000000/https://play.google.com/store/apps/details?id={PKG}"):
    rec("memento", u, get(u, tries=2, wait=6))
    time.sleep(2)
# Common Crawl
ci = get("https://index.commoncrawl.org/collinfo.json")
res["checks"].append({"name": "cc_collinfo", "http": ci[0], "bytes": ci[2]})
try:
    coll = requests.get("https://index.commoncrawl.org/collinfo.json", headers={"User-Agent": UA}, timeout=40).json()
    ids = [c["id"] for c in coll][:8]
    res["cc_latest_ids"] = ids
    for cid in ids:
        u = f"https://index.commoncrawl.org/{cid}-index?url=play.google.com/store/apps/details?id={PKG}&matchType=prefix&output=json&limit=5"
        rec("cc:" + cid, u, get(u, tries=3, wait=8))
        time.sleep(1.5)
except Exception as e:  # noqa: BLE001
    res["cc_error"] = f"{type(e).__name__}: {str(e)[:200]}"
# archive.ph
for u in (f"https://archive.ph/https://play.google.com/store/apps/details?id={PKG}",
          f"https://archive.ph/search/?q={PKG}"):
    rec("archive_ph", u, get(u, tries=1))
    time.sleep(2)
(VERIFY / "v5_archive_probe.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("done")
