#!/usr/bin/env python3
"""Ảnh PREMIERE (App Store In-App Event) mùa Giáng sinh AA: Event Card 1920x1080 + Event Details 1080x1920. Không chữ, không logo, không viền.
Cùng phong cách bộ screenshot xmas-2026: nền tím thương hiệu + nét cọ + thẻ tranh viền trắng/băng washi + nhãn dán Noel + tuyết."""
import random
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ART = HERE / "art_build"
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
SZ = {}


def size(p):
    if p not in SZ:
        SZ[p] = Image.open(HERE / p).size
    return SZ[p]


def el(name, cx, cy, w, rot=0, z=40, op=1, flip=False, shadow="0 22px 30px rgba(30,6,70,.38)"):
    p = f"xel/{name}.png"
    iw, ih = size(p)
    h = w * ih / iw
    tr = f"rotate({rot}deg)" + (" scaleX(-1)" if flip else "")
    return (f'<img src="{p}" style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w:.0f}px;height:{h:.0f}px;'
            f'transform:{tr};z-index:{z};opacity:{op};filter:drop-shadow({shadow})">')


def card(art, cx, cy, w, rot=0, bg="#F6EEFF", z=20, tape="washi_red", tape_rot=-6):
    pad, rad = w * .035, w * .075
    t = el(tape, cx + w * .03, cy - w / 2 - w * .005, w * .34, rot=tape_tr(rot, tape_rot), z=z + 2, shadow="0 6px 10px rgba(30,6,70,.25)") if tape else ""
    return (f'<div style="position:absolute;left:{cx - w / 2:.0f}px;top:{cy - w / 2:.0f}px;width:{w:.0f}px;height:{w:.0f}px;transform:rotate({rot}deg);z-index:{z};'
            f'background:#fff;border-radius:{rad:.0f}px;padding:{pad:.0f}px;box-sizing:border-box;box-shadow:0 50px 80px -20px rgba(30,5,70,.55),0 12px 28px rgba(30,5,70,.3)">'
            f'<div style="width:100%;height:100%;border-radius:{rad - pad:.0f}px;background:{bg};overflow:hidden">'
            f'<img src="art_build/{art}.png" style="width:100%;height:100%;object-fit:cover;display:block"></div></div>' + t)


def tape_tr(rot, tape_rot):
    return rot + tape_rot


