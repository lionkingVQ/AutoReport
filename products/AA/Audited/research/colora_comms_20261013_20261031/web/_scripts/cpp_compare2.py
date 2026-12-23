"""So sanh CHI TIET trang App Store mac dinh va trang CPP (ppid): doc tung 'shelf' trong serialized-server-data, bam JSON tung shelf,
in shelf nao khac nhau + so anh chup man hinh cua CHINH app (khong tinh app goi y). Doc file da luu cua cpp_compare.py."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402


def load(tag):
    p = next((W.RAW / "site").glob(f"apps.apple.com_us_app_colora-adult-coloring-book_id6755427681*cpp_{tag}__200.*"))
    t = p.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
    return p.name, json.loads(m.group(1))


names = {}
datas = {}
for tag in ("default", "cpp_nl_20261001"):
    try:
        names[tag], datas[tag] = load(tag)
    except StopIteration:
        print("missing saved file for", tag)
for tag, d in datas.items():
    print("==", tag, names[tag], "| top type:", type(d).__name__, "| keys:", list(d.keys())[:5] if isinstance(d, dict) else len(d))
    root = d["data"][0]["data"] if isinstance(d, dict) and "data" in d else d
    sm = root.get("shelfMapping", {})
    print("   shelves:", len(sm))
    for k, v in sm.items():
        s = json.dumps(v, ensure_ascii=False, sort_keys=True)
        print("   ", k[:48].ljust(48), hashlib.sha1(s.encode()).hexdigest()[:10], len(s))
    datas[tag] = sm
a, b = datas.get("default", {}), datas.get("cpp_nl_20261001", {})
print("--- shelves with different content:")
for k in sorted(set(a) | set(b)):
    sa = json.dumps(a.get(k), ensure_ascii=False, sort_keys=True)
    sb = json.dumps(b.get(k), ensure_ascii=False, sort_keys=True)
    if sa != sb:
        print("  DIFF", k, len(sa), len(sb))
