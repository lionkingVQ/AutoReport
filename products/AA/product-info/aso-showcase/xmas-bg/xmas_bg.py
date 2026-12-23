#!/usr/bin/env python3
"""BACKGROUND Giáng sinh (chưa có chữ, chưa có UI) — bố cục CÓ CHỦ ĐÍCH, không random.
Mỗi vật đứng ở một 'ô' đã định: vùng trời trên (đèn dây + trăng + xe trượt tuyết bay), cột trái (cây thông lớn), cột phải (nhà gỗ + hàng thông lùi xa + người tuyết),
hàng dưới (xe trượt tuyết chất quà → đèn lồng → quà → kẹo gậy/quả thông). Giữa khung (tiêu đề + hero) để trống.
Chạy: PYTHONIOENCODING=utf-8 python xmas_bg.py   → bg/xmas_bg_<dev>.png + bg/xmas_bg_<dev>_guide.png"""
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image, ImageDraw  # noqa: E402

import kit  # noqa: E402
from xmas2_lib import SKY, aurora, moon, lights, hills, el, X  # noqa: E402

OUT = HERE / "bg"
OUT.mkdir(exist_ok=True)
DEV = {"ipad": (2064, 2752), "iphone": (1290, 2796)}

# ─────────── BỐ CỤC: mỗi ô = (tên element, tâm x, tâm y, rộng, góc xoay, z) ───────────
LAYOUT = {
    "ipad": dict(
        sky="night", moon=(1700, 610, 118), y_back=1900, y_front=2420,
        sleigh_fly=(1380, 640, 1000, -9), trail=[(560, 770), (700, 740), (820, 712)],
        far_pines=dict(base=1930, n=11, hmin=230, hmax=330),
        cabin=(1560, 2080, 720),
        right_pines=[(1960, 2070, 420), (1800, 2150, 320)],
        left_pines=[],
        left_tree=(240, 2060, 760),
        props=[("poinsettia", 130, 2640, 190, 0, 43), ("gift_red", 640, 2585, 280, -5, 41), ("gift_green", 870, 2630, 200, 6, 41), ("santa_hat", 650, 2415, 220, 12, 42),
               ("lantern", 1080, 2560, 170, 0, 41), ("pinecone", 1230, 2670, 120, 20, 42), ("pinecone", 1310, 2690, 90, -25, 42),
               ("candy_cane", 1450, 2600, 200, -12, 41), ("candy_cane", 1540, 2630, 180, 10, 40), ("snowman_santa", 1880, 2430, 440, 4, 43)],
        swags=dict(arcs=4, bulb=70, sag=46),
        hang=[(0.085, "bauble_red", 430, 190), (0.205, "santa_hat", 290, 170), (0.795, "bell_pair", 290, 170), (0.915, "bauble_gold", 430, 190)],
        stars=dict(dx=206, dy=168, y0=250, y1=1180, skip=(0.28, 0.72, 250, 820)),
    ),
    "iphone": dict(
        sky="night", moon=(1020, 700, 84), y_back=2060, y_front=2540,
        sleigh_fly=(840, 740, 680, -9), trail=[(380, 850), (470, 825), (550, 800)],
        far_pines=dict(base=2090, n=7, hmin=260, hmax=360),
        cabin=(950, 2200, 520),
        right_pines=[(1250, 2250, 300), (1130, 2300, 220)],
        left_pines=[],
        left_tree=(150, 2220, 500),
        props=[("poinsettia", 70, 2710, 130, 0, 43), ("gift_red", 330, 2640, 200, -5, 41), ("gift_green", 500, 2685, 140, 6, 41), ("santa_hat", 335, 2520, 170, 12, 42),
               ("lantern", 700, 2640, 120, 0, 41), ("pinecone", 820, 2715, 90, 20, 42), ("pinecone", 880, 2730, 70, -25, 42),
               ("candy_cane", 970, 2690, 140, -12, 41), ("snowman_santa", 1130, 2500, 330, 4, 43)],
        swags=dict(arcs=3, bulb=54, sag=36),
        hang=[(0.1, "bauble_red", 380, 140), (0.24, "santa_hat", 270, 130), (0.76, "bell_pair", 270, 130), (0.9, "bauble_gold", 380, 140)],
        stars=dict(dx=166, dy=170, y0=250, y1=1300, skip=(0.2, 0.8, 250, 900)),
    ),
}


