# -*- coding: utf-8 -*-
"""Chuỗi số đánh giá US theo thời gian từ bản lưu Wayback của trang App Store (proxy thô, T2).
Mỗi tháng lấy một bản lưu (CDX collapse theo tháng), đọc reviewCount/ratingCount trong JSON-LD; tính nhịp đánh giá/ngày giữa hai bản lưu cách ≥14 ngày."""
import csv, json, re, subprocess, sys, time, urllib.parse
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "store" / "review_count_timeseries_wayback_us.csv"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
APPS = {
    "Lake": "https://apps.apple.com/us/app/lake-coloring-book-for-adults/id1183717726",
    "Pigment": "https://apps.apple.com/us/app/adult-coloring-book-pigment/id1062006344",
    "Recolor": "https://apps.apple.com/us/app/recolor-adult-coloring-book/id1027352017",
    "Colorfy": "https://apps.apple.com/us/app/colorfy-coloring-book-games/id1009442510",
    "Color Pop": "https://apps.apple.com/us/app/color-pop-ai-coloring-book/id1517805311",
    "Happy Color": "https://apps.apple.com/us/app/happy-color-by-numbers-game/id1407852246",
    "Zen Color": "https://apps.apple.com/us/app/zen-color-color-by-number/id1557392270",
    "Color Goods": "https://apps.apple.com/us/app/color-goods-coloring-games/id6745823845",
    "Cozy Home": "https://apps.apple.com/us/app/cozy-home-comfy-coloring-book/id6741319460",
    "Artasy (tham chiếu công khai)": "https://apps.apple.com/us/app/artasy-cozy-coloring-book/id6744361460",
}
PAT = [re.compile(r'"reviewCount"\s*:\s*"?(\d+)'), re.compile(r'"ratingCount"\s*:\s*"?(\d+)')]


def curl(url, timeout=90):
    r = subprocess.run(["curl", "-s", "-L", "--compressed", "-m", str(timeout), "-A", UA, url], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def cdx(url):
    q = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(url, safe="") +
         "&from=20240101&output=json&fl=timestamp,statuscode&filter=statuscode:200&collapse=timestamp:6")
    try:
        rows = json.loads(curl(q))
    except Exception:
        return []
    return [r[0] for r in rows[1:]] if rows else []


def parse_count(html):
    for p in PAT:
        m = p.search(html)
        if m:
            return int(m.group(1))
    return None


def main():
    rows = []
    for app, url in APPS.items():
        stamps = cdx(url.replace("https://", ""))
        print(app, len(stamps), flush=True)
        for ts in stamps:
            html = ""
            for attempt in range(4):                       # Wayback hay trả trang rút gọn (~600 byte) khi bị giới hạn tốc độ
                html = curl(f"https://web.archive.org/web/{ts}id_/{url}")
                if len(html) > 5000:
                    break
                time.sleep(6 * (attempt + 1))
            n = parse_count(html) if len(html) > 5000 else None
            rows.append([app, ts, n, len(html)])
            time.sleep(3)
        with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["app", "wayback_timestamp", "rating_count_us", "html_bytes"])
            w.writerows(rows)
    print("done", OUT, len(rows))


if __name__ == "__main__":
    main()
