#!/usr/bin/env python3
"""Paywall AA — Christmas (me time, cozy) + Black Friday (add more color) + Cyber Monday (pause the scroll), iPad dọc/ngang. HTML -> PNG (Playwright).

Chạy: python gen_paywall_holiday.py <thư_mục_ra>   (cần Playwright + Chromium, setup.py đã cài)
Phông Petrona/Manrope đọc từ products/AA/product-info/brand-assets/fonts/ (tự dò gốc repo).
"""
import html as _html
import math
import pathlib
import random
import re
import sys
import tempfile

from playwright.sync_api import sync_playwright

_here = pathlib.Path(__file__).resolve()
_root = next(p for p in _here.parents if (p / "products" / "AA" / "product-info").is_dir())
FONT_DIR = (_root / "products" / "AA" / "product-info" / "brand-assets" / "fonts").as_uri()


# ------------------------------------------------------------------ colour helpers
def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    ra, rb = _hex(a), _hex(b)
    return "#%02x%02x%02x" % tuple(round(ra[i] + (rb[i] - ra[i]) * t) for i in range(3))


def lighten(c, t):
    return mix(c, "#ffffff", t)


def darken(c, t):
    return mix(c, "#000000", t)


def rgba(c, a):
    r, g, b = _hex(c)
    return f"rgba({r},{g},{b},{a})"


# Giáng sinh: đỏ - xanh - vàng cổ điển (màu key của campaign), kem ấm làm nền
XRED, XRED_D, XRED_L = "#C62F3A", "#9E2230", "#E4545E"
HOLLY, HOLLY_D, HOLLY_L = "#2F7A55", "#1E5A40", "#4E9A6B"
GOLD, GOLD_L, GOLD_D = "#E9B949", "#F6DB92", "#C48F26"
CREAMW, COCOA, WOOD = "#FFF4E6", "#5B3A29", "#7A4B2E"
# Black Friday: bảng "Basic" của app (UI cũ) + tím/hồng thương hiệu, cho rực
WARM = "#F3B243,#F59F84 34%,#F084A4 66%,#AE61E5"


# ------------------------------------------------------------------ SVG pieces
def sparkle(x, y, s, fill="#fff", op=0.9):
    k = s * 0.14
    d = (f"M{x} {y - s} Q{x + k} {y - k} {x + s} {y} Q{x + k} {y + k} {x} {y + s} "
         f"Q{x - k} {y + k} {x - s} {y} Q{x - k} {y - k} {x} {y - s}Z")
    return f'<path class="tw" d="{d}" fill="{fill}" opacity="{op}"/>'


def pine(x, y, ang, length, sc=1.0, seed=1, dark=HOLLY_D, mid=HOLLY, light=HOLLY_L):
    rnd = random.Random(seed)
    out = [f'<g transform="translate({x},{y}) rotate({ang}) scale({sc})">']
    out.append(f'<path d="M0 0 Q{length * .5} {-length * .07} {length} 0" stroke="#3A3A22" '
               f'stroke-width="5" fill="none" stroke-linecap="round"/>')
    n = int(length / 8)
    for i in range(1, n):
        t = i / n
        px = (2 * (1 - t) * t * (length * .5) + t * t * length)
        py = 2 * (1 - t) * t * (-length * .07)
        ln = 36 * (1 - .72 * t) + 9
        for sgn in (-1, 1):
            a = math.radians(48 + rnd.uniform(-8, 8))
            dx, dy = ln * math.cos(a), sgn * ln * math.sin(a)
            col = dark if (i % 2) else mid
            out.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px + dx:.1f}" y2="{py + dy:.1f}" '
                       f'stroke="{col}" stroke-width="3.6" stroke-linecap="round"/>')
            if i % 3 == 0:
                out.append(f'<line x1="{px + dx * .45:.1f}" y1="{py + dy * .45:.1f}" '
                           f'x2="{px + dx * .95:.1f}" y2="{py + dy * .95:.1f}" stroke="{light}" '
                           f'stroke-width="1.8" stroke-linecap="round" opacity=".8"/>')
    out.append("</g>")
    return "".join(out)


def berries(x, y, sc=1.0):
    pts = [(0, 0, 8), (12 * sc, 6 * sc, 7), (-9 * sc, 9 * sc, 7)]
    s = ""
    for dx, dy, r in pts:
        s += (f'<circle cx="{x + dx}" cy="{y + dy}" r="{r * sc}" fill="{XRED}"/>'
              f'<circle cx="{x + dx - 2 * sc}" cy="{y + dy - 2.4 * sc}" r="{1.9 * sc}" fill="#fff" opacity=".6"/>')
    return s


def bauble(x, y, r, color):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'
            f'<circle cx="{x - r * .3}" cy="{y - r * .35}" r="{r * .28}" fill="#fff" opacity=".55"/>'
            f'<rect x="{x - r * .3}" y="{y - r - 3}" width="{r * .6}" height="4" rx="1.5" fill="{GOLD_D}"/>')


def gift(x, y, w, h, box, ribbon):
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{box}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h * .22}" rx="3" fill="{lighten(box, .18)}"/>'
            f'<rect x="{cx - w * .08}" y="{y}" width="{w * .16}" height="{h}" fill="{ribbon}"/>'
            f'<ellipse cx="{cx - w * .16}" cy="{y - 3}" rx="{w * .17}" ry="{w * .1}" transform="rotate(-20 {cx - w * .16} {y - 3})" fill="{ribbon}"/>'
            f'<ellipse cx="{cx + w * .16}" cy="{y - 3}" rx="{w * .17}" ry="{w * .1}" transform="rotate(20 {cx + w * .16} {y - 3})" fill="{ribbon}"/>'
            f'<circle cx="{cx}" cy="{y - 1}" r="{w * .07}" fill="{darken(ribbon, .15)}"/>')


def stocking(x, y, color, cuff, patch, flip=False):
    sx = -1 if flip else 1
    d = (f"M{x - 16 * sx} {y + 14} L{x + 16 * sx} {y + 14} L{x + 16 * sx} {y + 48} "
         f"C{x + 16 * sx} {y + 66} {x + 4 * sx} {y + 76} {x - 18 * sx} {y + 76} "
         f"C{x - 34 * sx} {y + 76} {x - 34 * sx} {y + 58} {x - 20 * sx} {y + 56} L{x - 16 * sx} {y + 52}Z")
    s = (f'<line x1="{x + 10 * sx}" y1="{y - 2}" x2="{x + 10 * sx}" y2="{y + 14}" stroke="{GOLD}" stroke-width="2.5"/>'
         f'<path d="{d}" fill="{color}"/>'
         f'<ellipse cx="{x - 24 * sx}" cy="{y + 67}" rx="9" ry="8" fill="{patch}"/>'
         f'<ellipse cx="{x + 8 * sx}" cy="{y + 62}" rx="7" ry="6" fill="{patch}"/>'
         f'<rect x="{x - 19}" y="{y}" width="38" height="16" rx="7" fill="{cuff}"/>')
    for i in range(4):
        s += f'<circle cx="{x - 13 + i * 8.7}" cy="{y + 1}" r="4.5" fill="{cuff}"/>'
    s += f'<rect x="{x - 12}" y="{y + 24}" width="24" height="3" rx="1.5" fill="{patch}" opacity=".85"/>'
    s += f'<rect x="{x - 12}" y="{y + 32}" width="24" height="3" rx="1.5" fill="{cuff}" opacity=".85"/>'
    return s


def flame(cx, by, h, w, color):
    d = (f"M{cx - w} {by} C{cx - w * 1.15} {by - h * .42} {cx - w * .15} {by - h * .55} {cx} {by - h} "
         f"C{cx + w * .15} {by - h * .55} {cx + w * 1.15} {by - h * .42} {cx + w} {by}Z")
    return f'<path class="fl" d="{d}" fill="{color}"/>'


def tree(cx):
    tiers = [(214, 340, 112), (160, 276, 94), (112, 212, 76), (70, 150, 56)]
    s = []
    for ay, by, hw in tiers:
        segs, w = 4, 2 * hw / 4
        d = f"M{cx} {ay} L{cx + hw} {by}"
        x = cx + hw
        for _ in range(segs):
            d += f" Q{x - w / 2} {by + 16} {x - w} {by}"
            x -= w
        d += " Z"
        s.append(f'<path d="{d}" fill="url(#treeG)"/>')
        s.append(f'<path d="M{cx} {ay + 8} L{cx - hw * .55} {by - 6} M{cx} {ay + 8} L{cx + hw * .5} {by - 8}" '
                 f'stroke="#0B2A1E" stroke-opacity=".28" stroke-width="2" fill="none"/>')
        gy = ay + (by - ay) * .6
        s.append(f'<path d="M{cx - hw * .72} {gy} Q{cx} {gy + (by - ay) * .38} {cx + hw * .72} {gy}" '
                 f'stroke="{GOLD}" stroke-width="3.6" stroke-dasharray="0.1 7" stroke-linecap="round" fill="none"/>')
    balls = [(-20, 132, 7, XRED), (16, 112, 6.5, GOLD), (-38, 196, 8, GOLD), (2, 178, 8, XRED), (34, 200, 8, XRED),
             (-56, 262, 9, XRED), (-14, 246, 8.5, GOLD), (30, 258, 9, GOLD), (62, 268, 8.5, XRED),
             (-70, 322, 10, GOLD), (-30, 316, 9.5, XRED), (14, 330, 9.5, GOLD), (52, 320, 10, XRED), (84, 328, 8.5, GOLD)]
    for dx, y, r, c in balls:
        s.append(bauble(cx + dx, y, r, c))
    lights = [(-8, 96), (22, 140), (-30, 160), (-52, 230), (8, 214), (46, 236), (-84, 296), (-2, 290), (70, 300), (100, 322), (-48, 336)]
    for dx, y in lights:
        s.append(f'<circle class="gl" cx="{cx + dx}" cy="{y}" r="11" fill="#FFE9A8" opacity=".35" filter="url(#b4)"/>'
                 f'<circle cx="{cx + dx}" cy="{y}" r="3" fill="#FFF3C8"/>')
    s.append(f'<circle class="gl" cx="{cx}" cy="62" r="26" fill="{GOLD}" opacity=".4" filter="url(#b8)"/>' + sparkle(cx, 62, 20, GOLD_L, 1))
    return "".join(s)


def fireplace():
    s = []
    s.append('<rect x="110" y="146" width="330" height="166" rx="6" fill="url(#brick)"/>')
    s.append('<path d="M185 312 L185 218 Q185 178 225 178 L325 178 Q365 178 365 218 L365 312Z" fill="#120806"/>')
    s.append('<path d="M185 312 L185 218 Q185 178 225 178 L325 178 Q365 178 365 218 L365 312Z" fill="url(#fireGlow)"/>')
    s.append('<g transform="translate(0,0)">'
             '<rect x="212" y="292" width="110" height="16" rx="8" fill="#4A2C1B" transform="rotate(-6 267 300)"/>'
             '<rect x="226" y="290" width="104" height="16" rx="8" fill="#5E3823" transform="rotate(7 278 298)"/></g>')
    s.append(flame(240, 298, 66, 22, "#E8512F") + flame(312, 298, 70, 22, "#E8512F") + flame(276, 298, 104, 30, "#F7922E")
             + flame(276, 298, 62, 16, "#FFD96A") + flame(242, 298, 36, 10, "#FFD96A") + flame(311, 298, 40, 11, "#FFD96A"))
    s.append('<rect x="98" y="126" width="354" height="22" rx="4" fill="url(#mantelG)"/>'
             '<rect x="98" y="126" width="354" height="4" rx="2" fill="#fff" opacity=".18"/>')
    for cxn in (128, 424):
        s.append(f'<rect x="{cxn - 5}" y="98" width="10" height="28" rx="2" fill="{CREAMW}"/>'
                 f'<circle cx="{cxn}" cy="90" r="14" fill="{GOLD}" opacity=".45" filter="url(#b4)"/>'
                 f'<path d="M{cxn} 78 C{cxn + 5} 85 {cxn + 4} 93 {cxn} 95 C{cxn - 4} 93 {cxn - 5} 85 {cxn} 78Z" fill="#FFD96A"/>')
    s.append(pine(104, 142, 0, 172, .5, 31) + pine(446, 142, 180, 172, .5, 32))
    s.append(f'<ellipse cx="275" cy="146" rx="12" ry="8" fill="{XRED}"/>'
             f'<path d="M263 146 L246 156 L252 140Z M287 146 L304 156 L298 140Z" fill="{XRED_D}"/><circle cx="275" cy="146" r="5" fill="{GOLD}"/>')
    s.append(stocking(212, 152, XRED, CREAMW, GOLD) + stocking(275, 152, HOLLY, CREAMW, GOLD_L, True) + stocking(338, 152, CREAMW, XRED, XRED))
    return "".join(s)


def _xmas_defs():
    knit = ('<pattern id="knit" width="56" height="40" patternUnits="userSpaceOnUse"><rect width="56" height="40" fill="#F4E2C8"/>'
            f'<polygon points="28,5 46,20 28,35 10,20" fill="{XRED}"/><polygon points="28,13 37,20 28,27 19,20" fill="{GOLD}"/>'
            f'<circle cx="0" cy="20" r="4" fill="{HOLLY}"/><circle cx="56" cy="20" r="4" fill="{HOLLY}"/>'
            f'<circle cx="28" cy="0" r="3" fill="{HOLLY}"/><circle cx="28" cy="40" r="3" fill="{HOLLY}"/></pattern>')
    brick = ('<pattern id="brick" width="44" height="22" patternUnits="userSpaceOnUse"><rect width="44" height="22" fill="#4A2A1E"/>'
             '<rect x="1" y="1" width="42" height="9.5" rx="1.5" fill="#6E3C29"/><rect x="-21" y="12" width="42" height="9.5" rx="1.5" fill="#5E3323"/>'
             '<rect x="23" y="12" width="42" height="9.5" rx="1.5" fill="#5E3323"/></pattern>')
    return f'''<defs>
<linearGradient id="bgW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#123228"/><stop offset="1" stop-color="#0D241C"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".62" r=".6"><stop offset="0" stop-color="#FFB45A" stop-opacity=".42"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
<radialGradient id="fireGlow" cx=".5" cy="1" r=".95"><stop offset="0" stop-color="#FF9B3D" stop-opacity=".85"/><stop offset=".6" stop-color="#FF6A2A" stop-opacity=".28"/><stop offset="1" stop-color="#FF6A2A" stop-opacity="0"/></radialGradient>
<linearGradient id="treeG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{HOLLY_L}"/><stop offset=".5" stop-color="{HOLLY}"/><stop offset="1" stop-color="{HOLLY_D}"/></linearGradient>
<linearGradient id="mantelG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E5C3A"/><stop offset="1" stop-color="#5E3822"/></linearGradient>
<linearGradient id="mugG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="{CREAMW}"/><stop offset="1" stop-color="#E7D3B8"/></linearGradient>
<linearGradient id="blShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2A0A0A" stop-opacity=".35"/></linearGradient>
<linearGradient id="blShadeW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B2A20" stop-opacity=".1"/><stop offset=".18" stop-color="#0B2A20" stop-opacity=".55"/><stop offset=".5" stop-color="#0B2A20" stop-opacity=".9"/><stop offset="1" stop-color="#0B2A20" stop-opacity=".95"/></linearGradient>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="b4" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b8" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="8"/></filter>
{knit}{brick}
</defs>'''


