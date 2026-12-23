"""V13 — ĐƯỜNG MỚI cho mục "blocked: danh sách đánh giá đầy đủ + phản hồi nhà phát triển":
endpoint iTunes cũ CÔNG KHAI (không token, không đăng nhập):
  (a) https://itunes.apple.com/<cc>/customer-reviews/id<APP>?dataOnly=true&displayable-kind=11   → totalNumberOfReviews, ratingCount, histogram (Apple tự khai)
  (b) https://itunes.apple.com/WebObjects/MZStore.woa/wa/userReviewsRow?id=<APP>&displayable-kind=11&startIndex=0&endIndex=50&sort=4&appVersion=all → danh sách đánh giá (MỚI NHẤT trước) + developerResponse
Header: X-Apple-Store-Front: <storefrontId>-<languageId>,29 ; User-Agent iTunes.
Lược tên người dùng, URL hồ sơ, URL báo cáo: chỉ giữ id, ngày, sao, tiêu đề, nội dung, isEdited, phiếu bầu, phản hồi nhà phát triển.
usage: python -I -X utf8 v13_legacy_reviews.py [cc,cc,...]
Ghi: <verify>/v13_legacy_meta_by_store.csv, <verify>/v13_legacy_reviews_all.csv
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

UA = "iTunes/12.12.4 (Windows; Microsoft Windows 10) AppleWebKit/7611.1022.4001.1"
SF = {"us": 143441, "gb": 143444, "ca": 143455, "au": 143460, "nz": 143461, "ie": 143449, "de": 143443, "at": 143445, "ch": 143459,
      "fr": 143442, "be": 143446, "es": 143454, "mx": 143468, "it": 143450, "nl": 143452, "se": 143456, "fi": 143447, "no": 143457,
      "dk": 143458, "br": 143503, "pt": 143453, "jp": 143462, "kr": 143466, "sg": 143464, "ph": 143474, "ar": 143505, "cl": 143483,
      "co": 143501, "cr": 143495, "cz": 143489, "gr": 143448, "lv": 143508, "ro": 143487, "sk": 143496, "th": 143475}
LANGS = (1, 2, 6, 9, 27, 3, 4, 5, 8, 12, 18, 20, 28, 7, 10, 11, 13, 14, 15, 16, 17, 19, 21, 22, 23, 24, 25, 26, 29, 30)
DROP = {"name", "viewUsersUserReviewsUrl", "voteUrl", "reportConcernUrl", "reportConcernReasons", "reportConcernExplanation"}


def hdr(sf, lang):
    return {"X-Apple-Store-Front": f"{sf}-{lang},29", "User-Agent": UA}


def main(stores):
    meta_rows, rev_rows = [], []
    for cc in stores:
        sf = SF.get(cc)
        if not sf:
            continue
        meta = None
        used = None
        for lang in LANGS:
            st, b = V.get(f"https://itunes.apple.com/{cc}/customer-reviews/id{V.APP}?dataOnly=true&displayable-kind=11", "en-US", tries=1, headers=hdr(sf, lang))
            if st == 200 and b[:1] == b"{":
                try:
                    meta = json.loads(b.decode("utf-8"))
                    used = lang
                    break
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(0.6)
        time.sleep(1.0)
        if not meta:
            meta_rows.append({"cc": cc, "http_ok": False})
            print(cc, "meta FAIL", flush=True)
            continue
        n = meta.get("totalNumberOfReviews")
        meta_rows.append({"cc": cc, "http_ok": True, "lang_id": used, "totalNumberOfReviews": n, "ratingCount": meta.get("ratingCount"),
                          "hist_1to5": "/".join(str(x) for x in (meta.get("ratingCountList") or [])), "ratingAverage": meta.get("ratingAverage"),
                          "fetched_utc": V.utcnow()})
        got = 0
        if n:
            url = (f"https://itunes.apple.com/WebObjects/MZStore.woa/wa/userReviewsRow?id={V.APP}&displayable-kind=11"
                   f"&startIndex=0&endIndex=50&sort=4&appVersion=all")
            st, b = V.get(url, "en-US", tries=1, headers=hdr(sf, used))
            try:
                j = json.loads(b.decode("utf-8"))
                for r in j.get("userReviewList", []):
                    dr = r.get("developerResponse") or {}
                    rev_rows.append({"storefront": cc, "review_id": r.get("userReviewId"), "date_utc": r.get("date"), "rating": r.get("rating"),
                                     "title": r.get("title"), "content": r.get("body"), "is_edited": r.get("isEdited"),
                                     "vote_count": r.get("voteCount"), "dev_response_modified_utc": dr.get("modified", ""),
                                     "dev_response_text": dr.get("body", "")})
                    got += 1
            except Exception as e:  # noqa: BLE001
                print(cc, "rows parse err", repr(e)[:80], st, len(b))
            time.sleep(1.2)
        print(cc, "lang", used, "totalNumberOfReviews", n, "ratingCount", meta.get("ratingCount"), "rows", got, flush=True)
    V.write_csv(V.VERIFY / "v13_legacy_meta_by_store.csv", meta_rows)
    V.write_csv(V.VERIFY / "v13_legacy_reviews_all.csv", rev_rows,
                ["storefront", "review_id", "date_utc", "rating", "title", "content", "is_edited", "vote_count", "dev_response_modified_utc", "dev_response_text"])
    print("meta rows", len(meta_rows), "review rows", len(rev_rows))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    stores = sys.argv[1].split(",") if len(sys.argv) > 1 else list(SF.keys())
    main(stores)
