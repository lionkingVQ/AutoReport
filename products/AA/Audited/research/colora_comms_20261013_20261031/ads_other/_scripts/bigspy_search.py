#!/usr/bin/env python3
"""BigSpy (trang tổng hợp quảng cáo thương mại, bản không đăng nhập): mở trang chủ, gõ 'Colora' vào ô tìm, Enter, chụp màn hình và ghi XHR.
Mục đích: biết bản miễn phí có trả quảng cáo của Colora hay chỉ chặn bằng đăng nhập (T3, độ phủ thấp)."""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "bigspy"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and "bigspy" in r.url:
                try:
                    t = r.text()[:800]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:240], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://bigspy.com/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        pg.screenshot(path=str(OUT / "1_home.png"))
        inputs = pg.locator("input:visible")
        print("ô nhập thấy:", inputs.count())
        if inputs.count():
            inputs.first.click()
            inputs.first.fill("Colora")
            pg.keyboard.press("Enter")
            pg.wait_for_timeout(9000)
        pg.screenshot(path=str(OUT / "2_search.png"))
        txt = pg.inner_text("body")
        (OUT / "2_text.txt").write_text(txt, encoding="utf-8")
        print("URL cuối:", pg.url)
        print(txt[:900].replace("\n", " | "))
        for e in log[:15]:
            print(e["status"], e["method"], e["url"][:150], "=>", e["body"][:120].replace("\n", " ").encode("ascii", "replace").decode())
        (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