def _xmas_mug():
    return (f'<ellipse cx="372" cy="324" rx="40" ry="7" fill="#000" opacity=".28"/>'
            f'<path d="M402 280 C424 276 424 306 402 304" stroke="url(#mugG)" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M340 262 L404 262 L400 316 Q372 324 344 316Z" fill="url(#mugG)"/>'
            f'<rect x="341" y="278" width="62" height="9" fill="{XRED}"/><rect x="342" y="291" width="60" height="3.5" fill="{GOLD}"/>'
            f'<ellipse cx="372" cy="262" rx="32" ry="8" fill="{CREAMW}"/><ellipse cx="372" cy="263" rx="28" ry="6" fill="{COCOA}"/>'
            f'<rect x="355" y="258" width="11" height="8" rx="3" fill="#fff"/><rect x="371" y="260" width="11" height="8" rx="3" fill="#FFF3F3"/>'
            f'<rect x="364" y="256" width="9" height="7" rx="3" fill="#fff"/>'
            f'<g class="st" filter="url(#b2)" stroke="#FFF4E6" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55">'
            f'<path d="M360 248 C350 234 372 224 360 208 C352 196 368 190 362 176"/>'
            f'<path d="M376 246 C366 232 388 222 376 206 C368 194 384 188 378 174"/>'
            f'<path d="M392 248 C384 236 402 228 392 214 C386 204 398 198 394 188"/></g>')


def _xmas_ipad():
    """Màn iPad minh hoạ, gốc toạ độ (0,0) ở góc trên trái, rộng 106 × cao 78."""
    return (f'<rect x="4" y="6" width="106" height="78" rx="10" fill="#000" opacity=".3"/>'
            f'<rect x="0" y="0" width="106" height="78" rx="10" fill="#2A2430"/><rect x="5" y="5" width="96" height="68" rx="5" fill="#FFF8EE"/>'
            f'<defs><clipPath id="sL"><rect x="5" y="5" width="48" height="68"/></clipPath><clipPath id="sR"><rect x="53" y="5" width="48" height="68"/></clipPath></defs>'
            f'<g clip-path="url(#sL)" fill="none" stroke="#8E8C99" stroke-width="1.6"><circle cx="53" cy="36" r="22"/><circle cx="53" cy="36" r="15"/><circle cx="53" cy="36" r="4"/></g>'
            f'<g clip-path="url(#sR)"><circle cx="53" cy="36" r="22" fill="{XRED}"/><circle cx="53" cy="36" r="15" fill="none" stroke="{GOLD}" stroke-width="5"/><circle cx="53" cy="36" r="4" fill="{HOLLY}"/></g>'
            f'<rect x="47" y="10" width="12" height="5" rx="2" fill="{GOLD_D}"/>'
            + "".join(f'<circle cx="{34 + i * 10}" cy="64" r="3" fill="{c}"/>' for i, c in enumerate([XRED, GOLD, HOLLY, "#F3A8AD", "#C0B2E3"])))


def art_christmas():
    rnd = random.Random(5)
    bokeh = ""
    for _ in range(18):
        x, y, r = rnd.uniform(0, 800), rnd.uniform(30, 300), rnd.uniform(12, 34)
        c = rnd.choice([GOLD, GOLD_L, XRED_L, "#FFE9A8"])
        bokeh += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}" opacity="{rnd.uniform(.07, .18):.2f}"/>'
    # dây đèn trên cùng
    P = [(-30, 26), (240, 78), (560, 6), (830, 62)]
    lights = '<path d="M{} {} C{} {} {} {} {} {}" stroke="#0B1F18" stroke-width="2.4" fill="none"/>'.format(*[v for p in P for v in p])
    cols = [GOLD, XRED_L, "#FFF3C8", HOLLY_L]
    for i in range(1, 14):
        t = i / 14
        x = ((1 - t) ** 3) * P[0][0] + 3 * ((1 - t) ** 2) * t * P[1][0] + 3 * (1 - t) * t * t * P[2][0] + t ** 3 * P[3][0]
        y = ((1 - t) ** 3) * P[0][1] + 3 * ((1 - t) ** 2) * t * P[1][1] + 3 * (1 - t) * t * t * P[2][1] + t ** 3 * P[3][1]
        c = cols[i % 4]
        lights += (f'<circle cx="{x:.0f}" cy="{y + 10:.0f}" r="20" fill="{c}" opacity=".3" filter="url(#b8)" class="gl"/>'
                   f'<rect x="{x - 3:.0f}" y="{y - 1:.0f}" width="6" height="7" fill="#0B1F18"/>'
                   f'<ellipse cx="{x:.0f}" cy="{y + 12:.0f}" rx="6" ry="8" fill="{c}"/>'
                   f'<ellipse cx="{x - 1.6:.0f}" cy="{y + 9:.0f}" rx="1.8" ry="2.6" fill="#fff" opacity=".7"/>')
    blanket = (f'<path d="M0 304 Q100 286 200 298 T400 298 T600 296 T800 300 L800 420 L0 420Z" fill="url(#knit)"/>'
               f'<path d="M0 304 Q100 286 200 298 T400 298 T600 296 T800 300" stroke="{XRED}" stroke-width="9" fill="none"/>'
               f'<path d="M0 316 Q100 298 200 310 T400 310 T600 308 T800 312" stroke="{GOLD}" stroke-width="3.5" fill="none"/>'
               f'<path d="M0 304 Q100 286 200 298 T400 298 T600 296 T800 300 L800 420 L0 420Z" fill="url(#blShade)"/>')
    mug = _xmas_mug()
    ipad = f'<g transform="translate(410,254) rotate(5)">{_xmas_ipad()}</g>'
    gifts = (gift(498, 282, 46, 38, XRED, GOLD) + gift(640, 292, 34, 28, HOLLY, GOLD_L)
             + gift(22, 276, 56, 44, GOLD, XRED) + gift(60, 296, 34, 26, HOLLY, CREAMW))
    corner = (pine(-24, 4, 16, 270, 1.0, 1) + pine(824, 4, 164, 270, 1.0, 2)
              + berries(70, 56) + berries(742, 60, .9) + berries(188, 98, .8))
    sparks = sparkle(150, 70, 9, GOLD_L) + sparkle(470, 54, 8, "#fff") + sparkle(700, 150, 10, GOLD_L) + sparkle(520, 242, 7, "#fff")
    return f'''<svg viewBox="0 0 800 420" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
{_xmas_defs()}
<rect width="800" height="420" fill="url(#bgW)"/>
<rect width="800" height="420" fill="url(#warm)"/>
<g filter="url(#b4)">{bokeh}</g>
{fireplace()}
{tree(575)}
{gifts}
{blanket}
{mug}
{ipad}
{corner}
{lights}
{sparks}
</svg>'''


def art_christmas_wide(W=1210, H=834):
    """Ảnh nền Giáng sinh tràn màn hình iPad ngang: cây thông bên trái, lò sưởi ở giữa, tờ giá nổi phủ bên phải."""
    rnd = random.Random(9)
    bokeh = ""
    for _ in range(30):
        x, y, r = rnd.uniform(0, W), rnd.uniform(30, 560), rnd.uniform(16, 46)
        c = rnd.choice([GOLD, GOLD_L, XRED_L, "#FFE9A8"])
        bokeh += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}" opacity="{rnd.uniform(.07, .17):.2f}"/>'
    # dây đèn trên cùng, băng qua cả màn hình
    P = [(-30, 40), (380, 118), (840, 6), (1240, 84)]
    lights = '<path d="M{} {} C{} {} {} {} {} {}" stroke="#0B1F18" stroke-width="2.6" fill="none"/>'.format(*[v for p in P for v in p])
    cols = [GOLD, XRED_L, "#FFF3C8", HOLLY_L]
    for i in range(1, 23):
        t = i / 23
        x = ((1 - t) ** 3) * P[0][0] + 3 * ((1 - t) ** 2) * t * P[1][0] + 3 * (1 - t) * t * t * P[2][0] + t ** 3 * P[3][0]
        y = ((1 - t) ** 3) * P[0][1] + 3 * ((1 - t) ** 2) * t * P[1][1] + 3 * (1 - t) * t * t * P[2][1] + t ** 3 * P[3][1]
        c = cols[i % 4]
        lights += (f'<circle cx="{x:.0f}" cy="{y + 12:.0f}" r="22" fill="{c}" opacity=".3" filter="url(#b8)" class="gl"/>'
                   f'<rect x="{x - 3.5:.0f}" y="{y - 1:.0f}" width="7" height="8" fill="#0B1F18"/>'
                   f'<ellipse cx="{x:.0f}" cy="{y + 14:.0f}" rx="7" ry="9.5" fill="{c}"/>'
                   f'<ellipse cx="{x - 1.8:.0f}" cy="{y + 10:.0f}" rx="2" ry="3" fill="#fff" opacity=".7"/>')
    # vòng hoa trên bệ lò
    wreath = ""
    wx, wy, wr = 445, 150, 44
    wrr = random.Random(3)
    for k in range(64):
        a = k * 2 * math.pi / 64
        x1, y1 = wx + (wr - 9) * math.cos(a), wy + (wr - 9) * math.sin(a)
        x2, y2 = wx + (wr + 10) * math.cos(a + .35), wy + (wr + 10) * math.sin(a + .35)
        wreath += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{HOLLY if k % 2 else HOLLY_D}" stroke-width="5" stroke-linecap="round"/>'
    wreath += (f'<circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="{HOLLY_D}" stroke-width="8" opacity=".9"/>'
               + berries(wx - 30, wy - 20, .8) + berries(wx + 34, wy - 12, .7)
               + f'<path d="M{wx} {wy + wr} l-22 16 l8 -22Z M{wx} {wy + wr} l22 16 l-8 -22Z" fill="{XRED_D}"/>'
               f'<ellipse cx="{wx - 12}" cy="{wy + wr - 2}" rx="13" ry="8" fill="{XRED}" transform="rotate(-20 {wx - 12} {wy + wr - 2})"/>'
               f'<ellipse cx="{wx + 12}" cy="{wy + wr - 2}" rx="13" ry="8" fill="{XRED}" transform="rotate(20 {wx + 12} {wy + wr - 2})"/>'
               f'<circle cx="{wx}" cy="{wy + wr - 1}" r="6" fill="{XRED_D}"/>')
    knit_edge = "M0 494 Q150 470 300 486 T600 484 T900 480 T1210 488"
    blanket = (f'<path d="{knit_edge} L1210 834 L0 834Z" fill="url(#knit)"/>'
               f'<path d="{knit_edge}" stroke="{XRED}" stroke-width="12" fill="none"/>'
               f'<path d="M0 510 Q150 486 300 502 T600 500 T900 496 T1210 504" stroke="{GOLD}" stroke-width="4" fill="none"/>'
               f'<path d="{knit_edge} L1210 834 L0 834Z" fill="url(#blShadeW)"/>')
    gifts = (gift(206, 450, 58, 48, XRED, GOLD) + gift(28, 466, 46, 36, HOLLY, GOLD_L) + gift(84, 478, 36, 26, GOLD, XRED))
    branches = (pine(-30, 8, 13, 560, 1.15, 11) + pine(1240, 8, 167, 420, 1.1, 12)
                + berries(120, 78) + berries(520, 68, .9))
    sparks = sparkle(330, 150, 11, GOLD_L) + sparkle(600, 96, 9, "#fff") + sparkle(200, 380, 8, "#fff") + sparkle(700, 400, 10, GOLD_L)
    return f'''<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
{_xmas_defs()}
<rect width="{W}" height="{H}" fill="url(#bgW)"/>
<ellipse cx="450" cy="470" rx="560" ry="360" fill="url(#warm)"/>
<g filter="url(#b4)">{bokeh}</g>
{wreath}
<g transform="translate(142.5,127) scale(1.1)">{fireplace()}</g>
<g transform="translate(30,126) scale(1.1)">{tree(100)}</g>
{gifts}
{blanket}
<g transform="translate(-209,150) scale(1.1)"><g transform="translate(410,254) rotate(5)">{_xmas_ipad()}</g></g>
<g transform="translate(150,154) scale(1.1)">{_xmas_mug()}</g>
{branches}
{lights}
{sparks}
</svg>'''


# ------------------------------------------------------------------ Black Friday v3: cọ + nét tô nhiều chất liệu
_uid = [0]


