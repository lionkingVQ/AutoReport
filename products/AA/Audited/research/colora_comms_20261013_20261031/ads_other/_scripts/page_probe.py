#!/usr/bin/env python3
"""Mở một URL công khai bằng Playwright (không đăng nhập), chờ, chụp màn hình, lưu văn bản và danh sách XHR/fetch
(chỉ URL + mã HTTP) — dùng để thử các thư viện quảng cáo khác (LinkedIn, Snapchat, Pinterest, X...) và ghi nhận
'chạy được / chặn vì' bằng lỗi nguyên văn.

Chạy:  python page_probe.py <URL> <nhãn> [chờ_ms]
Đầu ra: ../_raw/probe_<nhãn>/{page.png, text.txt, xhr.json}
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    url, label = sys.argv[1], sys.argv[2]
    wait = int(sys.argv[3]) if len(sys.argv) > 3 else 9000
    out = HERE.parent / "_raw" / f"probe_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    xhr = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch"):
                xhr.append({"status": r.status, "method": r.request.method, "url": r.url[:300]})

        pg.on("response", on_resp)
        err = None
        status = None
        try:
            resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            status = resp.status if resp else None
        except Exception as e:  # noqa: BLE001
            err = str(e)[:400]
        pg.wait_for_timeout(wait)
        pg.screenshot(path=str(out / "page.png"))
        try:
            txt = pg.inner_text("body")
        except Exception as e:  # noqa: BLE001
            txt = f"<<{e}>>"
        (out / "text.txt").write_text(txt, encoding="utf-8")
        (out / "xhr.json").write_text(json.dumps(xhr, ensure_ascii=False, indent=1), encoding="utf-8")
        print("HTTP chính:", status, "| lỗi:", err, "| URL cuối:", pg.url)
        print(txt[:1800])
        print("XHR:", len(xhr))
        for x in xhr[:25]:
            print("  ", x["status"], x["method"], x["url"][:160])
        br.close()


if __name__ == "__main__":
    main()
