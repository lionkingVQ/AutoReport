"""Liệt kê đánh giá CÔNG KHAI của app.getcolora.android trên Google Play qua thư viện google-play-scraper (đã cài sẵn trong repo).
- Quét nhiều cặp (lang, country) và 3 kiểu sắp xếp; gộp trùng theo reviewId.
- KHÔNG lưu tên / ảnh đại diện / id người viết (luật dữ liệu cá nhân): chỉ giữ sao, ngày (UTC), phiên bản, thumbs-up, nội dung, trả lời của nhà phát triển.
- Ghi: <play>/play_reviews_20261103.csv ; <play>/play_reviews_coverage_20261103.csv (mỗi lần gọi trả bao nhiêu).
usage: python -I -X utf8 collect_play_reviews.py
"""
import csv
import hashlib
import pathlib
import time
from datetime import datetime, timezone

from google_play_scraper import Sort, reviews

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
PKG = "app.getcolora.android"
COMBOS = [("en", "us"), ("en", "gb"), ("en", "ca"), ("en", "au"), ("en", "in"), ("en", "ie"), ("en", "nz"), ("en", "ph"),
          ("de", "de"), ("fr", "fr"), ("es", "es"), ("es", "mx"), ("pt", "br"), ("ja", "jp"), ("vi", "vn"),
          ("it", "it"), ("ru", "ru"), ("ko", "kr"), ("zh", "cn"), ("tr", "tr"), ("id", "id"), ("th", "th"),
          ("pl", "pl"), ("nl", "nl"), ("sv", "se"), ("ar", "sa"), ("hi", "in")]
SORTS = [("NEWEST", Sort.NEWEST), ("MOST_RELEVANT", Sort.MOST_RELEVANT), ("RATING", Sort.RATING)]


def to_utc(dt):
    # google-play-scraper trả datetime "naive" theo giờ máy; .timestamp() đưa về epoch đúng cùng quy ước
    return datetime.fromtimestamp(dt.timestamp(), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if dt else ""


seen, coverage = {}, []
for lang, country in COMBOS:
    for sname, sort in SORTS:
        if sname != "NEWEST" and (lang, country) not in (("en", "us"),):
            continue  # kiểu sắp xếp khác chỉ cần thử ở en/us (kết quả nhỏ)
        err, n = "", 0
        try:
            res, _tok = reviews(PKG, lang=lang, country=country, sort=sort, count=200)
            n = len(res)
            for r in res:
                rid = r.get("reviewId", "")
                if rid and rid not in seen:
                    seen[rid] = {
                        "review_id_hash": hashlib.sha1(rid.encode()).hexdigest()[:10],
                        "first_seen_query": f"{lang}-{country}/{sname}",
                        "stars": r.get("score"), "date_utc": to_utc(r.get("at")),
                        "app_version": r.get("reviewCreatedVersion") or "", "thumbs_up": r.get("thumbsUpCount"),
                        "text": (r.get("content") or "").replace("\r", " ").replace("\n", " "),
                        "developer_reply_text": (r.get("replyContent") or "").replace("\n", " "),
                        "developer_reply_date_utc": to_utc(r.get("repliedAt")),
                    }
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {str(e)[:200]}"
        coverage.append([lang, country, sname, n, err, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")])
        print(lang, country, sname, n, err)
        time.sleep(1.5)

rows = sorted(seen.values(), key=lambda x: x["date_utc"])
with open(PLAY_DIR / "play_reviews_20261103.csv", "w", newline="", encoding="utf-8-sig") as fh:
    cols = ["review_id_hash", "first_seen_query", "stars", "date_utc", "app_version", "thumbs_up", "text",
            "developer_reply_text", "developer_reply_date_utc"]
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
with open(PLAY_DIR / "play_reviews_coverage_20261103.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["lang", "country", "sort", "reviews_returned", "error", "queried_at_utc"])
    w.writerows(coverage)
print("UNIQUE REVIEWS:", len(rows), [(r["date_utc"], r["stars"], r["app_version"]) for r in rows])
