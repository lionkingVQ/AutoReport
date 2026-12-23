#!/usr/bin/env python3
"""Apple Ad Repository (DSA, Điều 39) https://adrepository.apple.com/ — mở bằng Playwright, ghi mọi XHR/fetch và chụp màn hình
để biết cách tìm theo ứng dụng / nhà phát triển và định dạng dữ liệu.

Chạy:  python apple_repo_probe.py [URL] [nhãn]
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
    url = sys.argv[1] if len(sys.argv) > 1 else "https://adrepository.apple.com/"
    label = sys.argv[2] if len(sys.argv) > 2 else "home"
    out = HERE.parent / "_raw" / f"apple_repo_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch", "document"):
                try:
                    t = r.text()[:3000]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "type": r.request.resource_type, "method": r.request.method,
                            "url": r.url, "post": (r.request.post_data or "")[:500], "body": t})

        pg.on("response", on_resp)
        try:
            pg.goto(url, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(8000)
        pg.screenshot(path=str(out / "1_home.png"))
        try:
            txt = pg.inner_text("body")
        except Exception as e:  # noqa: BLE001
            txt = f"<<{e}>>"
        (out / "1_text.txt").write_text(txt, encoding="utf-8")
        print("URL cuối:", pg.url)
        print(txt[:2500])
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["type"], e["method"], e["url"][:200])
        br.close()


if __name__ == "__main__":
    main()
