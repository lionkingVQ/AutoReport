#!/usr/bin/env python3
"""TikTok Commercial Content Library: lấy TOÀN BỘ kết quả (phân trang) cho các truy vấn liên quan Colora trong hai khoảng
'Last shown date' — (A) 13/10–03/11/2026 (mọi quảng cáo còn hiển thị từ 13/10) và (B) 01/01–12/10/2026 (neo trước cửa sổ) —
mọi vùng ('region=all'), mọi trạng thái; lưu bản ghi thô và in các bản ghi có chữ 'colora' trong tên nhà QC/tiêu đề.

Chạy:  python ttccl_colora.py [truy_vấn ...]
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_session as S  # noqa: E402

RAW = Path(__file__).resolve().parent.parent / "_raw" / "ttccl_full"
RAW.mkdir(parents=True, exist_ok=True)
MATCH = re.compile(r"colora(?!d)|\bume\s?labs\b|\baf\s?10\b|didi\s?plums|getcolora", re.I)


def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s)[:40]


def main():
    queries = sys.argv[1:] or ["Colora", "Colora app", "getcolora", "Ume Labs", "AF10"]
    wins = {
        "A_13oct_3nov": (S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)),
        "B_1jan_12oct": (S.epoch(2026, 1, 1), S.epoch(2026, 10, 12, 23, 59, 59)),
    }
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Colora")
        print("tiêu đề bắt được:", bool(ses.headers))
        for q in queries:
            for wname, (s, e) in wins.items():
                recs, total, errs = ses.search_all("all", q, s, e, ad_status=0, max_pages=60)
                fn = RAW / f"{slug(q)}__{wname}.json"
                fn.write_text(json.dumps({"query": q, "window": wname, "start": S.utc(s), "end": S.utc(e), "total": total,
                                          "n": len(recs), "errs": errs, "recs": recs}, ensure_ascii=False, indent=1),
                              encoding="utf-8")
                hits = [r for r in recs if MATCH.search((r.get("name") or "") + " " + (r.get("title") or ""))]
                print(f"[{q!r} {wname}] total={total} lấy={len(recs)} lỗi={errs} khớp-chữ={len(hits)}")
                for r in hits[:40]:
                    print("    ", r["id"], "|", r.get("name"), "|", S.day(r["first_shown_date"]), S.day(r["last_shown_date"]),
                          "|", r.get("estimated_audience"), "|", (r.get("title") or "")[:120].replace("\n", " "))
        ses.close()


if __name__ == "__main__":
    main()
