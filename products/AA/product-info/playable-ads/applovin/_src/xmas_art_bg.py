"""Nền Giáng sinh cho playable (--theme xmas2, 09/11/2026, thay bản dây đèn): tông vàng - đỏ - xanh lá, thông vẽ tay (nét viền nâu + gạch bóng), chuông, sao, tuyết.
Hình tĩnh, KHÔNG hiệu ứng động, nằm TRONG #scrib — lớp sau cùng của sân khấu, không chặn chạm."""
from __future__ import annotations

import math
import random
import re

INK = "#4a2c1d"          # nét viền kiểu tranh vẽ
GOLD, DGOLD = "#f6c744", "#d99a1f"
RED, DRED = "#d6283c", "#a81a2c"
GREENS = ["#1f6b44", "#2a8556", "#38a066"]
HATCH = "#5cc08a"
CSS = ""
GRADIENT = "linear-gradient(180deg,#fff3dc 0%,#fbdcbf 16%,#f4b394 34%,#e67a62 54%,#d13c44 76%,#b2202f 100%)"


def _j(r: random.Random, a: float = 4) -> float:
    return r.uniform(-a, a)


def star(cx: float, cy: float, r: float, rot: float = 0, fill: str = GOLD) -> str:
    pts = []
    for q in range(10):
        rr = r if q % 2 == 0 else r * 0.46
        a = -math.pi / 2 + rot + q * math.pi / 5
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="{max(3, r * .1):.1f}" stroke-linejoin="round"/>'


def sparkle(cx: float, cy: float, r: float) -> str:
    return (f'<path d="M{cx:.0f} {cy - r:.0f} Q{cx:.0f} {cy:.0f} {cx + r:.0f} {cy:.0f} Q{cx:.0f} {cy:.0f} {cx:.0f} {cy + r:.0f} '
            f'Q{cx:.0f} {cy:.0f} {cx - r:.0f} {cy:.0f} Q{cx:.0f} {cy:.0f} {cx:.0f} {cy - r:.0f}Z" fill="#fffbe6" stroke="none" opacity=".95"/>')


def holly(cx: float, cy: float, s: float, rot: float) -> str:
    leaf = (f'<path d="M0 0 Q{-22 * s:.0f} {-18 * s:.0f} {-48 * s:.0f} {-6 * s:.0f} Q{-40 * s:.0f} {6 * s:.0f} {-30 * s:.0f} {10 * s:.0f} '
            f'Q{-22 * s:.0f} {24 * s:.0f} 0 0Z" fill="{GREENS[1]}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    return (f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({rot})">{leaf}<g transform="scale(-1 1)">{leaf}</g>'
            f'<circle cx="-4" cy="6" r="{9 * s:.0f}" fill="{RED}" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="9" cy="8" r="{9 * s:.0f}" fill="{RED}" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="-7" cy="2" r="2.6" fill="#fff" opacity=".8"/></g>')


def bell(cx: float, top: float, s: float, rot: float) -> str:
    body = (f'<path d="M-30 0 Q-30 -46 0 -50 Q30 -46 30 0 Q32 20 46 34 L-46 34 Q-32 20 -30 0Z" fill="{GOLD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-18 -6 Q-18 -30 -2 -36" fill="none" stroke="#fff6c8" stroke-width="6" stroke-linecap="round" opacity=".9"/>'
            f'<path d="M-40 26 L40 26" stroke="{DGOLD}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="0" cy="44" r="10" fill="{DGOLD}" stroke="{INK}" stroke-width="4"/>')
    bow = (f'<path d="M0 -50 Q-34 -86 -40 -58 Q-30 -40 0 -50 Q30 -40 40 -58 Q34 -86 0 -50Z" fill="{RED}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
           f'<circle cx="0" cy="-50" r="9" fill="{DRED}" stroke="{INK}" stroke-width="3.5"/>')
    return f'<g transform="translate({cx:.0f} {top:.0f}) rotate({rot}) scale({s})">{body}{bow}</g>'