def snow(W, H, seed, n, keep=None):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(0, H)
        s = r.choice([5, 7, 9, 12, 16, 20])
        o.append(f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{r.uniform(.35, .85):.2f};z-index:5;filter:blur({0 if s < 10 else .5}px)"></div>')
    return "".join(o)


def stroke(d, color, w, W, H, seed, op=.5):
    return (f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;z-index:2" viewBox="0 0 {W} {H}"><defs>'
            f'<filter id="f{seed}" x="-10%" y="-30%" width="120%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.05" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="60" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="7"/></filter></defs>'
            f'<path d="{d}" stroke="{color}" stroke-opacity="{op}" stroke-width="{w}" fill="none" stroke-linecap="round" filter="url(#f{seed})"/></svg>')


def glow(cx, cy, r, col, z=1):
    return f'<div style="position:absolute;left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:radial-gradient(closest-side,{col},transparent);z-index:{z}"></div>'


def sparkle(cx, cy, s, op=.95):
    return el("sparkle", cx, cy, s, op=op, z=44, shadow="0 0 12px rgba(255,255,255,.7)")


def page(W, H, body, name):
    html = (f'<html><body style="margin:0;width:{W}px;height:{H}px;overflow:hidden"><div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#4A2A9C">'
            f'{body}</div></body></html>')
    f = HERE / f"_{name}.html"
    f.write_text(html, encoding="utf-8")
    return f


def card_16x9():
    W, H = 1920, 1080
    b = glow(960, 540, 820, "rgba(255,150,200,.38)") + glow(160, 980, 520, "rgba(255,210,130,.25)") + glow(1800, 120, 520, "rgba(120,80,230,.55)")
    b += stroke("M-100 880 C 420 760, 900 940, 1500 800 S 2000 760, 2100 720", "#F7A8D8", 150, W, H, 3, .45)
    b += stroke("M-100 230 C 400 330, 900 120, 1500 260 S 2000 200, 2100 180", "#C79BFF", 120, W, H, 5, .4)
    b += card("1840280001", 960, 520, 640, rot=-2, bg="#EFE6FF", z=30, tape_rot=-4)
    b += card("1840200001", 450, 640, 420, rot=-9, bg="#FFEFE4", z=22, tape="washi_green", tape_rot=6)
    b += card("1830080001", 1475, 650, 420, rot=8, bg="#E7F3FB", z=22, tape="washi_green", tape_rot=-6)
    b += card("1810070001", 215, 245, 270, rot=-6, bg="#EAF4FF", z=16)
    b += card("1830030001", 1710, 250, 270, rot=7, bg="#FFF0F3", z=16)
    b += (el("santa_hat", 1210, 205, 210, rot=18, z=44) + el("star_gold", 1230, 330, 120, rot=-12, z=44)
          + el("bauble_red", 700, 960, 160, rot=-8, z=44) + el("bauble_gold", 1220, 990, 120, rot=10, z=44)
          + el("bauble_violet", 1700, 560, 120, rot=-6, z=42) + el("bauble_pink", 120, 560, 120, rot=6, z=42)
          + el("candy_cane", 95, 880, 300, rot=-18, z=44) + el("candy_cane", 1830, 905, 300, rot=16, z=44, flip=True)
          + el("holly", 340, 960, 220, rot=-6, z=45) + el("holly", 1590, 960, 200, rot=8, z=45, flip=True)
          + el("gift_red", 800, 1010, 210, rot=-5, z=24) + el("gift_green", 1060, 1030, 160, rot=8, z=23)
          + el("snowflake6", 640, 160, 170, rot=14, z=6, op=.35, shadow="0 4px 10px rgba(30,6,70,.18)")
          + el("snowflake8", 1720, 790, 180, rot=-10, z=6, op=.3, shadow="0 4px 10px rgba(30,6,70,.18)")
          + el("pine_branch", 60, 520, 280, rot=-80, z=12) + el("pine_branch", 1880, 380, 260, rot=75, z=12, flip=True))
    b += snow(W, H, 11, 110)
    b += sparkle(1450, 300, 70) + sparkle(470, 330, 56) + sparkle(960, 900, 60) + sparkle(1800, 640, 54) + sparkle(120, 760, 50)
    return page(W, H, b, "card"), W, H


def details_9x16():
    W, H = 1080, 1920
    b = glow(540, 900, 820, "rgba(255,150,200,.38)") + glow(120, 1700, 560, "rgba(255,210,130,.25)") + glow(980, 120, 560, "rgba(120,80,230,.55)")
    b += stroke("M-100 1420 C 300 1300, 700 1500, 1200 1340", "#F7A8D8", 160, W, H, 3, .45)
    b += stroke("M-100 560 C 300 640, 700 480, 1200 600", "#C79BFF", 130, W, H, 5, .4)
    b += card("1840280001", 540, 880, 740, rot=-2, bg="#EFE6FF", z=30, tape_rot=-4)
    b += card("1810070001", 250, 330, 380, rot=-7, bg="#EAF4FF", z=18)
    b += card("1830030001", 830, 360, 380, rot=7, bg="#FFF0F3", z=18)
    b += card("1840200001", 290, 1440, 420, rot=-8, bg="#FFEFE4", z=22, tape="washi_green", tape_rot=6)
    b += card("1830080001", 800, 1470, 420, rot=7, bg="#E7F3FB", z=22, tape="washi_green", tape_rot=-6)
    b += (el("santa_hat", 880, 560, 220, rot=18, z=44) + el("star_gold", 900, 700, 120, rot=-12, z=44)
          + el("bauble_red", 120, 740, 150, rot=-8, z=44) + el("bauble_gold", 1000, 1130, 120, rot=10, z=44)
          + el("bauble_violet", 70, 1180, 120, rot=-6, z=42) + el("bauble_pink", 560, 150, 120, rot=6, z=42)
          + el("candy_cane", 80, 1700, 300, rot=-18, z=44) + el("candy_cane", 1010, 1720, 300, rot=16, z=44, flip=True)
          + el("holly", 330, 1760, 220, rot=-6, z=45) + el("holly", 780, 1790, 200, rot=8, z=45, flip=True)
          + el("gift_red", 540, 1760, 220, rot=-5, z=24) + el("gift_green", 620, 1830, 150, rot=8, z=23)
          + el("snowflake6", 540, 560, 170, rot=14, z=6, op=.35, shadow="0 4px 10px rgba(30,6,70,.18)")
          + el("snowflake8", 980, 1260, 180, rot=-10, z=6, op=.3, shadow="0 4px 10px rgba(30,6,70,.18)")
          + el("pine_branch", 20, 980, 300, rot=-80, z=12))
    b += snow(W, H, 12, 110)
    b += sparkle(880, 190, 70) + sparkle(80, 520, 56) + sparkle(540, 1290, 60) + sparkle(1010, 900, 54)
    return page(W, H, b, "details"), W, H


def main():
    from playwright.sync_api import sync_playwright
    jobs = {"premiere_card_1920x1080": card_16x9(), "premiere_details_1080x1920": details_9x16()}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for name, (f, W, H) in jobs.items():
            pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            pg.goto("file:///" + f.as_posix())
            pg.wait_for_timeout(1500)
            pg.screenshot(path=str(OUT / f"{name}.png"))
            pg.close()
        br.close()
    for name in jobs:
        im = Image.open(OUT / f"{name}.png").convert("RGB")
        im.save(OUT / f"{name}.png", optimize=True)
        print(name, im.size)


if __name__ == "__main__":
    main()
