#!/usr/bin/env python3
"""Bộ Giáng sinh v3 — sửa theo phản hồi: tranh mới (không dùng tranh đã làm playable), khung 2 phong cảnh, khung 3 xếp lại + ống hút màu,
khung 4 nhiều texture cọ khớp đầu bút, khung 5 hộp quà mở tung nhiều tranh, khung 6 một con vật đứng trong tuyết.
Khung 1 GIỮ NGUYÊN (set5/…/1_hook.png). Chạy: PYTHONIOENCODING=utf-8 XMAS_SET=set6 python xmas3_build.py [khung ...] [--dev ipad|iphone]"""
import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ.setdefault("XMAS_SET", "set6")
from PIL import Image  # noqa: E402

from xmas2_lib import kit, X, C, el, card, flakes, sparkles, pill_label, hang, page2, snowfall  # noqa: E402
from xmas_frames_b import palette_card, toggle, dotted, bristle_svg  # noqa: E402

DECK = json.load(open(HERE / "copy_deck_xmas3.json", encoding="utf-8"))
SIZE = {"ipad": (2064, 2752), "iphone": (1290, 2796)}


def art(code, line=False):
    return f"art_s/{code}{'_line' if line else ''}.png"


def T(n):
    return DECK["slots"][n - 1]


def pegs(cx, y, w, rot=0, z=44):
    out = ""
    for dx in (-w * .22, w * .22):
        out += (f'<div style="position:absolute;left:{cx + dx - 22}px;top:{y - 40}px;width:44px;height:96px;border-radius:10px;background:linear-gradient(90deg,#E9C58E,#C8964F);'
                f'box-shadow:0 10px 14px rgba(20,4,70,.4);z-index:{z};transform:rotate({rot}deg)"><div style="position:absolute;left:19px;top:34px;width:6px;height:56px;background:rgba(80,40,10,.35);border-radius:3px"></div></div>')
    return out


# ── đường dây thông (pine_garland.png): viewBox 1600×(360+40), png 1800 rộng → khoảng cách theo bézier gốc
GP = [(20, 120), (300, 260), (560, 260), (800, 150), (800, 150), (1040, 40), (1300, 40), (1580, 160)]


def garland_y_view(xv):
    best = None
    for seg in (GP[0:4], GP[4:8]):
        p0, c1, c2, p3 = seg
        for k in range(0, 201):
            t = k / 200
            x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * p3[0]
            y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * p3[1]
            if best is None or abs(x - xv) < best[0]:
                best = (abs(x - xv), y)
    return best[1]


def garland(cx, cy, gw, z=30):
    """Đặt pine_garland, trả (html, hàm y_screen(x_screen))."""
    f = gw / 1600
    h = 400 * f
    left, top = cx - gw / 2, cy - h / 2

    def ys(x):
        xv = (x - left) / f
        return top + (garland_y_view(min(max(xv, 20), 1580)) + 20) * f
    return el("xel/pine_garland.png", cx, cy, gw, z=z, shadow="0 16px 20px rgba(20,4,70,.4)"), ys