def drawn_tree(cx: float, base: float, w: float, h: float, seed: int) -> str:
    """Thông kiểu tranh vẽ: tầng gợn sóng, nét viền nâu hơi run, gạch bóng, quả châu, sao viền."""
    r = random.Random(seed)
    out = [f'<path d="M{cx - w * .07:.0f} {base - h * .13:.0f} L{cx - w * .08:.0f} {base:.0f} L{cx + w * .08:.0f} {base:.0f} L{cx + w * .07:.0f} {base - h * .13:.0f}Z" fill="#9a6238" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>']
    tiers = 4
    tops = []
    for i in range(tiers):
        lw = w * (0.46 + 0.54 * (i + 1) / tiers)
        yb = base - h * 0.1 - (tiers - 1 - i) * h * 0.2
        yt = yb - h * 0.36
        n = 4 + i
        d = f"M{cx + _j(r, 3):.0f} {yt:.0f} L{cx + lw / 2 + _j(r):.0f} {yb:.0f}"
        for k in range(n):
            x0 = cx + lw / 2 - lw * k / n
            x1 = cx + lw / 2 - lw * (k + 1) / n
            d += f" Q{(x0 + x1) / 2 + _j(r, 3):.0f} {yb + 34 + _j(r, 5):.0f} {x1 + _j(r, 2):.0f} {yb + _j(r, 3):.0f}"
        d += "Z"
        out.append(f'<path d="{d}" fill="{GREENS[i % 3]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        # gạch bóng
        for k in range(4 + i):
            hx = cx + (k / (3 + i) - 0.5) * lw * 0.56
            hy = yt + (yb - yt) * (0.42 + 0.3 * r.random())
            out.append(f'<path d="M{hx:.0f} {hy:.0f} q{-10 + _j(r, 3):.0f} {24:.0f} {-18 + _j(r, 3):.0f} {38:.0f}" fill="none" stroke="{HATCH}" stroke-width="5" stroke-linecap="round" opacity=".85"/>')
        # quả châu trên mép gợn
        for k in range(1, n):
            if r.random() < 0.7:
                x = cx + lw / 2 - lw * k / n
                col = [RED, GOLD, "#fffbe6", RED][(k + i) % 4]
                out.append(f'<circle cx="{x:.0f}" cy="{yb + 18:.0f}" r="{13 + (k + i) % 2 * 3}" fill="{col}" stroke="{INK}" stroke-width="4"/>'
                           f'<circle cx="{x - 4:.0f}" cy="{yb + 13:.0f}" r="3.5" fill="#fff" opacity=".8"/>')
        tops.append((yt, yb, lw))
    out.append(star(cx, tops[0][0] - 6, w * 0.11, r.uniform(-.2, .2)))
    return "".join(out)


def snow_ground(y: float) -> str:
    """Đồi xanh + tuyết ở đáy, nét viền như tranh vẽ."""
    return (f'<path d="M-20 {y + 30} Q180 {y - 50} 380 {y + 10} T760 {y - 20} T1100 {y + 20} L1100 1960 L-20 1960Z" fill="{GREENS[1]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-20 {y + 30} Q180 {y - 50} 380 {y + 10} T760 {y - 20} T1100 {y + 20}" fill="none" stroke="#fffdf8" stroke-width="22" stroke-linecap="round" opacity=".95"/>'
            f'<path d="M-20 {y + 30} Q180 {y - 50} 380 {y + 10} T760 {y - 20} T1100 {y + 20}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')


def snow_dots() -> str:
    r = random.Random(7)
    return "".join(f'<circle cx="{r.uniform(0, 1080):.0f}" cy="{r.uniform(20, 1900):.0f}" r="{r.choice([4, 5, 6, 8])}" fill="#fff" opacity=".75"/>' for _ in range(40))


def scene() -> str:
    p = [snow_dots(), snow_ground(1700),
         drawn_tree(70, 1930, 440, 760, 11), drawn_tree(250, 1960, 250, 440, 5),
         drawn_tree(1015, 1930, 420, 700, 23), drawn_tree(840, 1960, 240, 400, 9),
         # sao
         star(86, 372, 26, -.2), star(1000, 372, 26, .2), star(930, 30, 30, .1), star(40, 520, 20), star(1040, 1000, 22, .3), star(36, 1130, 24, -.2),
         sparkle(520, 40, 20), sparkle(150, 296, 16), sparkle(960, 300, 18), sparkle(30, 840, 14), sparkle(1050, 700, 14),
         # chuông treo + nơ + holly
         f'<path d="M520 -10 Q560 40 600 -10" fill="none" stroke="{RED}" stroke-width="8"/>',
         bell(590, 56, 1.0, -12), bell(690, 40, 0.8, 10),
         holly(40, 20, 1.1, 40), holly(1040, 1220, 1.0, -40), holly(40, 1260, 1.0, 40)]
    svg = "".join(p)
    # #scrib path{fill:none} trong khuôn thắng thuộc tính fill → đẩy fill của path vào style để còn tô màu
    return re.sub(r'(<path[^>]*?) fill="(#[0-9a-fA-F]+)"', lambda m: f'{m.group(1)} style="fill:{m.group(2)}"', svg)
