"""Moodboard v2 — Christmas Premiere in-app event (AA).

Ba hướng mới, dựng hoàn toàn bằng SVG/CSS (không dùng tranh/ảnh của bản trước).
Chạy:  python products/AA/product-info/aso-showcase/xmas-premiere/moodboard_v2_build.py
Ra:    products/AA/Reports/creative-drafts/aa_us_inapp-event_xmas-premiere-moodboard-v2_{1920x1080,1080x1920}_<ngày>.png
"""
from __future__ import annotations

import datetime as dt
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
FONTS = ROOT / "products/AA/product-info/brand-assets/fonts"
OUT_DIR = ROOT / "products/AA/Reports/creative-drafts"
HTML = HERE / "moodboard_v2.html"
INK = "#3E3B47"


def snow(rng, n, w, h, rmin=1.5, rmax=4.5, color="#FFFFFF", op=(0.35, 0.9), clip=None):
    out = []
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        if clip and clip(x, y):
            continue
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(rmin, rmax):.1f}" '
                   f'fill="{color}" opacity="{rng.uniform(*op):.2f}"/>')
    return "".join(out)


# ---------------------------------------------------------------- A · Frost Window
def svg_frost(rng):
    win = "M470,770 V330 A330,330 0 0 1 1130,330 V770 Z"
    wipe = ("M560,300 C600,200 760,170 880,190 C1000,210 1070,300 1040,400 "
            "C1010,500 900,560 780,555 C650,550 540,470 545,390 C548,350 552,320 560,300 Z")
    line = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    # scene shapes (dùng 2 lần: bản tô màu trong vệt lau + bản nét đè lên toàn khung)
    hills = "M470,560 C600,500 720,540 820,520 C930,498 1040,530 1130,505 V770 H470 Z"
    tree1 = "M650,250 L720,360 L690,360 L745,450 L708,450 L770,560 L530,560 L592,450 L555,450 L610,360 L580,360 Z"
    tree2 = "M1010,330 L1060,420 L1038,420 L1080,500 L940,500 L982,420 L960,420 Z"
    house = "M820,520 V430 L895,370 L970,430 V520 Z"
    roof = "M805,440 L895,360 L985,440"
    door = "M880,520 V475 H910 V520"
    win_h = "M835,445 H865 V475 H835 Z"
    star = "M960,215 l10,24 26,2 -20,16 7,25 -23,-14 -23,14 7,-25 -20,-16 26,-2 Z"
    colored = (
        f'<rect x="470" y="0" width="660" height="770" fill="#2F3F6E"/>'
        f'<circle cx="760" cy="230" r="120" fill="#7A4FA8" opacity=".35"/>'
        f'<path d="{star}" fill="#F2C14E"/>'
        f'<path d="{hills}" fill="#EEF3F8"/>'
        f'<path d="{tree1}" fill="#2F6B5E"/>'
        f'<path d="{tree2}" fill="#3F7F6E"/>'
        f'<path d="{house}" fill="#C8644B"/>'
        f'<path d="{roof} L985,440 L805,440 Z" fill="#FBFAF7"/>'
        f'<path d="{win_h}" fill="#F2A541"/>'
        f'<path d="{door}" fill="#7A4FA8"/>'
        f'<circle cx="640" cy="330" r="9" fill="#F2A541"/><circle cx="700" cy="410" r="9" fill="#E8A3A8"/>'
        f'<circle cx="610" cy="480" r="9" fill="#F2C14E"/><circle cx="725" cy="505" r="9" fill="#7A4FA8"/>'
    )
    lines = (
        f'<path d="{hills}" fill="none" {line}/><path d="{tree1}" fill="none" {line}/>'
        f'<path d="{tree2}" fill="none" {line}/><path d="{house}" fill="none" {line}/>'
        f'<path d="{roof}" fill="none" {line}/><path d="{door}" fill="none" {line}/>'
        f'<path d="{win_h}" fill="none" {line}/><path d="{star}" fill="none" {line}/>'
        f'<circle cx="640" cy="330" r="9" fill="none" {line}/><circle cx="700" cy="410" r="9" fill="none" {line}/>'
        f'<circle cx="610" cy="480" r="9" fill="none" {line}/><circle cx="725" cy="505" r="9" fill="none" {line}/>'
    )
    drops = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="4" ry="7" fill="#FFFFFF" opacity=".75"/>'
        for x, y in [(600, 545), (742, 568), (905, 560), (1012, 470), (1038, 420)])
    outside = snow(rng, 140, 1600, 900, clip=lambda x, y: 440 < x < 1160 and y < 800)
    return f'''<svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">
<defs>
 <linearGradient id="a-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B34"/><stop offset="1" stop-color="#2F3F6E"/></linearGradient>
 <radialGradient id="a-glow" cx="1060" cy="720" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F2A541" stop-opacity=".75"/><stop offset=".45" stop-color="#F2A541" stop-opacity=".18"/><stop offset="1" stop-color="#F2A541" stop-opacity="0"/></radialGradient>
 <clipPath id="a-win"><path d="{win}"/></clipPath>
 <clipPath id="a-wipe"><path d="{wipe}"/></clipPath>
 <filter id="a-frost" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.35"/></filter>
 <mask id="a-mask"><rect width="1600" height="900" fill="#fff"/><path d="{wipe}" fill="#000"/></mask>
</defs>
<rect width="1600" height="900" fill="url(#a-sky)"/>
{outside}
<g clip-path="url(#a-win)">
 <rect x="470" y="0" width="660" height="770" fill="#C9D9E8"/>
 <g clip-path="url(#a-wipe)">{colored}</g>
 <g opacity=".55">{lines}</g>
 <g clip-path="url(#a-wipe)">{lines}</g>
 <g mask="url(#a-mask)"><rect x="470" y="0" width="660" height="770" fill="#EAF2F9" opacity=".55"/><rect x="470" y="0" width="660" height="770" filter="url(#a-frost)" opacity=".9"/></g>
 <path d="{wipe}" fill="none" stroke="#FFFFFF" stroke-width="10" opacity=".55"/>
 {drops}
</g>
<path d="{win}" fill="none" stroke="#F6EEDF" stroke-width="30"/>
<path d="M800,0 V770 M470,450 H1130" stroke="#F6EEDF" stroke-width="12" clip-path="url(#a-win)" opacity=".9"/>
<rect x="410" y="770" width="780" height="46" rx="8" fill="#F6EEDF"/>
<rect x="410" y="812" width="780" height="14" rx="6" fill="#D9CBB2"/>
<rect width="1600" height="900" fill="url(#a-glow)"/>
<rect x="1036" y="690" width="44" height="82" rx="6" fill="#FBFAF7"/>
<path d="M1058,640 C1074,662 1074,680 1058,690 C1042,680 1042,662 1058,640 Z" fill="#F2A541"/>
<path d="M1058,662 C1065,672 1065,682 1058,688 C1051,682 1051,672 1058,662 Z" fill="#FFE7B0"/>
<g transform="translate(540 718)"><rect width="120" height="54" rx="10" fill="#7A4FA8"/><path d="M60,0 V54 M0,27 H120" stroke="#F2C14E" stroke-width="8"/></g>
</svg>'''


