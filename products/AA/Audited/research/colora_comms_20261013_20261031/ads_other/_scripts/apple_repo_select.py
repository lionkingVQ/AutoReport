#!/usr/bin/env python3
"""Apple Ad Repository: gõ tên ứng dụng, bấm gợi ý đầu tiên, rồi ghi lại các lệnh GraphQL phát sinh (query + biến + phản hồi),
chụp màn hình kết quả quảng cáo (nếu có).

Chạy:  python apple_repo_select.py "<tên ứng dụng gõ>" <nhãn>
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
    q = sys.argv[1]
    label = sys.argv[2]
    out = HERE.parent / "_raw" / f"apple_repo_sel_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if "graphql" in r.url:
                try:
                    t = r.text()
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "post": r.request.post_data, "body": t[:30000]})

        pg.on("response", on_resp)
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        pg.mouse.click(279, 307)
        pg.wait_for_timeout(500)
        pg.keyboard.type(q, delay=90)
        pg.wait_for_timeout(3500)
        pg.screenshot(path=str(out / "1_typed.png"))
        # bấm gợi ý đầu tiên (toạ độ dòng đầu trong danh sách thả xuống)
        pg.mouse.click(250, 372)
        pg.wait_for_timeout(8000)
        pg.screenshot(path=str(out / "2_selected.png"))
        txt = pg.inner_text("body")
        (out / "2_text.txt").write_text(txt, encoding="utf-8")
        print("văn bản sau khi chọn:", txt[:1500].replace("\n", " | "))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print("--", e["status"], (e["post"] or "")[:700].replace("\n", " "))
            print("   =>", e["body"][:500].replace("\n", " ").encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
