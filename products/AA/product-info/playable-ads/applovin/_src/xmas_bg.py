"""Nền Giáng sinh cho playable (--theme xmas2, 09/11/2026): cây thông ở hai góc dưới, dây đèn nhấp nháy (trên đầu, trên khung tranh, hai bên khung), tuyết rơi.
Chỉ là hình + CSS animation (không timer, không âm thanh) nằm TRONG #scrib — lớp sau cùng của sân khấu, không chặn chạm."""
from __future__ import annotations

import math
import random

BULBS = ["#ff3b4e", "#ffd34d", "#4fd18b", "#7fd0ff"]
WIRE = "#1f4d38"

CSS = """
#scrib .tw{animation:tw 1.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
#scrib .tw.b{animation-duration:2.1s}
@keyframes tw{0%,100%{opacity:.28;transform:scale(.8)}50%{opacity:1;transform:scale(1.18)}}
#scrib .sn{animation:sn linear infinite}
@keyframes sn{to{transform:translateY(2040px)}}
"""


def _bulb(x: float, y: float, i: int) -> str:
    col = BULBS[i % 4]
    d = f"{(i * 0.37) % 1.6:.2f}s"
    cls = "tw" if i % 2 == 0 else "tw b"
    return (f'<circle class="{cls}" cx="{x:.0f}" cy="{y:.0f}" r="20" fill="{col}" opacity=".3" style="animation-delay:-{d}"/>'
            f'<circle class="{cls}" cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{col}" style="animation-delay:-{d}"/>'
            f'<circle cx="{x - 4:.0f}" cy="{y - 4:.0f}" r="3.5" fill="#fff" opacity=".85"/>')


def swag(x0: float, y0: float, x1: float, y1: float, cx: float, cy: float, n: int, seed: int) -> str:
    out = [f'<path d="M{x0} {y0} Q{cx} {cy} {x1} {y1}" stroke="{WIRE}" stroke-width="5"/>']
    for k in range(1, n + 1):
        t = k / (n + 1)
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        out.append(_bulb(x, y + 10, seed + k))
    return "".join(out)


def side(x: float, y0: float, y1: float, amp: float, seed: int) -> str:
    n = 7
    pts = [(x + amp * math.sin(k * 1.1), y0 + (y1 - y0) * k / n) for k in range(n + 1)]
    d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts)
    out = [f'<path d="{d}" stroke="{WIRE}" stroke-width="5"/>']
    out += [_bulb(px, py + 10, seed + k) for k, (px, py) in enumerate(pts)]
    return "".join(out)


def tree(cx: float, base: float, w: float, h: float, seed: int) -> str:
    rnd = random.Random(seed)
    out = [f'<rect x="{cx - w * .06:.0f}" y="{base - h * .12:.0f}" width="{w * .12:.0f}" height="{h * .14:.0f}" fill="#6b3f26"/>']
    layers = 5
    greens = ["#0f4c3a", "#145a40", "#1b6a48", "#238055", "#2c9163"]
    tops = []
    for i in range(layers):
        lw = w * (0.38 + 0.62 * (i + 1) / layers)
        yb = base - h * 0.1 - (layers - 1 - i) * h * 0.14
        yt = yb - h * 0.34
        out.append(f'<path d="M{cx:.0f} {yt:.0f} L{cx + lw / 2:.0f} {yb:.0f} Q{cx:.0f} {yb + 26:.0f} {cx - lw / 2:.0f} {yb:.0f} Z" fill="{greens[i]}" stroke="#0a3326" stroke-width="4" stroke-linejoin="round"/>')
        out.append(f'<path d="M{cx - lw * .16:.0f} {yt + h * .09:.0f} Q{cx:.0f} {yt + h * .045:.0f} {cx + lw * .16:.0f} {yt + h * .09:.0f}" stroke="#fffdf8" stroke-width="9" opacity=".9"/>')
        tops.append((yt, yb, lw))
    k = seed
    for i, (yt, yb, lw) in enumerate(tops):
        for j in range(2 + i // 3):
            x = cx + (j / max(1, 2 + i // 2) - 0.5) * lw * 0.62 + rnd.uniform(-8, 8)
            y = yt + (yb - yt) * (0.55 + 0.3 * rnd.random())
            out.append(_bulb(x, y, k))
            k += 1
    for (yt, yb, lw), col in zip(tops[1:], ["#e8c04a", "#e8c04a", "#ff5a6a", "#e8c04a"]):
        x = cx + rnd.choice([-1, 1]) * lw * 0.28
        out.append(f'<circle cx="{x:.0f}" cy="{yb - 22:.0f}" r="15" fill="{col}" stroke="#7a2a2a" stroke-width="3"/><circle cx="{x - 5:.0f}" cy="{yb - 28:.0f}" r="4" fill="#fff" opacity=".7"/>')
    ty = tops[0][0]
    pts = []
    for q in range(10):
        r = 34 if q % 2 == 0 else 15
        a = -math.pi / 2 + q * math.pi / 5
        pts.append(f"{cx + r * math.cos(a):.0f},{ty - 10 + r * math.sin(a):.0f}")
    out.append(f'<polygon class="tw" points="{" ".join(pts)}" fill="#ffd34d" stroke="#b58a12" stroke-width="3" style="animation-delay:-.4s"/>')
    return "".join(out)


def snow() -> str:
    rnd = random.Random(7)
    out = []
    for _ in range(34):
        x, r = rnd.uniform(0, 1080), rnd.choice([4, 5, 6, 8, 10])
        dur, delay = rnd.uniform(9, 17), rnd.uniform(0, 17)
        out.append(f'<circle class="sn" cx="{x:.0f}" cy="-20" r="{r}" fill="#fff" opacity=".8" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s"/>')
    return "".join(out)


def scene() -> str:
    return "".join([snow(),
                    tree(70, 1990, 430, 900, 11), tree(1010, 1990, 400, 780, 23),
                    side(24, 500, 1370, 7, 1), side(1056, 500, 1370, 7, 3),
                    swag(-20, 8, 360, 20, 170, 120, 5, 5), swag(360, 20, 720, 20, 540, 128, 5, 9), swag(720, 20, 1100, 8, 910, 120, 5, 13),
                    swag(-20, 402, 540, 410, 260, 470, 7, 2), swag(540, 410, 1100, 402, 820, 470, 7, 6)])
