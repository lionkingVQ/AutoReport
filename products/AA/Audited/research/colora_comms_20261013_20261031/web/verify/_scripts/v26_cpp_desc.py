"""v26: tim doan mo ta (description / promotional text) trong trang App Store default vs CPP (JSON-LD, meta, serialized data)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {}
for k in ("default", "cpp"):
    f = next((vlib.RAW / "site").glob(f"apps.apple.com_us_app_colora-adult-coloring-book_id6755427681*__{k}__200.htm"))
    t = f.read_text(encoding="utf-8", errors="replace")
    info = {"file": f.name, "len": len(t)}
    for kw in ("creative time", "7-day", "7 day", "free trial", "Drawn by real artists", "social app for color lovers", "never generated", "Premium"):
        idx = [m.start() for m in re.finditer(re.escape(kw), t, re.I)]
        info[kw] = len(idx)
        if idx:
            i = idx[0]
            info[kw + "_ctx"] = re.sub(r"\s+", " ", t[max(0, i - 160): i + 260])
    for tag in ("og:description", "description"):
        m = re.search(rf'(?:property|name)="{tag}" content="([^"]*)"', t)
        info["meta_" + tag] = m.group(1)[:300] if m else None
    ld = re.findall(r'<script name="schema:software-application" type="application/ld\+json">(.*?)</script>', t, re.S)
    if not ld:
        ld = re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', t, re.S)
    info["n_ld"] = len(ld)
    if ld:
        try:
            j = json.loads(ld[0])
            info["ld_description"] = (j.get("description") or "")[:400]
            info["ld_screenshots"] = len(j.get("screenshot", [])) if isinstance(j.get("screenshot"), list) else None
            info["ld_keys"] = sorted(j.keys())
        except Exception as e:  # noqa: BLE001
            info["ld_err"] = str(e)[:100]
    res[k] = info
    print("==", k)
    for kk, v in info.items():
        if kk.endswith("_ctx") or kk in ("ld_description", "meta_og:description", "meta_description", "ld_screenshots", "n_ld"):
            print("  ", kk, ":", str(v)[:420])
(vlib.VERIFY / "v26_cpp_desc.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
