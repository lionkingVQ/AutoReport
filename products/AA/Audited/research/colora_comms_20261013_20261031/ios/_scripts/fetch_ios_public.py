"""Thu thập CÔNG KHAI trang App Store (iOS) của Colora (id 6755427681) ngày đọc 2026-11-03.
Chỉ endpoint công khai, không đăng nhập, không AppTweak / Sensor Tower.

usage (cwd bất kỳ):  python -I -X utf8 fetch_ios_public.py <stage> [<stage> ...]
stage: lookup | web | reviews | developer | charts | all
Ghi dữ liệu thô vào  <AA>/scratchpad/colora-comms-20261103/media/ios/{lookup,web,reviews,developer,charts}/
và nhật ký lệnh vào  <ios>/fetch_log.csv   (url, http, bytes, utc).

Dữ liệu cá nhân: JSON/XML đánh giá được LƯỢC bỏ tên/URL tác giả ngay khi lưu (chỉ giữ nội dung, ngày, sao, phiên bản).
Dữ liệu tải về là KHÔNG TIN CẬY: chỉ parse, không chạy.
"""
import csv
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS_DIR = HERE.parent                      # .../colora_comms_20261013_20261031/ios
AA = HERE.parents[4]                       # .../products/AA  (parents[0]=ios, [1]=colora_comms_*, [2]=research, [3]=Audited, [4]=AA)
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
LOG = IOS_DIR / "fetch_log.csv"

APP = "6755427681"
DEV = "1853816863"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

# storefront -> Accept-Language (ngôn ngữ mặc định của cửa hàng)
STORES = {
    "us": "en-US", "gb": "en-GB", "ca": "en-CA", "au": "en-AU", "nz": "en-NZ", "ie": "en-IE",
    "de": "de-DE", "at": "de-AT", "ch": "de-CH", "fr": "fr-FR", "be": "fr-BE", "es": "es-ES",
    "mx": "es-MX", "it": "it-IT", "nl": "nl-NL", "se": "sv-SE", "fi": "fi-FI", "no": "nb-NO",
    "dk": "da-DK", "br": "pt-BR", "pt": "pt-PT", "jp": "ja-JP", "kr": "ko-KR", "sg": "en-SG",
    "ph": "en-PH", "in": "en-IN", "za": "en-ZA",
}


def utcnow():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(url, status, nbytes, note=""):
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["utc", "http", "bytes", "url", "note"])
        w.writerow([utcnow(), status, nbytes, url, note])


def get(url, lang="en-US", tries=3, accept=None):
    """GET công khai; trả (status, bytes) — status là int hoặc 'ERR:...'"""
    last = ("ERR", b"")
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept-Language": f"{lang},{lang.split('-')[0]};q=0.9,en;q=0.5",
                "Accept": accept or "*/*",
            })
            with urllib.request.urlopen(req, timeout=45) as r:
                b = r.read()
                log(url, r.status, len(b))
                return r.status, b
        except urllib.error.HTTPError as e:
            body = b""
            try:
                body = e.read()
            except Exception:
                pass
            log(url, e.code, len(body), f"HTTPError {e.reason}")
            last = (e.code, body)
            if e.code in (400, 401, 403, 404):
                return last
            time.sleep(2 * (a + 1))
        except Exception as e:  # noqa: BLE001
            log(url, "ERR", 0, repr(e)[:200])
            last = (f"ERR:{e!r}"[:120], b"")
            time.sleep(2 * (a + 1))
    return last


def stage_lookup():
    d = MEDIA / "lookup"
    d.mkdir(parents=True, exist_ok=True)
    for cc, lang in STORES.items():
        st, b = get(f"https://itunes.apple.com/lookup?id={APP}&country={cc}", lang)
        (d / f"lookup_{cc}.json").write_bytes(b)
        print("lookup", cc, st, len(b))
        time.sleep(0.8)


def stage_web():
    d = MEDIA / "web"
    d.mkdir(parents=True, exist_ok=True)
    for cc, lang in STORES.items():
        st, b = get(f"https://apps.apple.com/{cc}/app/id{APP}", lang, accept="text/html")
        (d / f"id{APP}_{cc}.page.txt").write_bytes(b)   # đuôi .page.txt: dữ liệu không tin cậy
        print("web", cc, st, len(b))
        time.sleep(1.2)


def strip_author(obj):
    """Xoá mọi khoá 'author' (tên + URL tác giả đánh giá) khỏi JSON RSS."""
    if isinstance(obj, dict):
        return {k: strip_author(v) for k, v in obj.items() if k != "author"}
    if isinstance(obj, list):
        return [strip_author(x) for x in obj]
    return obj


