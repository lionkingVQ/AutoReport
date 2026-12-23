"""Khung 2–6 của bộ Giáng sinh (khung 1 nằm ở xmas_build.py)."""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_lib import X, C, card, snowfall, flakes, sparkles, pill_label, stroke_path, page, kit  # noqa: E402

DECK = json.load(open(HERE / "copy_deck_xmas.json", encoding="utf-8"))
SIZE = {"ipad": (2064, 2752), "iphone": (1290, 2796)}
PAL = json.load(open(HERE / "palettes.json", encoding="utf-8"))
PAL.update(json.load(open(HERE / "palettes_xmas.json", encoding="utf-8")))


def txt(n):
    return next(s for s in DECK["slots"] if s["n"] == n)


def art(code, line=False):
    return f"art_s/{code}{'_line' if line else ''}.png"


def palette_card(cx, cy, w, name, rot, z=40, tag_bg="#3E3B47"):
    """Thẻ bảng màu thật của app: 10 chấm (2 hàng × 5) + thẻ tên #<tên bảng màu>."""
    cols = PAL[name]
    d = w * .135
    gap = (w - 2 * w * .08 - 5 * d) / 4
    dots = ""
    for i, c in enumerate(cols):
        r, k = divmod(i, 5)
        dots += (f'<div style="position:absolute;left:{w * .08 + k * (d + gap):.1f}px;top:{w * .09 + r * (d + gap * 1.05):.1f}px;width:{d:.1f}px;height:{d:.1f}px;'
                 f'border-radius:50%;background:{c};box-shadow:0 6px 12px rgba(30,5,70,.28),inset 0 -4px 8px rgba(0,0,0,.12)"></div>')
    h = w * .50
    tag = (f'<div style="position:absolute;left:{w * .08:.0f}px;top:{h - w * .045:.0f}px;transform:rotate(-3deg);background:{tag_bg};color:#fff;font:800 {w * .066:.0f}px Manrope;'
           f'padding:{w * .02:.0f}px {w * .05:.0f}px;border-radius:{w * .02:.0f}px;box-shadow:0 10px 20px rgba(30,5,70,.35);white-space:nowrap">#{name}</div>')
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:rotate({rot}deg);z-index:{z};background:#fff;'
            f'border-radius:{w * .07:.0f}px;box-shadow:0 50px 80px -20px rgba(30,5,70,.5),0 12px 28px rgba(30,5,70,.28)">{dots}{tag}</div>')


def toggle(cx, cy, w, z=50):
    f = w * .045
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - f * 1.6:.0f}px;width:{w:.0f}px;height:{f * 3.2:.0f}px;z-index:{z};background:rgba(255,255,255,.88);'
            f'border-radius:99px;box-shadow:0 18px 40px rgba(30,6,70,.4);display:flex;align-items:center;padding:{f * .35:.0f}px;font:700 {f:.0f}px Manrope;color:#3E3B47">'
            f'<div style="flex:1;text-align:center;background:#fff;border-radius:99px;padding:{f * .55:.0f}px 0;box-shadow:0 4px 10px rgba(30,6,70,.2)">Default palette</div>'
            f'<div style="flex:1;text-align:center">Custom palette</div></div>')


