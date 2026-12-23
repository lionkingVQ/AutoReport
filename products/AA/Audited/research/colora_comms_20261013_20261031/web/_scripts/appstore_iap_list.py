"""In day du muc 'In-App Purchases' tren trang App Store US (ban luu 03/11) de doi chieu voi moc 17/10 va ten sach Didi Plums."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

p = next((W.RAW / "site").glob("apps.apple.com_us_app_id6755427681__chrome__as__200.*"))
t = p.read_text(encoding="utf-8", errors="replace")
m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
data = json.loads(m.group(1))


def walk(o):
    if isinstance(o, dict):
        if o.get("title") == "In-App Purchases" and "items" in o:
            yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


seen = []
for node in walk(data):
    items = [(i.get("leadingText"), i.get("trailingText")) for i in node["items"] if i.get("$kind") == "textPair"]
    if items not in seen:
        seen.append(items)
for items in seen:
    print("IAP list (%d):" % len(items))
    for a, b in items:
        print("   ", a, "|", b)
out = {"read_utc": W.now_utc(), "source": "apps.apple.com/us/app/id6755427681 (serialized-server-data, In-App Purchases)", "lists": seen}
(W.WEB / "appstore_iap_list_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
# cac khoi thong tin khac huu ich (Information: Seller, Size, Category, Languages, Age Rating, Price, ...)
def walk2(o):
    if isinstance(o, dict):
        if o.get("$kind") == "Annotation" and "title" in o:
            yield o
        for v in o.values():
            yield from walk2(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk2(v)
seen2 = set()
for a in walk2(data):
    key = a.get("title")
    if key in seen2:
        continue
    seen2.add(key)
    s = a.get("summary")
    its = [(i.get("leadingText"), i.get("trailingText")) for i in a.get("items", []) if i.get("$kind") == "textPair"][:6]
    print("ANN:", key, "|", s, "|", its)
