"""Chup man hinh mot URL (khach, khong dang nhap) thanh cac lat doc 1600px de xem (Read).
Chay: python -X utf8 -I shoot_page.py <url> <ten-ngan> [width]
Ghi: scratchpad media/web/shots/<ten-ngan>_<n>.png, in so lat.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402
from PIL import Image  # noqa: E402

url, name = sys.argv[1], sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 900
SHOTS = W.RAW / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": width, "height": 1000}, user_agent=W.UAS["chrome"], locale="en-US")
    pg = ctx.new_page()
    try:
        pg.goto(url, wait_until="networkidle", timeout=60000)
    except Exception as e:  # noqa: BLE001
        print("goto warn:", type(e).__name__, str(e)[:200])
    pg.wait_for_timeout(3000)
    # cuon de kich hoat anh lazy
    h = pg.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < h:
        pg.evaluate(f"window.scrollTo(0,{y})")
        pg.wait_for_timeout(300)
        y += 800
    pg.evaluate("window.scrollTo(0,0)")
    pg.wait_for_timeout(800)
    full = SHOTS / f"{name}_full.png"
    pg.screenshot(path=str(full), full_page=True)
    br.close()
im = Image.open(full)
W_, H_ = im.size
n = 0
step = 1600
for top in range(0, H_, step):
    n += 1
    im.crop((0, top, W_, min(H_, top + step))).save(SHOTS / f"{name}_{n}.png")
print("full", im.size, "slices", n, "->", SHOTS)