# ───────────── khung 2 — PALETTE (P2) ─────────────
def f2(dev):
    W, H = SIZE[dev]
    t = txt(2)
    rows = [("1840200001__pal_PhoenixDawn", "Phoenix Dawn", "#B41332", "washi_red"),
            ("1840200001__pal_ForestBloom", "Forest Bloom", "#476322", "washi_green"),
            ("1840200001__pal_Moonlit", "Moonlit", "#4047B2", "washi_red")]
    bgs = ["#FFF2E6", "#F0E6FF", "#E8F0FF"]
    if dev == "ipad":
        aw, pw, ys = 560, 760, [1060, 1620, 2180]
        xs = [(560, 1390), (1440, 600), (560, 1390)]
        tog = (W / 2, 2640, 1000)
    else:
        aw, pw, ys = 440, 590, [1010, 1560, 2110]
        xs = [(360, 900), (930, 380), (360, 900)]
        tog = (W / 2, 2610, 780)
    body = ""
    for i, (code, name, tagc, tape) in enumerate(rows):
        ax, px = xs[i]
        body += card(art(code), ax, ys[i], aw, rot=[-4, 4, -3][i], bg=bgs[i], tape=tape, tape_rot=[-8, 6, -5][i], z=30 + i)
        body += palette_card(px, ys[i] + (30 if i != 1 else -10), pw, name, [3, -3, 3][i], z=34 + i, tag_bg=tagc)
    body += toggle(*tog)
    if dev == "ipad":
        body += (X("bauble_red", 1860, 830, 250, rot=10, z=45) + X("candy_cane", 120, 780, 300, rot=-25, z=45) + X("holly", 1900, 1640, 240, rot=15, z=44)
                 + X("star_gold", 150, 1640, 190, rot=-10, z=44) + X("bauble_green", 180, 2520, 230, rot=-12, z=44) + X("gift_pink", 1830, 2480, 330, rot=8, z=44)
                 + X("pine_branch", 2020, 2150, 400, rot=105, z=20) + X("bauble_pink", 1500, 780, 170, rot=-6, z=44)
                 + flakes([("snowflake6", 1700, 1170, 240, 8, .3), ("snowflake8", 420, 1380, 200, -12, .28), ("snowflake6", 1560, 2650, 200, 20, .3)])
                 + snowfall(W, H, seed=21, y0=720, n=70))
    else:
        body += (X("bauble_red", 1190, 790, 190, rot=10, z=45) + X("candy_cane", 90, 800, 230, rot=-25, z=45) + X("holly", 1200, 1560, 190, rot=15, z=44)
                 + X("star_gold", 90, 1560, 140, rot=-10, z=44) + X("gift_pink", 1160, 2420, 250, rot=8, z=44) + X("bauble_green", 110, 2440, 170, rot=-12, z=44)
                 + flakes([("snowflake6", 1100, 1130, 190, 8, .3), ("snowflake8", 250, 1300, 160, -12, .28)])
                 + snowfall(W, H, seed=21, y0=660, n=52))
    glows = kit.glow(300, 1100, 1300, 1300, "rgba(255,150,190,.35)", .9)
    return page("2_palette", dev, "indigo", glows, body, t["title"], t["sub"])


def dotted(d, W, H):
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:44" viewBox="0 0 {W} {H}">'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-dasharray="1 30" stroke-linejoin="round" opacity=".95" '
            f'style="filter:drop-shadow(0 6px 8px rgba(30,6,70,.4))"/></svg>')


