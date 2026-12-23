#!/usr/bin/env python3
"""Chỉnh màu cục bộ trên tranh header do máy vẽ (trước khi phóng 2×): vầng sáng sau gấu cam → kem hồng (hết đọc ra 'mặt trời/Halloween'),
cốc tím → hồng (tách khỏi rèm tím). Làm bằng tràn màu theo vùng + trộn viền chống răng cưa; chỉ cần numpy + Pillow."""
import sys
from collections import deque
import numpy as np
from PIL import Image


def flood(a, seed, tol):
    h, w, _ = a.shape
    base = a[seed[1], seed[0]].astype(np.int32)
    m = np.zeros((h, w), bool)
    q = deque([seed]); m[seed[1], seed[0]] = True
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not m[ny, nx]:
                if np.abs(a[ny, nx].astype(np.int32) - base).max() <= tol:
                    m[ny, nx] = True; q.append((nx, ny))
    return m


def recolor(a, seed, tol, new, wall):
    m = flood(a, seed, tol)
    old = a[seed[1], seed[0]].astype(np.float32)
    out = a.astype(np.float32)
    out[m] = new
    # viền: pixel kề vùng mà là hỗn hợp (màu cũ ↔ màu tường) → trộn lại sang màu mới theo tỉ lệ
    band = m.copy()
    for _ in range(2):
        b = band.copy()
        b[1:] |= band[:-1]; b[:-1] |= band[1:]; b[:, 1:] |= band[:, :-1]; b[:, :-1] |= band[:, 1:]
        band = b
    band &= ~m
    wall = np.array(wall, np.float32); d = old - wall; dd = float(d @ d)
    ys, xs = np.nonzero(band)
    for y, x in zip(ys, xs):
        p = a[y, x].astype(np.float32)
        t = float(np.clip(((p - wall) @ d) / dd, 0, 1))
        if np.abs(p - (wall + t * d)).max() < 14:
            out[y, x] = p + t * (np.array(new, np.float32) - old)
    return np.clip(out, 0, 255).astype(np.uint8), int(m.sum())


src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert("RGB"))
a, n1 = recolor(a, (1000, 150), 16, (255, 229, 228), (133, 96, 157))      # vầng sáng sau gấu (nửa phải)
a, n1b = recolor(a, (760, 300), 16, (255, 229, 228), (133, 96, 157))     # nửa trái — bị đầu/mũ gấu cắt rời
n1 += n1b
a, n2 = recolor(a, (700, 560), 9, (243, 168, 173), (160, 130, 187))       # cốc
Image.fromarray(a).save(dst)
print("disc px", n1, "| cup px", n2)
