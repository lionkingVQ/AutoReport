"""v09: dung loader JSON cong khai cua archive beehiiv (?_data=routes/archive&page=N) de lay TOAN BO danh sach (total, tung bai, ngay) -
duong doc lap voi sitemap/HTML cua agent thu thap."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

rows, meta = [], {}
for page in range(1, 8):
    url = f"https://didiplums.beehiiv.com/archive?page={page}&_data=routes%2Farchive"
    r = vlib.fetch(url, label=f"v09_archive_json_{page}", ua="chrome126", tag=f"aj{page}")
    if r["status"] != 200:
        print(page, r["status"], r["text"][:100])
        break
    try:
        j = json.loads(r["text"])
    except Exception as e:  # noqa: BLE001
        print(page, "json error", e)
        break
    pp = j.get("paginatedPosts", {})
    meta[page] = pp.get("pagination")
    posts = pp.get("posts") or pp.get("data") or []
    if page == 1:
        print("top keys:", list(j.keys())[:30])
        print("paginatedPosts keys:", list(pp.keys()))
        if posts:
            print("post keys:", sorted(posts[0].keys()))
    print(page, "n posts", len(posts), "pagination", pp.get("pagination"))
    for p in posts:
        rows.append({"page": page, "slug": p.get("slug"), "created_at": p.get("created_at"), "publish_date": p.get("publish_date"),
                     "web_title": p.get("web_title") or p.get("title"), "status": p.get("status"),
                     "audience": p.get("audience"), "updated_at": p.get("updated_at"),
                     "free_web_content": bool(p.get("free_web_content")), "extra_publish_dates": {k: p[k] for k in p if "date" in k or k.endswith("_at")}})
    if not posts:
        break
print("total rows", len(rows))
for x in rows[:6]:
    print(x["created_at"], x["slug"], x["extra_publish_dates"])
rows_sorted = sorted(rows, key=lambda x: str(x["created_at"]), reverse=True)
print("newest:", rows_sorted[0]["created_at"] if rows_sorted else None, "oldest:", rows_sorted[-1]["created_at"] if rows_sorted else None)
in_window = [x for x in rows if x["created_at"] and "2026-10-13" <= x["created_at"][:10] <= "2026-10-31"]
print("in window 2026-10-13..31:", len(in_window))
after = [x for x in rows if x["created_at"] and x["created_at"][:10] > "2026-10-01"]
print("posts after 2026-10-01:", len(after))
(vlib.VERIFY / "v09_beehiiv_archive_json.json").write_text(json.dumps({"read_utc": vlib.now_utc(), "pagination": meta, "rows": rows_sorted,
                                                                      "in_window": in_window}, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
