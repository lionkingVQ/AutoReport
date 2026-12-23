"""V04 — ĐƯỜNG ĐỘC LẬP: đánh giá có chữ ở MỌI cửa hàng có lượt đánh giá (kết quả V03), cả cửa hàng ngoài 27 của agent thu thập.
Mỗi cửa hàng: (a) trang apps.apple.com (đánh giá nhúng + histogram sao + phản hồi nhà phát triển), (b) RSS customerreviews (thử nhiều biến thể, tối đa 4 lần).
usage: python -I -X utf8 v04_reviews_all.py [cc,cc,...]   (mặc định: mọi cửa hàng userRatingCount>0 trong v03_allstores_lookup.csv)
Ghi: <verify>/v04_text_reviews_all.csv (KHÔNG tên người), <verify>/v04_store_ratings.csv
"""
import csv
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

NS = {"a": "http://www.w3.org/2005/Atom", "im": "http://itunes.apple.com/rss"}
COLLECTOR = set("us gb ca au nz ie de at ch fr be es mx it nl se fi no dk br pt jp kr sg ph in za".split())
LANG_BY = {"us": "en-US", "gb": "en-GB", "ca": "en-CA", "au": "en-AU", "nz": "en-NZ", "ie": "en-IE", "de": "de-DE", "at": "de-AT",
           "ch": "de-CH", "fr": "fr-FR", "be": "fr-BE", "es": "es-ES", "mx": "es-MX", "it": "it-IT", "nl": "nl-NL", "se": "sv-SE",
           "fi": "fi-FI", "no": "nb-NO", "dk": "da-DK", "br": "pt-BR", "pt": "pt-PT", "jp": "ja-JP", "kr": "ko-KR"}


def rss_try(cc):
    variants = [
        f"https://itunes.apple.com/{cc}/rss/customerreviews/page=1/id={V.APP}/sortby=mostrecent/xml",
        f"https://itunes.apple.com/{cc}/rss/customerreviews/id={V.APP}/sortby=mostrecent/xml",
        f"https://itunes.apple.com/rss/customerreviews/id={V.APP}/sortby=mostrecent/xml?cc={cc}",
        f"https://itunes.apple.com/{cc}/rss/customerreviews/id={V.APP}/sortby=mostrecent/json",
    ]
    for att in range(4):
        url = variants[att % len(variants)]
        st, b = V.get(url, "en-US", tries=1)
        rows = []
        try:
            if url.endswith("json"):
                import json
                j = json.loads(b.decode("utf-8", "replace"))
                ent = (j.get("feed") or {}).get("entry") or []
                if isinstance(ent, dict):
                    ent = [ent]
                for e in ent:
                    rows.append({"review_id": (e.get("id") or {}).get("label", ""), "rating": (e.get("im:rating") or {}).get("label", ""),
                                 "version": (e.get("im:version") or {}).get("label", ""), "updated": (e.get("updated") or {}).get("label", ""),
                                 "title": (e.get("title") or {}).get("label", ""), "content": (e.get("content") or {}).get("label", "")})
            else:
                root = ET.fromstring(b)
                for e in root.findall("a:entry", NS):
                    rows.append({"review_id": e.findtext("a:id", default="", namespaces=NS), "rating": e.findtext("im:rating", default="", namespaces=NS),
                                 "version": e.findtext("im:version", default="", namespaces=NS), "updated": e.findtext("a:updated", default="", namespaces=NS),
                                 "title": e.findtext("a:title", default="", namespaces=NS), "content": e.findtext("a:content", default="", namespaces=NS) or ""})
        except Exception:  # noqa: BLE001
            rows = []
        time.sleep(1.6)
        if rows:
            return rows, att + 1
    return [], 4


def main(stores):
    out_rev = []
    out_store = []
    for cc in stores:
        lang = LANG_BY.get(cc, "en-US")
        st, pb = V.get(f"https://apps.apple.com/{cc}/app/id{V.APP}", lang, accept="text/html")
        page = V.parse_page(pb.decode("utf-8", "replace"))
        time.sleep(1.4)
        rows_page = V.extract_reviews(page) if page else []
        ratings = {}
        if page:
            pr = (((page.get("shelfMapping") or {}).get("productRatings") or {}).get("items") or [{}])[0]
            ratings = {"avg": pr.get("ratingAverage"), "total": pr.get("totalNumberOfRatings"), "counts_5to1": pr.get("ratingCounts")}
        rss_rows, att = rss_try(cc)
        out_store.append({"cc": cc, "in_collector_27": cc in COLLECTOR, "page_http": st, "page_total_ratings": ratings.get("total"),
                          "page_avg": ratings.get("avg"), "hist_5to1": "/".join(str(x) for x in (ratings.get("counts_5to1") or [])),
                          "page_embedded_reviews": len(rows_page), "rss_entries": len(rss_rows), "rss_attempts": att, "fetched_utc": V.utcnow()})
        merged = {}
        for r in rows_page:
            merged[r["review_id"]] = {"storefront": cc, "review_id": r["review_id"], "date_utc": r["date_utc"], "rating": r["rating"],
                                      "title": r["title"], "content": r["content"], "version": "", "dev_response_date": r["dev_response_date"],
                                      "dev_response_text": r["dev_response_text"], "sources": "page"}
        for r in rss_rows:
            rid = r["review_id"]
            if rid in merged:
                merged[rid]["version"] = r["version"]
                merged[rid]["sources"] += "+rss"
            else:
                merged[rid] = {"storefront": cc, "review_id": rid, "date_utc": r["updated"], "rating": r["rating"], "title": r["title"],
                               "content": r["content"], "version": r["version"], "dev_response_date": "", "dev_response_text": "", "sources": "rss"}
        out_rev.extend(merged.values())
        print(cc, "page", st, "ratings", ratings.get("total"), "embedded", len(rows_page), "rss", len(rss_rows), "att", att, flush=True)
    V.write_csv(V.VERIFY / "v04_store_ratings.csv", out_store)
    V.write_csv(V.VERIFY / "v04_text_reviews_all.csv", out_rev,
                ["storefront", "review_id", "date_utc", "rating", "title", "content", "version", "dev_response_date", "dev_response_text", "sources"])
    print("text reviews found:", len(out_rev))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 1:
        stores = sys.argv[1].split(",")
    else:
        stores = []
        with (V.VERIFY / "v03_allstores_lookup.csv").open(encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                try:
                    if int(r["userRatingCount"] or 0) > 0:
                        stores.append(r["cc"])
                except ValueError:
                    pass
    print("stores:", len(stores), stores)
    main(stores)