# ───────────── khung 3 — COLOR PEEK (P3) ─────────────
def f3(dev):
    W, H = SIZE[dev]
    t = txt(3)
    RED, GREEN, GOLD = "#C8102E", "#2E7D5B", "#F2B84B"
    if dev == "ipad":
        dv = kit.device("ipad", "ui/brush_V.png", 700, 1010, 1330, rot=3, art=("art/1830080001_line.png", "art/1830080001.png"), reveal=False, z=20)
        cw, cx, cy = 780, 560, 1230
        trail = [(560, 1650), (720, 1860), (1000, 2080), (1330, 2260), (1560, 2400)]
        dots = [(640, 1710, RED, 62), (900, 2020, GREEN, 56), (1280, 2230, GOLD, 52)]
        body = (dv
                + card(art("1830080001"), cx, cy, cw, rot=-6, bg="#FFF2E6", z=40, tape="washi_red", tape_rot=-10, pad=26)
                + pill_label("Color Peek", cx - 150, cy - cw / 2 - 30, rot=-6, size=58, z=48, bg="#fff")
                + X("candy_cane", 200, 2330, 300, rot=-20, z=45) + X("bauble_red", 1980, 1050, 210, rot=12, z=45) + X("star_gold", 1830, 790, 160, rot=10, z=45)
                + X("holly", 190, 920, 230, rot=-14, z=45) + X("gift_green", 130, 2640, 280, rot=-8, z=21)
                + X("bauble_gold", 120, 1500, 170, rot=-10, z=44)
                + flakes([("snowflake6", 1550, 930, 220, 10, .3), ("snowflake8", 260, 1830, 190, -8, .28)])
                + snowfall(W, H, seed=31, y0=720, n=64, zone=(380, 820, 1000, 1650)))
    else:
        dv = kit.device("iphone", "ui/m_color_default.png", 330, 1000, 920, rot=3, art=("art/1830080001_line.png", "art/1830080001.png"), reveal=False, z=20)
        cw, cx, cy = 600, 380, 1230
        trail = [(400, 1560), (470, 1830), (560, 2100), (680, 2340), (760, 2540)]
        dots = [(425, 1640, RED, 50), (500, 1930, GREEN, 46), (610, 2200, GOLD, 44)]
        body = (dv
                + card(art("1830080001"), cx, cy, cw, rot=-6, bg="#FFF2E6", z=40, tape="washi_red", tape_rot=-10, pad=20)
                + pill_label("Color Peek", cx - 110, cy - cw / 2 - 26, rot=-6, size=46, z=48, bg="#fff")
                + X("candy_cane", 90, 2300, 220, rot=-20, z=45) + X("bauble_red", 1190, 930, 170, rot=12, z=45) + X("star_gold", 1090, 760, 120, rot=10, z=45)
                + X("holly", 120, 800, 190, rot=-14, z=45) + X("bauble_gold", 90, 1620, 130, rot=-10, z=44)
                + flakes([("snowflake6", 1140, 1450, 190, 10, .3)])
                + snowfall(W, H, seed=31, y0=640, n=50, zone=(230, 800, 700, 1560)))
    d = "M" + " L".join(f"{x},{y}" for x, y in trail)
    body += dotted(d, W, H)
    for x, y, c, r in dots:
        body += (f'<div style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{c};border:{r * .22:.0f}px solid #fff;'
                 f'box-shadow:0 12px 24px rgba(30,6,70,.4);z-index:46"></div>')
    glows = kit.glow(700, 1300, 1200, 1200, "rgba(255,150,190,.4)", .9)
    return page("3_color-peek", dev, "berry", glows, body, t["title"], t["sub"])


# ───────────── khung 4 — CỌ (P4) ─────────────
def bristle_svg(rows, W, H, z=10):
    """Nét cọ bản rộng CÓ LÔNG CỌ (bgart.bristle) — rows: [(x0,y0,x1,y1,bend,width,color,seed)]"""
    import random
    import bgart
    body = ""
    for x0, y0, x1, y1, bend, w, col, seed in rows:
        rnd = random.Random(seed)
        body += bgart.bristle(rnd, x0, y0, x1, y1, bend, w, col, 26, 1.6 * w / 120, body=.97)
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:{z};filter:drop-shadow(0 14px 18px rgba(30,6,70,.3))" viewBox="0 0 {W} {H}">{body}</svg>')


