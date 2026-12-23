#!/usr/bin/env python3
"""Dựng tranh Artasy ĐÃ TÔ XONG ở độ phân giải cao (nền ngoài khung trong suốt) cho ảnh header / search result.

Dùng lại bộ màu chuẩn của playable (`product-info/playable-ads/applovin/_src/colorways/<mã>.map.json`)
và logic gắn nhãn vùng của `author_colorway.py`; khác ở chỗ lớp màu dựng ở 1024 rồi nở lên 2048 và
đặt NÉT 2048 sắc lên trên → viền không răng cưa khi phóng to trong ảnh 3840 px.

    python render_art.py 3190010001 1810310001 ...     # mã tranh (bỏ trống = cả 13 tranh trong arts.json)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
SRC = REPO / "products" / "AA" / "product-info" / "playable-ads" / "applovin" / "_src"
sys.path.insert(0, str(SRC))
import author_colorway as ac  # noqa: E402

OUT = HERE / "art"
BIG = 2048


def _dilate(mask: np.ndarray, iters: int) -> np.ndarray:
    m = mask.copy()
    for _ in range(iters):
        n = m.copy()
        n[1:] |= m[:-1]
        n[:-1] |= m[1:]
        n[:, 1:] |= m[:, :-1]
        n[:, :-1] |= m[:, 1:]
        m = n
    return m


def _raster_big(art: str, n: int) -> Image.Image:
    from playwright.sync_api import sync_playwright

    svg = (SRC / f"{art}.svg").read_text(encoding="utf-8")
    m = re.search(r'<g\s+transform="([^"]*)"\s+fill="([^"]*)"\s+stroke="none"\s*>(.*?)</g>', svg, re.S)
    if not m:
        raise SystemExit("SVG không đúng dạng potrace")
    g = f'<g transform="{m.group(1)}" fill="{m.group(2)}" stroke="none">{m.group(3)}</g>'
    page_html = (f'<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048" '
                 f'width="{n}" height="{n}"><rect width="2048" height="2048" fill="#fff"/>{g}</svg></body></html>')
    tmp = ac.WORK / f"big_{art}.png"
    ac.WORK.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": n, "height": n}, device_scale_factor=1)
        pg.set_content(page_html)
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(tmp))
        b.close()
    return Image.open(tmp).convert("L")


def render(art: str, left_only: float | None = None) -> Path:
    data = json.loads((ac.CW_DIR / f"{art}.map.json").read_text(encoding="utf-8"))
    img, lab, regs = ac.regions(art)                       # 1024
    colors = {}
    for n, h in data["regions"].items():
        r = next(r for r in regs if r["n"] == int(n))
        colors[r["id"]] = ac.hex2rgb(h)
    out_reg = next((r for r in regs if r["outside"]), None)
    if left_only is not None:                               # "đang tô dở": vùng có tâm nằm bên phải mốc để trắng nguyên vật
        by_id = {r["id"]: r for r in regs}
        colors = {rid: c for rid, c in colors.items() if by_id[rid]["cx"] <= left_only * ac.N}
    if data.get("outside") and out_reg:
        colors[out_reg["id"]] = ac.hex2rgb(data["outside"])
    ink = np.array([62, 59, 71], float)
    for r in regs:                                          # vùng nhỏ chưa khai → thừa hưởng màu quanh (đậm hơn một chút)
        if r["id"] in colors or r["outside"]:
            continue
        votes = {}
        for a in range(8):
            dx, dy = np.cos(a * np.pi / 4), np.sin(a * np.pi / 4)
            for dist in range(4, 60, 2):
                x, y = int(round(r["sx"] + dx * dist)), int(round(r["sy"] + dy * dist))
                if not (0 <= x < ac.N and 0 <= y < ac.N):
                    break
                l = int(lab[y, x])
                if l and l != r["id"] and l in colors:
                    votes[l] = votes.get(l, 0) + 1
                    break
        if votes:
            c = colors[max(votes, key=votes.get)]
            lum = .299 * c[0] + .587 * c[1] + .114 * c[2]
            colors[r["id"]] = c + ((np.array([255, 255, 255.]) if lum < 70 else ink) - c) * ac.TINY_AMOUNT
    lut = np.zeros((lab.max() + 1, 3), np.uint8) + 255
    for rid, c in colors.items():
        lut[rid] = np.clip(c, 0, 255).astype(np.uint8)
    lab_b = lab.copy()                                      # màu tràn xuống dưới nét
    for _ in range(4):
        z = lab_b == 0
        nb = np.zeros_like(lab_b)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(lab_b, (dy, dx), (0, 1))
            nb = np.where((nb == 0) & (sh > 0), sh, nb)
        lab_b = np.where(z, nb, lab_b)
    out_id = out_reg["id"] if out_reg else None
    keep_outside = bool(data.get("outside"))
    flat = lut[lab_b]
    mask_in = np.ones(lab_b.shape, bool) if (out_id is None or keep_outside) else (lab_b != out_id)
    flat_img = Image.fromarray(flat).resize((BIG, BIG), Image.LANCZOS)
    mask_big = np.asarray(Image.fromarray((mask_in * 255).astype(np.uint8)).resize((BIG, BIG), Image.LANCZOS)) > 127
    if out_id is not None and not keep_outside:
        mask_big = _dilate(mask_big, 7)                      # giữ trọn nét khung
    lines = np.asarray(_raster_big(art, BIG)).astype(float) / 255.0       # 1 = giấy, 0 = nét
    rgb = (np.asarray(flat_img).astype(float) * lines[..., None]).astype(np.uint8)
    rgba = np.dstack([rgb, (mask_big * 255).astype(np.uint8)])
    im = Image.fromarray(rgba, "RGBA")
    bbox = im.getchannel("A").getbbox()
    im = im.crop(bbox)
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / (f"{art}.png" if left_only is None else f"{art}_partial.png")
    im.save(p, optimize=True)
    if left_only is not None:
        return p
    # bản CHỈ NÉT trên giấy trắng (cùng khung cắt) — để dựng cảnh "đang tô dở" bằng mặt nạ CSS
    paper = (np.stack([lines * 255] * 3, -1)).astype(np.uint8)
    Image.fromarray(np.dstack([paper, (mask_big * 255).astype(np.uint8)]), "RGBA").crop(bbox).save(OUT / f"{art}_lines.png", optimize=True)
    return p


if __name__ == "__main__":
    args = sys.argv[1:]
    frac = None
    if args and args[0].startswith("--partial="):          # vd --partial=0.6 3190010001
        frac = float(args.pop(0).split("=", 1)[1])
    ids = args or [a["id"] for a in json.loads((SRC / "arts.json").read_text(encoding="utf-8"))["arts"]]
    for i in ids:
        print(i, render(i, frac).name, flush=True)
