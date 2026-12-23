"""Artasy (AA) — khung 6 "Five minutes, one page" (iPad 13" + iPhone 6.9").

Ý tưởng: dải chip danh mục THẬT (cắt từ ui/collection_list_V.png) được nhấc ra khỏi màn hình, nghiêng; chip "5-minutes Colorings" bật
lên to hơn, viền hồng. Từ đó ba trang tranh bung ra theo nhịp: trang trắng -> tô dở -> tô xong (nhanh, nhẹ, một trang xong).
Chip nhấn dựng lại bằng vector (Manrope, đúng kích thước/màu chip gốc) để phóng to vẫn sắc nét.
Chạy: PYTHONIOENCODING=utf-8 python build_s4_6.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402
from callout_lib import crop_asset  # noqa: E402

SRC = "ui/collection_list_V.png"
# hình học chip "5-minutes Colorings" trong ảnh nguồn 2304x3072
CHIP = dict(x0=1236, x1=1688, y0=252, y1=350)
CHIP_CX, CHIP_CY = (CHIP["x0"] + CHIP["x1"]) / 2, (CHIP["y0"] + CHIP["y1"]) / 2
CHIP_W, CHIP_H = CHIP["x1"] - CHIP["x0"], CHIP["y1"] - CHIP["y0"] + 1
INK = "#3E3B47"
# nền indigo đậm hơn kit.BG["indigo"] một nấc (cùng họ) để chữ nhấn hồng-đào đạt tương phản >= 3,0
BG_INDIGO = "linear-gradient(176deg,#5C47CF 0%,#4B39B8 48%,#2D2383 100%)"

ARTS = {  # (line, color, bbox alpha) — 22/10 tối: mỗi tranh chỉ xuất hiện 1 lần cả bộ; trang đơn giản cho "5-minute coloring"
    "mug": ("art/1710140001_line.png", "art/1710140001__vivid.png", (72, 64, 1928, 1952)),
    "waffle": ("art/2830260001_line.png", "art/2830260001__vivid.png", (264, 328, 1810, 1718)),
    "rabbit": ("art/3190030001_line.png", "art/3190030001__vivid.png", (212, 104, 1892, 1884)),
}

# thông số riêng từng khổ (toạ độ px của khung ảnh cuối)
CFG = {
    "ipad": dict(
        crop=(70, 232, 2212, 380), s=0.88, rcx=1032, rcy=1130, rrot=-3.5, hi=1.7, hi_dx=-37, hi_dy=-30, hi_rot=2.2,
        dev=("ipad", "ui/collection_list_V.png", 252, 864, 1560, 0),
    ),
    "iphone": dict(
        crop=(780, 232, 2210, 380), s=1.0, rcx=645, rcy=905, rrot=-5, hi=2.0, hi_dx=-40, hi_dy=-26, hi_rot=2.6,
        dev=("iphone", "ui_s2/m_home_top.png", 100, 975, 1090, 0),
    ),
}


def paint(d, W, H, width, color, opacity, seed, z=3, scale=60):
    """Vệt cọ sơn khô viền, phủ đúng khung ảnh W x H."""
    fid = f"s46p{seed}"
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;pointer-events:none;z-index:{z}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="-300" y="-300" width="{W + 600}" height="{H + 600}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{opacity}" stroke-width="{width}" fill="none" stroke-linecap="round" filter="url(#{fid})"/></svg>')


def rot_pt(cx, cy, dx, dy, deg):
    a = math.radians(deg)
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


def ribbon(cfg, tag):
    """Dải chip thật nhấc ra (nghiêng). Trả (html, vị trí tâm chip 5-minutes trên khung ảnh cuối)."""
    x0, y0, x1, y1 = cfg["crop"]
    src = crop_asset(SRC, cfg["crop"], f"s46_strip_{tag}")
    s, b = cfg["s"], 12
    wi, hi_ = (x1 - x0) * s, (y1 - y0) * s
    W, H = wi + 2 * b, hi_ + 2 * b
    cx, cy, rot = cfg["rcx"], cfg["rcy"], cfg["rrot"]
    html = (f'<div style="position:absolute;left:{cx - W / 2:.1f}px;top:{cy - H / 2:.1f}px;width:{W:.1f}px;height:{H:.1f}px;transform:rotate({rot}deg);z-index:48;'
            f'background:#fff;border-radius:46px;padding:{b}px;box-shadow:0 56px 90px -20px rgba(30,5,70,.6),0 14px 34px rgba(30,5,70,.3)">'
            f'<img src="{src}" style="width:100%;height:100%;display:block;border-radius:36px"></div>')
    lx = b + (CHIP_CX - x0) * s - W / 2 + cfg["hi_dx"]
    ly = b + (CHIP_CY - y0) * s - H / 2 + cfg["hi_dy"]
    px, py = rot_pt(cx, cy, lx, ly, rot)
    return html, (px, py)


def chip_hi(cx, cy, k, rot, z=52):
    """Chip 'Chip 5-minutes Colorings' dựng lại vector đúng tỉ lệ chip gốc (452x99, chữ Manrope #3E3B47), viền hồng + quầng sáng, phóng k lần."""
    w, h = CHIP_W * k, CHIP_H * k
    fs = 39.2 * k
    ring = 13 * k
    rays = ""
    for ang, r0, r1 in ((-62, 0.62, 0.74), (-34, 0.74, 0.88), (-90, 0.5, 0.64)):
        a = math.radians(ang)
        rays += (f'<line x1="{w / 2 + math.cos(a) * w * r0 * 0.62:.1f}" y1="{h / 2 + math.sin(a) * h * r0 * 1.9:.1f}" '
                 f'x2="{w / 2 + math.cos(a) * w * r1 * 0.62:.1f}" y2="{h / 2 + math.sin(a) * h * r1 * 1.9:.1f}"/>')
    return (f'<div style="position:absolute;left:{cx - w / 2:.1f}px;top:{cy - h / 2:.1f}px;width:{w:.1f}px;height:{h:.1f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:999px;display:flex;align-items:center;justify-content:center;'
            f'font-family:Manrope,sans-serif;font-weight:500;font-size:{fs:.1f}px;color:{INK};white-space:nowrap;letter-spacing:0;'
            f'box-shadow:0 0 0 {ring:.1f}px #F084A4,0 0 0 {ring + 7 * k:.1f}px rgba(255,255,255,.95),0 0 {70 * k:.0f}px {10 * k:.0f}px rgba(240,132,164,.7),'
            f'0 {50 * k:.0f}px {70 * k:.0f}px -{14 * k:.0f}px rgba(30,5,70,.6)">5-minute Colorings</div>')


def tape(w, h, color, rot, z=3):
    return (f'<div style="position:absolute;left:50%;top:{-h / 2 + 6}px;margin-left:{-w / 2}px;width:{w}px;height:{h}px;background:{color};opacity:.9;transform:rotate({rot}deg);z-index:{z};'
            f'clip-path:polygon(0 8%,3% 0,7% 12%,11% 0,15% 10%,100% 0,97% 20%,100% 38%,96% 55%,100% 74%,97% 100%,85% 88%,70% 100%,0 92%,3% 70%,0 50%,4% 30%);'
            f'box-shadow:0 6px 14px rgba(20,5,60,.2)"></div>')


def page_card(kind, art, x, y, S, rot, z, tape_color, tape_rot=-3, uid="a", seed=4):
    """Thẻ trang tranh khung trắng (S = cạnh ngoài, x,y = góc trái-trên trước khi xoay). kind: 'line' | 'half' | 'done'."""
    line, col, (bx0, by0, bx1, by1) = ARTS[art]
    side = max(bx1 - bx0, by1 - by0) * 1.03
    vx, vy = (bx0 + bx1) / 2 - side / 2, (by0 + by1) / 2 - side / 2
    defs = mask_attr = ""
    if kind == "half":
        defs = (f'<defs><filter id="e{uid}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="2" seed="{seed}" result="n1"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="95" xChannelSelector="R" yChannelSelector="G" result="d1"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.09 0.012" numOctaves="2" seed="9" result="n2"/>'
                f'<feDisplacementMap in="d1" in2="n2" scale="30" xChannelSelector="R" yChannelSelector="G"/></filter>'
                f'<mask id="m{uid}" maskUnits="userSpaceOnUse" x="-400" y="-400" width="2900" height="2900"><g filter="url(#e{uid})" fill="#fff">'
                f'<path d="M720,-200 C720,200 690,520 750,860 S920,1260 880,1640 S840,1960 880,2300 L2500,2300 L2500,-200 Z"/></g></mask></defs>')
        mask_attr = f' mask="url(#m{uid})"'
    img_line = f'<image href="{line}" x="0" y="0" width="2048" height="2048"/>'
    img_col = f'<image href="{col}" x="0" y="0" width="2048" height="2048"{mask_attr}/>'
    layers = img_line if kind == "line" else (img_line + img_col if kind == "half" else img_col)
    pad = round(S * 0.04)
    svg = (f'<svg viewBox="{vx:.0f} {vy:.0f} {side:.0f} {side:.0f}" style="width:100%;height:100%;display:block;border-radius:{S * .06:.0f}px;background:#fff" preserveAspectRatio="xMidYMid slice">'
           f'{defs}{layers}</svg>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{S}px;height:{S}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:0;padding:{pad}px;background:#fff;border-radius:{S * .1:.0f}px;'
            f'box-shadow:0 {S * .11:.0f}px {S * .18:.0f}px -{S * .04:.0f}px rgba(30,5,70,.6),0 16px 38px rgba(30,5,70,.28)">{svg}</div>'
            f'{tape(S * .38, S * .11, tape_color, tape_rot)}</div>')


def build(dev):
    c = kit.copy(6)
    d = kit.DEV[dev]
    W, H = d["W"], d["H"]
    cfg = CFG[dev]
    body, (hcx, hcy) = ribbon(cfg, dev)
    kind, ui, dx, dy, dw, drot = cfg["dev"]
    body = kit.device(kind, ui, dx, dy, dw, rot=drot) + body
    body += chip_hi(hcx, hcy, cfg["hi"], cfg["rrot"] + cfg["hi_rot"])
    hw = CHIP_W * cfg["hi"] / 2
    if dev == "ipad":
        # vệt cọ nền (sau máy, lộ ra ở mép)
        body += paint("M -60 1330 C 600 1250, 1400 1110, 2140 880", W, H, 210, "#F084A4", .92, 5)
        body += paint("M -60 2430 C 300 2390, 700 2340, 1000 2260", W, H, 150, "#FFB347", .95, 8)
        body += paint("M 1050 2710 C 1450 2700, 1800 2610, 2120 2440", W, H, 170, "#C0B2E3", .95, 11)
        # ba trang: trắng -> tô dở -> tô xong
        body += page_card("line", "mug", 70, 1880, 560, -7, 40, "#F6A596", -4, uid="ia")
        body += page_card("done", "waffle", 700, 2010, 600, 3, 42, "#B1D7F3", 2, uid="ib")
        body += page_card("done", "rabbit", 1340, 1620, 640, 6, 44, "#FFD71C", 3, uid="ic")
        body += (kit.sparkle(1960, 850, 110, "#fff", 8) + kit.sparkle(110, 900, 80, "#FFE5E4", -10, .95)
                 + kit.sparkle(1930, 2560, 96, "#fff", 12) + kit.sparkle(640, 1760, 70, "#FFE5E4", 0, .9)
                 + kit.dot(1890, 1480, 24, "#F084A4") + kit.dot(60, 1740, 22, "#F59F84") + kit.dot(1000, 2690, 20, "#9EC582")
                 + kit.dot(1880, 930, 18, "#FFE5E4") + kit.dot(180, 2640, 24, "#C0B2E3"))
        body += (kit.sparkle(hcx - hw - 30, hcy + 130, 64, "#FFE5E4", -8, .95, 60) + kit.sparkle(hcx + hw - 60, hcy + 150, 44, "#fff", 0, .9, 60)
                 + kit.dot(hcx + hw + 120, hcy + 190, 20, "#F59F84", .98, 60) + kit.dot(hcx + hw + 190, hcy + 260, 13, "#9EC582", .98, 60))
        glows = kit.glow(-200, 900, 2500, 1900, "rgba(240,132,164,.55)", .5)
    else:
        body += paint("M -60 1000 C 400 960, 900 880, 1360 760", W, H, 150, "#F084A4", .92, 5)
        body += paint("M -60 2330 C 300 2300, 600 2250, 900 2200", W, H, 110, "#FFB347", .95, 8)
        body += paint("M 700 2760 C 950 2740, 1150 2680, 1340 2540", W, H, 120, "#C0B2E3", .95, 11)
        body += page_card("line", "mug", -70, 2040, 430, -8, 40, "#F6A596", -4, uid="pa")
        body += page_card("done", "waffle", 300, 2290, 470, 3, 42, "#B1D7F3", 2, uid="pb")
        body += page_card("done", "rabbit", 800, 1860, 490, 7, 44, "#FFD71C", 3, uid="pc")
        body += (kit.sparkle(1180, 640, 80, "#fff", 8) + kit.sparkle(80, 700, 56, "#FFE5E4", -10, .95)
                 + kit.sparkle(1210, 2120, 70, "#fff", 12)
                 + kit.dot(1230, 1500, 18, "#F084A4") + kit.dot(46, 1900, 16, "#F59F84") + kit.dot(690, 2740, 16, "#9EC582"))
        body += (kit.sparkle(hcx + hw - 20, hcy - 160, 84, "#fff", 8, 1, 60) + kit.sparkle(hcx - hw + 10, hcy + 150, 56, "#FFE5E4", -8, .95, 60))
        glows = kit.glow(-100, 700, 1500, 1700, "rgba(240,132,164,.55)", .5)
    return kit.page("6_five-minutes", dev, BG_INDIGO, glows, body, c["title"], c["sub"])


if __name__ == "__main__":
    which = sys.argv[1:] or ["ipad", "iphone"]
    for dv in which:
        build(dv)
