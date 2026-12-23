#!/usr/bin/env python3
"""Snap Ads Gallery (https://adsgallery.snap.com/): gõ tên nhà xuất bản quảng cáo (phải đúng chính tả) vào ô tìm,
bấm Search, ghi lại XHR (URL + thân + phản hồi rút gọn) và chụp màn hình.

Chạy:  python snap_gallery_ui.py "<tên>" <nhãn>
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
    q, label = sys.argv[1], sys.argv[2]
    out = HERE.parent / "_raw" / f"snap_gallery_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and "snap" in r.url:
                try:
                    t = r.text()[:2500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:300],
                            "post": (r.request.post_data or "")[:400], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://adsgallery.snap.com/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        box = pg.get_by_placeholder(re.compile(r"Search by ad publisher", re.I)).first
        box.click()
        box.fill(q)
        pg.wait_for_timeout(1500)
        pg.get_by_role("button", name=re.compile(r"^\s*Search\s*$")).first.click(timeout=6000)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(out / "result.png"))
        txt = pg.inner_text("body")
        (out / "text.txt").write_text(txt, encoding="utf-8")
        print(txt[:900].replace("\n", " | "))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["method"], e["url"][:200], "| post:", e["post"][:200])
            print("    =>", e["body"][:300].replace("\n", " ").encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
