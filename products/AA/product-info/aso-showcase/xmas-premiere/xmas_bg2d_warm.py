#!/usr/bin/env python3
"""Nền 2D chiều sâu (bản trời đêm + dây đèn + cây thông + quà) đổi sang TONE ẤM hoặc ĐỎ, cây xa mờ hẳn, không trăng, không tối viền.
Ra: out2d/xmas_bg2d_<warm|red>_<land|port>.png.  Chạy: PYTHONIOENCODING=utf-8 python bg2d_warm.py [warm] [red]"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import bg_build  # noqa: E402
import bg2d_build as B  # noqa: E402

bg_build.PAL["warm"] = dict(
    sky=("#2a0d0a", "#5e2214", "#a2502a"), glow="#ff9a3c", ground=("#fff3e0", "#f2cfa2"), ground_shadow="#b8673c",
    tree=("#9fd39a", "#3fa36a", "#1e7048"), snow="#fffaf0", leaf=("#2f7a4a", "#1b4f33", "#3e9a5c"),
    bulbs=["#FFC24A", "#FF8A3C", "#FFE08A", "#E8463F", "#FFD36B", "#FFF1C4"], wire="#C99A62",
    bauble=["#D92B3A", "#F7C948", "#D92B3A", "#FFFFFF"], star="#FFE08A", dot="#FFF1CC")
B.TONE["warm"] = dict(hue="saturate(1.02)", haze="rgba(150,66,30,", glowc="rgba(255,196,96,.6)", glow2="rgba(255,140,60,.45)",
                      mid="brightness(.78) saturate(.7) sepia(.25) blur(9px)", sh="#3a1208")

bg_build.PAL["red"] = dict(bg_build.PAL["warm"], sky=("#4a070c", "#8c1219", "#c42a26"), glow="#ff6a4a",
                           ground=("#fff1e6", "#f4c9b4"), ground_shadow="#b8443a")
B.TONE["red"] = dict(B.TONE["warm"], haze="rgba(160,28,28,", glow2="rgba(255,110,80,.45)",
                     mid="brightness(.8) saturate(.75) blur(9px)", sh="#3a0608")
PINE = {"warm": (110, 52, 34), "red": (120, 26, 30)}

OUT = HERE / "out2d"
OUT.mkdir(exist_ok=True)


def make_pines(tone):
    dst = HERE / f"assets/pines_{tone}.png"
    im = Image.open(HERE / "assets/pines_sil.png").convert("RGBA")
    col = Image.new("RGBA", im.size, PINE[tone] + (255,))
    col.putalpha(im.split()[3])
    col.save(dst)


def main():
    from playwright.sync_api import sync_playwright
    tones = [a for a in sys.argv[1:] if a in PINE] or ["red"]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for t, m in [(t, m) for t in tones for m in ("land", "port")]:
            make_pines(t)
            f, W, H = B.build(t, m, lights_on=True, tag="_warm")
            html = f.read_text(encoding="utf-8")
            html = html.replace("filter:blur(2.5px)", "filter:blur(12px)")          # rừng xa mờ hẳn
            # bỏ mặt trăng (quầng + đĩa + tia) và bỏ hiệu ứng tối viền
            for mark in ("rgba(255,240,200,.5),rgba(0,0,0,0)", "#fffbe8", "repeating-conic-gradient", "radial-gradient(ellipse at 50% 46%"):
                html = re.sub(r'<div style="[^"]*' + re.escape(mark) + r'[^"]*"></div>', "", html)
            html = html.replace("rgba(5,2,30,", "rgba(50,6,6," if t == "red" else "rgba(40,12,4,")                     # bóng đổ ấm
            f.write_text(html, encoding="utf-8")
            pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            pg.goto("file:///" + f.as_posix())
            pg.wait_for_timeout(1800)
            o = OUT / f"xmas_bg2d_{t}_{m}.png"
            pg.screenshot(path=str(o))
            pg.close()
            Image.open(o).convert("RGB").save(o, optimize=True)
            print(o.name, W, H)
        b.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
