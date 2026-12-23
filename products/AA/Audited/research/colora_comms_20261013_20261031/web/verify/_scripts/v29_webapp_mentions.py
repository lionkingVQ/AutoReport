"""v29: tim trong Privacy/Terms/Cookies/DMCA/Support (da tai lai) cac cum cho thay web app co truoc cua so: 'web app', 'browser', 'website', 'getcolora.com/app',
'desktop', 'AdSense', 'web version'. Doi chieu ngay 'Last updated' cua tung trang."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {}
for name in ("legal_privacy", "legal_terms", "legal_cookies", "legal_dmca"):
    f = next((vlib.RAW / "site").glob(f"getcolora.com_{name}__chrome126__rh__200.htm"))
    flat = re.sub(r"\s+", " ", vlib.html_text(f.read_text(encoding="utf-8", errors="replace")))
    out = {}
    for kw in (r"web app", r"web version", r"browser", r"getcolora\.com/app", r"desktop", r"AdSense", r"on the web", r"website", r"web and", r"\bweb\b"):
        ms = [m.start() for m in re.finditer(kw, flat, re.I)]
        out[kw] = {"n": len(ms), "ctx": [flat[max(0, i - 110): i + 150] for i in ms[:2]]}
    res[name] = out
    print("==", name)
    for kw, v in out.items():
        if v["n"]:
            print("  ", kw, v["n"], "|", v["ctx"][0][:240])
(vlib.VERIFY / "v29_webapp_mentions.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
