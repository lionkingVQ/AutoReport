#!/usr/bin/env python3
"""Thăm dò TikTok Commercial Content Library (https://library.tiktok.com/ads): mở trang bằng Playwright, ghi lại
mọi yêu cầu XHR/fetch (URL + thân + phản hồi rút gọn) và chụp màn hình, để học đúng điểm cuối công khai.

Chạy:  python ttccl_probe.py <nhãn> [URL]
Đầu ra: ../_raw/ttccl_probe_<nhãn>/{log.json, 1_home.png, text.txt}
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE.parent / "_raw"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "home"
    url = sys.argv[2] if len(sys.argv) > 2 else "https://library.tiktok.com/ads"
    out = OUT_ROOT / f"ttccl_probe_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            rt = r.request.resource_type
            if rt in ("xhr", "fetch"):
                try:
                    body = r.text()
                except Exception as e:  # noqa: BLE001
                    body = f"<<không đọc được: {e}>>"
                log.append({"url": r.url, "status": r.status, "method": r.request.method,
                            "post": r.request.post_data, "body": body[:6000]})

        pg.on("response", on_resp)
        try:
            pg.goto(url, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(8000)
        pg.screenshot(path=str(out / "1_home.png"))
        try:
            (out / "text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (out / "text.txt").write_text(f"<<{e}>>", encoding="utf-8")
        print("URL cuối:", pg.url)
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["method"], e["url"][:200])
        br.close()


if __name__ == "__main__":
    main()
