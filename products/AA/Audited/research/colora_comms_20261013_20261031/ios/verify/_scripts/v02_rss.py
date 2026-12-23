"""V02 — kiểm chéo đánh giá có chữ qua RSS customerreviews (nhiều biến thể URL) cho một số cửa hàng.
usage: python -I -X utf8 v02_rss.py us,ca,es,gb ...   (mặc định: us,ca,es,gb,au,nz,de,fr,be,nl)
Lược bỏ <author> ngay khi lưu. Ghi <verify>/v02_rss_entries.csv (không tên người).
"""
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

NS = {"a": "http://www.w3.org/2005/Atom", "im": "http://itunes.apple.com/rss"}
OUT = V.MEDIA / "rss"
OUT.mkdir(parents=True, exist_ok=True)


def parse_xml(b):
    rows = []
    try:
        root = ET.fromstring(b)
    except Exception:  # noqa: BLE001
        return None
    for e in root.findall("a:entry", NS):
        rid = e.findtext("a:id", default="", namespaces=NS)
        rows.append({
            "review_id": rid,
            "rating": e.findtext("im:rating", default="", namespaces=NS),
            "version": e.findtext("im:version", default="", namespaces=NS),
            "updated": e.findtext("a:updated", default="", namespaces=NS),
            "title": e.findtext("a:title", default="", namespaces=NS),
            "content": (e.findtext("a:content", default="", namespaces=NS) or ""),
        })
    return rows


def parse_json(b):
    try:
        j = json.loads(b.decode("utf-8", "replace"))
    except Exception:  # noqa: BLE001
        return None
    ent = (j.get("feed") or {}).get("entry") or []
    if isinstance(ent, dict):
        ent = [ent]
    rows = []
    for e in ent:
        rows.append({
            "review_id": (e.get("id") or {}).get("label", ""),
            "rating": (e.get("im:rating") or {}).get("label", ""),
            "version": (e.get("im:version") or {}).get("label", ""),
            "updated": (e.get("updated") or {}).get("label", ""),
            "title": (e.get("title") or {}).get("label", ""),
            "content": (e.get("content") or {}).get("label", ""),
        })
    return rows


def main(stores):
    out_rows = []
    variants = [
        ("xml_nopage_recent", "https://itunes.apple.com/{cc}/rss/customerreviews/id={app}/sortby=mostrecent/xml"),
        ("xml_nopage_recent_camel", "https://itunes.apple.com/{cc}/rss/customerreviews/id={app}/sortBy=mostRecent/xml"),
        ("json_nopage_recent", "https://itunes.apple.com/{cc}/rss/customerreviews/id={app}/sortby=mostrecent/json"),
        ("xml_page1", "https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={app}/sortby=mostrecent/xml"),
        ("xml_page1_nosort", "https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={app}/xml"),
        ("xml_nopage_cc_param", "https://itunes.apple.com/rss/customerreviews/id={app}/sortby=mostrecent/xml?cc={cc}"),
    ]
    for cc in stores:
        for name, tpl in variants:
            url = tpl.format(cc=cc, app=V.APP)
            st, b = V.get(url, "en-US", tries=1)
            rows = parse_xml(b) if "xml" in name else parse_json(b)
            n = None if rows is None else len(rows)
            print(cc, name, st, len(b), "entries", n)
            if rows:
                for r in rows:
                    r2 = dict(r)
                    r2.update({"storefront": cc, "variant": name, "fetched_utc": V.utcnow()})
                    out_rows.append(r2)
            time.sleep(1.6)
    V.write_csv(V.VERIFY / "v02_rss_entries.csv", out_rows,
                ["storefront", "variant", "fetched_utc", "review_id", "rating", "version", "updated", "title", "content"])
    # tổng hợp độc nhất
    uniq = {}
    for r in out_rows:
        key = (r["storefront"], r["review_id"])
        uniq.setdefault(key, r)
    print("unique entries:", len(uniq))
    for (cc, rid), r in sorted(uniq.items(), key=lambda x: x[1]["updated"], reverse=True):
        print(cc, rid, r["updated"], r["rating"], r["version"], repr(r["title"])[:40])


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    stores = (sys.argv[1].split(",") if len(sys.argv) > 1 else "us,ca,es,gb,au,nz,de,fr,be,nl".split(","))
    main(stores)