def _nid(p="x"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


def _freg(L, w, pad=34):
    return f'filterUnits="userSpaceOnUse" x="{-pad}" y="{-w * 1.5:.0f}" width="{L + 2 * pad:.0f}" height="{w * 3:.0f}"'


def stroke_body(kind, L, w, c, seed=1):
    """Một nét tô nằm ngang từ (0,0) đến (L,0); chất liệu theo `kind`."""
    rnd = random.Random(seed)
    if kind == "watercolor":
        f = _nid("fw")
        return (f'<filter id="{f}" {_freg(L, w)}><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="{seed}" result="n"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{w * .4:.1f}" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                f'<feGaussianBlur in="d" stdDeviation="2.2"/></filter>'
                f'<g filter="url(#{f})">'
                f'<path d="M0 0 Q{L / 2:.0f} {-w * .22:.1f} {L} {w * .04:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none" opacity=".62"/>'
                f'<path d="M{L * .05:.0f} {-w * .06:.1f} Q{L / 2:.0f} {-w * .26:.1f} {L * .95:.0f} {-w * .02:.1f}" stroke="{lighten(c, .4)}" stroke-width="{w * .5:.1f}" stroke-linecap="round" fill="none" opacity=".45"/>'
                f'<path d="M0 {-w * .5:.1f} Q{L / 2:.0f} {-w * .72:.1f} {L} {-w * .46:.1f}" stroke="{darken(c, .3)}" stroke-width="2.4" fill="none" opacity=".5"/>'
                f'<path d="M0 {w * .5:.1f} Q{L / 2:.0f} {w * .27:.1f} {L} {w * .54:.1f}" stroke="{darken(c, .3)}" stroke-width="2.4" fill="none" opacity=".4"/></g>')
    if kind == "dry":
        f, m, gid = _nid("fd"), _nid("md"), _nid("gd")
        return (f'<linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
                f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-34" y="{-w:.0f}" width="{L + 68:.0f}" height="{2 * w:.0f}"><rect x="-34" y="{-w:.0f}" width="{L + 68:.0f}" height="{2 * w:.0f}" fill="url(#{gid})"/></mask>'
                f'<filter id="{f}" {_freg(L, w)}><feTurbulence type="fractalNoise" baseFrequency="0.008 0.55" numOctaves="2" seed="{seed}" result="t"/>'
                f'<feColorMatrix in="t" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3.5 2.3" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="s"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{seed + 3}" result="n"/>'
                f'<feDisplacementMap in="s" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>'
                f'<g mask="url(#{m})"><g filter="url(#{f})"><path d="M0 0 Q{L / 2:.0f} {w * .06:.1f} {L} {-w * .04:.1f}" stroke="{c}" stroke-width="{w}" fill="none"/></g></g>')
    if kind == "oil":
        f = _nid("fo")
        ridges = ""
        for i in range(6):
            y = -w * .38 + i * (w * .76 / 5)
            x0, x1 = L * rnd.uniform(0, .08), L * rnd.uniform(.86, 1)
            col = lighten(c, .5) if i % 2 == 0 else darken(c, .35)
            ridges += (f'<path d="M{x0:.0f} {y:.1f} Q{L / 2:.0f} {y + rnd.uniform(-2.5, 2.5):.1f} {x1:.0f} {y:.1f}" stroke="{col}" stroke-width="1.7" '
                       f'stroke-linecap="round" fill="none" opacity=".4"/>')
        return (f'<filter id="{f}" {_freg(L, w)}><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="{seed}" result="n"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>'
                f'<g filter="url(#{f})"><path d="M0 0 L{L} 0" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
                f'<path d="M{L * .03:.0f} {w * .22:.1f} L{L * .97:.0f} {w * .22:.1f}" stroke="{darken(c, .4)}" stroke-width="{w * .4:.1f}" stroke-linecap="round" fill="none" opacity=".5"/>'
                f'<path d="M{L * .03:.0f} {-w * .2:.1f} L{L * .97:.0f} {-w * .2:.1f}" stroke="{lighten(c, .5)}" stroke-width="{w * .3:.1f}" stroke-linecap="round" fill="none" opacity=".75"/>'
                f'{ridges}<circle cx="2" cy="0" r="{w * .55:.1f}" fill="{c}"/></g>')
    if kind == "chalk":
        f = _nid("fc")
        return (f'<filter id="{f}" {_freg(L, w)}><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="{seed}" result="n"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="{seed + 1}" result="t"/>'
                f'<feColorMatrix in="t" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.7 2.15" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>'
                f'<g filter="url(#{f})"><path d="M0 0 Q{L / 2:.0f} {-w * .1:.1f} {L} {w * .03:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
                f'<path d="M{L * .06:.0f} {-w * .12:.1f} Q{L / 2:.0f} {-w * .2:.1f} {L * .94:.0f} {-w * .06:.1f}" stroke="{lighten(c, .45)}" stroke-width="{w * .35:.1f}" stroke-linecap="round" fill="none" opacity=".8"/></g>')
    if kind == "spray":
        f = _nid("fs")
        dots = ""
        for _ in range(230):
            t = rnd.random()
            x = L * t
            y = rnd.gauss(0, w * .27) * (0.55 + 0.45 * math.sin(math.pi * t))
            r = rnd.uniform(.55, 2.3)
            col = c if rnd.random() < .7 else lighten(c, .45)
            dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{rnd.uniform(.3, .95):.2f}"/>'
        return (f'<filter id="{f}" {_freg(L, w)}><feGaussianBlur stdDeviation="7"/></filter>'
                f'<path d="M{L * .04:.0f} 0 L{L * .96:.0f} 0" stroke="{c}" stroke-width="{w * .55:.1f}" stroke-linecap="round" fill="none" opacity=".34" filter="url(#{f})"/>{dots}')
    if kind == "marker":
        return (f'<path d="M0 0 Q{L / 2:.0f} {-w * .12:.1f} {L} {w * .05:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none" opacity=".86"/>'
                f'<path d="M{L * .08:.0f} {w * .42:.1f} Q{L / 2:.0f} {w * .3:.1f} {L * .9:.0f} {w * .46:.1f}" stroke="{c}" stroke-width="{w * .7:.1f}" stroke-linecap="round" fill="none" opacity=".8"/>'
                f'<path d="M{L * .04:.0f} {-w * .22:.1f} Q{L / 2:.0f} {-w * .32:.1f} {L * .96:.0f} {-w * .16:.1f}" stroke="{lighten(c, .55)}" stroke-width="2.2" stroke-linecap="round" fill="none" opacity=".55"/>')
    # knife: vệt dao bả
    gid = _nid("gk")
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lighten(c, .4)}"/><stop offset=".5" stop-color="{c}"/><stop offset="1" stop-color="{darken(c, .3)}"/></linearGradient>'
            f'<path d="M0 {-w * .4:.1f} L{L} {-w * .5:.1f} L{L + 12} {-w * .3:.1f} L{L + 12} {w * .35:.1f} L{L} {w * .5:.1f} L0 {w * .42:.1f}Z" fill="url(#{gid})" stroke="{darken(c, .35)}" stroke-width=".8" stroke-opacity=".5"/>'
            + "".join(f'<path d="M{L * .04:.0f} {-w * .3 + i * w * .17:.1f} L{L * .97:.0f} {-w * .34 + i * w * .17:.1f}" stroke="{lighten(c, .5) if i % 2 else darken(c, .4)}" stroke-width="1.3" opacity=".42" fill="none"/>' for i in range(5)))


def stroke_svg(kind, x, y, ang, L, w, c, seed=1, op=1.0):
    """Nét tô đặt vào cảnh; trả về (svg, điểm đầu cọ)."""
    tip = (x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang)))
    return f'<g transform="translate({x},{y}) rotate({ang})" opacity="{op}">{stroke_body(kind, L, w, c, seed)}</g>', tip


def brush_svg(kind, x, y, ang, paint, handle="#2A1838"):
    """Cọ có đầu ở (x,y); trục +x cục bộ chạy về phía cán, xoay theo `ang`. Nhóm .bp để hoạt hoạ lắc nhẹ."""
    gid = _nid("br")
    defs = (f'<linearGradient id="{gid}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6F3FA"/><stop offset=".5" stop-color="#B9B4C6"/><stop offset="1" stop-color="#6F6A80"/></linearGradient>'
            f'<linearGradient id="{gid}h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lighten(handle, .4)}"/><stop offset=".45" stop-color="{handle}"/><stop offset="1" stop-color="{darken(handle, .4)}"/></linearGradient>')
    fs = 36
    if kind == "round":
        head = (f'<path d="M0 0 C7 -3 20 -8 36 -8 L36 8 C20 8 7 3 0 0Z" fill="#F1E7D6"/>'
                f'<path d="M0 0 C5 -2.5 11 -5 21 -6 L21 6 C11 5 5 2.5 0 0Z" fill="{paint}"/>')
    elif kind == "flat":
        head = (f'<path d="M0 -12 L36 -9 L36 9 L0 12Z" fill="#F1E7D6"/><path d="M0 -12 L17 -10.5 L17 10.5 L0 12Z" fill="{paint}"/>'
                '<path d="M6 -11 L6 11 M12 -10.5 L12 10.5" stroke="#000" stroke-opacity=".18" stroke-width="1"/>')
    elif kind == "fan":
        head = ("".join(f'<line x1="36" y1="0" x2="0" y2="{a}" stroke="#F1E7D6" stroke-width="1.7" stroke-linecap="round"/>' for a in range(-28, 29, 4))
                + "".join(f'<line x1="22" y1="{a * .62:.1f}" x2="0" y2="{a}" stroke="{paint}" stroke-width="2" stroke-linecap="round"/>' for a in range(-28, 29, 4)))
    elif kind == "pencil":
        wood = "#E8C9A0"
        return (defs + f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang})"><g class="bp">'
                f'<path d="M0 0 L26 -7 L26 7Z" fill="{wood}"/><path d="M0 0 L9 -2.7 L9 2.7Z" fill="{paint}"/>'
                f'<path d="M26 -7 L190 -7 L190 7 L26 7Z" fill="url(#{gid}h)"/><path d="M26 -7 L190 -7" stroke="{lighten(handle, .5)}" stroke-width="1.5" opacity=".6"/>'
                f'<rect x="190" y="-7" width="14" height="14" rx="2" fill="{paint}"/><rect x="204" y="-7" width="8" height="14" rx="4" fill="#F4C7C7"/></g></g>')
    elif kind == "knife":
        return (defs + f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang})"><g class="bp">'
                f'<path d="M0 0 L10 -6 L44 -9 L52 0 L44 9 L10 6Z" fill="url(#{gid}f)"/><path d="M10 -6 L44 -9" stroke="#fff" stroke-opacity=".7" stroke-width="1.2"/>'
                f'<path d="M52 0 L78 0" stroke="#8E8A99" stroke-width="3" stroke-linecap="round"/>'
                f'<path d="M78 -6.5 L200 -5 Q208 0 200 5 L78 6.5Z" fill="url(#{gid}h)"/><circle cx="2" cy="0" r="3" fill="{paint}"/></g></g>')
    elif kind == "marker":
        return (defs + f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang})"><g class="bp">'
                f'<path d="M0 -3 L14 -9 L14 9 L0 3Z" fill="{paint}"/><path d="M14 -9 L40 -10 L40 10 L14 9Z" fill="#F1ECF6"/>'
                f'<path d="M40 -10 L170 -10 L170 10 L40 10Z" fill="url(#{gid}h)"/><path d="M40 -10 L170 -10" stroke="{lighten(handle, .5)}" stroke-width="1.5" opacity=".6"/>'
                f'<rect x="170" y="-10" width="16" height="20" rx="4" fill="{paint}"/></g></g>')
    else:
        head = ""
    shapes = (f'{head}<rect x="{fs}" y="-8" width="34" height="16" rx="2" fill="url(#{gid}f)"/>'
              f'<path d="M{fs + 6} -8 L{fs + 6} 8 M{fs + 12} -8 L{fs + 12} 8 M{fs + 18} -8 L{fs + 18} 8" stroke="#000" stroke-opacity=".2" stroke-width="1"/>'
              f'<path d="M{fs + 34} -7 L{fs + 174} -5 Q{fs + 184} 0 {fs + 174} 5 L{fs + 34} 7Z" fill="url(#{gid}h)"/>'
              f'<path d="M{fs + 40} -4.6 L{fs + 170} -3.4" stroke="{lighten(handle, .55)}" stroke-width="1.4" opacity=".55"/>'
              f'<circle cx="0" cy="0" r="3" fill="{paint}"/>')
    return defs + f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang})"><g class="bp">{shapes}</g></g>'