def lattice_snow(W, H, y0, y1, dx, dy, zone=None):
    """Tuyết xếp theo lưới so le (có quy luật, không random): hàng chẵn lệch nửa bước, cỡ hạt lặp chu kỳ 5."""
    sizes = [7, 10, 14, 9, 12]
    ops = [.85, .6, .9, .55, .75]
    out = []
    j = 0
    y = y0
    while y < y1:
        off = (dx / 2) if j % 2 else 0
        x = off + (j * 41) % dx
        i = 0
        while x < W:
            if not (zone and zone[0] <= x <= zone[2] and zone[1] <= y <= zone[3]):
                s = sizes[(i + j) % 5]
                out.append(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{ops[(i + 2 * j) % 5]};z-index:6"></div>')
            x += dx
            i += 1
        y += dy
        j += 1
    return "".join(out)


def star_lattice(W, cfg, moon_c, z=2):
    """Sao xếp trên lưới so le; bỏ ô trùng mặt trăng và dải giữa (nơi sẽ đặt tiêu đề)."""
    out = ""
    sizes = [16, 26, 20, 32, 18]
    cols = ["#fff", "#FFE9B8", "#fff", "#DDE6FF", "#fff"]
    sk = cfg["skip"]
    j = 0
    y = cfg["y0"]
    while y < cfg["y1"]:
        x = (cfg["dx"] / 2 if j % 2 else 0) + 60
        i = 0
        while x < W:
            in_title = sk[0] * W <= x <= sk[1] * W and sk[2] <= y <= sk[3]
            near_moon = math.hypot(x - moon_c[0], y - moon_c[1]) < moon_c[2] * 2.2
            if not in_title and not near_moon:
                k = (i + j) % 5
                out += kit.sparkle(x, y, sizes[k], color=cols[k], rot=0 if k % 2 == 0 else 12, op=.55 + .09 * k, z=z)
            x += cfg["dx"]
            i += 1
        y += cfg["dy"]
        j += 1
    return out


def pine_row(W, base_y, n, hmin, hmax, color="#2B1A6E", cap="#EDE4FF", z=3):
    """Hàng thông xa đều nhịp: chiều cao lặp theo mẫu thấp–cao–vừa–cao, cách đều nhau."""
    pat = [.72, 1.0, .85, 1.0, .65, .92]
    out = []
    for i in range(n):
        x = W * (i + .5) / n
        h = hmin + (hmax - hmin) * pat[i % len(pat)]
        w = h * .56
        t = ""
        for k in range(3):
            ty = base_y - h + k * h * .27
            tw = w * (.5 + .25 * k)
            th = h * .42
            t += f'<polygon points="{x:.0f},{ty:.0f} {x - tw / 2:.0f},{ty + th:.0f} {x + tw / 2:.0f},{ty + th:.0f}" fill="{color}"/>'
            t += f'<polygon points="{x:.0f},{ty:.0f} {x - tw * .22:.0f},{ty + th * .38:.0f} {x + tw * .22:.0f},{ty + th * .38:.0f}" fill="{cap}" opacity=".85"/>'
        t += f'<rect x="{x - 8:.0f}" y="{base_y - h * .1:.0f}" width="16" height="{h * .12:.0f}" fill="{color}"/>'
        out.append(t)
    return f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{base_y + 60}px;z-index:{z};pointer-events:none" viewBox="0 0 {W} {base_y + 60}">{"".join(out)}</svg>'


def build(dev):
    W, H = DEV[dev]
    L = LAYOUT[dev]
    c0, c1, c2 = SKY[L["sky"]]
    parts = [f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,{c0} 0%,{c1} 44%,{c2} 100%)"></div>', aurora(W, H)]
    parts.append(star_lattice(W, L["stars"], L["moon"]))
    parts.append(moon(*L["moon"]))
    # xe trượt tuyết bay cắt ngang mặt trăng + vệt sao phía sau (giảm dần đều)
    sx, sy, sw, sr = L["sleigh_fly"]
    parts.append(el("xel/sleigh_flying.png", sx, sy, sw, rot=sr, z=8, shadow="0 0 18px rgba(244,197,66,.55)"))
    for k, (tx, ty) in enumerate(L["trail"]):
        parts.append(kit.sparkle(tx, ty, [44, 34, 24][k], color="#FFE9B8", rot=0, op=[.95, .8, .65][k], z=8))
    f = L["far_pines"]
    parts.append(pine_row(W, f["base"], f["n"], f["hmin"], f["hmax"], z=3))
    parts.append(hills(W, H, L["y_back"], L["y_front"]))
    # cột phải: hàng thông lùi xa + nhà gỗ
    for (x, y, w) in L["right_pines"]:
        parts.append(X("tree_snowy_b" if w > 280 else "tree_snowy_a", x, y, w, z=12, shadow="0 14px 20px rgba(20,4,70,.35)"))
    cx, cy, cw = L["cabin"]
    parts.append(el("xel/cabin.png", cx, cy, cw, z=14, shadow="0 24px 40px rgba(20,4,70,.45)"))
    # cột trái: cây thông lớn + hàng thông phía sau
    for (x, y, w) in L["left_pines"]:
        parts.append(X("tree_snowy_a", x, y, w, z=12, shadow="0 14px 20px rgba(20,4,70,.35)"))
    tx, ty, tw = L["left_tree"]
    parts.append(X("xmas_tree", tx, ty, tw, rot=-2, z=30))
    # hàng dưới: đồ tiền cảnh theo ô
    for (n, x, y, w, rot, z) in L["props"]:
        parts.append(X(n, x, y, w, rot=rot, z=z))
    # đèn dây trên đỉnh + đồ treo đối xứng
    sw_ = L["swags"]
    parts.append(lights(W, y0=16, sag=sw_["sag"], arcs=sw_["arcs"], seed=1, bulb=sw_["bulb"]))
    for (fx, n, drop, w) in L["hang"]:
        x = W * fx
        parts.append(f'<div style="position:absolute;left:{x - 2}px;top:0;width:4px;height:{drop - w * .4:.0f}px;background:rgba(255,255,255,.75);z-index:37"></div>')
        parts.append(X(n, x, drop, w, z=38))
    parts.append(lattice_snow(W, H, 170, H - 120, 206 if dev == "ipad" else 170, 150, zone=None))
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}'
            f'.grain{{position:absolute;inset:0;mix-blend-mode:soft-light;opacity:.4;pointer-events:none;z-index:60}}.spark{{position:absolute;filter:drop-shadow(0 4px 10px rgba(52,16,104,.3))}}</style></head><body>' + "".join(parts) + kit.NOISE + '</body></html>')
    f_html = HERE / f"bg_{dev}.htm"
    f_html.write_text(html, encoding="utf-8")
    out = OUT / f"xmas_bg_{dev}.png"
    r = subprocess.run([sys.executable, str(kit.REPO / "scripts" / "render_html.py"), "--html", str(f_html), "--out", str(out), "--width", str(W), "--height", str(H)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(dev, (r.stdout + r.stderr).strip()[-80:])
    return out


def guide(dev):
    """Ảnh hướng dẫn bố cục: tô mờ từng ô + nhãn."""
    W, H = DEV[dev]
    L = LAYOUT[dev]
    im = Image.open(OUT / f"xmas_bg_{dev}.png").convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    s = W / 2064
    zones = {
        "A  Đèn dây + đồ treo (đối xứng)": (0, 0, W, int(470 * (1 if dev == "ipad" else .85)), (255, 220, 120, 70)),
        "B  Trăng + xe trượt tuyết bay": (int(W * .55), int(L["sleigh_fly"][1] - 260), W, int(L["sleigh_fly"][1] + 260), (140, 180, 255, 70)),
        "C  TRỐNG: tiêu đề + hero": (int(W * .22), int(480 * (1 if dev == "ipad" else .85)), int(W * .78), int(L["y_back"] - 120), (255, 255, 255, 38)),
        "D  Cột trái: cây thông lớn": (0, int(L["left_tree"][1] - L["left_tree"][2] * .55), int(L["left_tree"][2] * .62), int(L["left_tree"][1] + L["left_tree"][2] * .55), (120, 255, 160, 70)),
        "E  Cột phải: nhà gỗ + thông lùi xa + người tuyết": (int(W * .56), int(L["cabin"][1] - L["cabin"][2] * .55), W, int(H * .93), (255, 140, 160, 70)),
        "F  Hàng dưới: xe quà → đèn lồng → quà → kẹo": (0, int(L["props"][0][2] - 260), W, H, (200, 150, 255, 60)),
    }
    for name, (x0, y0, x1, y1, col) in zones.items():
        d.rectangle([x0, y0, x1, y1], fill=col, outline=(255, 255, 255, 200), width=6)
        d.text((x0 + 16, y0 + 12), name, fill=(255, 255, 255, 255))
    g = Image.alpha_composite(im, ov).convert("RGB")
    g.save(OUT / f"xmas_bg_{dev}_guide.jpg", quality=88)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for d in (sys.argv[1:] or ["ipad", "iphone"]):
        build(d)
        guide(d)
