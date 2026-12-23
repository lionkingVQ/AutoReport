"""Doc danh sach in-app purchase tren trang App Store US (da luu) de doi chieu ten goi chu de voi ten sach cua Didi Plums.
Chi doc file da luu; khong goi mang. Chay: python -X utf8 -I appstore_iap_peek.py
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

p = next((W.RAW / "site").glob("apps.apple.com_us_app_id6755427681__chrome__as__200.*"))
t = p.read_text(encoding="utf-8", errors="replace")
print("file", p.name, len(t))
m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
print("serialized-server-data:", bool(m))
if m:
    data = json.loads(m.group(1))
    s = json.dumps(data, ensure_ascii=False)
    for kw in ("Fluffy Times", "Spooky Nights", "Premium Annual"):
        for mm in list(re.finditer(re.escape(kw), s))[:2]:
            a = max(0, mm.start() - 250)
            print("---", kw, ":", s[a:mm.end() + 350])

    # tim danh sach in-app purchases: nhom cac chuoi 'title' & 'price' gan nhau
    def walk(o, path=""):
        if isinstance(o, dict):
            if o.get("$kind") == "InAppPurchase" or "inAppPurchase" in str(o.get("$kind", "")):
                yield path, o
            for k, v in o.items():
                yield from walk(v, path + "/" + k)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                yield from walk(v, path + f"[{i}]")
    found = list(walk(data))
    print("IAP nodes by $kind:", len(found))
    # fallback: tim 'Premium Annual' roi in node cha
    def find_parent(o, kw):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and kw in v:
                    return o
                r = find_parent(v, kw)
                if r is not None:
                    return r
        elif isinstance(o, list):
            for v in o:
                r = find_parent(v, kw)
                if r is not None:
                    return r
        return None
    par = find_parent(data, "Premium Annual")
    print("parent of 'Premium Annual':", json.dumps(par, ensure_ascii=False)[:600] if par else None)