# ───────────────── khung 2 — BẢNG MÀU NOEL, TRANH PHONG CẢNH ─────────────────
def f2(dev):
    W, H = SIZE[dev]
    t = T(2)
    rows = [("1840210001__xp_CandyCane", "Candy Cane", "#B41332"), ("1840210001__xp_Evergreen", "Evergreen", "#2F6B4A"), ("1840210001__xp_FrostedNight", "Frosted Night", "#33498F")]
    body = ""
    if dev == "ipad":
        g, ys = garland(W / 2, 1090, 2300)
        body += g
        xs = [350, 1032, 1714]
        for i, (code, name, tag) in enumerate(rows):
            cx = xs[i]
            ry = ys(cx) + 10
            cw = 590
            cy = ry + 30 + cw / 2
            body += card(art(code), cx, cy, cw, rot=[-3, 2, -2.5][i], bg="#EAF3FB", z=34 + i, pad=22)
            body += pegs(cx, ry, cw, rot=[-3, 2, -2.5][i])
            body += palette_card(cx + [8, 0, -8][i], cy + cw / 2 + 290, 640, name, [2, -2, 2][i], z=36 + i, tag_bg=tag)
        body += toggle(1032, 2350, 1000)
        body += (X("tree_snowy_a", 170, 2420, 480, rot=-2, z=12) + X("tree_snowy_b", 1900, 2400, 420, rot=3, z=12) + X("snowman", 1840, 2460, 400, rot=4, z=40)
                 + X("pinecone", 560, 2680, 170, rot=20, z=41) + X("pinecone", 700, 2710, 130, rot=-30, z=41) + X("bell_pair", 330, 2640, 250, rot=-8, z=41)
                 + X("gift_red", 1450, 2670, 240, rot=-6, z=40) + X("candy_cane", 1230, 2650, 230, rot=10, z=40)
                 + hang("bauble_green", 100, 400, 170, 0, z=38) + hang("bauble_red", 1960, 370, 180, 0, z=38) + hang("bell_pair", 1800, 320, 150, 0, z=38, dy=.2))
    else:
        g, ys = garland(W / 2, 1010, 1500)
        body += g
        ys_ = [1280, 1780, 2280]
        xs = [(300, 905), (990, 385), (300, 905)]
        for i, (code, name, tag) in enumerate(rows):
            ax, px = xs[i]
            body += card(art(code), ax, ys_[i], 490, rot=[-4, 4, -3][i], bg="#EAF3FB", z=34 + i, pad=18, tape="washi_red" if i != 1 else "washi_green", tape_rot=[-8, 6, -5][i])
            body += palette_card(px, ys_[i] + (28 if i != 1 else -8), 650, name, [3, -3, 3][i], z=36 + i, tag_bg=tag)
        body += toggle(645, 2640, 820)
        body += (X("tree_snowy_a", 100, 2650, 330, rot=-2, z=12) + X("snowman", 1170, 2640, 290, rot=4, z=40) + X("bell_pair", 400, 2740, 170, rot=-8, z=41)
                 + X("pinecone", 860, 2740, 110, rot=20, z=41) + X("candy_cane", 1010, 2720, 170, rot=10, z=40)
                 + hang("bauble_green", 90, 340, 130, 0, z=38) + hang("bauble_red", 1210, 320, 140, 0, z=38))
    return page2("2_palette", dev, "indigo", body, t["title"], t["sub"], y_front=int(H * .905), pine_seed=5)


