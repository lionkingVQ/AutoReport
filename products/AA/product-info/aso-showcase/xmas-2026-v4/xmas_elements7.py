#!/usr/bin/env python3
"""Hộp quà MỞ kiểu nét vẽ dễ thương (bo tròn, đổ màu mềm, cùng ngôn ngữ với element Figma: quà hồng/xanh/vàng, nơ vàng, hoa văn chấm/bông tuyết)."""
import math, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"

def star(cx, cy, r, fill):
    pts = " ".join(f"{cx + (r if i % 2 == 0 else r * .45) * math.cos(math.radians(-90 + i * 36)):.1f},{cy + (r if i % 2 == 0 else r * .45) * math.sin(math.radians(-90 + i * 36)):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" stroke-width="6" stroke-linejoin="round"/>'

def gift():
    defs = ('<linearGradient id="bd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F25BA6"/><stop offset="1" stop-color="#D02A86"/></linearGradient>'
            '<linearGradient id="lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FB38E"/><stop offset="1" stop-color="#2F8C6B"/></linearGradient>'
            '<linearGradient id="rib" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFD966"/><stop offset="1" stop-color="#F2B233"/></linearGradient>'
            '<radialGradient id="glow" cx="50%" cy="70%" r="70%"><stop offset="0" stop-color="#FFFBE0"/><stop offset=".6" stop-color="#FFE68A"/><stop offset="1" stop-color="#F7B84A"/></radialGradient>'
            '<pattern id="dots" width="70" height="70" patternUnits="userSpaceOnUse"><circle cx="18" cy="18" r="7" fill="#fff" opacity=".35"/><circle cx="53" cy="52" r="7" fill="#fff" opacity=".35"/></pattern>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#14043C" flood-opacity=".45"/></filter>'
            '<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>')
    b = '<g filter="url(#wob)">'
    # tia sáng + ngôi sao bay ra
    for k in range(-6, 7):
        a = math.radians(-90 + k * 12)
        x2, y2 = 500 + math.cos(a) * 560, 360 + math.sin(a) * 560
        b += f'<path d="M500 360 L{x2 - 20:.0f} {y2:.0f} L{x2 + 20:.0f} {y2:.0f}Z" fill="#FFF3C4" opacity=".15"/>'
    # thân hộp bo tròn
    b += '<g filter="url(#sh)"><rect x="170" y="340" width="660" height="420" rx="54" fill="url(#bd)"/></g>'
    b += '<rect x="170" y="340" width="660" height="420" rx="54" fill="url(#dots)"/>'
    b += '<path d="M222 400 C210 480 210 600 226 700" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="22" stroke-linecap="round"/>'
    # ruy-băng
    b += '<rect x="440" y="340" width="120" height="420" fill="url(#rib)"/><rect x="440" y="340" width="26" height="420" fill="#fff" opacity=".35"/>'
    # miệng hộp mở phát sáng
    b += '<ellipse cx="500" cy="340" rx="330" ry="58" fill="#B02074"/><ellipse cx="500" cy="338" rx="304" ry="44" fill="url(#glow)"/>'
    b += '<rect x="440" y="318" width="120" height="44" rx="8" fill="url(#rib)" opacity=".9"/>'
    # viền gờ miệng hộp bo tròn
    b += '<path d="M170 360 C170 330 200 314 240 314 L760 314 C800 314 830 330 830 360" fill="none" stroke="#E23E96" stroke-width="26" stroke-linecap="round"/>'
    # nắp xanh bật nghiêng
    b += ('<g transform="rotate(-22 230 250)" filter="url(#sh)"><rect x="60" y="150" width="430" height="120" rx="48" fill="url(#lid)"/><rect x="60" y="150" width="430" height="120" rx="48" fill="url(#dots)"/>'
          '<rect x="232" y="150" width="86" height="120" fill="url(#rib)"/><rect x="232" y="150" width="20" height="120" fill="#fff" opacity=".35"/>'
          '<path d="M96 178 C96 168 108 162 126 162 L200 162" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="12" stroke-linecap="round"/></g>')
    # nơ vàng trên nắp
    b += ('<g transform="rotate(-22 230 250)" filter="url(#sh)"><path d="M275 150 C196 60 120 70 140 130 C160 170 240 170 275 150Z" fill="url(#rib)"/><path d="M275 150 C354 60 430 70 410 130 C390 170 310 170 275 150Z" fill="url(#rib)"/>'
          '<path d="M246 124 C216 98 180 98 168 118" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="9" stroke-linecap="round"/><circle cx="275" cy="150" r="30" fill="#F2B233"/><circle cx="266" cy="141" r="9" fill="#fff" opacity=".5"/></g>')
    # sao + chấm bay ra
    r = random.Random(8)
    cols = ["#FFD966", "#8FD8FF", "#FF9CCB", "#9BE0B2", "#fff"]
    for i in range(14):
        x, y = r.uniform(120, 900), r.uniform(-40, 300)
        if i % 3 == 0:
            b += star(x, y, r.uniform(14, 26), r.choice(cols[:3]))
        else:
            b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(7, 13):.0f}" fill="{r.choice(cols)}"/>'
    b += '</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -60 1060 860" width="1272" height="1032"><defs>{defs}</defs>{b}</svg>'

def main():
    from playwright.sync_api import sync_playwright
    svg = gift()
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1272, "height": 1032})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / "gift_open3.png"), omit_background=True)
        br.close()
    from PIL import Image
    im = Image.open(OUT / "gift_open3.png").convert("RGBA"); bg = Image.new("RGB", im.size, (74, 40, 150)); bg.paste(im, (0, 0), im); bg.thumbnail((900, 760)); bg.save(HERE / "contact_xel7.png")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main(); print("ok")
