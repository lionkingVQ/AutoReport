"""Thử các trang bên thứ ba CÔNG KHAI có lịch sử phiên bản / ngày cập nhật của app.getcolora.android.
Chỉ HTTP GET, không đăng nhập, không bỏ qua CAPTCHA. Lưu thô -> media/play/raw/tp_<tên>.page.txt (ngoài git).
Nhật ký (HTTP, URL cuối, kích hoạt hay chặn) -> <play>/third_party_fetch_log.csv
usage: python -I -X utf8 fetch_third_party.py
"""
import csv
import pathlib
import re
import time
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

PKG = "app.getcolora.android"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
H = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
     "Accept-Language": "en-US,en;q=0.9"}

TARGETS = [
    ("apkpure_app", f"https://apkpure.com/x/{PKG}"),
    ("apkpure_versions", f"https://apkpure.com/x/{PKG}/versions"),
    ("apkmirror_search", f"https://www.apkmirror.com/?post_type=app_release&searchtype=apk&s={PKG}"),
    ("apkmirror_search_name", "https://www.apkmirror.com/?post_type=app_release&searchtype=apk&s=colora+coloring+community"),
    ("uptodown_search", "https://en.uptodown.com/android/search/colora"),
    ("appbrain_app", f"https://www.appbrain.com/app/{PKG}"),
    ("apksupport_app", f"https://apk.support/app/{PKG}"),
    ("apkcombo_app", f"https://apkcombo.com/app/{PKG}"),
    ("apkcombo_old_versions", f"https://apkcombo.com/old-versions/{PKG}/"),
    ("apkfab_search", f"https://apkfab.com/search?q={PKG}"),
    ("aptoide_api_search", f"https://ws75.aptoide.com/api/7/apps/search?query={PKG}&limit=5"),
    ("aptoide_api_meta", f"https://ws75.aptoide.com/api/7/app/getMeta?package_name={PKG}"),
    ("similarweb_app", f"https://www.similarweb.com/app/google/{PKG}/"),
    ("play_developer_umelabs", "https://play.google.com/store/apps/developer?id=Ume+Labs&hl=en&gl=us"),
    ("appbrain_dev_umelabs", "https://www.appbrain.com/dev/Ume+Labs/"),
]

rows = []
for name, url in TARGETS:
    t0 = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    status, final, size, err, title, hint = "", "", 0, "", "", ""
    try:
        r = requests.get(url, headers=H, timeout=45, allow_redirects=True)
        status, final, size = r.status_code, r.url, len(r.content)
        (RAW / f"tp_{name}.page.txt").write_bytes(r.content)
        m = re.search(r"<title[^>]*>(.*?)</title>", r.text, re.S | re.I)
        title = re.sub(r"\s+", " ", m.group(1)).strip()[:160] if m else ""
        low = r.text.lower()
        for kw in ("just a moment", "cf-chl", "captcha", "access denied", "attention required", "enable javascript"):
            if kw in low:
                hint += kw + ";"
    except Exception as e:  # noqa: BLE001
        err = f"{type(e).__name__}: {e}"
    rows.append([t0, name, url, status, final, size, title, hint, err])
    print(name, status, size, title[:70], hint, err[:120])
    time.sleep(2.5)

with open(PLAY_DIR / "third_party_fetch_log.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["fetched_at_utc", "name", "url", "http_status", "final_url", "bytes", "title", "block_hint", "error"])
    w.writerows(rows)
