"""Nền mùa đông xanh lạnh (cool blue) cho playable (--theme winterblue, 09/11/2026): cùng phong cách tranh vẽ với xmas2 (nét viền, gạch bóng)
nhưng tông băng xanh: thông phủ tuyết xanh lam, núi tuyết, trăng khuyết, sao, hoa tuyết, đồi tuyết. Hình tĩnh, KHÔNG hiệu ứng động, nằm TRONG #scrib."""
from __future__ import annotations

import math
import random
import re

from xmas_art_bg import _j, snow_dots, sparkle

INK = "#23365a"
SNOW = "#fbfdff"
PINES = ["#2a6c86", "#37819c", "#4a97b0"]
HATCH = "#8fd3e4"
GRADIENT = "linear-gradient(180deg,#eef8ff 0%,#cfe8fa 20%,#a2cdf0 42%,#6aa6e0 64%,#4a82c8 82%,#34619f 100%)"
CSS = ""


def star(cx: float, cy: float, r: float, rot: float = 0, fill: str = "#fff4c4") -> str:
    pts = []
    for q in range(10):
        rr = r if q % 2 == 0 else r * 0.46
        a = -math.pi / 2 + rot + q * math.pi / 5
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="{max(3, r * .1):.1f}" stroke-linejoin="round"/>'


def flake(cx: float, cy: float, r: float, rot: float = 0) -> str:
    arms = []
    for k in range(6):
        a = rot + k * math.pi / 3
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        mx, my = cx + r * .55 * math.cos(a), cy + r * .55 * math.sin(a)
        b = r * .26
        arms.append(f"M{cx:.0f} {cy:.0f} L{ex:.0f} {ey:.0f} M{mx - b * math.sin(a) :.0f} {my + b * math.cos(a):.0f} L{mx:.0f} {my:.0f} L{mx + b * math.sin(a):.0f} {my - b * math.cos(a):.0f}")
    return f'<path d="{" ".join(arms)}" fill="none" stroke="#ffffff" stroke-width="{max(4, r * .13):.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def moon(cx: float, cy: float, r: float) -> str:
    return (f'<path d="M{cx:.0f} {cy - r:.0f} A{r} {r} 0 0 0 {cx:.0f} {cy + r:.0f} A{r * 1.5:.0f} {r * 1.5:.0f} 0 0 1 {cx:.0f} {cy - r:.0f}Z" '
            f'fill="#fff4c4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')


