#!/usr/bin/env python3
"""Mở một URL của Google Ads Transparency Center bằng Playwright, ghi lại mọi RPC nội bộ
(`/anji/_/rpc/...`: yêu cầu + phản hồi) và chụp trang. Dùng để học định dạng RPC và để XEM thật trang.

Chạy:  python gat_capture.py "<URL>" <nhãn> [--scroll N] [--shot]
Đầu ra: ../_raw/gat_cap_<nhãn>/{log.json, page.png, text.txt}
"""
import argparse
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT_ROOT = HERE.parent / "_raw"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("label")
    ap.add_argument("--scroll", type=int, default=0)
    ap.add_argument("--wait", type=int, default=6000)
    a = ap.parse_args()

    out = OUT_ROOT / f"gat_cap_{re.sub(r'[^\w-]+', '_', a.label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if "/anji/_/rpc/" in r.url:
                try:
                    body = r.text()
                except Exception as e:  # noqa: BLE001
                    body = f"<<không đọc được: {e}>>"
                log.append({"url": r.url, "status": r.status, "post": r.request.post_data, "body": body})

        pg.on("response", on_resp)
        try:
            pg.goto(a.url, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(a.wait)
        for _ in range(a.scroll):
            pg.mouse.wheel(0, 2500)
            pg.wait_for_timeout(2500)
        pg.screenshot(path=str(out / "page.png"), full_page=False)
        try:
            (out / "text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (out / "text.txt").write_text(f"<<không đọc được: {e}>>", encoding="utf-8")
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(log)} RPC; lưu ở {out}")
        for e in log:
            print(e["status"], e["url"].split("/rpc/")[-1][:70], "| post:", (e["post"] or "")[:260])
        br.close()


if __name__ == "__main__":
    main()
