#!/usr/bin/env python3
"""TikTok Commercial Content Library, tab 'Other commercial content' (nội dung thương mại do nhà sáng tạo đánh dấu):
gọi POST /api/v1/other-commercial-contents/search bằng fetch trong trang, tái dùng tiêu đề x-ccl-str.
Thử tìm theo username (didiplums, colora_app...) VÀ theo tên thương hiệu 'Colora' (trường brand_names) ở mọi nước,
khoảng đăng 13/10–03/11/2026 và 01/01–12/10/2026.

Chạy:  python ttccl_other_search.py
"""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_session as S  # noqa: E402

RAW = Path(__file__).resolve().parent.parent / "_raw" / "ttccl_other"
RAW.mkdir(parents=True, exist_ok=True)

JS = """
async ([url, headers, body]) => {
  const r = await fetch(url, {method: 'POST', headers: headers, body: JSON.stringify(body), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def other_search(ses, query, start_s, end_s, region="all", max_pages=20):
    recs, total, errs, cursor, sid = [], None, [], 0, ""
    for _ in range(max_pages):
        url = f"https://library.tiktok.com/api/v1/other-commercial-contents/search?region={region}&start_time={start_s}&end_time={end_s}"
        body = {"query": query, "order": "posted_date,desc", "cursor": cursor, "size": 36, "search_id": sid}
        res = None
        for i in range(4):
            try:
                res = ses.pg.evaluate(JS, [url, ses.headers, body])
            except Exception as e:  # noqa: BLE001
                res = {"status": -1, "text": f"<<{e}>>"}
            if res["status"] == 200:
                break
            time.sleep(1.5 * (i + 1))
            if i >= 1:
                ses._open()
        if res["status"] != 200:
            errs.append(f"HTTP {res['status']}: {res['text'][:150]}")
            break
        j = json.loads(res["text"])
        total = j.get("total", total)
        data = j.get("data") or []
        recs.extend(data)
        if not j.get("has_more") or not data:
            break
        sid = j.get("search_id", "")
        cursor += 36
        time.sleep(0.6)
    return recs, total, errs


def main():
    wins = {
        "A_13oct_3nov": (S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)),
        "B_1jan_12oct": (S.epoch(2026, 1, 1), S.epoch(2026, 10, 12, 23, 59, 59)),
    }
    queries = ["didiplums", "colora_app", "colora.app", "getcolora", "Colora", "colora"]
    with sync_playwright() as pw:
        ses = S.Session(pw, "Colora")
        for q in queries:
            for wname, (s, e) in wins.items():
                recs, total, errs = other_search(ses, q, s, e)
                (RAW / f"other__{re.sub(r'[^A-Za-z0-9]+', '_', q)}__{wname}.json").write_text(
                    json.dumps({"query": q, "window": wname, "total": total, "n": len(recs), "errs": errs, "recs": recs},
                               ensure_ascii=False, indent=1), encoding="utf-8")
                print(f"[{q!r} {wname}] total={total} lấy={len(recs)} lỗi={errs}")
                for r in recs[:6]:
                    print("    ", r.get("id"), "| creator", (r.get("creator") or {}).get("username"), "| brands", r.get("brand_names"),
                          "| posted", S.utc(r.get("posted_time", 0)), "| views", r.get("video_views"), "| label", r.get("content_label"))
        ses.close()


if __name__ == "__main__":
    main()
