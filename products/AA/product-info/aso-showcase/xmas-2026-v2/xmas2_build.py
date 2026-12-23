#!/usr/bin/env python3
"""Bộ Giáng sinh v2 — cảnh đêm tuyết. Chạy: PYTHONIOENCODING=utf-8 python xmas2_build.py [khung ...] [--dev ipad|iphone]. Ra: set5/<dev>/<n>_<slug>.png"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas2_lib import *  # noqa: E402,F401,F403
from xmas2_lib import kit, X, C, el, card, flakes, sparkles, pill_label, hang, page2  # noqa: E402
from xmas_frames_b import palette_card, toggle, dotted, bristle_svg  # noqa: E402

DECK = json.load(open(HERE / "copy_deck_xmas.json", encoding="utf-8"))
SIZE = {"ipad": (2064, 2752), "iphone": (1290, 2796)}
PAL2 = json.load(open(HERE / "palettes_xmas.json", encoding="utf-8"))


def txt(n):
    return next(s for s in DECK["slots"] if s["n"] == n)


def art(code, line=False):
    return f"art_s/{code}{'_line' if line else ''}.png"


def pegs(cx, y, w, rot=0, z=44):
    """Hai chiếc kẹp gỗ giữ thẻ vào dây phơi."""
    out = ""
    for dx in (-w * .22, w * .22):
        out += (f'<div style="position:absolute;left:{cx + dx - 22}px;top:{y - 40}px;width:44px;height:96px;border-radius:10px;background:linear-gradient(90deg,#E9C58E,#C8964F);'
                f'box-shadow:0 10px 14px rgba(20,4,70,.4);z-index:{z};transform:rotate({rot}deg)"><div style="position:absolute;left:19px;top:34px;width:6px;height:56px;background:rgba(80,40,10,.35);border-radius:3px"></div></div>')
    return out


# ───────────────── khung 1 — HOOK ─────────────────
def f1(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][0]
    if dev == "ipad":
        dv = kit.device("ipad", "ui/brush_V_xmas.png", 290, 850, 1480, rot=0, art=("art/1840280001_line.png", "art/1840280001.png"), reveal=True, z=28)
        body = (dv + C("wheel_tablet_xmas", 1030, H - 300, 1120, z=34, shadow="0 -12px 40px rgba(20,4,70,.4)")
                + X("xmas_tree", 150, 2000, 600, rot=-3, z=12) + X("snowman", 1850, 2250, 520, rot=4, z=30)
                + X("gift_red", 300, 2610, 300, rot=-6, z=36) + X("gift_gold", 520, 2690, 220, rot=7, z=36) + X("gift_blue", 1560, 2670, 240, rot=-8, z=36)
                + X("candy_cane", 1960, 2640, 280, rot=-10, z=36) + X("lollipop", 1700, 2560, 200, rot=14, z=35) + X("gingerbread_man", 80, 2640, 210, rot=-12, z=36)
                + hang("bauble_red", 120, 420, 200, 0, z=38) + hang("bauble_gold", 1950, 380, 180, 0, z=38) + hang("star_gold", 1780, 300, 150, 0, z=38, dy=.3)
                + hang("bell", 260, 330, 150, 0, z=38, dy=.38)
                + X("holly", 1970, 880, 240, rot=-14, z=30) + X("pine_branch", 40, 980, 420, rot=-70, z=10)
                + sparkles([(1550, 830, 60, "#fff", 0, .95), (200, 860, 50, "#FFE9B8", 12, .9), (1050, 2380, 56, "#fff", 0, .9)]))
        moon_at = (1850, 1000, 86)
    else:
        dv = kit.device("iphone", "ui/m_color_default_xmas.png", 140, 760, 1010, rot=0, art=("art/1840280001_line.png", "art/1840280001.png"), reveal=True, z=28)
        body = (dv
                + X("xmas_tree", 90, 2150, 420, rot=-3, z=12) + X("snowman", 1160, 2380, 360, rot=4, z=40)
                + X("gift_red", 190, 2680, 220, rot=-6, z=40) + X("gift_gold", 370, 2730, 160, rot=7, z=40) + X("gift_blue", 960, 2720, 180, rot=-8, z=40)
                + X("candy_cane", 1220, 2700, 200, rot=-10, z=40) + X("gingerbread_man", 30, 2760, 130, rot=-12, z=40)
                + hang("bauble_red", 90, 380, 150, 0, z=38) + hang("bauble_gold", 1200, 350, 140, 0, z=38)
                + X("holly", 1210, 900, 180, rot=-14, z=30)
                + sparkles([(1120, 830, 44, "#fff", 0, .95), (100, 880, 40, "#FFE9B8", 12, .9)]))
        moon_at = (1170, 1040, 62)
    return page2("1_hook", dev, "night", body, t["title"], t["sub"], moon_at=moon_at, y_front=int(H * .885), pine_seed=3)


# ───────────────── khung 2 — BẢNG MÀU NOEL ─────────────────
def f2(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][1]
    rows = [("1830030001__xp_CandyCane", "Candy Cane", "#B41332"), ("1830030001__xp_Evergreen", "Evergreen", "#2F6B4A"), ("1830030001__xp_FrostedNight", "Frosted Night", "#33498F")]
    body = ""
    if dev == "ipad":
        rope = ('<svg style="position:absolute;left:0;top:0;width:2064px;height:1200px;z-index:30;pointer-events:none" viewBox="0 0 2064 1200">'
                '<path d="M-20,960 Q1032,1040 2084,960" fill="none" stroke="#E9D9B0" stroke-width="9" stroke-linecap="round" style="filter:drop-shadow(0 8px 8px rgba(20,4,70,.4))"/></svg>')
        body += rope
        xs = [350, 1032, 1714]
        for i, (code, name, tag) in enumerate(rows):
            cx = xs[i]
            t_ = (cx + 20) / 2104
            ry = 960 + 160 * t_ * (1 - t_)
            cw = 590
            cy = ry + 30 + cw / 2
            body += card(art(code), cx, cy, cw, rot=[-3, 2, -2.5][i], bg="#FFF6EA", z=34 + i, pad=22)
            body += pegs(cx, ry, cw, rot=[-3, 2, -2.5][i])
            body += palette_card(cx + [8, 0, -8][i], cy + cw / 2 + 290, 640, name, [2, -2, 2][i], z=36 + i, tag_bg=tag).replace("PAL[", "PAL[")
        body += toggle(1032, 2230, 1000)
        body += (X("xmas_tree", 180, 2330, 560, rot=-3, z=12) + X("snowman", 1870, 2380, 470, rot=4, z=40) + X("penguin", 1560, 2580, 240, rot=-4, z=40)
                 + X("gift_red", 470, 2650, 260, rot=-6, z=40) + X("gift_gold", 680, 2700, 190, rot=8, z=40) + X("candy_cane", 1280, 2640, 240, rot=10, z=40)
                 + X("holly", 1990, 1140, 200, rot=-12, z=40) + X("poinsettia", 90, 1180, 230, rot=-10, z=40)
                 + hang("bauble_green", 100, 400, 170, 0, z=38) + hang("bauble_red", 1960, 370, 180, 0, z=38) + hang("star_gold", 1790, 280, 130, 0, z=38, dy=.3))
    else:
        ys = [1080, 1640, 2200]
        xs = [(300, 905), (990, 385), (300, 905)]
        for i, (code, name, tag) in enumerate(rows):
            ax, px = xs[i]
            body += card(art(code), ax, ys[i], 490, rot=[-4, 4, -3][i], bg="#FFF6EA", z=34 + i, pad=18, tape="washi_red" if i != 1 else "washi_green", tape_rot=[-8, 6, -5][i])
            body += palette_card(px, ys[i] + (28 if i != 1 else -8), 650, name, [3, -3, 3][i], z=36 + i, tag_bg=tag)
        body += toggle(645, 2560, 820)
        body += (X("xmas_tree", 110, 2650, 330, rot=-3, z=12) + X("snowman", 1170, 2580, 300, rot=4, z=40) + X("gift_red", 420, 2720, 170, rot=-6, z=40)
                 + X("candy_cane", 920, 2700, 170, rot=10, z=40) + X("holly", 1200, 830, 160, rot=-12, z=40) + X("poinsettia", 80, 830, 170, rot=-10, z=40)
                 + hang("bauble_green", 90, 340, 130, 0, z=38) + hang("bauble_red", 1210, 320, 140, 0, z=38))
    return page2("2_palette", dev, "indigo", body, t["title"], t["sub"], y_front=int(H * .895), pine_seed=5)


# ───────────────── khung 3 — COLOR PEEK ─────────────────
def f3(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][2]
    RED, GREEN, GOLD = "#C8102E", "#2E7D5B", "#F2B84B"
    if dev == "ipad":
        x0, y0, wd = 60, 1080, 1400
        k = wd / 2300
        wx, wy = x0 + 1662 * k, y0 + 2612 * k
        dv = kit.device("ipad", "ui/brush_V_xmas.png", x0, y0, wd, rot=0, art=("art/1830080001_line.png", "art/1830080001.png"), reveal=False, z=28)
        cw, cx, cy = 800, 1490, 1330
        trail = [(cx - 330, cy + 400), (cx - 400, cy + 640), (wx + 160, wy - 380), (wx + 40, wy - 120), (wx, wy - 40)]
        dots = [(cx - 345, cy + 470, RED, 62), (cx - 405, cy + 760, GREEN, 56), (wx + 120, wy - 330, GOLD, 52)]
        body = (dv + card(art("1830080001"), cx, cy, cw, rot=5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=8, pad=26)
                + pill_label("Color Peek", cx - 190, cy - cw / 2 - 28, rot=5, size=58, z=48, bg="#fff")
                + X("snowman", 1850, 2400, 460, rot=4, z=40) + X("xmas_tree", 1760, 2050, 360, rot=3, z=12)
                + X("wreath", 1940, 900, 250, rot=10, z=42) + X("gift_red", 1500, 2660, 250, rot=-6, z=41) + X("stocking", 120, 960, 190, rot=-14, z=42)
                + X("mitten", 1920, 2700, 170, rot=18, z=41)
                + hang("bauble_gold", 130, 400, 180, 0, z=38) + hang("bauble_red", 1960, 330, 170, 0, z=38)
                + X("holly", 1100, 960, 200, rot=8, z=30))
    else:
        x0, y0, wd = 380, 900, 850
        k = wd / 1350
        dv = kit.device("iphone", "ui/m_color_default_xmas.png", x0, y0, wd, rot=0, art=("art/1830080001_line.png", "art/1830080001.png"), reveal=False, z=28)
        cw, cx, cy = 600, 360, 1230
        wx, wy = x0 + 0.5 * 1206 * k + 72 * k, y0 + 2540 * k
        trail = [(cx + 60, cy + 380), (cx + 160, cy + 620), (cx + 280, cy + 900), (wx - 60, wy - 220), (wx, wy - 120)]
        dots = [(cx + 80, cy + 440, RED, 50), (cx + 180, cy + 700, GREEN, 46), (cx + 330, cy + 980, GOLD, 42)]
        body = (dv + card(art("1830080001"), cx, cy, cw, rot=-5, bg="#FFF6EA", z=40, tape="washi_green", tape_rot=-8, pad=20)
                + pill_label("Color Peek", cx - 110, cy - cw / 2 - 26, rot=-5, size=46, z=48, bg="#fff")
                + X("snowman", 1170, 1980, 300, rot=4, z=40) + X("wreath", 1190, 920, 190, rot=10, z=42) + X("stocking", 90, 960, 150, rot=-14, z=42)
                + X("xmas_tree", 110, 2100, 300, rot=-3, z=12) + X("gift_red", 130, 2640, 190, rot=-6, z=41)
                + hang("bauble_gold", 120, 360, 140, 0, z=38) + hang("bauble_red", 1200, 330, 140, 0, z=38))
    d = "M" + " L".join(f"{x},{y}" for x, y in trail)
    body += dotted(d, W, H)
    for x, y, c, r in dots:
        body += (f'<div style="position:absolute;left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:{c};border:{r * .22:.0f}px solid #fff;box-shadow:0 12px 24px rgba(20,4,70,.45);z-index:46"></div>')
    return page2("3_color-peek", dev, "plum", body, t["title"], t["sub"], y_front=int(H * .9), pine_seed=7, moon_at=(260, 1000, 70) if dev == "ipad" else None)


# ───────────────── khung 4 — CỌ TRONG CỐC CACAO ─────────────────
def f4(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][3]
    import math
    RED, GREEN, GOLD, PINK = "#D8434F", "#3F9A62", "#F2B84B", "#F084A4"
    if dev == "ipad":
        mug = (1032, 2230, 940)
        tools = [("brush_soft", 150, -34, (0, 1)), ("texture_snow", 230, -12, (0, 1)), ("grain", 160, 10, (0, 1)), ("brush", 130, 32, (0, 1))]
        base_x, base_y, mw = mug
        tips = []
        body = ""
        for n, w, ang, hue in tools:
            iw, ih = (Image.open(HERE / "ui_el/cut" / f"{n}.png").size)
            length = w * ih / iw
            # tâm công cụ nằm trên đường nghiêng, chân chìm trong cốc
            r_ = math.radians(ang)
            cx = base_x + math.sin(r_) * (length / 2 - 140)
            cy = base_y - 130 - math.cos(r_) * (length / 2 - 140)
            tips.append((base_x + math.sin(r_) * (length - 140), base_y - 130 - math.cos(r_) * (length - 140)))
            body += C(n, cx, cy, w, rot=ang, z=30)
        # nét cọ lông từ đầu cọ toả ra
        rows = [(tips[0][0] - 20, tips[0][1] - 10, 170, 960, -260, 130, RED, 3), (tips[1][0] - 10, tips[1][1] - 10, 520, 1060, -180, 120, GOLD, 5),
                (tips[2][0] + 10, tips[2][1] - 10, 1540, 1060, 180, 120, GREEN, 7), (tips[3][0] + 20, tips[3][1] - 10, 1900, 960, 260, 130, PINK, 9)]
        strokes = bristle_svg(rows, W, H, z=20)
        body = (strokes + body + X("cocoa_mug", base_x, base_y, mw, z=36) + el("xel/snow_ribbon.png", 1450, 1480, 700, rot=-14, z=18, shadow="0 14px 18px rgba(20,4,70,.35)")
                + X("snowman", 230, 2400, 420, rot=-4, z=40) + X("penguin", 1850, 2500, 300, rot=4, z=40) + X("gift_red", 1560, 2680, 220, rot=6, z=40)
                + X("candy_cane", 470, 2660, 220, rot=-10, z=40) + X("star_cookie", 640, 2700, 150, rot=-8, z=40) + X("pinecone", 1400, 2700, 150, rot=20, z=40)
                + hang("bauble_red", 110, 400, 170, 0, z=38) + hang("bauble_gold", 1960, 380, 170, 0, z=38) + hang("bell", 1780, 320, 130, 0, z=38, dy=.38)
                + X("holly", 1960, 1760, 200, rot=-12, z=15) + X("poinsettia", 100, 1500, 200, rot=10, z=15))
    else:
        mug = (645, 2330, 760)
        tools = [("brush_soft", 120, -34, (0, 1)), ("texture_snow", 180, -12, (0, 1)), ("grain", 124, 10, (0, 1)), ("brush", 100, 32, (0, 1))]
        base_x, base_y, mw = mug
        tips = []
        body = ""
        for n, w, ang, hue in tools:
            iw, ih = (Image.open(HERE / "ui_el/cut" / f"{n}.png").size)
            length = w * ih / iw
            r_ = math.radians(ang)
            cx = base_x + math.sin(r_) * (length / 2 - 120)
            cy = base_y - 110 - math.cos(r_) * (length / 2 - 120)
            tips.append((base_x + math.sin(r_) * (length - 120), base_y - 110 - math.cos(r_) * (length - 120)))
            body += C(n, cx, cy, w, rot=ang, z=30)
        rows = [(tips[0][0] - 10, tips[0][1] - 10, 150, 1040, -200, 90, RED, 3), (tips[1][0] - 10, tips[1][1] - 10, 400, 1150, -150, 84, GOLD, 5),
                (tips[2][0] + 10, tips[2][1] - 10, 900, 1150, 150, 84, GREEN, 7), (tips[3][0] + 10, tips[3][1] - 10, 1160, 1040, 200, 90, PINK, 9)]
        strokes = bristle_svg(rows, W, H, z=20)
        body = (strokes + body + X("cocoa_mug", base_x, base_y, mw, z=36) + el("xel/snow_ribbon.png", 650, 1500, 560, rot=-12, z=18, shadow="0 14px 18px rgba(20,4,70,.35)")
                + X("snowman", 130, 2560, 300, rot=-4, z=40) + X("penguin", 1190, 2640, 220, rot=4, z=40)
                + X("gift_red", 1000, 2740, 160, rot=6, z=40) + X("candy_cane", 330, 2720, 160, rot=-10, z=40)
                + hang("bauble_red", 90, 380, 140, 0, z=38) + hang("bauble_gold", 1200, 350, 140, 0, z=38))
    return page2("4_brushes", dev, "plum", body, t["title"], t["sub"], y_front=int(H * .905), pine_seed=9)


# ───────────────── khung 5 — Ô CỬA TRANG NOEL ─────────────────
def window(cx, cy, w, code, frame="#C8102E", rot=0, z=34):
    """Ô cửa kiểu lịch Advent: khung gỗ đỏ/xanh + sao vàng, bên trong là trang tô."""
    pad = w * .06
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w / 2:.0f}px;width:{w:.0f}px;height:{w:.0f}px;transform:rotate({rot}deg);z-index:{z};background:{frame};'
            f'border-radius:{w * .1:.0f}px;padding:{pad:.0f}px;box-shadow:0 50px 80px -20px rgba(20,4,70,.55),0 12px 26px rgba(20,4,70,.3),inset 0 0 0 {w * .014:.0f}px rgba(255,255,255,.55)">'
            f'<div style="width:100%;height:100%;border-radius:{w * .05:.0f}px;overflow:hidden;background:#FFF6EA;box-shadow:inset 0 0 0 4px rgba(0,0,0,.12)"><img src="{art(code)}" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>'
            + X("star_gold", cx, cy - w / 2 - w * .02, w * .2, rot=rot * 2, z=z + 3, shadow="0 8px 10px rgba(20,4,70,.4)"))


def f5(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][4]
    A = ["1810070001", "1810090001", "1840200001", "1840230001"]
    F = ["#C8102E", "#2F6B4A", "#2F6B4A", "#C8102E"]
    if dev == "ipad":
        w = 700
        pos = [(580, 1240, -2.5), (1480, 1280, 2), (610, 2000, 2), (1470, 2040, -2)]
        body = "".join(window(x, y, w, A[i], F[i], r, 34 + i) for i, (x, y, r) in enumerate(pos))
        body += (X("wreath", 1030, 1640, 330, rot=0, z=46) + card(art("1820040001"), 1760, 2350, 360, rot=8, bg="#E6F2FF", z=44, tape="washi_red", tape_rot=8, tape_w=150, pad=14)
                 + X("snowman", 150, 2400, 420, rot=-4, z=40) + X("gift_red", 780, 2650, 240, rot=-6, z=41) + X("gift_gold", 980, 2700, 190, rot=8, z=41) + X("candy_cane", 1200, 2640, 220, rot=10, z=41)
                 + X("stocking", 150, 1000, 190, rot=-12, z=40) + X("cocoa_mug", 1930, 1000, 220, rot=8, z=40)
                 + hang("bauble_red", 120, 400, 180, 0, z=38) + hang("bauble_gold", 1960, 390, 170, 0, z=38) 
                 + X("poinsettia", 1960, 1780, 220, rot=14, z=40) + X("pinecone", 1560, 2700, 150, rot=18, z=41))
    else:
        w = 540
        pos = [(340, 1290, -2.5), (950, 1310, 2), (350, 1950, 2), (940, 1980, -2)]
        body = "".join(window(x, y, w, A[i], F[i], r, 34 + i) for i, (x, y, r) in enumerate(pos))
        body += (X("wreath", 645, 1640, 250, z=46) + card(art("1820040001"), 1000, 2440, 330, rot=8, bg="#E6F2FF", z=44, tape="washi_red", tape_rot=8, tape_w=130, pad=12)
                 + X("snowman", 150, 2480, 340, rot=-4, z=40) + X("gift_red", 540, 2700, 190, rot=-6, z=41) + X("candy_cane", 720, 2700, 170, rot=10, z=41)
                 + X("stocking", 90, 960, 140, rot=-12, z=40) + X("cocoa_mug", 1200, 960, 170, rot=8, z=40)
                 + hang("bauble_red", 110, 380, 140, 0, z=38) + hang("bauble_gold", 1190, 360, 140, 0, z=38))
    return page2("5_cozy-pages", dev, "night", body, t["title"], t["sub"], y_front=int(H * .905), pine_seed=11)


# ───────────────── khung 6 — QUẢ CẦU TUYẾT (CLOSER) ─────────────────
def globe(cx, cy, r, inner, z=30):
    """Quả cầu tuyết: kính + tuyết bên trong + đế đỏ vàng. inner = HTML đặt tuyệt đối (toạ độ trang) nằm trong quả cầu."""
    d = r * 2
    glass = (f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z};overflow:hidden;'
             f'background:linear-gradient(180deg,#4A3AA8 0%,#7B6BD8 60%,#B7A6F0 100%);box-shadow:inset 0 0 {r * .25:.0f}px rgba(255,255,255,.35),0 40px 90px rgba(10,0,50,.55)">'
             f'<div style="position:absolute;left:{-r * .3}px;top:{r * 1.28}px;width:{d * 1.6}px;height:{r}px;border-radius:50%;background:#fff;box-shadow:0 -10px 30px rgba(255,255,255,.5)"></div></div>')
    shine = (f'<div style="position:absolute;left:{cx - r * .78}px;top:{cy - r * .86}px;width:{r * .5}px;height:{r * .9}px;border-radius:50%;transform:rotate(32deg);z-index:{z + 30};'
             f'background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));filter:blur(2px)"></div>'
             f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{d}px;height:{d}px;border-radius:50%;z-index:{z + 31};box-shadow:inset 0 0 0 {max(6, r * .02):.0f}px rgba(255,255,255,.65)"></div>')
    base = (f'<div style="position:absolute;left:{cx - r * .62}px;top:{cy + r * .86}px;width:{r * 1.24}px;height:{r * .3}px;z-index:{z + 2};background:linear-gradient(180deg,#D8434F,#8E2C3B);border-radius:{r * .08}px {r * .08}px {r * .22}px {r * .22}px;'
            f'box-shadow:0 40px 70px rgba(10,0,50,.55), inset 0 6px 0 rgba(255,255,255,.35)"><div style="position:absolute;left:0;right:0;top:{r * .1}px;height:{r * .06}px;background:#F2B84B"></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:{r * .08}px;height:{r * .05}px;background:#F2B84B"></div></div>')
    return glass + inner + shine + base


def f6(dev):
    W, H = SIZE[dev]
    t = DECK["slots"][5]
    if dev == "ipad":
        cx, cy, r = 1032, 1650, 800
        inner = (card(art("1840270001"), cx, cy - 40, 780, rot=-2, bg="#FFF6EA", z=36, pad=22) + card(art("1830040001"), cx - 400, cy + 150, 500, rot=-9, bg="#FFF6EA", z=35, pad=16)
                 + card(art("1830010001"), cx + 410, cy + 150, 500, rot=8, bg="#FFF6EA", z=35, pad=16)
                 + X("xmas_tree", cx - 470, cy + 330, 230, z=33) + X("xmas_tree", cx + 480, cy + 340, 210, z=33) + X("gift_red", cx - 130, cy + 560, 190, z=37) + X("gift_gold", cx + 120, cy + 580, 160, z=37)
                 + snowfall(W, H, seed=77, y0=cy - r + 80, y1=cy + r - 40, n=50, zone=(0, 0, 0, 0), z=38, size=1.2))
        body = (globe(cx, cy, r, inner) + X("snowman", 230, 2330, 460, rot=-4, z=60) + X("penguin", 1840, 2430, 330, rot=4, z=60)
                + X("gift_blue", 520, 2690, 240, rot=-6, z=60) + X("candy_cane", 1500, 2650, 250, rot=10, z=60) + X("gingerbread_man", 1180, 2690, 190, rot=8, z=60)
                + X("poinsettia", 150, 1600, 240, rot=-10, z=60) + X("wreath", 1930, 1600, 270, rot=10, z=60)
                + hang("bauble_red", 110, 400, 180, 0, z=38) + hang("bauble_gold", 1960, 380, 170, 0, z=38) + hang("bell", 1780, 320, 130, 0, z=38, dy=.38)
                + X("stocking", 120, 2000, 190, rot=-10, z=58) + X("holly", 1960, 2060, 200, rot=-10, z=58))
    else:
        cx, cy, r = 645, 1620, 570
        inner = (card(art("1840270001"), cx, cy - 30, 520, rot=-2, bg="#FFF6EA", z=36, pad=16) + card(art("1830040001"), cx - 290, cy + 120, 340, rot=-9, bg="#FFF6EA", z=35, pad=12)
                 + card(art("1830010001"), cx + 300, cy + 120, 340, rot=8, bg="#FFF6EA", z=35, pad=12)
                 + X("xmas_tree", cx - 330, cy + 250, 150, z=33) + X("xmas_tree", cx + 340, cy + 260, 140, z=33) + X("gift_red", cx - 90, cy + 400, 130, z=37) + X("gift_gold", cx + 80, cy + 410, 110, z=37)
                 + snowfall(W, H, seed=77, y0=cy - r + 60, y1=cy + r - 30, n=36, zone=(0, 0, 0, 0), z=38, size=1.0))
        body = (globe(cx, cy, r, inner) + X("snowman", 150, 2480, 320, rot=-4, z=60) + X("penguin", 1170, 2540, 230, rot=4, z=60)
                + X("gift_blue", 430, 2720, 170, rot=-6, z=60) + X("candy_cane", 900, 2700, 180, rot=10, z=60)
                + X("poinsettia", 100, 1180, 150, rot=-10, z=60) + X("wreath", 1190, 1200, 170, rot=10, z=60)
                + hang("bauble_red", 90, 380, 140, 0, z=38) + hang("bauble_gold", 1200, 350, 140, 0, z=38))
    return page2("6_closer", dev, "indigo", body, t["title"], t["sub"], y_front=int(H * .91), pine_seed=13)


FRAMES = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6}


def main():
    args = sys.argv[1:]
    devs = ["ipad", "iphone"]
    if "--dev" in args:
        i = args.index("--dev")
        devs = [args[i + 1]]
        args = args[:i] + args[i + 2:]
    ns = [int(a) for a in args] or sorted(FRAMES)
    for n in ns:
        for d in devs:
            FRAMES[n](d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
