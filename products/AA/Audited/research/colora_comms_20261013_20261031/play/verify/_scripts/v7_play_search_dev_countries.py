"""V7 (kiểm chứng độc lập, kênh Google Play): ba phép kiểm bằng đường khác agent thu thập.
 (1) Tìm kiếm Play với 8 truy vấn (colora, getcolora, colora coloring community, Ume Labs, didi plums, AF10, ...) và bóc ĐÚNG appId theo thứ tự xuất hiện
     (agent thu thập có appId=null ở hạng 1 nên chưa chứng minh hạng 1 là app.getcolora.android).
 (2) Trang nhà phát triển: theo tên (Ume+Labs) ở 3 gl và theo mã số nhà phát triển (/store/apps/dev?id=...) -> liệt kê gói.
 (3) Quét ~60 nước (gl) trang chi tiết: 200 hay 404 (app có mặt ở nước nào), kèm ngày Updated/phiên bản ở từng nước.
Ghi: verify/v7_play_search.json ; verify/v7_developer_pages.json ; verify/v7_country_availability.csv
usage: python -I -X utf8 v7_play_search_dev_countries.py
"""
import csv
import json
import pathlib
import re
import time
import urllib.parse
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
PKG = "app.getcolora.android"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ids_in_order(text):
    seen, out = set(), []
    for m in re.finditer(r"/store/apps/details\?id=([A-Za-z0-9_.]+)", text):
        i = m.group(1)
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


# (1) tìm kiếm
queries = ["colora", "getcolora", "colora coloring community", "Colora: Coloring Community", "Ume Labs", "didi plums", "AF10", "colora social app for color lovers"]
search = {"read_at_utc": now(), "results": {}}
for q in queries:
    url = f"https://play.google.com/store/search?q={urllib.parse.quote(q)}&c=apps&hl=en&gl=us"
    try:
        r = S.get(url, timeout=45)
        order = ids_in_order(r.text)
        search["results"][q] = {"http": r.status_code, "n": len(order), "first_15": order[:15], "colora_rank": (order.index(PKG) + 1) if PKG in order else None,
                                "read_at_utc": now()}
        print("search", q, r.status_code, "rank", search["results"][q]["colora_rank"], order[:5], flush=True)
    except Exception as e:  # noqa: BLE001
        search["results"][q] = {"error": f"{type(e).__name__}: {str(e)[:150]}"}
    time.sleep(1.5)
(VERIFY / "v7_play_search.json").write_text(json.dumps(search, ensure_ascii=False, indent=1), encoding="utf-8")

# (2) nhà phát triển
dev = {"read_at_utc": now(), "pages": {}}
for name, url in (("Ume+Labs/us", "https://play.google.com/store/apps/developer?id=Ume+Labs&hl=en&gl=us"),
                  ("Ume+Labs/it", "https://play.google.com/store/apps/developer?id=Ume+Labs&hl=en&gl=it"),
                  ("Ume+Labs/vn", "https://play.google.com/store/apps/developer?id=Ume+Labs&hl=vi&gl=vn"),
                  ("numeric_id/us", "https://play.google.com/store/apps/dev?id=7905836397841384596&hl=en&gl=us"),
                  ("AF10+SRL/us", "https://play.google.com/store/apps/developer?id=AF10+SRL&hl=en&gl=us"),
                  ("AF10/us", "https://play.google.com/store/apps/developer?id=AF10&hl=en&gl=us"),
                  ("Didi+Plums/us", "https://play.google.com/store/apps/developer?id=Didi+Plums&hl=en&gl=us")):
    try:
        r = S.get(url, timeout=45, allow_redirects=True)
        t = re.search(r"<title>(.*?)</title>", r.text, re.S)
        dev["pages"][name] = {"http": r.status_code, "final_url": r.url, "title": (t.group(1).strip() if t else None), "packages": ids_in_order(r.text)[:30]}
        print("dev", name, r.status_code, dev["pages"][name]["title"], dev["pages"][name]["packages"][:5], flush=True)
    except Exception as e:  # noqa: BLE001
        dev["pages"][name] = {"error": f"{type(e).__name__}: {str(e)[:150]}"}
    time.sleep(1.5)
(VERIFY / "v7_developer_pages.json").write_text(json.dumps(dev, ensure_ascii=False, indent=1), encoding="utf-8")

# (3) quét nước
COUNTRIES = ("us gb ca au nz ie in sg ph my id th vn jp kr tw hk cn de fr es it pt nl be ch at se no dk fi pl cz hu ro gr tr ru ua il sa ae eg za ng ke "
             "mx br ar cl co pe ec uy ve cr pa do pr bo").split()
rows = []
dec = json.JSONDecoder()
for gl in COUNTRIES:
    url = f"https://play.google.com/store/apps/details?id={PKG}&hl=en&gl={gl}"
    row = {"gl": gl, "http": "", "title": "", "updated_iso": "", "version": "", "installs": "", "currency": "", "read_at_utc": now()}
    try:
        r = S.get(url, timeout=45)
        row["http"] = r.status_code
        if r.status_code == 200:
            for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '[^']*', data:", r.text):
                try:
                    obj, _ = dec.raw_decode(r.text, m.end())
                    d = obj[1][2]
                    if d[77][0] == PKG:
                        row["title"] = d[0][0]
                        ex = d[112]
                        row["updated_iso"] = iso(ex["146"][0][1][0])
                        row["version"] = ex["141"][0][0][0]
                        row["installs"] = d[13][0]
                        row["currency"] = (d[57][0][0][0][0][1][0][1] if d[57] else "")
                        break
                except Exception:  # noqa: BLE001
                    continue
    except Exception as e:  # noqa: BLE001
        row["http"] = f"EXC {type(e).__name__}"
    rows.append(row)
    print("country", gl, row["http"], row["updated_iso"], row["version"], flush=True)
    time.sleep(1.2)
with open(VERIFY / "v7_country_availability.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
ok = [r for r in rows if r["http"] == 200]
print("200:", len(ok), "of", len(rows), "| non200:", [(r["gl"], r["http"]) for r in rows if r["http"] != 200])
print("distinct updated:", sorted({r["updated_iso"] for r in ok}), "distinct versions:", sorted({r["version"] for r in ok}))
