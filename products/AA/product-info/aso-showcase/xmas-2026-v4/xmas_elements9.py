#!/usr/bin/env python3
"""Hộp quà MỞ kiểu khối 3 chiều mềm (giống phong cách quà trong Figma: không viền, bo góc bằng nét cùng màu), tách 2 lớp để tranh nằm GIỮA:
gift_back.png (ruột phát sáng + gờ sau + tia sáng) / gift_front.png (thân hộp + gờ trước + nắp bật + nơ + sao). Cùng khung → xếp chồng đúng vị trí."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "xel"

R1, R2, R3 = "#F4566D", "#D92F4C", "#B02342"      # mặt trước / trên / hông
RIB, RIB2 = "#FFEAB0", "#FFD66E"
GOLD, GOLD2 = "#FFC93C", "#F2A81E"

A, B, C, D = (190, 430), (650, 430), (650, 810), (190, 810)
AG = (210, -120)
G = (A[0] + AG[0], A[1] + AG[1]); E = (B[0] + AG[0], B[1] + AG[1]); F = (C[0] + AG[0], C[1] + AG[1])


def lerp(u, v):
    return (A[0] + u * (B[0] - A[0]) + v * AG[0], A[1] + v * AG[1])


def pts(*p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def rp(points, fill, w=26, extra=""):
    return f'<polygon points="{pts(*points)}" fill="{fill}" stroke="{fill}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def star4(cx, cy, r, fill):
    return f'<path d="M{cx} {cy - r} C{cx + r * .12} {cy - r * .3} {cx + r * .3} {cy - r * .12} {cx + r} {cy} C{cx + r * .3} {cy + r * .12} {cx + r * .12} {cy + r * .3} {cx} {cy + r} C{cx - r * .12} {cy + r * .3} {cx - r * .3} {cy + r * .12} {cx - r} {cy} C{cx - r * .3} {cy - r * .12} {cx - r * .12} {cy - r * .3} {cx} {cy - r}Z" fill="{fill}"/>'


DEFS = ('<linearGradient id="gf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF6A80"/><stop offset="1" stop-color="#E03652"/></linearGradient>'
        '<linearGradient id="gi" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFFBE6"/><stop offset=".6" stop-color="#FFE690"/><stop offset="1" stop-color="#FFC24A"/></linearGradient>'
        '<linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF4CC"/><stop offset="1" stop-color="#FFD974"/></linearGradient>'
        '<pattern id="dt" width="80" height="80" patternUnits="userSpaceOnUse"><circle cx="22" cy="22" r="8" fill="#fff" opacity=".28"/><circle cx="62" cy="62" r="8" fill="#fff" opacity=".28"/></pattern>'
        '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#14043C" flood-opacity=".38"/></filter>'
        '<filter id="bl" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="22"/></filter>')


def back():
    b = f'<ellipse cx="520" cy="300" rx="420" ry="300" fill="#FFE59A" opacity=".22" filter="url(#bl)"/>'
    for k in range(-5, 6):
        a = math.radians(-90 + k * 12.5)
        x2, y2 = 530 + math.cos(a) * 620, 360 + math.sin(a) * 620
        b += f'<path d="M530 360 L{x2 - 22:.0f} {y2:.0f} L{x2 + 22:.0f} {y2:.0f}Z" fill="#FFF3C4" opacity=".14"/>'
    # mặt trên: gờ + ruột phát sáng
    b += rp([A, B, E, G], R2, 22)
    inner = [lerp(.06, .16), lerp(.94, .16), lerp(.94, .84), lerp(.06, .84)]
    b += f'<polygon points="{pts(*inner)}" fill="url(#gi)" stroke="url(#gi)" stroke-width="14" stroke-linejoin="round"/>'
    return b


def bow(cx, cy, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    g += f'<path d="M0 0 C-30 60 -60 110 -90 150 L-30 138 Z" fill="{GOLD2}"/><path d="M0 0 C30 60 60 110 90 150 L30 138 Z" fill="{GOLD2}"/>'   # đuôi
    g += f'<path d="M0 0 C-40 -80 -140 -100 -160 -40 C-170 10 -80 24 0 0Z" fill="{GOLD}"/><path d="M0 0 C40 -80 140 -100 160 -40 C170 10 80 24 0 0Z" fill="{GOLD}"/>'
    g += '<path d="M-20 -22 C-50 -52 -100 -62 -128 -46" fill="none" stroke="#FFF2B8" stroke-width="14" stroke-linecap="round" opacity=".8"/>'
    g += f'<circle cx="0" cy="0" r="34" fill="{GOLD2}"/><circle cx="-9" cy="-10" r="10" fill="#FFF2B8" opacity=".85"/></g>'
    return g


def front():
    b = '<ellipse cx="460" cy="830" rx="420" ry="46" fill="#14043C" opacity=".28" filter="url(#bl)"/>'
    b += '<g filter="url(#sh)">'
    b += rp([B, E, F, C], R3, 26)                                       # hông phải
    b += rp([A, B, C, D], "url(#gf)", 26)                                # mặt trước
    b += '</g>'
    b += f'<polygon points="{pts(B, E, F, C)}" fill="url(#dt)" opacity=".6"/><polygon points="{pts(A, B, C, D)}" fill="url(#dt)"/>'
    # gờ trước + hai gờ bên
    b += rp([A, B, lerp(1, .16), lerp(0, .16)], R1, 16)
    b += rp([B, E, lerp(.94, .84), lerp(.94, .16)], R3, 12, 'opacity=".95"')
    # ruy-băng dọc trước + sáng mép
    b += f'<rect x="360" y="410" width="130" height="400" rx="24" fill="url(#gr)"/><rect x="360" y="410" width="26" height="400" rx="13" fill="#fff" opacity=".5"/>'
    # ruy-băng vắt qua gờ trước
    b += f'<polygon points="{pts((360, 430), (490, 430), (520, 408), (390, 408))}" fill="{RIB2}" stroke="{RIB2}" stroke-width="10" stroke-linejoin="round"/>'
    # vệt sáng bên trái
    b += '<rect x="226" y="470" width="24" height="230" rx="12" fill="#fff" opacity=".3"/>'
    # sao + chấm bay ra (xếp có chủ đích)
    for x, y, r, col in [(150, 40, 30, "#FFE27A"), (600, -40, 22, "#9ADCFF"), (880, 20, 30, "#FF9CCB"), (330, -30, 16, "#fff"), (960, 150, 18, "#FFE27A")]:
        b += star4(x, y, r, col)
    for x, y, r, col in [(470, 50, 11, "#FF9CCB"), (740, -20, 12, "#FFE27A"), (210, 120, 10, "#9ADCFF"), (820, 110, 9, "#9BE8B8"), (1000, 60, 9, "#fff"), (60, 70, 8, "#FFE27A")]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
    return b


def lid():
    b = '<ellipse cx="330" cy="318" rx="300" ry="24" fill="#14043C" opacity=".25" filter="url(#bl)"/>'
    b += '<g filter="url(#sh)">'
    lid_f = [(60, 170), (500, 170), (500, 290), (60, 290)]
    lid_t = [(60, 170), (500, 170), (560, 130), (120, 130)]
    b += rp([lid_f[1], lid_t[2], (560, 250), lid_f[2]], R3, 20)
    b += rp(lid_t, R2, 20) + rp(lid_f, "url(#gf)", 20)
    b += f'<polygon points="{pts(*lid_f)}" fill="url(#dt)"/>'
    b += f'<rect x="230" y="165" width="130" height="130" rx="18" fill="url(#gr)"/><rect x="232" y="128" width="130" height="46" rx="14" fill="{RIB2}"/>'
    b += '<rect x="86" y="196" width="150" height="16" rx="8" fill="#fff" opacity=".35"/>'
    b += bow(295, 120, .9) + '</g>'
    return b


def svg(body, vb='-30 -80 1060 920', w=1272, h=1104):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><defs>{DEFS}</defs>{body}</svg>'


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, body, vb, w, h in (("gift_back", back(), '-30 -80 1060 920', 1272, 1104), ("gift_front", front(), '-30 -80 1060 920', 1272, 1104), ("gift_lid", lid(), '10 -70 600 420', 960, 672)):
            pg = br.new_page(viewport={"width": w, "height": h})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg(body, vb, w, h)}</body></html>')
            pg.wait_for_timeout(200)
            pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True)
            pg.close()
        br.close()
    from PIL import Image
    b = Image.open(OUT / "gift_back.png").convert("RGBA"); f = Image.open(OUT / "gift_front.png").convert("RGBA")
    bg = Image.new("RGBA", b.size, (74, 40, 150, 255)); bg.alpha_composite(b); bg.alpha_composite(f)
    bg = bg.convert("RGB"); bg.thumbnail((900, 780)); bg.save(HERE / "contact_xel9.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main(); print("ok")
