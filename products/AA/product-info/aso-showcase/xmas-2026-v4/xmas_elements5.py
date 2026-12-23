#!/usr/bin/env python3
"""Element v5: (1) hộp quà MỞ (khối 3D, giấy gói + ruy-băng như quà trong Figma, nắp bật lên, ánh sáng toả) — thay hộp cũ; (2) 'drop màu' nhỏ giống nút ống hút của app (nút kính tròn + icon ống hút nét 1.5)."""
import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"

NS = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'


def gift_open():
    defs = ('<linearGradient id="fa" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6F9A2E"/><stop offset="1" stop-color="#4E7A22"/></linearGradient>'
            '<linearGradient id="fb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3F6A1C"/><stop offset="1" stop-color="#2E5214"/></linearGradient>'
            '<linearGradient id="gl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFE9A0" stop-opacity="0"/><stop offset="1" stop-color="#FFF6CF" stop-opacity=".95"/></linearGradient>'
            '<radialGradient id="in" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="#FFF6CF"/><stop offset=".5" stop-color="#F7C65B"/><stop offset="1" stop-color="#C98A25"/></radialGradient>'
            '<linearGradient id="rb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E02B3A"/><stop offset="1" stop-color="#B3152B"/></linearGradient>'
            '<pattern id="pt" width="64" height="64" patternUnits="userSpaceOnUse"><g fill="#fff" opacity=".22"><path d="M32 12v14M25 19h14M27 14l10 10M37 14L27 24"/><circle cx="8" cy="48" r="4"/><circle cx="52" cy="46" r="4"/></g><g stroke="#fff" stroke-width="3" opacity=".25"><path d="M32 12v14M25 19h14M27 14l10 10M37 14L27 24"/></g></pattern>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#14043C" flood-opacity=".5"/></filter>')
    b = ""
    # tia sáng toả lên
    for k in range(-6, 7):
        a = math.radians(-90 + k * 11)
        x2, y2 = 500 + math.cos(a) * 640, 330 + math.sin(a) * 640
        b += f'<path d="M500 330 L{x2 - 22:.0f} {y2:.0f} L{x2 + 22:.0f} {y2:.0f}Z" fill="#FFF3C4" opacity=".16"/>'
    # thân hộp: mặt trước + mặt hông (3D)
    front = "M170 340 L760 340 L760 760 L170 760Z"
    side = "M760 340 L880 290 L880 700 L760 760Z"
    b += '<g filter="url(#sh)">'
    b += f'<path d="{side}" fill="url(#fb)"/><path d="{front}" fill="url(#fa)"/><path d="{front}" fill="url(#pt)"/><path d="{side}" fill="url(#pt)" opacity=".5"/>'
    b += '</g>'
    # ruy-băng dọc mặt trước + hông
    b += '<path d="M410 340 L520 340 L520 760 L410 760Z" fill="url(#rb)"/><path d="M410 340 L430 340 L430 760 L410 760Z" fill="#fff" opacity=".25"/>'
    b += '<path d="M760 340 L880 290 L880 372 L760 420Z" fill="#B3152B" opacity=".85"/>'
    # viền nắp hộp (miệng) + ruột phát sáng
    mouth = "M150 340 L780 340 L900 290 L270 290Z"
    b += f'<path d="{mouth}" fill="#2E5214"/><path d="M185 338 L762 338 L862 296 L290 296Z" fill="url(#in)"/>'
    b += '<path d="M290 296 L862 296 L862 270 L290 270Z" fill="url(#gl)" opacity=".7"/>'
    # nắp bật nghiêng về trái-trên
    lid = "M30 230 L330 80 L420 210 L120 360Z"
    b += f'<g filter="url(#sh)"><path d="{lid}" fill="url(#fa)"/><path d="{lid}" fill="url(#pt)"/><path d="M120 360 L420 210 L424 252 L124 402Z" fill="url(#fb)"/>'
    b += f'<path d="M190 120 L270 250 L306 232 L226 102Z" fill="url(#rb)" transform="translate(-6 8)"/></g>'
    # nơ trên nắp
    bow = "M196 112 C120 30 56 78 90 132 C112 152 176 142 196 112 C214 142 282 150 306 116 C336 66 270 32 196 112Z"
    b += f'<g filter="url(#sh)"><path d="{bow}" fill="url(#rb)"/><path d="M196 112 C160 96 130 100 118 118" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="8" stroke-linecap="round"/><circle cx="198" cy="116" r="22" fill="#B3152B"/><circle cx="192" cy="110" r="7" fill="#fff" opacity=".4"/></g>'
    # hoa giấy
    r = random.Random(5)
    cols = ["#E02B3A", "#F4C542", "#8FB8FF", "#FF7FB0", "#8FE0A8", "#fff", "#F59F4A"]
    for _ in range(54):
        x, y = r.uniform(90, 930), r.uniform(-60, 300)
        c = r.choice(cols); s = r.uniform(10, 22); rot = r.uniform(0, 360)
        if r.random() < .5:
            b += f'<rect x="{x:.0f}" y="{y:.0f}" width="{s * 1.8:.0f}" height="{s * .8:.0f}" rx="3" fill="{c}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})"/>'
        else:
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s / 2:.0f}" fill="{c}"/>'
    return NS.format(vb="-40 -80 980 900", w=1200, h=1102, defs=defs, body=b)


