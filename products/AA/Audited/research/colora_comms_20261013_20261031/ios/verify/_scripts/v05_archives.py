"""V05 — ĐƯỜNG MỚI cho mục "blocked: lịch sử trang store (bản lưu)": Wayback CDX (nhiều biến thể URL, có from/to) + Common Crawl index.
usage: python -I -X utf8 v05_archives.py
Ghi <verify>/v05_archives_results.json  (mỗi truy vấn: URL, http, bytes, lỗi nguyên văn, head)
"""
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

APP = V.APP
URLS_EXACT = [
    f"apps.apple.com/us/app/colora-adult-coloring-book/id{APP}",
    f"apps.apple.com/us/app/id{APP}",
    f"apps.apple.com/us/app/colora-coloring-community/id{APP}",
    f"apps.apple.com/app/colora-coloring-community/id{APP}",
    f"apps.apple.com/app/id{APP}",
    f"itunes.apple.com/us/app/id{APP}",
    f"itunes.apple.com/app/id{APP}",
    f"apps.apple.com/gb/app/colora-adult-colouring-book/id{APP}",
    f"apps.apple.com/ca/app/colora-adult-coloring-book/id{APP}",
    f"apps.apple.com/au/app/colora-adult-colouring-book/id{APP}",
    f"apps.apple.com/us/app/colora-adult-coloring-book/id{APP}?see-all=reviews&platform=iphone",
]
URLS_PREFIX = [
    "apps.apple.com/us/app/colora",
    "apps.apple.com/app/colora",
    "apps.apple.com/us/developer/ume-labs",
    "itunes.apple.com/lookup?id=" + APP,
]
RESULTS = []


def rec(kind, url, st, b, note=""):
    head = b[:600].decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b)[:600]
    RESULTS.append({"kind": kind, "url": url, "http": st, "bytes": len(b), "head": head, "note": note, "utc": V.utcnow()})
    print(kind, st, len(b), url[:120], "|", head[:140].replace("\n", " "), flush=True)


def main():
    # 1) Wayback CDX — chính xác + tiền tố, có from/to quanh cửa sổ
    for u in URLS_EXACT:
        q = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(u, safe="") +
             "&output=json&from=20260301&fl=timestamp,statuscode,mimetype,digest,length&limit=200")
        st, b = V.get(q, "en-US", tries=2, timeout=60)
        rec("wayback_cdx_exact", q, st, b)
        time.sleep(3)
    for u in URLS_PREFIX:
        q = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(u, safe="") +
             "&matchType=prefix&output=json&from=20260301&fl=timestamp,original,statuscode,digest&limit=100")
        st, b = V.get(q, "en-US", tries=2, timeout=90)
        rec("wayback_cdx_prefix", q, st, b)
        time.sleep(4)
    # 2) Wayback availability API (mốc 2026-10-20 và 2026-10-31)
    for ts in ("20261015", "20261020", "20261031"):
        for u in (f"https://apps.apple.com/us/app/colora-adult-coloring-book/id{APP}", f"https://apps.apple.com/us/app/id{APP}"):
            q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(u, safe="") + "&timestamp=" + ts
            st, b = V.get(q, "en-US", tries=2, timeout=60)
            rec("wayback_available", q, st, b)
            time.sleep(3)
    # 3) Common Crawl index — các đợt bò 2026
    st, b = V.get("https://index.commoncrawl.org/collinfo.json", "en-US", tries=2, timeout=60)
    rec("cc_collinfo", "https://index.commoncrawl.org/collinfo.json", st, b[:300] if b else b)
    crawls = []
    try:
        j = json.loads(b.decode("utf-8"))
        crawls = [c["id"] for c in j if c["id"].startswith("CC-MAIN-2026")][:8]
    except Exception as e:  # noqa: BLE001
        print("collinfo parse err", repr(e))
    print("crawls:", crawls)
    for cid in crawls:
        for u in (f"apps.apple.com/us/app/colora-adult-coloring-book/id{APP}", f"apps.apple.com/us/app/id{APP}",
                  f"apps.apple.com/app/colora-coloring-community/id{APP}"):
            q = f"https://index.commoncrawl.org/{cid}-index?url=" + urllib.parse.quote(u, safe="") + "&output=json&limit=20"
            st, b = V.get(q, "en-US", tries=2, timeout=90)
            rec("cc_index_exact", q, st, b)
            time.sleep(2.5)
        q = f"https://index.commoncrawl.org/{cid}-index?url=" + urllib.parse.quote("apps.apple.com/us/app/colora", safe="") + "&matchType=prefix&output=json&limit=20"
        st, b = V.get(q, "en-US", tries=2, timeout=90)
        rec("cc_index_prefix", q, st, b)
        time.sleep(2.5)
    (V.VERIFY / "v05_archives_results.json").write_text(json.dumps(RESULTS, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
