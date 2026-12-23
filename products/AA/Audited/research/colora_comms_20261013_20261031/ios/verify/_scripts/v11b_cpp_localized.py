"""V11b — kiểm CPP (?ppid=3459465c-...) có được phục vụ ở các cửa hàng khác không (GB, CA, DE, FR, ES) và dòng quảng bá bản địa hoá.
usage: python -I -X utf8 v11b_cpp_localized.py   → <verify>/v11b_cpp_localized_check.json
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

PPID = "3459465c-c00e-4233-88e8-c56a79ecfc96"
SLUG = {"gb": ("colora-adult-colouring-book", "en-GB"), "ca": ("colora-adult-coloring-book", "en-CA"), "de": ("colora-ausmalbilder-malen", "de-DE"),
        "fr": ("colora-coloriage-adulte", "fr-FR"), "es": ("colora-libro-para-colorear", "es-ES")}
out = {"utc": V.utcnow(), "ppid": PPID, "stores": {}}
for cc, (slug, lang) in SLUG.items():
    st, b = V.get(f"https://apps.apple.com/{cc}/app/{slug}/id{V.APP}?ppid={PPID}", lang, accept="text/html")
    page = V.parse_page(b.decode("utf-8", "replace"))
    if not page:
        out["stores"][cc] = {"http": st, "page": False}
        continue
    sm = page["shelfMapping"]
    desc = ((sm.get("description") or {}).get("items") or [{}])[0].get("paragraph", {}).get("text", "")
    out["stores"][cc] = {"http": st, "promo_cpp": desc.split("\n\n")[0], "n_phone": len((sm.get("product_media_phone_") or {}).get("items", [])),
                         "n_pad": len((sm.get("product_media_pad_") or {}).get("items", []))}
    time.sleep(1.5)
(V.VERIFY / "v11b_cpp_localized_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out["stores"].items():
    print(k, v.get("http"), v.get("n_phone"), v.get("n_pad"), (v.get("promo_cpp") or "")[:100])