def mountains(y: float) -> str:
    peaks = [(-40, 520, 200), (230, 700, 330), (560, 560, 250), (860, 760, 360), (1120, 600, 220)]
    out = []
    for i, (x, w, h) in enumerate(peaks):
        l, r_, ap = x - w / 2, x + w / 2, x + _j(random.Random(i), 12)
        out.append(f'<path d="M{l:.0f} {y + 200} L{ap:.0f} {y - h} L{r_:.0f} {y + 200}Z" fill="{["#9cc0e6", "#8bb3de", "#a9c9ea"][i % 3]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        cw = w * .17
        out.append(f'<path d="M{ap - cw:.0f} {y - h + h * .26:.0f} L{ap:.0f} {y - h} L{ap + cw:.0f} {y - h + h * .26:.0f} Q{ap + cw * .5:.0f} {y - h + h * .2:.0f} {ap + cw * .1:.0f} {y - h + h * .3:.0f} Q{ap - cw * .3:.0f} {y - h + h * .2:.0f} {ap - cw:.0f} {y - h + h * .26:.0f}Z" fill="{SNOW}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    return "".join(out)


def tree(cx: float, base: float, w: float, h: float, seed: int) -> str:
    r = random.Random(seed)
    out = [f'<path d="M{cx - w * .07:.0f} {base - h * .13:.0f} L{cx - w * .08:.0f} {base:.0f} L{cx + w * .08:.0f} {base:.0f} L{cx + w * .07:.0f} {base - h * .13:.0f}Z" fill="#8a6a55" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>']
    tiers = 4
    tops = []
    for i in range(tiers):
        lw = w * (0.46 + 0.54 * (i + 1) / tiers)
        yb = base - h * 0.1 - (tiers - 1 - i) * h * 0.2
        yt = yb - h * 0.36
        n = 4 + i
        d = f"M{cx + _j(r, 3):.0f} {yt:.0f} L{cx + lw / 2 + _j(r):.0f} {yb:.0f}"
        for k in range(n):
            x0, x1 = cx + lw / 2 - lw * k / n, cx + lw / 2 - lw * (k + 1) / n
            d += f" Q{(x0 + x1) / 2 + _j(r, 3):.0f} {yb + 34 + _j(r, 5):.0f} {x1 + _j(r, 2):.0f} {yb + _j(r, 3):.0f}"
        out.append(f'<path d="{d}Z" fill="{PINES[i % 3]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        for k in range(4 + i):
            hx = cx + (k / (3 + i) - 0.5) * lw * 0.56
            hy = yt + (yb - yt) * (0.5 + 0.3 * r.random())
            out.append(f'<path d="M{hx:.0f} {hy:.0f} q{-10 + _j(r, 3):.0f} 24 {-18 + _j(r, 3):.0f} 38" fill="none" stroke="{HATCH}" stroke-width="5" stroke-linecap="round" opacity=".85"/>')
        # mũ tuyết phủ đỉnh tầng, viền gợn
        cw, ch = lw * .34, (yb - yt) * .34
        out.append(f'<path d="M{cx:.0f} {yt:.0f} L{cx + cw:.0f} {yt + ch:.0f} Q{cx + cw * .5:.0f} {yt + ch + 22:.0f} {cx:.0f} {yt + ch * .8:.0f} Q{cx - cw * .5:.0f} {yt + ch + 22:.0f} {cx - cw:.0f} {yt + ch:.0f}Z" fill="{SNOW}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        for k in range(1, n):
            if r.random() < .6:
                x = cx + lw / 2 - lw * k / n
                out.append(f'<circle cx="{x:.0f}" cy="{yb + 18:.0f}" r="{12 + (k + i) % 2 * 3}" fill="{["#dff1ff", "#bcdcf5", "#ffffff"][(k + i) % 3]}" stroke="{INK}" stroke-width="4"/>')
        tops.append((yt, yb, lw))
    out.append(star(cx, tops[0][0] - 6, w * .11, r.uniform(-.2, .2)))
    return "".join(out)


def hills(y: float) -> str:
    edge = f"M-20 {y + 30} Q180 {y - 50} 380 {y + 10} T760 {y - 20} T1100 {y + 20}"
    return (f'<path d="{edge} L1100 1960 L-20 1960Z" fill="#eaf4fc" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="{edge}" fill="none" stroke="#ffffff" stroke-width="22" stroke-linecap="round" opacity=".9"/>'
            f'<path d="{edge}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')


def scene() -> str:
    p = [snow_dots(), mountains(1620), hills(1720),
         tree(70, 1930, 440, 760, 11), tree(250, 1960, 250, 440, 5), tree(1015, 1930, 420, 700, 23), tree(840, 1960, 240, 400, 9),
         moon(640, 72, 44), star(930, 36, 28, .1), star(86, 372, 24, -.2), star(1000, 372, 24, .2), star(40, 520, 18), star(1040, 1000, 20, .3), star(36, 1130, 22, -.2),
         flake(180, 300, 36, .2), flake(900, 296, 40, .5), flake(50, 700, 34, 0), flake(1030, 760, 36, .3), flake(520, 42, 26, .6), flake(1040, 1180, 30, 0),
         sparkle(520, 90, 18), sparkle(150, 220, 16), sparkle(960, 200, 18), sparkle(30, 860, 14), sparkle(1050, 620, 14)]
    svg = "".join(p)
    return re.sub(r'(<path\b[^>]*?) fill="(#[0-9a-fA-F]+)"', lambda m: f'{m.group(1)} style="fill:{m.group(2)}"', svg)
