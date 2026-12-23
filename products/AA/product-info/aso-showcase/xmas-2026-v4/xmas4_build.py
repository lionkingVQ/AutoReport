#!/usr/bin/env python3
"""Bộ Giáng sinh v4: TẤT CẢ ảnh thay background (element Figma), tranh mới từ folder Drive 11_2 (có động vật, chủ đề mùa đông/Noel).
1 palette Modern Christmas (bánh xe) · 2 palette Classic Christmas / Vintage Harvest / Basic · 3 ống hút màu nhỏ như app · 5,6 thay tranh · hộp quà làm lại.
Chạy: PYTHONIOENCODING=utf-8 XMAS_SET=set7 python xmas4_build.py [khung ...] [--dev ipad|iphone]"""
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ.setdefault("XMAS_SET", "set7")
from PIL import Image  # noqa: E402

import kit  # noqa: E402
import xmas_frames_b as fb  # noqa: E402
from xmas_lib import X, C, el, card, pill_label, stroke_path, snowfall  # noqa: E402
from xmas3_build import bristle_svg, stroke_soft, stroke_grain, stroke_pen, curve, tool_len, pegs  # noqa: E402
from xmas_bg2 import F  # noqa: E402

kit.CANVAS.update({"ui/brush_V_modern.png": (348, 558, 1955, 2165), "ui/m_color_default_modern.png": (144, 892, 1415, 2163)})
fb.PAL.update(json.load(open(HERE / "palettes_xmas4.json", encoding="utf-8")))
DECK = json.load(open(HERE / "copy_deck_xmas3.json", encoding="utf-8"))
SIZE = {"ipad": (2064, 2752), "iphone": (1290, 2796)}


def T(n):
    return DECK["slots"][n - 1]


def art(code, line=False):
    return f"art_s/{code}{'_line' if line else ''}.png"


