"""Mở trang Google Play thật của Colora bằng Playwright Chromium (hl=en gl=us, màn hình máy tính và điện thoại), chụp toàn trang + lưu chữ hiển thị.
Ghi -> media/play/shots/play_page_<hl>_<gl>_<viewport>.png ; chữ hiển thị -> media/play/raw/pw_play_visible_<hl>_<gl>.page.txt
usage: python -I -X utf8 render_play_page.py
"""
import pathlib
import time

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
AA_ROOT = HERE.parents[4]
MEDIA = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play"
SHOTS, RAW = MEDIA / "shots", MEDIA / "raw"
PKG = "app.getcolora.android"

jobs = [("en", "us", "desktop", {"width": 1366, "height": 900}),
        ("en", "us", "mobile", {"width": 412, "height": 915})]
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    for hl, gl, vp_name, vp in jobs:
        ctx = br.new_context(locale="en-US", viewport=vp)
        page = ctx.new_page()
        url = f"https://play.google.com/store/apps/details?id={PKG}&hl={hl}&gl={gl}"
        resp = page.goto(url, wait_until="domcontentloaded", timeout=60000)  # networkidle không bao giờ đạt trên Play
        time.sleep(6)
        # cuộn để tải lười ảnh
        for _ in range(6):
            page.mouse.wheel(0, 1200)
            time.sleep(0.6)
        page.evaluate("window.scrollTo(0,0)")
        time.sleep(1)
        out = SHOTS / f"play_page_{hl}_{gl}_{vp_name}.png"
        page.screenshot(path=str(out), full_page=True)
        body = page.inner_text("body")
        (RAW / f"pw_play_visible_{hl}_{gl}_{vp_name}.page.txt").write_text(body, encoding="utf-8")
        print(vp_name, resp.status if resp else "", page.title(), "| text len", len(body), "->", out.name)
        ctx.close()
    br.close()
