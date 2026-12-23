"""Bản v2 — thiết kế MỚI HOÀN TOÀN (không bám bộ hiện tại): mỗi khung là một cảnh đêm tuyết (trời tím đêm, trăng, sao, đồi tuyết, rừng thông, dây đèn),
nhân vật = tranh Noel cùng style khung đầu + element Giáng sinh dựng vector + thành phần UI thật từ Figma đã đổi màu Noel."""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image  # noqa: E402

import kit  # noqa: E402
from xmas_lib import X, C, el, card, snowfall, flakes, sparkles, pill_label, stroke_path  # noqa: E402

kit.CANVAS.update({
    "ui/brush_V_xmas.png": (348, 558, 1955, 2165),
    "ui/m_color_default_xmas.png": (144, 892, 1415, 2163),
})

SKY = {
    "night": ("#26145F", "#3F2490", "#6B46C8"),
    "indigo": ("#1D1B5E", "#32339B", "#5B63D6"),
    "plum": ("#33145B", "#58238F", "#8A47C9"),
}


def lights(W, y0=18, sag=64, arcs=4, seed=1, bulb=62, z=34):
    """Dây đèn Noel võng vắt ngang đỉnh khung: dây + bóng đèn nhiều màu (PNG element) + quầng sáng."""
    r = random.Random(seed)
    names = ["bulb_red", "bulb_gold", "bulb_blue", "bulb_green"]
    xs = [W * i / arcs for i in range(arcs + 1)]
    d = f"M{xs[0] - 20},{y0 - 20}"
    items = ""
    glow = ""
    k = 0
    for i in range(arcs):
        x0, x1 = xs[i], xs[i + 1]
        yc = y0 + sag * 2
        d += f" Q{(x0 + x1) / 2:.0f},{yc:.0f} {x1:.0f},{y0}"
        for t in (.2, .4, .6, .8):
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t ** 2 * x1
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * yc + t ** 2 * y0
            # góc tiếp tuyến để bóng đèn rủ thẳng xuống
            n = names[k % 4]
            k += 1
            items += X(n, x, y + bulb * .55, bulb, rot=r.uniform(-6, 6), z=z, shadow="0 6px 8px rgba(10,0,40,.35)")
    rope = (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{y0 + sag * 2 + bulb * 2}px;z-index:{z - 1};pointer-events:none" viewBox="0 0 {W} {y0 + sag * 2 + bulb * 2}">'
            f'<path d="{d}" fill="none" stroke="#1B0F45" stroke-width="7" stroke-linecap="round"/></svg>')
    return rope + items


