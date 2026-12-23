#!/usr/bin/env python3
"""Sinh TỪNG element Giáng sinh (vector, nền trong suốt) cho bộ screenshot Artasy mùa Noel -> xel/<tên>.png

Quy ước thương hiệu: nhãn dán viền trắng + bóng mềm (giống bộ v3), nét tay hơi lệch (feTurbulence nhẹ), bảng màu
= vòng màu app (#F084A4 hồng, #F59F84 đào, #9EC582 xanh, #667057 thông, #914D4E đỏ nâu, #FFE5E4 kem, #C0B2E3 tím nhạt)
+ đỏ Noel / vàng lấy từ colorway Noel đã duyệt của playable (author_xmas.P). KHÔNG dùng ảnh AI.
Chạy: PYTHONIOENCODING=utf-8 python xmas_elements.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"
OUT.mkdir(exist_ok=True)

RED, DRED = "#D8434F", "#A52D3E"
GOLD, DGOLD = "#FFD66B", "#E0A23A"
PINE, DPINE, LPINE = "#3F7A4F", "#2C5A3B", "#7DB07B"
CREAM = "#FFF6EA"
PINK, PEACH, VIO = "#F084A4", "#F59F84", "#AE61E5"

WOBBLE_T = ('<filter id="w" filterUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/>'
          '<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>')


def wrap(inner, vb="0 0 400 400", extra_defs="", w=1024, h=None):
    x0, y0, vw, vh = [float(v) for v in vb.split()]
    h = h or int(w * vh / vw)
    WOBBLE = WOBBLE_T.format(x=x0, y=y0, w=vw, h=vh)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><defs>{WOBBLE}{extra_defs}</defs>'
            f'<g filter="url(#w)">{inner}</g></svg>')


def outline(path_d, fill, stroke_w=14, extra=""):
    """viền trắng nhãn dán bao silhouette + lớp màu."""
    return (f'<path d="{path_d}" fill="#fff" stroke="#fff" stroke-width="{stroke_w}" stroke-linejoin="round" {extra}/>'
            f'<path d="{path_d}" fill="{fill}"/>')


def bauble(main, accent, pattern="band", gid="b"):
    cx, cy, r = 200, 235, 128
    defs = (f'<radialGradient id="{gid}g" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".22" stop-color="{main}"/>'
            f'<stop offset="1" stop-color="{accent}"/></radialGradient><clipPath id="{gid}c"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    pat = ""
    if pattern == "band":
        pat = f'<g clip-path="url(#{gid}c)"><rect x="60" y="215" width="280" height="34" fill="#fff" opacity=".92"/><rect x="60" y="255" width="280" height="12" fill="{GOLD}"/><rect x="60" y="197" width="280" height="12" fill="{GOLD}"/></g>'
    elif pattern == "dots":
        pat = '<g clip-path="url(#%sc)" fill="#fff" opacity=".9">' % gid + "".join(f'<circle cx="{x}" cy="{y}" r="9"/>' for x in (130, 200, 270) for y in (190, 240, 290)) + '</g>'
    elif pattern == "star":
        pat = f'<path d="M200 170 L215 215 L262 215 L224 243 L238 288 L200 261 L162 288 L176 243 L138 215 L185 215Z" fill="{GOLD}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    elif pattern == "stripe":
        pat = f'<g clip-path="url(#{gid}c)" stroke="#fff" stroke-width="16" opacity=".9"><path d="M80 130 L300 350"/><path d="M130 100 L340 310"/><path d="M60 190 L260 390"/></g>'
    cap = (f'<rect x="168" y="88" width="64" height="34" rx="8" fill="{GOLD}" stroke="#fff" stroke-width="12" paint-order="stroke"/>'
           f'<rect x="168" y="88" width="64" height="34" rx="8" fill="{GOLD}"/><rect x="168" y="100" width="64" height="8" fill="{DGOLD}" opacity=".55"/>'
           f'<path d="M200 90 C200 60 232 52 232 78" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
           f'<path d="M200 90 C200 60 232 52 232 78" fill="none" stroke="{DGOLD}" stroke-width="7" stroke-linecap="round"/>')
    ball = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#fff" stroke-width="16"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid}g)"/>' + pat +
            f'<ellipse cx="150" cy="180" rx="22" ry="38" transform="rotate(35 150 180)" fill="#fff" opacity=".55"/>')
    return wrap(ball + cap, extra_defs=defs)


def candy_cane():
    d = "M150 345 L150 165 C150 60 270 60 270 150"
    inner = (f'<path d="{d}" fill="none" stroke="#fff" stroke-width="86" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="58" stroke-linecap="butt" stroke-dasharray="26 38" stroke-dashoffset="8"/>'
             f'<path d="M132 340 L132 160" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".55"/>')
    return wrap(inner)


def holly():
    leaf = "M0 0 C20 -40 60 -52 100 -46 C90 -34 104 -28 96 -18 C108 -10 96 -2 100 8 C60 18 20 14 0 0Z"
    def L(rot, tx, ty, col):
        return f'<g transform="translate({tx} {ty}) rotate({rot})">{outline(leaf, col, 12)}<path d="M4 0 C40 -4 70 -4 94 -2" stroke="#fff" stroke-opacity=".45" stroke-width="5" fill="none"/></g>'
    berries = "".join(f'<circle cx="{x}" cy="{y}" r="27" fill="#fff"/><circle cx="{x}" cy="{y}" r="22" fill="{RED}"/><circle cx="{x - 7}" cy="{y - 8}" r="6" fill="#fff" opacity=".7"/>'
                      for x, y in ((190, 235), (228, 262), (170, 275)))
    inner = L(-150, 200, 235, PINE) + L(-30, 200, 235, DPINE) + L(115, 200, 235, PINE) + L(-90, 200, 235, LPINE) + berries
    return wrap(inner)


def pine_branch():
    import math as m
    stem = [(40, 350), (110, 300), (190, 235), (270, 160), (360, 70)]
    def pt(t):
        # catmull-ish linear interp on polyline
        seg = min(int(t * 4), 3); u = t * 4 - seg
        (x0, y0), (x1, y1) = stem[seg], stem[seg + 1]
        return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, m.atan2(y1 - y0, x1 - x0)
    white, col = [], []
    d = "M40 350 L110 300 L190 235 L270 160 L360 70"
    white.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>')
    n = 13
    for i in range(n):
        t = 0.05 + 0.93 * i / (n - 1)
        x, y, a = pt(t)
        ln = 118 - 58 * t
        for sgn, c in ((-1, PINE), (1, DPINE)):
            aa = a + sgn * m.radians(52)
            ex, ey = x + m.cos(aa) * ln, y + m.sin(aa) * ln
            mx, my = x + m.cos(aa - sgn * 0.12) * ln * .55, y + m.sin(aa - sgn * 0.12) * ln * .55
            seg = f"M{x:.0f} {y:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}"
            white.append(f'<path d="{seg}" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round"/>')
            col.append(f'<path d="{seg}" fill="none" stroke="{c}" stroke-width="17" stroke-linecap="round"/>')
    col.append(f'<path d="{d}" fill="none" stroke="#7A5539" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    for i in (2, 5, 8, 11):
        t = 0.05 + 0.93 * i / (n - 1)
        x, y, a = pt(t)
        col.append(f'<circle cx="{x + 14:.0f}" cy="{y - 36:.0f}" r="10" fill="#fff"/><circle cx="{x - 34:.0f}" cy="{y + 10:.0f}" r="8" fill="#fff"/>')
    return wrap("".join(white) + "".join(col), vb="-40 -40 480 480")


def snowflake(arms=6, col="#fff", tint="#CFE3FF"):
    g = []
    for k in range(arms):
        a = k * 360 / arms
        g.append(f'<g transform="rotate({a} 200 200)"><path d="M200 200 L200 52" stroke="{col}" stroke-width="18" stroke-linecap="round"/>'
                 f'<path d="M200 118 L158 78 M200 118 L242 78 M200 160 L168 130 M200 160 L232 130" stroke="{col}" stroke-width="13" stroke-linecap="round"/>'
                 f'<circle cx="200" cy="48" r="10" fill="{col}"/></g>')
    g.append(f'<circle cx="200" cy="200" r="22" fill="{col}"/><circle cx="200" cy="200" r="9" fill="{tint}"/>')
    return wrap("".join(g))


def star_gold():
    pts = []
    for i in range(10):
        r = 150 if i % 2 == 0 else 72
        a = math.radians(-90 + i * 36)
        pts.append((200 + r * math.cos(a), 205 + r * math.sin(a)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    defs = f'<linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B0"/><stop offset=".55" stop-color="{GOLD}"/><stop offset="1" stop-color="{DGOLD}"/></linearGradient>'
    inner = (f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="26" stroke-linejoin="round"/><path d="{d}" fill="url(#sg)" stroke="url(#sg)" stroke-width="14" stroke-linejoin="round"/>'
             f'<path d="M200 80 L222 170" stroke="#fff" stroke-opacity=".55" stroke-width="10" stroke-linecap="round"/>')
    return wrap(inner, extra_defs=defs)


def gift(box, ribbon, lid=None):
    lid = lid or box
    inner = (f'<rect x="80" y="170" width="240" height="190" rx="16" fill="#fff" stroke="#fff" stroke-width="16"/><rect x="80" y="170" width="240" height="190" rx="16" fill="{box}"/>'
             f'<rect x="64" y="130" width="272" height="64" rx="16" fill="#fff" stroke="#fff" stroke-width="14"/><rect x="64" y="130" width="272" height="64" rx="16" fill="{lid}"/>'
             f'<rect x="64" y="176" width="272" height="14" fill="#000" opacity=".12"/>'
             f'<rect x="176" y="130" width="48" height="230" fill="{ribbon}"/><rect x="176" y="130" width="48" height="230" fill="#000" opacity=".06"/>'
             f'<path d="M200 130 C150 60 90 70 110 118 C122 140 170 134 200 130Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
             f'<path d="M200 130 C250 60 310 70 290 118 C278 140 230 134 200 130Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
             f'<path d="M200 130 C150 60 90 70 110 118 C122 140 170 134 200 130Z" fill="{ribbon}"/><path d="M200 130 C250 60 310 70 290 118 C278 140 230 134 200 130Z" fill="{ribbon}"/>'
             f'<circle cx="200" cy="128" r="22" fill="{ribbon}" stroke="#fff" stroke-width="8"/><path d="M104 190 L104 340" stroke="#fff" stroke-opacity=".35" stroke-width="10" stroke-linecap="round"/>')
    return wrap(inner)


def santa_hat():
    inner = (outline("M70 300 C90 150 170 70 300 70 C345 120 330 230 345 300Z", RED, 16) +
             '<path d="M120 270 C140 170 190 110 270 90" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="14" stroke-linecap="round"/>' +
             f'<path d="M70 300 L345 300 L345 290 L70 290Z" fill="{DRED}" opacity=".0"/>' +
             '<rect x="52" y="272" width="312" height="70" rx="35" fill="#fff" stroke="#fff" stroke-width="12"/>' +
             f'<rect x="52" y="272" width="312" height="70" rx="35" fill="{CREAM}"/><ellipse cx="208" cy="328" rx="130" ry="9" fill="#000" opacity=".07"/>'
             '<circle cx="318" cy="64" r="40" fill="#fff" stroke="#fff" stroke-width="12"/>' + f'<circle cx="318" cy="64" r="40" fill="{CREAM}"/>'
             '<circle cx="306" cy="52" r="12" fill="#fff"/>')
    return wrap(inner)


def lights(n=9):
    """dây đèn: viewBox rộng 1600x300, dây võng + bóng đèn nhiều màu."""
    cols = [RED, GOLD, "#8FE0A8", PINK, "#8FB8FF", PEACH, GOLD, RED, "#8FE0A8"]
    path = "M0 40 C200 170 400 170 600 60 C800 -40 1000 190 1200 70 C1400 -30 1500 120 1600 60"
    parts = [f'<path d="{path}" fill="none" stroke="#2C2540" stroke-width="7" stroke-linecap="round"/>']
    # lấy mẫu điểm trên đường bằng công thức bezier đơn giản (5 đoạn xấp xỉ)
    import re
    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", path)]
    segs = [(nums[0], nums[1])]
    pts = []
    i = 2
    p0 = (nums[0], nums[1])
    while i + 5 < len(nums) + 1:
        c1, c2, p3 = (nums[i], nums[i + 1]), (nums[i + 2], nums[i + 3]), (nums[i + 4], nums[i + 5])
        for t in (0.2, 0.5, 0.8):
            x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * p3[0]
            y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * p3[1]
            pts.append((x, y))
        p0 = p3
        i += 6
    defs = ""
    for k, (x, y) in enumerate(pts[:n]):
        col = cols[k % len(cols)]
        parts.append(f'<circle cx="{x:.0f}" cy="{y + 36:.0f}" r="46" fill="{col}" opacity=".28"/>')
        parts.append(f'<rect x="{x - 8:.0f}" y="{y - 2:.0f}" width="16" height="20" rx="3" fill="#2C2540"/>')
        parts.append(f'<path d="M{x - 15:.0f} {y + 16:.0f} C{x - 20:.0f} {y + 44:.0f} {x - 14:.0f} {y + 62:.0f} {x:.0f} {y + 64:.0f} C{x + 14:.0f} {y + 62:.0f} {x + 20:.0f} {y + 44:.0f} {x + 15:.0f} {y + 16:.0f}Z" fill="#fff" stroke="#fff" stroke-width="7"/>')
        parts.append(f'<path d="M{x - 15:.0f} {y + 16:.0f} C{x - 20:.0f} {y + 44:.0f} {x - 14:.0f} {y + 62:.0f} {x:.0f} {y + 64:.0f} C{x + 14:.0f} {y + 62:.0f} {x + 20:.0f} {y + 44:.0f} {x + 15:.0f} {y + 16:.0f}Z" fill="{col}"/>')
        parts.append(f'<ellipse cx="{x - 5:.0f}" cy="{y + 34:.0f}" rx="4" ry="10" fill="#fff" opacity=".7"/>')
    return wrap("".join(parts), vb="0 -40 1600 340", w=2400)


def snow_drift():
    """đồi tuyết đáy khung: viền cong, bóng lavender, vài chấm lấp lánh."""
    defs = '<linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F1E9FF"/><stop offset="1" stop-color="#D9C8F5"/></linearGradient>'
    inner = ('<path d="M0 120 C220 20 420 60 640 110 C860 160 1040 30 1280 70 C1500 100 1700 40 2000 100 L2000 400 L0 400Z" fill="url(#dg)"/>'
             '<path d="M0 190 C300 130 520 210 820 180 C1100 150 1400 230 2000 170 L2000 400 L0 400Z" fill="#CDB6F2" opacity=".45"/>'
             '<path d="M0 120 C220 20 420 60 640 110 C860 160 1040 30 1280 70 C1500 100 1700 40 2000 100" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>')
    return wrap(inner, vb="0 0 2000 400", w=2400, extra_defs=defs)


def washi(a, b):
    defs = f'<pattern id="wp" width="60" height="60" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><rect width="30" height="60" fill="{a}"/><rect x="30" width="30" height="60" fill="{b}"/></pattern>'
    inner = ('<path d="M10 20 L26 12 L14 36 L28 56 L10 70 L290 70 L276 50 L292 30 L274 20 L290 10Z" fill="url(#wp)" opacity=".92" transform="translate(0 -4)"/>')
    return wrap('<rect x="10" y="12" width="280" height="62" fill="url(#wp)" opacity=".93"/><path d="M10 12 L0 26 L12 36 L0 52 L10 74" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3"/>',
                vb="0 0 300 86", w=900, extra_defs=defs)


def gingerbread_star_cookie():
    inner = ""  # placeholder (không dùng)
    return wrap(inner)


def sparkle4():
    return wrap('<path d="M200 20 C210 140 260 190 380 200 C260 210 210 260 200 380 C190 260 140 210 20 200 C140 190 190 140 200 20Z" fill="#fff"/>')


ELEMENTS = {
    "bauble_red": bauble(RED, DRED, "band", "r"),
    "bauble_green": bauble(PINE, DPINE, "dots", "g"),
    "bauble_gold": bauble(GOLD, DGOLD, "stripe", "y"),
    "bauble_pink": bauble(PINK, "#C4527A", "star", "p"),
    "bauble_violet": bauble("#B98DEF", "#7A3FCF", "band", "v"),
    "candy_cane": candy_cane(),
    "holly": holly(),
    "pine_branch": pine_branch(),
    "snowflake6": snowflake(6),
    "snowflake8": snowflake(8, "#fff", "#E3D4FF"),
    "star_gold": star_gold(),
    "gift_red": gift(RED, GOLD),
    "gift_green": gift(PINE, "#FFE9B8"),
    "gift_pink": gift(PINK, CREAM),
    "santa_hat": santa_hat(),
    "string_lights": lights(),
    "snow_drift": snow_drift(),
    "washi_red": washi(RED, "#fff"),
    "washi_green": washi(PINE, "#FFF6EA"),
    "sparkle": sparkle4(),
}


def main():
    from playwright.sync_api import sync_playwright
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, svg in ELEMENTS.items():
            if only and name not in only:
                continue
            import re
            m = re.search(r'width="(\d+)" height="(\d+)"', svg)
            w, h = int(m.group(1)), int(m.group(2))
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
            print("✓", name, w, h)
        b.close()
    # contact sheet
    from PIL import Image
    ims = [(n, Image.open(OUT / f"{n}.png").convert("RGBA")) for n in ELEMENTS if (OUT / f"{n}.png").exists()]
    cols, S = 5, 340
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * S, rows * S), (96, 52, 176))
    for i, (n, im) in enumerate(ims):
        t = im.copy()
        t.thumbnail((S - 20, S - 20))
        sheet.paste(t, ((i % cols) * S + 10, (i // cols) * S + 10), t)
    sheet.save(HERE / "contact_xel.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
