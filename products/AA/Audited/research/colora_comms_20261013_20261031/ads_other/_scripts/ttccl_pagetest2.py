#!/usr/bin/env python3
"""Gỡ lỗi phân trang TikTok CCL: in kích thước từng trang, has_more và con trỏ search_id đã giải mã."""
import base64, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_session as S

def main():
    s, e = S.epoch(2026, 10, 13), S.epoch(2026, 11, 3, 23, 59, 59)
    with sync_playwright() as pw:
        ses = S.Session(pw, "Colora")
        sid, off = "", 0
        ids = []
        for page in range(8):
            res = ses.raw("all", "Colora", s, e, 0, "1", "", off, sid)
            j = json.loads(res["text"]) if res["status"] == 200 else {}
            data = j.get("data") or []
            dec = ""
            try:
                dec = base64.b64decode(j.get("search_id", "") + "==").decode("utf-8", "replace")
            except Exception:
                pass
            print(f"trang {page}: HTTP {res['status']} off={off} n={len(data)} total={j.get('total')} has_more={j.get('has_more')} sid={dec[:120]}")
            ids += [d['id'] for d in data]
            if not j.get("has_more"):
                break
            sid = j.get("search_id", "")
            off += 12
        print("tổng id:", len(ids), "duy nhất:", len(set(ids)))
        ses.close()

if __name__ == "__main__":
    main()
