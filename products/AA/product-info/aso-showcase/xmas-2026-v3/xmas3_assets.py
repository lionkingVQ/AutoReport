#!/usr/bin/env python3
"""Tài sản v3: (1) bút 'autograph' tách nền lại cho liền thân, (2) ĐỔI MÀU phần sơn/đầu bút của dụng cụ Figma theo màu nét sẽ vẽ (đầu bút màu nào, nét màu đó),
(3) chép tranh mới (art_build2) sang art/ + art_s/ và tô biến thể bảng màu Noel cho tranh phong cảnh."""
import colorsys
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
BG = np.array([242, 239, 243])


def hex2rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def key_rowspan(name, tol=8):
    """Tách nền bằng 'lấp khoảng theo hàng' — dùng cho bút thân trắng gần trùng màu giấy."""
    im = Image.open(HERE / "el" / f"{name}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    d = np.abs(a - BG).max(axis=2)
    fg = d > tol
    out = np.zeros_like(fg)
    for y in range(fg.shape[0]):
        xs = np.where(fg[y])[0]
        if len(xs):
            out[y, xs.min():xs.max() + 1] = True
    out = ndi.binary_opening(out, iterations=2)
    lab, n = ndi.label(out)
    if n > 1:
        sizes = ndi.sum(out, lab, range(1, n + 1))
        out = lab == (1 + int(np.argmax(sizes)))
    alpha = Image.fromarray((out * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))
    res = Image.fromarray(np.dstack([a.astype(np.uint8), np.asarray(alpha)]), "RGBA")
    res = res.crop(res.getbbox())
    # cắt phần bóng đổ dưới đáy (≈4%)
    res = res.crop((0, 0, res.width, int(res.height * 0.965)))
    res.save(HERE / "ui_el/cut" / f"{name}.png")
    return res.size


def recolor_tool(name, target_hex, out_name):
    """Đổi phần màu tím (sơn/đầu bút/dải) sang màu đích, giữ độ sáng gốc → đầu bút khớp màu nét."""
    im = Image.open(HERE / "ui_el/cut" / f"{name}.png").convert("RGBA")
    a = np.asarray(im).astype(float)
    rgb = a[..., :3] / 255
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    purple = (b > g + 0.10) & (sat > 0.22)            # tím: xanh dương trội hơn xanh lá, đủ bão hoà
    th, tl, ts = colorsys.rgb_to_hls(*(hex2rgb(target_hex) / 255))
    out = a.copy()
    idx = np.where(purple)
    for y, x in zip(*idx):
        l = colorsys.rgb_to_hls(r[y, x], g[y, x], b[y, x])[1]
        # độ sáng gốc của tím ≈ 0.55–0.65 → ánh xạ sang độ sáng của màu đích, giữ chênh lệch (bóng/sáng)
        l2 = min(0.95, max(0.08, tl + (l - 0.60) * 1.0))
        rr, gg, bb = colorsys.hls_to_rgb(th, l2, ts)
        out[y, x, :3] = (rr * 255, gg * 255, bb * 255)
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(HERE / "ui_el/cut" / f"{out_name}.png")


def copy_arts(ids):
    (HERE / "art").mkdir(exist_ok=True)
    (HERE / "art_s").mkdir(exist_ok=True)
    for a in ids:
        for suf in ("", "_line"):
            src = HERE / "art_build2" / f"{a}{suf}.png"
            if src.exists():
                dst = HERE / "art" / f"{a}{suf}.png"
                dst.write_bytes(src.read_bytes())
                Image.open(dst).convert("RGBA").resize((1100, 1100), Image.LANCZOS).save(HERE / "art_s" / f"{a}{suf}.png", optimize=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("autograph", key_rowspan("autograph"))
    TOOLS = {"brush_soft": ("#F2B84B", "gold"), "grain": ("#3F9A62", "green"), "brush": ("#D8434F", "red"), "autograph": ("#8E2C3B", "wine"), "bucket": ("#D8434F", "red")}
    for n, (hx, tag) in TOOLS.items():
        recolor_tool(n, hx, f"{n}_{tag}")
    print("tools recolored")
