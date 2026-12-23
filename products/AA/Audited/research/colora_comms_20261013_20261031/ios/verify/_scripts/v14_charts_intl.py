"""V14 — ẢNH CHỤP SAU CỬA SỔ (03/11): hạng của Colora trong bảng Lifestyle iPad/iPhone (Free + Grossing) của 50 cửa hàng mà AppGoblin liệt kê,
để đối chiếu chuỗi hạng T3 của AppGoblin bằng nguồn Apple RSS (T2). Agent thu thập chỉ kéo bảng Mỹ.
usage: python -I -X utf8 v14_charts_intl.py
Ghi <verify>/v14_charts_intl_20261103.csv
"""
import csv
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

FEEDS = [("topfreeipadapplications", "TOP_FREE_IPAD"), ("topgrossingipadapplications", "TOP_GROSSING_IPAD"),
         ("topfreeapplications", "TOP_FREE_IOS"), ("topgrossingapplications", "TOP_GROSSING_IOS")]


def main():
    ag = list(csv.DictReader((V.VERIFY / "v09_appgoblin_ranks_by_country.csv").open(encoding="utf-8-sig")))
    countries = sorted({r["country"].lower() for r in ag})
    print("countries", len(countries))
    out = []
    for cc in countries:
        for feed, label in FEEDS:
            url = f"https://itunes.apple.com/{cc}/rss/{feed}/limit=200/genre=6012/json"
            st, b = V.get(url, "en-US", tries=2)
            rank = None
            n = None
            upd = None
            try:
                j = json.loads(b.decode("utf-8", "replace"))
                ent = (j.get("feed") or {}).get("entry") or []
                n = len(ent)
                upd = ((j.get("feed") or {}).get("updated") or {}).get("label")
                for i, e in enumerate(ent, 1):
                    if (e.get("id", {}).get("attributes", {}) or {}).get("im:id") == V.APP:
                        rank = i
            except Exception:  # noqa: BLE001
                pass
            out.append({"country": cc, "chart": label + ": LIFESTYLE", "apple_rss_rank": rank, "n_rows": n, "feed_updated": upd, "http": st, "fetched_utc": V.utcnow()})
            time.sleep(1.2)
        r = [o for o in out if o["country"] == cc and o["apple_rss_rank"]]
        print(cc, [(o["chart"].split(":")[0], o["apple_rss_rank"]) for o in r], flush=True)
    V.write_csv(V.VERIFY / "v14_charts_intl_20261103.csv", out)
    print("done", len(out))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
