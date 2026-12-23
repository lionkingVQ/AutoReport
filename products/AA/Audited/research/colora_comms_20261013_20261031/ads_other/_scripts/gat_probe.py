#!/usr/bin/env python3
"""Thăm dò Google Ads Transparency Center: lái giao diện bằng Playwright, ghi lại mọi lệnh RPC nội bộ
(`/anji/_/rpc/...`) kèm thân yêu cầu + phản hồi để biết đúng định dạng, rồi dùng cho bước kéo chính thức.

Chạy:  python gat_probe.py "<từ khoá>" [mã_vùng]
Đầu ra: ../_raw/gat_probe_<slug>/  (request/response JSON + ảnh chụp trang)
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


def slug(s):
    return re.sub(r"[^\w\-]+", "_", s, flags=re.U).strip("_")[:40] or "x"


def main():
    q = sys.argv[1] if len(sys.argv) > 1 else "Colora"
    region = sys.argv[2] if len(sys.argv) > 2 else "anywhere"
    out = OUT_ROOT / f"gat_probe_{slug(q)}_{region}"
    out.mkdir(parents=True, exist_ok=True)
    log = []

    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if "/anji/_/rpc/" in r.url:
                try:
                    body = r.text()
                except Exception as e:  # noqa: BLE001
                    body = f"<<không đọc được: {e}>>"
                req = r.request
                log.append({"url": r.url, "status": r.status, "post": req.post_data, "body": body})

        pg.on("response", on_resp)
        url = f"https://adstransparency.google.com/?region={region}"
        pg.goto(url, wait_until="networkidle", timeout=90000)
        pg.wait_for_timeout(2500)
        pg.screenshot(path=str(out / "01_home.png"))
        inp = pg.locator("input").first
        inp.click()
        inp.fill(q)
        pg.wait_for_timeout(4000)
        pg.screenshot(path=str(out / "02_typed.png"))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(log)} lệnh RPC đã bắt; lưu ở {out}")
        for e in log:
            print(e["status"], e["url"].split("/rpc/")[-1][:60], "| post:", (e["post"] or "")[:200])
        br.close()


if __name__ == "__main__":
    main()
