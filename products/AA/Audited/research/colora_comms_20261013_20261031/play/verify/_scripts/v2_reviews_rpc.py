"""V2 (kiểm chứng độc lập, kênh Google Play): gọi TRỰC TIẾP endpoint đánh giá công khai của Play (batchexecute, rpc oCPfdb) bằng requests tự viết,
KHÔNG dùng google_play_scraper (agent thu thập dùng thư viện đó), và quét RỘNG HƠN 27 cặp ngôn ngữ/nước của họ:
  - ~85 mã ngôn ngữ hl (gồm biến thể vùng) x sort NEWEST
  - en-US x mọi sort (1=MOST_RELEVANT, 2=NEWEST, 3=RATING) x lọc sao 1..5 x lọc thiết bị (phone/tablet/...)
  - chéo hl/gl (hl=en với gl khác, hl khác với gl=us) để kiểm xem đánh giá có lọc theo gl không
Không lưu tên / ảnh / id người viết: chỉ băm id, sao, ngày UTC, phiên bản, thumbs-up, nội dung, có/không trả lời.
Ghi: verify/v2_reviews_rpc_sweep.csv ; verify/v2_reviews_rpc_unique.csv
usage: python -I -X utf8 v2_reviews_rpc.py
"""
import csv
import hashlib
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
URL = "https://play.google.com/_/PlayStoreUi/data/batchexecute?hl={hl}&gl={gl}"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")

LANGS = ("af am ar az be bg bn ca cs da de el en es et eu fa fi fil fr gl gu hi hr hu hy id is it iw ja ka kk km kn ko ky lo "
         "lt lv mk ml mn mr ms my ne nl no pa pl pt ro ru si sk sl sq sr sv sw ta te th tr uk ur uz vi zh zu "
         "en-GB en-AU en-CA en-IN en-IE en-NZ en-SG en-ZA es-419 es-US fr-CA pt-PT zh-TW zh-HK de-AT de-CH nl-BE").split()


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def body(sort, count, score, device):
    inner = f'[null,[2,{sort},[{count}],null,[null,{score},null,null,null,null,null,null,{device}]],["{PKG}",7]]'
    freq = json.dumps([[["oCPfdb", inner, None, "generic"]]], separators=(",", ":"))
    return ("f.req=" + urllib.parse.quote(freq) + "\n").encode()


def call(hl, gl, sort=2, count=200, score="null", device="null"):
    r = requests.post(URL.format(hl=hl, gl=gl), data=body(sort, count, score, device),
                      headers={"User-Agent": UA, "content-type": "application/x-www-form-urlencoded"}, timeout=40)
    if r.status_code != 200:
        return None, f"HTTP {r.status_code}", []
    m = re.search(r"\)\]\}'\n\n([\s\S]+)", r.text)
    if not m:
        return None, "no_prefix", []
    try:
        outer = json.loads(m.group(1))
        inner = json.loads(outer[0][2])
    except Exception as e:  # noqa: BLE001
        return None, f"parse:{type(e).__name__}", []
    items = inner[0] if inner and inner[0] else []
    out = []
    for it in items:
        try:
            rid = str(it[0])
            out.append({
                "id_hash": hashlib.sha256(rid.encode()).hexdigest()[:10],
                "stars": it[2], "text": (it[4] or "").replace("\n", " ").replace("\r", " "),
                "date_utc": iso(it[5][0]), "thumbs": it[6],
                "reply": bool(it[7]) if len(it) > 7 else False,
                "version": it[10] if len(it) > 10 else None,
            })
        except Exception:  # noqa: BLE001
            out.append({"id_hash": "parse_err"})
    return len(items), "", out


def main():
    sweep, uniq = [], {}
    jobs = []
    for lg in LANGS:
        jobs.append((lg, "US", 2, "null", "null", "lang_sweep"))
    for hl, gl in (("en", "DE"), ("en", "VN"), ("en", "JP"), ("de", "US"), ("vi", "US"), ("ja", "US"), ("fr", "US"), ("es", "US"), ("pt", "US"), ("it", "US")):
        jobs.append((hl, gl, 2, "null", "null", "cross_hl_gl"))
    for sort in (1, 2, 3):
        jobs.append(("en", "US", sort, "null", "null", f"en_us_sort{sort}"))
    for sc in (1, 2, 3, 4, 5):
        jobs.append(("en", "US", 2, str(sc), "null", f"en_us_star{sc}"))
    for dev in (2, 3, 4, 5, 6):
        jobs.append(("en", "US", 2, "null", str(dev), f"en_us_device{dev}"))
    for hl, gl, sort, score, device, tag in jobs:
        try:
            n, err, items = call(hl, gl, sort=sort, score=score, device=device)
        except Exception as e:  # noqa: BLE001
            n, err, items = None, f"{type(e).__name__}: {str(e)[:120]}", []
        newest = max((i.get("date_utc", "") for i in items), default="")
        sweep.append({"tag": tag, "hl": hl, "gl": gl, "sort": sort, "score_filter": score, "device_filter": device,
                      "returned": n, "error": err, "newest_date": newest, "queried_at_utc": now()})
        for i in items:
            if i.get("id_hash") and i["id_hash"] not in uniq:
                uniq[i["id_hash"]] = {**i, "first_seen": f"{tag}/{hl}-{gl}"}
        print(tag, hl, gl, sort, score, device, "->", n, err, newest, flush=True)
        time.sleep(1.2)
    with open(VERIFY / "v2_reviews_rpc_sweep.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(sweep[0].keys()))
        w.writeheader()
        w.writerows(sweep)
    with open(VERIFY / "v2_reviews_rpc_unique.csv", "w", newline="", encoding="utf-8-sig") as fh:
        cols = ["id_hash", "first_seen", "stars", "date_utc", "version", "thumbs", "reply", "text"]
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for u in uniq.values():
            w.writerow({c: u.get(c, "") for c in cols})
    print("UNIQUE:", len(uniq), [(u["date_utc"], u["stars"], u["version"], u["thumbs"], u["reply"]) for u in uniq.values()])


if __name__ == "__main__":
    main()
