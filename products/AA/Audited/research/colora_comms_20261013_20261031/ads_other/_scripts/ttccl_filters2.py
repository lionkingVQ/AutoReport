#!/usr/bin/env python3
"""TikTok Commercial Content Library: mở bảng Filters, mở lần lượt hai ô 'Ad status' và 'Ad type', chụp danh sách
lựa chọn; chọn từng giá trị của 'Ad status', bấm Search và ghi URL (tham số ad_status) + RPC để biết mã số.

Chạy:  python ttccl_filters2.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "ttccl_filters2"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = ("https://library.tiktok.com/ads?region=DE&start_time=1791013331202&end_time=1793691731204&adv_name=Colora"
       "&adv_biz_ids=&query_type=1&sort_type=create_time,desc&ad_type=0&ad_status=1&ages=all&ad_reach=all&gender=ALL")


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if "library.tiktok.com/api/v1/search" in r.url:
                try:
                    body = r.text()
                except Exception as e:  # noqa: BLE001
                    body = f"<<{e}>>"
                log.append({"url": r.url, "status": r.status, "post": r.request.post_data, "body": body[:3000]})

        pg.on("response", on_resp)
        try:
            pg.goto(URL, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(7000)
        pg.get_by_text(re.compile(r"^\s*Filters\s*$")).first.click(timeout=8000)
        pg.wait_for_timeout(1500)
        # mở ô Ad status
        pg.mouse.click(700, 763)
        pg.wait_for_timeout(1200)
        pg.screenshot(path=str(OUT / "status_open.png"))
        print("ad status options:", pg.inner_text("body")[-600:].replace("\n", " | "))
        # chọn lần lượt "All statuses" và "Inactive": bấm Search, ghi tham số ad_status trong URL/body
        for opt in ("All statuses", "Inactive"):
            try:
                if opt != "All statuses":
                    # mở lại ô Ad status (đang mở bảng Filters sau khi tìm?) — mở lại Filters rồi ô status
                    pg.get_by_text(re.compile(r"^\s*Filters\s*$")).first.click(timeout=8000)
                    pg.wait_for_timeout(1000)
                    pg.mouse.click(700, 763)
                    pg.wait_for_timeout(1000)
                pg.get_by_text(re.compile(rf"^\s*{opt}\s*$")).first.click(timeout=5000)
                pg.wait_for_timeout(800)
                pg.get_by_role("button", name=re.compile(r"^\s*Search\s*$")).last.click(timeout=5000)
                pg.wait_for_timeout(7000)
                print(opt, "-> URL:", pg.url)
                print("    request:", [(e["url"][-60:], e["post"][:230]) for e in log[-2:]])
            except Exception as e:  # noqa: BLE001
                print(opt, "lỗi:", str(e)[:300])
        br.close()
    (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