# ---------------------------------------------------------------- B · Advent Doors
def svg_advent(rng):
    doors, opened, nums = [], [], list(range(2, 24))
    rng.shuffle(nums)
    open_at = {("L", 0, 1): "#E8A3A8", ("L", 2, 3): "#2F5D5A", ("R", 1, 0): "#C9A24B", ("R", 3, 2): "#8E3B6E"}
    gold_star = "M0,-16 L4,-4 16,0 4,4 0,16 -4,4 -16,0 -4,-4 Z"
    mini_star = star_path(34, 62, 24, 10)
    k = 0
    for side, x0 in (("L", 330), ("R", 950)):
        for r in range(4):
            for c in range(4):
                x, y = x0 + c * 80, 128 + r * 163
                f = open_at.get((side, r, c))
                if f:
                    cid = f"b-o{side}{r}{c}"
                    # ô mở: mảnh tranh nét, tô màu một nửa; cánh cửa hé sang phải
                    opened.append(
                        f'<rect x="{x}" y="{y}" width="68" height="150" rx="6" fill="#2A1226"/>'
                        f'<g transform="translate({x} {y})"><clipPath id="{cid}"><rect x="0" y="0" width="34" height="150"/></clipPath>'
                        f'<rect x="6" y="8" width="56" height="134" rx="4" fill="#FBFAF7"/>'
                        f'<g clip-path="url(#{cid})"><path d="{mini_star}" fill="{f}"/><circle cx="34" cy="112" r="14" fill="{f}" opacity=".7"/></g>'
                        f'<path d="{mini_star}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                        f'<circle cx="34" cy="112" r="14" fill="none" stroke="{INK}" stroke-width="3"/></g>'
                        f'<path d="M{x + 68},{y} L{x + 84},{y - 8} L{x + 84},{y + 158} L{x + 68},{y + 150} Z" fill="#E9DCC6" stroke="#C9A24B" stroke-width="2"/>')
                elif k < len(nums):
                    n = nums[k]; k += 1
                    doors.append(
                        f'<rect x="{x}" y="{y}" width="68" height="150" rx="6" fill="#EFE3CD" stroke="#C9A24B" stroke-width="2.5"/>'
                        f'<text x="{x + 34}" y="{y + 92}" text-anchor="middle" font-family="Petrona" font-style="italic" '
                        f'font-weight="600" font-size="38" fill="#8E3B6E">{n}</text>')
                else:
                    doors.append(
                        f'<rect x="{x}" y="{y}" width="68" height="150" rx="6" fill="#EFE3CD" stroke="#C9A24B" stroke-width="2.5"/>'
                        f'<path transform="translate({x + 34} {y + 75})" d="{gold_star}" fill="#C9A24B"/>')
    doors += opened
    stars = "".join(
        f'<path transform="translate({x:.0f} {y:.0f}) scale({s:.2f})" d="M0,-12 L3,-3 12,0 3,3 0,12 -3,3 -12,0 -3,-3 Z" fill="#C9A24B" opacity="{o:.2f}"/>'
        for x, y, s, o in [(rng.uniform(0, 1600), rng.uniform(0, 900), rng.uniform(.6, 1.6), rng.uniform(.4, .95)) for _ in range(60)]
        if not (290 < x < 1310 and 80 < y < 820))
    return f'''<svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">
<defs>
 <linearGradient id="b-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A1226"/><stop offset="1" stop-color="#5B2A4E"/></linearGradient>
 <radialGradient id="b-glow" cx="800" cy="440" r="380" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F2C14E" stop-opacity=".45"/><stop offset="1" stop-color="#F2C14E" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1600" height="900" fill="url(#b-bg)"/>
{stars}
<rect x="300" y="96" width="1000" height="726" rx="26" fill="#F6EEDF"/>
<rect x="314" y="110" width="972" height="698" rx="18" fill="none" stroke="#C9A24B" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
{''.join(doors)}
<rect width="1600" height="900" fill="url(#b-glow)"/>
<rect x="680" y="128" width="240" height="86" rx="8" fill="#EFE3CD" stroke="#C9A24B" stroke-width="2.5"/>
<text x="800" y="186" text-anchor="middle" font-family="Petrona" font-style="italic" font-weight="600" font-size="44" fill="#8E3B6E">24</text>
<rect x="680" y="230" width="240" height="420" rx="12" fill="#8E3B6E"/>
<rect x="694" y="244" width="212" height="392" rx="8" fill="none" stroke="#C9A24B" stroke-width="3"/>
<rect x="785" y="230" width="30" height="420" fill="#C9A24B"/>
<rect x="680" y="425" width="240" height="30" fill="#C9A24B"/>
<path d="M800,440 C740,380 700,400 712,432 C722,458 770,450 800,440 C830,450 878,458 888,432 C900,400 860,380 800,440 Z" fill="#E0B95C" stroke="#A9842F" stroke-width="3"/>
<path d="M792,446 L760,520 L782,512 L790,536 Z M808,446 L840,520 L818,512 L810,536 Z" fill="#E0B95C" stroke="#A9842F" stroke-width="3"/>
<circle cx="800" cy="440" r="16" fill="#C9A24B" stroke="#A9842F" stroke-width="3"/>
<text x="800" y="360" text-anchor="middle" font-family="Petrona" font-style="italic" font-weight="700" font-size="96" fill="#F6EEDF" opacity=".9">25</text>
<rect x="680" y="666" width="240" height="124" rx="8" fill="#EFE3CD" stroke="#C9A24B" stroke-width="2.5"/>
<text x="800" y="745" text-anchor="middle" font-family="Petrona" font-style="italic" font-weight="600" font-size="44" fill="#8E3B6E">1</text>
</svg>'''


