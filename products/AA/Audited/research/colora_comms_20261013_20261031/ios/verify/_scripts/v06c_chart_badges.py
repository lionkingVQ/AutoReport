"""V06c — quét huy hiệu hạng (informationRibbon type=chartPosition) trên trang listing của MỌI cửa hàng có app (115).
Huy hiệu này hiện vị trí iPhone Top Free trong thể loại (kể cả > 100, mà RSS top-100 không thấy) — bổ sung giới hạn 'không có trong top-100 ≠ không xếp hạng' của agent thu thập.
usage: python -I -X utf8 v06c_chart_badges.py
Ghi <verify>/v06c_chart_badges_20261103.csv
"""
import csv
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

LANG_BY = {"us": "en-US", "gb": "en-GB", "ca": "en-CA", "au": "en-AU", "nz": "en-NZ", "ie": "en-IE", "de": "de-DE", "at": "de-AT",
           "ch": "de-CH", "fr": "fr-FR", "be": "fr-BE", "es": "es-ES", "mx": "es-MX", "it": "it-IT", "nl": "nl-NL", "se": "sv-SE",
           "fi": "fi-FI", "no": "nb-NO", "dk": "da-DK", "br": "pt-BR", "pt": "pt-PT", "jp": "ja-JP", "kr": "ko-KR"}


def main():
    stores = []
    with (V.VERIFY / "v03_allstores_lookup.csv").open(encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            if str(r.get("resultCount")) == "1":
                stores.append(r["cc"])
    rows = []
    for cc in stores:
        st, pb = V.get(f"https://apps.apple.com/{cc}/app/id{V.APP}", LANG_BY.get(cc, "en-US"), accept="text/html")
        page = V.parse_page(pb.decode("utf-8", "replace"))
        time.sleep(1.1)
        found = []
        if page:
            for it in ((page.get("shelfMapping") or {}).get("informationRibbon") or {}).get("items", []):
                if it.get("type") == "chartPosition" or it.get("key") == "chartPosition":
                    url = json.dumps(it.get("clickAction") or {}, ensure_ascii=False)
                    m = re.search(r'/charts/(\d+)\?chart=([a-z-]+)', url)
                    found.append({"position": (it.get("content") or {}).get("position"), "caption": it.get("caption"),
                                  "genre_id": m.group(1) if m else "", "chart": m.group(2) if m else ""})
        for f in found:
            rows.append({"cc": cc, **f, "fetched_utc": V.utcnow()})
        print(cc, st, found, flush=True)
    V.write_csv(V.VERIFY / "v06c_chart_badges_20261103.csv", rows)
    print("badges:", len(rows), "of", len(stores), "storefronts")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
