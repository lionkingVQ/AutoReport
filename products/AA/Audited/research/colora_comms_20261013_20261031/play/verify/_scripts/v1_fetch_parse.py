"""V1 (kiểm chứng độc lập, kênh Google Play): tải lại trang chi tiết Play của app.getcolora.android lúc chạy,
bóc JSON nhúng AF_initDataCallback bằng DUYỆT ĐỆ QUY (không dùng chỉ mục cố định của agent thu thập),
rồi đối chiếu chéo bằng google_play_scraper.app().
Văn bản tải về là dữ liệu KHÔNG TIN CẬY: chỉ parse JSON, không chạy. Không đụng ds:10 (có tên người viết đánh giá).
Ghi: verify/v1_page_fields.json ; media/play/verify/raw/<hl>_<gl>.page.txt
usage: python -I -X utf8 v1_fetch_parse.py [hl:gl ...]
"""
import json
import pathlib
import re
import sys
import time
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
AA_ROOT = HERE.parents[5]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
PKG = "app.getcolora.android"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_blocks(text):
    """Bóc mọi khối AF_initDataCallback bằng raw_decode (khác regex+json.loads của agent thu thập)."""
    out = {}
    dec = json.JSONDecoder()
    for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '[^']*', data:", text):
        try:
            obj, _ = dec.raw_decode(text, m.end())
            out[m.group(1)] = obj
        except Exception as e:  # noqa: BLE001
            out[m.group(1)] = {"_parse_error": str(e)[:100]}
    return out


def walk(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + (i,))
    else:
        yield path, o


def find_app_block(blocks):
    """Khối chi tiết app = khối có tên gói ở [1][2][77][0]; nếu không có thì khối nhiều lần nhắc tên gói nhất."""
    for k, b in blocks.items():
        try:
            if b[1][2][77][0] == PKG:
                return k, b
        except (IndexError, KeyError, TypeError):
            continue
    best, bk = 0, None
    for k, b in blocks.items():
        n = sum(1 for _, v in walk(b) if v == PKG)
        if n > best:
            best, bk = n, k
    return (bk, blocks[bk]) if bk else (None, None)


def fetch(hl, gl):
    url = f"https://play.google.com/store/apps/details?id={PKG}&hl={hl}&gl={gl}"
    r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": f"{hl}-{gl.upper()},{hl};q=0.9"}, timeout=45)
    return url, r


def analyse(hl, gl):
    url, r = fetch(hl, gl)
    stamp = now()
    (RAW / f"{hl}_{gl}.page.txt").write_text(r.text, encoding="utf-8")
    res = {"hl": hl, "gl": gl, "url": url, "http": r.status_code, "bytes": len(r.text), "read_at_utc": stamp}
    if r.status_code != 200:
        return res
    blocks = load_blocks(r.text)
    res["ds_keys"] = {k: (len(json.dumps(v)) if v is not None else 0) for k, v in blocks.items()}
    key, b = find_app_block(blocks)
    res["app_block"] = key
    if not b:
        return res
    # (1) mọi epoch giây 2024-2027 trong khối app + đường dẫn
    epochs = []
    strings = {}
    for p, v in walk(b):
        if isinstance(v, int) and not isinstance(v, bool) and 1_704_000_000 <= v <= 1_830_000_000:
            epochs.append({"path": "/".join(map(str, p)), "epoch": v, "iso": iso(v)})
        if isinstance(v, str) and re.fullmatch(r"[A-Za-z]{3,9}\.? \d{1,2}, 20\d\d|\d{1,2} [a-zà-ü.]{3,9} 20\d\d|20\d\d/\d\d/\d\d|\d{2}\.\d{2}\.20\d\d", v.strip()):
            strings["/".join(map(str, p))] = v
    res["epoch_candidates"] = epochs
    res["date_like_strings"] = strings
    # (2) trường chính bằng đường dẫn đã biết (đối chiếu) — dùng truy cập an toàn
    def g(*path):
        o = b
        for p in path:
            try:
                o = o[p]
            except (IndexError, KeyError, TypeError):
                return None
        return o
    d = ("1", "2")
    d = (1, 2)
    res["fields"] = {
        "title": g(*d, 0, 0), "short": g(*d, 73, 0, 1), "installs_text": g(*d, 13, 0), "min_installs": g(*d, 13, 1),
        "real_installs": g(*d, 13, 2), "rating_block_51": g(*d, 51), "iap_block_19": g(*d, 19),
        "promo_video_block_100": g(*d, 100), "contains_ads_48": g(*d, 48), "developer": g(*d, 68, 0),
        "released_text": g(*d, 10, 0), "released_epoch": g(*d, 10, 1, 0),
        "content_rating": g(*d, 9, 0), "category": g(*d, 79, 0, 0, 0),
        "n_screenshots": len(g(*d, 78, 0) or []),
        "package_at_77": g(*d, 77, 0),
    }
    ex = g(*d, 112) or {}
    if isinstance(ex, dict):
        res["fields"]["updated_text"] = (ex.get("146") or [[None]])[0][0] if ex.get("146") else None
        res["fields"]["updated_epoch"] = ((ex.get("146") or [[None, [None]]])[0][1] or [None])[0] if ex.get("146") else None
        res["fields"]["version"] = (((ex.get("141") or [[[None]]])[0] or [[None]])[0] or [None])[0] if ex.get("141") else None
        res["fields"]["whats_new"] = ((ex.get("145") or [None, [None, None]])[1] or [None, None])[1] if ex.get("145") else None
        res["fields"]["extra_dict_keys"] = sorted(ex.keys())
    # (3) video / đánh giá: đếm khối ds khác có từ khoá
    res["page_has_rating_word"] = bool(re.search(r'itemprop="ratingValue"|aggregateRating', r.text))
    return res


def scraper_crosscheck():
    from google_play_scraper import app
    a = app(PKG, lang="en", country="us")
    keep = ["title", "summary", "installs", "minInstalls", "realInstalls", "score", "ratings", "reviews", "histogram",
            "price", "free", "currency", "offersIAP", "adSupported", "containsAds", "developer", "developerId",
            "genreId", "contentRating", "released", "updated", "version", "recentChanges", "video", "androidVersion"]
    out = {k: a.get(k) for k in keep}
    if isinstance(out.get("updated"), (int, float)):
        out["updated_iso"] = iso(out["updated"])
    return out


if __name__ == "__main__":
    pairs = [tuple(x.split(":")) for x in sys.argv[1:]] or [("en", "us")]
    results = []
    for hl, gl in pairs:
        results.append(analyse(hl, gl))
        time.sleep(1.5)
    cross = None
    try:
        cross = scraper_crosscheck()
    except Exception as e:  # noqa: BLE001
        cross = {"error": f"{type(e).__name__}: {str(e)[:200]}"}
    out = {"run_at_utc": now(), "pages": results, "google_play_scraper_app": cross}
    (VERIFY / "v1_page_fields.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for r in results:
        print(r["hl"], r["gl"], r["http"], r.get("app_block"), json.dumps(r.get("fields"), ensure_ascii=False)[:900])
        print("  epochs:", [(e["path"], e["iso"]) for e in r.get("epoch_candidates", [])])
        print("  date strings:", r.get("date_like_strings"))
    print("scraper:", json.dumps(cross, ensure_ascii=False, default=str)[:1500])
