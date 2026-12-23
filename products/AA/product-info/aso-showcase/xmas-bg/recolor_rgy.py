#!/usr/bin/env python3
"""Đưa element Figma về 3 màu Đỏ - Xanh - Vàng: hồng/tím → đỏ, xanh dương → vàng (quả cầu tuyết: xanh dương → xanh thông). Giữ nguyên độ sáng/độ bão hoà/alpha."""
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC, DST = HERE / "fig_xmas/cut", HERE / "fig_xmas/cut_rgy"
DST.mkdir(parents=True, exist_ok=True)


def shift(im, blue_to):
    rgba = im.convert("RGBA")
    a = rgba.split()[3]
    hsv = np.array(rgba.convert("RGB").convert("HSV")).astype(float)
    h = hsv[..., 0] * 360 / 255
    s = hsv[..., 1] / 255
    m_pink = (s > .22) & (((h >= 275) & (h <= 350)))          # hồng - tím - magenta
    m_blue = (s > .18) & (h >= 200) & (h < 275)               # xanh dương - chàm (giữ nguyên xanh lục/xanh ngọc của thông, cỏ)
    out_h = h.copy()
    out_h[m_pink] = 356 + (h[m_pink] - 312) * .05                 # → đỏ
    out_h[m_blue] = blue_to + (h[m_blue] - 225) * .08             # → vàng hoặc xanh thông
    hsv[..., 0] = (out_h % 360) * 255 / 360
    # xanh dương → vàng: tăng sáng một chút để ra vàng chứ không ra nâu
    if blue_to < 100:
        hsv[..., 2][m_blue] = np.clip(hsv[..., 2][m_blue] * 1.12 + 12, 0, 255)
    rgb = Image.fromarray(hsv.astype("uint8"), "HSV").convert("RGB")
    rgb.putalpha(a)
    return rgb


for p in sorted(SRC.glob("*.png")):
    im = Image.open(p)
    to = 158 if p.stem == "snowglobe" else 44
    out = shift(im, to)
    if p.stem == "wreath":  # vòng nguyệt quế xanh ngọc → xanh thông
        hsv = np.array(out.convert("RGB").convert("HSV")).astype(float)
        h = hsv[..., 0] * 360 / 255
        m = (hsv[..., 1] > 40) & (h >= 150) & (h < 200)
        hsv[..., 0][m] = 142 * 255 / 360
        al = out.split()[3]
        out = Image.fromarray(hsv.astype("uint8"), "HSV").convert("RGB")
        out.putalpha(al)
    out.save(DST / p.name)
print("ok", len(list(DST.glob('*.png'))), "element")
