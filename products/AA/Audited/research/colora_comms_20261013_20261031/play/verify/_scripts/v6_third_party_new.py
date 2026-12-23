"""V6 (kiểm chứng độc lập, kênh Google Play): thử các nguồn bên thứ ba về lịch sử phiên bản/ngày cập nhật Android MÀ AGENT THU THẬP CHƯA THỬ
(AppGoblin, Chrome-Stats, MWM.ai, Exodus Privacy, Samsung Galaxy Store, Aptoide tìm theo tên 'colora', APKCombo biến thể tên miền...) và kiểm DNS.
Chỉ GET công khai, không đăng nhập, không giải CAPTCHA. Trang tải về là dữ liệu không tin cậy (lưu .page.txt, chỉ đọc chữ).
Ghi: verify/v6_third_party_new.csv ; media/play/verify/raw/tp6_<tên>.page.txt
usage: python -I -X utf8 v6_third_party_new.py
"""
import csv
import pathlib
import re
import socket
import time
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
AA_ROOT = HERE.parents[5]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
PKG = "app.getcolora.android"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def dns(host):
    try:
        return ",".join(sorted({a[4][0] for a in socket.getaddrinfo(host, 443)}))[:80]
    except Exception as e:  # noqa: BLE001
        return f"DNS_FAIL {type(e).__name__}: {str(e)[:80]}"


targets = [
    ("appgoblin_info_pkg", f"https://appgoblin.info/apps/{PKG}"),
    ("appgoblin_com_pkg", f"https://appgoblin.com/apps/{PKG}"),
    ("appgoblin_info_ios", "https://appgoblin.info/apps/6755427681"),
    ("chromestats_pkg", f"https://chrome-stats.com/d/{PKG}"),
    ("chromestats_ios", "https://chrome-stats.com/d/id6755427681"),
    ("mwm_ios", "https://mwm.ai/apps/colora-coloring-community/6755427681"),
    ("mwm_android_guess", f"https://mwm.ai/apps/colora-coloring-community/{PKG}"),
    ("exodus_search", f"https://reports.exodus-privacy.eu.org/en/reports/search/{PKG}/"),
    ("exodus_app", f"https://reports.exodus-privacy.eu.org/en/search/{PKG}/"),
    ("samsung_galaxystore", f"https://galaxystore.samsung.com/detail/{PKG}"),
    ("aptoide_search_colora", "https://ws75.aptoide.com/api/7/apps/search?query=colora&limit=10"),
    ("aptoide_listsearch_colora", "https://ws75.aptoide.com/api/7/listSearchApps?query=colora&limit=10"),
    ("apkcombo_app_tld", f"https://apkcombo.app/colora-coloring-community/{PKG}"),
    ("apkcombo_net", f"https://apkcombo.net/colora-coloring-community/{PKG}"),
    ("apkpure_alt_path", f"https://apkpure.com/colora-coloring-community/{PKG}"),
    ("uptodown_versions_guess", "https://colora-coloring-community.en.uptodown.com/android/versions"),
    ("softonic_guess", "https://colora-coloring-community.en.softonic.com/android"),
    ("apkmirror_dev_guess", "https://www.apkmirror.com/apk/ume-labs/"),
    ("apkmirror_search_colora", "https://www.apkmirror.com/?post_type=app_release&searchtype=app&s=colora"),
]
hosts = ["apkcombo.com", "apkcombo.app", "apkcombo.net", "apk.support", "apkmonk.com", "www.apkmonk.com", "apkpure.com", "appbrain.com", "appgoblin.info",
         "appgoblin.com", "chrome-stats.com", "reports.exodus-privacy.eu.org", "galaxystore.samsung.com", "mwm.ai", "dns.google"]
rows = []
for h in hosts:
    rows.append({"kind": "dns", "name": h, "url": "", "http": "", "bytes": "", "title": "", "mentions_package": "", "mentions_colora": "", "note": dns(h), "read_at_utc": now()})
    print("dns", h, rows[-1]["note"], flush=True)
for name, url in targets:
    row = {"kind": "http", "name": name, "url": url, "http": "", "bytes": 0, "title": "", "mentions_package": "", "mentions_colora": "", "note": "", "read_at_utc": now()}
    try:
        r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=30, allow_redirects=True)
        row["http"], row["bytes"] = r.status_code, len(r.text)
        t = re.search(r"<title>(.*?)</title>", r.text, re.S | re.I)
        row["title"] = (t.group(1).strip()[:120] if t else "")
        row["mentions_package"] = PKG in r.text
        row["mentions_colora"] = bool(re.search(r"colora", r.text, re.I))
        row["note"] = f"final={r.url[:120]}"
        (RAW / f"tp6_{name}.page.txt").write_text(r.text, encoding="utf-8", errors="replace")
    except Exception as e:  # noqa: BLE001
        row["http"] = "EXC"
        row["note"] = f"{type(e).__name__}: {str(e)[:200]}"
    rows.append(row)
    print(name, row["http"], row["bytes"], row["title"][:80], "| pkg", row["mentions_package"], "| colora", row["mentions_colora"], row["note"][:120], flush=True)
    time.sleep(1.5)
with open(VERIFY / "v6_third_party_new.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("done")