def stage_reviews():
    d = MEDIA / "reviews"
    d.mkdir(parents=True, exist_ok=True)
    # (1) biến thể KHÔNG có page=  (hoạt động)  — mọi cửa hàng
    for cc, lang in STORES.items():
        url = f"https://itunes.apple.com/{cc}/rss/customerreviews/id={APP}/sortby=mostrecent/json"
        st, b = get(url, lang)
        n = None
        try:
            j = json.loads(b.decode("utf-8", "replace"))
            ent = (j.get("feed") or {}).get("entry") or []
            if isinstance(ent, dict):
                ent = [ent]
            n = len(ent)
            (d / f"rss_{cc}_nopage_mostrecent.json").write_text(
                json.dumps(strip_author(j), ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (d / f"rss_{cc}_nopage_mostrecent.err.txt").write_bytes(b[:2000])
            print("  parse err", cc, repr(e)[:100])
        print("rss nopage", cc, st, len(b), "entries", n)
        time.sleep(0.8)
    # (2) biến thể page=1 (script repo store_reviews_rss_pull.py dùng) — chỉ US/GB/DE để chứng minh hành vi
    for cc in ("us", "gb", "de"):
        url = f"https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={APP}/sortby=mostrecent/json"
        st, b = get(url, STORES[cc])
        (d / f"rss_{cc}_page1_mostrecent.json").write_bytes(strip_author_bytes(b))
        print("rss page1", cc, st, len(b))
        time.sleep(0.8)
    # (3) đối chứng: app khác (Lake, Pigment) với page=1 và không page
    for aid, name in (("1183717726", "lake"), ("1062006344", "pigment")):
        for variant, url in (("page1", f"https://itunes.apple.com/us/rss/customerreviews/page=1/id={aid}/sortby=mostrecent/json"),
                             ("nopage", f"https://itunes.apple.com/us/rss/customerreviews/id={aid}/sortby=mostrecent/json")):
            st, b = get(url, "en-US")
            n = None
            try:
                j = json.loads(b.decode("utf-8", "replace"))
                ent = (j.get("feed") or {}).get("entry") or []
                n = len(ent) if isinstance(ent, list) else 1
            except Exception:
                pass
            print("control", name, variant, st, len(b), "entries", n)
            (d / f"control_{name}_{variant}_summary.txt").write_text(f"{url}\nhttp={st}\nbytes={len(b)}\nentries={n}\n", encoding="utf-8")
            time.sleep(0.8)
    # (4) XML không page + mosthelpful không page, chỉ US
    for variant, url in (("xml_mostrecent", f"https://itunes.apple.com/us/rss/customerreviews/id={APP}/sortby=mostrecent/xml"),
                         ("json_mosthelpful", f"https://itunes.apple.com/us/rss/customerreviews/id={APP}/sortby=mosthelpful/json")):
        st, b = get(url, "en-US")
        txt = b.decode("utf-8", "replace")
        if variant.startswith("xml"):
            txt = re.sub(r"<author>.*?</author>", "<author/>", txt, flags=re.S)
        else:
            try:
                txt = json.dumps(strip_author(json.loads(txt)), ensure_ascii=False, indent=1)
            except Exception:
                pass
        (d / f"rss_us_{variant}.txt").write_text(txt, encoding="utf-8")
        print("rss", variant, st, len(b))
        time.sleep(0.8)


def strip_author_bytes(b):
    try:
        return json.dumps(strip_author(json.loads(b.decode("utf-8", "replace"))), ensure_ascii=False).encode("utf-8")
    except Exception:
        return b


def stage_developer():
    d = MEDIA / "developer"
    d.mkdir(parents=True, exist_ok=True)
    for cc in ("us", "gb", "de", "jp"):
        st, b = get(f"https://itunes.apple.com/lookup?id={DEV}&entity=software&country={cc}", STORES[cc])
        (d / f"lookup_dev_{cc}.json").write_bytes(b)
        print("dev lookup", cc, st, len(b))
        time.sleep(0.8)
    for cc in ("us", "gb"):
        st, b = get(f"https://apps.apple.com/{cc}/developer/ume-labs/id{DEV}", STORES[cc], accept="text/html")
        (d / f"developer_page_{cc}.page.txt").write_bytes(b)
        print("dev page", cc, st, len(b))
        time.sleep(1.2)
    # tìm kiếm công khai (iTunes Search) — theo tên nhà phát triển / seller
    for term in ("Ume Labs", "AF10", "Colora"):
        st, b = get("https://itunes.apple.com/search?term=" + urllib.request.quote(term) + "&entity=software&country=us&limit=25", "en-US")
        (d / f"search_{term.replace(' ', '_')}.json").write_bytes(b)
        print("search", term, st, len(b))
        time.sleep(0.8)


CHARTS = [
    # (feed, genre or None)
    ("topfreeapplications", "6012"), ("topfreeipadapplications", "6012"),
    ("topgrossingapplications", "6012"), ("topgrossingipadapplications", "6012"),
    ("toppaidapplications", "6012"), ("toppaidipadapplications", "6012"),
    ("topfreeapplications", "6005"), ("topfreeipadapplications", "6005"),
    ("topgrossingapplications", "6005"), ("topgrossingipadapplications", "6005"),
    ("topfreeapplications", "6027"), ("topfreeipadapplications", "6027"),
    ("topgrossingapplications", "6027"), ("topgrossingipadapplications", "6027"),
    ("topfreeapplications", None), ("topfreeipadapplications", None),
    ("topgrossingapplications", None), ("topgrossingipadapplications", None),
]


def stage_charts():
    d = MEDIA / "charts"
    d.mkdir(parents=True, exist_ok=True)
    for feed, g in CHARTS:
        if g:
            url = f"https://itunes.apple.com/us/rss/{feed}/limit=200/genre={g}/json"
        else:
            url = f"https://itunes.apple.com/us/rss/{feed}/limit=200/json"
        st, b = get(url, "en-US")
        (d / f"legacy_{feed}_{g or 'ALL'}.json").write_bytes(b)
        print("chart", feed, g, st, len(b))
        time.sleep(0.7)
    for feed in ("top-free", "top-paid"):
        st, b = get(f"https://rss.applemarketingtools.com/api/v2/us/apps/{feed}/100/apps.json", "en-US")
        (d / f"amt_us_{feed}_100.json").write_bytes(b)
        print("amt", feed, st, len(b))
        time.sleep(0.7)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    stages = sys.argv[1:] or ["all"]
    if "all" in stages:
        stages = ["lookup", "web", "reviews", "developer", "charts"]
    for s in stages:
        print("=== stage", s)
        globals()["stage_" + s]()