# ───────────────── khung 3 — COLOR PEEK (xếp lại + ống hút màu) ─────────────────
def f3(dev):
    W, H = SIZE[dev]
    t = T(3)
    RED, GREEN, GOLD = "#C8102E", "#1F7A4D", "#F4C542"
    code = "1840260001"
    if dev == "ipad":
        x0, y0, wd = 400, 1030, 1300
        k = wd / 2300
        wx, wy = x0 + 1662 * k, y0 + 2612 * k
        dv = kit.device("ipad", "ui/brush_V_xmas.png", x0, y0, wd, rot=0, art=(f"art/{code}_line.png", f"art/{code}.png"), reveal=False, z=28)
        cw, cx, cy = 760, 520, 1260
        ex, ey = 880, 1260            # ống hút
        trail = [(ex - 60, ey + 250), (ex - 100, ey + 520), (wx - 200, wy - 520), (wx - 80, wy - 240), (wx, wy - 60)]
        dots = [(ex - 70, ey + 320, RED, 60), (ex - 110, ey + 620, GREEN, 54), (wx - 190, wy - 440, GOLD, 50)]
        body = (dv + card(art(code), cx, cy, cw, rot=-5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=-8, pad=26)
                + pill_label("Color Peek", cx - 150, cy - cw / 2 - 30, rot=-5, size=58, z=48, bg="#fff")
                + X("eyedropper", ex + 40, ey - 60, 330, rot=32, z=50)
                + X("tree_snowy_a", 1860, 2300, 430, rot=3, z=12) + X("snowman", 1870, 2480, 330, rot=4, z=40) + X("pine_garland", 1530, 960, 1000, rot=-6, z=30)
                + X("bell_pair", 1940, 1110, 190, rot=10, z=42) + X("pinecone", 130, 2560, 190, rot=14, z=41) + X("gift_red", 280, 2680, 250, rot=-6, z=41)
                + X("wreath", 130, 880, 220, rot=-8, z=42) + X("xmas_tree", 1930, 1780, 280, rot=4, z=20)
                + hang("bauble_gold", 130, 400, 170, 0, z=38) + hang("bauble_red", 1960, 330, 170, 0, z=38))
    else:
        x0, y0, wd = 220, 1000, 860
        k = wd / 1350
        wx, wy = x0 + (0.5 * 1206 + 72) * k, y0 + 2540 * k
        dv = kit.device("iphone", "ui/m_color_default_xmas.png", x0, y0, wd, rot=0, art=(f"art/{code}_line.png", f"art/{code}.png"), reveal=False, z=28)
        cw, cx, cy = 560, 360, 1230
        ex, ey = 620, 1230
        trail = [(ex - 40, ey + 220), (ex - 20, ey + 480), (wx + 60, wy - 520), (wx + 10, wy - 280), (wx, wy - 100)]
        dots = [(ex - 40, ey + 280, RED, 48), (ex - 10, ey + 560, GREEN, 44), (wx + 55, wy - 420, GOLD, 42)]
        body = (dv + card(art(code), cx, cy, cw, rot=-5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=-8, pad=20)
                + pill_label("Color Peek", cx - 110, cy - cw / 2 - 26, rot=-5, size=46, z=48, bg="#fff")
                + X("eyedropper", ex + 30, ey - 50, 250, rot=32, z=50)
                + X("tree_snowy_a", 1170, 2560, 300, rot=3, z=12) + X("bell_pair", 1170, 1000, 150, rot=10, z=42) + X("pinecone", 90, 2600, 150, rot=14, z=41)
                + X("wreath", 110, 900, 170, rot=-8, z=42) + X("gift_red", 230, 2700, 190, rot=-6, z=41) + X("pine_garland", 1000, 900, 700, rot=-5, z=30)
                + hang("bauble_gold", 120, 360, 140, 0, z=38) + hang("bauble_red", 1200, 330, 140, 0, z=38))
    d = "M" + " L".join(f"{x},{y}" for x, y in trail)
    body += dotted(d, W, H)
    for x, y, c, r in dots:
        body += (f'<div style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{c};border:{r * .22:.0f}px solid #fff;box-shadow:0 12px 24px rgba(20,4,70,.45);z-index:46"></div>')
    return page2("3_color-peek", dev, "plum", body, t["title"], t["sub"], y_front=int(H * .9), pine_seed=7, moon_at=(1800, 1000, 70) if dev == "ipad" else None)


# ───────────────── khung 4 — NHIỀU TEXTURE CỌ, ĐẦU BÚT KHỚP MÀU NÉT ─────────────────
def stroke_soft(d, color, w, sid):
    return (f'<defs><filter id="sb{sid}" filterUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="5000"><feGaussianBlur stdDeviation="{w * .16:.0f}"/></filter><filter id="sc{sid}" filterUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="5000"><feGaussianBlur stdDeviation="{w * .06:.0f}"/></filter></defs>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w * 1.35:.0f}" stroke-linecap="round" opacity=".38" filter="url(#sb{sid})"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w:.0f}" stroke-linecap="round" opacity=".85" filter="url(#sc{sid})"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w * .3:.0f}" stroke-linecap="round" opacity=".28" filter="url(#sc{sid})"/>')


def stroke_grain(d, color, w, sid):
    return (f'<defs><filter id="gr{sid}" filterUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="5000"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="{sid + 2}" result="n"/>'
            f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 9 -3.7" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
            f'<filter id="ge{sid}" filterUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="5000"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.09" numOctaves="2" seed="{sid}" result="e"/><feDisplacementMap in="SourceGraphic" in2="e" scale="26"/></filter></defs>'
            f'<g filter="url(#ge{sid})"><path d="{d}" fill="none" stroke="{color}" stroke-width="{w * .92:.0f}" stroke-linecap="round" opacity=".28"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w:.0f}" stroke-linecap="round" filter="url(#gr{sid})"/></g>')


