#!/usr/bin/env python3
"""Đợt element thứ 3 (v3): dây đèn thông, cặp chuông, cành thông có quả thông, cây thông tuyết nhỏ, ỐNG HÚT MÀU (eyedropper — báo hiệu Color Peek),
HỘP QUÀ MỞ TUNG (cho khung 5), pháo hoa giấy, tia sáng. Dùng chung khung WOBBLE/outline của xmas_elements.py."""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_elements import wrap, outline, RED, DRED, GOLD, DGOLD, PINE, DPINE, LPINE, CREAM, PINK, PEACH  # noqa: E402

OUT = HERE / "xel"
INK = "#3E3B47"


def pine_garland():
    """Dây thông có đèn: cành thông dày lượn sóng + bóng đèn nhiều màu + nơ đỏ + quả thông."""
    W, H = 1600, 360
    d = "M20 120 C300 260 560 260 800 150 C1040 40 1300 40 1580 160"
    parts = [f'<path d="{d}" fill="none" stroke="#fff" stroke-width="86" stroke-linecap="round"/>', f'<path d="{d}" fill="none" stroke="{DPINE}" stroke-width="64" stroke-linecap="round"/>']
    r = random.Random(4)
    import re
    nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]
    p0 = (nums[0], nums[1])
    pts = []
    for i in range(2, len(nums) - 5, 6):
        c1, c2, p3 = (nums[i], nums[i + 1]), (nums[i + 2], nums[i + 3]), (nums[i + 4], nums[i + 5])
        for k in range(0, 21):
            t = k / 20
            x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * p3[0]
            y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * p3[1]
            pts.append((x, y))
        p0 = p3
    for k, (x, y) in enumerate(pts):
        a = r.uniform(0, 360)
        col = [PINE, LPINE, DPINE][k % 3]
        for s in (-1, 1):
            ex, ey = x + math.cos(math.radians(a)) * 46 * s, y + math.sin(math.radians(a)) * 46 * s
            parts.append(f'<path d="M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}" stroke="{col}" stroke-width="15" stroke-linecap="round"/>')
    cols = [RED, GOLD, "#8FB8FF", PINK, "#8FE0A8", PEACH]
    for k in range(5, len(pts) - 3, 6):
        x, y = pts[k]
        c = cols[(k // 6) % len(cols)]
        parts.append(f'<circle cx="{x:.0f}" cy="{y + 22:.0f}" r="34" fill="{c}" opacity=".28"/><circle cx="{x:.0f}" cy="{y + 22:.0f}" r="17" fill="#fff"/><circle cx="{x:.0f}" cy="{y + 22:.0f}" r="13" fill="{c}"/>')
    for k in (24, 78):
        x, y = pts[min(k, len(pts) - 1)]
        parts.append(f'<circle cx="{x:.0f}" cy="{y - 8:.0f}" r="28" fill="#fff"/><circle cx="{x:.0f}" cy="{y - 8:.0f}" r="22" fill="{RED}"/><circle cx="{x - 7:.0f}" cy="{y - 15:.0f}" r="6" fill="#fff" opacity=".8"/>')
    bx, by = pts[len(pts) // 2]
    parts.append(f'<path d="M{bx} {by} C{bx - 70} {by - 70} {bx - 130} {by - 30} {bx - 80} {by + 20} C{bx - 40} {by + 40} {bx - 10} {by + 10} {bx} {by}Z M{bx} {by} C{bx + 70} {by - 70} {bx + 130} {by - 30} {bx + 80} {by + 20} C{bx + 40} {by + 40} {bx + 10} {by + 10} {bx} {by}Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
                 f'<path d="M{bx} {by} C{bx - 70} {by - 70} {bx - 130} {by - 30} {bx - 80} {by + 20} C{bx - 40} {by + 40} {bx - 10} {by + 10} {bx} {by}Z M{bx} {by} C{bx + 70} {by - 70} {bx + 130} {by - 30} {bx + 80} {by + 20} C{bx + 40} {by + 40} {bx + 10} {by + 10} {bx} {by}Z" fill="{RED}"/><circle cx="{bx}" cy="{by}" r="20" fill="{DRED}"/>')
    return wrap("".join(parts), vb=f"0 -20 {W} {H + 40}", w=1800)


def bell_pair():
    def bell(cx, rot):
        d = "M0 -110 C-52 -110 -76 -52 -76 12 C-76 62 -92 80 -110 102 L110 102 C92 80 76 62 76 12 C76 -52 52 -110 0 -110Z"
        defs = ""
        return (f'<g transform="translate({cx} 190) rotate({rot})"><path d="{d}" fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round"/><path d="{d}" fill="url(#bg)"/>'
                f'<circle cx="0" cy="136" r="26" fill="#fff"/><circle cx="0" cy="136" r="20" fill="{DGOLD}"/><path d="M-96 102 L96 102" stroke="{DGOLD}" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M-42 -62 C-58 -26 -56 28 -50 66" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="11" stroke-linecap="round"/></g>')
    defs = f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE9A0"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{DGOLD}"/></linearGradient>'
    inner = bell(135, -14) + bell(285, 12)
    inner += (f'<path d="M210 60 C150 0 80 20 100 70 C116 96 186 80 210 60 C234 80 304 96 320 70 C340 20 270 0 210 60Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/>'
              f'<path d="M210 60 C150 0 80 20 100 70 C116 96 186 80 210 60 C234 80 304 96 320 70 C340 20 270 0 210 60Z" fill="{RED}"/><circle cx="210" cy="62" r="17" fill="{DRED}"/>')
    # lá ô rô + quả
    leaf = "M0 0 C16 -34 48 -42 80 -36 C72 -26 84 -20 78 -12 C86 -6 76 0 80 8 C48 14 16 10 0 0Z"
    for rot, col in ((18, PINE), (150, DPINE)):
        inner += f'<g transform="translate(210 70) rotate({rot})"><path d="{leaf}" fill="#fff" stroke="#fff" stroke-width="12"/><path d="{leaf}" fill="{col}"/></g>'
    for x, y in ((196, 84), (226, 92), (210, 106)):
        inner += f'<circle cx="{x}" cy="{y}" r="15" fill="#fff"/><circle cx="{x}" cy="{y}" r="11" fill="{RED}"/>'
    return wrap(inner, vb="0 -10 420 400", extra_defs=defs)


def pinecone_branch():
    inner = ""
    # cành thông
    stem = "M40 60 C140 90 260 90 360 60"
    inner += f'<path d="{stem}" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="{stem}" fill="none" stroke="#7A5539" stroke-width="9" stroke-linecap="round"/>'
    for i in range(10):
        t = i / 9
        x = 40 + 320 * t
        y = 60 + 30 * math.sin(math.pi * t) * 0.9
        for s in (-1, 1):
            ex, ey = x + 14 * s * 0.3, y + 76 * s * (0.8 + 0.2 * math.sin(i))
            inner += f'<path d="M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}" stroke="#fff" stroke-width="30" stroke-linecap="round"/>'
    for i in range(10):
        t = i / 9
        x = 40 + 320 * t
        y = 60 + 30 * math.sin(math.pi * t) * 0.9
        for s in (-1, 1):
            ex, ey = x + 14 * s * 0.3, y + 76 * s * (0.8 + 0.2 * math.sin(i))
            inner += f'<path d="M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}" stroke="{[PINE, DPINE, LPINE][i % 3]}" stroke-width="16" stroke-linecap="round"/>'
    # quả thông treo
    cx, cy = 200, 250
    for r_i, (y, n) in enumerate(((cy + 120, 2), (cy + 82, 3), (cy + 44, 4), (cy + 6, 4), (cy - 32, 3), (cy - 66, 2))):
        w = 64 - r_i * 3
        for k in range(n):
            x = cx + (k - (n - 1) / 2) * (w * .9)
            for fill in ("#fff", None):
                col = fill or ["#8B5A3C", "#A06A47", "#6F442C"][(r_i + k) % 3]
                sw = ' stroke="#fff" stroke-width="10" stroke-linejoin="round"' if fill else ""
                inner += f'<path d="M{x - w / 2:.0f} {y} Q{x:.0f} {y + 42} {x + w / 2:.0f} {y} Q{x:.0f} {y - 36} {x - w / 2:.0f} {y}Z" fill="{col}"{sw}/>'
    inner += '<path d="M200 96 L200 160" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path d="M200 96 L200 160" stroke="#7A5539" stroke-width="6" stroke-linecap="round"/>'
    for x, y in ((120, 44), (250, 40), (330, 100)):
        inner += f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/>'
    return wrap(inner, vb="0 -20 400 480")


def tree_snowy(variant=0):
    """cây thông tuyết nhỏ (để đứng trên đồi): ba tầng, mũ tuyết trắng, thân gỗ."""
    cols = [(DPINE, PINE), (PINE, LPINE)][variant]
    tiers = ["M200 30 L110 140 Q200 160 290 140Z", "M200 100 L84 236 Q200 262 316 236Z", "M200 180 L66 340 Q200 372 334 340Z"]
    inner = '<rect x="176" y="336" width="48" height="52" rx="6" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="176" y="336" width="48" height="52" rx="6" fill="#8B5A3C"/>'
    for i, t in enumerate(tiers):
        inner += outline(t, cols[i % 2], 16, 'stroke-linejoin="round"')
    # mũ tuyết từng tầng
    inner += ('<path d="M200 30 L158 88 Q180 100 200 92 Q222 100 242 88Z" fill="#fff"/><path d="M132 168 Q168 190 200 176 Q236 192 270 168 L316 236 Q200 262 84 236Z" fill="none"/>'
              '<path d="M122 176 Q150 196 176 184 Q200 200 224 184 Q250 196 278 176 L300 214 Q200 240 100 214Z" fill="#fff" opacity=".95"/>'
              '<path d="M96 268 Q130 292 168 276 Q200 296 232 276 Q270 292 304 268 L332 318 Q200 348 68 318Z" fill="#fff" opacity=".95"/>')
    for x, y, c in ((160, 120, RED), (236, 214, GOLD), (110, 300, "#8FB8FF"), (200, 310, RED), (290, 304, GOLD)):
        inner += f'<circle cx="{x}" cy="{y}" r="12" fill="#fff"/><circle cx="{x}" cy="{y}" r="8.5" fill="{c}"/>'
    return wrap(inner, vb="0 10 400 400")


def eyedropper(color="#D8434F"):
    """Ống hút màu (pipette): bóng cao su + vòng kim loại + ống thuỷ tinh chứa màu + giọt màu rơi."""
    defs = ('<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".4" stop-color="#EAF3FF" stop-opacity=".55"/><stop offset="1" stop-color="#BFD6F2" stop-opacity=".75"/></linearGradient>'
            '<linearGradient id="mt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F6F6FA"/><stop offset=".5" stop-color="#C9CBD6"/><stop offset="1" stop-color="#8E90A0"/></linearGradient>'
            f'<linearGradient id="rb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F26B76"/><stop offset=".55" stop-color="{RED}"/><stop offset="1" stop-color="{DRED}"/></linearGradient>')
    inner = ""
    # bóng cao su
    inner += ('<path d="M120 20 C60 30 64 150 100 190 L220 190 C256 150 260 30 200 20 C170 12 150 12 120 20Z" fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round"/>'
              '<path d="M120 20 C60 30 64 150 100 190 L220 190 C256 150 260 30 200 20 C170 12 150 12 120 20Z" fill="url(#rb)"/><path d="M104 60 C96 100 100 140 112 168" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="12" stroke-linecap="round"/>')
    # vòng kim loại
    inner += '<rect x="96" y="186" width="128" height="54" rx="12" fill="#fff" stroke="#fff" stroke-width="12"/><rect x="96" y="186" width="128" height="54" rx="12" fill="url(#mt)"/><path d="M100 202 H220 M100 224 H220" stroke="#7B7D8F" stroke-width="5" opacity=".5"/>'
    # ống thuỷ tinh
    inner += ('<path d="M118 240 L202 240 L186 520 L160 590 L134 520Z" fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round"/>'
              f'<path d="M118 240 L202 240 L186 520 L160 590 L134 520Z" fill="url(#gl)"/>'
              f'<path d="M127 360 L193 360 L186 520 L160 588 L134 520Z" fill="{color}"/><path d="M127 360 C145 346 175 374 193 360 L190 384 L130 384Z" fill="{color}" opacity=".9"/>'
              '<path d="M132 262 L140 500" stroke="#fff" stroke-opacity=".8" stroke-width="10" stroke-linecap="round"/>')
    # giọt rơi
    inner += f'<path d="M160 604 C140 640 134 664 160 676 C186 664 180 640 160 604Z" fill="#fff" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="M160 604 C140 640 134 664 160 676 C186 664 180 640 160 604Z" fill="{color}"/><ellipse cx="150" cy="650" rx="5" ry="9" fill="#fff" opacity=".7"/>'
    return wrap(inner, vb="30 0 260 700", w=520, extra_defs=defs)


def gift_open():
    """Hộp quà MỞ TUNG: thân hộp đỏ + dải vàng + miệng hộp phát sáng + nắp lớn bật nghiêng + nơ + hoa giấy."""
    defs = ('<radialGradient id="in" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#FFF6CF"/><stop offset=".5" stop-color="#F7C65B"/><stop offset="1" stop-color="#D98A22"/></radialGradient>'
            f'<linearGradient id="bx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E5505C"/><stop offset=".5" stop-color="{RED}"/><stop offset="1" stop-color="{DRED}"/></linearGradient>')
    inner = ""
    body = "M150 360 L850 360 L816 770 Q500 826 184 770Z"
    inner += f'<path d="{body}" fill="#fff" stroke="#fff" stroke-width="24" stroke-linejoin="round"/><path d="{body}" fill="url(#bx)"/>'
    inner += f'<path d="M436 360 L564 360 L556 806 Q500 812 444 806Z" fill="{GOLD}"/><path d="M436 360 L446 806" stroke="#fff" stroke-opacity=".4" stroke-width="9"/>'
    inner += '<path d="M226 420 L212 700" stroke="#fff" stroke-opacity=".35" stroke-width="16" stroke-linecap="round"/>'
    inner += f'<path d="M120 360 Q500 262 880 360 Q500 446 120 360Z" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/><path d="M120 360 Q500 262 880 360 Q500 446 120 360Z" fill="url(#in)"/>'
    inner += f'<path d="M120 360 Q500 446 880 360 L880 392 Q500 484 120 392Z" fill="{DRED}"/>'
    lid = "M-10 190 L300 40 L372 214 L60 366Z"
    inner += (f'<path d="{lid}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/><path d="{lid}" fill="url(#bx)"/>'
              f'<path d="M150 110 L206 242" stroke="{GOLD}" stroke-width="60" stroke-linecap="butt" transform="rotate(-8 178 176)"/>'
              f'<path d="M-10 190 L60 366 L80 356 L10 182Z" fill="{DRED}"/>')
    bow = 'M176 100 C96 20 40 60 66 116 C90 144 160 130 176 100 C192 130 262 150 290 114 C320 60 250 20 176 100Z'
    inner += f'<path d="{bow}" fill="#fff" stroke="#fff" stroke-width="14" stroke-linejoin="round"/><path d="{bow}" fill="{GOLD}"/><circle cx="176" cy="104" r="20" fill="{DGOLD}"/>'
    r = random.Random(11)
    cols = [RED, GOLD, "#8FB8FF", PINK, "#8FE0A8", "#fff", PEACH]
    for _ in range(56):
        x, y = r.uniform(80, 920), r.uniform(-30, 330)
        c = r.choice(cols)
        sz = r.uniform(9, 20)
        rot = r.uniform(0, 360)
        if r.random() < .5:
            inner += f'<rect x="{x:.0f}" y="{y:.0f}" width="{sz * 1.8:.0f}" height="{sz * .8:.0f}" rx="3" fill="{c}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})"/>'
        else:
            inner += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{sz / 2:.0f}" fill="{c}"/>'
    return wrap(inner, vb="-30 -40 1000 900", w=1200, extra_defs=defs)


def confetti_burst():
    r = random.Random(7)
    cols = [RED, GOLD, "#8FB8FF", PINK, "#8FE0A8", "#fff", PEACH, "#C9A0FF"]
    inner = ""
    for _ in range(90):
        a = r.uniform(0, 2 * math.pi)
        d = r.uniform(80, 560)
        x, y = 600 + math.cos(a) * d, 600 + math.sin(a) * d
        c = r.choice(cols)
        s = r.uniform(10, 26)
        rot = r.uniform(0, 360)
        k = r.random()
        if k < .4:
            inner += f'<rect x="{x:.0f}" y="{y:.0f}" width="{s * 1.9:.0f}" height="{s * .75:.0f}" rx="3" fill="{c}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})"/>'
        elif k < .75:
            inner += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s / 2:.0f}" fill="{c}"/>'
        else:
            pts = " ".join(f"{x + (s if i % 2 == 0 else s * .45) * math.cos(math.radians(-90 + i * 36)):.0f},{y + (s if i % 2 == 0 else s * .45) * math.sin(math.radians(-90 + i * 36)):.0f}" for i in range(10))
            inner += f'<polygon points="{pts}" fill="{c}"/>'
    return wrap(inner, vb="0 0 1200 1200")


def light_burst():
    inner = ""
    for k in range(18):
        a = k * 20
        inner += f'<path d="M600 600 L{600 - 34} 0 L{600 + 34} 0Z" transform="rotate({a} 600 600)" fill="#FFF3C4" opacity=".55"/>'
    defs = '<radialGradient id="rg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    inner = f'<g opacity=".9">{inner}</g><circle cx="600" cy="600" r="560" fill="url(#rg)" opacity=".6"/>'
    return wrap(inner, vb="0 0 1200 1200", extra_defs=defs)


ELEMENTS3 = {
    "pine_garland": pine_garland(), "bell_pair": bell_pair(), "tree_snowy_a": tree_snowy(0), "tree_snowy_b": tree_snowy(1),
    "eyedropper": eyedropper(), "gift_open": gift_open(), "confetti_burst": confetti_burst(), "light_burst": light_burst(),
}


def main():
    import re
    from playwright.sync_api import sync_playwright
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, svg in ELEMENTS3.items():
            if only and name not in only:
                continue
            m = re.search(r'width="(\d+)" height="(\d+)"', svg)
            w, h = int(m.group(1)), int(m.group(2))
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
            print("✓", name)
        b.close()
    from PIL import Image
    ims = [(n, Image.open(OUT / f"{n}.png").convert("RGBA")) for n in ELEMENTS3 if (OUT / f"{n}.png").exists()]
    cols, S = 3, 560
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * S, rows * S), (74, 40, 150))
    for i, (n, im) in enumerate(ims):
        t = im.copy()
        t.thumbnail((S - 16, S - 16))
        sheet.paste(t, ((i % cols) * S + 8, (i // cols) * S + 8), t)
    sheet.save(HERE / "contact_xel3.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
