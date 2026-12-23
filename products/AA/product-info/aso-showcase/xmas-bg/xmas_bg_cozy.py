#!/usr/bin/env python3
"""BACKGROUND COZY — phòng khách Noel ấm áp, tông Đỏ - Xanh - Vàng, flat art (không viền, bo tròn, chuyển màu nhẹ như element Figma).
Bố cục theo ô, không random:
  A  dải dây thông (garland) chạy sát mép trên + nơ đỏ ở điểm treo + bóng đèn vàng; đồ treo Figma ở hai góc
  B  tường đỏ rượu vang, giấy dán tường sọc + hoạ tiết sao vàng mờ theo lưới
  C  ốp tường xanh thông nửa dưới + nẹp vàng kem
  D  trái: cây thông Figma (tô lại đỏ-xanh-vàng)  ·  phải: lò sưởi (lửa, kệ gỗ, dây thông, tất Noel, nến) + vòng nguyệt quế Figma phía trên
  E  sàn gỗ + thảm tròn + hộp quà Figma
Element Figma dùng bản đã tô lại ở fig_xmas/cut_rgy (recolor_rgy.py). Lò sưởi, dây thông, tất, nến, sàn, thảm: vẽ tay bằng SVG trong file này.
Chạy: PYTHONIOENCODING=utf-8 python xmas_bg_cozy.py → bg/xmas_bg_cozy_<dev>.png"""
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import kit  # noqa: E402

FIG = "fig_xmas/cut_rgy"
OUT = HERE / "bg"
DEV = {"ipad": (2064, 2752), "iphone": (1290, 2796)}

# bảng màu
WALL = ("#C02A36", "#CE3740", "#DA4748", "#E2584F")
GREEN_D, GREEN, GREEN_L, GREEN_XL = "#1F7444", "#2F9459", "#4CB272", "#86D49A"
GOLD, GOLD_L, CREAM = "#F2B940", "#FFD877", "#F3E5C9"
RED, RED_D, RED_L = "#D9232F", "#A3141F", "#F0464F"
BOW, BOW_D = "#A20D1C", "#6E0812"  # nơ đỏ thẫm để nổi trên tường đỏ sáng
WOOD, WOOD_D, WOOD_L = "#C88E57", "#A56B3C", "#DDA56A"


def size(n):
    return Image.open(HERE / FIG / f"{n}.png").size


def F(n, cx, y, w, z=20, rot=0, anchor="b", shadow="0 22px 30px rgba(90,14,14,.28)"):
    iw, ih = size(n)
    h = w * ih / iw
    top = y - h if anchor == "b" else y - h / 2
    return (f'<img src="{FIG}/{n}.png" style="position:absolute;left:{cx - w / 2:.1f}px;top:{top:.1f}px;width:{w:.1f}px;height:{h:.1f}px;'
            f'transform:rotate({rot}deg);z-index:{z};filter:drop-shadow({shadow})">')


def hang(n, x, y_from, drop_y, w, rot=0, z=38):
    """Treo element bằng ruy băng vàng từ dây thông xuống; (x, drop_y) = tâm vật."""
    iw, ih = size(n)
    h = w * ih / iw
    rib = f'<div style="position:absolute;left:{x - 3}px;top:{y_from}px;width:6px;height:{max(0, drop_y - h * .45 - y_from):.0f}px;border-radius:3px;background:linear-gradient(180deg,{GOLD_L},{GOLD});z-index:{z - 1}"></div>'
    return rib + F(n, x, drop_y, w, z=z, rot=rot, anchor="c", shadow="0 14px 18px rgba(90,14,14,.30)")


