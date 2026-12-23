#!/usr/bin/env python3
"""Background Giáng sinh (không chữ, giữa khung để trống) — 2 tone: 'night' (indigo + đèn dây nhiều màu, theo ảnh inspo #3) và 'classic' (xanh thông – đỏ – vàng).
Dựng vector bằng SVG (Playwright render), nét đồ hoạ 2D mềm. Ra: out/xmas_bg_<tone>_<port|land>.png (1080x1920 / 1920x1080).
Chạy: PYTHONIOENCODING=utf-8 python bg_build.py"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

PAL = {
    "night": dict(
        sky=("#171449", "#241d68", "#33307F"), glow="#7B5BE0", ground=("#EDE6FF", "#BBA8F0"), ground_shadow="#6E58C4",
        tree=("#9ED3D6", "#4FA3A9", "#2A6F80"), snow="#FFFFFF", leaf=("#2F7A62", "#1B4F4A", "#3E9A74"),
        bulbs=["#FFA23A", "#FF5FA8", "#C964FF", "#4FE3D4", "#FFD36B", "#6FA8FF"], wire="#8E86C9",
        gifts=[("#D6404F", "#F6C9CF"), ("#2FB5B0", "#E8FFFC"), ("#E85BA3", "#FFE3F1"), ("#F0A23C", "#FFF1D2"), ("#7B5BE0", "#E6DDFF")],
        bauble=["#E5384A", "#F2B544", "#38BDB5", "#E5384A"], star="#FFE08A", dot="#FFFFFF"),
    "classic": dict(
        sky=("#0B3326", "#0F4A36", "#176147"), glow="#2E9C6C", ground=("#FFF8EA", "#E9D9B8"), ground_shadow="#B79C6B",
        tree=("#8FD49A", "#3FA36A", "#1E7048"), snow="#FFFFFF", leaf=("#1F6F46", "#0F4A33", "#3FA26B"),
        bulbs=["#E8343F", "#F7C948", "#FFFFFF", "#E8343F", "#F7C948", "#3FBF7A"], wire="#D8C28A",
        gifts=[("#D92B3A", "#FCE7C0"), ("#F2C341", "#B3262F"), ("#1F8A55", "#FCE7C0"), ("#B3262F", "#F7D774"), ("#F7F1E3", "#D92B3A")],
        bauble=["#D92B3A", "#F7C948", "#D92B3A", "#FFFFFF"], star="#FFD968", dot="#FFF3C8"),
}


def leaf(x, y, L, rot, c, mid):
    w = L * .34
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})"><path d="M0 0 C{w:.0f} {-L * .3:.0f} {w:.0f} {-L * .75:.0f} 0 {-L:.0f} C{-w:.0f} {-L * .75:.0f} {-w:.0f} {-L * .3:.0f} 0 0Z" fill="{c}"/>'
            f'<path d="M0 -4 L0 {-L * .9:.0f}" stroke="{mid}" stroke-width="{max(2, L * .03):.1f}" opacity=".55" stroke-linecap="round"/></g>')


def foliage(W, H, P, seed):
    r = random.Random(seed)
    out = ""
    base = min(W, H)
    for layer in (0, 1):
        for (cx, sgn) in ((0, 1), (W, -1)):
            for i in range(46 if layer == 0 else 30):
                rot = r.uniform(95, 178) if sgn == 1 else r.uniform(182, 265)
                L = r.uniform(.11, .20) * base * (1.15 if layer == 0 else .85)
                x = cx + sgn * r.uniform(-10, W * .26) * (1.0 if layer == 0 else .7)
                y = r.uniform(-30, H * .045)
                c = P["leaf"][0 if layer == 0 else r.choice([1, 2])] if layer == 0 else r.choice(P["leaf"])
                out += leaf(x, y, L, rot, c, P["leaf"][1])
    return out


def bulb(x, y, r, col, glow=True):
    g = f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 2.8:.0f}" fill="{col}" opacity=".30" filter="url(#bl)"/>' if glow else ""
    return (g + f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r * .78:.0f}" ry="{r:.0f}" fill="{col}"/><ellipse cx="{x - r * .25:.0f}" cy="{y - r * .3:.0f}" rx="{r * .22:.0f}" ry="{r * .34:.0f}" fill="#fff" opacity=".65"/>'
            f'<rect x="{x - r * .3:.0f}" y="{y - r * 1.25:.0f}" width="{r * .6:.0f}" height="{r * .4:.0f}" rx="2" fill="#2A2350" opacity=".85"/>')


def lights(W, H, P, seed, rows):
    r = random.Random(seed)
    out = ""
    n = 0
    for (y0, sag, arcs, tilt) in rows:
        xs = [-40 + (W + 80) * i / arcs for i in range(arcs + 1)]
        d = f"M{xs[0]:.0f},{y0 + tilt * -1}"
        for i in range(arcs):
            x0, x1 = xs[i], xs[i + 1]
            ya = y0 + tilt * (i / arcs - .5) * 2
            yb = y0 + tilt * ((i + 1) / arcs - .5) * 2
            yc = (ya + yb) / 2 + sag * 2
            d = d if i else f"M{x0:.0f},{ya:.0f}"
            d += f" Q{(x0 + x1) / 2:.0f},{yc:.0f} {x1:.0f},{yb:.0f}"
            for j in range(1, 6):
                t = j / 6
                x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t ** 2 * x1
                y = (1 - t) ** 2 * ya + 2 * (1 - t) * t * yc + t ** 2 * yb
                col = P["bulbs"][n % len(P["bulbs"])]
                n += 1
                out += bulb(x, y + 20, 13 + r.uniform(-2, 3) + (3 if W > 1500 else 0) * .0, col)
        out = f'<path d="{d}" fill="none" stroke="{P["wire"]}" stroke-width="3" opacity=".85"/>' + out
    return out


def tree(cx, base, h, w, P, seed, tilt=0, blur=0):
    r = random.Random(seed)
    n = 5
    tiers = ""
    snow = ""
    tip = base - h
    step = h / (n + .6)
    for i in range(n):
        yt = tip + i * step * .92
        yb = yt + step * 1.95
        half = w * (.38 + .62 * (i + 1) / n) / 2
        c = P["tree"][min(2, int(i / n * 3))] if i else P["tree"][0]
        # đáy lượn sóng
        d = f"M{cx:.0f},{yt:.0f} L{cx + half:.0f},{yb - 18:.0f}"
        k = 4
        for s in range(k):
            xa = cx + half - 2 * half * s / k
            xb = cx + half - 2 * half * (s + 1) / k
            d += f" Q{(xa + xb) / 2:.0f},{yb + 26:.0f} {xb:.0f},{yb - 18:.0f}"
        d += "Z"
        grad = f'<linearGradient id="tg{seed}{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["tree"][0]}"/><stop offset="1" stop-color="{P["tree"][2]}"/></linearGradient>'
        tiers += f'<defs>{grad}</defs><path d="{d}" fill="url(#tg{seed}{i})" stroke="{P["snow"]}" stroke-opacity=".28" stroke-width="3"/>'
        snow += (f'<path d="M{cx:.0f},{yt + 6:.0f} L{cx - half * .78:.0f},{yb - 36:.0f}" stroke="{P["snow"]}" stroke-width="{h * .008:.0f}" stroke-linecap="round" opacity=".55" fill="none"/>'
                 f'<path d="M{cx - half * .55:.0f},{yb - 12:.0f} Q{cx - half * .3:.0f},{yb + 14:.0f} {cx - half * .05:.0f},{yb - 8:.0f}" stroke="{P["snow"]}" stroke-width="{h * .008:.0f}" stroke-linecap="round" opacity=".4" fill="none"/>')
        # bóng
        for b in range(3):
            bx = cx + r.uniform(-half * .8, half * .8)
            by = yb - r.uniform(14, step * .9)
            br = h * r.uniform(.016, .026)
            col = P["bauble"][(i + b) % len(P["bauble"])]
            snow += (f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{br * 1.9:.0f}" fill="{col}" opacity=".28" filter="url(#bl)"/><circle cx="{bx:.0f}" cy="{by:.0f}" r="{br:.0f}" fill="{col}"/>'
                     f'<circle cx="{bx - br * .3:.0f}" cy="{by - br * .35:.0f}" r="{br * .3:.0f}" fill="#fff" opacity=".7"/>')
    trunk = f'<rect x="{cx - w * .05:.0f}" y="{base - 6:.0f}" width="{w * .10:.0f}" height="{h * .08:.0f}" fill="#5B3A2E"/>'
    st = P["star"]
    star = (f'<g transform="translate({cx:.0f} {tip - 4:.0f})"><circle r="{h * .07:.0f}" fill="{st}" opacity=".35" filter="url(#bl)"/>'
            f'<path d="M0 {-h * .05:.0f} L{h * .014:.0f} {-h * .014:.0f} L{h * .05:.0f} 0 L{h * .014:.0f} {h * .014:.0f} L0 {h * .05:.0f} L{-h * .014:.0f} {h * .014:.0f} L{-h * .05:.0f} 0 L{-h * .014:.0f} {-h * .014:.0f}Z" fill="{st}"/></g>')
    f = f' filter="url(#bb)"' if blur else ""
    return f'<g transform="rotate({tilt} {cx:.0f} {base:.0f})"{f}>{trunk}{tiers}{snow}{star}</g>'


def gift(x, y, w, h, body, rib, rot=0):
    top = h * .22
    dk = "#00000033"
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">'
            f'<rect x="0" y="{-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="5" fill="{body}"/><rect x="0" y="{-h * .35:.0f}" width="{w:.0f}" height="{h * .35:.0f}" rx="5" fill="{dk}"/>'
            f'<rect x="{-w * .04:.0f}" y="{-h - top * .45:.0f}" width="{w * 1.08:.0f}" height="{top:.0f}" rx="5" fill="{body}"/><rect x="{-w * .04:.0f}" y="{-h - top * .45:.0f}" width="{w * 1.08:.0f}" height="{top * .45:.0f}" rx="5" fill="#ffffff44"/>'
            f'<rect x="{w * .42:.0f}" y="{-h - top * .45:.0f}" width="{w * .16:.0f}" height="{h + top * .45:.0f}" fill="{rib}"/>'
            f'<path d="M{w / 2:.0f} {-h - top * .3:.0f} C{w * .1:.0f} {-h - top * 2.2:.0f} {-w * .12:.0f} {-h - top * .6:.0f} {w * .4:.0f} {-h - top * .2:.0f}Z M{w / 2:.0f} {-h - top * .3:.0f} C{w * .9:.0f} {-h - top * 2.2:.0f} {w * 1.12:.0f} {-h - top * .6:.0f} {w * .6:.0f} {-h - top * .2:.0f}Z" fill="{rib}"/>'
            f'<circle cx="{w / 2:.0f}" cy="{-h - top * .3:.0f}" r="{w * .07:.0f}" fill="{rib}"/></g>')


def gift_pile(x0, base, scale, P, flip=False, seed=1):
    r = random.Random(seed)
    items = [(0, 0, 150, 130), (140, 0, 110, 92), (-60, 0, 100, 150), (90, -92, 100, 84), (230, 0, 90, 76)]
    out = ""
    for i, (dx, dy, w, h) in enumerate(items):
        b, rb = P["gifts"][(i + seed) % len(P["gifts"])]
        sx = x0 + (-dx if flip else dx) * scale
        out += gift(sx - (w * scale if flip else 0), base + dy * scale, w * scale, h * scale, b, rb, rot=r.uniform(-6, 6))
    return out


def sparkle(x, y, s, col, op=.9):
    return f'<path d="M{x} {y - s} L{x + s * .2} {y - s * .2} L{x + s} {y} L{x + s * .2} {y + s * .2} L{x} {y + s} L{x - s * .2} {y + s * .2} L{x - s} {y} L{x - s * .2} {y - s * .2}Z" fill="{col}" opacity="{op}"/>'


def build(tone, mode):
    P = PAL[tone]
    W, H = (1080, 1920) if mode == "port" else (1920, 1080)
    r = random.Random(7)
    c0, c1, c2 = P["sky"]
    s = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset=".55" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
         f'<radialGradient id="cg" cx="50%" cy="48%" r="55%"><stop offset="0" stop-color="{P["glow"]}" stop-opacity=".42"/><stop offset="1" stop-color="{P["glow"]}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="gr" cx="50%" cy="30%" r="75%"><stop offset="0" stop-color="{P["ground"][0]}"/><stop offset="1" stop-color="{P["ground"][1]}"/></radialGradient>'
         '<filter id="bl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="9"/></filter><filter id="bb" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="2.2"/></filter>'
         '<filter id="soft"><feGaussianBlur stdDeviation="40"/></filter></defs>']
    s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#cg)"/>')
    # sao + tuyết bokeh
    for i in range(int(W * H / 14000)):
        x, y = r.uniform(0, W), r.uniform(0, H * .78)
        k = r.random()
        if k < .16:
            s.append(sparkle(round(x), round(y), r.choice([9, 13, 18]), P["star"], r.uniform(.5, .95)))
        else:
            rr = r.choice([2, 3, 4, 6, 9])
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="{P["dot"]}" opacity="{r.uniform(.3, .85):.2f}" {"filter=\"url(#bb)\"" if rr > 5 else ""}/>')
    # đồi tuyết xa (phía sau cây) + nền tuyết trước
    gy = H * (.80 if mode == "port" else .76)
    s.append(f'<path d="M0 {gy:.0f} Q{W * .25:.0f} {gy - 50:.0f} {W * .5:.0f} {gy - 14:.0f} T{W} {gy - 40:.0f} L{W} {H} L0 {H}Z" fill="{P["ground_shadow"]}" opacity=".55"/>')
    # cây hai bên
    if mode == "port":
        s.append(tree(120, H * .93, 880, 420, P, 3, tilt=-1, blur=1))
        s.append(tree(1000, H * .93, 1000, 470, P, 5, tilt=1))
    else:
        s.append(tree(230, H * .98, 880, 480, P, 3, tilt=-1, blur=1))
        s.append(tree(1700, H * .98, 960, 540, P, 5, tilt=1))
    s.append(f'<path d="M0 {gy + 40:.0f} Q{W * .3:.0f} {gy - 10:.0f} {W * .55:.0f} {gy + 24:.0f} T{W} {gy + 10:.0f} L{W} {H} L0 {H}Z" fill="url(#gr)"/>')
    # quà ở hai góc dưới
    if mode == "port":
        s.append(gift_pile(10, H - 60, 1.15, P, False, 1))
        s.append(gift_pile(W - 20, H - 40, 1.05, P, True, 3))
    else:
        s.append(gift_pile(30, H - 30, 1.25, P, False, 1))
        s.append(gift_pile(W - 40, H - 20, 1.2, P, True, 3))
    # lá + dây đèn trên cùng
    s.append(foliage(W, H, P, 11))
    rows = [(60, 36, 4, 22), (190, 44, 5, -20)] if mode == "port" else [(54, 34, 6, 14), (170, 40, 7, -12)]
    s.append(lights(W, H, P, 5, rows))
    # vignette nhẹ
    s.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/><defs><radialGradient id="vg" cx="50%" cy="50%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(s) + "</svg>"
    return svg, W, H


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for tone in PAL:
            for mode in ("port", "land"):
                svg, W, H = build(tone, mode)
                pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
                pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
                pg.wait_for_timeout(400)
                f = OUT / f"xmas_bg_{tone}_{mode}.png"
                pg.screenshot(path=str(f))
                pg.close()
                print(f.name, W, H)
        b.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