def pines(W, base_y, n=9, seed=3, color="#2B1A6E", cap="#EDE4FF", hmin=260, hmax=420, z=3, op=1):
    """Hàng thông xa (bóng tối + mũ tuyết) trên đồi sau."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        x = W * (i + .5) / n + r.uniform(-40, 40)
        h = r.uniform(hmin, hmax)
        w = h * .56
        tiers = ""
        for k in range(3):
            ty = base_y - h + k * h * .27
            tw = w * (.5 + .25 * k)
            th = h * .42
            tiers += f'<polygon points="{x:.0f},{ty:.0f} {x - tw / 2:.0f},{ty + th:.0f} {x + tw / 2:.0f},{ty + th:.0f}" fill="{color}"/>'
            tiers += f'<polygon points="{x:.0f},{ty:.0f} {x - tw * .22:.0f},{ty + th * .38:.0f} {x + tw * .22:.0f},{ty + th * .38:.0f}" fill="{cap}" opacity=".85"/>'
        tiers += f'<rect x="{x - 8:.0f}" y="{base_y - h * .1:.0f}" width="16" height="{h * .12:.0f}" fill="{color}"/>'
        out.append(tiers)
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{base_y + 60}px;z-index:{z};opacity:{op};pointer-events:none" viewBox="0 0 {W} {base_y + 60}">{"".join(out)}</svg>')


def hills(W, H, y_back, y_front, z=4):
    """Hai lớp đồi tuyết: sau (tím nhạt, có thông) và trước (trắng-lavender, element snow_hill_front)."""
    back = (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:{z};pointer-events:none" viewBox="0 0 {W} {H}">'
            f'<defs><linearGradient id="hb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9B4F5"/><stop offset="1" stop-color="#8E72D8"/></linearGradient></defs>'
            f'<path d="M0,{y_back + 60} C{W * .2:.0f},{y_back - 40} {W * .42:.0f},{y_back + 70} {W * .66:.0f},{y_back + 10} S{W * .92:.0f},{y_back - 50} {W},{y_back + 20} L{W},{H} L0,{H}Z" fill="url(#hb)"/></svg>')
    front = el("xel/snow_hill_front.png", W / 2, y_front + W * .1, W * 1.05, z=z + 20, shadow="0 -14px 30px rgba(20,4,70,.25)")
    return back + front


def moon(cx, cy, r, z=2):
    return (f'<div style="position:absolute;left:{cx - r * 3}px;top:{cy - r * 3}px;width:{r * 6}px;height:{r * 6}px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,232,170,.55),rgba(255,232,170,0));z-index:{z}"></div>'
            f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:radial-gradient(circle at 35% 32%,#FFFBEA,#FFE7A8 70%,#F6C875);z-index:{z + 1};box-shadow:0 0 40px rgba(255,232,170,.5)"></div>'
            f'<div style="position:absolute;left:{cx - r * .45}px;top:{cy - r * .1}px;width:{r * .5}px;height:{r * .5}px;border-radius:50%;background:rgba(220,170,90,.35);z-index:{z + 2}"></div>'
            f'<div style="position:absolute;left:{cx + r * .15}px;top:{cy - r * .55}px;width:{r * .3}px;height:{r * .3}px;border-radius:50%;background:rgba(220,170,90,.3);z-index:{z + 2}"></div>')


def starfield(W, H, n=40, y1=None, seed=5, z=2, zone=None):
    r = random.Random(seed)
    y1 = y1 or H * .5
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(60, y1)
        if zone and zone[0] <= x <= zone[2] and zone[1] <= y <= zone[3]:
            continue
        s = r.choice([14, 18, 24, 30])
        out += kit.sparkle(x, y, s, color=r.choice(["#fff", "#FFE9B8", "#fff", "#DDE6FF"]), rot=r.choice([0, 12, -10]), op=r.uniform(.5, 1), z=z)
    return out


def hang(name, x, cy, w, string_to=0, rot=0, z=38, color="rgba(255,255,255,.75)", dy=0.4):
    """Treo một element từ trên xuống bằng dây mảnh (bóng thông, chuông, sao...)."""
    line = (f'<div style="position:absolute;left:{x - 2}px;top:{string_to}px;width:4px;height:{max(0, cy - w * dy - string_to):.0f}px;background:{color};z-index:{z - 1}"></div>')
    return line + X(name, x, cy, w, rot=rot, z=z)


def aurora(W, H, z=1):
    return (f'<div style="position:absolute;left:{-W * .1}px;top:{H * .06}px;width:{W * 1.2}px;height:{H * .22}px;background:radial-gradient(ellipse at 40% 50%,rgba(255,140,200,.30),rgba(255,140,200,0) 65%);filter:blur(30px);z-index:{z}"></div>'
            f'<div style="position:absolute;left:{W * .3}px;top:{H * .14}px;width:{W * .9}px;height:{H * .20}px;background:radial-gradient(ellipse at 50% 50%,rgba(120,230,220,.20),rgba(120,230,220,0) 65%);filter:blur(34px);z-index:{z}"></div>')


def page2(name, dev, sky, body, title, sub, hill=True, y_back=None, y_front=None, stars=True, moon_at=None, tree_row=True, pine_seed=3, snow_n=64, light_seed=1, arcs=None):
    import subprocess
    W, H = kit.DEV[dev]["W"], kit.DEV[dev]["H"]
    c0, c1, c2 = SKY[sky]
    y_back = y_back or int(H * .79)
    y_front = y_front or int(H * .88)
    bg = f"linear-gradient(180deg,{c0} 0%,{c1} 44%,{c2} 100%)"
    TZ = (W * .12, 150, W * .88, kit.DEV[dev]["sub_top"] + 150)
    parts = [f'<div class="bg" style="background:{bg}"></div>', aurora(W, H)]
    if stars:
        parts.append(starfield(W, H, n=46 if dev == "ipad" else 32, y1=H * .46, seed=pine_seed, zone=TZ))
    if moon_at:
        parts.append(moon(*moon_at))
    if tree_row:
        parts.append(pines(W, y_back + 20, n=9 if dev == "ipad" else 6, seed=pine_seed, hmin=H * .1, hmax=H * .16))
    if hill:
        parts.append(hills(W, H, y_back, y_front))
    parts.append(lights(W, y0=16, sag=46 if dev == "ipad" else 36, arcs=arcs or (4 if dev == "ipad" else 3), seed=light_seed, bulb=70 if dev == "ipad" else 54))
    parts.append(snowfall(W, H, seed=pine_seed * 7, y0=170, n=snow_n, size=1.1, z=6, zone=TZ))
    import os
    base_mode = os.environ.get("SHOWCASE_BASE") == "1"
    d = dict(kit.DEV[dev])
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AA xmas2 {name}</title><style>{kit.css(dev, d)}'
            f'h1{{top:{d["h1_top"] + (40 if dev == "ipad" else 30)}px}} .sub{{top:{d["sub_top"] + (40 if dev == "ipad" else 30)}px}}</style></head><body>'
            + "".join(parts) + f'<h1>{title}</h1><p class="sub">{sub}</p>{body}{kit.NOISE}{"<style>h1,.sub{visibility:hidden}</style>" if base_mode else ""}</body></html>')
    f = HERE / f"x2_{dev}_{name}.html"
    out = HERE / (os.environ.get("XMAS_SET", "set5") + ("_base" if base_mode else "")) / dev / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")
    r = subprocess.run([sys.executable, str(kit.REPO / "scripts" / "render_html.py"), "--html", str(f), "--out", str(out), "--width", str(W), "--height", str(H)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, name, (r.stdout + r.stderr).strip()[-90:])
    return out