def stroke_pen(x0, x1, y, color, sid, amp=70):
    """Nét bút mực: đường mảnh uốn, có vòng xoáy + nét đậm nhạt (dày dần/mỏng dần)."""
    d = (f"M{x0},{y + 10} C{x0 + (x1 - x0) * .18},{y - amp * 1.6} {x0 + (x1 - x0) * .28},{y + amp * 1.5} {x0 + (x1 - x0) * .38},{y} "
         f"C{x0 + (x1 - x0) * .44},{y - amp * 1.8} {x0 + (x1 - x0) * .56},{y - amp * 1.8} {x0 + (x1 - x0) * .56},{y - amp * .2} "
         f"C{x0 + (x1 - x0) * .56},{y + amp * 1.2} {x0 + (x1 - x0) * .44},{y + amp * .9} {x0 + (x1 - x0) * .5},{y} S{x0 + (x1 - x0) * .8},{y + amp} {x1},{y - 6}")
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="190 6 150 8 120 10 90 12 600" opacity=".45"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')


def curve(x0, x1, y, amp, sgn=1):
    return f"M{x0},{y + 14 * sgn} C{x0 + (x1 - x0) * .3},{y - amp * sgn} {x0 + (x1 - x0) * .65},{y + amp * sgn} {x1},{y - 10 * sgn}"


def tool_len(name, w):
    iw, ih = Image.open(HERE / "ui_el/cut" / f"{name}.png").size
    return w * ih / iw


def f4(dev):
    W, H = SIZE[dev]
    t = T(4)
    S = 1.0 if dev == "ipad" else 0.62
    ys = [1000, 1370, 1740, 2110, 2480] if dev == "ipad" else [1010, 1390, 1770, 2150, 2530]
    xs0, xe = (300, 1280) if dev == "ipad" else (150, 760)
    sw = 210 * S if dev == "ipad" else 150
    GOLD, GREEN, RED, WINE = "#F2B84B", "#3F9A62", "#D8434F", "#8E2C3B"
    rows = [("brush_soft_gold", 170 * S, GOLD, "Soft"), ("grain_green", 130 * S, GREEN, "Grain"), ("brush_red", 100 * S, RED, "Brush"), ("texture_snow", 250 * S, "#9CC9E8", "Texture"), ("autograph_wine", 120 * S, WINE, "Pen")]
    body = ""
    svg = f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:20;pointer-events:none" viewBox="0 0 {W} {H}">'
    bristle = []
    for i, (tool, tw, col, label) in enumerate(rows):
        y = ys[i]
        d = curve(xs0, xe, y, 60 * S, 1 if i % 2 == 0 else -1)
        if tool.startswith("brush_soft"):
            svg += stroke_soft(d, col, sw, i)
        elif tool.startswith("grain"):
            svg += stroke_grain(d, col, sw, i)
        elif tool.startswith("brush_red"):
            bristle.append((xs0, y + 14, xe, y - 10, 70 * S, 190 * S, col, 5))
        elif tool.startswith("autograph"):
            svg += stroke_pen(xs0, xe, y, col, i, 60 * S)
        L = tool_len(tool, tw)
        cx = xe - 30 * S + L / 2
        body += C(tool, cx, y, tw, rot=-90, z=30)
        body += pill_label(label, xs0 - 40 * S - 90 * S, y - 90 * S, rot=0, size=int(46 * S), z=36, bg="#fff") if False else ""
    svg += "</svg>"
    body = svg + (bristle_svg(bristle, W, H, z=21) if bristle else "") + body
    # texture: dải bông tuyết (nét của cọ texture) đặt đúng hàng 4
    y4 = ys[3]
    body += el("xel/snow_ribbon.png", (xs0 + xe) / 2 - 10, y4 + 6, (xe - xs0) * 1.12, rot=-2, z=22, shadow="0 14px 18px rgba(20,4,70,.35)")
    # nhãn tên từng cọ
    for i, (tool, tw, col, label) in enumerate(rows):
        body += pill_label(label, xs0 - 20 * S + 70 * S, ys[i] - 120 * S, rot=0, size=int(44 * S), z=36, bg="#fff")
    if dev == "ipad":
        body += (X("cocoa_mug", 330, 2690, 260, rot=-4, z=42) + X("tree_snowy_a", 1900, 2430, 400, rot=3, z=12)
                 + X("bell_pair", 1920, 880, 180, rot=12, z=42) + X("pinecone", 1800, 2700, 160, rot=-10, z=41) + X("pinecone", 1930, 2650, 120, rot=25, z=41)
                 + X("snowman", 110, 2420, 330, rot=-4, z=40) + X("gift_red", 800, 2690, 220, rot=-6, z=41) + X("candy_cane", 1200, 2680, 220, rot=10, z=41)
                 + hang("bauble_red", 110, 400, 170, 0, z=38) + hang("bauble_gold", 1960, 380, 170, 0, z=38))
    else:
        body += (X("cocoa_mug", 220, 2700, 180, rot=-4, z=42) + X("tree_snowy_a", 1170, 2560, 300, rot=3, z=12)
                 + X("bell_pair", 1170, 900, 130, rot=12, z=42) + X("pinecone", 1100, 2740, 120, rot=-10, z=41) + X("snowman", 90, 2520, 240, rot=-4, z=40)
                 + hang("bauble_red", 90, 340, 130, 0, z=38) + hang("bauble_gold", 1200, 320, 130, 0, z=38))
    return page2("4_brushes", dev, "plum", body, t["title"], t["sub"], y_front=int(H * .905), pine_seed=9)


