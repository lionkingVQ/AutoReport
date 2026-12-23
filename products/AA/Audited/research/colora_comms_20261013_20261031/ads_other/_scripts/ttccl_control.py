#!/usr/bin/env python3
"""TikTok Commercial Content Library: chạy thử với nhà quảng cáo ĐỐI CHỨNG để biết định dạng bản ghi và để chứng minh
công cụ tìm được quảng cáo khi có (trước khi tin vào kết quả 0 của Colora).

Chạy:  python ttccl_control.py "<từ khoá>" <MÃ_VÙNG> [loại_truy_vấn 1|2]
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_lib as L  # noqa: E402

RAW = Path(__file__).resolve().parent.parent / "_raw"


def main():
    q = sys.argv[1]
    region = sys.argv[2]
    qt = sys.argv[3] if len(sys.argv) > 3 else "1"
    start = L.epoch(2026, 10, 13)
    end = L.epoch(2026, 11, 3, 23, 59, 59)
    with sync_playwright() as pw:
        br, pg = L.open_page(pw)
        recs, total, errs = L.search(pg, region, q, start, end, query_type=qt, ad_status=0, max_pages=1)
        print(f"[{q!r} {region} type={qt}] total={total} lấy={len(recs)} lỗi={errs}")
        out = RAW / f"ttccl_control_{q.replace(' ', '_')}_{region}_t{qt}.json"
        out.write_text(json.dumps({"total": total, "errs": errs, "recs": recs}, ensure_ascii=False, indent=1), encoding="utf-8")
        if recs:
            print(json.dumps(recs[0], ensure_ascii=False)[:1500])
        br.close()


if __name__ == "__main__":
    main()
