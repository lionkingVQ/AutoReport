"""V01 — tải lại ĐỘC LẬP lookup + trang App Store (us, ca, es, gb) để đối chiếu mục của agent thu thập.
usage: python -I -X utf8 v01_core.py
Ghi: <MEDIA>/core/*.json  và  <verify>/v01_core_summary.json
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

LANG = {"us": "en-US", "ca": "en-CA", "es": "es-ES", "gb": "en-GB"}
OUT = V.MEDIA / "core"
OUT.mkdir(parents=True, exist_ok=True)


def scrub(obj):
    if isinstance(obj, dict):
        return {k: ("[đã lược]" if k in ("reviewerName", "dateAuthorText") else scrub(v))
                for k, v in obj.items() if k != "author"}
    if isinstance(obj, list):
        return [scrub(x) for x in obj]
    return obj


def main():
    summary = {"fetched_utc": V.utcnow(), "stores": {}}
    for cc, lang in LANG.items():
        st, b = V.get(f"https://itunes.apple.com/lookup?id={V.APP}&country={cc}", lang)
        (OUT / f"lookup_{cc}.json").write_bytes(b)
        lk = {}
        try:
            r = json.loads(b.decode("utf-8"))["results"][0]
            lk = {k: r.get(k) for k in (
                "trackName", "version", "currentVersionReleaseDate", "releaseDate", "userRatingCount",
                "averageUserRating", "userRatingCountForCurrentVersion", "price", "contentAdvisoryRating",
                "primaryGenreName", "genres", "sellerName", "artistName", "fileSizeBytes", "minimumOsVersion",
                "languageCodesISO2A", "bundleId", "trackViewUrl", "formattedPrice", "sellerUrl")}
            lk["releaseNotes_head"] = (r.get("releaseNotes") or "")[:200]
            lk["description_head"] = (r.get("description") or "")[:300]
            lk["n_screens_iphone"] = len(r.get("screenshotUrls") or [])
            lk["n_screens_ipad"] = len(r.get("ipadScreenshotUrls") or [])
        except Exception as e:  # noqa: BLE001
            lk = {"error": repr(e)}
        time.sleep(1.2)
        st2, pb = V.get(f"https://apps.apple.com/{cc}/app/id{V.APP}", lang, accept="text/html")
        txt = pb.decode("utf-8", "replace")
        page = V.parse_page(txt)
        info = {"lookup_http": st, "page_http": st2, "page_bytes": len(pb), "lookup": lk}
        if page:
            sm = page.get("shelfMapping", {})
            info["shelf_keys"] = sorted(sm.keys())
            info["title"] = page.get("title")
            lock = page.get("lockup") or {}
            info["subtitle"] = lock.get("subtitle")
            info["isEditorsChoice"] = lock.get("isEditorsChoice")
            pr = ((sm.get("productRatings") or {}).get("items") or [{}])[0]
            info["ratings"] = {"avg": pr.get("ratingAverage"), "total": pr.get("totalNumberOfRatings"),
                               "counts_5to1": pr.get("ratingCounts")}
            mv = ((sm.get("mostRecentVersion") or {}).get("items") or [{}])[0]
            info["mostRecentVersion"] = {"version": mv.get("primarySubtitle"), "date": mv.get("secondarySubtitle"),
                                         "text": (mv.get("text") or "")[:400]}
            info["reviews"] = V.extract_reviews(page)
            iap = []
            for it in (sm.get("information") or {}).get("items", []):
                if it.get("title") == "In-App Purchases":
                    for x in it.get("items", []):
                        if x.get("$kind") == "textPair":
                            iap.append((x.get("leadingText"), x.get("trailingText")))
            info["iap_list"] = iap
            desc = (sm.get("description") or {}).get("items", [{}])
            info["description_head"] = json.dumps(desc[0], ensure_ascii=False)[:700] if desc else ""
            shots = {}
            for key in ("product_media_phone_", "product_media_pad_"):
                urls = []
                for it in (sm.get(key) or {}).get("items", []):
                    sc = it.get("screenshot") or {}
                    urls.append((sc.get("template"), sc.get("width"), sc.get("height")))
                shots[key] = urls
            info["screens"] = shots
            ribbon = []
            for it in (sm.get("informationRibbon") or {}).get("items", []):
                ribbon.append({k: it.get(k) for k in ("$kind", "type", "heading", "rankingText", "ratingText", "caption", "text", "title") if k in it})
            info["ribbon"] = ribbon
            (OUT / f"page_{cc}_scrubbed.json").write_text(
                json.dumps(scrub(page), ensure_ascii=False), encoding="utf-8")
        summary["stores"][cc] = info
        print(cc, st, st2, len(pb), "reviews:", len(info.get("reviews", [])))
        time.sleep(1.5)
    (V.VERIFY / "v01_core_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