# ───────────────── khung 5 — MỞ HỘP QUÀ, NHIỀU TRANH NHẢY RA ─────────────────
def f5(dev):
    W, H = SIZE[dev]
    t = T(5)
    main = ["1840080001", "1840090001", "1840070001"]
    stack = ["1840150001", "3020020001", "1840240001", "1840250001", "1840030001"]
    if dev == "ipad":
        bw = 1500
        bx, bb = 1032, 2600
        bh = bw * 900 / 1000
        top = bb - bh
        mouth = top + (360 + 40) / 900 * bh
        body = (el("xel/light_burst.png", bx, mouth - 250, 1500, z=6, op=.55, shadow="0 0 0 rgba(0,0,0,0)")
                # tranh phụ xếp chồng phía sau
                + card(art(stack[0]), 330, mouth - 520, 430, rot=-18, bg="#EAF3FB", z=12, pad=14) + card(art(stack[1]), 1730, mouth - 560, 430, rot=16, bg="#FFF2E6", z=12, pad=14)
                + card(art(stack[2]), 560, mouth - 700, 400, rot=-8, bg="#FFEAF0", z=13, pad=14) + card(art(stack[3]), 1500, mouth - 730, 400, rot=9, bg="#EAF7EE", z=13, pad=14)
                + card(art(stack[4]), 1032, mouth - 800, 420, rot=3, bg="#EAF3FB", z=14, pad=14)
                # 3 tranh chính
                + card(art(main[1]), 520, mouth - 300, 700, rot=-10, bg="#FFF6EA", z=20, pad=20) + card(art(main[2]), 1540, mouth - 290, 700, rot=9, bg="#FFF6EA", z=21, pad=20)
                + card(art(main[0]), 1032, mouth - 470, 800, rot=-1, bg="#FFF6EA", z=24, pad=22)
                + el("xel/confetti_burst.png", bx, mouth - 480, 1700, z=17, shadow="0 0 0 rgba(0,0,0,0)", extra="clip-path:inset(34% 0 0 0);")
                + el("xel/gift_open.png", bx, bb - bh / 2, bw, z=30, shadow="0 40px 60px rgba(20,4,70,.5)")
                + X("tree_snowy_a", 150, 2400, 460, rot=-2, z=12) + X("tree_snowy_b", 1930, 2420, 420, rot=3, z=12) + X("snowman", 1880, 2500, 360, rot=4, z=40)
                + X("pinecone", 210, 2680, 170, rot=20, z=41) + X("bell_pair", 360, 2640, 230, rot=-8, z=41)
                + hang("bauble_red", 110, 400, 170, 0, z=38) + hang("bauble_gold", 1960, 380, 170, 0, z=38) + hang("star_gold", 1780, 300, 140, 0, z=38, dy=.3))
    else:
        bw = 1200
        bx, bb = 645, 2690
        bh = bw * 900 / 1000
        top = bb - bh
        mouth = top + (360 + 40) / 900 * bh
        body = (el("xel/light_burst.png", bx, mouth - 200, 1100, z=6, op=.55, shadow="0 0 0 rgba(0,0,0,0)")
                + card(art(stack[0]), 170, mouth - 480, 350, rot=-18, bg="#EAF3FB", z=12, pad=10) + card(art(stack[1]), 1120, mouth - 500, 350, rot=16, bg="#FFF2E6", z=12, pad=10)
                + card(art(stack[2]), 340, mouth - 680, 330, rot=-8, bg="#FFEAF0", z=13, pad=10) + card(art(stack[3]), 960, mouth - 700, 330, rot=9, bg="#EAF7EE", z=13, pad=10)
                + card(art(stack[4]), 645, mouth - 760, 350, rot=3, bg="#EAF3FB", z=14, pad=10)
                + card(art(main[1]), 300, mouth - 330, 520, rot=-10, bg="#FFF6EA", z=20, pad=14) + card(art(main[2]), 990, mouth - 320, 520, rot=9, bg="#FFF6EA", z=21, pad=14)
                + card(art(main[0]), 645, mouth - 490, 640, rot=-1, bg="#FFF6EA", z=24, pad=16)
                + el("xel/confetti_burst.png", bx, mouth - 460, 1500, z=17, shadow="0 0 0 rgba(0,0,0,0)")
                + el("xel/gift_open.png", bx, bb - bh / 2, bw, z=30, shadow="0 40px 60px rgba(20,4,70,.5)")
                + X("tree_snowy_a", 100, 2560, 320, rot=-2, z=12) + X("snowman", 1180, 2620, 280, rot=4, z=40) + X("pinecone", 130, 2740, 120, rot=20, z=41)
                + X("bell_pair", 1150, 2740, 150, rot=-8, z=41)
                + hang("bauble_red", 90, 340, 130, 0, z=38) + hang("bauble_gold", 1200, 320, 130, 0, z=38))
    return page2("5_cozy-pages", dev, "night", body, t["title"], t["sub"], y_front=int(H * .915), pine_seed=11)


