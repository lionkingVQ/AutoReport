"""Kéo đánh giá có chữ App Store (RSS công khai) có THỬ LẠI — vì feed trả rỗng thất thường (HTTP 200 + feed rỗng ~850 byte
dù app có đánh giá; cùng URL lúc rỗng lúc có dữ liệu; app đối chứng cũng bị). Script repo store_reviews_rss_pull.py coi
"feed rỗng" = "0 đánh giá" nên sổ index ngày 03/11 báo 0 ở mọi nước.

Với mỗi cửa hàng (có app): thử xen kẽ 4 biến thể (json không page, xml không page, json page=1, xml page=1),
dừng khi feed có >= 1 entry; ghi mọi lần thử vào reviews_attempts_20261103.csv.
Tên/URL tác giả bị LƯỢC ngay khi ghi (không bao giờ lưu).

usage: python -I -X utf8 fetch_reviews_robust.py [cc cc ...]
"""
import csv
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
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


def utc():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def url_for(cc, variant):
    if variant == "json_nopage":
        return f"https://itunes.apple.com/{cc}/rss/customerreviews/id={APP}/sortby=mostrecent/json"
    if variant == "xml_nopage":
        return f"https://itunes.apple.com/{cc}/rss/customerreviews/id={APP}/sortby=mostrecent/xml"
    if variant == "json_page1":
        return f"https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={APP}/sortby=mostrecent/json"
    if variant == "xml_page1":
        return f"https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={APP}/sortby=mostrecent/xml"
    raise ValueError(variant)


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa: BLE001
        return f"ERR:{e!r}"[:100], b""


def parse(variant, body):
    """-> list[dict] (không có tên tác giả)"""
    out = []
    txt = body.decode("utf-8", "replace")
    if variant.startswith("json"):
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
            out.append({
                "review_id": lab("id"), "updated_label": lab("updated"),
                "rating": lab("im:rating"), "version": lab("im:version"),
                "title": lab("title"), "content": lab("content"),
            })
        return out
    try:
        root = ET.fromstring(txt)
    except Exception:
        return None
    for e in root.findall("a:entry", NS):
        if e.find("im:rating", NS) is None:
            continue
        g = lambda path: (e.find(path, NS).text if e.find(path, NS) is not None else "") or ""  # noqa: E731
        out.append({
            "review_id": g("a:id"), "updated_label": g("a:updated"),
            "rating": g("im:rating"), "version": g("im:version"),
            "title": g("a:title"), "content": g("a:content"),
        })
    return out


def main(argv):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # cửa hàng có app + số đánh giá theo lookup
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
    variants = ["json_nopage", "xml_nopage", "json_page1", "xml_page1"]
    new = not ATTEMPTS.exists()
    fh = ATTEMPTS.open("a", encoding="utf-8-sig", newline="")
    w = csv.writer(fh)
    if new:
        w.writerow(["utc", "storefront", "attempt", "variant", "http", "bytes", "entries", "lookup_rating_count", "url"])
    for cc in ccs:
        n_rate = counts.get(cc, 0)
        max_try = 8 if n_rate >= 5 else (5 if n_rate >= 1 else 2)
        got = None
        for i in range(max_try):
            v = variants[i % 4]
            url = url_for(cc, v)
            st, body = fetch(url)
            ents = parse(v, body) if st == 200 else None
            n = len(ents) if ents is not None else -1
            w.writerow([utc(), cc, i + 1, v, st, len(body), n, n_rate, url])
            fh.flush()
            print(cc, i + 1, v, st, len(body), "entries", n, flush=True)
            if ents:
                got = (v, ents)
                break
            time.sleep(3.0)
        if got:
            v, ents = got
            (OUT_DIR / f"robust_{cc}.json").write_text(
                json.dumps({"storefront": cc, "variant": v, "fetched_utc": utc(), "entries": ents},
                           ensure_ascii=False, indent=1), encoding="utf-8")
        else:
            print(cc, "RỖNG sau", max_try, "lần", flush=True)
        time.sleep(1.5)
    fh.close()


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1:])
