#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — TikTok Commercial Content Library (Ad Library, vùng 'all' = 33 vùng EU/EEA+GB+CH+TR):
đọc lại 'Colora', 'getcolora', 'colora.app', 'AF10', 'Ume Labs', 'Didi Plums', 'didiplums', 'Colora: Adult Coloring Book' cho cửa sổ nghiêm ngặt 13/10-31/10 (UTC)
và cửa sổ 13/10-04/11, query_type 1 (chữ trong quảng cáo) và 2 (tên nhà quảng cáo). Đối chứng Duolingo.
Tái dùng lớp phiên ttccl_session của agent thu thập (chỉ import). KHÔNG lưu tên nhà quảng cáo/người sáng tạo: chỉ đếm + tiêu đề khớp danh tính Colora.
Đầu ra: ../_raw/v2/ttccl_recheck_20261104.json"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import ttccl_session as S  # noqa: E402

RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
# danh tính Colora: KHÔNG tính động từ tiếng Ý/Rô-ma-ni 'colora' đứng một mình
IDENT = re.compile(r"colora:|colora app|getcolora|colora\s*[-–]\s*coloring|colora coloring|colora community|ume\s?labs|\baf10\s*s\.?\s?r|didi\s?plums|real marker feel|never ai|palette generator", re.I)
QUERIES = ["Colora", "getcolora", "colora.app", "AF10", "Ume Labs", "Didi Plums", "didiplums", "Colora: Adult Coloring Book"]


def brief(r):
    return {"title": (r.get("title") or "")[:140], "first": S.day(r["first_shown_date"]) if r.get("first_shown_date") else None,
            "last": S.day(r["last_shown_date"]) if r.get("last_shown_date") else None}


def main():
    wins = {"strict_13_31oct": (S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)), "A_13oct_4nov": (S.epoch(2026, 10, 13), S.epoch(2026, 11, 4, 23, 59, 59))}
    out = {"read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "res": {}, "control": {}}
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Colora")
        print("x-ccl-str bắt được:", bool(ses.headers), flush=True)
        for wname, (s, e) in wins.items():
            for q in QUERIES:
                for qt in ("1", "2"):
                    if wname == "A_13oct_4nov" and q not in ("Colora", "getcolora"):
                        continue
                    recs, total, errs = ses.search_all("all", q, s, e, ad_status=0, query_type=qt, max_pages=12)
                    ident = [brief(r) for r in recs if IDENT.search((r.get("name") or "") + " " + (r.get("title") or ""))]
                    advs = len({(r.get("name") or "") for r in recs})
                    out["res"][f"{wname}|{q}|qt{qt}"] = {"total_reported": total, "n": len(recs), "n_adv": advs, "errs": errs, "ident_hits": ident[:20]}
                    print(f"[{wname} {q!r} qt{qt}] total={total} lấy={len(recs)} nhà QC={advs} khớp-danh-tính-Colora={len(ident)} lỗi={errs}", flush=True)
                    for h in ident[:5]:
                        print("      IDENT:", h, flush=True)
        recs, total, errs = ses.search_all("all", "Duolingo", S.epoch(2026, 10, 23), S.epoch(2026, 10, 31, 23, 59, 59), ad_status=0, max_pages=1)
        out["control"]["Duolingo_23_31oct"] = {"total_reported": total, "n": len(recs), "errs": errs}
        print(f"[control Duolingo 23-31/10] total={total} lấy={len(recs)} lỗi={errs}", flush=True)
        ses.close()
    (RAW / "ttccl_recheck_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
