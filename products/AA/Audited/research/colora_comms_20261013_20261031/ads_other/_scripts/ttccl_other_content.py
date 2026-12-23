#!/usr/bin/env python3
"""TikTok Commercial Content Library: mở tab 'Other commercial content' (nội dung thương mại do nhà sáng tạo đăng,
không phải quảng cáo trả tiền), ghi URL/RPC + chụp màn hình; thử tìm 'Colora' ở đó.

Chạy:  python ttccl_other_content.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "ttccl_other_content"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_req(r):
            if "library.tiktok.com/api" in r.url and r.resource_type in ("xhr", "fetch"):
                log.append({"kind": "req", "method": r.method, "url": r.url, "post": (r.post_data or "")[:400]})

        def on_resp(r):
            if "library.tiktok.com/api" in r.url and r.request.resource_type in ("xhr", "fetch"):
                try:
                    t = r.text()[:1500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"kind": "resp", "status": r.status, "url": r.url, "text": t})

        pg.on("request", on_req)
        pg.on("response", on_resp)
        pg.goto("https://library.tiktok.com/ads", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        pg.get_by_text(re.compile(r"^\s*Other commercial content\s*$")).first.click(timeout=8000)
        pg.wait_for_timeout(7000)
        print("URL:", pg.url)
        pg.screenshot(path=str(OUT / "1_other.png"))
        (OUT / "1_text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        print(pg.inner_text("body")[:1500])
        (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
