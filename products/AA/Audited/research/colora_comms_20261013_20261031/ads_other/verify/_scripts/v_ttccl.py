#!/usr/bin/env python3
"""VERIFY ads_other — TikTok Commercial Content Library (library.tiktok.com), vùng 'all' (33 vùng EU/EEA+GB+CH+TR).
Dùng lại lớp phiên `ttccl_session.py` của agent thu thập (chỉ import, không sửa) để chạy lại:
  (1) 'Colora' cửa sổ nghiêm ngặt 13/10 00:00Z → 31/10 23:59:59Z, ad_status 0 (mọi trạng thái), query_type 1 và 2: lấy HẾT các trang,
      in tổng báo cáo vs số lấy được, tên nhà QC duy nhất, tiêu đề chứa 'colora' (kiểm khoảng hở 33 báo cáo vs 9 lấy được ở bản thu thập);
  (2) đối chứng Duolingo;
  (3) ĐƯỜNG KHÁC — tìm theo NỘI DUNG (không theo tên): các cụm tổng quát về app tô màu trong cửa sổ, liệt kê nhà QC khớp
      'color|colour|coloring|colouring' và bản ghi có dấu hiệu Colora (colora, didi, plums, ohuhu, getcolora, AF10, 'real artist', 'never ai').
Đầu ra: ../_raw/ttccl/*.json (bản ghi thô được lọc: KHÔNG lưu username người dùng thường; tên nhà QC là thương hiệu) + in tóm tắt."""
import datetime as dt
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
COLL = HERE.parents[1] / "_scripts"  # thư mục _scripts của agent thu thập (chỉ đọc)
sys.path.insert(0, str(COLL))
import ttccl_session as S  # noqa: E402

RAW = HERE.parent / "_raw" / "ttccl"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")

SIGN = re.compile(r"colora(?!d)|didi\s?plum|ohuhu|getcolora|\baf\s?10\b|ume\s?labs|real artist|never ai", re.I)
COLORWORD = re.compile(r"colou?r|painting|paint by", re.I)
PHRASES = [
    "coloring app", "colouring app", "coloring book app", "adult coloring", "adult coloring book", "color by number", "colour by number",
    "digital coloring", "coloring game", "paint by number", "marker coloring", "relaxing coloring", "cozy coloring", "coloring community",
    "coloring therapy", "color therapy app", "tap to fill",
]


def brief(r):
    return {"id": r.get("id"), "name": r.get("name"), "title": (r.get("title") or "")[:140], "first": S.day(r["first_shown_date"]) if r.get("first_shown_date") else None,
            "last": S.day(r["last_shown_date"]) if r.get("last_shown_date") else None, "aud": r.get("estimated_audience")}


def main():
    s_win, e_win = S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)
    s_a, e_a = S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)
    out = {"read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "colora": {}, "control": {}, "content": {}}
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Colora")
        print("tiêu đề x-ccl-str bắt được:", bool(ses.headers), flush=True)

        # (1) Colora, 2 cửa sổ × 2 loại truy vấn
        for wname, (s, e) in {"strict_13_31oct": (s_win, e_win), "A_13oct_3nov": (s_a, e_a)}.items():
            for qt in ("1", "2"):
                recs, total, errs = ses.search_all("all", "Colora", s, e, ad_status=0, query_type=qt, max_pages=20)
                names = sorted({(r.get("name") or "") for r in recs})
                sign = [brief(r) for r in recs if SIGN.search((r.get("name") or "") + " " + (r.get("title") or ""))]
                key = f"{wname}|qt{qt}"
                out["colora"][key] = {"total_reported": total, "n": len(recs), "errs": errs, "adv_names": names[:80], "sign_hits": sign[:40]}
                print(f"[Colora {key}] total={total} lấy={len(recs)} lỗi={errs} nhà QC duy nhất={len(names)} dấu hiệu-Colora={len(sign)}", flush=True)
                for r in recs[:60]:
                    print("     ", brief(r), flush=True)
        # (2) đối chứng
        recs, total, errs = ses.search_all("all", "Duolingo", S.epoch(2026, 10, 23), e_win, ad_status=0, max_pages=2)
        out["control"]["Duolingo_23_31oct"] = {"total_reported": total, "n": len(recs), "errs": errs}
        print(f"[control Duolingo 23-31/10] total={total} lấy={len(recs)} lỗi={errs}", flush=True)

        # (3) đường khác: theo nội dung
        for ph in PHRASES:
            for qt in ("2",):
                recs, total, errs = ses.search_all("all", ph, s_win, e_win, ad_status=0, query_type=qt, max_pages=8)
                names = {}
                for r in recs:
                    names.setdefault(r.get("name") or "", 0)
                    names[r.get("name") or ""] += 1
                col_adv = {n: c for n, c in names.items() if COLORWORD.search(n)}
                sign = [brief(r) for r in recs if SIGN.search((r.get("name") or "") + " " + (r.get("title") or ""))]
                out["content"][f"{ph}|qt{qt}"] = {"total_reported": total, "n": len(recs), "errs": errs, "n_adv": len(names),
                                                 "color_named_adv": col_adv, "sign_hits": sign[:30], "adv_names_top": sorted(names.items(), key=lambda x: -x[1])[:40]}
                print(f"[content {ph!r} qt{qt}] total={total} lấy={len(recs)} nhà QC={len(names)} tên-có-color={col_adv} dấu-hiệu-Colora={len(sign)} lỗi={errs}", flush=True)
                for h in sign[:10]:
                    print("       SIGN:", h, flush=True)
        ses.close()
    (RAW / "v_ttccl_results_run1_qt2_invalid.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
