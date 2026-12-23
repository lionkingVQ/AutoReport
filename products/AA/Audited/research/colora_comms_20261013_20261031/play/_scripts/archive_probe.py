"""Dò bản lưu (archive) của trang Google Play Colora: Wayback CDX/availability, Common Crawl index, archive.ph.
Chỉ HTTP GET công khai. Kết quả ghi vào <play>/archive_probe_result.json (đủ để kiểm lại; không chứa khoá).
usage: python -I -X utf8 archive_probe.py
"""
import json
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
PKG = "app.getcolora.android"
PLAY_URL = f"play.google.com/store/apps/details?id={PKG}"


def get(url, timeout=60, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = (e.code, e.read().decode("utf-8", "replace")[:400])
            if e.code in (503, 429, 502, 504):
                time.sleep(4 * (i + 1))
                continue
            return last
        except Exception as e:  # noqa: BLE001
            last = ("ERR", f"{type(e).__name__}: {e}")
            time.sleep(3)
    return last


def q(u):
    return urllib.parse.quote(u, safe="/:?=&")


import sys

out = {"probed_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "checks": []}

if len(sys.argv) > 1 and sys.argv[1] == "slug":
    # Lượt bổ sung: tiền tố theo "slug" tên app trong URL Play (có thể có cả tên cũ và tên mới) + lọc 'getcolora'
    cases = [
        ("slug_prefix_Colora_Coloring_Community", "play.google.com/store/apps/details/Colora_Coloring_Community"),
        ("slug_prefix_Colora_Adult_Coloring_Book", "play.google.com/store/apps/details/Colora_Adult_Coloring_Book"),
        ("slug_prefix_Colora_Coloring", "play.google.com/store/apps/details/Colora_Coloring"),
    ]
    for name, base in cases:
        url = (f"http://web.archive.org/cdx/search/cdx?url={q(base)}&matchType=prefix&output=json"
               f"&fl=timestamp,statuscode,original,digest,length&filter=original:.*getcolora.*&limit=100")
        code, body = get(url)
        rec = {"name": name, "url": url, "http": code, "body_head": body[:800]}
        out["checks"].append(rec)
        print(name, code, body[:200].replace("\n", " "))
        time.sleep(8)
    (PLAY_DIR / "archive_probe_slug_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(0)

# 1) Wayback CDX: tiền tố của URL trang Play (gồm mọi biến thể &hl= &gl=) + trang chủ getcolora.com
cdx_cases = [
    ("wayback_cdx_prefix_play", f"http://web.archive.org/cdx/search/cdx?url={q(PLAY_URL)}&matchType=prefix&output=json&fl=timestamp,statuscode,original,digest,length&limit=100"),
    ("wayback_cdx_exact_play", f"http://web.archive.org/cdx/search/cdx?url={q(PLAY_URL)}&output=json&fl=timestamp,statuscode,original,digest,length&limit=100"),
    ("wayback_cdx_prefix_play_slug", f"http://web.archive.org/cdx/search/cdx?url={q('play.google.com/store/apps/details/Colora')}&matchType=prefix&output=json&fl=timestamp,statuscode,original,digest,length&limit=100"),
    ("wayback_cdx_exact_getcolora_home", "http://web.archive.org/cdx/search/cdx?url=getcolora.com/&output=json&fl=timestamp,statuscode,original,digest,length&limit=100"),
    ("wayback_cdx_prefix_getcolora_home", "http://web.archive.org/cdx/search/cdx?url=getcolora.com&matchType=prefix&output=json&fl=timestamp,statuscode,original,digest,length&limit=100"),
    ("wayback_availability_20261017", f"https://archive.org/wayback/available?url={q(PLAY_URL)}&timestamp=20261017"),
    ("wayback_availability_20261103", f"https://archive.org/wayback/available?url={q(PLAY_URL)}&timestamp=20261103"),
]
for name, url in cdx_cases:
    code, body = get(url)
    rec = {"name": name, "url": url, "http": code, "body_head": body[:1500]}
    try:
        j = json.loads(body)
        if isinstance(j, list):
            rec["rows_excl_header"] = max(0, len(j) - 1) if (j and isinstance(j[0], list) and j[0] and j[0][0] == "timestamp") else len(j)
    except Exception:  # noqa: BLE001
        pass
    out["checks"].append(rec)
    print(name, code, rec.get("rows_excl_header", ""), body[:160].replace("\n", " "))
    time.sleep(2)

# 2) Common Crawl: 3 chỉ mục gần nhất
code, body = get("https://index.commoncrawl.org/collinfo.json")
ids = []
try:
    ids = [x["id"] for x in json.loads(body)[:4]]
except Exception:  # noqa: BLE001
    pass
for cc in ids:
    url = f"https://index.commoncrawl.org/{cc}-index?url={q(PLAY_URL)}&matchType=prefix&output=json&limit=20"
    code, body = get(url)
    rec = {"name": f"commoncrawl_{cc}", "url": url, "http": code, "body_head": body[:600]}
    out["checks"].append(rec)
    print(cc, code, body[:200].replace("\n", " | "))
    time.sleep(2)

# 3) archive.today: "newest" cho URL trang Play
url = f"https://archive.ph/newest/https://{PLAY_URL}"
code, body = get(url, tries=1)
txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S)
txt = re.sub(r"<[^>]+>", " ", txt)
out["checks"].append({"name": "archive_ph_newest", "url": url, "http": code,
                      "text_head": re.sub(r"\s+", " ", txt)[:500]})
print("archive.ph", code, re.sub(r"\s+", " ", txt)[:200])

(PLAY_DIR / "archive_probe_result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
