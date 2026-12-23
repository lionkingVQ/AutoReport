#!/usr/bin/env python3
"""PREMIERE Giáng sinh AA v3 (gọn): nền đêm Noel + MỘT dây đèn liền + 7 (ngang) / 5 (dọc) tranh Noel + bánh xe màu Noel + cọ đỏ/vàng/xanh. Không chữ/logo.
Chạy: PYTHONIOENCODING=utf-8 python premiere_clean_build.py"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import kit  # noqa: E402
from xmas2_lib import SKY, aurora, moon, hills  # noqa: E402
from xmas_bg import star_lattice, lattice_snow, pine_row  # noqa: E402
from premiere_gift_build import X, U, card, glowdisc, spark, sz  # noqa: E402

OUT = HERE / "premiere_out"
OUT.mkdir(exist_ok=True)
HERO = "1840480001__xp_ClassicChristmas"


def garland(W, y0, sag, arcs, bulb, z=36, per=4, seed=2):
    """MỘT sợi dây liền xuyên suốt chiều ngang (các võng nối đầu–cuối), bóng đèn nhiều màu rủ xuống."""
    r = random.Random(seed)
    names = ["bulb_red", "bulb_gold", "bulb_blue", "bulb_green"]
    xs = [-30 + (W + 60) * i / arcs for i in range(arcs + 1)]
    d = f"M{xs[0]:.0f},{y0}"
    items, k = "", 0
    for i in range(arcs):
        x0, x1 = xs[i], xs[i + 1]
        yc = y0 + sag * 2
        d += f" Q{(x0 + x1) / 2:.0f},{yc:.0f} {x1:.0f},{y0}"
        for j in range(1, per + 1):
            t = j / (per + 1)
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t ** 2 * x1
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * yc + t ** 2 * y0
            items += X(names[k % 4], x, y + bulb * .5, bulb, rot=r.uniform(-5, 5), z=z, shadow="0 6px 8px rgba(10,0,40,.35)")
            k += 1
    hh = y0 + sag * 2 + bulb * 2
    rope = (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{hh:.0f}px;z-index:{z - 1};pointer-events:none" viewBox="0 0 {W} {hh:.0f}">'
            f'<path d="{d}" fill="none" stroke="rgba(244,234,255,.85)" stroke-width="5" stroke-linecap="round"/></svg>')
    return rope + items


GING, CAT = "1840200001", "1830080001"
LAY = {
    "card": dict(
        W=1920, H=1080, moon=(1720, 330, 62), y_back=830, y_front=960, pines=dict(base=840, n=14, hmin=130, hmax=190),
        garland=dict(y0=40, sag=34, arcs=6, bulb=64),
        # (art, cx, cy, w, rot, bg, tape, z)  — lớp xa → gần
        cards=[("1840280001", 340, 560, 330, -11, "#FFF1F2", "washi_green", 50), ("1830040001", 1580, 560, 330, 11, "#EAF4FF", "washi_green", 50),
               ("1840270001", 110, 700, 250, -7, "#FFF6E8", "washi_red", 46), ("1830010001", 1810, 700, 250, 8, "#FFF1F2", "washi_red", 46),
               (GING, 610, 640, 400, -7, "#FFEFE4", "washi_green", 56), (CAT, 1310, 640, 400, 7, "#E7F3FB", "washi_green", 56),
               (HERO, 960, 540, 560, 0, "#FFF3E6", "washi_red", 60)],
        wheel=(960, 1090, 540), brushes=[("brush_red", 690, 960, 300, -22), ("brush_soft_gold", 765, 1005, 300, -12), ("grain_green", 1230, 985, 290, 20)],
        sparks=[(520, 250, 60), (1400, 250, 56), (960, 200, 70), (200, 380, 46), (1740, 450, 46)],
    ),
    "details": dict(
        W=1080, H=1920, moon=(540, 330, 56), y_back=1500, y_front=1700, pines=dict(base=1520, n=8, hmin=190, hmax=280),
        garland=dict(y0=50, sag=36, arcs=4, bulb=66),
        cards=[("1840280001", 215, 470, 320, -9, "#FFF1F2", "washi_green", 46), ("1830040001", 865, 480, 320, 8, "#EAF4FF", "washi_green", 46),
               (GING, 290, 1190, 440, -6, "#FFEFE4", "washi_green", 50), (CAT, 790, 1200, 440, 6, "#E7F3FB", "washi_green", 50),
               (HERO, 540, 800, 640, -1, "#FFF3E6", "washi_red", 60)],
        wheel=(540, 1930, 700), brushes=[("brush_red", 215, 1700, 320, -18), ("brush_soft_gold", 300, 1750, 320, -8), ("grain_green", 870, 1730, 310, 16)],
        sparks=[(540, 250, 70), (130, 780, 48), (960, 820, 48), (540, 1440, 56), (80, 1000, 40)],
    ),
}


def build(name):
    L = LAY[name]
    W, H = L["W"], L["H"]
    c0, c1, c2 = SKY["night"]
    p = [f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{c0} 0%,{c1} 44%,{c2} 100%)"></div>', aurora(W, H)]
    p.append(star_lattice(W, dict(dx=190 if W > 1500 else 150, dy=150, y0=170, y1=int(H * .6), skip=(0, 0, 0, 0)), L["moon"]))
    p.append(moon(*L["moon"]))
    f = L["pines"]
    p.append(pine_row(W, f["base"], f["n"], f["hmin"], f["hmax"], z=3))
    p.append(hills(W, H, L["y_back"], L["y_front"]))
    p.append(f'<div style="position:absolute;left:0;top:{L["y_front"] + 40}px;width:{W}px;height:{H - L["y_front"] - 40}px;background:#F4F0FF;z-index:5"></div>')
    g = L["garland"]
    p.append(garland(W, g["y0"], g["sag"], g["arcs"], g["bulb"]))
    cx0, cy0 = (960, 560) if W > 1500 else (540, 800)
    p.append(glowdisc(cx0, cy0, 560 if W > 1500 else 620, "rgba(255,215,150,.38)", z=6))
    for (art, cx, cy, w, rot, bg, tp, z) in L["cards"]:
        p.append(card(art, cx, cy, w, rot=rot, bg=bg, tape=tp, z=z))
    wx, wy, ww = L["wheel"]
    p.append(U("wheel_tablet_xmas", wx, wy, ww, z=66, anchor="b", shadow="0 -8px 30px rgba(30,6,70,.35)"))
    for (n, x, y, h, rot) in L["brushes"]:
        iw, ih = sz(f"ui_el/cut/{n}.png")
        p.append(U(n, x, y, h * iw / ih, rot=rot, z=68))
    for (x, y, s) in L["sparks"]:
        p.append(spark(x, y, s))
    p.append(lattice_snow(W, H, 200, H - 80, 190 if W > 1500 else 150, 140, zone=None))
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}'
            f'.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.4;pointer-events:none;z-index:90}}.spark{{position:absolute;filter:drop-shadow(0 4px 10px rgba(52,16,104,.3))}}</style></head><body>'
            + "".join(p) + kit.NOISE + '</body></html>')
    h = HERE / f"premiere_clean_{name}.htm"
    h.write_text(html, encoding="utf-8")
    return h, W, H


def main():
    from playwright.sync_api import sync_playwright
    names = {"card": "premiere_clean_card_1920x1080", "details": "premiere_clean_details_1080x1920"}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for k, out in names.items():
            h, W, H = build(k)
            pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            pg.goto("file:///" + h.as_posix())
            pg.wait_for_timeout(2000)
            pg.screenshot(path=str(OUT / f"{out}.png"))
            pg.close()
        b.close()
    for out in names.values():
        im = Image.open(OUT / f"{out}.png").convert("RGB")
        im.save(OUT / f"{out}.png", optimize=True)
        print(out, im.size)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
