#!/usr/bin/env python3
"""PREMIERE Giáng sinh AA (App Store In-App Event): Event Card 1920x1080 + Event Details 1080x1920. KHÔNG chữ/logo.
Ý tưởng: nền đêm Noel (bộ xmas_bg2) · cây thông treo tất/chuông/bóng · quà chất quanh gốc · hộp quà xanh to nhất mở nắp, tranh Noel bay ra ·
bánh xe màu Noel + cọ đỏ/vàng/xanh + xô sơn đỏ.  Chạy: PYTHONIOENCODING=utf-8 python premiere_gift_build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import kit  # noqa: E402
from xmas2_lib import SKY, aurora, moon, hills  # noqa: E402
from xmas_bg import star_lattice, lattice_snow, pine_row  # noqa: E402
from xmas_bg2 import F, hang  # noqa: E402

OUT = HERE / "premiere_out"
OUT.mkdir(exist_ok=True)
_S = {}


def sz(p):
    if p not in _S:
        _S[p] = Image.open(HERE / p).size
    return _S[p]


def E(src, cx, cy, w, rot=0, z=40, op=1, flip=False, anchor="c", shadow="0 22px 30px rgba(20,4,70,.38)", extra=""):
    iw, ih = sz(src)
    h = w * ih / iw
    top = cy - h / 2 if anchor == "c" else cy - h
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{src}" style="position:absolute;left:{cx - w / 2:.1f}px;top:{top:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:{tr};transform-origin:50% {"50%" if anchor == "c" else "100%"};'
            f'z-index:{z};opacity:{op};filter:drop-shadow({shadow});{extra}">')


def X(n, *a, **k):
    return E(f"xel/{n}.png", *a, **k)


def U(n, *a, **k):
    return E(f"ui_el/cut/{n}.png", *a, **k)


def card(art, cx, cy, w, rot=0, bg="#FFF3E6", z=60, tape="washi_red", tape_rot=-5):
    pad, rad = w * .035, w * .075
    t = X(tape, cx + w * .03, cy - w / 2 - w * .004, w * .34, rot=rot + tape_rot, z=z + 2, shadow="0 6px 10px rgba(30,6,70,.25)") if tape else ""
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w / 2:.0f}px;width:{w:.0f}px;height:{w:.0f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{rad:.0f}px;padding:{pad:.0f}px;box-shadow:0 40px 70px -16px rgba(20,4,70,.6),0 10px 24px rgba(20,4,70,.32)">'
            f'<div style="width:100%;height:100%;border-radius:{rad - pad:.0f}px;background:{bg};overflow:hidden"><img src="art_s/{art}.png" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>' + t)


def glowdisc(cx, cy, r, col, z=3):
    return f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:radial-gradient(closest-side,{col},rgba(255,255,255,0));z-index:{z}"></div>'


def spark(cx, cy, s, op=.95, col="#fff", z=70):
    return kit.sparkle(cx, cy, s, color=col, rot=0, op=op, z=z)


LAY = {
    "card": dict(
        W=1920, H=1080, moon=(900, 215, 66), y_back=800, y_front=950, pines=dict(base=820, n=14, hmin=140, hmax=210),
        lights=[("lights_swag", 230, 120, 470, 0, 0), ("lights_swag", 1690, 120, 470, 0, 1), ("lights_swag", 960, 70, 470, 0, 0)],
        hangs=[("bauble_c", 105, 300, 130, 8), ("bells", 255, 255, 120, 0), ("bells", 1665, 255, 120, 0), ("bauble_a", 1810, 300, 130, -8)],
        tree=(470, 1040, 560), gifts=[("gifts", 420, 1070, 520, 0, 52), ("group7472", 150, 1070, 330, 0, 50)],
        candy=[(210, 930, 230, -16), (760, 960, 210, 18)], stock=[(225, 520, 150, -8), (730, 620, 140, 10)],
        gift=(1340, 1060, 600), burst=(1340, 560, 1000),
        cards=[("1840200001", 1090, 520, 330, -13, "#FFEFE4", "washi_green", 56), ("1830080001", 1585, 520, 330, 12, "#E7F3FB", "washi_green", 56), ("1840480001__xp_ClassicChristmas", 1340, 470, 470, 3, "#FFF3E6", "washi_red", 60)],
        wheel=(1730, 1010, 430), brushes=[("brush_red", 1085, 800, 280, -24), ("brush_soft_gold", 1130, 850, 280, -14), ("grain_green", 1590, 820, 270, 22)], bucket=(1830, 770, 150),
        sparks=[(1000, 300, 70), (1700, 420, 60), (1340, 160, 80), (860, 800, 50), (1250, 280, 46)],
    ),
    "details": dict(
        W=1080, H=1920, moon=(600, 520, 66), y_back=1380, y_front=1700, pines=dict(base=1400, n=8, hmin=200, hmax=300),
        lights=[("lights_swag", 150, 130, 340, 0, 0), ("lights_swag", 930, 130, 340, 0, 1), ("lights_swag", 540, 70, 340, 0, 0)],
        hangs=[("bauble_c", 60, 330, 100, 8), ("bells", 150, 290, 95, 0), ("bells", 930, 290, 95, 0), ("bauble_a", 1020, 330, 100, -8)],
        tree=(300, 1760, 640), gifts=[("gifts", 290, 1800, 560, 0, 52), ("group7472", 110, 1800, 330, 0, 50)],
        candy=[(80, 1640, 220, -16), (640, 1700, 190, 18)], stock=[(120, 720, 130, -8), (480, 640, 120, 10)],
        gift=(760, 1780, 600), burst=(740, 1150, 1100),
        cards=[("1840200001", 560, 1060, 330, -14, "#FFEFE4", "washi_green", 56), ("1830080001", 960, 1020, 330, 13, "#E7F3FB", "washi_green", 56), ("1840480001__xp_ClassicChristmas", 760, 960, 520, 3, "#FFF3E6", "washi_red", 60)],
        wheel=(700, 1900, 440), brushes=[("brush_red", 560, 1540, 270, -20), ("brush_soft_gold", 625, 1600, 270, -10), ("grain_green", 1000, 1520, 280, 20)], bucket=(1005, 1780, 150),
        sparks=[(560, 560, 70), (1000, 760, 60), (760, 480, 80), (420, 1280, 50), (880, 1240, 46)],
    ),
}


def build(name):
    L = LAY[name]
    W, H = L["W"], L["H"]
    c0, c1, c2 = SKY["night"]
    p = [f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{c0} 0%,{c1} 44%,{c2} 100%)"></div>', aurora(W, H)]
    p.append(star_lattice(W, dict(dx=190 if W > 1500 else 150, dy=140, y0=140, y1=int(H * .62), skip=(0, 0, 0, 0)), L["moon"]))
    p.append(moon(*L["moon"]))
    f = L["pines"]
    p.append(pine_row(W, f["base"], f["n"], f["hmin"], f["hmax"], z=3))
    p.append(hills(W, H, L["y_back"], L["y_front"]))
    p.append(f'<div style="position:absolute;left:0;top:{L["y_front"] + 40}px;width:{W}px;height:{H - L["y_front"] - 40}px;background:#F4F0FF;z-index:5"></div>')
    for (n, cx, cy, w, rot, fl) in L["lights"]:
        p.append(F(n, cx, cy, w, rot=rot, z=36, flip=bool(fl), shadow="0 6px 10px rgba(20,4,70,.3)"))
    for (n, x, y, w, rot) in L["hangs"]:
        p.append(hang(n, x, y, w, rot=rot))
    # cây thông (có tất/găng/bóng/dây đèn) + quà quanh gốc
    tx, ty, tw = L["tree"]
    p.append(F("tree_gifts", tx, ty, tw, z=30, anchor="b"))
    for (n, x, y, w, rot, z) in L["gifts"]:
        p.append(F(n, x, y, w, rot=rot, z=z, anchor="b"))
    for (x, y, w, rot) in L["candy"]:
        p.append(X("candy_cane", x, y, w, rot=rot, z=54))
    for (x, y, w, rot) in L["stock"]:
        p.append(f'<div style="position:absolute;left:{x - 2}px;top:0;width:4px;height:{max(0, y - w * .42):.0f}px;background:rgba(255,255,255,.78);z-index:33"></div>')
        p.append(X("stocking", x, y, w, rot=rot, z=34))
    # hộp quà to nhất mở nắp + tia sáng + tranh bay ra
    bx, by, bw = L["gift"]
    ux, uy, ur = L["burst"]
    p.append(f'<div style="position:absolute;left:{ux - ur / 2}px;top:{uy - ur / 2}px;width:{ur}px;height:{ur}px;z-index:20;background:repeating-conic-gradient(from 4deg,rgba(255,236,170,.42) 0deg 5deg,rgba(255,236,170,0) 5deg 16deg);'
             f'-webkit-mask-image:radial-gradient(closest-side,#000 10%,transparent 100%);mask-image:radial-gradient(closest-side,#000 10%,transparent 100%)"></div>')
    p.append(glowdisc(ux, uy + 80, ur * .5, "rgba(255,225,150,.55)", z=19))
    for (art, cx, cy, w, rot, bg, tp, z) in L["cards"]:
        p.append(card(art, cx, cy, w, rot=rot, bg=bg, tape=tp, z=z))
    p.append(X("gift_open2", bx, by, bw, z=64, anchor="b"))
    # bánh xe màu Noel + cọ đỏ/vàng/xanh + xô sơn đỏ
    wx, wy, ww = L["wheel"]
    p.append(U("wheel_tablet_xmas", wx, wy, ww, z=66, anchor="b", shadow="0 -8px 30px rgba(30,6,70,.35)"))
    for (n, x, y, h, rot) in L["brushes"]:
        iw, ih = sz(f"ui_el/cut/{n}.png")
        p.append(U(n, x, y, h * iw / ih, rot=rot, z=68))
    bkx, bky, bkw = L["bucket"]
    p.append(U("bucket_red", bkx, bky, bkw, rot=8, z=67))
    for (x, y, s) in L["sparks"]:
        p.append(spark(x, y, s))
    p.append(lattice_snow(W, H, 160, H - 80, 190 if W > 1500 else 150, 140, zone=None))
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}'
            f'.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.4;pointer-events:none;z-index:90}}.spark{{position:absolute;filter:drop-shadow(0 4px 10px rgba(52,16,104,.3))}}</style></head><body>'
            + "".join(p) + kit.NOISE + '</body></html>')
    h = HERE / f"premiere_{name}.htm"
    h.write_text(html, encoding="utf-8")
    return h, W, H


def main():
    from playwright.sync_api import sync_playwright
    names = {"card": "premiere_card_1920x1080", "details": "premiere_details_1080x1920"}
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
