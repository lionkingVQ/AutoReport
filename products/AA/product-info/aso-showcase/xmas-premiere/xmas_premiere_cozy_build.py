#!/usr/bin/env python3
"""PREMIERE Giáng sinh AA v7 — nền kiểu paywall Artasy (phẳng ấm, tường xanh thông, lò sưởi, cây thông, thảm Fair Isle)
+ tranh thú cưng đã tô + bánh xe màu Noel + cọ + bóng xe trượt tuyết (vàng).
Ra: out_premiere/premiere_v7_cozy_<card_1920x1080|details_1080x1920>.png.  Chạy: PYTHONIOENCODING=utf-8 python premiere_cozy_build.py"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
from PIL import Image  # noqa: E402

OUT = HERE / "out_premiere"
OUT.mkdir(exist_ok=True)
TMP = HERE / "cozy_tmp"
TMP.mkdir(exist_ok=True)

# ---------- màu ----------
WALL1, WALL2 = "#1e5a44", "#123a2b"
RED, RED_D = "#d2363c", "#a52229"
GOLD, GOLD_L = "#f1b72f", "#ffd96a"
CREAM = "#fbf1df"
GRN, GRN_D, GRN_L = "#2f8f55", "#1f6a3f", "#47b072"
WOOD, WOOD_L, WOOD_D = "#6e3d24", "#8d5434", "#4a2515"


def sz(p):
    return Image.open(HERE / p).size


# ---------- tiện ích SVG ----------
def bough(x0, y0, ang, length, seed, scale=1.0):
    """Cành thông: thân + hai hàng lá kim."""
    rnd = random.Random(seed)
    a = math.radians(ang)
    out = []
    n = int(length / 7)
    cols = ["#1f6b3d", "#2a7f49", "#174f2d", "#35935a"]
    # thân
    x1, y1 = x0 + math.cos(a) * length, y0 + math.sin(a) * length
    out.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#4b2f1c" stroke-width="{7 * scale:.0f}" stroke-linecap="round"/>')
    for i in range(n):
        t = i / n
        px, py = x0 + math.cos(a) * length * t, y0 + math.sin(a) * length * t
        ln = (95 - 55 * t) * scale * (0.8 + rnd.random() * 0.4)
        for side in (-1, 1):
            for k in range(2):
                na = a + side * math.radians(48 + rnd.random() * 22 - k * 10)
                ex, ey = px + math.cos(na) * ln, py + math.sin(na) * ln
                c = rnd.choice(cols)
                out.append(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{c}" stroke-width="{6.5 * scale:.1f}" stroke-linecap="round"/>')
    # quả đỏ
    for _ in range(3):
        t = 0.25 + rnd.random() * 0.6
        px, py = x0 + math.cos(a) * length * t, y0 + math.sin(a) * length * t
        off = (rnd.random() - .5) * 60
        px += -math.sin(a) * off
        py += math.cos(a) * off
        out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{9 * scale:.0f}" fill="{RED}"/><circle cx="{px - 3 * scale:.0f}" cy="{py - 3 * scale:.0f}" r="{2.6 * scale:.1f}" fill="#fff" opacity=".7"/>')
    return "".join(out)


def star(cx, cy, r, fill=GOLD_L):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * .3
        ang = math.radians(-90 + i * 45)
        pts.append(f"{cx + math.cos(ang) * rr:.1f},{cy + math.sin(ang) * rr:.1f}")
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 1.8:.0f}" fill="url(#starglow)"/>'
            f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#e39a1c" stroke-width="2" stroke-linejoin="round"/>')


def gift(x, y, w, h, color, rib=GOLD, bow=True):
    """Hộp quà, (x,y) = góc trái dưới."""
    top = y - h
    s = (f'<rect x="{x}" y="{top}" width="{w}" height="{h}" rx="5" fill="{color}"/>'
         f'<rect x="{x}" y="{top}" width="{w}" height="{h * .16:.0f}" rx="5" fill="#fff" opacity=".18"/>'
         f'<rect x="{x + w / 2 - w * .08:.0f}" y="{top}" width="{w * .16:.0f}" height="{h}" fill="{rib}"/>'
         f'<rect x="{x}" y="{top + h * .38:.0f}" width="{w}" height="{h * .14:.0f}" fill="{rib}"/>')
    if bow:
        bx, by_ = x + w / 2, top
        s += (f'<ellipse cx="{bx - w * .14:.0f}" cy="{by_ - h * .06:.0f}" rx="{w * .15:.0f}" ry="{h * .1:.0f}" fill="{rib}" transform="rotate(-24 {bx - w * .14:.0f} {by_ - h * .06:.0f})"/>'
              f'<ellipse cx="{bx + w * .14:.0f}" cy="{by_ - h * .06:.0f}" rx="{w * .15:.0f}" ry="{h * .1:.0f}" fill="{rib}" transform="rotate(24 {bx + w * .14:.0f} {by_ - h * .06:.0f})"/>'
              f'<circle cx="{bx:.0f}" cy="{by_:.0f}" r="{w * .06:.0f}" fill="{rib}"/>')
    return s


def tree(cx, by, h, seed=3):
    rnd = random.Random(seed)
    W = h * .70
    tiers = [(0.0, .36, .50), (.2, .58, .74), (.42, .80, .92), (.64, 1.0, 1.0)]
    out = [f'<defs><linearGradient id="trg{seed}" x1="0" x2="1"><stop offset="0" stop-color="{GRN_L}"/><stop offset=".5" stop-color="{GRN}"/><stop offset="1" stop-color="{GRN_D}"/></linearGradient></defs>']
    out.append(f'<ellipse cx="{cx}" cy="{by + 8}" rx="{W * .55:.0f}" ry="{h * .04:.0f}" fill="#06201a" opacity=".45" filter="url(#blur14)"/>')
    out.append(f'<rect x="{cx - h * .03:.0f}" y="{by - h * .06:.0f}" width="{h * .06:.0f}" height="{h * .07:.0f}" fill="{WOOD_D}"/>')
    for (ft, fb, fw) in tiers:
        top, bot, w = by - h + h * ft, by - h + h * fb, W * fw
        d = (f"M{cx},{top:.0f} C{cx - w * .12:.0f},{top + (bot - top) * .25:.0f} {cx - w * .42:.0f},{bot - (bot - top) * .2:.0f} {cx - w / 2:.0f},{bot:.0f} "
             f"Q{cx - w * .25:.0f},{bot + h * .055:.0f} {cx:.0f},{bot:.0f} Q{cx + w * .25:.0f},{bot + h * .055:.0f} {cx + w / 2:.0f},{bot:.0f} "
             f"C{cx + w * .42:.0f},{bot - (bot - top) * .2:.0f} {cx + w * .12:.0f},{top + (bot - top) * .25:.0f} {cx},{top:.0f} Z")
        out.append(f'<path d="{d}" fill="url(#trg{seed})" stroke="#164d30" stroke-width="3" stroke-opacity=".6"/>')
        # dây hạt vàng
        gy = top + (bot - top) * .55
        out.append(f'<path d="M{cx - w * .36:.0f},{gy:.0f} Q{cx:.0f},{gy + (bot - top) * .32:.0f} {cx + w * .36:.0f},{gy:.0f}" fill="none" stroke="{GOLD}" stroke-width="{h * .011:.1f}" stroke-linecap="round" stroke-dasharray="0.1 {h * .028:.0f}"/>')
        # bóng
        for _ in range(3):
            t = .35 + rnd.random() * .55
            yy = top + (bot - top) * t
            half = w / 2 * (.25 + .6 * t)
            xx = cx + (rnd.random() * 2 - 1) * half * .85
            r = h * (.016 + rnd.random() * .008)
            col = rnd.choice([RED, GOLD, RED, CREAM])
            out.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{r:.0f}" fill="{col}"/><circle cx="{xx - r * .3:.0f}" cy="{yy - r * .3:.0f}" r="{r * .3:.0f}" fill="#fff" opacity=".65"/>')
    out.append(star(cx, round(by - h - h * .02), h * .055))
    return "".join(out)


def stocking(x, y, s, color, stripe=CREAM, cuff=CREAM):
    body = "M0,0 H52 V80 C52,100 70,110 90,110 C108,110 108,134 86,136 H34 C10,136 0,116 0,94 Z"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="26" cy="-10" r="7" fill="none" stroke="{GOLD}" stroke-width="3"/>'
            f'<path d="{body}" fill="{color}"/>'
            f'<path d="{body}" fill="url(#shadeR)"/>'
            f'<rect x="0" y="40" width="52" height="7" fill="{stripe}"/><rect x="0" y="56" width="52" height="7" fill="{stripe}"/>'
            f'<rect x="-6" y="-4" width="64" height="28" rx="12" fill="{cuff}"/>'
            f'<path d="M-6,20 q8,10 16,0 q8,10 16,0 q8,10 16,0 q8,10 16,0" fill="none" stroke="#e6d6bd" stroke-width="3" opacity=".7"/>'
            f'<ellipse cx="86" cy="124" rx="16" ry="9" fill="#fff" opacity=".18"/></g>')


def candle(x, by, h=64):
    return (f'<circle cx="{x}" cy="{by - h - 18}" r="40" fill="url(#flameglow)"/>'
            f'<rect x="{x - 9}" y="{by - h}" width="18" height="{h}" rx="3" fill="{CREAM}"/><rect x="{x + 3}" y="{by - h}" width="6" height="{h}" fill="#e6d6bd" opacity=".7"/>'
            f'<path d="M{x},{by - h - 26} C{x + 9},{by - h - 12} {x + 7},{by - h - 3} {x},{by - h - 2} C{x - 7},{by - h - 3} {x - 9},{by - h - 12} {x},{by - h - 26}Z" fill="{GOLD_L}"/>')


def fireplace(cx, fy, W, my):
    x0, x1 = cx - W / 2, cx + W / 2
    top = my + 40
    out = [f'<defs><clipPath id="brickclip"><rect x="{x0 + 14}" y="{top}" width="{W - 28}" height="{fy - top}"/></clipPath></defs>']
    # bóng đổ xuống thảm
    out.append(f'<ellipse cx="{cx}" cy="{fy + 18}" rx="{W * .62:.0f}" ry="30" fill="#041a12" opacity=".5" filter="url(#blur14)"/>')
    # thân gạch
    out.append(f'<rect x="{x0 + 14}" y="{top}" width="{W - 28}" height="{fy - top}" fill="#7d3326"/>')
    rnd = random.Random(7)
    g = ['<g clip-path="url(#brickclip)">']
    bh, bw = 30, 70
    r = 0
    y = top
    while y < fy:
        off = -bw / 2 if r % 2 else 0
        xx = x0 + 14 + off
        while xx < x1:
            c = rnd.choice(["#93402f", "#8a3a2b", "#9a4634", "#86372a"])
            g.append(f'<rect x="{xx + 2:.0f}" y="{y + 2:.0f}" width="{bw - 4}" height="{bh - 4}" rx="3" fill="{c}"/>')
            xx += bw
        y += bh
        r += 1
    g.append('</g>')
    out.append("".join(g))
    # miệng lò
    ox0, ox1 = cx - W * .30, cx + W * .30
    ot = top + 64
    rr = 70
    d = f"M{ox0:.0f},{fy} V{ot + rr:.0f} A{rr},{rr} 0 0 1 {ox0 + rr:.0f},{ot:.0f} H{ox1 - rr:.0f} A{rr},{rr} 0 0 1 {ox1:.0f},{ot + rr:.0f} V{fy} Z"
    out.append(f'<path d="{d}" fill="#3a1812" stroke="{WOOD_D}" stroke-width="10"/>')
    out.append(f'<path d="{d}" fill="url(#fireglow)"/>')
    # củi + lửa
    out.append(f'<rect x="{cx - 120:.0f}" y="{fy - 28}" width="240" height="22" rx="11" fill="{WOOD_D}"/>'
               f'<rect x="{cx - 100:.0f}" y="{fy - 44}" width="200" height="20" rx="10" fill="{WOOD}" transform="rotate(-4 {cx} {fy - 34})"/>')
    fh = fy - ot - 90
    out.append(f'<path d="M{cx - 90},{fy - 40} C{cx - 120},{fy - 40 - fh * .45:.0f} {cx - 40},{fy - 40 - fh * .55:.0f} {cx - 52},{fy - 40 - fh * .95:.0f} C{cx - 10},{fy - 40 - fh * .6:.0f} {cx + 20},{fy - 40 - fh * .55:.0f} {cx + 10},{fy - 40 - fh * .35:.0f} C{cx + 60},{fy - 40 - fh * .6:.0f} {cx + 70},{fy - 40 - fh * .8:.0f} {cx + 64},{fy - 40 - fh * .9:.0f} C{cx + 130},{fy - 40 - fh * .5:.0f} {cx + 120},{fy - 40 - fh * .2:.0f} {cx + 90},{fy - 40} Z" fill="#f08a24"/>')
    out.append(f'<path d="M{cx - 58},{fy - 40} C{cx - 78},{fy - 40 - fh * .35:.0f} {cx - 20},{fy - 40 - fh * .45:.0f} {cx - 22},{fy - 40 - fh * .72:.0f} C{cx + 14},{fy - 40 - fh * .45:.0f} {cx + 36},{fy - 40 - fh * .4:.0f} {cx + 30},{fy - 40 - fh * .22:.0f} C{cx + 66},{fy - 40 - fh * .4:.0f} {cx + 72},{fy - 40 - fh * .15:.0f} {cx + 56},{fy - 40} Z" fill="#ffc83d"/>')
    out.append(f'<path d="M{cx - 26},{fy - 40} C{cx - 38},{fy - 40 - fh * .2:.0f} {cx - 6},{fy - 40 - fh * .3:.0f} {cx - 4},{fy - 40 - fh * .42:.0f} C{cx + 14},{fy - 40 - fh * .28:.0f} {cx + 28},{fy - 40 - fh * .2:.0f} {cx + 24},{fy - 40} Z" fill="#fff0b8"/>')
    # mantel
    out.append(f'<rect x="{x0 - 26:.0f}" y="{my}" width="{W + 52:.0f}" height="44" rx="8" fill="{WOOD}"/>'
               f'<rect x="{x0 - 26:.0f}" y="{my}" width="{W + 52:.0f}" height="12" rx="6" fill="{WOOD_L}"/>'
               f'<rect x="{x0 - 10:.0f}" y="{my + 44}" width="{W + 20:.0f}" height="10" fill="#000" opacity=".25"/>')
    # dây thông + quả trên mantel
    gar = []
    gr = random.Random(11)
    xx = x0 + 60
    while xx < x1 - 60:
        for k in range(2):
            gar.append(f'<line x1="{xx:.0f}" y1="{my - 2}" x2="{xx + gr.uniform(-26, 26):.0f}" y2="{my - 34 - gr.uniform(0, 14):.0f}" stroke="{GRN_D if k else GRN}" stroke-width="9" stroke-linecap="round"/>')
        xx += 14
    for _ in range(5):
        gar.append(f'<circle cx="{gr.uniform(x0 + 90, x1 - 90):.0f}" cy="{my - 18 - gr.uniform(0, 12):.0f}" r="8" fill="{RED}"/>')
    out.append("".join(gar))
    out.append(candle(round(x0 + 22), my + 4))
    out.append(candle(round(x1 - 22), my + 4))
    # tất treo
    sx = [cx - W * .20, cx, cx + W * .20]
    cols = [RED, GRN_D, CREAM]
    cuffs = [CREAM, CREAM, RED]
    stripes = [CREAM, CREAM, RED]
    for i, xx in enumerate(sx):
        out.append(stocking(round(xx - 30), my + 58, 1.05, cols[i], stripe=stripes[i], cuff=cuffs[i]))
    return "".join(out)


def mug(x, by, s=1.0):
    return (f'<g transform="translate({x},{by}) scale({s})">'
            f'<ellipse cx="0" cy="6" rx="86" ry="16" fill="#041a12" opacity=".4" filter="url(#blur6)"/>'
            f'<ellipse cx="0" cy="0" rx="78" ry="14" fill="#efe3cc"/>'
            f'<path d="M-52,-104 H52 V-30 C52,-8 36,-2 0,-2 C-36,-2 -52,-8 -52,-30 Z" fill="{CREAM}"/>'
            f'<rect x="-52" y="-70" width="104" height="14" fill="{RED}"/><rect x="-52" y="-50" width="104" height="6" fill="{RED}"/>'
            f'<path d="M52,-86 C92,-92 92,-40 50,-38" fill="none" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-104" rx="52" ry="12" fill="#5b2e1c"/><ellipse cx="0" cy="-104" rx="52" ry="12" fill="none" stroke="#e6d6bd" stroke-width="4"/>'
            f'<path d="M-14,-122 C-30,-146 0,-156 -12,-182 M16,-122 C0,-146 30,-158 18,-186" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".35"/></g>')


def rug(W, H, fy):
    return (f'<defs><pattern id="fair" width="96" height="96" patternUnits="userSpaceOnUse">'
            f'<rect width="96" height="96" fill="{CREAM}"/>'
            f'<polygon points="48,6 90,48 48,90 6,48" fill="{RED}"/><polygon points="48,24 72,48 48,72 24,48" fill="{CREAM}"/>'
            f'<polygon points="48,36 60,48 48,60 36,48" fill="{GRN_D}"/>'
            f'<polygon points="0,-8 8,0 0,8 -8,0" fill="{GRN_D}"/><polygon points="96,-8 104,0 96,8 88,0" fill="{GRN_D}"/>'
            f'<polygon points="0,88 8,96 0,104 -8,96" fill="{GRN_D}"/><polygon points="96,88 104,96 96,104 88,96" fill="{GRN_D}"/>'
            f'</pattern></defs>'
            f'<rect x="0" y="{fy}" width="{W}" height="{H - fy}" fill="url(#fair)"/>'
            f'<rect x="0" y="{fy}" width="{W}" height="{H - fy}" fill="url(#rugshade)"/>'
            f'<rect x="0" y="{fy - 4}" width="{W}" height="34" fill="{RED}"/>'
            f'<rect x="0" y="{fy + 8}" width="{W}" height="6" fill="{GOLD}" opacity=".85"/>'
            f'<rect x="0" y="{fy + 18}" width="{W}" height="5" fill="{CREAM}" opacity=".9"/>'
            f'<rect x="0" y="{fy - 4}" width="{W}" height="10" fill="#fff" opacity=".12"/>')


def scene(W, H, mode):
    fy = 860 if mode == "land" else 1590
    rnd = random.Random(21)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">']
    s.append(f'''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WALL1}"/><stop offset="1" stop-color="{WALL2}"/></linearGradient>
<pattern id="dmd" width="120" height="120" patternUnits="userSpaceOnUse"><polygon points="60,10 110,60 60,110 10,60" fill="none" stroke="#fff" stroke-width="2" opacity=".05"/><circle cx="60" cy="60" r="4" fill="#fff" opacity=".05"/></pattern>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".38"/><stop offset="1" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>
<radialGradient id="fireglow" cx=".5" cy=".85" r=".7"><stop offset="0" stop-color="#ff8a2a" stop-opacity=".75"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>
<radialGradient id="starglow"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".8"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>
<radialGradient id="flameglow"><stop offset="0" stop-color="#ffd96a" stop-opacity=".6"/><stop offset="1" stop-color="#ffd96a" stop-opacity="0"/></radialGradient>
<linearGradient id="shadeR" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>
<linearGradient id="rugshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b3022" stop-opacity="0"/><stop offset="1" stop-color="#0b3022" stop-opacity=".6"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
<filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter><filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter><filter id="blur8"><feGaussianBlur stdDeviation="9"/></filter>
</defs>''')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect width="{W}" height="{fy}" fill="url(#dmd)"/>')
    # bokeh
    for _ in range(18):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, fy * .75), rnd.uniform(26, 70)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{rnd.choice(["#fff", "#ffe39a", "#ffd0d0", "#bfffd6"])}" opacity="{rnd.uniform(.05, .13):.2f}" filter="url(#blur8)"/>')
    if mode == "land":
        cx_f, my, FW = 1060, 560, 560
        s.append(f'<ellipse cx="{cx_f}" cy="{my + 160}" rx="560" ry="330" fill="url(#warm)"/>')
        s.append(rug(W, H, fy))
        s.append(tree(250, fy + 30, 760, seed=3))
        s.append(gift(70, fy + 40, 90, 72, RED, GOLD) + gift(150, fy + 52, 80, 62, GRN_D, GOLD_L) + gift(380, fy + 48, 110, 78, GOLD, RED) + gift(300, fy + 62, 66, 52, "#c43d6a", CREAM))
        s.append(fireplace(cx_f, fy + 20, FW, my))
        s.append(mug(560, fy + 150, .85))
        # cành thông hai góc trên
        s.append(bough(-30, -10, 22, 640, 1, 1.05) + bough(-30, 70, 10, 420, 2, .85))
        s.append(bough(W + 30, -10, 158, 640, 3, 1.05) + bough(W + 30, 70, 170, 420, 4, .85))
    else:
        cx_f, my, FW = 770, 1290, 520
        s.append(f'<ellipse cx="{cx_f}" cy="{my + 140}" rx="500" ry="320" fill="url(#warm)"/>')
        s.append(rug(W, H, fy))
        s.append(tree(215, fy + 30, 540, seed=5))
        s.append(gift(40, fy + 42, 80, 62, RED, GOLD) + gift(112, fy + 52, 70, 54, GRN_D, GOLD_L) + gift(300, fy + 46, 90, 66, GOLD, RED))
        s.append(fireplace(cx_f, fy + 20, FW, my))
        s.append(mug(905, fy + 150, .8))
        s.append(bough(-30, -10, 24, 560, 1, 1.0) + bough(-30, 60, 10, 380, 2, .8))
        s.append(bough(W + 30, -10, 156, 560, 3, 1.0) + bough(W + 30, 60, 170, 380, 4, .8))
    s.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    # tuyết rơi nhẹ
    for _ in range(70):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, fy), rnd.uniform(1.8, 4.6)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{rnd.uniform(.25, .7):.2f}"/>')
    s.append('</svg>')
    return "".join(s)


# ---------- phần tử ảnh ----------
def tint_sleigh():
    out = TMP / "sleigh_gold.png"
    im = Image.open(HERE / "xel/sleigh_sil_gifts.png").convert("RGBA")
    a = im.split()[3]
    col = Image.new("RGBA", im.size, (246, 205, 100, 255))
    col.putalpha(a)
    col.save(out)
    return out


def el(src, cx, cy, w, rot=0, z=46, anchor="c", shadow="0 22px 30px rgba(3,20,12,.45)"):
    iw, ih = sz(src) if not str(src).startswith("/abs/") else Image.open(str(src)[5:]).size
    h = w * ih / iw
    top = cy - h / 2 if anchor == "c" else cy - h
    return (f'<img src="{src}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{top:.0f}px;width:{w:.0f}px;height:{h:.0f}px;transform:rotate({rot}deg);transform-origin:50% 100%;z-index:{z};filter:drop-shadow({shadow})">')


def card(art, cx, cy, w, rot=0, z=46, tape="washi_red", tape_rot=-5):
    pad, rad = w * .035, w * .075
    t = el(f"xel/{tape}.png", cx + w * .03, cy - w / 2 - w * .004, w * .34, rot=rot + tape_rot, z=z + 2, shadow="0 6px 10px rgba(3,20,12,.35)") if tape else ""
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w / 2:.0f}px;width:{w:.0f}px;height:{w:.0f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{rad:.0f}px;padding:{pad:.0f}px;box-shadow:0 36px 60px -14px rgba(2,16,10,.7),0 10px 22px rgba(2,16,10,.4)">'
            f'<div style="width:100%;height:100%;border-radius:{rad - pad:.0f}px;background:{CREAM};overflow:hidden"><img src="art_s/{art}.png" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>' + t)


LAY = {
    "land": dict(
        sleigh=(1630, 100, 440),
        cards=[("1830040001", 595, 330, 330, -6, "washi_green", 46), ("1840280001", 1060, 290, 400, 0, "washi_red", 54),
               ("1830080001", 1530, 330, 330, 6, "washi_green", 46), ("1840270001", 1775, 640, 250, 8, "washi_red", 44),
               ("1830010001", 290, 160, 0, 0, None, 0)],
        wheel=(1590, 1060, 520), brushes=[("brush_red", 1330, 1010, 270, -20), ("brush_soft_gold", 1395, 1030, 270, -9), ("grain_green", 1880, 1010, 250, 18)]),
    "port": dict(
        sleigh=(540, 120, 780),
        cards=[("1840280001", 290, 440, 400, -3, "washi_red", 46), ("1830040001", 790, 455, 400, 3, "washi_green", 46),
               ("1830080001", 290, 870, 400, 3, "washi_green", 46), ("1840270001", 790, 855, 400, -3, "washi_red", 46)],
        wheel=(540, 1905, 640), brushes=[("brush_red", 175, 1790, 300, -18), ("brush_soft_gold", 255, 1830, 300, -8), ("grain_green", 1010, 1800, 290, 16)]),
}


def extra(mode):
    L = LAY[mode]
    sx, sy, sw = L["sleigh"]
    out = el(f"cozy_tmp/sleigh_gold.png", sx, sy, sw, z=44, shadow="0 0 22px rgba(255,200,90,.35)")
    for (art, cx, cy, w, rot, tp, z) in L["cards"]:
        if w:
            out += card(art, cx, cy, w, rot=rot, tape=tp, z=z)
    wx, wy, ww = L["wheel"]
    out += el("ui_el/cut/wheel_tablet_xmas.png", wx, wy, ww, z=60, anchor="b", shadow="0 -8px 30px rgba(2,16,10,.4)")
    for (n, x, y, h, rot) in L["brushes"]:
        iw, ih = sz(f"ui_el/cut/{n}.png")
        out += el(f"ui_el/cut/{n}.png", x, y, h * iw / ih, rot=rot, z=62)
    return out


def build(mode):
    W, H = (1920, 1080) if mode == "land" else (1080, 1920)
    html = (f'<!doctype html><meta charset="utf-8"><body style="margin:0;width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#123a2b">'
            + scene(W, H, mode) + extra(mode) + '</body>')
    f = HERE / f"cozy_{mode}.html"
    f.write_text(html, encoding="utf-8")
    return f, W, H


def main():
    from playwright.sync_api import sync_playwright
    tint_sleigh()
    names = {"land": "card_1920x1080", "port": "details_1080x1920"}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for m in ("land", "port"):
            f, W, H = build(m)
            pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            pg.goto("file:///" + f.as_posix())
            pg.wait_for_timeout(1500)
            o = OUT / f"premiere_v7_cozy_{names[m]}.png"
            pg.screenshot(path=str(o))
            pg.close()
            Image.open(o).convert("RGB").save(o, optimize=True)
            print(o.name, W, H)
        b.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