def f4(dev):
    W, H = SIZE[dev]
    t = txt(4)
    RED, GREEN, GOLD, PINK = "#D8434F", "#3F9A62", "#F2B84B", "#F084A4"
    if dev == "ipad":
        ys = [1130, 1560, 1990, 2420]
        rows = [(250, ys[0] + 20, 1230, ys[0] - 30, 70, 170, RED, 3), (230, ys[1] - 10, 1180, ys[1] + 30, -60, 160, GOLD, 5),
                (260, ys[2] + 10, 1210, ys[2] - 20, 60, 170, GREEN, 7), (240, ys[3] - 10, 1150, ys[3] + 20, -50, 150, PINK, 9)]
        tools = [("brush_soft", 1640, ys[0] - 30, 190, -80, (115, 1.7)), ("grain", 1600, ys[1] + 30, 150, -80, (170, 1.4)),
                 ("brush", 1620, ys[2] - 20, 128, -80, (-130, 1.5)), ("brush_soft", 1590, ys[3] + 20, 190, -80, (-12, 1.0))]
        extra = (C("bucket", 1800, 2590, 300, rot=8, z=32, hue=(95, 1.5)) + X("candy_cane", 1930, 1330, 300, rot=25, z=40)
                 + X("holly", 150, 840, 240, rot=-14, z=40) + X("bauble_red", 1880, 800, 220, rot=10, z=40)
                 + X("star_gold", 1180, 800, 160, rot=8, z=40) + X("bauble_green", 130, 2650, 200, rot=-8, z=40) + X("gift_red", 760, 2670, 230, rot=-6, z=34)
                 + X("pine_branch", 40, 1500, 420, rot=-75, z=15) + X("santa_hat", 130, 1330, 240, rot=-20, z=41)
                 + flakes([("snowflake6", 1850, 1700, 230, 12, .32), ("snowflake8", 520, 2020, 200, -10, .26)])
                 + snowfall(W, H, seed=41, y0=720, n=70))
    else:
        ys = [1090, 1500, 1910, 2320]
        rows = [(150, ys[0] + 15, 760, ys[0] - 20, 50, 120, RED, 3), (140, ys[1] - 10, 720, ys[1] + 20, -40, 115, GOLD, 5),
                (150, ys[2] + 10, 740, ys[2] - 15, 45, 120, GREEN, 7), (140, ys[3] - 10, 700, ys[3] + 15, -35, 105, PINK, 9)]
        tools = [("brush_soft", 1010, ys[0] - 20, 128, -80, (115, 1.7)), ("grain", 980, ys[1] + 20, 104, -80, (170, 1.4)),
                 ("brush", 995, ys[2] - 15, 90, -80, (-130, 1.5)), ("brush_soft", 975, ys[3] + 15, 128, -80, (-12, 1.0))]
        extra = (C("bucket", 1100, 2620, 220, rot=8, z=32, hue=(95, 1.5)) + X("candy_cane", 1200, 1300, 220, rot=25, z=40)
                 + X("holly", 110, 800, 190, rot=-14, z=40) + X("bauble_red", 1160, 790, 170, rot=10, z=40)
                 + X("star_gold", 820, 760, 120, rot=8, z=40) + X("bauble_green", 100, 2640, 150, rot=-8, z=40) + X("gift_red", 560, 2660, 190, rot=-6, z=34)
                 + X("santa_hat", 110, 1300, 190, rot=-20, z=41)
                 + flakes([("snowflake6", 1150, 1700, 170, 12, .32)])
                 + snowfall(W, H, seed=41, y0=640, n=52))
    body = bristle_svg(rows, W, H)
    for n, x, y, w, rot, hue in tools:
        body += C(n, x, y, w, rot=rot, z=30, hue=hue)
    body += extra
    glows = kit.glow(200, 1000, 1400, 1500, "rgba(255,170,150,.28)", .9)
    return page("4_brushes", dev, "orchid", glows, body, t["title"], t["sub"])


# ───────────── khung 5 — TRANG ẤM ÁP (P6) ─────────────
def panel(cx, cy, w, arts, z=30):
    """Thẻ-mục kiểu app: chip 'Cozy Christmas' + 'See All' + 3 trang nét (bản nét thật của tranh)."""
    pad = w * .035
    tw = (w - 2 * pad - 2 * w * .025) / 3
    th = ""
    for i, a in enumerate(arts):
        lx = pad + i * (tw + w * .025)
        th += (f'<div style="position:absolute;left:{lx:.0f}px;top:{w * .15:.0f}px;width:{tw:.0f}px;height:{tw:.0f}px;border-radius:{w * .03:.0f}px;background:#fff;'
               f'box-shadow:0 6px 18px rgba(30,6,70,.22);border:2px solid #EFE8F7;overflow:hidden"><img src="{art(a, True)}" style="width:100%;height:100%;object-fit:cover"></div>'
               f'<div style="position:absolute;left:{lx + tw * .06:.0f}px;top:{w * .15 + tw * .84:.0f}px;width:{tw * .11:.0f}px;height:{tw * .11:.0f}px;border-radius:50%;background:#F084A4;opacity:.9"></div>')
    h = w * .15 + tw + pad * 1.6
    html = (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w:.0f}px;height:{h:.0f}px;z-index:{z};background:#fff;border-radius:{w * .045:.0f}px;'
            f'box-shadow:0 60px 100px -24px rgba(30,5,70,.55),0 14px 34px rgba(30,5,70,.28)">'
            f'<div style="position:absolute;left:{pad:.0f}px;top:{w * .03:.0f}px;font:600 {w * .043:.0f}px Petrona;color:#AE61E5;border:3px solid #F084A4;border-radius:99px;padding:{w * .006:.0f}px {w * .025:.0f}px">Cozy Christmas</div>'
            f'<div style="position:absolute;right:{pad:.0f}px;top:{w * .042:.0f}px;font:600 {w * .028:.0f}px Manrope;color:#8E8C99">See All</div>{th}</div>')
    return html, h