# ---------------------------------------------------------------- C · Gingerbread Atelier
def star_path(cx, cy, R, r, n=5, rot=-90):
    import math
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rad = R if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def svg_ginger(rng):
    icing = 'fill="none" stroke="#FFF9F0" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
    dough = "#B9773F"
    edge = 'stroke="#8E5528" stroke-width="5"'

    def cookie(d, flood=None, inset=14):
        s = f'<path d="{d}" fill="{dough}" {edge}/>'
        if flood:
            s += f'<path d="{d}" fill="{flood}" transform-origin="center" opacity=".95" style="transform-box:fill-box;transform:scale(.86)"/>'
        s += f'<path d="{d}" {icing} style="transform-box:fill-box;transform-origin:center;transform:scale(.86)"/>'
        return s

    house = "M640,640 V420 L800,290 L960,420 V640 Z"
    star1 = star_path(1170, 300, 120, 52)
    tree = "M370,170 L470,330 L430,330 L500,450 L240,450 L310,330 L270,330 Z"
    mitten = ("M1120,520 C1120,470 1170,450 1200,470 L1210,560 C1240,520 1290,530 1285,575 "
              "C1280,620 1250,680 1240,720 H1130 C1120,660 1120,600 1120,520 Z")
    heart = "M420,600 C420,560 470,545 495,580 C520,545 570,560 570,600 C570,650 495,700 495,700 C495,700 420,650 420,600 Z"
    # house: nửa tô kem màu, nửa còn viền (DNA nét → màu)
    house_half = (f'<clipPath id="c-half"><rect x="640" y="280" width="160" height="370"/></clipPath>'
                  f'<path d="{house}" fill="{dough}" {edge}/>'
                  f'<g clip-path="url(#c-half)"><path d="M660,630 V430 L800,316 L940,430 V630 Z" fill="#C9A7EB"/>'
                  f'<rect x="690" y="470" width="60" height="60" rx="6" fill="#F2C14E"/></g>'
                  f'<path d="M660,630 V430 L800,316 L940,430 V630 Z" {icing}/>'
                  f'<rect x="690" y="470" width="60" height="60" rx="6" {icing}/>'
                  f'<rect x="850" y="470" width="60" height="60" rx="6" {icing}/>'
                  f'<path d="M770,630 V560 Q800,535 830,560 V630" {icing}/>'
                  f'<path d="M700,430 Q720,445 740,430 Q760,445 780,430 Q800,445 820,430 Q840,445 860,430 Q880,445 900,430" {icing}/>')
    bowls = ""
    for i, (cx, col) in enumerate([(1000, "#F3B6C4"), (1090, "#A9D8C8"), (1180, "#C9A7EB"), (1270, "#FFF9F0")]):
        cy = 805 - (i % 2) * 18
        bowls += (f'<ellipse cx="{cx}" cy="{cy + 10}" rx="44" ry="18" fill="#5A3A2A" opacity=".35"/>'
                  f'<ellipse cx="{cx}" cy="{cy}" rx="42" ry="22" fill="#FBFAF7"/>'
                  f'<ellipse cx="{cx}" cy="{cy - 3}" rx="33" ry="14" fill="{col}"/>')
    sprinkle_cols = ["#F3B6C4", "#A9D8C8", "#C9A7EB", "#FFF9F0", "#F2C14E"]
    sprinkles = "".join(
        f'<rect x="{x:.0f}" y="{y:.0f}" width="14" height="5" rx="2.5" fill="{rng.choice(sprinkle_cols)}" '
        f'transform="rotate({rng.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>'
        for x, y in [(rng.uniform(0, 1600), rng.uniform(0, 900)) for _ in range(170)]
        if not (600 < x < 1000 and 270 < y < 660))
    grain = "".join(
        f'<path d="M0,{y} C400,{y + rng.uniform(-18, 18):.0f} 1000,{y + rng.uniform(-18, 18):.0f} 1600,{y + rng.uniform(-10, 10):.0f}" '
        f'stroke="#E3B27A" stroke-width="{rng.uniform(1.5, 4):.1f}" fill="none" opacity="{rng.uniform(.12, .3):.2f}"/>'
        for y in range(30, 900, 46))
    return f'''<svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="c-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98E57"/><stop offset="1" stop-color="#9C6233"/></linearGradient>
<radialGradient id="c-vig" cx="50%" cy="45%" r="70%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3A2214" stop-opacity=".45"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#c-bg)"/>{grain}
<g transform="rotate(-4 800 450)"><rect x="560" y="230" width="480" height="470" rx="6" fill="#FFF9F0" opacity=".9"/>
<rect x="580" y="250" width="440" height="430" fill="none" stroke="#E3D3BC" stroke-width="2"/></g>
{sprinkles}
{cookie(tree, "#A9D8C8")}
{cookie(star1)}
{cookie(heart, "#F3B6C4")}
{cookie(mitten)}
<circle cx="1420" cy="560" r="78" fill="{dough}" {edge}/><circle cx="1420" cy="560" r="60" {icing}/>
<path d="M1370,560 Q1395,535 1420,560 T1470,560" {icing}/>
<circle cx="180" cy="700" r="70" fill="{dough}" {edge}/><circle cx="180" cy="700" r="55" fill="#C9A7EB"/><circle cx="180" cy="700" r="55" {icing}/>
{house_half}
<g transform="rotate(-28 1330 270)"><path d="M1260,240 L1440,250 L1440,300 L1260,310 Z" fill="#FBFAF7" stroke="#E3D3BC" stroke-width="3"/>
<path d="M1440,262 L1478,275 L1440,288 Z" fill="#C9A7EB"/><path d="M1230,245 Q1250,275 1230,305 L1262,310 L1262,240 Z" fill="#E8DCEF"/></g>
{bowls}
<rect width="1600" height="900" fill="url(#c-vig)"/>
</svg>'''


