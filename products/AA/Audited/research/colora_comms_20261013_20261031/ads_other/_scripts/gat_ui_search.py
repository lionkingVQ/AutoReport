#!/usr/bin/env python3
"""Google Ads Transparency Center: lái ô tìm kiếm như người dùng (gõ từ khoá → bấm "Xem thêm kết quả"),
ghi lại RPC sinh ra và chụp màn hình trang kết quả đầy đủ. Dùng để (a) học RPC phân trang gợi ý,
(b) XEM thật trang kết quả.

Chạy:  python gat_ui_search.py "<từ khoá>" <nhãn> [--hl en]
Đầu ra: ../_raw/gat_ui_<nhãn>/{log.json, 1_typed.png, 2_more.png, 2_more_text.txt}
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
    ap.add_argument("query")
    ap.add_argument("label")
    ap.add_argument("--hl", default="en")
    a = ap.parse_args()
    out = OUT_ROOT / f"gat_ui_{re.sub(r'[^\w-]+', '_', a.label)}"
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
            pg.goto(f"https://adstransparency.google.com/?region=anywhere&hl={a.hl}", wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(4000)
        inp = pg.locator("input").first
        inp.click()
        inp.fill(a.query)
        pg.wait_for_timeout(3500)
        pg.screenshot(path=str(out / "1_typed.png"))
        # bấm "Xem thêm kết quả" / "See more results"
        clicked = False
        for pat in (r"See more results", r"Xem thêm kết quả", r"more results"):
            loc = pg.get_by_text(re.compile(pat, re.I))
            if loc.count():
                try:
                    loc.first.click(timeout=5000)
                    clicked = True
                    break
                except Exception as e:  # noqa: BLE001
                    print("click lỗi:", str(e)[:200])
        print("đã bấm 'xem thêm':", clicked)
        pg.wait_for_timeout(6000)
        pg.screenshot(path=str(out / "2_more.png"), full_page=False)
        try:
            (out / "2_more_text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (out / "2_more_text.txt").write_text(f"<<{e}>>", encoding="utf-8")
        print("URL cuối:", pg.url)
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["url"].split("/rpc/")[-1][:60], "| post:", (e["post"] or "")[:300])
        br.close()


if __name__ == "__main__":
    main()
