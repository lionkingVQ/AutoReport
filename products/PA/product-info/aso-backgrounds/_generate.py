#!/usr/bin/env python3
"""Sinh hai bộ ảnh nền cho ảnh cửa hàng của Panji.

Chạy:  python products/PA/product-info/aso-backgrounds/_generate.py
Sau đó: PROJECT_CODE=PA python scripts/aso-screenshot/build_bg_sets.py

Vì sao file này ở đây chứ không ở `scripts/`: đây là công thức nền RIÊNG của Panji
(mã màu của Panji, bố cục chừa trống 28% phía trên theo `aso-screenshot-guideline.md`
§1). Engine dùng chung không được mang màu của một sản phẩm, và bộ sinh nền dùng chung
trong `scripts/` có mã màu gõ cứng của sản phẩm khác.

Ba luật của nền, rút từ chính lượt dựng thử đầu tiên:
  1. Dải chữ (28% trên) phải PHẲNG — mọi khối sáng nằm hoàn toàn dưới mốc đó.
  2. Không hình có cạnh. Vết sọc và khối vuông mờ trông như lỗi in, không như thiết kế.
  3. Có một vệt sáng nhẹ ngay sau chỗ đặt điện thoại, để máy tách khỏi nền — nền tối
     mà không có vệt này thì điện thoại tối lẫn vào nền tối.

Ảnh sinh ra là tất định: cùng mã, cùng đầu ra, không dùng số ngẫu nhiên.
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

W, H = 1290, 2796
QUIET_TOP = 0.28   # dải chữ — phải phẳng
DEVICE_TOP = 0.30  # điện thoại bắt đầu quãng này

SETS = {
    "mono_navy": {   # nền tối, đúng giao diện thật của app
        "top": (0x1D, 0x18, 0x15),
        "bottom": (0x14, 0x11, 0x0F),
        "glow": (0x0E, 0x76, 0x6D),
        "glow_alpha": 40,
        "accent": (0xE2, 0xA5, 0x3E),
        "accent_alpha": 22,
        "halo": (0x3A, 0x33, 0x2A),
        "halo_alpha": 120,
    },
    "pastel": {      # nền kem sáng
        "top": (0xFA, 0xF5, 0xEF),
        "bottom": (0xF1, 0xEE, 0xE6),
        "glow": (0xDF, 0xEF, 0xEC),
        "glow_alpha": 190,
        "accent": (0xE8, 0xC0, 0x76),
        "accent_alpha": 34,
        "halo": (0xFF, 0xFF, 0xFC),
        "halo_alpha": 150,
    },
}


def vertical_gradient(top: tuple, bottom: tuple) -> Image.Image:
    strip = Image.new("RGB", (1, H))
    px = strip.load()
    for y in range(H):
        t = y / (H - 1)
        px[0, y] = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return strip.resize((W, H), Image.BILINEAR)


def radial(size: tuple, color: tuple, alpha: int) -> Image.Image:
    """Khối sáng tròn, mờ dần từ tâm ra — không có cạnh."""
    w, h = size
    small = max(24, min(w, h) // 28)
    sw, sh = max(8, w // small), max(8, h // small)
    layer = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    px = layer.load()
    cx, cy = (sw - 1) / 2, (sh - 1) / 2
    for y in range(sh):
        for x in range(sw):
            d = math.hypot((x - cx) / cx, (y - cy) / cy)
            if d >= 1:
                continue
            fall = math.cos(d * math.pi / 2) ** 2
            px[x, y] = color + (round(alpha * fall),)
    return layer.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(w // 40))


def paste_below_quiet(canvas: Image.Image, layer: Image.Image, cx: int, cy: int) -> None:
    """Dán khối sáng sao cho nó không bao giờ chạm dải chữ."""
    floor = round(H * QUIET_TOP)
    x = cx - layer.width // 2
    y = max(floor, cy - layer.height // 2)
    canvas.alpha_composite(layer, (max(-layer.width, x), y))


def build_frame(cfg: dict, index: int) -> Image.Image:
    """index 1..8 — cùng một họ, khác nhau ở vị trí và cỡ khối sáng."""
    canvas = vertical_gradient(cfg["top"], cfg["bottom"]).convert("RGBA")
    phase = (index - 1) / 8.0

    # vệt sáng sau chỗ đặt điện thoại — tách máy khỏi nền
    halo = radial((round(W * 1.35), round(H * 0.62)), cfg["halo"], cfg["halo_alpha"])
    paste_below_quiet(canvas, halo, W // 2, round(H * 0.58))

    # khối sáng chính, đổi chỗ theo từng khung
    gw = round(W * (1.05 + 0.30 * (0.5 + 0.5 * math.sin(phase * math.tau))))
    glow = radial((gw, round(gw * 0.9)), cfg["glow"], cfg["glow_alpha"])
    gx = round(W * (0.5 + 0.34 * math.cos(phase * math.tau + 0.6)))
    gy = round(H * (0.50 + 0.26 * (0.5 + 0.5 * math.sin(phase * math.tau + 1.2))))
    paste_below_quiet(canvas, glow, gx, gy)

    # một điểm nhấn hổ phách duy nhất, rất nhạt
    aw = round(W * (0.44 + 0.14 * ((index * 3) % 5) / 5))
    acc = radial((aw, aw), cfg["accent"], cfg["accent_alpha"])
    ax = round(W * (0.16 + 0.68 * ((index * 5) % 7) / 7))
    ay = round(H * (0.62 + 0.24 * ((index * 2) % 6) / 6))
    paste_below_quiet(canvas, acc, ax, ay)

    return canvas.convert("RGB").filter(ImageFilter.GaussianBlur(2))


def main() -> int:
    root = Path(__file__).resolve().parent / "sets"
    for name, cfg in SETS.items():
        out = root / name
        out.mkdir(parents=True, exist_ok=True)
        for i in range(1, 9):
            path = out / f"{i:02d}.png"
            build_frame(cfg, i).save(path, "PNG", optimize=True)
            print(f"  {path.relative_to(root.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
