"""V09 — ĐƯỜNG MỚI cho mục "blocked: lịch sử theo ngày của hạng / số đánh giá": AppGoblin (appgoblin.info, tracker bên thứ ba CÔNG KHAI, không đăng nhập;
KHÔNG phải AppTweak/Sensor Tower). Mức tin T3 (ước lượng/chụp của bên thứ ba).
Lấy: (1) lịch sử hạng theo ngày của từng cửa hàng (?country=XX) cho Colora iOS, (2) best_ranks 'tháng này', (3) chuỗi tuần installs/ratings (trang trends).
usage: python -I -X utf8 v09_appgoblin.py
Ghi: <verify>/v09_appgoblin_ranks_by_country.csv, v09_appgoblin_best_ranks.csv, v09_appgoblin_weekly_metrics.csv
"""
import csv
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

BASE = "https://appgoblin.info/apps/" + V.APP
OUTD = V.MEDIA / "appgoblin"
OUTD.mkdir(parents=True, exist_ok=True)


def grab_array(t, key):
    i = t.find(key + ":[")
    if i < 0:
        return None
    j = i + len(key) + 1
    depth = 0
    for k in range(j, len(t)):
        c = t[k]
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return t[j:k + 1]
    return None


def js_to_json(s):
    # khoá không nháy -> có nháy
    s = re.sub(r'(?<=[{,\[])([A-Za-z_][A-Za-z0-9_]*):', r'"\1":', s)
    s = re.sub(r':\.(\d)', r':0.\1', s)
    return s


def main():
    countries = None
    rank_rows, best_rows = [], []
    # trang mặc định để lấy danh sách quốc gia
    st, b = V.get(BASE + "/ranks", "en-US", accept="text/html", timeout=60)
    t = b.decode("utf-8", "replace")
    m = re.search(r'countries:\[((?:"[A-Z]{2}",?)+)\]', t)
    countries = re.findall(r'"([A-Z]{2})"', m.group(1)) if m else []
    print("countries:", len(countries), countries)
    for cc in countries:
        st, b = V.get(f"{BASE}/ranks?country={cc}", "en-US", accept="text/html", tries=2, timeout=60)
        t = b.decode("utf-8", "replace")
        (OUTD / f"ranks_{cc}.page.txt").write_bytes(b)
        arr = grab_array(t, "history")
        n = 0
        if arr:
            try:
                hist = json.loads(js_to_json(arr))
                for rec in hist:
                    d = rec.get("crawled_date")
                    for k, v in rec.items():
                        if k == "crawled_date" or v is None:
                            continue
                        rank_rows.append({"country": cc, "date": d, "chart": k, "rank": v})
                        n += 1
            except Exception as e:  # noqa: BLE001
                print("  parse err", cc, repr(e)[:100])
        if cc == countries[0] or True:
            ba = grab_array(t, "best_ranks")
            if ba and cc == "US":
                try:
                    for r in json.loads(js_to_json(ba)):
                        best_rows.append({"country": r.get("country"), "collection": r.get("collection"), "category": r.get("category"), "best_rank": r.get("best_rank")})
                except Exception as e:  # noqa: BLE001
                    print("  best parse err", repr(e)[:100])
        print(cc, st, len(b), "rank points", n, flush=True)
        time.sleep(2.0)
    V.write_csv(V.VERIFY / "v09_appgoblin_ranks_by_country.csv", rank_rows, ["country", "date", "chart", "rank"])
    V.write_csv(V.VERIFY / "v09_appgoblin_best_ranks.csv", best_rows, ["country", "collection", "category", "best_rank"])
    # weekly metrics (trang trends, mặc định Global)
    st, b = V.get(BASE + "/trends", "en-US", accept="text/html", timeout=60)
    t = b.decode("utf-8", "replace")
    (OUTD / "trends_global.page.txt").write_bytes(b)
    arr = grab_array(t, "appMetrics")
    rows = []
    if arr:
        try:
            for r in json.loads(js_to_json(arr)):
                rows.append({k: r.get(k) for k in ("week_start", "weekly_installs", "weekly_ratings", "weekly_active_users", "weekly_ad_revenue",
                                                   "weekly_iap_revenue", "cumulative_installs", "cumulative_ratings", "rating")})
        except Exception as e:  # noqa: BLE001
            print("appMetrics parse err", repr(e)[:150])
    V.write_csv(V.VERIFY / "v09_appgoblin_weekly_metrics.csv", rows)
    print("weekly rows:", len(rows), "rank rows:", len(rank_rows), "best rows:", len(best_rows))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