# ---------------------------------------------------------------- board
DIRECTIONS = [
    ("A", "Frost Window", "Ô kính sương",
     "Ô cửa phủ sương giá; một vệt lau tay hé lộ góc tranh đã tô, phần còn lại vẫn là nét đen mờ sau kính. Nến hắt ấm từ bậu cửa.",
     "sương giá · vệt lau hé lộ · nến hắt ấm · đêm xanh lam",
     [("#1B2442", "Midnight"), ("#2F3F6E", "Dusk"), ("#DCE8F2", "Frost"), ("#F2A541", "Candle"), ("#7A4FA8", "Plum"), ("#FBFAF7", "Snow")],
     svg_frost),
    ("B", "Advent Doors", "Lịch đếm ngược",
     "Tủ lịch nhiều ô cửa nhỏ; vài ô mở hé mảnh tranh đã tô, ô lớn giữa thắt nơ vàng còn đóng — đúng tinh thần “sắp ra mắt”.",
     "đếm ngược · cửa hé · nơ vàng · nhung mận",
     [("#2A1226", "Plum night"), ("#8E3B6E", "Mulberry"), ("#C9A24B", "Antique gold"), ("#F6EEDF", "Cream"), ("#2F5D5A", "Spruce"), ("#E8A3A8", "Rose")],
     svg_advent),
    ("C", "Gingerbread Atelier", "Xưởng bánh gừng",
     "Bánh gừng viền kem trắng như tranh nét chờ tô; vài chiếc đã phủ kem màu, chiếc nhà giữa mới tô một nửa. Chén kem xếp như bảng màu.",
     "viền kem = nét tranh · chén kem = bảng màu · cốm rắc · gỗ ấm",
     [("#5A3A2A", "Cocoa"), ("#B9773F", "Ginger"), ("#FFF9F0", "Icing"), ("#F3B6C4", "Sugar pink"), ("#A9D8C8", "Mint"), ("#C9A7EB", "Lilac")],
     svg_ginger),
]


