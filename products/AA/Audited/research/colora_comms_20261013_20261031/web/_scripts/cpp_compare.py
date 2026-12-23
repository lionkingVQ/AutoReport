"""So sanh trang App Store mac dinh va trang CPP (ppid) ma ban tin 01/10 tro toi: tieu de, phu de, mo ta, anh chup man hinh.
Chay: python -X utf8 -I cpp_compare.py -> web/cpp_compare.json
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

PPID = "3459465c-c00e-4233-88e8-c56a79ecfc96"
URLS = {
    "default": "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681",
    "cpp_nl_20261001": f"https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681?ppid={PPID}",
}
res = {}
for key, u in URLS.items():
    r = W.fetch(u, label=f"cpp-{key}", ua="chrome", timeout=60, tag=f"cpp_{key}")
    t = r["text"]
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
    rec = {"url": u, "status": r["status"], "bytes": len(t), "saved": r["saved"]}
    if m:
        data = json.loads(m.group(1))
        s = json.dumps(data, ensure_ascii=False)
        rec["subtitle"] = re.findall(r'"subtitle"\s*:\s*"([^"]+)"', s)[:3]
        rec["promo"] = re.findall(r'"promotionalText"\s*:\s*"([^"]{0,300})', s)[:2]
        shots = sorted(set(re.findall(r'https://is\d-ssl\.mzstatic\.com/image/thumb/[^"\s]+?/(?:\d+x\d+)\w*\.(?:jpg|png|webp)', s)))
        rec["mzstatic_n"] = len(shots)
        # lay phan duong dan co dinh (hash) cua tung anh de so sanh
        keys = sorted(set(re.findall(r"image/thumb/(PurpleSource[^/]*/[^/]+/[^/]+/[^/]+/[^/]+)", s)))
        rec["purple_source_hashes"] = keys
        rec["description_head"] = (re.findall(r'"description"\s*:\s*"([^"]{0,400})', s) or [""])[0]
        rec["title"] = re.findall(r"<title>(.*?)</title>", t, re.S)[:1]
    res[key] = rec
    print(key, r["status"], len(t), rec.get("title"), "| subtitle:", rec.get("subtitle"), "| promo:", rec.get("promo"), "| n imgs:", rec.get("mzstatic_n"), "| ps hashes:", len(rec.get("purple_source_hashes", [])))
    time.sleep(1.5)
a = set(res["default"].get("purple_source_hashes", []))
b = set(res["cpp_nl_20261001"].get("purple_source_hashes", []))
print("shared screenshot sources:", len(a & b), "| only default:", len(a - b), "| only cpp:", len(b - a))
res["diff"] = {"shared": len(a & b), "only_default": sorted(a - b), "only_cpp": sorted(b - a)}
(W.WEB / "cpp_compare.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
