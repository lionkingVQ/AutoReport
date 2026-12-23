"""In dau mo ta (description) cua trang App Store mac dinh va CPP (ppid) + luu ra file text de doi chieu."""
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
    return json.loads(m.group(1))["data"][0]["data"]["shelfMapping"]


texts = {}
for tag in ("default", "cpp_nl_20261001"):
    sm = load(tag)
    items = sm["description"]["items"]
    parts = []
    for it in items:
        para = it.get("paragraph") or {}
        parts.append(para.get("text", ""))
    texts[tag] = "\n".join(parts)
    (W.PAGES / f"appstore_description_{tag}.txt").write_text(texts[tag], encoding="utf-8")
    print("=====", tag, len(texts[tag]))
    print(texts[tag][:900])
import difflib
print("===== unified diff (first 40 lines)")
for i, ln in enumerate(difflib.unified_diff(texts["default"].splitlines(), texts["cpp_nl_20261001"].splitlines(), "default", "cpp", lineterm="", n=0)):
    if i > 40:
        break
    print(ln[:260])
