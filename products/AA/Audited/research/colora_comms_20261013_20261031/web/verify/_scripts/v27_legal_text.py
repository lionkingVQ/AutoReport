"""v27: trich ngay tu khai + tu khoa tu cac trang getcolora.com da tai lai (legal/support/landing) de doi chieu web-14/16/21/22/28."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {"read_utc": vlib.now_utc(), "pages": {}}
for name in ("legal_privacy", "legal_terms", "legal_cookies", "legal_dmca"):
    f = next((vlib.RAW / "site").glob(f"getcolora.com_{name}__chrome126__rh__200.htm"))
    txt = vlib.html_text(f.read_text(encoding="utf-8", errors="replace"))
    flat = re.sub(r"\s+", " ", txt)
    info = {"effective": re.findall(r"Effective date:?\s*([A-Z][a-z]+ \d{1,2}, \d{4})", flat), "last_updated": re.findall(r"Last updated:?\s*([A-Z][a-z]+ \d{1,2}, \d{4})", flat)}
    for kw in ("AppsFlyer", "RevenueCat", "Audience Network", "AdMob", "OpenAI", "iOS app", "Premium", "DMCA-", "Meta"):
        info[kw] = len(re.findall(re.escape(kw), flat))
    m = re.search(r"In-app purchases are currently available only in the iOS app", flat)
    info["iap_ios_only_sentence"] = bool(m)
    res["pages"][name] = info
    print(name, info["effective"], info["last_updated"], {k: v for k, v in info.items() if isinstance(v, int) and v})
for name in ("", "support"):
    p = f"getcolora.com_{name}" if name else "getcolora.com"
    cand = list((vlib.RAW / "site").glob(f"{p}__chrome126__rh__200.htm"))
    if not cand:
        continue
    flat = re.sub(r"\s+", " ", vlib.html_text(cand[0].read_text(encoding="utf-8", errors="replace")))
    res["pages"][name or "home"] = {"text": flat[:900]}
    print(name or "home", "|", flat[:300])
(vlib.VERIFY / "v27_legal_text.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