# ───────────────── khung 6 — MỘT CON VẬT ĐỨNG TRONG TUYẾT (quả cầu tuyết) ─────────────────
def globe(cx, cy, r, inner, z=30):
    d = r * 2
    glass = (f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z};overflow:hidden;'
             f'background:linear-gradient(180deg,#5B6CD0 0%,#8FA8EA 55%,#D3E4FA 100%);box-shadow:inset 0 0 {r * .25:.0f}px rgba(255,255,255,.45),0 40px 90px rgba(10,0,50,.55)">'
             f'<div style="position:absolute;left:{-r * .3}px;top:{r * 1.3}px;width:{d * 1.6}px;height:{r}px;border-radius:50%;background:#fff;box-shadow:0 -10px 30px rgba(255,255,255,.6)"></div></div>')
    shine = (f'<div style="position:absolute;left:{cx - r * .78}px;top:{cy - r * .86}px;width:{r * .5}px;height:{r * .9}px;border-radius:50%;transform:rotate(32deg);z-index:{z + 30};'
             f'background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));filter:blur(2px)"></div>'
             f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z + 31};box-shadow:inset 0 0 0 {max(6, r * .02):.0f}px rgba(255,255,255,.65)"></div>')
    base = (f'<div style="position:absolute;left:{cx - r * .62}px;top:{cy + r * .86}px;width:{r * 1.24}px;height:{r * .3}px;z-index:{z + 2};background:linear-gradient(180deg,#D8434F,#8E2C3B);border-radius:{r * .08}px {r * .08}px {r * .22}px {r * .22}px;'
            f'box-shadow:0 40px 70px rgba(10,0,50,.55), inset 0 6px 0 rgba(255,255,255,.35)"><div style="position:absolute;left:0;right:0;top:{r * .08}px;height:{r * .05}px;background:#F2B84B"></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:{r * .06}px;height:{r * .05}px;background:#F2B84B"></div></div>')
    return glass + inner + shine + base