def f5(dev):
    W, H = SIZE[dev]
    t = txt(5)
    A = ["1810070001", "1810090001", "1830030001"]
    if dev == "ipad":
        pn, ph = panel(W / 2, 1270, 1760, A)
        body = (pn
                + card(art(A[0]), 560, 2060, 640, rot=-5, bg="#FFF2E6", tape="washi_red", tape_rot=-8, z=34)
                + card(art(A[2]), 1560, 2030, 620, rot=6, bg="#E6F2FF", tape="washi_green", tape_rot=6, z=35)
                + card(art(A[1]), 1050, 2340, 780, rot=1.5, bg="#FFE9EE", tape="washi_red", tape_rot=-4, z=38, tape_w=330)
                + X("bauble_red", 120, 780, 220, rot=-10, z=45) + X("candy_cane", 1960, 780, 300, rot=22, z=45) + X("star_gold", 1700, 790, 140, rot=12, z=45)
                + X("holly", 1980, 1760, 220, rot=-12, z=45) + X("gift_green", 130, 1730, 280, rot=-10, z=44) + X("santa_hat", 330, 1760, 240, rot=-18, z=46)
                + X("bauble_gold", 1960, 2600, 220, rot=10, z=45) + X("gift_red", 130, 2600, 290, rot=-6, z=44) + X("pine_branch", 40, 2150, 380, rot=-60, z=20)
                + flakes([("snowflake6", 1800, 1730, 230, 12, .32), ("snowflake8", 80, 2050, 190, -8, .28)])
                + snowfall(W, H, seed=51, y0=720, n=70))
    else:
        pn, ph = panel(W / 2, 1090, 1130, A)
        body = (pn
                + card(art(A[0]), 380, 1860, 470, rot=-5, bg="#FFF2E6", tape="washi_red", tape_rot=-8, z=34)
                + card(art(A[2]), 920, 1820, 450, rot=6, bg="#E6F2FF", tape="washi_green", tape_rot=6, z=35)
                + card(art(A[1]), 650, 2280, 630, rot=1.5, bg="#FFE9EE", tape="washi_red", tape_rot=-4, z=38, tape_w=260)
                + X("bauble_red", 90, 740, 170, rot=-10, z=45) + X("candy_cane", 1210, 730, 230, rot=22, z=45) + X("star_gold", 1080, 760, 110, rot=12, z=45)
                + X("holly", 1210, 1580, 180, rot=-12, z=45) + X("gift_green", 100, 1600, 220, rot=-10, z=44) + X("santa_hat", 110, 2010, 200, rot=-18, z=46)
                + X("bauble_gold", 1190, 2600, 170, rot=10, z=45) + X("gift_red", 110, 2640, 220, rot=-6, z=44)
                + flakes([("snowflake6", 1150, 1960, 180, 12, .32)])
                + snowfall(W, H, seed=51, y0=640, n=52))
    glows = kit.glow(300, 1200, 1400, 1300, "rgba(255,150,190,.3)", .9)
    return page("5_cozy-pages", dev, "violet", glows, body, t["title"], t["sub"])


# ───────────── khung 6 — CLOSER (P8) ─────────────
def xmas_fan(cx, cy, r, W, H, z=8):
    """Quạt màu Noel toả từ đáy khung (cả hình quạt, không lòng rỗng)."""
    cols = ["#7D2236", "#C8102E", "#F084A4", "#FFE5E4", "#9EC582", "#3F7A4F", "#244B36"]
    n = len(cols)
    a0, a1 = math.radians(200), math.radians(340)
    segs = ""
    for i, c in enumerate(cols):
        s = a0 + (a1 - a0) * i / n
        e = a0 + (a1 - a0) * (i + 1) / n
        x0, y0, x1, y1 = cx + r * math.cos(s), cy + r * math.sin(s), cx + r * math.cos(e), cy + r * math.sin(e)
        segs += f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 0 1 {x1:.0f},{y1:.0f} Z" fill="{c}"/>'
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:{z};filter:drop-shadow(0 -10px 30px rgba(30,6,70,.35))" viewBox="0 0 {W} {H}">{segs}</svg>')


