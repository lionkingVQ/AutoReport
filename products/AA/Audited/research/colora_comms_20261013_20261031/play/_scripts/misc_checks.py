"""Các kiểm tra phụ cho kênh Play (chỉ GET công khai, không đăng nhập):
  1) Tìm kiếm Play en-US cho 'colora' và 'colora coloring community' (google-play-scraper search, 15 kết quả)
  2) Trang chủ getcolora.com: liên kết tới Play/App Store; app-ads.txt; ads.txt
  3) Trang thử nghiệm mở của Play (chỉ xem có bị chuyển sang đăng nhập hay không; KHÔNG đăng nhập)
  4) Trang nhà phát triển 'Ume Labs': liệt kê mọi gói app
Ghi: <play>/misc_checks_20261103.json
usage: python -I -X utf8 misc_checks.py
"""
import json
import pathlib
import re
import time
from datetime import datetime, timezone

import requests
from google_play_scraper import search

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
PKG = "app.getcolora.android"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
H = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


out = {"play_search": {}, "getcolora_site": {}, "open_beta": {}, "developer_page": {}}

# 1) tìm kiếm Play
for q in ["colora", "colora coloring community"]:
    try:
        res = search(q, lang="en", country="us", n_hits=15)
        out["play_search"][q] = {"read_at_utc": now(),
                                 "results": [{"rank": i, "title": r.get("title"), "developer": r.get("developer"), "appId": r.get("appId")} for i, r in enumerate(res, 1)]}
    except Exception as e:  # noqa: BLE001
        out["play_search"][q] = {"error": f"{type(e).__name__}: {e}"}
    time.sleep(2)

# 2) getcolora.com
try:
    r = requests.get("https://getcolora.com/", headers=H, timeout=30)
    links = [m.group(1) for m in re.finditer(r'href="([^"]+)"', r.text)]
    out["getcolora_site"]["home"] = {"http": r.status_code, "read_at_utc": now(),
                                     "store_links": [h for h in links if "play.google" in h or "apps.apple" in h or "itunes" in h]}
except Exception as e:  # noqa: BLE001
    out["getcolora_site"]["home"] = {"error": f"{type(e).__name__}: {e}"}
for name in ("app-ads.txt", "ads.txt"):
    try:
        r = requests.get(f"https://getcolora.com/{name}", headers=H, timeout=30)
        out["getcolora_site"][name] = {"http": r.status_code, "read_at_utc": now(), "body": r.text[:600],
                                       "last_modified_header": r.headers.get("Last-Modified", "")}
    except Exception as e:  # noqa: BLE001
        out["getcolora_site"][name] = {"error": f"{type(e).__name__}: {e}"}
    time.sleep(1)

# 3) thử nghiệm mở (không đăng nhập: chỉ ghi lại chuyển hướng)
try:
    r = requests.get(f"https://play.google.com/apps/testing/{PKG}", headers=H, timeout=40, allow_redirects=True)
    out["open_beta"] = {"read_at_utc": now(), "http_final": r.status_code, "redirect_codes": [h.status_code for h in r.history],
                        "final_url": r.url[:200], "requires_login": "accounts.google.com" in r.url}
except Exception as e:  # noqa: BLE001
    out["open_beta"] = {"error": f"{type(e).__name__}: {e}"}

# 4) trang nhà phát triển
try:
    r = requests.get("https://play.google.com/store/apps/developer?id=Ume+Labs&hl=en&gl=us", headers=H, timeout=45)
    pk = set()
    for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '(\d+)', data:(.*?), sideChannel: \{\}\}\);</script>", r.text, re.S):
        try:
            b = json.loads(m.group(3))
        except Exception:  # noqa: BLE001
            continue

        def walk(o):
            if isinstance(o, str):
                if re.fullmatch(r"[a-z][a-z0-9_]*(\.[A-Za-z0-9_]+)+", o):
                    pk.add(o)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
            elif isinstance(o, dict):
                for x in o.values():
                    walk(x)
        walk(b)
    out["developer_page"] = {"http": r.status_code, "read_at_utc": now(), "title": (re.search(r"<title[^>]*>(.*?)</title>", r.text, re.S) or [None, ""])[1].strip(), "packages_found": sorted(pk)}
except Exception as e:  # noqa: BLE001
    out["developer_page"] = {"error": f"{type(e).__name__}: {e}"}

(PLAY_DIR / "misc_checks_20261103.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"search_top3": {q: v.get("results", [])[:3] for q, v in out["play_search"].items()},
                  "store_links": out["getcolora_site"].get("home", {}).get("store_links"),
                  "app_ads": out["getcolora_site"].get("app-ads.txt", {}).get("body"),
                  "open_beta": out["open_beta"], "developer_packages": out["developer_page"].get("packages_found")}, ensure_ascii=False, indent=1)[:2500])