def dropper():
    """Nút ống hút của app: nút kính tròn (trắng 65%, bóng mềm) + icon ống hút nét #3E3B47 1.5 + giọt màu nhỏ ở đầu ống."""
    defs = ('<radialGradient id="g" cx="35%" cy="28%" r="85%"><stop offset="0" stop-color="#fff" stop-opacity=".98"/><stop offset="1" stop-color="#EDE7F4" stop-opacity=".92"/></radialGradient>'
            '<filter id="s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#14043C" flood-opacity=".38"/></filter>')
    b = '<g filter="url(#s)"><circle cx="100" cy="100" r="80" fill="url(#g)"/><circle cx="100" cy="100" r="80" fill="none" stroke="#fff" stroke-width="3" opacity=".9"/></g>'
    # icon ống hút (nét, đặt chéo như icon Artasy)
    b += ('<g fill="none" stroke="#3E3B47" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" transform="translate(100 100) scale(3.2) translate(-12 -12)">'
          '<path d="M14.5 5.5l4 4"/><path d="M16.2 3.8a2.1 2.1 0 013 3l-2.2 2.2-3-3z"/><path d="M13.5 7.5L5 16c-.6.6-1 1.4-1 2.3V20h1.7c.9 0 1.7-.4 2.3-1l8.5-8.5"/></g>')
    # giọt màu (màu đang hút) ở đầu ống
    b += '<path d="M54 150 C42 168 40 180 54 186 C68 180 66 168 54 150Z" fill="#E8A33D" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    return NS.format(vb="0 0 200 200", w=400, h=400, defs=defs, body=b)


E = {"gift_open2": gift_open(), "dropper": dropper()}


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        for n, svg in E.items():
            w, h = [int(v) for v in re.search(r'width="(\d+)" height="(\d+)"', svg).groups()]
            pg = br.new_page(viewport={"width": w, "height": h})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.wait_for_timeout(150)
            pg.screenshot(path=str(OUT / f"{n}.png"), omit_background=True)
            pg.close()
            print("✓", n)
        br.close()
    from PIL import Image
    sh = Image.new("RGB", (1500, 760), (74, 40, 150))
    a = Image.open(OUT / "gift_open2.png").convert("RGBA"); a.thumbnail((900, 740)); sh.paste(a, (10, 10), a)
    d = Image.open(OUT / "dropper.png").convert("RGBA"); d.thumbnail((400, 400)); sh.paste(d, (960, 40), d)
    sh.save(HERE / "contact_xel5.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