def page3(name, dev, body, title, sub, bgv=""):
    W, H = SIZE[dev]
    d = dict(kit.DEV[dev])
    off = 40 if dev == "ipad" else 30
    base = os.environ.get("SHOWCASE_BASE") == "1"
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AA xmas4 {name}</title><style>{kit.css(dev, d)}'
            f'h1{{top:{d["h1_top"] + off}px}} .sub{{top:{d["sub_top"] + off}px}}{"h1,.sub{visibility:hidden}" if base else ""}</style></head><body>'
            f'<img src="bg/xmas_bg2_{dev}{bgv}.png" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:0">'
            f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 12%,rgba(30,10,90,.55),rgba(30,10,90,0) 55%);z-index:1"></div>'
            f'{body}<h1>{title}</h1><p class="sub">{sub}</p></body></html>')
    f = HERE / f"x4_{dev}_{name}.html"
    out = HERE / (os.environ["XMAS_SET"] + ("_base" if base else "")) / dev / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")
    r = subprocess.run([sys.executable, str(kit.REPO / "scripts" / "render_html.py"), "--html", str(f), "--out", str(out), "--width", str(W), "--height", str(H)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, name, (r.stdout + r.stderr).strip()[-60:])


def dots(trail, items, W, H):
    d = "M" + " L".join(f"{x},{y}" for x, y in trail)
    out = fb.dotted(d, W, H)
    for x, y, c, r in items:
        out += (f'<div style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{c};border:{r * .22:.0f}px solid #fff;box-shadow:0 12px 24px rgba(20,4,70,.45);z-index:46"></div>')
    return out


# ───────────── 1 — HOOK (bánh xe Modern Christmas) ─────────────
def f1(dev):
    W, H = SIZE[dev]
    t = T(1)
    if dev == "ipad":
        dv = kit.device("ipad", "ui/brush_V_modern.png", 290, 850, 1480, rot=0, art=("art/1840490001_line.png", "art/1840490001.png"), reveal=True, z=28)
        body = (dv + C("wheel_tablet_modern", 1250, H - 381, 1400, z=34, shadow="0 -10px 40px rgba(30,6,70,.35)")
                + C("brush_soft", 1730, 1980, 190, rot=22, z=24) + C("grain", 1870, 1900, 150, rot=36, z=23) + C("brush", 1640, 1940, 120, rot=14, z=25)
                + C("bucket", 1760, 1180, 360, rot=8, z=26)
                + F("wreath", 1850, 1010, 230, rot=10, z=44) + F("bells", 140, 1040, 200, rot=-10, z=44))
    else:
        dv = kit.device("iphone", "ui/m_color_default_modern.png", 140, 760, 1010, rot=0, art=("art/1840490001_line.png", "art/1840490001.png"), reveal=True, z=28)
        body = (dv + C("wheel_tablet_modern", 540, H - 310, 1040, z=34, shadow="0 -10px 40px rgba(30,6,70,.35)")
                + C("brush_soft", 1125, 1780, 160, rot=22, z=24) + C("grain", 1230, 1700, 124, rot=34, z=23) + C("bucket", 1105, 1010, 270, rot=8, z=26)
                + F("wreath", 1190, 860, 160, rot=10, z=44) + F("bells", 90, 900, 130, rot=-10, z=44))
    page3("1_hook", dev, body, t["title"], t["sub"])


# ───────────── 2 — 3 BẢNG MÀU: Classic Christmas / Vintage Harvest / Basic ─────────────
def f2(dev):
    W, H = SIZE[dev]
    t = T(2)
    rows = [("1840480001__xp_ClassicChristmas", "Classic Christmas", "#9E1B2C"), ("1840480001__xp_VintageHarvest", "Vintage Harvest", "#8B5A2B"), ("1840480001__xp_Basic", "Basic", "#3E3B47")]
    body = ""
    if dev == "ipad":
        body += ('<svg style="position:absolute;left:0;top:0;width:2064px;height:1200px;z-index:30;pointer-events:none" viewBox="0 0 2064 1200">'
                 '<path d="M-20,930 Q1032,1030 2084,930" fill="none" stroke="#F2E6C8" stroke-width="9" stroke-linecap="round" style="filter:drop-shadow(0 8px 8px rgba(20,4,70,.4))"/></svg>')
        xs = [350, 1032, 1714]
        for i, (code, name, tag) in enumerate(rows):
            cx = xs[i]
            tt = (cx + 20) / 2104
            ry = 930 + 100 * 2 * tt * (1 - tt) * 2 - 0
            cw = 590
            cy = ry + 30 + cw / 2
            body += fb.card(art(code), cx, cy, cw, rot=[-3, 2, -2.5][i], bg="#EAF3FB", z=34 + i, pad=22) + pegs(cx, ry, cw, rot=[-3, 2, -2.5][i])
            body += fb.palette_card(cx + [8, 0, -8][i], cy + cw / 2 + 290, 640, name, [2, -2, 2][i], z=36 + i, tag_bg=tag)
        body += fb.toggle(1032, 2330, 1000)
    else:
        ys_ = [1180, 1700, 2220]
        xs = [(300, 905), (990, 385), (300, 905)]
        for i, (code, name, tag) in enumerate(rows):
            ax, px = xs[i]
            body += fb.card(art(code), ax, ys_[i], 490, rot=[-4, 4, -3][i], bg="#EAF3FB", z=34 + i, pad=18, tape="washi_red" if i != 1 else "washi_green", tape_rot=[-8, 6, -5][i])
            body += fb.palette_card(px, ys_[i] + (28 if i != 1 else -8), 650, name, [3, -3, 3][i], z=36 + i, tag_bg=tag)
        body += fb.toggle(645, 2560, 820)
    page3("2_palette", dev, body, t["title"], t["sub"], "_nopine_nogift")


# ───────────── 3 — COLOR PEEK (ống hút nhỏ như app) ─────────────
def f3(dev):
    W, H = SIZE[dev]
    t = T(3)
    RED, GREEN, GOLD = "#C8102E", "#1F7A4D", "#F4C542"
    code = "1840400001"
    if dev == "ipad":
        x0, y0, wd = 400, 1030, 1300
        k = wd / 2300
        wx, wy = x0 + 1662 * k, y0 + 2612 * k
        dv = kit.device("ipad", "ui/brush_V_modern.png", x0, y0, wd, rot=0, art=(f"art/{code}_line.png", f"art/{code}.png"), reveal=False, z=28)
        cw, cx, cy = 760, 520, 1260
        dx, dy = cx + cw / 2 - 40, cy + cw / 2 - 20     # nút ống hút gắn góc dưới thẻ mẫu
        trail = [(dx + 10, dy + 60), (dx + 60, dy + 330), (wx - 200, wy - 520), (wx - 80, wy - 240), (wx, wy - 60)]
        items = [(dx + 20, dy + 120, RED, 54), (dx + 80, dy + 420, GREEN, 50), (wx - 190, wy - 440, GOLD, 46)]
        body = (dv + card(art(code), cx, cy, cw, rot=-5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=-8, pad=26)
                + pill_label("Color Peek", cx - 150, cy - cw / 2 - 30, rot=-5, size=58, z=48, bg="#fff") + X("dropper", dx, dy, 150, z=52)
                + F("wreath", 1880, 1090, 220, rot=10, z=44) + F("bells", 130, 1010, 190, rot=-10, z=44))
    else:
        x0, y0, wd = 220, 1000, 860
        k = wd / 1350
        wx, wy = x0 + (0.5 * 1206 + 72) * k, y0 + 2540 * k
        dv = kit.device("iphone", "ui/m_color_default_modern.png", x0, y0, wd, rot=0, art=(f"art/{code}_line.png", f"art/{code}.png"), reveal=False, z=28)
        cw, cx, cy = 560, 360, 1230
        dx, dy = cx + cw / 2 - 30, cy + cw / 2 - 10
        trail = [(dx + 10, dy + 50), (dx + 30, dy + 300), (wx + 60, wy - 520), (wx + 10, wy - 280), (wx, wy - 100)]
        items = [(dx + 15, dy + 100, RED, 44), (dx + 40, dy + 360, GREEN, 40), (wx + 55, wy - 420, GOLD, 38)]
        body = (dv + card(art(code), cx, cy, cw, rot=-5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=-8, pad=20)
                + pill_label("Color Peek", cx - 110, cy - cw / 2 - 26, rot=-5, size=46, z=48, bg="#fff") + X("dropper", dx, dy, 110, z=52)
                + F("wreath", 1190, 940, 160, rot=10, z=44) + F("bells", 100, 900, 130, rot=-10, z=44))
    body += dots(trail, items, W, H)
    page3("3_color-peek", dev, body, t["title"], t["sub"])


# ───────────── 4 — CỌ (bố cục cũ: 5 hàng cọ thẳng, đầu bút khớp màu nét) ─────────────
def f4(dev):
    W, H = SIZE[dev]
    t = T(4)
    S = 1.0 if dev == "ipad" else 0.62
    ys = [1000, 1370, 1740, 2110, 2480] if dev == "ipad" else [1010, 1390, 1770, 2150, 2530]
    xs0, xe = (220, 1170) if dev == "ipad" else (130, 700)
    sw = 210 * S if dev == "ipad" else 150
    GOLD, GREEN, RED, WINE = "#F2B84B", "#3F9A62", "#D8434F", "#8E2C3B"
    def twl(tool, length):
        iw, ih = Image.open(HERE / "ui_el/cut" / f"{tool}.png").size
        return length * iw / ih
    rows = [("brush_soft_gold", twl("brush_soft_gold", 760 * S), GOLD, "Soft"), ("grain_green", twl("grain_green", 780 * S), GREEN, "Grain"), ("brush_red", twl("brush_red", 780 * S), RED, "Brush"),
            ("texture_snow", twl("texture_snow", 660 * S), "#9CC9E8", "Texture"), ("autograph_wine", twl("autograph_wine", 720 * S), WINE, "Pen")]
    svg = f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:20;pointer-events:none" viewBox="0 0 {W} {H}">'
    bristle, tools = [], ""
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
        tools += C(tool, xe - 30 * S + L / 2, y, tw, rot=-90, z=30)
    svg += "</svg>"
    y4 = ys[3]
    body = svg + (bristle_svg(bristle, W, H, z=21) if bristle else "") + tools
    body += el("xel/snow_ribbon.png", (xs0 + xe) / 2 - 10, y4 + 6, (xe - xs0) * 1.12, rot=-2, z=22, shadow="0 14px 18px rgba(20,4,70,.35)")
    for i, (tool, tw, col, label) in enumerate(rows):
        body += pill_label(label, xs0 - 20 * S + 70 * S, ys[i] - 120 * S, rot=0, size=int(44 * S), z=36, bg="#fff")
    page3("4_brushes", dev, body, t["title"], t["sub"], "_bare")


# ───────────── 5 — MỞ HỘP QUÀ, NHIỀU TRANH NHẢY RA ─────────────
def f5(dev):
    W, H = SIZE[dev]
    t = T(5)
    main = ["1840340001", "1840410001", "1840540001"]
    stack = ["1960200001", "1840460001", "1840520001", "1960240001", "1940730001"]
    if dev == "ipad":
        bw, bx, bb = 1700, 1032, 2700
        st = [(270, 1430, 430, -19, "#EAF3FB"), (1800, 1390, 430, 17, "#FFF2E6"), (500, 1200, 400, -9, "#FFEAF0"), (1560, 1160, 400, 10, "#EAF7EE"), (1032, 1060, 420, 3, "#EAF3FB")]
        mn = [(470, 1680, 700, -11), (1590, 1690, 700, 10), (1032, 1480, 800, -1)]
    else:
        bw, bx, bb = 1400, 645, 2700
        st = [(190, 1700, 350, -19, "#EAF3FB"), (1100, 1680, 350, 17, "#FFF2E6"), (330, 1480, 330, -9, "#FFEAF0"), (970, 1460, 330, 10, "#EAF7EE"), (645, 1390, 350, 3, "#EAF3FB")]
        mn = [(265, 1870, 520, -11), (1025, 1880, 520, 10), (645, 1680, 640, -1)]
    bh = bw * 1104 / 1272
    cy = bb - bh / 2
    body = ""
    for i, (x, y, w, rot, bgc) in enumerate(st):
        body += card(art(stack[i]), x, y, w, rot=rot, bg=bgc, z=12 + i // 2, pad=int(w * .03))
    for i, (x, y, w, rot) in enumerate(mn):
        body += card(art(main[i]), x, y, w, rot=rot, bg="#FFF6EA", z=20 + (2 if i == 2 else i), pad=int(w * .03))
    body += el("xel/confetti_burst.png", bx, cy - bh * .5, bw * 1.15, z=17, shadow="0 0 0 rgba(0,0,0,0)", extra="clip-path:inset(34% 0 0 0);")
    page3("5_cozy-pages", dev, body, t["title"], t["sub"], "_noglobe")


# ───────────── 6 — MỘT CON VẬT TRONG TUYẾT ─────────────
def f6(dev):
    W, H = SIZE[dev]
    t = T(6)
    if dev == "ipad":
        body = (card(art("1840550001"), 1032, 1560, 1180, rot=-3, bg="#EAF3FB", z=40, tape="washi_red", tape_rot=-6, tape_w=380, pad=34)
                + F("wreath", 220, 1160, 260, rot=-12, z=44) + F("bells", 1900, 1180, 230, rot=12, z=44) + F("bauble_c", 1880, 2240, 200, rot=-8, z=44) + F("bauble_a", 190, 2260, 190, rot=8, z=44))
    else:
        body = (card(art("1840550001"), 645, 1560, 860, rot=-3, bg="#EAF3FB", z=40, tape="washi_red", tape_rot=-6, tape_w=300, pad=26)
                + F("wreath", 140, 1120, 190, rot=-12, z=44) + F("bells", 1170, 1140, 170, rot=12, z=44) + F("bauble_c", 1160, 2120, 150, rot=-8, z=44) + F("bauble_a", 130, 2140, 140, rot=8, z=44))
    page3("6_closer", dev, body, t["title"], t["sub"], "_clean6" if dev == "iphone" else "_clean")


FRAMES = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}


def main():
    args = sys.argv[1:]
    devs = ["ipad", "iphone"]
    if "--dev" in args:
        i = args.index("--dev")
        devs = [args[i + 1]]
        args = args[:i] + args[i + 2:]
    for n in [int(a) for a in args] or sorted(FRAMES):
        for d in devs:
            FRAMES[n](d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