def frame_schema(w, h, label):
    """Khung bố cục: vùng chủ thể + dải đáy store đặt badge/tên event."""
    band = 0.26
    return (f'<div class="fr" style="aspect-ratio:{w}/{h}"><div class="fr-sub">chủ thể<br><small>hé lộ ≤ 1/3</small></div>'
            f'<div class="fr-band" style="height:{band * 100:.0f}%">badge + tên event<br><small>(store hiển thị)</small></div>'
            f'<span class="fr-lb">{label}</span></div>')


def build_html(rng):
    cards = []
    for key, name, vi, story, kw, pal, fn in DIRECTIONS:
        chips = "".join(f'<div class="chip"><i style="background:{c}"></i><b>{c}</b><span>{n}</span></div>' for c, n in pal)
        cards.append(f'''<article class="dir"><div class="viz">{fn(rng)}<span class="tag">{key}</span></div>
<div class="txt"><h3>{name} <em>· {vi}</em></h3><p>{story}</p><div class="kw">{kw}</div><div class="pal">{chips}</div></div></article>''')
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Christmas Premiere Moodboard v2</title><style>
@font-face{{font-family:Petrona;src:url("{(FONTS / 'petrona/Petrona[wght].ttf').as_uri()}") format("truetype");font-weight:100 900}}
@font-face{{font-family:Manrope;src:url("{(FONTS / 'manrope/Manrope[wght].ttf').as_uri()}") format("truetype");font-weight:200 800}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100vw;height:100vh;overflow:hidden}}
body{{background:#F4EFE8;color:{INK};font-family:Manrope,sans-serif;padding:48px 56px;display:grid;gap:22px;
 grid-template-rows:auto 1fr auto;
 background-image:radial-gradient(#E4DACB 1.4px,transparent 1.6px);background-size:26px 26px}}
header{{display:grid;grid-template-columns:auto 1fr;gap:56px;align-items:end}}
.eyebrow{{font-weight:700;letter-spacing:.22em;font-size:14px;color:#8E3B6E;text-transform:uppercase}}
h1{{font-family:Petrona;font-weight:600;font-size:60px;line-height:1}}
h1 em{{color:#7A4FA8;font-weight:500}}
.intro{{font-size:17px;line-height:1.5;max-width:860px;color:#5A5664}}
.intro b{{color:{INK}}}
.dirs{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;min-height:0}}
.dir{{background:#FFFDF9;border-radius:22px;overflow:hidden;box-shadow:0 8px 28px rgba(62,59,71,.10);display:flex;flex-direction:column;min-height:0}}
.viz{{position:relative;aspect-ratio:16/9;flex:none}} .viz svg{{width:100%;height:100%;display:block}}
.tag{{position:absolute;top:14px;left:14px;width:34px;height:34px;border-radius:50%;background:#FFFDF9;font-weight:800;display:grid;place-items:center;font-size:15px}}
.txt{{padding:16px 22px 18px;display:flex;flex-direction:column;gap:9px;min-height:0}}
h3{{font-family:Petrona;font-weight:600;font-size:28px}} h3 em{{font-weight:400;color:#8A8594;font-size:22px}}
.txt p{{font-size:15px;line-height:1.45}}
.kw{{font-size:13px;color:#8E3B6E;font-weight:600}}
.pal{{display:grid;grid-template-columns:repeat(6,1fr);gap:7px;margin-top:2px}}
.chip i{{display:block;height:40px;border-radius:9px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}}
.chip b{{display:block;font-size:11px;margin-top:5px}} .chip span{{font-size:11px;color:#8A8594}}
.foot{{display:grid;grid-template-columns:1.25fr 1fr 1.15fr;gap:26px}}
.box{{background:#FFFDF9;border-radius:22px;padding:20px 24px;box-shadow:0 8px 28px rgba(62,59,71,.08)}}
.box h4{{font-family:Petrona;font-weight:600;font-size:23px;margin-bottom:10px}}
.box li{{list-style:none;font-size:14.5px;line-height:1.45;padding-left:18px;position:relative;margin-bottom:5px}}
.box li:before{{content:"✦";position:absolute;left:0;color:#7A4FA8;font-size:11px;top:3px}}
.frames{{display:flex;gap:18px;align-items:flex-end;height:150px}}
.fr{{position:relative;height:100%;border-radius:10px;background:#E9E2F2;overflow:hidden;display:grid;place-items:center}}
.fr-sub{{font-size:12px;font-weight:700;text-align:center;color:#7A4FA8;margin-bottom:30%}} .fr small{{font-weight:500;color:#8A8594}}
.fr-band{{position:absolute;left:0;right:0;bottom:0;background:repeating-linear-gradient(135deg,#D6CBE5 0 6px,#E0D7EC 6px 12px);font-size:10.5px;text-align:center;display:grid;place-items:center;line-height:1.2;color:#5A5664}}
.fr-lb{{position:absolute;top:6px;left:8px;font-size:10.5px;font-weight:700}}
.note{{font-size:13px;color:#5A5664;margin-top:10px;line-height:1.4}}
.type{{display:flex;gap:28px;align-items:baseline;margin-bottom:10px}}
.type .h{{font-family:Petrona;font-style:italic;font-size:40px;font-weight:600}} .type .b{{font-size:22px;font-weight:700}}
.type small{{display:block;font-size:11px;color:#8A8594;font-style:normal;font-weight:500;font-family:Manrope}}
.avoid li:before{{content:"✕";color:#B0505A}}
@media (orientation:portrait){{
 body{{padding:44px 40px;gap:20px}}
 header{{grid-template-columns:1fr;gap:12px}} h1{{font-size:56px}} .intro{{font-size:16px}}
 .dirs{{grid-template-columns:1fr;gap:18px}}
 .dir{{flex-direction:row}} .viz{{width:46%;aspect-ratio:auto;height:100%}}
 .txt{{flex:1;padding:16px 20px;gap:8px}} h3{{font-size:25px}} h3 em{{font-size:19px}} .txt p{{font-size:14px}}
 .chip i{{height:30px}} .chip span{{display:none}} .chip b{{font-size:10px}}
 .foot{{grid-template-columns:1fr 1fr;gap:18px}} .foot .box:first-child{{grid-column:1/-1}}
 .box{{padding:16px 20px}} .box li{{font-size:13.5px}} .frames{{height:140px}} .type .h{{font-size:32px}} .type .b{{font-size:18px}}
}}
</style></head><body>
<header><div><div class="eyebrow">Premiere · In-App Event · Artasy</div><h1>Christmas Premiere<br><em>Moodboard mới</em></h1></div>
<p class="intro">Ba hướng làm lại từ đầu — không dùng lại hướng, bảng màu hay tranh của bản trước. Ý chung: <b>premiere là lời hé lộ</b>, nên ảnh chỉ cho thấy <b>một phần tranh đã tô</b>, phần còn lại vẫn là nét chờ tô. Hai khổ: <b>Event card 1920×1080</b> và <b>Event details 1080×1920</b>.</p></header>
<section class="dirs">{''.join(cards)}</section>
<section class="foot">
<div class="box"><h4>Sợi chỉ chung — DNA Artasy</h4><ul>
<li><b>Nét đen → màu</b> trong cùng một khung: luôn có phần đã tô cạnh phần còn nét.</li>
<li><b>Hé lộ vừa đủ</b> (khoảng 1/3 chủ thể) — giữ tò mò cho ngày event mở.</li>
<li><b>Ấm và đậm</b>: một nguồn sáng ấm (nến / ánh vàng), không phủ pastel nhạt cả khung.</li>
<li>Tím Artasy chỉ làm <b>điểm nhấn nhỏ</b> (nơ, cửa, kem tím), không làm nền.</li></ul></div>
<div class="box"><h4>Khung 2 khổ</h4><div class="frames">{frame_schema(1920, 1080, "1920×1080")}{frame_schema(1080, 1920, "1080×1920")}</div>
<p class="note">Chủ thể đặt ở 2/3 trên; dải đáy để trống cho badge + tên event store hiển thị.</p></div>
<div class="box"><div class="type"><div class="h">Petrona<small>tiêu đề · italic</small></div><div class="b">Manrope<small>thân · nhãn</small></div></div>
<h4>Tránh</h4><ul class="avoid">
<li>Logo / chữ nung trong ảnh</li>
<li>Bộ đỏ – xanh lá Noel cổ điển; xe tuyết, rừng thông, lò sưởi (đã dùng ở bản trước)</li>
<li>Hình ảnh tôn giáo — giữ Noel thế tục</li></ul></div>
</section></body></html>'''


def main():
    rng = random.Random(20261110)
    HTML.write_text(build_html(rng), encoding="utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = dt.date.today().strftime("%Y%m%d")
    for w, h in ((1920, 1080), (1080, 1920)):
        out = OUT_DIR / f"aa_us_inapp-event_xmas-premiere-moodboard-v2_{w}x{h}_{stamp}.png"
        subprocess.run([sys.executable, str(ROOT / "scripts/render_html.py"), "--html", str(HTML),
                        "--out", str(out), "--width", str(w), "--height", str(h)], check=True)
        print(out)


if __name__ == "__main__":
    main()
