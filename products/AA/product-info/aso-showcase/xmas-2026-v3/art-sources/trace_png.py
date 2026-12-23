#!/usr/bin/env python3
"""PNG nét đen trên nền trắng (kho Drive Artasy) → SVG đúng dạng potrace mà build.py / author_colorway.py đọc (2048×2048, MỘT <g fill=#000> chứa path đen).
Dùng khi kho Drive chỉ có bản PNG của tranh (không có SVG potrace). OpenCV thay potrace: làm mượt nhẹ rồi lấy đường bao (RETR_CCOMP → ngoài/lỗ ngược chiều nên tô nonzero ra đúng lỗ).
    python _src/trace_png.py <ảnh.png> <mã tranh>      # ghi _src/<mã tranh>.svg
Ảnh không vuông được cắt giữa về vuông (tranh có lề trắng nên không mất nét)."""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
N = 2048


def trace(png: str, art: str) -> Path:
    img = cv2.imread(png, cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    s = min(h, w)
    y0, x0 = (h - s) // 2, (w - s) // 2
    img = cv2.resize(img[y0:y0 + s, x0:x0 + s], (N, N), interpolation=cv2.INTER_CUBIC)
    img = cv2.GaussianBlur(img, (0, 0), 0.8)
    ink = (img < 140).astype(np.uint8) * 255
    cnts, hier = cv2.findContours(ink, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    parts = []
    for c in cnts:
        if len(c) < 4 or abs(cv2.contourArea(c)) < 6:
            continue
        c = cv2.approxPolyDP(c, 0.9, True)
        if len(c) < 3:
            continue
        pts = c.reshape(-1, 2)
        parts.append("M" + "L".join(f"{x},{y}" for x, y in pts) + "Z")
    svg = (f'<?xml version="1.0" standalone="no"?>\n<svg version="1.0" xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 {N} {N}">\n'
           f'<rect id="background" x="0" y="0" width="{N}" height="{N}" fill="white"/>\n'
           f'<g transform="translate(0,0)" fill="#000000" stroke="none">\n<path d="{" ".join(parts)}"/>\n</g>\n</svg>\n')
    out = HERE / f"{art}.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"đã ghi {out.name}: {len(parts)} đường bao, {out.stat().st_size:,} B")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    trace(sys.argv[1], sys.argv[2])
