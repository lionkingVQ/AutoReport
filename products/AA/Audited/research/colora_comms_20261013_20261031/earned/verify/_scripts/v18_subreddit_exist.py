#!/usr/bin/env python3
"""Kiem chung doc lap: subreddit mang ten Colora / Didi Plums co ton tai khong? Goi www.reddit.com/r/<ten>/new/.rss KHONG theo redirect, cach nhau 20 giay
(429 khi goi don). 302 ve /subreddits/search.rss = subreddit KHONG ton tai; 200 = ton tai; 403 = rieng tu/cam; 404 = bi cam. Co ten gia (doi chung) va ten co that.
Ghi verify/subreddit_exist_0411.csv. Cung thu feed RSS cua u/didiplums (bai/binh luan)."""
from __future__ import annotations

import csv
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
S = requests.Session()
S.headers["User-Agent"] = UA
NAMES = ["zzqxkwv_notreal_88412", "Coloring", "getcolora", "colora_app", "ColoraApp", "DidiPlums", "didiplums", "DidiPlumsColoring", "Colora", "coloraapp"]
USER = ["https://www.reddit.com/user/didiplums/submitted/.rss", "https://www.reddit.com/user/didiplums/comments/.rss"]


def hit(url):
    for attempt in range(3):
        try:
            r = S.get(url, timeout=30, allow_redirects=False)
        except Exception as e:  # noqa: BLE001
            return f"EXC {type(e).__name__}", "", 0, ""
        if r.status_code == 429:
            time.sleep(30 * (attempt + 1))
            continue
        loc = r.headers.get("Location", "")
        ents = len(re.findall(r"<entry>", r.text))
        ups = re.findall(r"<updated>([^<]+)</updated>", r.text)
        return r.status_code, loc[:90], ents, (ups[1] if len(ups) > 1 else (ups[0] if ups else ""))
    return 429, "", 0, ""


def main() -> None:
    rows = []
    for n in NAMES:
        st, loc, ents, upd = hit(f"https://www.reddit.com/r/{n}/new/.rss?limit=3")
        rows.append([f"r/{n}", st, loc, ents, upd])
        print(rows[-1], flush=True)
        time.sleep(20)
    for u in USER:
        st, loc, ents, upd = hit(u)
        rows.append([u.replace("https://www.reddit.com", ""), st, loc, ents, upd])
        print(rows[-1], flush=True)
        time.sleep(20)
    with (VERIFY / "subreddit_exist_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["target", "http_status", "location", "entries", "newest_updated"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