# ---------- vẽ tay ----------
def bow(x, y, s, uid):
    """Nơ đỏ phẳng: 2 cánh + 2 đuôi + nút."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">'
    g += f'<path d="M-6 6 C-16 40 -26 66 -40 86 L-18 80 L-8 96 C0 70 4 40 4 8Z" fill="{BOW_D}"/>'
    g += f'<path d="M6 6 C16 40 28 66 44 84 L22 80 L12 96 C4 70 -2 40 -4 8Z" fill="{BOW}"/>'
    g += f'<path d="M-4 0 C-30 -40 -78 -36 -74 -4 C-70 26 -30 22 -4 4Z" fill="{BOW}"/><path d="M-10 0 C-30 -22 -58 -20 -56 -4 C-54 10 -32 10 -10 2Z" fill="{BOW_D}" opacity=".55"/>'
    g += f'<path d="M4 0 C30 -40 78 -36 74 -4 C70 26 30 22 4 4Z" fill="{BOW}"/><path d="M10 0 C30 -22 58 -20 56 -4 C54 10 32 10 10 2Z" fill="{BOW_D}" opacity=".55"/>'
    g += f'<path d="M-30 -20 C-40 -24 -52 -20 -56 -12" stroke="#fff" stroke-opacity=".35" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += f'<rect x="-15" y="-15" width="30" height="30" rx="11" fill="{GOLD}"/>'
    return g + '</g>'


def bulb(x, y, s, rot=0):
    return (f'<circle cx="{x:.1f}" cy="{y + 14 * s:.1f}" r="{46 * s:.1f}" fill="url(#glow)"/>'
            f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s:.3f})"><rect x="-7" y="-6" width="14" height="12" rx="3" fill="#6E5A3A"/>'
            f'<path d="M0 4 C12 4 16 18 14 28 C12 38 6 44 0 44 C-6 44 -12 38 -14 28 C-16 18 -12 4 0 4Z" fill="{GOLD_L}"/>'
            f'<ellipse cx="-4" cy="20" rx="3.5" ry="7" fill="#fff" opacity=".7"/></g>')


def berries(x, y, s):
    out = ""
    for dx, dy in ((-9, 2), (8, 4), (0, -7)):
        out += f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{8.5 * s:.1f}" fill="{RED}"/><circle cx="{x + dx * s - 2.5 * s:.1f}" cy="{y + dy * s - 2.5 * s:.1f}" r="{2.4 * s:.1f}" fill="#fff" opacity=".6"/>'
    return out


def garland_path(pts, s, bulb_every=4, berry_every=5, bulb_off=2):
    """Dây thông bám theo danh sách điểm: mỗi điểm 3 chùm lá (đậm - vừa - sáng) xoay theo tiếp tuyến, xen đèn vàng + cụm quả đỏ."""
    leaves, extras = "", ""
    for i, (x, y, th) in enumerate(pts):
        a = math.degrees(th)
        sgn = 1 if i % 2 else -1
        leaves += f'<ellipse cx="{x:.1f}" cy="{y + 9 * s:.1f}" rx="{40 * s:.1f}" ry="{15 * s:.1f}" transform="rotate({a + 32 * sgn:.1f} {x:.1f} {y + 9 * s:.1f})" fill="{GREEN_D}"/>'
        leaves += f'<ellipse cx="{x + 3 * s:.1f}" cy="{y:.1f}" rx="{36 * s:.1f}" ry="{13 * s:.1f}" transform="rotate({a - 22 * sgn:.1f} {x + 3 * s:.1f} {y:.1f})" fill="{GREEN}"/>'
        leaves += f'<ellipse cx="{x - 4 * s:.1f}" cy="{y - 8 * s:.1f}" rx="{26 * s:.1f}" ry="{9 * s:.1f}" transform="rotate({a + 14 * sgn:.1f} {x - 4 * s:.1f} {y - 8 * s:.1f})" fill="{GREEN_L}"/>'
        if i % 3 == 0:
            leaves += f'<ellipse cx="{x - 6 * s:.1f}" cy="{y - 12 * s:.1f}" rx="{14 * s:.1f}" ry="{5 * s:.1f}" transform="rotate({a - 10:.1f} {x - 6 * s:.1f} {y - 12 * s:.1f})" fill="{GREEN_XL}"/>'
        if i % bulb_every == bulb_off:
            extras += bulb(x, y + 12 * s, s * .9, rot=-a * .3)
        elif i % berry_every == 0 and i:
            extras += berries(x + 4 * s, y + 4 * s, s)
    return leaves + extras


def scallops(x0, x1, y0, sag, n, step):
    """Các điểm trên n võng đều nhau từ x0 → x1 (đỉnh ở y0, võng sâu sag)."""
    pts, anchors = [], []
    seg = (x1 - x0) / n
    for k in range(n):
        a = x0 + k * seg
        anchors.append(a)
        m = max(2, int(seg / step))
        for j in range(m):
            t = j / m
            x = a + t * seg
            y = y0 + sag * math.sin(math.pi * t)
            th = math.atan2(sag * math.pi * math.cos(math.pi * t) / seg, 1)
            pts.append((x, y, th))
    anchors.append(x1)
    return pts, anchors


def defs():
    return (f'<defs><radialGradient id="glow"><stop offset="0" stop-color="#FFD98A" stop-opacity=".75"/><stop offset=".45" stop-color="#FFC45A" stop-opacity=".28"/><stop offset="1" stop-color="#FFC45A" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="flameglow"><stop offset="0" stop-color="#FFB24A" stop-opacity=".85"/><stop offset=".5" stop-color="#FF8A2A" stop-opacity=".3"/><stop offset="1" stop-color="#FF8A2A" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1E4CC"/><stop offset="1" stop-color="#DCC6A4"/></linearGradient>'
            f'<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WOOD_L}"/><stop offset="1" stop-color="{WOOD_D}"/></linearGradient>'
            f'<linearGradient id="hole" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#220C08"/><stop offset="1" stop-color="#4A1B0F"/></linearGradient>'
            f'<linearGradient id="candle" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6E4"/><stop offset="1" stop-color="#E9D6B4"/></linearGradient></defs>')


def stocking(x, y, s, body, cuff, accent):
    """Tất Noel treo tại (x,y) = giữa mép trên cổ tất."""
    g = f'<g transform="translate({x - 44 * s:.1f} {y:.1f}) scale({s:.3f})">'
    g += f'<path d="M14 20 L14 150 C14 186 38 206 72 206 L118 206 C140 206 150 190 146 172 C142 154 128 148 112 148 L80 148 L80 20Z" fill="{body}"/>'
    g += f'<path d="M14 150 C14 186 38 206 72 206 L76 206 C60 196 52 178 54 160 L14 150Z" fill="{accent}"/>'      # gót
    g += f'<path d="M118 206 C140 206 150 190 146 172 C142 160 134 152 124 150 C126 170 122 192 110 206Z" fill="{accent}"/>'  # mũi
    for k, yy in enumerate((70, 98, 126)):
        g += f'<rect x="14" y="{yy}" width="66" height="9" fill="{accent}" opacity="{.9 if k == 1 else .55}"/>'
    g += f'<rect x="2" y="-8" width="90" height="40" rx="16" fill="{cuff}"/><rect x="2" y="18" width="90" height="10" rx="5" fill="#000" opacity=".06"/>'
    g += f'<path d="M47 -8 C47 -24 47 -30 47 -34" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>'
    return g + '</g>'


def candle(x, base, w, h, band):
    return (f'<circle cx="{x}" cy="{base - h - 26}" r="{w * 1.7:.0f}" fill="url(#glow)"/>'
            f'<rect x="{x - w / 2}" y="{base - h}" width="{w}" height="{h}" rx="{w * .22:.0f}" fill="url(#candle)"/>'
            f'<rect x="{x - w / 2}" y="{base - h * .45}" width="{w}" height="{h * .14:.0f}" fill="{band}"/>'
            f'<path d="M{x} {base - h - 46} C{x + 12} {base - h - 28} {x + 12} {base - h - 14} {x} {base - h - 6} C{x - 12} {base - h - 14} {x - 12} {base - h - 28} {x} {base - h - 46}Z" fill="{GOLD_L}"/>'
            f'<path d="M{x} {base - h - 30} C{x + 5} {base - h - 22} {x + 5} {base - h - 14} {x} {base - h - 10} C{x - 5} {base - h - 14} {x - 5} {base - h - 22} {x} {base - h - 30}Z" fill="#fff"/>')


def fireplace(cx, base, w, z=12):
    """Lò sưởi đá kem, kệ gỗ, lửa 3 lớp, dây thông võng trên kệ, 3 tất Noel, 4 nến. Hệ toạ độ gốc 1000 x 1250 (+ 160 phía trên cho nến)."""
    k = w / 1000
    b = defs()
    b += '<ellipse cx="500" cy="1230" rx="560" ry="40" fill="#000" opacity=".22"/>'
    b += '<circle cx="500" cy="1000" r="560" fill="url(#flameglow)" opacity=".55"/>'
    b += '<rect x="70" y="250" width="860" height="950" rx="12" fill="url(#stone)"/>'
    # đá xếp so le (có quy luật)
    st = ""
    for r, y in enumerate(range(400, 1180, 78)):
        off = 0 if r % 2 else 85
        for x in range(80 - off, 930, 170):
            x0, x1 = max(80, x), min(920, x + 160)
            if x1 - x0 > 30:
                st += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="68" rx="16" fill="#B89468" opacity=".16"/>'
    b += st
    b += '<path d="M220 1200 L220 640 A280 280 0 0 1 780 640 L780 1200Z" fill="#C9AE86"/>'
    b += '<path d="M250 1200 L250 650 A250 250 0 0 1 750 650 L750 1200Z" fill="url(#hole)"/>'
    b += '<ellipse cx="500" cy="1060" rx="300" ry="240" fill="url(#flameglow)"/><ellipse cx="500" cy="1120" rx="230" ry="110" fill="url(#flameglow)"/>'
    # củi
    b += f'<rect x="320" y="1110" width="360" height="62" rx="31" fill="{WOOD}"/><circle cx="351" cy="1141" r="24" fill="#C79363"/><circle cx="351" cy="1141" r="12" fill="{WOOD_L}"/>'
    b += f'<rect x="352" y="1072" width="300" height="56" rx="28" transform="rotate(-7 500 1100)" fill="{WOOD_L}"/>'
    # lửa
    b += '<path d="M500 760 C570 860 660 930 630 1050 C612 1112 388 1112 370 1050 C340 940 440 880 500 760Z" fill="#F07A2A"/>'
    b += '<path d="M392 880 C430 930 452 980 440 1060 C420 1090 380 1080 372 1040 C362 980 380 930 392 880Z" fill="#F07A2A"/>'
    b += '<path d="M612 880 C650 940 652 990 630 1050 C610 1090 570 1080 566 1040 C562 980 590 930 612 880Z" fill="#F07A2A"/>'
    b += '<path d="M500 840 C548 910 600 960 582 1046 C570 1090 430 1090 418 1046 C400 966 456 916 500 840Z" fill="#FFB43A"/>'
    b += '<path d="M500 930 C528 970 552 1000 544 1050 C538 1078 462 1078 456 1050 C448 1002 474 968 500 930Z" fill="#FFE59A"/>'
    for (sx, sy, sr) in ((440, 720, 7), (560, 690, 5), (505, 650, 6), (600, 760, 4), (400, 790, 4)):
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr * 2.6}" fill="url(#glow)"/><circle cx="{sx}" cy="{sy}" r="{sr}" fill="#FFD98A"/>'
    b += '<rect x="30" y="1180" width="940" height="70" rx="20" fill="#6E5545"/><rect x="30" y="1180" width="940" height="14" rx="7" fill="#86695A"/>'
    # kệ gỗ
    b += '<rect x="70" y="262" width="860" height="22" fill="#000" opacity=".16"/>'
    b += '<rect x="0" y="196" width="1000" height="70" rx="22" fill="url(#wood)"/><rect x="16" y="202" width="968" height="12" rx="6" fill="#fff" opacity=".14"/>'
    # nến trên kệ
    b += candle(110, 198, 44, 128, RED) + candle(168, 198, 40, 86, GREEN) + candle(890, 198, 44, 128, RED) + candle(832, 198, 40, 86, GREEN)
    # dây thông võng trên mép kệ
    pts, anchors = scallops(10, 990, 250, 46, 3, 15)
    b += garland_path(pts, .62, bulb_every=5, berry_every=7, bulb_off=3)
    # tất Noel
    b += stocking(170, 300, 1.25, RED, CREAM, "#F4E7CF") + stocking(500, 296, 1.0, GREEN, CREAM, RED) + stocking(830, 300, 1.25, RED, CREAM, GOLD)
    for a in anchors[1:-1]:
        b += bow(a, 262, .62, "m")
    h = w * 1410 / 1000
    return (f'<svg style="position:absolute;left:{cx - w / 2:.1f}px;top:{base - h:.1f}px;width:{w:.1f}px;height:{h:.1f}px;z-index:{z};overflow:visible" '
            f'viewBox="0 -160 1000 1410">{b}</svg>')


def top_garland(W, y0, sag, n, s, z=36):
    pts, anchors = scallops(-40, W + 40, y0, sag, n, 17 * s)
    body = defs() + garland_path(pts, s)
    for a in anchors:
        body += bow(a, y0 + 6 * s, s * .95, "t")
    hgt = y0 + sag + 160 * s
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{hgt:.0f}px;z-index:{z};overflow:visible;filter:drop-shadow(0 10px 14px rgba(90,14,14,.28))" viewBox="0 0 {W} {hgt:.0f}">{body}</svg>'), anchors


def wallpaper(W, wall_bottom, cell):
    """Sọc dọc rất nhẹ + sao 4 cánh vàng mờ xếp lưới thoi."""
    c = cell
    star = f'M{c / 2} {c / 2 - 11} C{c / 2 + 1.5} {c / 2 - 2} {c / 2 + 2} {c / 2 - 1.5} {c / 2 + 11} {c / 2} C{c / 2 + 2} {c / 2 + 1.5} {c / 2 + 1.5} {c / 2 + 2} {c / 2} {c / 2 + 11} C{c / 2 - 1.5} {c / 2 + 2} {c / 2 - 2} {c / 2 + 1.5} {c / 2 - 11} {c / 2} C{c / 2 - 2} {c / 2 - 1.5} {c / 2 - 1.5} {c / 2 - 2} {c / 2} {c / 2 - 11}Z'
    pat = (f'<pattern id="wp" width="{c}" height="{c}" patternUnits="userSpaceOnUse"><path d="{star}" fill="{GOLD_L}"/>'
           f'<circle cx="0" cy="0" r="3" fill="{GOLD_L}"/><circle cx="{c}" cy="0" r="3" fill="{GOLD_L}"/><circle cx="0" cy="{c}" r="3" fill="{GOLD_L}"/><circle cx="{c}" cy="{c}" r="3" fill="{GOLD_L}"/></pattern>')
    return (f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{wall_bottom}px;z-index:1;background:repeating-linear-gradient(90deg,rgba(255,240,220,.07) 0 {c / 2:.0f}px,rgba(0,0,0,0) {c / 2:.0f}px {c:.0f}px)"></div>'
            f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{wall_bottom}px;z-index:1;opacity:.30" viewBox="0 0 {W} {wall_bottom}"><defs>{pat}</defs><rect width="{W}" height="{wall_bottom}" fill="url(#wp)"/></svg>')


def wainscot(W, top, floor, panel_w):
    out = (f'<div style="position:absolute;left:0;top:{top}px;width:{W}px;height:{floor - top}px;z-index:3;background:linear-gradient(180deg,#2F9260,#257A4E)"></div>')
    n = max(1, round((W - 40) / (panel_w + 40)))
    pw = (W - 40 * (n + 1)) / n
    for i in range(n):
        x = 40 + i * (pw + 40)
        out += (f'<div style="position:absolute;left:{x:.0f}px;top:{top + 54}px;width:{pw:.0f}px;height:{floor - top - 100}px;z-index:3;border-radius:14px;'
                f'background:linear-gradient(180deg,#3AA36D,#2E8A5A);box-shadow:inset 0 6px 0 rgba(0,0,0,.10),inset 0 -4px 0 rgba(255,255,255,.10)"></div>')
    out += (f'<div style="position:absolute;left:0;top:{top - 16}px;width:{W}px;height:30px;z-index:4;border-radius:6px;background:linear-gradient(180deg,#FFE9B8,#EEC77E);box-shadow:0 8px 12px rgba(80,10,10,.18)"></div>')
    return out


def floor_(W, H, top, row):
    out = f'<div style="position:absolute;left:0;top:{top}px;width:{W}px;height:{H - top}px;z-index:4;background:linear-gradient(180deg,{WOOD},{WOOD_D})"></div>'
    svg = ""
    y, r = top, 0
    while y < H:
        svg += f'<rect x="0" y="{y}" width="{W}" height="4" fill="#8A5530" opacity=".45"/><rect x="0" y="{y + 4}" width="{W}" height="6" fill="#FFE9C8" opacity=".18"/>'
        off = (r * 173) % 420
        for x in range(-off, W, 420):
            svg += f'<rect x="{x}" y="{y}" width="4" height="{row}" fill="#8A5530" opacity=".35"/>'
        y += row
        r += 1
    out += f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:4" viewBox="0 0 {W} {H}">{svg}</svg>'
    out += f'<div style="position:absolute;left:0;top:{top - 26}px;width:{W}px;height:30px;z-index:5;background:linear-gradient(180deg,#F5E7CC,#DCC7A2);box-shadow:0 6px 10px rgba(0,0,0,.25)"></div>'
    return out


def rug(cx, cy, rx, ry, z=6):
    return (f'<svg style="position:absolute;left:{cx - rx - 10:.0f}px;top:{cy - ry - 10:.0f}px;width:{2 * rx + 20:.0f}px;height:{2 * ry + 20:.0f}px;z-index:{z}" viewBox="{-rx - 10} {-ry - 10} {2 * rx + 20} {2 * ry + 20}">'
            f'<ellipse cx="0" cy="8" rx="{rx}" ry="{ry}" fill="#000" opacity=".18"/>'
            f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{CREAM}"/>'
            f'<ellipse cx="0" cy="0" rx="{rx * .86:.0f}" ry="{ry * .80:.0f}" fill="{RED}"/>'
            f'<ellipse cx="0" cy="0" rx="{rx * .80:.0f}" ry="{ry * .70:.0f}" fill="{CREAM}"/>'
            f'<ellipse cx="0" cy="0" rx="{rx * .62:.0f}" ry="{ry * .48:.0f}" fill="{GREEN}"/>'
            f'<ellipse cx="0" cy="0" rx="{rx * .56:.0f}" ry="{ry * .40:.0f}" fill="#F7EBD3"/></svg>')


LAYOUT = {
    "ipad": dict(wain=1880, floor=2400, row=64, cell=120, panel=300,
                 garland=dict(y0=26, sag=70, n=4, s=1.0),
                 hangs=[("bauble_c", 130, 470, 180, 8), ("bells", 300, 400, 170, 0), ("bells", 1764, 400, 170, 0), ("bauble_a", 1934, 470, 180, -8)],
                 tree=(250, 2650, 760), fire=(1600, 2600, 760), wreath=(1600, 1420, 300),
                 gifts=[("gifts", 800, 2715, 560, 33)], rug=(980, 2610, 700, 105)),
    "iphone": dict(wain=2010, floor=2470, row=58, cell=96, panel=230,
                   garland=dict(y0=20, sag=56, n=3, s=.72),
                   hangs=[("bauble_c", 70, 430, 110, 8), ("bells", 180, 380, 100, 0), ("bells", 1110, 380, 100, 0), ("bauble_a", 1220, 430, 110, -8)],
                   tree=(185, 2690, 500), fire=(1010, 2660, 480), wreath=(1010, 1820, 190),
                   gifts=[("gifts", 560, 2760, 400, 33)], rug=(620, 2680, 470, 80)),
}


def build(dev, variant=None):
    W, H = DEV[dev]
    L = LAYOUT[dev]
    g = L["garland"]
    parts = [f'<div style="position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,{WALL[0]} 0%,{WALL[1]} 30%,{WALL[2]} 62%,{WALL[3]} 100%)"></div>']
    parts.append(wallpaper(W, L["wain"], L["cell"]))
    parts.append(wainscot(W, L["wain"], L["floor"], L["panel"]))
    parts.append(floor_(W, H, L["floor"], L["row"]))
    parts.append(rug(*L["rug"]))
    # ánh lửa ấm lan ra tường + sàn; góc tối nhẹ
    fx, fb, fw = L["fire"]
    parts.append(f'<div style="position:absolute;left:{fx - fw * 1.3:.0f}px;top:{fb - fw * 1.9:.0f}px;width:{fw * 2.6:.0f}px;height:{fw * 2.6:.0f}px;border-radius:50%;z-index:7;'
                 f'background:radial-gradient(closest-side,rgba(255,170,80,.38),rgba(255,170,80,0));pointer-events:none"></div>')
    parts.append(f'<div style="position:absolute;left:{fx - fw * .9:.0f}px;top:{fb - fw * .12:.0f}px;width:{fw * 1.8:.0f}px;height:{fw * .42:.0f}px;border-radius:50%;z-index:7;'
                 f'background:radial-gradient(closest-side,rgba(255,180,90,.42),rgba(255,180,90,0));pointer-events:none"></div>')
    parts.append(F("wreath", L["wreath"][0], L["wreath"][1], L["wreath"][2], z=8, anchor="c"))
    parts.append(fireplace(fx, fb, fw))
    tx, ty, tw = L["tree"]
    parts.append(f'<div style="position:absolute;left:{tx - tw * .9:.0f}px;top:{ty - tw * 1.75:.0f}px;width:{tw * 1.8:.0f}px;height:{tw * 1.8:.0f}px;border-radius:50%;z-index:7;'
                 f'background:radial-gradient(closest-side,rgba(255,200,110,.22),rgba(255,200,110,0));pointer-events:none"></div>')
    parts.append(F("tree_gifts", tx, ty, tw, z=30))
    if variant != "nogift":
        for (n, x, y, w, z) in L["gifts"]:
            parts.append(F(n, x, y, w, z=z))
    gl, anchors = top_garland(W, g["y0"], g["sag"], g["n"], g["s"])
    parts.append(gl)
    for (n, x, y, w, rot) in L["hangs"]:
        parts.append(hang(n, x, g["y0"] + 30 * g["s"], y, w, rot=rot))
    parts.append('<div style="position:absolute;inset:0;z-index:50;pointer-events:none;background:radial-gradient(ellipse 80% 70% at 50% 42%,rgba(0,0,0,0) 60%,rgba(90,10,10,.10) 100%)"></div>')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{WALL[1]}}}'
            f'.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.22;pointer-events:none;z-index:60}}</style></head><body>' + "".join(parts) + kit.NOISE + '</body></html>')
    f_html = HERE / f"bgcozy_{dev}{'_' + variant if variant else ''}.htm"
    f_html.write_text(html, encoding="utf-8")
    out = OUT / f"xmas_bg_cozy_{dev}{'_' + variant if variant else ''}.png"
    r = subprocess.run([sys.executable, str(kit.REPO / "scripts" / "render_html.py"), "--html", str(f_html), "--out", str(out), "--width", str(W), "--height", str(H)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, (r.stdout + r.stderr).strip()[-70:])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for d in ["ipad", "iphone"]:
        build(d)
