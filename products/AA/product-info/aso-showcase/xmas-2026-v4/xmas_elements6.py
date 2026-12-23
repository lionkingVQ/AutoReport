#!/usr/bin/env python3
"""Đoàn xe trượt tuyết do 2 tuần lộc kéo (có màu, bay): xe đỏ viền vàng, tuần lộc nâu mũi đỏ vòng cổ chuông, dây cương vàng. Hướng bay sang TRÁI (tuần lộc ở bên trái, xe ở bên phải)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xmas_elements import wrap, RED, DRED, GOLD, DGOLD, CREAM, PINE  # noqa: E402

OUT = HERE / "xel"
BR, DBR, BELLY = "#B5764A", "#7A4A2B", "#F3E2C6"


def reindeer(x, y, s=1.0, ph=0):
    """tuần lộc phi nước đại hướng sang TRÁI. (x,y)=tâm thân."""
    lg = [(-30, 22, -92, 60, -118, 52), (-6, 24, -64, 70, -88, 66)] if ph == 0 else [(-30, 22, -78, 70, -104, 62), (-6, 24, -52, 58, -78, 52)]
    legs_f = [(40, 20, 96, 40, 118, 28), (56, 16, 106, 56, 128, 54)] if ph == 0 else [(40, 20, 92, 52, 116, 44), (56, 16, 100, 38, 124, 26)]
    g = f'<g transform="translate({x} {y}) scale({-s} {s})">'
    # viền trắng (sticker) bằng filter bên ngoài; vẽ hình
    for (x1, y1, x2, y2, x3, y3) in legs_f + lg:
        g += (f'<path d="M{x1} {y1} L{x2} {y2} L{x3} {y3}" fill="none" stroke="{DBR}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<circle cx="{x3}" cy="{y3}" r="9" fill="#3E2A1C"/>')
    g += f'<ellipse cx="0" cy="0" rx="68" ry="30" fill="{BR}"/><ellipse cx="6" cy="14" rx="46" ry="14" fill="{BELLY}"/>'
    g += f'<path d="M-62 -4 C-86 -8 -92 -22 -86 -34 C-78 -22 -70 -16 -58 -14Z" fill="{DBR}"/>'            # đuôi
    g += f'<path d="M44 -14 C58 -40 70 -58 84 -70 L110 -60 C100 -46 90 -30 78 -4Z" fill="{BR}"/>'          # cổ
    g += f'<ellipse cx="102" cy="-66" rx="24" ry="16" transform="rotate(-18 102 -66)" fill="{BR}"/><ellipse cx="120" cy="-60" rx="12" ry="9" fill="{BELLY}"/>'
    g += f'<circle cx="131" cy="-60" r="8" fill="{RED}"/><circle cx="96" cy="-70" r="4.5" fill="#3E2A1C"/><ellipse cx="82" cy="-74" rx="7" ry="11" transform="rotate(-24 82 -74)" fill="{DBR}"/>'
    g += f'<path d="M92 -80 C88 -104 76 -116 62 -122 M84 -102 C70 -102 62 -106 54 -114 M98 -82 C106 -106 118 -118 132 -122 M110 -104 C120 -104 128 -108 134 -116" fill="none" stroke="{DBR}" stroke-width="6.5" stroke-linecap="round"/>'
    g += f'<path d="M44 -26 C50 -8 50 8 44 26" fill="none" stroke="{RED}" stroke-width="11" stroke-linecap="round"/><circle cx="48" cy="26" r="8" fill="{GOLD}" stroke="{DGOLD}" stroke-width="3"/>'
    g += f'<path d="M84 -56 C94 -44 100 -40 108 -40" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return g + '</g>'


def sleigh_team():
    d = '<filter id="st" x="-5%" y="-5%" width="110%" height="110%"><feMorphology in="SourceAlpha" operator="dilate" radius="5" result="m"/><feFlood flood-color="#fff"/><feComposite in2="m" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    b = '<g filter="url(#st)">'
    # dây cương
    b += f'<path d="M348 168 C380 158 400 160 430 168 M348 190 C390 192 420 198 440 196" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>'
    # xe (bên phải, dịch từ sleigh_loaded) — rỗng để chở cọ
    run = "M440 372 C520 394 800 394 900 372 C950 360 968 322 940 296"
    b += f'<path d="{run}" fill="none" stroke="{GOLD}" stroke-width="22" stroke-linecap="round"/><path d="{run}" fill="none" stroke="{DGOLD}" stroke-width="5" stroke-linecap="round" transform="translate(0 6)"/>'
    for x in (540, 800):
        b += f'<path d="M{x} 300 L{x} 380" stroke="{DGOLD}" stroke-width="14" stroke-linecap="round"/>'
    body = "M420 190 C420 290 500 330 610 330 L780 330 C890 330 944 280 960 190Z"
    b += f'<path d="{body}" fill="{RED}"/><path d="M420 186 L968 186" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/>'
    b += f'<path d="M944 200 C994 190 1012 130 984 84 C978 130 960 160 934 176Z" fill="{RED}"/>'
    b += '<path d="M490 230 C520 262 570 280 620 282" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="12" stroke-linecap="round"/>'
    for x in (600, 690, 780):
        b += f'<circle cx="{x}" cy="256" r="11" fill="{GOLD}" stroke="#fff" stroke-width="3"/>'
    b += '</g>'
    # tuần lộc (2 con, ph khác nhau)
    b += '<g filter="url(#st)">' + reindeer(340, 182, 1.0, 0) + reindeer(175, 208, .9, 1) + '</g>'
    # vệt sao phía sau xe
    for i, (x, y, r) in enumerate(((1030, 250, 14), (1090, 230, 10), (1140, 214, 7))):
        b += f'<path d="M{x} {y - r} C{x + 2} {y - 3} {x + 3} {y - 2} {x + r} {y} C{x + 3} {y + 2} {x + 2} {y + 3} {x} {y + r} C{x - 2} {y + 3} {x - 3} {y + 2} {x - r} {y} C{x - 3} {y - 2} {x - 2} {y - 3} {x} {y - r}Z" fill="#FFE9A8"/>'
    return wrap(b, vb="-120 -60 1320 500", w=1584, extra_defs=d)


def main():
    from playwright.sync_api import sync_playwright
    svg = sleigh_team()
    w, h = [int(v) for v in re.search(r'width="(\d+)" height="(\d+)"', svg).groups()]
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": w, "height": h})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / "sleigh_team.png"), omit_background=True)
        br.close()
    from PIL import Image
    im = Image.open(OUT / "sleigh_team.png").convert("RGBA")
    bg = Image.new("RGB", (im.width, im.height), (74, 40, 150)); bg.paste(im, (0, 0), im); bg.thumbnail((1500, 700)); bg.save(HERE / "contact_xel6.png")
    print("ok")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
