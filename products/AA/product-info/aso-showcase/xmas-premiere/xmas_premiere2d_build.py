#!/usr/bin/env python3
"""PREMIERE Giáng sinh AA (nền 2D chiều sâu, KHÔNG dây đèn): + tranh thú cưng đã tô + bánh xe màu Noel + cọ + bóng xe trượt tuyết.
Ra: out_premiere/premiere_v6_<tone>_<card1920x1080|details1080x1920>.png.  Chạy: PYTHONIOENCODING=utf-8 python premiere2d_build.py [night|classic]"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import bg2d_build as B  # noqa: E402

OUT = HERE / "out_premiere"
OUT.mkdir(exist_ok=True)


def el(src, cx, cy, w, rot=0, z=46, anchor="c", shadow="0 22px 30px rgba(20,4,70,.4)"):
    iw, ih = B.sz(src)
    h = w * ih / iw
    top = cy - h / 2 if anchor == "c" else cy - h
    return (f'<img src="{src}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{top:.0f}px;width:{w:.0f}px;height:{h:.0f}px;transform:rotate({rot}deg);transform-origin:50% 100%;z-index:{z};filter:drop-shadow({shadow})">')


def card(art, cx, cy, w, rot=0, bg="#FFF3E6", z=46, tape="washi_red", tape_rot=-5):
    pad, rad = w * .035, w * .075
    t = el(f"xel/{tape}.png", cx + w * .03, cy - w / 2 - w * .004, w * .34, rot=rot + tape_rot, z=z + 2, shadow="0 6px 10px rgba(30,6,70,.25)") if tape else ""
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w / 2:.0f}px;width:{w:.0f}px;height:{w:.0f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{rad:.0f}px;padding:{pad:.0f}px;box-shadow:0 40px 70px -16px rgba(10,3,50,.65),0 10px 24px rgba(10,3,50,.35)">'
            f'<div style="width:100%;height:100%;border-radius:{rad - pad:.0f}px;background:{bg};overflow:hidden"><img src="art_s/{art}.png" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>' + t)


CRM = "#FFF3E6"
LAY = {
    "land": dict(
        sleigh=(1010, 270, 1100),
        cards=[("1830040001", 330, 640, 330, -11, "washi_green", 46), ("1830080001", 1590, 640, 330, 11, "washi_green", 46),
               ("1830030001", 105, 790, 240, -7, "washi_red", 44), ("1840490001", 1815, 790, 240, 8, "washi_red", 44),
               ("1840270001", 625, 700, 390, -7, "washi_green", 50), ("1830010001", 1295, 700, 390, 7, "washi_green", 50),
               ("1840280001", 960, 630, 520, 0, "washi_red", 54)],
        wheel=(960, 1095, 520), brushes=[("brush_red", 700, 975, 290, -22), ("brush_soft_gold", 770, 1020, 290, -12), ("grain_green", 1225, 1000, 280, 20)]),
    "port": dict(
        sleigh=(480, 290, 980),
        cards=[("1840280001", 290, 700, 450, -3, "washi_red", 46), ("1830040001", 790, 760, 450, 3, "washi_green", 46),
               ("1830080001", 290, 1230, 450, 3, "washi_green", 46), ("1840270001", 790, 1290, 450, -3, "washi_red", 46)],
        wheel=(540, 1935, 700), brushes=[("brush_red", 215, 1740, 320, -18), ("brush_soft_gold", 300, 1790, 320, -8), ("grain_green", 870, 1770, 310, 16)]),
}


def extra(mode):
    L = LAY[mode]
    sx, sy, sw = L["sleigh"]
    out = el("xel/sleigh_sil_gifts.png", sx, sy, sw, z=44, shadow="0 0 0 rgba(0,0,0,0)")
    for (art, cx, cy, w, rot, tp, z) in L["cards"]:
        out += card(art, cx, cy, w, rot=rot, bg=CRM, tape=tp, z=z)
    wx, wy, ww = L["wheel"]
    out += el("ui_el/cut/wheel_tablet_xmas.png", wx, wy, ww, z=60, anchor="b", shadow="0 -8px 30px rgba(30,6,70,.35)")
    for (n, x, y, h, rot) in L["brushes"]:
        iw, ih = B.sz(f"ui_el/cut/{n}.png")
        out += el(f"ui_el/cut/{n}.png", x, y, h * iw / ih, rot=rot, z=62)
    return out


def main():
    from playwright.sync_api import sync_playwright
    tones = [a for a in sys.argv[1:] if a in B.TONE] or list(B.TONE)
    names = {"land": "card_1920x1080", "port": "details_1080x1920"}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for t in tones:
            for m in ("land", "port"):
                f, W, H = B.build(t, m, lights_on=False, extra=extra(m), tag="_prem")
                pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
                pg.goto("file:///" + f.as_posix())
                pg.wait_for_timeout(1800)
                o = OUT / f"premiere_v6_{t}_{names[m]}.png"
                pg.screenshot(path=str(o))
                pg.close()
                Image.open(o).convert("RGB").save(o, optimize=True)
                print(o.name, W, H)
        b.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