def f6(dev):
    W, H = SIZE[dev]
    t = txt(6)
    if dev == "ipad":
        body = (xmas_fan(W / 2, H + 120, 1250, W, H)
                + card(art("1840270001"), 1030, 1480, 820, rot=-1.5, bg="#FFF2E6", tape="washi_red", z=40, tape_w=300)
                + card(art("1830040001"), 520, 1780, 560, rot=-9, bg="#E6F2FF", tape="washi_green", tape_rot=-12, z=36)
                + card(art("1830010001"), 1580, 1760, 560, rot=8, bg="#FFE9EE", tape="washi_green", tape_rot=8, z=37)
                + card(art("1840230001"), 560, 2290, 470, rot=7, bg="#E8F6FF", tape="washi_red", z=38, tape_w=200)
                + card(art("1820040001"), 1500, 2290, 470, rot=-7, bg="#E6F2FF", tape="washi_red", tape_rot=8, z=39, tape_w=200)
                + X("candy_cane", 110, 2430, 380, rot=-24, z=50) + X("candy_cane", 1960, 2430, 380, rot=24, z=50, flip=True)
                + X("bauble_red", 1880, 800, 230, rot=10, z=45) + X("star_gold", 1750, 1050, 170, rot=14, z=46) + X("holly", 120, 820, 230, rot=-14, z=45)
                + X("santa_hat", 1380, 1130, 250, rot=22, z=48) + X("bauble_gold", 170, 1130, 170, rot=-8, z=45) + X("gift_red", 1030, 2680, 280, rot=4, z=46)
                + flakes([("snowflake6", 1850, 1380, 230, 12, .32), ("snowflake8", 150, 1650, 200, -8, .28)])
                + snowfall(W, H, seed=61, y0=720, n=70, zone=(100, 1050, 1960, 2560)))
    else:
        body = (xmas_fan(W / 2, H + 100, 1000, W, H)
                + card(art("1840270001"), 660, 1380, 640, rot=-1.5, bg="#FFF2E6", tape="washi_red", z=40, tape_w=250)
                + card(art("1830040001"), 330, 1700, 420, rot=-9, bg="#E6F2FF", tape="washi_green", tape_rot=-12, z=36)
                + card(art("1830010001"), 980, 1680, 420, rot=8, bg="#FFE9EE", tape="washi_green", tape_rot=8, z=37)
                + card(art("1840230001"), 380, 2160, 380, rot=7, bg="#E8F6FF", tape="washi_red", z=38, tape_w=170)
                + card(art("1820040001"), 920, 2160, 380, rot=-7, bg="#E6F2FF", tape="washi_red", tape_rot=8, z=39, tape_w=170)
                + X("candy_cane", 90, 2500, 300, rot=-24, z=50) + X("candy_cane", 1200, 2500, 300, rot=24, z=50, flip=True)
                + X("bauble_red", 1180, 790, 180, rot=10, z=45) + X("star_gold", 1120, 1060, 130, rot=14, z=46) + X("holly", 100, 800, 190, rot=-14, z=45)
                + X("santa_hat", 1000, 1110, 210, rot=22, z=48) + X("bauble_gold", 130, 1180, 140, rot=-8, z=45) + X("gift_red", 650, 2640, 230, rot=4, z=46)
                + flakes([("snowflake6", 1150, 1200, 180, 12, .32)])
                + snowfall(W, H, seed=61, y0=640, n=52, zone=(60, 1000, 1230, 2400)))
    glows = kit.glow(300, 1000, 1500, 1400, "rgba(255,170,160,.3)", .9)
    return page("6_closer", dev, "violet", glows, body, t["title"], t["sub"])
