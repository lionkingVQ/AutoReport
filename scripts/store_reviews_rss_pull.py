#!/usr/bin/env python3
"""Kéo ĐÁNH GIÁ CÓ CHỮ trên App Store theo TỪNG CỬA HÀNG NƯỚC — cho cả app đối thủ.

WHY this exists: muốn biết người dùng ở một nước muốn gì thì phải đọc lời họ viết. Với app
của mình, `asc_reviews_export.py` đọc được qua khoá App Store Connect. Nhưng khi sản phẩm còn
nhỏ ở nước đó, mẫu quá mỏng để kết luận (đo một sản phẩm trong danh mục: 69 đánh giá có chữ
trong 17 tháng, phần lớn nước chỉ 1–2 cái). Đánh giá của ĐỐI THỦ trong cùng ngành, cùng nước, là nguồn định tính lớn hơn
nhiều lần và vẫn là lời người thật — chỉ khác ở chỗ họ nói về sản phẩm khác, nên phải đọc như
tiếng nói của NGÀNH ở nước đó, không phải phản hồi về sản phẩm mình.

Nguồn là RSS công khai của Apple (`itunes.apple.com/<cc>/rss/customerreviews`), không cần khoá,
không cần tài khoản. Apple giới hạn 10 trang × 50 đánh giá = tối đa 500 mỗi cửa hàng, và chỉ
trả đánh giá của các bản gần đây.

Đọc số thế nào:
  * Đây là đánh giá CÓ CHỮ. Phân bố sao ở đây KHÁC phân bố sao của cả cửa hàng — người bực
    mình viết nhiều hơn người hài lòng.
  * Cửa hàng là nước của TÀI KHOẢN App Store, không phải nơi người đó đang sống.
  * Số đếm theo tháng KHÔNG đọc được thành xu hướng (Apple chỉ giữ đánh giá của bản gần đây).

Output: Raw Data/Market Metrics/<ngành>/<năm>/StoreReviews/rss_reviews_<app>_<cc>.csv
        + rss_reviews_index.csv (sổ độ phủ: mỗi cửa hàng lấy được bao nhiêu, từ ngày nào)

CLI:
  python scripts/store_reviews_rss_pull.py --product <MÃ> --apps <id đối thủ 1>,<id đối thủ 2> --countries gb,ca,au
  python scripts/store_reviews_rss_pull.py --product <MÃ> --apps <id app nhà mình> --countries gb,ca,au --pages 5
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import focus, raw_dir  # noqa: E402

PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
RSS = ("https://itunes.apple.com/{cc}/rss/customerreviews/page={page}/id={app}"
       "/sortby=mostrecent/json")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")


def fetch(url: str, tries: int = 3) -> dict | None:
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 404):
                return None
            time.sleep(1.5 * (attempt + 1))
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return None


def entries_of(payload: dict) -> list[dict]:
    feed = (payload or {}).get("feed") or {}
    raw = feed.get("entry") or []
    if isinstance(raw, dict):
        raw = [raw]
    out = []
    for item in raw:
        if "im:rating" not in item:      # mục đầu tiên là thông tin app, không phải đánh giá
            continue
        out.append({
            "review_id": ((item.get("id") or {}).get("label") or "").strip(),
            "rating": ((item.get("im:rating") or {}).get("label") or "").strip(),
            "title": ((item.get("title") or {}).get("label") or "").strip(),
            "content": ((item.get("content") or {}).get("label") or "").strip().replace("\n", " "),
            "author": (((item.get("author") or {}).get("name") or {}).get("label") or "").strip(),
            "app_version": ((item.get("im:version") or {}).get("label") or "").strip(),
            "vote_sum": ((item.get("im:voteSum") or {}).get("label") or "").strip(),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (hoặc biến môi trường PROJECT_CODE)")
    ap.add_argument("--apps", required=True, help="App Store id, cách nhau bằng dấu phẩy")
    ap.add_argument("--countries", required=True, help="mã nước 2 ký tự, cách nhau bằng dấu phẩy")
    ap.add_argument("--pages", type=int, default=10, help="số trang mỗi cửa hàng (tối đa 10)")
    ap.add_argument("--out", default="", help="thư mục đích (mặc định: theo dọc ngành của sản phẩm)")
    args = ap.parse_args()

    apps = [a.strip() for a in args.apps.split(",") if a.strip()]
    countries = [c.strip().lower() for c in args.countries.split(",") if c.strip()]
    pages = max(1, min(args.pages, 10))

    out_dir = (Path(args.out) if args.out
               else raw_dir("Market Metrics", str(date.today().year), "StoreReviews", code=PROJECT))
    out_dir.mkdir(parents=True, exist_ok=True)

    index_rows = []
    for app in apps:
        for cc in countries:
            rows, seen = [], set()
            for page in range(1, pages + 1):
                payload = fetch(RSS.format(cc=cc, page=page, app=app))
                if not payload:
                    break
                batch = entries_of(payload)
                if not batch:
                    break
                fresh = [r for r in batch if r["review_id"] and r["review_id"] not in seen]
                if not fresh:
                    break
                for r in fresh:
                    seen.add(r["review_id"])
                rows.extend(fresh)
                time.sleep(0.4)

            status = "ok" if rows else "khong co danh gia"
            if rows:
                dest = out_dir / f"rss_reviews_{app}_{cc}.csv"
                cols = ["app_id", "country", "review_id", "rating", "title", "content",
                        "author", "app_version", "vote_sum"]
                with dest.open("w", encoding="utf-8", newline="") as fh:
                    writer = csv.DictWriter(fh, fieldnames=cols)
                    writer.writeheader()
                    for r in rows:
                        writer.writerow({"app_id": app, "country": cc.upper(), **r})
                stars = [int(r["rating"]) for r in rows if r["rating"].isdigit()]
                avg = round(sum(stars) / len(stars), 2) if stars else ""
                low = sum(1 for s in stars if s <= 2)
            else:
                avg, low = "", 0
            index_rows.append({"app_id": app, "country": cc.upper(), "n_reviews": len(rows),
                               "avg_rating": avg, "n_1_2_sao": low, "status": status})
            print(f"  {app} · {cc.upper():3} · {len(rows):4} đánh giá"
                  + (f" · TB {avg}★ · {low} cái 1–2★" if rows else " · không có"))

    index_path = out_dir / "rss_reviews_index.csv"
    write_header = not index_path.exists()
    with index_path.open("a", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["app_id", "country", "n_reviews", "avg_rating",
                                                "n_1_2_sao", "status"])
        if write_header:
            writer.writeheader()
        writer.writerows(index_rows)

    total = sum(r["n_reviews"] for r in index_rows)
    print(f"\n✓ {total} đánh giá trên {len(index_rows)} cửa hàng → {out_dir.relative_to(ROOT)}")
    print("Đọc: đây là đánh giá CÓ CHỮ (người bực viết nhiều hơn người hài lòng), cửa hàng là "
          "nước của TÀI KHOẢN App Store, và Apple chỉ giữ đánh giá của các bản gần đây.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
