"""v25: kiem lai Custom Product Page (ppid cua ban tin 01/10) vs trang mac dinh tren App Store US: so man hinh (screenshot), doan mo dau mo ta,
promotional text; tai anh CPP de xem. Chi trang cong khai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

BASE = "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681"
PPID = "3459465c-c00e-4233-88e8-c56a79ecfc96"
pages = {"default": BASE, "cpp": BASE + "?ppid=" + PPID}
out = {"read_utc": vlib.now_utc(), "pages": {}}
data = {}
for k, u in pages.items():
    r = vlib.fetch(u, label="v25_" + k, ua="chrome126", tag=k, timeout=60)
    t = r["text"]
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', t, re.S)
    info = {"status": r["status"], "bytes": len(r["content"]), "sha16": r["sha"][:16], "has_ssd": bool(m)}
    if m:
        try:
            data[k] = json.loads(m.group(1))
        except Exception as e:  # noqa: BLE001
            info["ssd_error"] = str(e)[:100]
    out["pages"][k] = info
    print(k, r["status"], len(r["content"]), "ssd:", bool(m))


def walk(o, path="", acc=None):
    acc = acc if acc is not None else []
    if isinstance(o, dict):
        for kk, v in o.items():
            walk(v, f"{path}/{kk}", acc)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]", acc)
    elif isinstance(o, str):
        acc.append((path, o))
    return acc


strs = {k: walk(v) for k, v in data.items()}
for k in strs:
    print("==", k, "n strings", len(strs[k]))
    kws = ["creative time", "7-day free trial", "Drawn by real artists", "social app for color lovers", "promotionalText", "Colora is the"]
    for p, s in strs[k]:
        for kw in kws:
            if kw.lower() in s.lower() and len(s) < 1500:
                print("   ", kw, "|", p[-70:], "|", s[:220].replace("\n", " "))
                break
# screenshot urls
def shots(d):
    urls = []
    for p, s in walk(d):
        if "mzstatic.com" in s and "PurpleSource" in s:
            urls.append(s)
    return urls
for k, d in data.items():
    u = shots(d)
    base_ids = sorted({re.search(r"(PurpleSource\d+/v4/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2})", x).group(1) for x in u if re.search(r"PurpleSource\d+/v4/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}", x)})
    out["pages"][k]["n_purple_urls"] = len(u)
    out["pages"][k]["purple_ids"] = base_ids
    print(k, "mzstatic urls:", len(u), "distinct hashes:", len(base_ids))
(vlib.VERIFY / "v25_cpp_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
