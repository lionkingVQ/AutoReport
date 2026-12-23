#!/usr/bin/env python3
"""Hộp quà MỞ kiểu dễ thương: mọi nét bo tròn, KHÔNG viền (không stroke, không outline), tô khối mềm + bóng nhẹ, nơ vàng, hoa văn chấm, sao bay ra."""
import math, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"


def star(cx, cy, r, fill):
    # sao 5 cánh bo tròn: vẽ bằng các cánh ellipse (không stroke)
    g = f'<g fill="{fill}">'
    for k in range(5):
        a = k * 72
        g += f'<ellipse cx="{cx}" cy="{cy - r * .55:.1f}" rx="{r * .32:.1f}" ry="{r * .62:.1f}" transform="rotate({a} {cx} {cy})"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r * .5:.1f}"/></g>'


def gift():
    defs = ('<linearGradient id="bd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6669F"/><stop offset="1" stop-color="#E03C86"/></linearGradient>'
            '<linearGradient id="bs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#8A1850" stop-opacity=".28"/></linearGradient>'
            '<linearGradient id="lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5CC49C"/><stop offset="1" stop-color="#3FA37E"/></linearGradient>'
            '<linearGradient id="rib" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE07A"/><stop offset="1" stop-color="#FFC94A"/></linearGradient>'
            '<radialGradient id="glow" cx="50%" cy="80%" r="75%"><stop offset="0" stop-color="#FFFDF0"/><stop offset=".55" stop-color="#FFEBA0"/><stop offset="1" stop-color="#FFC95A"/></radialGradient>'
            '<pattern id="dots" width="76" height="76" patternUnits="userSpaceOnUse"><circle cx="20" cy="20" r="8" fill="#fff" opacity=".38"/><circle cx="58" cy="57" r="8" fill="#fff" opacity=".38"/></pattern>'
            '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="18" stdDeviation="16" flood-color="#14043C" flood-opacity=".4"/></filter>'
            '<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>')
    b = ""
    # ánh sáng toả (mềm, không viền)
    b += '<ellipse cx="500" cy="300" rx="430" ry="260" fill="#FFE08A" opacity=".14" filter="url(#soft)"/>'
    for k in range(-5, 6):
        a = math.radians(-90 + k * 13)
        x2, y2 = 500 + math.cos(a) * 560, 340 + math.sin(a) * 560
        b += f'<path d="M500 340 L{x2 - 22:.0f} {y2:.0f} L{x2 + 22:.0f} {y2:.0f}Z" fill="#FFF3C4" opacity=".13"/>'
    # thân hộp bo tròn lớn
    b += '<g filter="url(#sh)"><rect x="170" y="330" width="660" height="440" rx="70" fill="url(#bd)"/></g>'
    b += '<rect x="170" y="330" width="660" height="440" rx="70" fill="url(#dots)"/><rect x="170" y="330" width="660" height="440" rx="70" fill="url(#bs)"/>'
    b += '<rect x="212" y="410" width="26" height="250" rx="13" fill="#fff" opacity=".35"/>'
    # ruy-băng dọc bo tròn
    b += '<rect x="436" y="330" width="128" height="440" rx="20" fill="url(#rib)"/><rect x="436" y="330" width="28" height="440" rx="14" fill="#fff" opacity=".4"/>'
    # miệng hộp mở (tô khối, không viền)
    b += '<ellipse cx="500" cy="334" rx="338" ry="62" fill="#C42A74"/><ellipse cx="500" cy="338" rx="306" ry="44" fill="url(#glow)"/>'
    b += '<rect x="440" y="316" width="120" height="44" rx="22" fill="url(#rib)" opacity=".9"/>'
    # gờ miệng hộp: dải hồng nhạt bo tròn
    b += '<rect x="150" y="318" width="700" height="46" rx="23" fill="#F6669F" opacity=".0"/>'
    # nắp xanh bật nghiêng, bo tròn
    b += ('<g transform="rotate(-22 230 250)" filter="url(#sh)"><rect x="60" y="150" width="440" height="124" rx="62" fill="url(#lid)"/>'
          '<rect x="60" y="150" width="440" height="124" rx="62" fill="url(#dots)"/>'
          '<rect x="232" y="150" width="90" height="124" rx="16" fill="url(#rib)"/><rect x="232" y="150" width="20" height="124" rx="10" fill="#fff" opacity=".4"/>'
          '<rect x="96" y="170" width="150" height="16" rx="8" fill="#fff" opacity=".4"/></g>')
    # nơ vàng tròn trịa
    b += ('<g transform="rotate(-22 230 250)" filter="url(#sh)"><ellipse cx="205" cy="124" rx="78" ry="52" transform="rotate(-24 205 124)" fill="url(#rib)"/>'
          '<ellipse cx="345" cy="124" rx="78" ry="52" transform="rotate(24 345 124)" fill="url(#rib)"/>'
          '<ellipse cx="190" cy="114" rx="34" ry="16" transform="rotate(-24 190 114)" fill="#fff" opacity=".45"/>'
          '<circle cx="275" cy="146" r="36" fill="#FFB52E"/><circle cx="265" cy="136" r="11" fill="#fff" opacity=".5"/></g>')
    # sao + chấm bay ra (cố định, đối xứng nhẹ)
    pts = [(150, 60, 'star', '#FFD966', 24), (310, -20, 'dot', '#8FD8FF', 11), (440, 20, 'star', '#FF9CCB', 20), (560, -50, 'dot', '#FFD966', 12),
           (690, 10, 'star', '#8FD8FF', 24), (800, -30, 'dot', '#FF9CCB', 11), (880, 80, 'star', '#FFD966', 20), (600, 120, 'dot', '#9BE0B2', 10),
           (350, 140, 'dot', '#FF9CCB', 9), (760, 150, 'dot', '#fff', 10), (940, 200, 'dot', '#9BE0B2', 10)]
    for x, y, kind, col, r in pts:
        b += star(x, y, r, col) if kind == 'star' else f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -80 1060 880" width="1272" height="1056"><defs>{defs}</defs>{b}</svg>'


def main():
    from playwright.sync_api import sync_playwright
    svg = gift()
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1272, "height": 1056})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / "gift_open4.png"), omit_background=True)
        br.close()
    from PIL import Image
    im = Image.open(OUT / "gift_open4.png").convert("RGBA"); bg = Image.new("RGB", im.size, (74, 40, 150)); bg.paste(im, (0, 0), im); bg.thumbnail((900, 760)); bg.save(HERE / "contact_xel8.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main(); print("ok")
