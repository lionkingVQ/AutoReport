#!/usr/bin/env python3
"""Tạo bản phông rút gọn (subset) Manrope + Petrona để nhúng vào playable (cấm tải phông ngoài).

Theo Figma Design System của Artasy: thân chữ = Manrope (Medium 500 / SemiBold 600 / Bold 700), tiêu đề = Petrona Bold.
Cả hai là phông mã nguồn mở (SIL OFL) lấy từ kho github.com/google/fonts. Chỉ giữ Latin cơ bản + vài dấu câu,
Manrope giữ dải wght 500–700, Petrona chốt wght 700 → mỗi file vài chục KB, dạng WOFF (không cần thư viện brotli).

Dùng:
    python products/AA/product-info/playable-ads/applovin/_src/make_fonts.py
Cần: fonttools (đã có trong requirements.txt nếu repo dùng Pillow/fonttools; không thì `pip install fonttools`).
"""
from __future__ import annotations

import io
import sys
import tempfile
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
OUT = HERE / "fonts"
CACHE = Path(tempfile.gettempdir()) / "artasy_fonts"
BASE = "https://github.com/google/fonts/raw/main/ofl"
SRC = {
    "manrope": f"{BASE}/manrope/Manrope%5Bwght%5D.ttf",
    "petrona": f"{BASE}/petrona/Petrona%5Bwght%5D.ttf",
}
# Latin cơ bản + NBSP, gạch ngang dài, nháy cong, mũi tên, dấu chấm giữa
UNICODES = list(range(0x20, 0x7F)) + [0xA0, 0x2014, 0x2013, 0x2018, 0x2019, 0x201C, 0x201D, 0x2192, 0xB7, 0x2026]


def fetch(name: str) -> Path:
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / f"{name}.ttf"
    if not dest.exists() or dest.stat().st_size == 0:
        req = urllib.request.Request(SRC[name], headers={"User-Agent": "Mozilla/5.0"})
        dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    return dest


def build(name: str, axis_limits: dict, out_name: str) -> None:
    font = TTFont(str(fetch(name)))
    opts = subset.Options()
    opts.layout_features = ["kern", "liga", "ccmp", "locl"]
    opts.name_IDs = [1, 2]
    s = subset.Subsetter(opts)
    s.populate(unicodes=UNICODES)
    s.subset(font)                       # cắt glyph trước, rồi mới khoá trục wght (đổi thứ tự dễ vỡ glyph .case)
    font = instancer.instantiateVariableFont(font, axis_limits)
    buf = io.BytesIO()
    font.flavor = "woff"
    font.save(buf)
    OUT.mkdir(exist_ok=True)
    (OUT / out_name).write_bytes(buf.getvalue())
    print(f"{out_name}: {len(buf.getvalue()):,} B")


if __name__ == "__main__":
    build("manrope", {"wght": (500, 700)}, "manrope-500-700.woff")
    build("petrona", {"wght": 700}, "petrona-700.woff")
