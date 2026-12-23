"""Vòng thử lại lần 2 cho đánh giá có chữ App Store (RSS công khai) — feed trả rỗng thất thường nên cần nhiều lần thử.
Khác fetch_reviews_robust.py: nhiều lần thử hơn, thêm biến thể '?urlDesc=/' (dạng chính tắc feed tự trả trong link first/next),
chạy song song theo cửa hàng (4 luồng, mỗi cửa hàng tuần tự cách ~2 giây), thu tối đa 2 phản hồi có dữ liệu mỗi cửa hàng.
Tên/URL tác giả bị lược ngay khi ghi.

usage: python -I -X utf8 fetch_reviews_retry.py [cc cc ...]
"""
import csv
import datetime as dt
import json
import sys
import threading
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS_DIR = HERE.parent
AA = HERE.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
OUT_DIR = MEDIA / "reviews" / "robust"
ATTEMPTS = IOS_DIR / "reviews_attempts_20261103.csv"
APP = "6755427681"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")
NS = {"a": "http://www.w3.org/2005/Atom", "im": "http://itunes.apple.com/rss"}
LOCK = threading.Lock()


def utc():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def url_for(cc, v):
    base = f"https://itunes.apple.com/{cc}/rss/customerreviews"
    return {
        "xml_nopage": f"{base}/id={APP}/sortby=mostrecent/xml",
        "json_nopage": f"{base}/id={APP}/sortby=mostrecent/json",
        "xml_page1_urldesc": f"{base}/page=1/id={APP}/sortby=mostrecent/xml?urlDesc=/",
        "json_page1_urldesc": f"{base}/page=1/id={APP}/sortby=mostrecent/json?urlDesc=/",
        "xml_page1": f"{base}/page=1/id={APP}/sortby=mostrecent/xml",
        "json_page1": f"{base}/page=1/id={APP}/sortby=mostrecent/json",
    }[v]


VARIANTS = ["xml_nopage", "json_nopage", "xml_page1_urldesc", "json_page1_urldesc", "xml_page1", "json_page1"]


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa: BLE001
        return f"ERR:{e!r}"[:100], b""


def parse(v, body):
    txt = body.decode("utf-8", "replace")
    out = []
    if v.startswith("json"):
        try:
            j = json.loads(txt)
        except Exception:
            return None
        ent = (j.get("feed") or {}).get("entry") or []
        if isinstance(ent, dict):
            ent = [ent]
        for e in ent:
            if "im:rating" not in e:
                continue
            lab = lambda k: ((e.get(k) or {}).get("label") or "")  # noqa: E731
            out.append({"review_id": lab("id"), "updated_label": lab("updated"), "rating": lab("im:rating"),
                        "version": lab("im:version"), "title": lab("title"), "content": lab("content")})
        return out
    try:
        root = ET.fromstring(txt)
    except Exception:
        return None
    for e in root.findall("a:entry", NS):
        if e.find("im:rating", NS) is None:
            continue
        g = lambda p: (e.find(p, NS).text if e.find(p, NS) is not None else "") or ""  # noqa: E731
        out.append({"review_id": g("a:id"), "updated_label": g("a:updated"), "rating": g("im:rating"),
                    "version": g("im:version"), "title": g("a:title"), "content": g("a:content")})
    return out


def log_row(w, fh, row):
    with LOCK:
        w.writerow(row)
        fh.flush()


def work(cc, n_rate, max_try, w, fh, want=2):
    got = 0
    for i in range(max_try):
        v = VARIANTS[i % len(VARIANTS)]
        url = url_for(cc, v)
        st, body = fetch(url)
        ents = parse(v, body) if st == 200 else None
        n = len(ents) if ents is not None else -1
        log_row(w, fh, [utc(), cc, f"R2-{i+1}", v, st, len(body), n, n_rate, url])
        if ents:
            got += 1
            with LOCK:
                (OUT_DIR / f"retry_{cc}_{got}.json").write_text(
                    json.dumps({"storefront": cc, "variant": v, "fetched_utc": utc(), "entries": ents},
                               ensure_ascii=False, indent=1), encoding="utf-8")
                print(cc, "CÓ DỮ LIỆU lần", i + 1, v, "entries", n, flush=True)
            if got >= want:
                break
        time.sleep(2.0)
    if got == 0:
        with LOCK:
            print(cc, "vẫn rỗng sau", max_try, "lần", flush=True)
    return cc, got


def main(argv):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    counts = {}
    for p in sorted((MEDIA / "lookup").glob("lookup_??.json")):
        cc = p.stem.split("_")[1]
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        rs = j.get("results") or []
        if rs:
            counts[cc] = int(rs[0].get("userRatingCount") or 0)
    ccs = argv or sorted(counts, key=lambda c: -counts[c])
    new = not ATTEMPTS.exists()
    fh = ATTEMPTS.open("a", encoding="utf-8-sig", newline="")
    w = csv.writer(fh)
    if new:
        w.writerow(["utc", "storefront", "attempt", "variant", "http", "bytes", "entries", "lookup_rating_count", "url"])
    jobs = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for cc in ccs:
            n_rate = counts.get(cc, 0)
            max_try = 36 if n_rate >= 5 else (18 if n_rate >= 1 else 4)
            jobs.append(ex.submit(work, cc, n_rate, max_try, w, fh))
        res = [j.result() for j in jobs]
    fh.close()
    print("TỔNG:", res)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1:])
