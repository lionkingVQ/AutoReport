#!/usr/bin/env python3
"""Kiểm xem có thể đổi thân yêu cầu /api/v1/search (limit, offset, search_id, query) ngay khi trang đang gửi
(page.route) mà vẫn được máy chủ chấp nhận (tiêu đề x-ccl-str đi kèm giữ nguyên). Nếu được thì phân trang nhanh.

Chạy:  python ttccl_route_test.py
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_run as R  # noqa: E402


def main():
    in_win = (R.ms(2026, 10, 13), R.ms(2026, 11, 3, 23, 59, 59))
    mod = {"limit": 60, "offset": 0}
    seen = []

    def handler(route, request):
        try:
            body = json.loads(request.post_data or "{}")
            body.update(mod)
            route.continue_(post_data=json.dumps(body))
        except Exception as e:  # noqa: BLE001
            print("route lỗi", e)
            route.continue_()

    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=R.UA)
        pg = ctx.new_page()
        pg.route("**/api/v1/search*", handler)

        def on_resp(r):
            if "/api/v1/search" in r.url:
                try:
                    t = r.text()
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                seen.append((r.status, t))

        pg.on("response", on_resp)
        pg.goto(R.build_url("all", "Colora", in_win[0], in_win[1], 0, 1), wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(15000)
        for st, t in seen:
            try:
                j = json.loads(t)
                print(st, "total", j.get("total"), "n", len(j.get("data") or []), "has_more", j.get("has_more"))
            except Exception:
                print(st, t[:200])
        br.close()


if __name__ == "__main__":
    main()
