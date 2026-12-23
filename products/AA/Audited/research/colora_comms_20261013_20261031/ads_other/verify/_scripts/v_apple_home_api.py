#!/usr/bin/env python3
"""VERIFY ads_other — Apple Ad Repository: đọc các liên kết 'API' / 'Help' của trang để tìm đường truy vấn khác (API chính thức cho truy vấn lớn).
Đầu ra: ../_raw/apple_home_links.json, ../_raw/apple_api_page.txt (+ ảnh chụp ở media/ads_other/verify/)."""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        links = pg.eval_on_selector_all("a", "els => els.map(e => ({text: e.innerText.trim(), href: e.href}))")
        (RAW / "apple_home_links.json").write_text(json.dumps(links, ensure_ascii=False, indent=1), encoding="utf-8")
        for l in links:
            print(l)
        # mở từng liên kết API / Help
        for l in links:
            if l["text"] in ("API", "Help") and l["href"].startswith("http"):
                p2 = ctx.new_page()
                try:
                    p2.goto(l["href"], wait_until="domcontentloaded", timeout=60000)
                    p2.wait_for_timeout(5000)
                    txt = p2.inner_text("body")
                    name = re.sub(r"[^\w]+", "_", l["text"] + "_" + l["href"][-30:])
                    (RAW / f"apple_page_{name}.txt").write_text(txt, encoding="utf-8")
                    p2.screenshot(path=str(MEDIA / f"apple_{name}.png"), full_page=True)
                    print("====", l["text"], l["href"], "->", p2.url)
                    print(txt[:3500])
                except Exception as e:  # noqa: BLE001
                    print("lỗi mở", l, str(e)[:300])
                finally:
                    p2.close()
        br.close()


if __name__ == "__main__":
    main()
