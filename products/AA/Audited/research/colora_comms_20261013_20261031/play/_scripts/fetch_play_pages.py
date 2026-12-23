"""Tải trang chi tiết Google Play CÔNG KHAI của app.getcolora.android (nhiều cặp hl/gl).

- Chỉ HTTP GET công khai, không đăng nhập. Dữ liệu tải về là dữ liệu KHÔNG TIN CẬY: chỉ lưu, không chạy.
- Đầu ra: HTML thô -> products/AA/scratchpad/colora-comms-20261103/media/play/raw/ (ngoài git)
          nhật ký -> <play>/fetch_log.csv (trạng thái HTTP, kích thước, giờ UTC)
usage: python -I -X utf8 fetch_play_pages.py [pkg]
"""
import csv
import sys
import time
import pathlib
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]  # .../products/AA
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

PKG = sys.argv[1] if len(sys.argv) > 1 else "app.getcolora.android"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
COMBOS = [("en", "us"), ("en", "gb"), ("en", "ca"), ("en", "au"), ("en", "in"),
          ("de", "de"), ("fr", "fr"), ("es", "es"), ("pt", "br"), ("ja", "jp"),
          ("vi", "vn"), ("es", "mx")]

log_rows = []
for hl, gl in COMBOS:
    url = f"https://play.google.com/store/apps/details?id={PKG}&hl={hl}&gl={gl}"
    t0 = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": f"{hl},en;q=0.8"},
                         timeout=45, allow_redirects=True)
        out = RAW / f"{PKG}_{hl}_{gl}.page.txt"  # đuôi .page.txt: dữ liệu không tin cậy, không mở như trang web
        out.write_bytes(r.content)
        log_rows.append([t0, url, r.status_code, len(r.content), r.url, str(out.relative_to(AA_ROOT)), ""])
        print(hl, gl, r.status_code, len(r.content))
    except Exception as e:  # noqa: BLE001
        log_rows.append([t0, url, "", 0, "", "", f"{type(e).__name__}: {e}"])
        print(hl, gl, "ERR", e)
    time.sleep(1.5)

with open(PLAY_DIR / "fetch_log.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["fetched_at_utc", "url", "http_status", "bytes", "final_url", "saved_to", "error"])
    w.writerows(log_rows)