def f6(dev):
    W, H = SIZE[dev]
    t = T(6)
    code = "1840220001"
    if dev == "ipad":
        cx, cy, r = 1032, 1700, 800
        inner = (el(art(code), cx, cy - 20, 1180, z=36, shadow="0 14px 20px rgba(20,4,70,.25)") + X("tree_snowy_a", cx - 560, cy + 330, 260, z=33) + X("tree_snowy_b", cx + 560, cy + 350, 240, z=33)
                 + snowfall(W, H, seed=77, y0=cy - r + 80, y1=cy + r - 40, n=50, zone=(0, 0, 0, 0), z=38, size=1.2))
        body = (globe(cx, cy, r, inner) + X("snowman", 230, 2400, 430, rot=-4, z=60) + X("penguin", 1840, 2500, 330, rot=4, z=60)
                + X("gift_blue", 520, 2700, 240, rot=-6, z=60) + X("candy_cane", 1500, 2680, 240, rot=10, z=60) + X("pinecone", 1200, 2710, 160, rot=20, z=61)
                + X("bell_pair", 140, 1500, 230, rot=-10, z=60) + X("wreath", 1930, 1520, 260, rot=10, z=60)
                + X("tree_snowy_a", 130, 2050, 330, rot=-3, z=58) + X("tree_snowy_b", 1930, 2070, 310, rot=3, z=58)
                + hang("bauble_red", 110, 400, 180, 0, z=38) + hang("bauble_gold", 1960, 380, 170, 0, z=38) + hang("bell_pair", 1780, 320, 150, 0, z=38, dy=.2))
    else:
        cx, cy, r = 645, 1700, 610
        inner = (el(art(code), cx, cy - 10, 900, z=36, shadow="0 14px 20px rgba(20,4,70,.25)") + X("tree_snowy_a", cx - 390, cy + 240, 170, z=33) + X("tree_snowy_b", cx + 390, cy + 250, 160, z=33)
                 + snowfall(W, H, seed=77, y0=cy - r + 60, y1=cy + r - 30, n=36, zone=(0, 0, 0, 0), z=38, size=1.0))
        body = (globe(cx, cy, r, inner) + X("snowman", 150, 2500, 320, rot=-4, z=60) + X("penguin", 1170, 2560, 240, rot=4, z=60)
                + X("gift_blue", 430, 2730, 170, rot=-6, z=60) + X("candy_cane", 900, 2710, 180, rot=10, z=60) + X("pinecone", 700, 2740, 110, rot=20, z=61)
                + X("bell_pair", 100, 1230, 150, rot=-10, z=60) + X("wreath", 1190, 1240, 170, rot=10, z=60)
                + hang("bauble_red", 90, 340, 130, 0, z=38) + hang("bauble_gold", 1200, 320, 130, 0, z=38))
    return page2("6_closer", dev, "indigo", body, t["title"], t["sub"], y_front=int(H * .91), pine_seed=13)


FRAMES = {2: f2, 3: f3, 4: f4, 5: f5, 6: f6}


def main():
    args = sys.argv[1:]
    devs = ["ipad", "iphone"]
    if "--dev" in args:
        i = args.index("--dev")
        devs = [args[i + 1]]
        args = args[:i] + args[i + 2:]
    ns = [int(a) for a in args] or sorted(FRAMES)
    for n in ns:
        for d in devs:
            FRAMES[n](d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
