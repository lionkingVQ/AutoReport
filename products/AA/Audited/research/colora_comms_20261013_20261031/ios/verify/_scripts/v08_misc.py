"""V08 — kiểm chéo: (1) trang nhà phát triển Ume Labs qua lookup, (2) bảng xếp hạng iTunes RSS (Colora ở đâu, giờ cập nhật feed),
(3) hai endpoint ĐÁNH GIÁ kiểu cũ (viewContentsUserReviews / customer-reviews dataOnly) như đường mới cho mục blocked,
(4) liên kết store trên getcolora.com và Linktree.
usage: python -I -X utf8 v08_misc.py
Ghi <verify>/v08_misc.json
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

OUT = {"utc": V.utcnow()}


def dev_lookup():
    st, b = V.get(f"https://itunes.apple.com/lookup?id={V.DEV}&entity=software&country=us", "en-US")
    j = json.loads(b.decode("utf-8", "replace"))
    apps = []
    for r in j.get("results", []):
        apps.append({k: r.get(k) for k in ("wrapperType", "kind", "trackId", "trackName", "bundleId", "primaryGenreName", "releaseDate",
                                           "currentVersionReleaseDate", "version", "userRatingCount", "averageUserRating", "sellerName",
                                           "artistName", "sellerUrl")})
    OUT["developer_lookup"] = {"http": st, "results": apps}
    print("dev", st, [(a.get("trackName"), a.get("userRatingCount")) for a in apps])


def charts():
    feeds = [("topfreeipadapplications", "6012"), ("topgrossingipadapplications", "6012"), ("topfreeapplications", "6012"),
             ("topgrossingapplications", "6012"), ("topfreeapplications", "6005"), ("topfreeipadapplications", "6005"),
             ("topfreeapplications", None), ("topfreeipadapplications", None), ("topgrossingipadapplications", None), ("topgrossingapplications", None)]
    res = []
    for feed, g in feeds:
        url = f"https://itunes.apple.com/us/rss/{feed}/limit=200/genre={g}/json" if g else f"https://itunes.apple.com/us/rss/{feed}/limit=200/json"
        st, b = V.get(url, "en-US")
        row = {"url": url, "http": st, "bytes": len(b), "fetched_utc": V.utcnow()}
        try:
            j = json.loads(b.decode("utf-8", "replace"))
            ent = (j.get("feed") or {}).get("entry") or []
            row["updated"] = ((j.get("feed") or {}).get("updated") or {}).get("label")
            row["n"] = len(ent)
            rank = None
            for i, e in enumerate(ent, 1):
                if (e.get("id", {}).get("attributes", {}) or {}).get("im:id") == V.APP:
                    rank = i
            row["colora_rank"] = rank
        except Exception as e:  # noqa: BLE001
            row["err"] = repr(e)[:100]
        res.append(row)
        print("chart", feed, g, st, row.get("n"), "updated", row.get("updated"), "rank", row.get("colora_rank"))
        time.sleep(1.2)
    # Apple Marketing Tools
    for feed in ("top-free", "top-paid"):
        url = f"https://rss.applemarketingtools.com/api/v2/us/apps/{feed}/100/apps.json"
        st, b = V.get(url, "en-US")
        row = {"url": url, "http": st, "bytes": len(b), "fetched_utc": V.utcnow()}
        try:
            j = json.loads(b.decode("utf-8", "replace"))
            ent = (j.get("feed") or {}).get("results") or []
            row["updated"] = (j.get("feed") or {}).get("updated")
            row["n"] = len(ent)
            row["colora_rank"] = next((i for i, e in enumerate(ent, 1) if str(e.get("id")) == V.APP), None)
        except Exception as e:  # noqa: BLE001
            row["err"] = repr(e)[:100]
        res.append(row)
        print("amt", feed, st, row.get("n"), "rank", row.get("colora_rank"))
        time.sleep(1.2)
    OUT["charts"] = res


def classic_reviews():
    res = []
    tests = [
        ("viewContentsUserReviews_us", f"https://itunes.apple.com/WebObjects/MZStore.woa/wa/viewContentsUserReviews?id={V.APP}&pageNumber=0&sortOrdering=4&type=Purple+Software",
         {"X-Apple-Store-Front": "143441-1,29", "User-Agent": "iTunes/12.12.4 (Windows; Microsoft Windows 10) AppleWebKit/7611.1022.4001.1"}),
        ("viewContentsUserReviews_us_mobile", f"https://itunes.apple.com/WebObjects/MZStore.woa/wa/viewContentsUserReviews?id={V.APP}&pageNumber=0&sortOrdering=4&onlyLatestVersion=false&type=Purple+Software",
         {"X-Apple-Store-Front": "143441-1,29", "User-Agent": "AppStore/2.0 iOS/17.0 model/iPhone15,2 hwp/t8120 build/21A329 (6; dt:289)"}),
        ("customer_reviews_dataOnly_us", f"https://itunes.apple.com/us/customer-reviews/id{V.APP}?dataOnly=true&displayable-kind=11&appVersion=all",
         {"Accept": "application/json"}),
    ]
    for name, url, hdr in tests:
        st, b = V.get(url, "en-US", tries=1, headers=hdr)
        head = b[:500].decode("utf-8", "replace")
        res.append({"name": name, "url": url, "http": st, "bytes": len(b), "head": head})
        print("classic", name, st, len(b), head[:150].replace("\n", " "))
        time.sleep(2)
    OUT["classic_review_endpoints"] = res


def site_links():
    res = []
    for name, url in (("getcolora_home", "https://getcolora.com/"), ("getcolora_support", "https://getcolora.com/support"),
                      ("linktree_didiplums", "https://linktr.ee/didiplums")):
        st, b = V.get(url, "en-US", accept="text/html")
        txt = b.decode("utf-8", "replace")
        links = sorted(set(re.findall(r"https?://(?:apps\.apple\.com|itunes\.apple\.com)[^\"'\s<>\\]+", txt)))
        ppid = re.findall(r"[?&]ppid=[0-9a-f-]+", txt)
        res.append({"name": name, "url": url, "http": st, "bytes": len(b), "apple_links": links[:20], "ppid_hits": ppid[:5]})
        print("site", name, st, len(b), links[:5], ppid[:3])
        time.sleep(1.5)
    OUT["site_links"] = res


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for fn in (dev_lookup, charts, classic_reviews, site_links):
        try:
            fn()
        except Exception as e:  # noqa: BLE001
            OUT[fn.__name__ + "_error"] = repr(e)
            print("ERR", fn.__name__, repr(e))
    (V.VERIFY / "v08_misc.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
