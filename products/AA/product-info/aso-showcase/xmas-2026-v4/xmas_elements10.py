#!/usr/bin/env python3
"""Hộp quà MỞ kiểu FLAT ART ILLUSTRATION (theo ảnh tham chiếu của Leader): mặt phẳng nhìn thẳng, màu đặc không gradient, KHÔNG viền, hoa văn kẻ chéo/zigzag, ruy-băng cam + nơ 2 vòng + dây mảnh.
3 lớp: gift_f_back.png (tia sáng + ruột hộp) · gift_f_front.png (thân hộp + sao/hoa giấy) · gift_f_lid.png (nắp có nơ, để cạnh hộp)."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"

RED, RED_D = "#E8474A", "#C93A40"
MINT, MINT_D = "#8FCF9F", "#6DB382"
ORG, ORG_D = "#F7B267", "#E9954A"
CREAM = "#FFF4DA"
INNER = "#8E2B35"
GLOW = "#FFD98A"

DEFS = (f'<pattern id="st" width="46" height="46" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="46" height="46" fill="{RED}"/><rect width="20" height="46" fill="#FFF4DA"/></pattern>'
        f'<pattern id="zz" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="{MINT}"/><path d="M0 22 L15 6 L30 22 L45 6 L60 22" fill="none" stroke="#FFF4DA" stroke-width="7" stroke-linejoin="miter"/></pattern>'
        '<filter id="bl" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="20"/></filter>')


def star4(cx, cy, r, fill):
    return f'<path d="M{cx} {cy - r} L{cx + r * .28} {cy - r * .28} L{cx + r} {cy} L{cx + r * .28} {cy + r * .28} L{cx} {cy + r} L{cx - r * .28} {cy + r * .28} L{cx - r} {cy} L{cx - r * .28} {cy - r * .28}Z" fill="{fill}"/>'


def bow(cx, cy, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    g += f'<path d="M0 0 L-70 120 L-28 112 L-8 134Z" fill="{ORG_D}"/><path d="M0 0 L70 120 L28 112 L8 134Z" fill="{ORG_D}"/>'
    g += f'<path d="M0 0 C-30 -90 -150 -100 -160 -40 C-168 14 -70 22 0 0Z" fill="{ORG}"/><path d="M0 0 C30 -90 150 -100 160 -40 C168 14 70 22 0 0Z" fill="{ORG}"/>'
    g += f'<path d="M-6 -4 C-40 -36 -100 -48 -130 -34 C-100 -14 -50 -8 -6 -4Z" fill="{ORG_D}" opacity=".55"/><path d="M6 -4 C40 -36 100 -48 130 -34 C100 -14 50 -8 6 -4Z" fill="{ORG_D}" opacity=".55"/>'
    g += f'<rect x="-26" y="-26" width="52" height="52" rx="10" fill="{ORG_D}"/>'
    # dây mảnh buộc nơ
    g += f'<path d="M0 -26 C-10 -80 -60 -100 -64 -64 C-66 -40 -30 -40 0 -26 M0 -26 C16 -86 70 -104 72 -66 C72 -42 34 -40 0 -26" fill="none" stroke="{ORG_D}" stroke-width="5" stroke-linecap="round"/>'
    return g + '</g>'


def back():
    b = f'<ellipse cx="500" cy="300" rx="380" ry="260" fill="#FFE59A" opacity=".16" filter="url(#bl)"/>'
    for k in range(-4, 5):
        a = math.radians(-90 + k * 15)
        x2, y2 = 500 + math.cos(a) * 640, 410 + math.sin(a) * 640
        b += f'<path d="M500 410 L{x2 - 26:.0f} {y2:.0f} L{x2 + 26:.0f} {y2:.0f}Z" fill="#FFF0B8" opacity="{.20 if k % 2 == 0 else .12}"/>'
    # ruột hộp (tường sau + đáy sáng)
    b += f'<polygon points="262,452 738,452 706,398 294,398" fill="{INNER}"/>'
    b += f'<polygon points="292,452 708,452 688,418 312,418" fill="{GLOW}"/>'
    return b


def front():
    b = '<ellipse cx="500" cy="828" rx="360" ry="26" fill="#14043C" opacity=".30"/>'
    # thân hộp: kẻ chéo đỏ-kem
    b += '<rect x="262" y="452" width="476" height="376" fill="url(#st)"/>'
    b += f'<rect x="262" y="452" width="476" height="30" fill="{RED_D}"/>'                         # gờ trên của thân
    b += f'<rect x="262" y="452" width="476" height="12" fill="#A82D34"/>'
    # ruy-băng dọc + bóng nhỏ
    b += f'<rect x="470" y="452" width="62" height="376" fill="{ORG}"/><rect x="518" y="452" width="14" height="376" fill="{ORG_D}"/>'
    b += f'<rect x="470" y="452" width="62" height="14" fill="{ORG_D}"/>'
    # dây buộc mảnh chạy dọc hộp
    b += f'<path d="M468 470 C440 560 420 620 440 700" fill="none" stroke="{ORG_D}" stroke-width="5" stroke-linecap="round" opacity=".0"/>'
    # sao + chấm + tam giác bay ra (phẳng)
    for x, y, r, col in [(180, 60, 30, "#FFE27A"), (610, -30, 22, "#9ADCFF"), (870, 40, 30, "#FF9CCB"), (330, -20, 16, "#fff"), (960, 170, 18, "#FFE27A"), (70, 200, 18, "#9BE8B8")]:
        b += star4(x, y, r, col)
    for x, y, r, col in [(470, 60, 11, "#FF9CCB"), (740, -10, 12, "#FFE27A"), (230, 130, 10, "#9ADCFF"), (830, 120, 9, "#9BE8B8"), (1000, 70, 9, "#fff"), (60, 90, 8, "#FFE27A"), (560, 150, 8, "#9ADCFF")]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
    for x, y, rot, col in [(390, 20, 20, "#FFE27A"), (690, 120, -30, "#FF9CCB"), (900, 260, 15, "#9ADCFF")]:
        b += f'<polygon points="0,-14 12,10 -12,10" fill="{col}" transform="translate({x} {y}) rotate({rot})"/>'
    return b


def lid():
    b = '<ellipse cx="310" cy="300" rx="260" ry="16" fill="#14043C" opacity=".28"/>'
    b += f'<rect x="60" y="170" width="500" height="120" fill="url(#zz)"/>'
    b += f'<rect x="60" y="170" width="500" height="16" fill="{MINT_D}"/><rect x="60" y="276" width="500" height="14" fill="{MINT_D}"/>'
    b += f'<rect x="280" y="170" width="62" height="120" fill="{ORG}"/><rect x="330" y="170" width="12" height="120" fill="{ORG_D}"/>'
    b += bow(311, 150, .95)
    return b


def svg(body, vb='-30 -80 1060 920', w=1272, h=1104):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><defs>{DEFS}</defs>{body}</svg>'


def main():
    from playwright.sync_api import sync_playwright
    items = (("gift_f_back", back(), '-30 -80 1060 920', 1272, 1104), ("gift_f_front", front(), '-30 -80 1060 920', 1272, 1104), ("gift_f_lid", lid(), '10 -70 600 420', 960, 672))
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, body, vb, w, h in items:
            pg = br.new_page(viewport={"width": w, "height": h})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg(body, vb, w, h)}</body></html>')
            pg.wait_for_timeout(200)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
        br.close()
    from PIL import Image
    b = Image.open(OUT / "gift_f_back.png").convert("RGBA"); f = Image.open(OUT / "gift_f_front.png").convert("RGBA"); l = Image.open(OUT / "gift_f_lid.png").convert("RGBA")
    bg = Image.new("RGBA", (b.width + 700, b.height), (74, 40, 150, 255)); bg.alpha_composite(b); bg.alpha_composite(f); bg.alpha_composite(l.resize((660, 462)), (b.width + 20, 100))
    bg = bg.convert("RGB"); bg.thumbnail((1500, 800)); bg.save(HERE / "contact_xel10.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main(); print("ok")
