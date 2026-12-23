#!/usr/bin/env python3
"""VERIFY ads_other — TikTok CCL tab 'Other commercial content': chạy lại cách của agent thu thập (import ttccl_other_search.other_search, chỉ đọc)
cho cửa sổ nghiêm ngặt 13–31/10/2026 và 03/10–03/11 (khoảng giao diện), thêm 'ohuhu' (đối tác) và truy vấn rỗng làm đối chứng (chỉ lấy 'total').
KHÔNG lưu username người sáng tạo: chỉ đếm số bản ghi và tóm tắt 'brand_names' khớp colora. Đầu ra: ../_raw/ttccl/v_ttccl_other.json + in tóm tắt."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import ttccl_session as S  # noqa: E402
import ttccl_other_search as O  # noqa: E402

RAW = HERE.parent / "_raw" / "ttccl"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")


def main():
    wins = {"strict_13_31oct": (S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)), "ui_3oct_3nov": (S.epoch(2026, 10, 3), S.epoch(2026, 11, 3, 23, 59, 59))}
    out = {}
    with sync_playwright() as pw:
        ses = S.Session(pw, "Colora")
        for q in ["didiplums", "colora_app", "colora.app", "getcolora", "Colora", "colora", "ohuhu"]:
            for wname, (s, e) in wins.items():
                recs, total, errs = O.other_search(ses, q, s, e, max_pages=3)
                brands = sorted({b for r in recs for b in (r.get("brand_names") or []) if "colora" in str(b).lower()})
                out[f"{q}|{wname}"] = {"total": total, "n_first_pages": len(recs), "errs": errs, "brand_names_with_colora": brands}
                print(f"[{q!r} {wname}] total={total} lấy={len(recs)} lỗi={errs} brand_names có 'colora'={brands}", flush=True)
        # đối chứng: truy vấn rỗng (chỉ cần 'total')
        recs, total, errs = O.other_search(ses, "", wins["strict_13_31oct"][0], wins["strict_13_31oct"][1], max_pages=1)
        out["control_empty_query|strict"] = {"total": total, "n": len(recs), "errs": errs}
        print(f"[control truy vấn rỗng strict] total={total} lấy={len(recs)} lỗi={errs}", flush=True)
        ses.close()
    (RAW / "v_ttccl_other.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
