#!/usr/bin/env python3
"""Đối chứng cho tab 'Other commercial content': truy vấn rỗng (mọi nội dung) và một username có thật (lấy từ kết quả rỗng)
để chứng minh điểm cuối trả dữ liệu khi có; kiểm luôn truy vấn theo tên thương hiệu trong brand_names."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_session as S
import ttccl_other_search as O

def main():
    s, e = S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)
    with sync_playwright() as pw:
        ses = S.Session(pw, "Colora")
        recs, total, errs = O.other_search(ses, "", s, e, max_pages=1)
        print("truy vấn rỗng: total", total, "n", len(recs), errs)
        names = [(r.get("creator") or {}).get("username") for r in recs][:5]
        brands = [r.get("brand_names") for r in recs][:12]
        print("username mẫu:", names, "| brand_names mẫu:", brands)
        if names:
            r2, t2, er2 = O.other_search(ses, names[0], s, e, max_pages=1)
            print("theo username", names[0], "-> total", t2, "n", len(r2), er2)
        # thử tìm theo một brand_names có thật
        bn = next((b[0] for b in brands if b and b[0]), None)
        if bn:
            r3, t3, er3 = O.other_search(ses, bn, s, e, max_pages=1)
            print("theo brand", bn, "-> total", t3, "n", len(r3), er3, [ (x.get('creator') or {}).get('username') for x in r3][:5])
        ses.close()

if __name__ == "__main__":
    main()
