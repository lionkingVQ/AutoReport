#!/usr/bin/env python3
"""Kiểm phân trang /api/v1/search bằng cách TÁI DÙNG tiêu đề x-ccl-str mà chính trang vừa gửi (bắt ở sự kiện request),
gọi fetch từ trong trang với offset/search_id mới. Nếu máy chủ chấp nhận → phân trang được không cần lái giao diện.

Chạy:  python ttccl_page_test.py
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ttccl_run as R  # noqa: E402

JS = """
async ([url, headers, body]) => {
  const r = await fetch(url, {method: 'POST', headers: headers, body: JSON.stringify(body), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    in_win = (R.ms(2026, 10, 13), R.ms(2026, 11, 3, 23, 59, 59))
    cap = {}

    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=R.UA)
        pg = ctx.new_page()

        def on_req(r):
            if "/api/v1/search" in r.url:
                cap["url"] = r.url
                cap["headers"] = {k: v for k, v in r.headers.items() if k.lower() in ("x-ccl-str", "content-type", "accept")}
                cap["body"] = json.loads(r.post_data or "{}")

        pg.on("request", on_req)
        seen = []
        pg.on("response", lambda r: seen.append((r.status, r.text())) if "/api/v1/search" in r.url else None)
        pg.goto(R.build_url("all", "Colora", in_win[0], in_win[1], 0, 1), wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(12000)
        ok = [json.loads(t) for st, t in seen if st == 200]
        print("lần tải đầu:", [st for st, _ in seen], "total", ok[-1].get("total") if ok else None)
        if not (ok and cap):
            print("không bắt được yêu cầu/phản hồi")
            br.close()
            return
        sid = ok[-1].get("search_id", "")
        body = dict(cap["body"])
        body["offset"] = 12
        body["search_id"] = sid
        res = pg.evaluate(JS, [cap["url"], cap["headers"], body])
        print("fetch tái dùng x-ccl-str:", res["status"], res["text"][:300].encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
