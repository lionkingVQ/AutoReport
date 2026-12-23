#!/usr/bin/env python3
"""TikTok Commercial Content Library: lái giao diện (chọn nước → gõ từ khoá → Search) và ghi lại mọi XHR,
chụp màn hình từng bước. Dùng để học điểm cuối tìm kiếm công khai và để XEM thật kết quả.

Chạy:  python ttccl_ui.py "<từ khoá>" "<tên nước hiển thị>" <nhãn>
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
    q = sys.argv[1]
    country = sys.argv[2]
    label = sys.argv[3]
    out = OUT_ROOT / f"ttccl_ui_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            rt = r.request.resource_type
            if rt in ("xhr", "fetch") and "library.tiktok.com/api" in r.url:
                try:
                    body = r.text()
                except Exception as e:  # noqa: BLE001
                    body = f"<<không đọc được: {e}>>"
                log.append({"url": r.url, "status": r.status, "method": r.request.method,
                            "post": r.request.post_data, "body": body[:20000]})

        pg.on("response", on_resp)
        try:
            pg.goto("https://library.tiktok.com/ads", wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(6000)
        # chọn nước
        pg.mouse.click(290, 433)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "1_country_open.png"))
        loc = pg.get_by_text(re.compile(rf"^\s*{re.escape(country)}\s*$"))
        print("dòng nước khớp:", loc.count())
        if loc.count():
            loc.first.click(timeout=5000)
            pg.wait_for_timeout(1000)
        pg.screenshot(path=str(out / "2_country_set.png"))
        # từ khoá
        kw = pg.locator("input[placeholder*='name or keyword']")
        print("ô từ khoá:", kw.count())
        kw.first.click()
        kw.first.fill(q)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "3_keyword.png"))
        pg.get_by_text(re.compile(r"^\s*Search\s*$")).first.click(timeout=5000)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(out / "4_results.png"), full_page=False)
        try:
            (out / "4_text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (out / "4_text.txt").write_text(f"<<{e}>>", encoding="utf-8")
        print("URL cuối:", pg.url)
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["method"], e["url"][:250], "| post:", (e["post"] or "")[:200])
        br.close()


if __name__ == "__main__":
    main()