def brush_jar(x, y):
    """Cốc cắm cọ đặt trên bệ: (x,y) là điểm giữa đáy."""
    gid = _nid("jar")
    out = (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF4E6"/><stop offset=".6" stop-color="#E7D3B8"/><stop offset="1" stop-color="#B89B7C"/></linearGradient>')
    for i, (dx, ang, col, hc) in enumerate([(-11, -16, "#FE00C1", "#2A1838"), (-3, -5, "#F3B243", "#7A4B2E"), (6, 7, "#2773FD", "#2A1838"), (14, 17, "#95E7B0", "#C62F3A")]):
        a = math.radians(ang - 90)
        ex, ey = x + dx + 78 * math.cos(a), y - 44 + 78 * math.sin(a)
        out += (f'<line x1="{x + dx}" y1="{y - 40}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{hc}" stroke-width="5.5" stroke-linecap="round"/>'
                f'<ellipse cx="{ex + 3 * math.cos(a):.1f}" cy="{ey + 3 * math.sin(a):.1f}" rx="4.5" ry="7" transform="rotate({ang} {ex:.1f} {ey:.1f})" fill="{col}"/>')
    out += (f'<ellipse cx="{x}" cy="{y + 1}" rx="26" ry="4.5" fill="#000" opacity=".3"/>'
            f'<path d="M{x - 21} {y - 46} L{x - 19} {y} Q{x} {y + 5} {x + 19} {y} L{x + 21} {y - 46}Z" fill="url(#{gid})"/>'
            f'<ellipse cx="{x}" cy="{y - 46}" rx="21" ry="5.5" fill="#3A2A22"/>'
            f'<path d="M{x - 20} {y - 30} Q{x} {y - 25} {x + 20} {y - 30}" stroke="#C62F3A" stroke-width="5" fill="none"/>')
    return out


def _blob(cx, cy, rx, ry, rnd, n=9):
    """Vệt sơn dạng giọt: đường cong kín qua n điểm có độ lệch ngẫu nhiên."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-.15, .15)
        k = rnd.uniform(.82, 1.14)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    m0 = mid(pts[-1], pts[0])
    d = f"M{m0[0]:.1f} {m0[1]:.1f}"
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        m = mid(p, q)
        d += f" Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}"
    return d + "Z"


PAINTS = ["#F7F1E6", "#FFD60A", "#FF7A1A", "#D7263D", "#E0289A", "#7A3FE4", "#2B6BFF", "#14B8C4", "#2FBF71", "#7A4A2B"]


def bf_palette(cx, cy, sc=1.0, rot=-6, seed=4):
    """Bảng pha màu của họa sĩ (gỗ, có lỗ ngón cái) với các vệt sơn dầu bóng và vùng trộn màu ở giữa."""
    rnd = random.Random(seed)
    gid = _nid("pw")
    board = ("M30 122 C28 52 108 12 210 12 C312 12 394 52 392 126 C390 200 330 244 252 240 "
             "C208 238 192 216 152 214 C112 212 98 244 64 232 C30 220 32 170 30 122Z")
    grain = "".join(
        f'<path d="M{rnd.uniform(40, 90):.0f} {y} Q{rnd.uniform(160, 260):.0f} {y + rnd.uniform(-9, 9):.0f} {rnd.uniform(330, 385):.0f} {y + rnd.uniform(-5, 5):.0f}" stroke="#9A6A2E" stroke-width="1.5" fill="none" opacity="{rnd.uniform(.14, .26):.2f}"/>'
        for y in range(34, 230, 22))
    defs = (f'<linearGradient id="{gid}w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6DAAE"/><stop offset=".5" stop-color="#E6BE86"/><stop offset="1" stop-color="#C99556"/></linearGradient>'
            f'<filter id="{gid}b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>'
            f'<filter id="{gid}s" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2"/></filter>')
    mix = ""
    for (x, y, rx, ry, c) in [(190, 128, 40, 22, "#FFA81A"), (236, 150, 36, 20, "#C24BD6"), (204, 168, 38, 18, "#2AA7C9"), (150, 138, 28, 17, "#8BD16B"), (262, 112, 30, 16, "#F0584F")]:
        mix += f'<path d="{_blob(x, y, rx, ry, rnd)}" fill="{c}" opacity=".78" filter="url(#{gid}s)"/>'
    dabs = ""
    arc = []
    for k, c in enumerate(PAINTS):
        a = math.radians(190 + k * (160 / (len(PAINTS) - 1)))
        arc.append((210 + 150 * math.cos(a), 128 + 82 * math.sin(a), c))
    for x, y, c in arc:
        rx, ry = rnd.uniform(21, 27), rnd.uniform(14, 19)
        ex, ey = 210 + (x - 210) * .45, 128 + (y - 128) * .45 + 18
        dabs += (f'<path d="M{x:.0f} {y:.0f} Q{(x + ex) / 2:.0f} {(y + ey) / 2 - 8:.0f} {ex:.0f} {ey:.0f}" stroke="{lighten(c, .12)}" stroke-width="{ry * .75:.1f}" stroke-linecap="round" fill="none" opacity=".55"/>'
                 f'<path d="{_blob(x + 3, y + 5, rx, ry, rnd)}" fill="#000" opacity=".28"/>'
                 f'<radialGradient id="{gid}d{len(dabs)}" cx=".34" cy=".28" r=".85"><stop offset="0" stop-color="{lighten(c, .5)}"/><stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{darken(c, .3)}"/></radialGradient>'
                 f'<path d="{_blob(x, y, rx, ry, rnd)}" fill="url(#{gid}d{len(dabs)})"/>'
                 f'<ellipse cx="{x - rx * .3:.1f}" cy="{y - ry * .38:.1f}" rx="{rx * .3:.1f}" ry="{ry * .2:.1f}" fill="#fff" opacity=".6"/>')
    black = (f'<path d="{_blob(118, 196, 22, 15, rnd)}" fill="#24202B"/><ellipse cx="111" cy="190" rx="6" ry="3" fill="#fff" opacity=".35"/>')
    hole = ('<ellipse cx="94" cy="170" rx="18" ry="13" transform="rotate(-18 94 170)" fill="#2A1750" stroke="#8A5A28" stroke-width="2.6"/>'
            '<path d="M80 176 Q94 184 108 174" stroke="#FFF1D2" stroke-width="1.6" fill="none" opacity=".5"/>')
    return (f'{defs}<g transform="translate({cx},{cy}) rotate({rot}) scale({sc}) translate(-200 -125)">'
            f'<path d="{board}" fill="#000" opacity=".4" transform="translate(8 12)" filter="url(#{gid}b)"/>'
            f'<path d="{board}" fill="#A06E36" transform="translate(0 7)"/>'
            f'<path d="{board}" fill="url(#{gid}w)" stroke="#8A5A28" stroke-width="2.6"/>'
            f'<path d="{board}" fill="none" stroke="#FFF3D6" stroke-width="1.8" opacity=".55" transform="translate(0 -1.5)"/>'
            f'{grain}{hole}{mix}{dabs}{black}</g>')


def bf_scene(W, H, pal, strokes, ledge_y, mug_at, jar_at, seed=21, bokeh_n=22, wall=("#4A1D8C", "#321563", "#241049"), floor="#1C0E3A", diag=0):
    """Cảnh Black Friday v3: nền dải đen - tím, bảng pha màu, nhiều nét tô khác chất liệu và cọ đang tô, bệ gỗ có cốc nóng + cốc cọ."""
    rnd = random.Random(seed)
    pcx, pcy, psc, prot = pal
    palette = bf_palette(pcx, pcy, psc, prot)
    body, brushes = "", ""
    for s in strokes:
        sv, tip = stroke_svg(s["k"], s["x"], s["y"], s["a"], s["L"], s["w"], s["c"], s.get("seed", 1), s.get("op", 1.0))
        body += sv
        if s.get("brush"):
            bk, ba, bp, bh = s["brush"]
            brushes += brush_svg(bk, tip[0], tip[1], ba, bp, bh)
    boke = ""
    for _ in range(bokeh_n):
        boke += (f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(20, H * .8):.0f}" r="{rnd.uniform(14, 40):.0f}" '
                 f'fill="{rnd.choice(["#FFB45A", "#FFB45A", "#F084A4", "#8B9CFF", "#F3B243"])}" opacity="{rnd.uniform(.06, .16):.2f}"/>')
    sp = ""
    for _ in range(9):
        sp += sparkle(rnd.uniform(30, W - 30), rnd.uniform(30, ledge_y - 60), rnd.uniform(6, 12), rnd.choice(["#fff", "#FFE9A8", "#8AD3E5", "#F084A4"]), .9)
    mx, my, ms = mug_at
    mx, my = mx - 372 * ms, my - 324 * ms
    jx = jar_at
    ledge = (f'<rect x="0" y="{ledge_y}" width="{W}" height="{H - ledge_y}" fill="url(#ledgeG)"/>'
             f'<rect x="0" y="{ledge_y}" width="{W}" height="3" fill="#FFD9A0" opacity=".3"/>')
    return f'''<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
<defs>
<linearGradient id="bgB" x1="0" y1="0" x2="{diag}" y2="1"><stop offset="0" stop-color="{wall[0]}"/><stop offset=".5" stop-color="{wall[1]}"/><stop offset="1" stop-color="{wall[2]}"/></linearGradient>
<radialGradient id="washP" gradientUnits="userSpaceOnUse" cx="{W}" cy="0" r="{W * .7:.0f}"><stop offset="0" stop-color="#FF4FA3" stop-opacity=".26"/><stop offset="1" stop-color="#FF4FA3" stop-opacity="0"/></radialGradient>
<radialGradient id="washB" gradientUnits="userSpaceOnUse" cx="0" cy="{H * .75:.0f}" r="{W * .65:.0f}"><stop offset="0" stop-color="#3C6BFF" stop-opacity=".18"/><stop offset="1" stop-color="#3C6BFF" stop-opacity="0"/></radialGradient>
<radialGradient id="lamp" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({W * .08:.0f} {H * .02:.0f}) scale({W * .62:.0f})"><stop offset="0" stop-color="#FFB45A" stop-opacity=".3"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
<radialGradient id="wglow" cx=".5" cy="1" r=".75"><stop offset="0" stop-color="#AE61E5" stop-opacity=".5"/><stop offset="1" stop-color="#AE61E5" stop-opacity="0"/></radialGradient>
<linearGradient id="ledgeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5034"/><stop offset=".25" stop-color="#523349"/><stop offset="1" stop-color="{floor}"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1.3" fill="#E3DFE6" opacity=".16"/></pattern>
<filter id="b20" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="b10" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="b4" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>
<linearGradient id="mugG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="{CREAMW}"/><stop offset="1" stop-color="#E7D3B8"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bgB)"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<rect width="{W}" height="{H}" fill="url(#washP)"/>
<rect width="{W}" height="{H}" fill="url(#washB)"/>
<rect width="{W}" height="{H}" fill="url(#lamp)"/>
<g filter="url(#b4)">{boke}</g>
{body}
<ellipse cx="{pcx}" cy="{pcy}" rx="{300 * psc:.0f}" ry="{190 * psc:.0f}" fill="url(#wglow)"/>
{palette}
{ledge}
<g transform="translate({mx},{my}) scale({ms})">{_xmas_mug()}</g>
{brush_jar(jx, ledge_y)}
{brushes}
{sp}
</svg>'''


def art_bf3():
    S = [
        dict(k="watercolor", x=-24, y=122, a=-9, L=270, w=56, c="#FE00C1", seed=3, brush=("round", -150, "#FE00C1", "#2A1838")),
        dict(k="dry", x=-24, y=194, a=-3, L=252, w=38, c="#F3B243", seed=5, brush=("flat", -128, "#F3B243", "#7A4B2E")),
        dict(k="oil", x=-24, y=258, a=-5, L=222, w=34, c="#F59F84", seed=7, brush=("knife", 152, "#F59F84", "#2A1838")),
        dict(k="chalk", x=826, y=112, a=187, L=262, w=32, c="#95E7B0", seed=2, brush=("pencil", -28, "#95E7B0", "#C62F3A")),
        dict(k="spray", x=826, y=184, a=181, L=240, w=54, c="#8AD3E5", seed=4, brush=("fan", -30, "#8AD3E5", "#2A1838")),
        dict(k="marker", x=826, y=254, a=177, L=225, w=30, c="#AE61E5", seed=6, brush=("marker", -52, "#AE61E5", "#1B1B22")),
        dict(k="watercolor", x=170, y=40, a=-1, L=470, w=40, c="#8B9CFF", seed=8, op=.6),
    ]
    return bf_scene(800, 420, (400, 198, .98, -6), S, 304, (96, 314, .8), 712)


def art_bf_wide(W=1210, H=834):
    S = [
        dict(k="watercolor", x=-30, y=112, a=-5, L=560, w=58, c="#FE00C1", seed=3, brush=("round", -150, "#FE00C1", "#2A1838")),
        dict(k="dry", x=-30, y=190, a=-2, L=520, w=40, c="#F3B243", seed=5, brush=("flat", -125, "#F3B243", "#7A4B2E")),
        dict(k="oil", x=-30, y=262, a=-3, L=500, w=36, c="#F59F84", seed=7, brush=("knife", 150, "#F59F84", "#2A1838")),
        dict(k="chalk", x=1240, y=150, a=186, L=620, w=34, c="#95E7B0", seed=2, brush=("pencil", -26, "#95E7B0", "#C62F3A")),
        dict(k="spray", x=1240, y=240, a=182, L=600, w=58, c="#8AD3E5", seed=4, brush=("fan", -30, "#8AD3E5", "#2A1838")),
        dict(k="marker", x=1240, y=320, a=178, L=560, w=32, c="#AE61E5", seed=6, brush=("marker", -50, "#AE61E5", "#1B1B22")),
    ]
    return bf_scene(W, H, (330, 408, 1.08, -6), S, 524, (66, 536, .9), 596, seed=31, bokeh_n=34,
                    wall=("#4A1D8C", "#271152", "#0B0614"), floor="#10081E", diag=.22)


# ------------------------------------------------------------------ Cyber Monday: gác feed, cho đầu óc nghỉ
CM_FILL = ["#8AD3E5", "#9FE7D0", "#C9B6FF", "#F084A4", "#FFD27A", "#7FB5FF"]
CM_BAND = ("#4A55D8", "#2B7FD0", "#1F8A8A")


def _cm_card(x, y, w, h, rot, op, blur):
    """Thẻ "bảng tin" mờ đang trôi đi: avatar, hai dòng, trái tim, chấm thông báo đỏ."""
    r = h * .24
    return (f'<g transform="translate({x},{y}) rotate({rot})" opacity="{op}" filter="url(#{blur})">'
            f'<rect width="{w}" height="{h}" rx="{r:.0f}" fill="#DDE4FF" opacity=".32"/>'
            f'<rect x=".7" y=".7" width="{w - 1.4}" height="{h - 1.4}" rx="{r:.0f}" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="1.4"/>'
            f'<circle cx="{h * .5:.1f}" cy="{h * .5:.1f}" r="{h * .27:.1f}" fill="#B9C4F2" opacity=".8"/>'
            f'<rect x="{h * .92:.1f}" y="{h * .28:.1f}" width="{w * .46:.1f}" height="{h * .11:.1f}" rx="{h * .055:.1f}" fill="#fff" opacity=".65"/>'
            f'<rect x="{h * .92:.1f}" y="{h * .52:.1f}" width="{w * .32:.1f}" height="{h * .1:.1f}" rx="{h * .05:.1f}" fill="#fff" opacity=".38"/>'
            f'<path d="M0 -3 C-6 -9 -14 -2 0 8 C14 -2 6 -9 0 -3Z" transform="translate({w - h * .55:.1f},{h * .5:.1f}) scale({h / 44:.2f})" fill="#F084A4" opacity=".8"/>'
            f'<circle cx="{w - 2}" cy="2" r="{h * .13:.1f}" fill="#F0584F"/></g>')


def _cm_phone(x, y, rot=-5):
    """Điện thoại úp mặt, tựa tường; nhãn trăng khuyết = chế độ im lặng. (x,y) là giữa đáy."""
    gid = _nid("ph")
    lens = "".join(f'<circle cx="{cx}" cy="{cy}" r="5.4" fill="#0C0F22" stroke="#7983B8" stroke-width="1.2"/>' for cx, cy in [(-15, -92), (-4, -92), (-9.5, -80)])
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A5080"/><stop offset="1" stop-color="#1C2142"/></linearGradient>'
            f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<ellipse cx="2" cy="1" rx="38" ry="5" fill="#000" opacity=".32"/>'
            f'<rect x="-29" y="-106" width="58" height="106" rx="11" fill="url(#{gid})" stroke="#6C75AA" stroke-width="1.6"/>'
            f'<rect x="-23" y="-100" width="27" height="27" rx="8" fill="#2A3058" stroke="#7983B8" stroke-width="1"/>{lens}'
            f'<circle cx="0" cy="-36" r="9" fill="#9FE7D0" opacity=".9"/><circle cx="4" cy="-39" r="8" fill="#363D6C"/></g>')


def _cm_moon(cx, cy, r):
    mid, gl = _nid("mn"), _nid("mg")
    return (f'<radialGradient id="{gl}"><stop offset="0" stop-color="#FFF1C9" stop-opacity=".34"/><stop offset="1" stop-color="#FFF1C9" stop-opacity="0"/></radialGradient>'
            f'<mask id="{mid}"><rect x="{cx - r * 2}" y="{cy - r * 2}" width="{r * 4}" height="{r * 4}" fill="#000"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>'
            f'<circle cx="{cx + r * .5:.1f}" cy="{cy - r * .2:.1f}" r="{r * .86:.1f}" fill="#000"/></mask>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 3.2:.0f}" fill="url(#{gl})"/>'
            f'<rect x="{cx - r * 2}" y="{cy - r * 2}" width="{r * 4}" height="{r * 4}" fill="#FFF1C9" mask="url(#{mid})"/>')


def _cm_plant(x, y):
    out = f'<ellipse cx="{x}" cy="{y + 1}" rx="26" ry="4.5" fill="#000" opacity=".3"/>'
    for ang, c in [(-62, "#4DA37A"), (-34, "#6BC794"), (-8, "#95E7B0"), (18, "#6BC794"), (44, "#4DA37A"), (66, "#7BD6A2")]:
        out += f'<ellipse cx="0" cy="-22" rx="8" ry="22" transform="translate({x},{y - 38}) rotate({ang})" fill="{c}"/>'
    gid = _nid("pt")
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E7A57F"/><stop offset="1" stop-color="#9B5A3A"/></linearGradient>'
            + out + f'<path d="M{x - 20} {y - 38} L{x + 20} {y - 38} L{x + 15} {y} L{x - 15} {y}Z" fill="url(#{gid})"/>'
            f'<rect x="{x - 23}" y="{y - 45}" width="46" height="9" rx="3" fill="#F0B895"/>')


def _cm_ipad(w, h):
    """iPad nằm ngang đang tô dở mandala; gốc (0,0) ở góc trên trái."""
    cx, cy, R = w / 2, h / 2 - 2, min(w, h) * .335
    ring_a = "".join(
        f'<ellipse cx="0" cy="{-R * .5:.1f}" rx="{R * .17:.1f}" ry="{R * .4:.1f}" transform="translate({cx:.1f},{cy:.1f}) rotate({k * 30})" '
        f'fill="{CM_FILL[k % 6] if k in (0, 1, 2, 3, 4, 11) else "none"}" fill-opacity=".92" stroke="#6E6A86" stroke-width="1.5"/>' for k in range(12))
    ring_b = "".join(
        f'<ellipse cx="0" cy="{-R * .9:.1f}" rx="{R * .1:.1f}" ry="{R * .22:.1f}" transform="translate({cx:.1f},{cy:.1f}) rotate({k * 30 + 15})" '
        f'fill="{CM_FILL[(k + 3) % 6] if k in (0, 1, 2, 3, 10, 11) else "none"}" fill-opacity=".9" stroke="#6E6A86" stroke-width="1.4"/>' for k in range(12))
    dots = "".join(f'<circle cx="{w / 2 - 30 + i * 15:.0f}" cy="{h - 26:.0f}" r="4.6" fill="{c}"/>' for i, c in enumerate(CM_FILL[:5]))
    return (f'<rect x="5" y="9" width="{w}" height="{h}" rx="20" fill="#000" opacity=".3"/>'
            f'<rect width="{w}" height="{h}" rx="20" fill="#202754" stroke="#3E4A8E" stroke-width="2"/>'
            f'<circle cx="{w / 2}" cy="6.5" r="2.2" fill="#0B0F25"/>'
            f'<rect x="12" y="12" width="{w - 24}" height="{h - 24}" rx="10" fill="#FFF8EC"/>'
            f'{ring_b}{ring_a}'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R * .2:.1f}" fill="none" stroke="#6E6A86" stroke-width="1.5"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R * .12:.1f}" fill="#FFD27A"/>{dots}'
            f'<rect x="{w / 2 - 44}" y="{h - 2}" width="88" height="11" rx="5" fill="#161B40"/>')


def cm_scene(W, H, ledge_y, ipad, moon, phone_x, mug_at, plant_x, jar_x, cards, pencil, ribbons, seed=41, wall=("#2A3F86", "#1E3070", "#16245A"), floor="#0B1430"):
    """Cảnh Cyber Monday: đêm xanh chàm, bảng tin mờ trôi đi, điện thoại úp mặt, iPad đang tô mandala dở."""
    rnd = random.Random(seed)
    iw, ih, icx, icy = ipad
    ipad_g = f'<g transform="translate({icx - iw / 2:.0f},{icy - ih / 2:.0f}) rotate(-2 {iw / 2:.0f} {ih:.0f})">{_cm_ipad(iw, ih)}</g>'
    body = ""
    for kind, x, y, a, L, w, c, sd, op in ribbons:
        body += stroke_svg(kind, x, y, a, L, w, c, sd, op)[0]
    cs = "".join(_cm_card(*c, blur="b2" if c[5] >= .36 else "b4") for c in cards)
    sp = "".join(sparkle(rnd.uniform(30, W - 30), rnd.uniform(24, ledge_y - 90), rnd.uniform(5, 10), rnd.choice(["#fff", "#CFF5FF", "#C9B6FF", "#FFF1C9"]), .85) for _ in range(10))
    stars = "".join(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(10, ledge_y - 120):.0f}" r="{rnd.uniform(.9, 1.8):.1f}" fill="#fff" opacity="{rnd.uniform(.25, .7):.2f}"/>' for _ in range(34))
    mx, my, ms = mug_at
    mx, my = mx - 372 * ms, my - 324 * ms
    mug = _xmas_mug().replace(XRED, "#8AD3E5").replace(GOLD, "#C9B6FF")
    px, py, tang = pencil
    return f'''<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">
<defs>
<linearGradient id="bgC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall[0]}"/><stop offset=".5" stop-color="{wall[1]}"/><stop offset="1" stop-color="{wall[2]}"/></linearGradient>
<radialGradient id="washT" gradientUnits="userSpaceOnUse" cx="0" cy="{H * .55:.0f}" r="{W * .6:.0f}"><stop offset="0" stop-color="#2BD9C0" stop-opacity=".2"/><stop offset="1" stop-color="#2BD9C0" stop-opacity="0"/></radialGradient>
<radialGradient id="washL" gradientUnits="userSpaceOnUse" cx="{W}" cy="0" r="{W * .7:.0f}"><stop offset="0" stop-color="#9B8CFF" stop-opacity=".3"/><stop offset="1" stop-color="#9B8CFF" stop-opacity="0"/></radialGradient>
<radialGradient id="lampC" gradientUnits="userSpaceOnUse" cx="{icx}" cy="{icy}" r="{iw * .85:.0f}"><stop offset="0" stop-color="#FFB45A" stop-opacity=".26"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>
<linearGradient id="ledgeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5034"/><stop offset=".25" stop-color="#4A3550"/><stop offset="1" stop-color="{floor}"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1.3" fill="#E3E8F6" opacity=".15"/></pattern>
<filter id="b10" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="b4" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>
<linearGradient id="mugG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="{CREAMW}"/><stop offset="1" stop-color="#E7D3B8"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bgC)"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<rect width="{W}" height="{H}" fill="url(#washT)"/>
<rect width="{W}" height="{H}" fill="url(#washL)"/>
{stars}
{_cm_moon(*moon)}
{body}
{cs}
<rect width="{W}" height="{H}" fill="url(#lampC)"/>
{ipad_g}
<rect x="0" y="{ledge_y}" width="{W}" height="{H - ledge_y}" fill="url(#ledgeG)"/>
<rect x="0" y="{ledge_y}" width="{W}" height="3" fill="#FFD9A0" opacity=".3"/>
{_cm_phone(phone_x, ledge_y)}
<g transform="translate({mx},{my}) scale({ms})">{mug}</g>
{_cm_plant(plant_x, ledge_y) if plant_x else ""}
{brush_jar(jar_x, ledge_y)}
{brush_svg("pencil", px, py, tang, "#F084A4", "#2A3F86")}
{sp}
</svg>'''


def art_cm():
    cards = [(22, 150, 138, 44, -8, .55), (96, 100, 124, 38, -11, .4), (150, 56, 112, 34, -9, .3)]
    ribbons = [("watercolor", -24, 96, -3, 470, 40, "#2FC9B8", 3, .42), ("watercolor", 330, 70, -2, 520, 34, "#8B7CFF", 6, .4)]
    return cm_scene(800, 420, 304, (330, 232, 400, 186), (632, 76, 30), 70, (150, 314, .8), 640, 722, cards, (419, 216, -35), ribbons)


def art_cm_wide(W=1210, H=834):
    cards = [(14, 318, 130, 44, -8, .55), (70, 252, 142, 46, -11, .42), (24, 186, 128, 38, -7, .32), (150, 128, 112, 34, -10, .26)]
    ribbons = [("watercolor", -30, 120, -3, 640, 54, "#2FC9B8", 3, .4), ("watercolor", 220, 70, -2, 760, 40, "#8B7CFF", 6, .38),
               ("dry", -30, 190, -2, 520, 38, "#CFE6FF", 5, .5)]
    return cm_scene(W, H, 524, (380, 270, 372, 372), (500, 110, 34), 64, (130, 536, .9), 0, 584, cards, (395, 411, -35), ribbons, seed=47,
                    wall=("#2A3F86", "#1A2A66", "#0C1538"), floor="#0A1128")


def cm_brush_svg():
    inner = brush_svg("round", 8, 108, -52, "#2BB3A6", "#1B2A63")
    return (f'<svg class="bfbrush" viewBox="0 0 120 120" aria-hidden="true"><g transform="translate(8 108) scale(.5) translate(-8 -108)">{inner}</g></svg>')


def cm_headline():
    """Tiêu đề Cyber Monday: dòng 2 hiện ra khi cọ quét qua; cả hai dòng chữ trắng, dòng 2 trên nét cọ xanh chàm - lam - ngọc."""
    return ('<div class="h1"><span class="l1">Pause the scroll,</span><br>'
            f'<span class="l2"><span class="rv"><span class="bfw">{bf_band_svg(8, CM_BAND, "#D6F3FF", "#12306B", ("#2BB3A6", "#2B7FD0", "#4A55D8"))}<span class="bft">rest your mind.</span></span></span>{cm_brush_svg()}</span></div>')


def bf_band_svg(seed=5, stops=("#6D32D9", "#A736C9", "#D6268F"), hi="#E9D5FF", lo="#3B1470", fray=("#E0289A", "#B43AD6", "#7B3FE4")):
    """Dải cọ tím - hồng đậm nền chữ "Black Friday." (đầu đuôi xơ như cọ khô)."""
    rnd = random.Random(seed)
    fid, gid = _nid("fb"), _nid("gb")
    ridges = "".join(
        f'<path d="M{rnd.uniform(8, 28):.0f} {y} L{rnd.uniform(262, 288):.0f} {y + rnd.uniform(-1.6, 1.6):.1f}" stroke="{c}" stroke-width="1.7" stroke-linecap="round" opacity=".38" fill="none"/>'
        for y, c in zip([20, 29, 38, 47, 56], [hi, lo, hi, lo, hi]))
    frays = "".join(
        f'<path d="M{x0:.0f} {16 + i * 6.4:.1f} L{x0 + rnd.uniform(16, 36):.0f} {16 + i * 6.4 + rnd.uniform(-1.5, 1.5):.1f}" stroke="{rnd.choice(fray)}" stroke-width="2.3" stroke-linecap="round" opacity="{rnd.uniform(.55, .9):.2f}" fill="none"/>'
        for i, x0 in enumerate(rnd.uniform(246, 272) for _ in range(7)))
    return (f'<svg class="bfband" viewBox="0 0 300 76" preserveAspectRatio="none" aria-hidden="true"><defs>'
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{stops[0]}"/><stop offset=".6" stop-color="{stops[1]}"/><stop offset="1" stop-color="{stops[2]}"/></linearGradient>'
            f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="-10" y="-10" width="330" height="96"><feTurbulence type="fractalNoise" baseFrequency="0.035 0.08" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<g filter="url(#{fid})"><path d="M12 40 Q150 34 288 39" stroke="url(#{gid})" stroke-width="54" stroke-linecap="round" fill="none"/>{ridges}{frays}</g></svg>')


def bf_brush_svg():
    inner = brush_svg("flat", 8, 108, -52, "#D6268F", "#1B1B22")
    return (f'<svg class="bfbrush" viewBox="0 0 120 120" aria-hidden="true"><g transform="translate(8 108) scale(.5) translate(-8 -108)">{inner}</g></svg>')


def bf_headline():
    """Dòng 2 hiện ra khi cọ quét qua; cả dòng chữ trắng, "Black Friday." nằm trên nét cọ tím - hồng."""
    return ('<div class="h1"><span class="l1">Add more color,</span><br>'
            f'<span class="l2"><span class="rv">to your <span class="bfw">{bf_band_svg()}<span class="bft">Black Friday.</span></span></span>{bf_brush_svg()}</span></div>')


def _ic(inner, sw="1.6"):
    return (f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


IC_PALETTE = _ic('<path d="M12 3.2a8.8 8.8 0 1 0 0 17.6c1.2 0 1.9-1 1.6-2-.3-1.1.5-2.2 1.6-2.2H17a3.8 3.8 0 0 0 3.8-3.8C20.8 7 16.9 3.2 12 3.2Z"/>'
                 '<circle cx="7.6" cy="11.2" r="1.1"/><circle cx="10.4" cy="7.6" r="1.1"/><circle cx="14.8" cy="7.8" r="1.1"/>')
IC_SPARK = _ic('<rect x="3.2" y="4.2" width="17.6" height="15.6" rx="3.2"/><circle cx="9" cy="9.6" r="1.7"/><path d="M3.6 17l5-4.4 3.6 3.2 3-2.6 5.2 4.4"/>')
IC_LEAF = _ic('<path d="M5 19.2C4.6 10.6 9.6 5 19.4 4.6c.4 9.6-5 14.8-14.4 14.6Z"/><path d="M5 19.2c2.6-4.2 5.6-7 9.4-9"/>')
IC_GIFT = _ic('<rect x="3.5" y="8.6" width="17" height="4" rx="1.2"/><path d="M5 12.6V20h14v-7.4M12 8.6V20"/>'
              '<path d="M12 8.6C10.6 5 7 4.6 7.2 6.8c.2 1.8 3 1.8 4.8 1.8Zm0 0c1.4-3.6 5-4 4.8-1.8-.2 1.8-3 1.8-4.8 1.8Z"/>', "1.8")
IC_HOLLY = (f'<svg viewBox="0 0 28 22" width="30" height="24"><path d="M14 12C10 3 3 4 2 6c1 4 6 7 12 6Z" fill="{GOLD_L}"/>'
            f'<path d="M14 12c4-9 11-8 12-6-1 4-6 7-12 6Z" fill="{GOLD}"/>'
            f'<circle cx="11" cy="14" r="3.6" fill="{XRED_L}"/><circle cx="17.4" cy="14.4" r="3.6" fill="{XRED_L}"/><circle cx="14.2" cy="18" r="3.6" fill="{XRED}"/></svg>')

BENEFITS = [
    (IC_PALETTE, "Every brush and palette - all unlocked"),
    (IC_SPARK, "Fresh art daily and originals by local artists"),
    (IC_LEAF, "Mindful coloring, uninterrupted calm"),
]
QUOTE = "I’m not a professional artist, but Artasy makes me feel like one. Everything flows smoothly, love it!"
AUTHOR = "Kylie Sullivan"

MONTH = dict(name="Normal", price="$12.99/month", cta="Start My Calm", terms="Auto-renew for $12.99/month until canceled")

CSS_COMMON = f"""
@font-face{{font-family:'Petrona';src:url('{FONT_DIR}/petrona/Petrona%5Bwght%5D.ttf');font-weight:100 900;}}
@font-face{{font-family:'Manrope';src:url('{FONT_DIR}/manrope/Manrope%5Bwght%5D.ttf');font-weight:200 800;}}
@font-face{{font-family:'Anton';src:url('{FONT_DIR}/anton/Anton-Regular.ttf');font-weight:400;}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#000;-webkit-font-smoothing:antialiased}}
.screen{{position:relative;overflow:hidden;font-family:'Manrope',sans-serif;color:var(--ink);background:var(--bg)}}
.screen.P{{width:834px;height:1210px}}
.screen.L{{width:1210px;height:834px}}
"""

# ------------------------------------------------------------------ bố cục paywall hiện tại của AA (dùng chung Giáng sinh + Black Friday)
def seal_svg(fill="#1E5A40", check="#fff", size=26):
    pts = []
    for i in range(96):
        t = i * 2 * math.pi / 96
        r = 9.6 + 1.1 * math.cos(8 * t)
        pts.append(f"{12 + r * math.cos(t):.2f} {12 + r * math.sin(t):.2f}")
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}"><path d="M{" L".join(pts)}Z" fill="{fill}"/>'
            f'<path d="M7.6 12.4l3 3 5.8-6.2" stroke="{check}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def laurel_svg(color="#CDBB95", flip=False):
    leaves = [(9, 32, -40), (15, 30, 40), (7, 25, -45), (14, 23, 40), (6.5, 18, -48), (13.5, 16, 40), (8, 11, -50), (13, 9, 40), (10.5, 4.5, -62)]
    body = f'<path d="M13 38 Q5 22 12 2" stroke="{color}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    for x, y, a in leaves:
        body += f'<ellipse cx="{x}" cy="{y}" rx="2.3" ry="5" transform="rotate({a} {x} {y})" fill="{color}"/>'
    tf = ' transform="translate(24 0) scale(-1 1)"' if flip else ""
    return f'<svg viewBox="0 0 24 40" width="22" height="36"><g{tf}>{body}</g></svg>'


IC_BACK = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>')
IC_COIN = ('<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.8"/>'
           '<circle cx="12" cy="12" r="5.2" fill="currentColor"/></svg>')
STAR = '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 0 Q13.4 10.6 24 12 Q13.4 13.4 12 24 Q10.6 13.4 0 12 Q10.6 10.6 12 0Z" fill="currentColor"/></svg>'
CHK = ('<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" '
       'stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
YPOS = [(3, -8, 15), (96, -9, 19), (101, 46, 13), (93, 103, 17), (58, 106, 12), (20, 104, 18), (-2, 52, 13)]
MPOS = [(4, -14, 13), (97, -16, 17), (101, 58, 13), (90, 112, 15), (44, 114, 12), (-1, 76, 13)]
CPOS = [(7, 22, 13), (93, 70, 15), (86, 14, 10), (15, 74, 9)]
GOLDS = ["#E9B949", "#F6C95A", "#F08A8F", "#F6DB92"]
GPOS = [(2, 22, 13), (98, 10, 18), (72, 100, 13), (-8, 70, 11), (46, -2, 10)]
GLITTER = ["#FFFFFF", "#FFF3B0", "#FFFFFF", "#FFE08A", "#FFFFFF"]
HAT = ('<svg class="hat" viewBox="0 0 64 56" width="62" height="54">'
       '<defs><linearGradient id="hatR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0584F"/><stop offset=".6" stop-color="#D3312F"/><stop offset="1" stop-color="#A81F26"/></linearGradient>'
       '<linearGradient id="hatW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4DDE9"/></linearGradient></defs>'
       '<path d="M7 44 C9 27 20 13 38 10 C47 8.5 54 12 56 20 C52 18 47 19 44 23 C46 31 52 38 58 44Z" fill="url(#hatR)"/>'
       '<path d="M13 40 C16 28 24 18 36 14" stroke="#FF8A80" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".55"/>'
       '<path d="M44 23 C47 31 52 38 58 44 L50 44 C47 38 44 32 40 27Z" fill="#8F1A22" opacity=".35"/>'
       '<circle cx="55" cy="22" r="7.5" fill="url(#hatW)"/><circle cx="52.5" cy="19.5" r="2.2" fill="#fff"/>'
       '<rect x="2" y="39" width="62" height="14" rx="7" fill="url(#hatW)"/>'
       '<circle cx="9" cy="46" r="5" fill="#fff"/><circle cx="21" cy="47.5" r="5.5" fill="#F7F3FA"/><circle cx="34" cy="48" r="5.5" fill="#fff"/><circle cx="47" cy="47.5" r="5.5" fill="#F7F3FA"/><circle cx="57" cy="46" r="5" fill="#fff"/>'
       '<path d="M6 52 Q32 56 58 52" stroke="#CFC6D6" stroke-width="1.4" fill="none" opacity=".7"/></svg>')
BRIGHTS = ["#F084A4", "#F3B243", "#95E7B0", "#8AD3E5", "#C9B6FF"]


def spk(pos, colors, cls=""):
    out = ""
    for i, (x, y, s) in enumerate(pos):
        out += (f'<span class="spk {cls}" style="left:{x}%;top:{y}%;width:{s}px;height:{s}px;color:{colors[i % len(colors)]};'
                f'--d:{-(i * 0.37):.2f}s">{STAR}</span>')
    return out


CSS_SHARED = f"""
.cta{{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;gap:12px;color:var(--cta-ink);letter-spacing:.005em;background:var(--cta-bg);box-shadow:var(--cta-shadow);border:0;font-family:inherit;padding:0;appearance:none}}
.legal{{text-align:center;font-weight:600}}
.cdrow{{display:flex;justify-content:center;width:100%}}
.cdpill{{position:relative;height:70px;padding:0 24px 0 20px;border-radius:37px;display:flex;align-items:center;gap:16px;
  white-space:nowrap;border:3px solid transparent;background:linear-gradient(#1B0C34,#1B0C34) padding-box,linear-gradient(90deg,{WARM}) border-box;
  box-shadow:0 12px 34px rgba(255,60,120,.4),inset 0 0 20px rgba(255,255,255,.07);color:#fff}}
.cdpill .lbl{{font-weight:800;font-size:12px;line-height:1.2;letter-spacing:.2em;text-transform:uppercase;color:#FFE3B8;text-align:left}}
.cdpill .tm{{display:flex;align-items:center;gap:8px}}
.cdpill .t{{display:flex;align-items:baseline;gap:4px;padding:3px 9px 2px;border-radius:11px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.12)}}
.cdpill b{{font-family:'Anton','Impact','Arial Narrow',sans-serif;font-weight:400;font-size:46px;line-height:1.02;letter-spacing:.03em;font-variant-numeric:tabular-nums;text-shadow:0 0 14px currentColor,0 3px 0 rgba(0,0,0,.4)}}
.cdpill u{{text-decoration:none;font:800 13px 'Manrope';color:#FFD9A8;letter-spacing:.06em}}
.cdpill .c{{font-family:'Anton','Impact',sans-serif;font-size:34px;color:#fff;opacity:.8;line-height:1}}
.plan .chk{{position:absolute;left:-19px;top:50%;margin-top:-17px;width:34px;height:34px;border-radius:50%;display:none;place-items:center}}
.plan.sel .chk{{display:grid}}
.plan .spk,.cta .spk{{position:absolute;pointer-events:none;transform:translate(-50%,-50%)}}
.plan .spk{{display:none;filter:drop-shadow(0 0 4px rgba(255,255,255,.5))}}
.plan.sel .spk{{display:block}}
.cta .spk{{filter:drop-shadow(0 0 4px rgba(255,255,255,.9))}}
"""

CSS_XMAS = """
.xmas{--bg:linear-gradient(180deg,#FFFBF5 0%,#FFF6EB 55%,#FBEEDD 100%);--ink:#2E2420;--muted:#6E5E56;--strong:#54413B;--red:#C62F3A;--green2:#2F7A55;
 --cta-ink:#fff;--cta-bg:linear-gradient(180deg,#D8414B 0%,#C62F3A 55%,#A82432 100%);--cta-shadow:0 14px 30px rgba(198,47,58,.34),inset 0 1px 0 rgba(255,255,255,.3),inset 0 0 0 2px rgba(233,185,73,.7);
 --ring-in:#FFFBF5;--ring-c1:rgba(233,185,73,.75);--ring-c2:rgba(246,201,90,1);--glow1:rgba(198,47,58,.28);--glow2:rgba(198,47,58,.42)}
.xmas .art{position:absolute;left:0;top:0;width:100%;height:400px;-webkit-mask-image:linear-gradient(#000 56%,rgba(0,0,0,0) 96%);mask-image:linear-gradient(#000 56%,rgba(0,0,0,0) 96%)}
.xmas .btn-round{position:absolute;z-index:9;top:40px;left:27px;width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.9);display:grid;place-items:center;color:var(--ink);box-shadow:0 6px 20px rgba(0,0,0,.2)}
.xmas .btn-restore{position:absolute;z-index:9;top:40px;right:27px;height:46px;padding:0 22px;border-radius:23px;background:rgba(255,255,255,.9);display:flex;align-items:center;font-weight:600;font-size:16px;color:#7C6C64;box-shadow:0 6px 20px rgba(0,0,0,.2)}
.xmas .col{position:relative;display:flex;flex-direction:column;align-items:center}
.xmas .h1{font-family:'Petrona',serif;font-weight:800;font-size:46px;line-height:1.1;text-align:center;color:var(--ink);letter-spacing:-.01em;text-shadow:0 0 10px #FFFBF5,0 0 22px #FFFBF5}
.xmas .h1 em{font-style:italic;font-weight:700;color:var(--red)}
.xmas .ben{display:grid;gap:13px}
.xmas .ben div{display:flex;align-items:center;gap:12px;font-weight:500;font-size:17.5px;color:var(--ink)}
.xmas .tst{text-align:center;max-width:540px}
.xmas .tst .nm{display:flex;align-items:center;justify-content:center;gap:12px;font-weight:700;font-size:18px;color:var(--ink)}
.xmas .tst p{margin-top:6px;font-size:14.5px;line-height:1.4;color:var(--muted)}
.xmas .plans{width:520px;display:grid;gap:18px}
.xmas .plan{position:relative;display:flex;align-items:center;justify-content:space-between;border-radius:28px;border:2px solid #DCCFC2;background:rgba(255,255,255,.78);padding:0 28px;color:var(--ink)}
.xmas .plan.sel{border:5px solid #C62F3A;padding-left:25px;padding-right:25px;background:linear-gradient(180deg,#FFF5F0,#FFE8DF);
  box-shadow:0 0 0 4px #FFFBF5,0 0 0 8px rgba(233,185,73,.8),0 18px 40px rgba(198,47,58,.3)}
.xmas .plan .chk{background:#C62F3A;box-shadow:0 0 0 4px #FFFBF5,0 8px 16px rgba(198,47,58,.45)}
.xmas .plan.sel .nm{color:#8E1F29}
.xmas .plan .nm{font-weight:700;font-size:18px}
.xmas .plan.m{height:80px}
.xmas .plan.m .pr{font-weight:700;font-size:21px}
.xmas .plan.y{height:186px;padding-top:40px}
.xmas .plan.y .pr{text-align:right;line-height:1}
.xmas .plan.y .pr .pl{display:flex;align-items:baseline;justify-content:flex-end}
.xmas .plan.y .pr .hero2{position:relative;display:inline-block}
.xmas .plan.y .pr .big{display:inline-block;font-weight:800;font-size:82px;line-height:1;letter-spacing:-.02em;color:transparent;
  background-image:radial-gradient(circle at 18% 26%,#fff 0 1.1px,transparent 1.8px),radial-gradient(circle at 74% 62%,#fff 0 1.2px,transparent 2px),radial-gradient(circle at 46% 84%,#FFF3B0 0 1px,transparent 1.7px),
    linear-gradient(108deg,transparent 38%,rgba(255,255,255,.95) 49%,transparent 60%),
    linear-gradient(172deg,#FFF6C8 0%,#FFD95A 15%,#E8A317 28%,#FFE9A0 40%,#D9831F 52%,#E2483B 70%,#B81D2B 100%);
  background-size:100% 100%,100% 100%,100% 100%,260% 100%,100% 100%;background-position:0 0,0 0,0 0,var(--sheen,62%) 0,0 0;background-repeat:no-repeat;
  -webkit-background-clip:text;background-clip:text;-webkit-text-stroke:1.2px rgba(112,30,20,.6);
  filter:drop-shadow(0 3px 0 rgba(120,22,22,.35)) drop-shadow(0 7px 10px rgba(198,47,58,.35))}
.xmas .plan.y .pr .hat{position:absolute;left:36px;top:-40px;width:76px;height:auto;transform:rotate(13deg);transform-origin:50% 90%;pointer-events:none;filter:drop-shadow(0 2px 2px rgba(80,0,0,.35))}
.xmas .plan.y .pr .spk.gs{display:block}
.xmas .plan.y .pr .unit{font-weight:700;font-size:24px;margin-left:6px}
.xmas .plan.y .pr .n1{margin-top:8px;font-weight:600;font-size:14.5px;color:var(--muted)}
.xmas .plan.y .pr .n2{margin-top:5px;font-weight:700;font-size:13px;color:var(--strong)}
.xmas .badge{position:absolute;top:-19px;left:50%;transform:translateX(-50%);height:38px;padding:0 20px 0 12px;border-radius:19px;display:flex;align-items:center;gap:7px;
 font-weight:800;font-size:15.5px;color:#FFF4E6;white-space:nowrap;background:linear-gradient(180deg,#2F7A55,#1E5A40);box-shadow:0 6px 16px rgba(30,90,64,.32),inset 0 0 0 2px #E9B949}
.xmas .cta{width:520px;height:60px;border-radius:30px;font-size:21px;font-weight:700}
.xmas .links{display:grid;gap:9px;justify-items:center;margin-top:16px}
.xmas .links div{display:flex;align-items:center;gap:8px;font-weight:600;font-size:16.5px;color:var(--green2)}
.xmas .fine{margin-top:14px;text-align:center;font-weight:500;font-size:13px;line-height:1.4;color:var(--muted);max-width:520px}
.xmas .legal{margin-top:6px;font-size:12.5px;color:var(--muted)}
/* iPad ngang: nền tràn màn hình, tờ giá kính mờ bên phải, lợi ích + review trong khung kính ở góc trái dưới */
.xmas .sheet{position:absolute;right:30px;top:50%;transform:translateY(-50%);width:540px;padding:34px 32px 20px;border-radius:36px;display:flex;flex-direction:column;align-items:center;
 background:rgba(255,251,245,.96);backdrop-filter:blur(22px);box-shadow:0 30px 80px rgba(0,0,0,.38),inset 0 0 0 1.5px rgba(255,255,255,.55)}
.xmas .sheet .h1{font-size:40px}
.xmas .sheet .plans,.xmas .sheet .cta{width:100%}
.xmas .sheet .plan.m{height:72px}
.xmas .sheet .plan.y{height:182px}
.xmas .gl-left{position:absolute;left:36px;bottom:26px;width:560px;display:flex;flex-direction:column;gap:12px;color:#FFF4E6}
.xmas .glass{background:rgba(10,36,28,.8);backdrop-filter:blur(14px);border-radius:24px;box-shadow:inset 0 0 0 1px rgba(255,244,230,.18)}
.xmas .gl-left .ben{padding:14px 24px;gap:9px}
.xmas .gl-left .ben div,.xmas .gl-left .tst .nm{color:#FFF4E6}
.xmas .gl-left .tst{max-width:none;padding:12px 24px 14px}
.xmas .gl-left .tst p{color:#E4D8C6}
"""

# Black Friday: cùng bộ khung, đổi sang nền tối, nét viền cầu vồng
CSS_BF = CSS_XMAS.replace(".xmas", ".bf") + f"""
.bf{{--bg:radial-gradient(70% 38% at 100% 0%,rgba(255,79,163,.2),transparent 70%),radial-gradient(70% 42% at 0% 62%,rgba(60,107,255,.12),transparent 70%),radial-gradient(60% 30% at 80% 100%,rgba(150,60,255,.18),transparent 70%),linear-gradient(180deg,#4A1D8C 0%,#2A1257 22%,#160A30 55%,#0A0512 100%);--ink:#FFFFFF;--muted:#D3CADF;--strong:#F4EFF9;--red:#F084A4;--green2:#C9B6FF;
 --cta-ink:#1A1224;--cta-bg:linear-gradient(90deg,#C77DF5 0%,#F084A4 50%,#F7B07E 100%);--cta-shadow:0 0 0 1px rgba(255,255,255,.2),0 14px 38px rgba(240,132,164,.45),inset 0 1px 0 rgba(255,255,255,.45);
 --ring-in:#160A30;--ring-c1:rgba(255,255,255,.35);--ring-c2:rgba(255,255,255,.8);--glow1:rgba(240,132,164,.34);--glow2:rgba(240,132,164,.56)}}
.bf .btn-round,.bf .btn-restore{{background:rgba(255,255,255,.14);backdrop-filter:blur(8px);color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.26),0 6px 20px rgba(0,0,0,.35)}}
.bf .btn-restore{{color:#EDE6F5}}
.bf .h1{{color:#fff;text-shadow:0 0 10px #1A0B33,0 0 22px #1A0B33}}
.bf .h1 .l1{{color:#fff}}
.bf .h1 .l2{{position:relative;display:inline-block;font-style:italic;font-weight:700;color:#fff}}
.bf .h1 .rv{{display:inline-block}}
.bf .h1 .bfw{{position:relative;display:inline-block;padding:0 .24em;margin:0 .04em 0 .06em;white-space:nowrap}}
.bf .h1 .bfband{{position:absolute;left:-.06em;top:.02em;width:calc(100% + .26em);height:1.1em;z-index:0}}
.bf .h1 .bft{{position:relative;z-index:1;color:#fff;font-weight:800;text-shadow:0 2px 0 rgba(40,6,70,.45)}}
.bf .h1 .bfbrush{{position:absolute;left:100%;top:58%;width:120px;height:120px;margin:-108px 0 0 -4px;pointer-events:none;overflow:visible;z-index:2}}
.bf .ben div{{color:#F5F1FA}}
.bf .tst .nm{{color:#fff}}
.bf .plan{{border:2px solid rgba(255,255,255,.22);background:rgba(255,255,255,.07);color:#fff}}
.bf .plan.sel{{border:5px solid transparent;padding-left:25px;padding-right:25px;background:linear-gradient(#3A1D5C,#3A1D5C) padding-box,linear-gradient(135deg,{WARM}) border-box;
  box-shadow:0 0 0 4px #160A30,0 0 0 8px rgba(255,255,255,.42),0 18px 44px rgba(240,132,164,.38)}}
.bf .plan .chk{{background:linear-gradient(135deg,#AE61E5,#F084A4);box-shadow:0 0 0 4px #160A30,0 8px 18px rgba(240,132,164,.5)}}
.bf .plan.sel .nm{{color:#fff}}
.bf .plan.y,.bf .plan.y.sel{{height:172px;padding:22px 28px 10px;border:0;display:grid;grid-template-columns:auto 1fr;align-items:center;align-content:center;column-gap:12px;
  background:linear-gradient(135deg,rgba(75,32,150,.55) 0%,rgba(110,42,156,.5) 55%,rgba(142,42,134,.5) 100%);box-shadow:0 14px 34px rgba(8,3,20,.5)}}
.bf .plan.y.sel{{background:linear-gradient(135deg,#4B2096 0%,#6E2A9C 55%,#8E2A86 100%);box-shadow:0 0 46px rgba(224,40,154,.42),0 18px 40px rgba(8,3,20,.55)}}
.bf .plan.y .n2.full{{grid-column:1/-1;margin-top:14px;text-align:center;font-weight:700;font-size:13px;color:var(--strong);white-space:nowrap}}
.bf .plan.y .pr .big{{font-family:'Anton','Impact','Arial Narrow',sans-serif;font-weight:400;font-size:66px;line-height:1;letter-spacing:.02em;background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#fff;-webkit-text-stroke:0;filter:none}}
.bf .plan .lf{{display:grid;gap:8px;align-content:center}}
.bf .plan .ofb{{position:absolute;top:-17px;right:20px;z-index:2;height:36px;padding:0 16px 1px;border-radius:18px;display:flex;align-items:center;transform:rotate(3deg);white-space:nowrap;font-family:'Anton','Impact','Arial Narrow',sans-serif;font-weight:400;font-size:25px;letter-spacing:.04em;color:#2A1257;background:linear-gradient(180deg,#FFF3A0 0%,#FFD400 55%,#FF9A1F 100%);box-shadow:0 8px 20px rgba(255,150,30,.45),inset 0 0 0 1.5px rgba(255,255,255,.55)}}
.bf .plan.y .pr .pre{{font-weight:700;font-size:13.5px;color:#EFE7FA;margin-bottom:3px}}
.bf .plan.y .lf .was{{display:grid;gap:1px;margin-top:6px;font-weight:600;font-size:13.5px;color:#EFE7FA}}
.bf .plan.y .pr .n1{{color:#EFE7FA}}
.bf .plan.y .lf .was s{{font-family:'Anton','Impact','Arial Narrow',sans-serif;font-weight:400;font-size:30px;letter-spacing:.02em;line-height:1.05;color:#fff;opacity:.9;text-decoration:none;position:relative}}
.bf .plan.y .lf .was s::after{{content:"";position:absolute;left:-4px;right:-4px;top:52%;height:3px;border-radius:2px;background:#F084A4;transform:rotate(-6deg)}}
.bf .links div{{color:#C9B6FF}}
.bf .sheet{{background:rgba(16,8,30,.86);box-shadow:0 30px 80px rgba(0,0,0,.55),inset 0 0 0 1.5px rgba(255,255,255,.16)}}
.bf .sheet .plan.y{{height:164px}}
.bf .glass{{background:rgba(16,8,30,.78);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)}}
.bf .gl-left .ben div,.bf .gl-left .tst .nm{{color:#F5F1FA}}
.bf .gl-left .tst p{{color:#D9D0E6}}
.bf .plan.m{{height:72px}}
.bf .plan.m,.bf .plan.m.sel{{border:0;padding:0 28px}}
.bf .plan.m{{background:rgba(255,255,255,.09)}}
.bf .plan.m.sel{{background:linear-gradient(135deg,#4B2096 0%,#6E2A9C 55%,#8E2A86 100%);box-shadow:0 0 46px rgba(224,40,154,.42),0 14px 32px rgba(8,3,20,.55)}}
.bf .plans{{gap:22px}}
.bf .plan.y .pr .pre{{margin-bottom:0}}
.bf .plan.y .pr .big{{line-height:.95}}
.bf .plan.y .pr .unit{{white-space:nowrap}}
.bf .links{{gap:6px;margin-top:12px}}
.bf .fine{{margin-top:10px}}
.bf .sheet{{padding:28px 32px 18px}}
.bf .sheet .plan.m{{height:66px}}
.bf .sheet .plan .ofb{{font-size:22px;height:32px;top:-15px}}
.bf .sheet .plan.y .lf .was s{{font-size:26px}}
.bf .sheet .plan.y .pr .big{{font-size:56px}}
.bf .sheet .plan.y .pr .unit{{font-size:21px}}
"""

CSS_CM = re.sub(r"\.xmas(?![a-z])", ".cm", CSS_XMAS) + f"""
.cm{{--bg:radial-gradient(70% 34% at 100% 0%,rgba(155,140,255,.22),transparent 70%),radial-gradient(60% 40% at 0% 60%,rgba(43,217,192,.12),transparent 70%),linear-gradient(180deg,#2A3F86 0%,#1B2A63 24%,#101C45 58%,#0A1230 100%);--ink:#FFFFFF;--muted:#CBD6F2;--strong:#EEF3FF;--red:#8AD3E5;--green2:#BFE9FF;
 --cta-ink:#0C1A3A;--cta-bg:linear-gradient(90deg,#7FD0F0 0%,#8FE3D0 55%,#B6F0B0 100%);--cta-shadow:0 0 0 1px rgba(255,255,255,.2),0 14px 38px rgba(80,210,220,.42),inset 0 1px 0 rgba(255,255,255,.5);
 --ring-in:#101C45;--ring-c1:rgba(255,255,255,.35);--ring-c2:rgba(255,255,255,.8);--glow1:rgba(80,200,220,.34);--glow2:rgba(80,200,220,.56)}}
.cm .btn-round,.cm .btn-restore{{background:rgba(255,255,255,.14);backdrop-filter:blur(8px);color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.26),0 6px 20px rgba(0,0,0,.35)}}
.cm .btn-restore{{color:#EAF1FF}}
.cm .h1{{color:#fff;text-shadow:0 0 10px #0F1A40,0 0 22px #0F1A40}}
.cm .h1 .l1{{color:#fff}}
.cm .h1 .l2{{position:relative;display:inline-block;font-style:italic;font-weight:700;color:#fff}}
.cm .h1 .rv{{display:inline-block}}
.cm .h1 .bfw{{position:relative;display:inline-block;padding:0 .24em;margin:0 .04em 0 .06em;white-space:nowrap}}
.cm .h1 .bfband{{position:absolute;left:-.06em;top:.02em;width:calc(100% + .26em);height:1.1em;z-index:0}}
.cm .h1 .bft{{position:relative;z-index:1;color:#fff;font-weight:800;text-shadow:0 2px 0 rgba(10,24,70,.45)}}
.cm .h1 .bfbrush{{position:absolute;left:100%;top:58%;width:120px;height:120px;margin:-108px 0 0 -4px;pointer-events:none;overflow:visible;z-index:2}}
.cm .ben div{{color:#F2F6FF}}
.cm .tst .nm{{color:#fff}}
.cm .plan{{border:0;background:rgba(255,255,255,.09);color:#fff;padding:0 28px}}
.cm .plan.sel{{border:0;padding:0 28px;background:linear-gradient(135deg,#1C4E9A 0%,#2468A8 55%,#1A6E7E 100%);box-shadow:0 0 46px rgba(80,200,220,.4),0 14px 32px rgba(4,8,26,.55)}}
.cm .plan .chk{{background:linear-gradient(135deg,#2E8FD0,#2BB3A6);box-shadow:0 0 0 4px #101C45,0 8px 18px rgba(43,179,166,.5)}}
.cm .plan.sel .nm{{color:#fff}}
.cm .plan.m{{height:72px}}
.cm .plans{{gap:22px}}
.cm .plan.y,.cm .plan.y.sel{{height:172px;padding:22px 28px 10px;display:grid;grid-template-columns:auto 1fr;align-items:center;align-content:center;column-gap:12px}}
.cm .plan.y:not(.sel){{background:linear-gradient(135deg,rgba(28,78,154,.5),rgba(26,110,126,.45))}}
.cm .plan.y .n2.full{{grid-column:1/-1;margin-top:14px;text-align:center;font-weight:700;font-size:13px;color:var(--strong);white-space:nowrap}}
.cm .plan .lf{{display:grid;gap:8px;align-content:center}}
.cm .plan .ofb{{position:absolute;top:-17px;right:20px;z-index:2;height:36px;padding:0 16px 1px;border-radius:18px;display:flex;align-items:center;transform:rotate(3deg);white-space:nowrap;font-family:'Manrope',sans-serif;font-weight:800;font-size:18px;letter-spacing:.01em;color:#0F1A40;background:linear-gradient(180deg,#FFF3C4 0%,#FFD98A 55%,#FFB872 100%);box-shadow:0 8px 20px rgba(255,190,100,.4),inset 0 0 0 1.5px rgba(255,255,255,.6)}}
.cm .plan.y .pr .big{{font-family:'Manrope',sans-serif;font-weight:800;font-size:58px;line-height:.95;letter-spacing:-.02em;background:none;-webkit-background-clip:border-box;background-clip:border-box;color:#fff;-webkit-text-stroke:0;filter:none}}
.cm .plan.y .pr .pre{{font-weight:700;font-size:13.5px;color:#E6EEFF;margin-bottom:0}}
.cm .plan.y .lf .was{{display:grid;gap:1px;margin-top:6px;font-weight:600;font-size:13.5px;color:#E6EEFF}}
.cm .plan.y .lf .was s{{font-family:'Manrope',sans-serif;font-weight:800;font-size:26px;letter-spacing:-.01em;line-height:1.1;color:#fff;opacity:.9;text-decoration:none;position:relative}}
.cm .plan.y .lf .was s::after{{content:"";position:absolute;left:-4px;right:-4px;top:52%;height:3px;border-radius:2px;background:#8AD3E5;transform:rotate(-6deg)}}
.cm .plan.y .pr .n1{{color:#E6EEFF}}
.cm .plan.y .pr .unit{{white-space:nowrap}}
.cm .links div{{color:#BFE9FF}}
.cm .links{{gap:6px;margin-top:12px}}
.cm .fine{{margin-top:10px}}
.cm .sheet{{padding:28px 32px 18px;background:rgba(10,18,48,.84);box-shadow:0 30px 80px rgba(0,0,0,.5),inset 0 0 0 1.5px rgba(255,255,255,.16)}}
.cm .sheet .plan.y{{height:164px}}
.cm .sheet .plan.m{{height:66px}}
.cm .sheet .plan .ofb{{font-size:16px;height:32px;top:-15px}}
.cm .sheet .plan.y .lf .was s{{font-size:22px}}
.cm .sheet .plan.y .pr .big{{font-size:50px}}
.cm .sheet .plan.y .pr .unit{{font-size:21px}}
.cm .glass{{background:rgba(10,18,48,.74);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)}}
.cm .gl-left .ben div,.cm .gl-left .tst .nm{{color:#F2F6FF}}
.cm .gl-left .tst p{{color:#D5DEF5}}
.cm .cdpill{{height:62px;padding:0 22px 0 18px;border:0;gap:14px;background:rgba(255,255,255,.10);box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),0 10px 28px rgba(4,8,26,.4)}}
.cm .cdpill .lbl{{color:#D5E2FF;font-size:11.5px}}
.cm .cdpill .t{{background:rgba(255,255,255,.06);box-shadow:none;padding:2px 8px 1px}}
.cm .cdpill b{{font-family:'Manrope',sans-serif;font-weight:800;font-size:34px;letter-spacing:0;text-shadow:none}}
.cm .cdpill u{{color:#C9D6F5}}
.cm .cdpill .c{{font-family:'Manrope',sans-serif;font-weight:800;font-size:28px;color:#fff;opacity:.55}}
"""

CSS_THEME = {"xmas": CSS_SHARED + CSS_XMAS, "bf": CSS_SHARED + CSS_BF, "cm": CSS_SHARED + CSS_CM}

THEMES = {
    "xmas": dict(
        scope="xmas", badge="Christmas Exclusive Offer",
        big="$2", note="for the first year", billed="Billed $23.99 for year one, then $55.99/year",
        cta_year="Unwrap My Christmas Gift", cta_icon=IC_GIFT,
        terms_year="Christmas offer: $23.99 for your first year, then $55.99/year. Auto-renews until canceled.",
        headline='<div class="h1">Hustle off,<br><em>cozy on.</em></div>',
        seals_p=["#1E5A40"] * 3, seals_l=["#E9B949"] * 3, seal_check_p="#fff", seal_check_l="#123228",
        laurel_p="#CDBB95", laurel_l="#E9B949", spark=GOLDS, cta_spark=["#fff"], col_top=330, gaps=(20, 18, 30, 22),
    ),
    "bf": dict(
        scope="bf", big="$1.4", note="for the first year", billed="Billed $16.99 for year one, then $55.99/year",
        cta_year="Get 70% Off Now", cta_icon="",
        terms_year="Black Friday offer: $16.99 for your first year, then $55.99/year. Auto-renews until canceled.",
        headline=bf_headline(),
        seals_p=["#F084A4", "#95E7B0", "#F3B243"], seals_l=["#F084A4", "#95E7B0", "#F3B243"], seal_check_p="#1A1224", seal_check_l="#1A1224",
        laurel_p="#F3B243", laurel_l="#F3B243", spark=BRIGHTS, cta_spark=["#fff", "#FFE9A8"], col_top=296, gaps=(16, 12, 16, 14),
        clock=("#FFD400", "#FF6A1A", "#FF2E7E"),
    ),
    "cm": dict(
        scope="cm", big="$1.4", note="for the first year", billed="Billed $16.99 for year one, then $55.99/year",
        cta_year="Claim My Reward", cta_icon="",
        terms_year="Cyber Monday offer: $16.99 for your first year, then $55.99/year. Auto-renews until canceled.",
        headline=cm_headline(),
        seals_p=["#8AD3E5", "#9FE7D0", "#C9B6FF"], seals_l=["#8AD3E5", "#9FE7D0", "#C9B6FF"], seal_check_p="#0F1A40", seal_check_l="#0F1A40",
        laurel_p="#F2D98E", laurel_l="#F2D98E", spark=["#8AD3E5", "#9FE7D0", "#C9B6FF", "#FFF1C9"], cta_spark=["#fff", "#CFF5FF"], col_top=296, gaps=(16, 12, 16, 14),
        clock=("#9FE7D0", "#8AD3E5", "#C9B6FF"),
    ),
}


def countdown_html(colors=("#FFD400", "#FF6A1A", "#FF2E7E")):
    return ('<div class="cdpill"><span class="lbl">Offer<br>ends in</span><div class="tm">'
            f'<span class="t" style="color:{colors[0]}"><b>11</b><u>h</u></span><span class="c">:</span>'
            f'<span class="t" style="color:{colors[1]}"><b>42</b><u>m</u></span><span class="c">:</span>'
            f'<span class="t" style="color:{colors[2]}"><b>08</b><u>s</u></span></div></div>')


def year_plan(theme, selected):
    T = THEMES[theme]
    on = selected == "year"
    head = f'<div class="plan y {"sel" if on else ""}" role="radio" tabindex="0" aria-checked="{"true" if on else "false"}" data-plan="year"><span class="chk">{CHK}</span>'
    if theme == "xmas":
        return (f'{head}<div class="badge">{IC_HOLLY}<span>{T["badge"]}</span></div><span class="nm">Pro Yearly</span>'
                f'<div class="pr"><div class="pl"><span class="hero2"><span class="big">{T["big"]}</span>{HAT}{spk(GPOS, GLITTER, "gs")}</span><span class="unit">/ month</span></div>'
                f'<div class="n1">{T["note"]}</div><div class="n2">{T["billed"]}</div></div>{spk(YPOS, T["spark"])}</div>')
    return (f'{head}<div class="ofb">70% OFF</div><div class="lf"><span class="nm">Pro Yearly</span><div class="was"><span>Regular price</span><s>$55.99</s></div></div>'
            f'<div class="pr"><div class="pre">only about</div><div class="pl"><span class="big">{T["big"]}</span><span class="unit">/ month</span></div>'
            f'<div class="n1">{T["note"]}</div></div><div class="n2 full">{T["billed"]}</div>{spk(YPOS, T["spark"])}</div>')


def cx_body(theme, orient, selected, interactive=False, art_suffix=""):
    """HTML bên trong màn hình paywall (đã chọn sẵn gói `selected`: 'year' | 'month')."""
    T = THEMES[theme]
    on = selected == "year"
    P = orient == "P"
    seals = T["seals_p"] if P else T["seals_l"]
    chk = T["seal_check_p"] if P else T["seal_check_l"]
    ben = '<div class="ben">' + "".join(f"<div>{seal_svg(seals[i], chk, 26)}<span>{tx}</span></div>" for i, (_, tx) in enumerate(BENEFITS)) + "</div>"
    lc = T["laurel_p"] if P else T["laurel_l"]
    tst = (f'<div class="tst"><div class="nm">{laurel_svg(lc)}<span>{AUTHOR}</span>{laurel_svg(lc, True)}</div><p>“{QUOTE}”</p></div>')
    month = (f'<div class="plan m {"" if on else "sel"}" role="radio" tabindex="0" aria-checked="{"false" if on else "true"}" data-plan="month">'
             f'<span class="chk">{CHK}</span><span class="nm">{MONTH["name"]}</span><span class="pr">{MONTH["price"]}</span>{spk(MPOS, T["spark"])}</div>')
    plans = f'<div class="plans" role="radiogroup" aria-label="Choose a plan">{month}{year_plan(theme, selected)}</div>'
    if theme in ("bf", "cm"):
        plans = f'<div class="cdrow" style="margin-bottom:16px">{countdown_html(T["clock"])}</div>{plans}'
    cta_txt = _html.escape(T["cta_year"] if on else MONTH["cta"])
    cta_icon = T["cta_icon"] if on else ""
    cta = (f'<button class="cta" type="button" data-cta><span data-ci style="{"" if cta_icon else "display:none"}">{T["cta_icon"]}</span>'
           f'<span data-ct>{cta_txt}</span>{spk(CPOS, T["cta_spark"], "cs")}</button>')
    links = (f'<div class="links"><div>{IC_COIN}<span>Not ready to subscribe? See small packs</span></div>'
             f'<div>{seal_svg("currentColor", "#fff", 22)}<span>Redeem Code</span></div></div>')
    fine = (f'<div class="fine" data-terms>{T["terms_year"] if on else MONTH["terms"]}</div>'
            '<div class="fine legal">Terms of Use<i style="font-style:normal;padding:0 8px;opacity:.6">·</i>Privacy Policy</div>')
    back = f'<div class="btn-round">{IC_BACK}</div><div class="btn-restore">Restore</div>'
    art = ({"xmas": art_christmas, "bf": art_bf3, "cm": art_cm}[theme]()) if P else ""
    art_l = "" if P else {"xmas": art_christmas_wide, "bf": art_bf_wide, "cm": art_cm_wide}[theme]()
    g1, g2, g3, g4 = T["gaps"]
    if P:
        return f'''<div class="art">{art}</div>{back}
<div class="col" style="margin-top:{T["col_top"]}px">{T["headline"]}
  <div style="margin-top:{g1}px">{ben}</div>
  <div style="margin-top:{g2}px">{tst}</div>
  <div style="margin-top:{g3}px">{plans}</div>
  <div style="margin-top:{g4}px">{cta}</div>
  {links}{fine}
</div>'''
    return f'''<div style="position:absolute;inset:0">{art_l}</div>{back}
<div class="gl-left"><div class="glass">{ben}</div><div class="glass">{tst}</div></div>
<div class="sheet">{T["headline"]}
  <div style="margin-top:20px;width:100%">{plans}</div>
  <div style="margin-top:20px;width:100%">{cta}</div>
  {links}{fine}
</div>'''


def build(theme, orient, selected):
    body = cx_body(theme, orient, selected)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS_COMMON}{CSS_THEME[theme]}</style></head>
<body><div class="screen {orient} {THEMES[theme]["scope"]}">{body}</div></body></html>'''


def main():
    OUT = pathlib.Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)
    TMP = pathlib.Path(tempfile.mkdtemp(prefix="aa_paywall_"))
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else ["xmas", "bf", "cm"]
    jobs = [(t, o, s) for t in only for o in ("P", "L") for s in ("year", "month")]
    with sync_playwright() as p:
        br = p.chromium.launch()
        for theme, orient, sel in jobs:
            name = (f"aa_paywall_{ {'xmas': 'christmas', 'bf': 'blackfriday', 'cm': 'cybermonday'}[theme] }_ipad_"
                    f"{'portrait' if orient == 'P' else 'landscape'}_{'annual' if sel == 'year' else 'monthly'}")
            html_path = TMP / f"{name}.html"
            html_path.write_text(build(theme, orient, sel), encoding="utf-8")
            W, H = (834, 1210) if orient == "P" else (1210, 834)
            pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
            pg.goto(html_path.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            over = pg.evaluate("""() => {const s=document.querySelector('.screen').getBoundingClientRect();const bad=[];
              document.querySelectorAll('.screen *').forEach(e=>{const r=e.getBoundingClientRect();
              if(r.width&&r.height&&e.closest('svg')===null&&!e.classList.contains('spk')&&!e.closest('.spk')&&(r.bottom>s.bottom+1||r.right>s.right+1||r.left<s.left-1)) bad.push(e.className+' '+Math.round(r.bottom));});
              return bad.slice(0,6);}""")
            pg.screenshot(path=str(OUT / f"{name}.png"))
            print(name, "OVERFLOW" if over else "ok", over)
            pg.close()
        br.close()


if __name__ == "__main__":
    main()
