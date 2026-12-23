"""V06 — ĐƯỜNG ĐỘC LẬP: đọc trang listing App Store ở MỌI cửa hàng có app (V03: 115) để so:
tên, phụ đề, dòng quảng bá (đầu mô tả), danh sách IAP hiển thị, tập ảnh store (UUID tài sản iPhone/iPad), shelf appEvents/featuredIn/editorsChoice,
phiên bản, histogram sao.  Tìm: bộ ảnh bản địa hoá khác bộ US, SKU IAP mới, sự kiện, huy hiệu hạng.
usage: python -I -X utf8 v06_listing_all.py [cc,cc,...]
Ghi <verify>/v06_listing_all.csv, <verify>/v06_iap_union.csv, <verify>/v06_screens_by_store.csv
Không lưu tên người dùng.
"""
import csv
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

LANG_BY = {"us": "en-US", "gb": "en-GB", "ca": "en-CA", "au": "en-AU", "nz": "en-NZ", "ie": "en-IE", "de": "de-DE", "at": "de-AT",
           "ch": "de-CH", "fr": "fr-FR", "be": "fr-BE", "es": "es-ES", "mx": "es-MX", "it": "it-IT", "nl": "nl-NL", "se": "sv-SE",
           "fi": "fi-FI", "no": "nb-NO", "dk": "da-DK", "br": "pt-BR", "pt": "pt-PT", "jp": "ja-JP", "kr": "ko-KR"}
UUID_RE = re.compile(r"/v4/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}/([0-9a-f-]{36})/")


NAME_RE = re.compile(r"/v4/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f-]{36}/([^/]+)/")


def uuids(items):
    out = []
    for it in items or []:
        sc = it.get("screenshot") or {}
        m = UUID_RE.search(sc.get("template") or "")
        out.append(m.group(1) if m else "?")
    return out


def names(items):
    out = []
    for it in items or []:
        sc = it.get("screenshot") or {}
        m = NAME_RE.search(sc.get("template") or "")
        out.append(m.group(1) if m else "?")
    return out


def main(stores):
    rows, iap_union, screens = [], {}, []
    for cc in stores:
        lang = LANG_BY.get(cc, "en-US")
        st, pb = V.get(f"https://apps.apple.com/{cc}/app/id{V.APP}", lang, accept="text/html")
        page = V.parse_page(pb.decode("utf-8", "replace"))
        time.sleep(1.2)
        if not page:
            rows.append({"cc": cc, "page_http": st, "note": "không parse được"})
            print(cc, st, "no page", flush=True)
            continue
        sm = page.get("shelfMapping", {})
        lock = page.get("lockup") or {}
        desc = ((sm.get("description") or {}).get("items") or [{}])[0].get("paragraph", {}).get("text", "") or ""
        promo = desc.split("\n\n")[0].replace("\n", " ")[:300]
        pr = ((sm.get("productRatings") or {}).get("items") or [{}])[0]
        mv = ((sm.get("mostRecentVersion") or {}).get("items") or [{}])[0]
        iap = []
        for it in (sm.get("information") or {}).get("items", []):
            for x in it.get("items", []) or []:
                if x.get("$kind") == "textPair" and re.search(r"\d", x.get("trailingText") or ""):
                    iap.append((x.get("leadingText"), x.get("trailingText")))
        phone = uuids((sm.get("product_media_phone_") or {}).get("items"))
        pad = uuids((sm.get("product_media_pad_") or {}).get("items"))
        phone_n = names((sm.get("product_media_phone_") or {}).get("items"))
        pad_n = names((sm.get("product_media_pad_") or {}).get("items"))
        badge = [it.get("rankingText") or it.get("heading") for it in (sm.get("informationRibbon") or {}).get("items", []) if it.get("type") in ("chart", "ranking", "editorsChoice")]
        shelves = sorted(sm.keys())
        rows.append({
            "cc": cc, "page_http": st, "title": page.get("title"), "subtitle": lock.get("subtitle"), "promo_line": promo,
            "editors_choice": lock.get("isEditorsChoice"),
            "has_appEvents_shelf": "appEvents" in sm, "has_featuredIn_shelf": "featuredIn" in sm, "has_editorsChoice_shelf": "editorsChoice" in sm,
            "has_subscriptions_shelf": "subscriptions" in sm, "has_inAppPurchases_shelf": "inAppPurchases" in sm,
            "ribbon_badges": " | ".join(str(b) for b in badge),
            "ratings_total": pr.get("totalNumberOfRatings"), "hist_5to1": "/".join(str(x) for x in (pr.get("ratingCounts") or [])),
            "version_text": mv.get("primarySubtitle"), "version_date": mv.get("secondarySubtitle"),
            "n_phone": len(phone), "n_pad": len(pad), "phone_uuids": ",".join(phone), "pad_uuids": ",".join(pad),
            "phone_names": ",".join(phone_n), "pad_names": ",".join(pad_n),
            "iap_n": len(iap), "iap": " ; ".join(f"{a}={b}" for a, b in iap), "desc_len": len(desc),
            "shelves": ",".join(shelves),
        })
        for a, b in iap:
            iap_union.setdefault(a, {})[cc] = b
        screens.append({"cc": cc, "phone": phone, "pad": pad})
        print(cc, st, "title:", page.get("title"), "| iap", len(iap), "| phone", len(phone), "pad", len(pad), flush=True)
    V.write_csv(V.VERIFY / "v06b_listing_all.csv", rows)
    with (V.VERIFY / "v06b_iap_union.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["iap_name", "n_storefronts", "prices_by_storefront"])
        for k, v in sorted(iap_union.items(), key=lambda kv: -len(kv[1])):
            w.writerow([k, len(v), " ".join(f"{c}:{p}" for c, p in sorted(v.items()))])
    # so tập ảnh với US
    base = next((s for s in screens if s["cc"] == "us"), None)
    out = []
    for s in screens:
        out.append({"cc": s["cc"], "phone_same_as_us": (s["phone"] == base["phone"]) if base else "", "pad_same_as_us": (s["pad"] == base["pad"]) if base else "",
                    "n_phone": len(s["phone"]), "n_pad": len(s["pad"]),
                    "phone_overlap_with_us": len(set(s["phone"]) & set(base["phone"])) if base else "",
                    "pad_overlap_with_us": len(set(s["pad"]) & set(base["pad"])) if base else ""})
    V.write_csv(V.VERIFY / "v06b_screens_by_store.csv", out)
    print("done; IAP names union:", len(iap_union))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 1:
        stores = sys.argv[1].split(",")
    else:
        stores = []
        with (V.VERIFY / "v03_allstores_lookup.csv").open(encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                if str(r.get("resultCount")) == "1":
                    stores.append(r["cc"])
    print("stores:", len(stores))
    main(stores)
