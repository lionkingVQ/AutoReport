"""Tài sản v4: bánh xe màu MODERN CHRISTMAS (đổi 9 mảnh) + 4 bảng màu (Modern/Classic Christmas, Vintage Harvest, Basic) + ống hút màu nhỏ giống app."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import xmas_assets2 as xa
from PIL import Image

MODERN_WHEEL = ["#C58A5E", "#7FB7A4", "#E9C9B8", "#F5EFE0", "#C8553D", "#1F6F6A", "#E8A33D", "#8C2F39", "#2E4A62"]
xa.D = np.array([xa.rgb(h) for h in MODERN_WHEEL])

def wheels():
    im = Image.open(HERE / "ui_el/cut/wheel_tablet.png"); xa.recolor(im).save(HERE / "ui_el/cut/wheel_tablet_modern.png")
    for src, dst in (("ui/brush_V.png", "ui/brush_V_modern.png"), ("ui/m_color_default.png", "ui/m_color_default_modern.png")):
        im = Image.open(HERE / src); box = xa.wheel_bbox(im)
        box = (max(0, box[0]), max(0, box[1]), min(im.width, box[2]), min(im.height, box[3]))
        xa.recolor(im, box).save(HERE / dst)

PAL = {
  "Classic Christmas": ["#7A1220", "#B3152B", "#D8272F", "#F2F0EA", "#FFFFFF", "#F4C542", "#C9A24B", "#0F5132", "#1F7A4D", "#4FA06A"],
  "Vintage Harvest": ["#5A3A22", "#8B5A2B", "#B8742F", "#D99A3D", "#E8C070", "#A44A2C", "#7A3B2E", "#6B7A3A", "#8E9A52", "#F0E2BE"],
  "Basic": ["#000000", "#3E3B47", "#8E8C99", "#D0CDD7", "#FFFFFF", "#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5"],
  "Modern Christmas": ["#0F3D3E", "#1F6F6A", "#7FB7A4", "#F5EFE0", "#E9C9B8", "#C8553D", "#E8A33D", "#8C2F39", "#2E4A62", "#D9C5B2"],
}
(HERE / "palettes_xmas4.json").write_text(json.dumps(PAL, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    wheels(); print("ok")
