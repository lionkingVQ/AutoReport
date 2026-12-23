#!/usr/bin/env python3
"""Tài sản v2:
 1) bánh xe màu → bảng màu GIÁNG SINH (đổi 9 mảnh trên thành phần Figma + trên màn UI iPad/iPhone)
 2) brush 'texture': hoa → BÔNG TUYẾT (sửa thành phần Figma thật)
 3) nét 'snow ribbon' (dải bông tuyết) cho khung cọ
 4) bảng màu Noel (palettes_xmas.json) — bảng MÔ PHỎNG, không phải bảng thật của app
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent

SRC = ["#B88D6D", "#9EC582", "#F3A8AD", "#FFE5E4", "#F084A4", "#667057", "#F59F84", "#914D4E", "#C0B2E3"]
DST = ["#C98F5E", "#6FB07F", "#F7B8BE", "#FFF6EA", "#D8434F", "#2F6B4A", "#F2B84B", "#8E2C3B", "#BCD7F2"]


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


S = np.array([rgb(h) for h in SRC])
D = np.array([rgb(h) for h in DST])


def recolor(img, region=None, tol=9.0):
    """Đổi 9 màu bánh xe sang màu Noel; xử lý cả điểm viền (trộn 2 màu) bằng tách tỉ lệ cặp màu gần nhất."""
    im = img.convert("RGBA")
    a = np.asarray(im).astype(float)
    x0, y0, x1, y1 = region or (0, 0, im.width, im.height)
    px = a[y0:y1, x0:x1, :3].reshape(-1, 3)
    out = px.copy()
    best = np.full(len(px), 1e9)
    # ứng viên: điểm gần ít nhất một màu nguồn (≤ 80) để bỏ nhanh phần còn lại
    near = np.min(np.linalg.norm(px[:, None, :] - S[None], axis=2), axis=1) < 90
    idx = np.where(near)[0]
    P = px[idx]
    res_best = np.full(len(P), 1e9)
    out_best = P.copy()
    for i in range(9):
        r = np.linalg.norm(P - S[i], axis=1)
        m = r < res_best
        res_best = np.where(m, r, res_best)
        out_best = np.where(m[:, None], D[i], out_best)
    for i, j in itertools.combinations(range(9), 2):
        A, B = S[i], S[j]
        AB = A - B
        t = np.clip(((P - B) @ AB) / (AB @ AB), 0, 1)
        proj = B + t[:, None] * AB
        r = np.linalg.norm(P - proj, axis=1)
        m = r < res_best - 0.5
        res_best = np.where(m, r, res_best)
        out_best = np.where(m[:, None], t[:, None] * D[i] + (1 - t[:, None]) * D[j], out_best)
    ok = res_best < tol
    P2 = P.copy()
    P2[ok] = out_best[ok]
    out[idx] = P2
    a[y0:y1, x0:x1, :3] = out.reshape(y1 - y0, x1 - x0, 3)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def wheel_bbox(img, y_from=0.55):
    a = np.asarray(img.convert("RGB")).astype(float)
    h = a.shape[0]
    m = np.zeros(a.shape[:2], bool)
    for s in S:
        m |= np.linalg.norm(a - s, axis=2) < 6
    m[: int(h * y_from)] = False
    ys, xs = np.where(m)
    return xs.min() - 6, ys.min() - 6, xs.max() + 6, ys.max() + 6


def build_wheels():
    # thành phần lẻ
    for n in ("wheel_tablet",):
        im = Image.open(HERE / "ui_el/cut" / f"{n}.png")
        recolor(im).save(HERE / "ui_el/cut" / f"{n}_xmas.png")
    # màn UI
    for src, dst in (("ui/brush_V.png", "ui/brush_V_xmas.png"), ("ui/m_color_default.png", "ui/m_color_default_xmas.png")):
        im = Image.open(HERE / src)
        box = wheel_bbox(im)
        box = (max(0, box[0]), max(0, box[1]), min(im.width, box[2]), min(im.height, box[3]))
        print(src, "vùng bánh xe", box)
        recolor(im, box).save(HERE / dst)


def build_texture_snow():
    from playwright.sync_api import sync_playwright  # noqa: F401  (chỉ để chắc Playwright sẵn)
    t = Image.open(HERE / "ui_el/cut/texture.png").convert("RGBA")
    a = np.asarray(t).astype(float)
    h, w = a.shape[:2]
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    blob = ((b - g) >= 9) & (al > 40)
    blob[int(h * 0.68):] = False
    from scipy import ndimage as ndi
    blob = ndi.binary_closing(blob, iterations=4)
    blob = ndi.binary_fill_holes(blob)
    blob &= al > 40
    # nền băng giá + bông tuyết
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w * .42, h * .22
    dist = np.sqrt(((xx - cx) / (w * .75)) ** 2 + ((yy - cy) / (h * .45)) ** 2)
    c0, c1 = rgb("#CFE3FA"), rgb("#8DB6E6")
    base = (c0[None, None] * (1 - np.clip(dist, 0, 1))[..., None] + c1[None, None] * np.clip(dist, 0, 1)[..., None])
    pat = Image.open(HERE / "xel/snowflake_pattern.png").convert("RGBA")
    pat = pat.resize((int(pat.width * .52), int(pat.height * .52)), Image.LANCZOS)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for ty in range(-pat.height, h + pat.height, pat.height):
        for tx in range(-pat.width, w + pat.width, pat.width):
            layer.alpha_composite(pat, (tx, ty))
    la = np.asarray(layer).astype(float)
    k = (la[..., 3] / 255.0)[..., None]
    snow = base * (1 - k) + 255 * k
    out = a.copy()
    out[blob, :3] = snow[blob]
    # viền blob mềm 1px
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")
    img.save(HERE / "ui_el/cut/texture_snow.png")
    print("texture_snow", img.size)


def snow_ribbon():
    from playwright.sync_api import sync_playwright
    sys.path.insert(0, str(HERE))
    from xmas_elements import wrap
    flake = ""
    import math
    def f(cx, cy, r):
        g = ""
        for k in range(6):
            g += (f'<g transform="rotate({k * 60} {cx} {cy})"><path d="M{cx} {cy} L{cx} {cy - r}" stroke="#fff" stroke-width="{r * .14:.1f}" stroke-linecap="round"/>'
                  f'<path d="M{cx} {cy - r * .55} L{cx - r * .3} {cy - r * .8} M{cx} {cy - r * .55} L{cx + r * .3} {cy - r * .8}" stroke="#fff" stroke-width="{r * .1:.1f}" stroke-linecap="round"/></g>')
        return g
    d = "M20 130 C220 60 380 200 620 120 S1020 40 1180 130 S1420 200 1580 110 L1580 230 C1400 300 1240 190 1040 250 S620 320 400 240 S140 230 20 250Z"
    defs = '<linearGradient id="rb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE3FA"/><stop offset="1" stop-color="#8DB6E6"/></linearGradient>'
    inner = f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/><path d="{d}" fill="url(#rb)"/>'
    for cx, cy, r in ((160, 170, 38), (330, 150, 26), (470, 215, 34), (640, 170, 24), (790, 130, 36), (930, 200, 26), (1090, 150, 34), (1240, 210, 38), (1400, 160, 28), (1520, 200, 24), (260, 232, 20), (700, 252, 22), (1180, 252, 20)):
        inner += f(cx, cy, r)
    svg = wrap(inner, vb="0 40 1600 300", w=1600, extra_defs=defs)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 300})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        pg.wait_for_timeout(150)
        pg.screenshot(path=str(HERE / "xel/snow_ribbon.png"), omit_background=True)
        b.close()
    print("snow_ribbon ok")


def palettes():
    pal = {
        "Candy Cane": ["#7D2236", "#B41332", "#D8434F", "#F084A4", "#F7B8BE", "#FFE5E4", "#FFF6EA", "#E8C9CF", "#C0405C", "#F2B84B"],
        "Evergreen": ["#14382A", "#1F4A32", "#2F6B4A", "#3F9A62", "#6FB07F", "#9EC582", "#C5DDB0", "#E8F3DC", "#FFF6EA", "#8B7355"],
        "Frosted Night": ["#1F2A5C", "#33498F", "#4E6EC5", "#7FA6E8", "#BCD7F2", "#E3F0FD", "#FFFFFF", "#B9A6F0", "#8863E2", "#FFE9A8"],
        "Gingerbread": ["#5A3524", "#8B5A3C", "#B5764A", "#D9A066", "#F0CB9A", "#FFF6EA", "#D8434F", "#2F6B4A", "#F2B84B", "#FFFFFF"],
    }
    (HERE / "palettes_xmas.json").write_text(json.dumps(pal, ensure_ascii=False, indent=1), encoding="utf-8")
    print("palettes_xmas.json", list(pal))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    build_wheels()
    build_texture_snow()
    snow_ribbon()
    palettes()
