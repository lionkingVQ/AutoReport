#!/usr/bin/env python3
"""Google Ads Transparency Center: gõ một miền (vd calm.com) vào ô tìm, bấm dòng gợi ý miền khớp chính xác,
ghi lại URL + RPC + chụp màn hình. Dùng để học định dạng truy vấn theo miền và để kiểm bằng miền đối chứng.

Chạy:  python gat_ui_domain.py <miền> <nhãn> [--region anywhere|US|...]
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
    ap.add_argument("domain")
    ap.add_argument("label")
    ap.add_argument("--region", default="anywhere")
    a = ap.parse_args()
    out = OUT_ROOT / f"gat_dom_{re.sub(r'[^\w-]+', '_', a.label)}"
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
            pg.goto(f"https://adstransparency.google.com/?region={a.region}&hl=en", wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(4000)
        inp = pg.locator("input").first
        inp.click()
        inp.type(a.domain, delay=60)
        pg.wait_for_timeout(3500)
        pg.screenshot(path=str(out / "1_typed.png"))
        # tìm dòng gợi ý có chữ đúng bằng miền
        loc = pg.get_by_text(re.compile(rf"^\s*{re.escape(a.domain)}\s*$", re.I))
        n = loc.count()
        print("số dòng gợi ý khớp miền:", n)
        if n:
            loc.first.click(timeout=8000)
            pg.wait_for_timeout(8000)
        else:
            inp.press("Enter")
            pg.wait_for_timeout(8000)
        pg.screenshot(path=str(out / "2_result.png"))
        try:
            (out / "2_text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            (out / "2_text.txt").write_text(f"<<{e}>>", encoding="utf-8")
        print("URL cuối:", pg.url)
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["url"].split("/rpc/")[-1][:60], "| post:", (e["post"] or "")[:330])
        br.close()


if __name__ == "__main__":
    main()
