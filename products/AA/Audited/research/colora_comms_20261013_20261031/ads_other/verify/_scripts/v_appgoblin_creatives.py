#!/usr/bin/env python3
"""VERIFY ads_other — ĐƯỜNG ĐỘC LẬP: AppGoblin 'Ad Creatives' (trang tổng hợp công khai có thư viện creative quảng cáo theo mạng) —
xem có tìm được creative của Colora (store id 6755427681 / bundle app.getcolora.ios) không. Không đăng nhập.
Đầu ra: ../_raw/appgoblin/* + ảnh chụp ở media/ads_other/verify/."""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "appgoblin"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
URLS = [
    "https://appgoblin.info/ad-creatives",
    "https://appgoblin.info/apps/6755427681/creatives",
    "https://appgoblin.info/apps/6755427681/ads",
    "https://appgoblin.info/apps/6755427681/ad-creatives",
    "https://appgoblin.info/apps/6755427681/ads-txt",
    "https://appgoblin.info/apps/6755427681/keywords",
    "https://appgoblin.info/apps/6755427681/sdks",
    "https://appgoblin.info/top-mobile-advertisers",
]


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1800}, locale="en-US", user_agent=UA)
        for u in URLS:
            pg = ctx.new_page()
            name = re.sub(r"[^\w]+", "_", u.replace("https://appgoblin.info/", ""))
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=60000)
                pg.wait_for_timeout(5000)
                txt = pg.inner_text("body")
                (RAW / f"{name}.txt").write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(MEDIA / f"appgoblin_{name}.png"), full_page=False)
                print(f"== {u} -> {pg.url} HTTP {resp.status if resp else '?'} len={len(txt)}")
                print("   ", txt[:700].replace("\n", " | "))
                if "ad-creatives" in u and "apps" not in u:
                    links = pg.eval_on_selector_all("a", "els => els.map(e => ({t: e.innerText.trim().slice(0,60), h: e.href}))")
                    (RAW / "ad_creatives_links.json").write_text(json.dumps(links, ensure_ascii=False, indent=1), encoding="utf-8")
                    inputs = pg.eval_on_selector_all("input, select, button", "els => els.map(e => ({tag: e.tagName, type: e.type, name: e.name, ph: e.placeholder, id: e.id, txt: (e.innerText||'').slice(0,40)}))")
                    print("   inputs:", json.dumps(inputs, ensure_ascii=False)[:800])
            except Exception as e:  # noqa: BLE001
                print("lỗi", u, str(e)[:200])
            finally:
                pg.close()
        br.close()


if __name__ == "__main__":
    main()
