#!/usr/bin/env python3
"""TikTok Commercial Content Library, tab 'Other commercial content': lái giao diện (chọn nước người sáng tạo → gõ
username → Search), ghi lại API + chụp màn hình để biết điểm cuối và định dạng.

Chạy:  python ttccl_other_ui.py <username> "<tên nước hiển thị>" <nhãn>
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
    user, country, label = sys.argv[1], sys.argv[2], sys.argv[3]
    out = HERE.parent / "_raw" / f"ttccl_other_ui_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_req(r):
            if "library.tiktok.com/api" in r.url and r.resource_type in ("xhr", "fetch") and "cookie" not in r.url:
                log.append({"kind": "req", "method": r.method, "url": r.url, "post": (r.post_data or "")[:500]})

        def on_resp(r):
            if "library.tiktok.com/api" in r.url and r.request.resource_type in ("xhr", "fetch") and "cookie" not in r.url:
                try:
                    t = r.text()[:2500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"kind": "resp", "status": r.status, "url": r.url, "text": t})

        pg.on("request", on_req)
        pg.on("response", on_resp)
        pg.goto("https://library.tiktok.com/other-commercial-content", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        pg.mouse.click(313, 308)  # ô Creator country
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "0_country_open.png"))
        loc = pg.get_by_text(re.compile(rf"^\s*{re.escape(country)}\s*$"))
        print("dòng nước:", loc.count())
        if loc.count():
            loc.first.click(timeout=5000)
        pg.wait_for_timeout(800)
        box = pg.locator("input[type='text']").last
        box.click()
        box.fill(user)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "1_filled.png"))
        pg.get_by_text(re.compile(r"^\s*Search\s*$")).first.click(timeout=5000)
        pg.wait_for_timeout(8000)
        print("URL cuối:", pg.url)
        pg.screenshot(path=str(out / "2_result.png"))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            if e["kind"] == "req":
                print("REQ", e["method"], e["url"][:220], "|", e["post"][:250])
            else:
                print("RESP", e["status"], e["url"][-80:], "|", e["text"][:300].encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
