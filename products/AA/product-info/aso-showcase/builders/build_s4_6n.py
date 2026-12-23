"""Artasy (AA) — khung 6 "Got five minutes?" BẢN THIẾT KẾ LẠI 22/10 tối (iPad 13" + iPhone 6.9"; Android dựng từ bản iPhone qua SHOWCASE_WIDEN).

Lý do (Leader): bố cục cũ trống — máy với màn hình mờ lớn + ba thẻ dồn xuống đáy. Bản mới KHÔNG dùng máy:
  • "Thẻ mục" nhấc ra từ màn Home thật của app: tiêu đề mục "5-minute Colorings · See All" + hàng trang tô nét thật (cắt từ ui_s2/m_home_full.png),
    nghiêng nhẹ, khoanh hồng quanh tiêu đề mục — đúng tính năng đang nói tới.
  • Dưới là 3 trang ĐÃ TÔ HẾT (cốc ca cao · waffle kem dâu · thỏ nướng marshmallow) — thẻ polaroid lớn, xếp chéo, đè mép nhau: lấp kín khung, kể chuyện "trang nhỏ → tô xong".
Chạy: PYTHONIOENCODING=utf-8 python build_s4_6n.py [ipad|iphone]   (SHOWCASE_BASE=1 SHOWCASE_TAG=<tag> SHOWCASE_WIDEN=<px> để dựng lớp nền không chữ).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_s4_6 as b6  # noqa: E402
import kit  # noqa: E402
from callout_lib import ASSETS  # noqa: E402

NAME = "6_five-minutes_n"
SRC = "ui_s2/m_home_full.png"
BOX = (0, 4100, 1560, 4820)                  # mục "5-minute Colorings" (tiêu đề + See All + 3 trang nét) trong ảnh Home dài
RING = (38, 18, 722, 135)                    # khoanh quanh tiêu đề mục (px của ảnh cắt)


def section_asset():
    im = Image.open(HERE / SRC).convert("RGBA").crop(BOX)
    w, h = im.size
    k = 4
    m = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=64 * k, fill=255)
    im.putalpha(m.resize((w, h), Image.LANCZOS))
    p = ASSETS / "s46n_section.png"
    im.save(p)
    return f"callout_assets/{p.name}", w, h


def section_card(x, y, w, rot, z=46):
    """Thẻ mục nhấc ra: ảnh thật + khoanh hồng quanh tiêu đề mục. (x,y) = góc trái-trên trước khi xoay."""
    src, sw, sh = section_asset()
    k = w / sw
    h = sh * k
    rx0, ry0, rx1, ry1 = RING
    ring = (f'<div style="position:absolute;left:{rx0 / sw * 100:.2f}%;top:{ry0 / sh * 100:.2f}%;width:{(rx1 - rx0) / sw * 100:.2f}%;height:{(ry1 - ry0) / sh * 100:.2f}%;'
            f'border:{max(7, 11 * k):.0f}px solid #F084A4;border-radius:999px;box-shadow:0 0 0 {max(4, 6 * k):.0f}px rgba(255,255,255,.92),0 0 {40 * k:.0f}px rgba(240,132,164,.75);z-index:3"></div>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<div style="position:absolute;inset:-{14 * k:.0f}px;background:#fff;border-radius:{(64 + 14) * k:.0f}px;'
            f'box-shadow:0 70px 100px -24px rgba(30,5,70,.62),0 16px 40px rgba(30,5,70,.3)"></div>'
            f'<img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;display:block">{ring}</div>'), h


CFG = {
    "ipad": dict(
        card=(120, 830, 1830, -2.2),
        pages=[("mug", "done", 56, 1800, 730, -6, "#F6A596", -4), ("waffle", "done", 668, 1890, 760, 2.5, "#B1D7F3", 2),
               ("rabbit", "done", 1268, 1790, 730, 6.5, "#FFD71C", 3)],
        strokes=[("M -60 1745 C 500 1700, 1500 1660, 2140 1600", 190, "#F084A4", 5), ("M -60 2650 C 400 2600, 900 2640, 1300 2590", 150, "#FFB347", 8),
                 ("M 1100 2720 C 1500 2700, 1850 2620, 2130 2500", 170, "#C0B2E3", 11)],
        deco=lambda: (kit.sparkle(1960, 760, 110, "#fff", 8) + kit.sparkle(120, 770, 80, "#FFE5E4", -10, .95) + kit.sparkle(1000, 1730, 70, "#FFE5E4", 0, .9)
                      + kit.sparkle(1980, 2640, 96, "#fff", 12) + kit.sparkle(70, 2640, 70, "#fff", 0, .9)
                      + kit.dot(60, 1700, 22, "#F59F84") + kit.dot(2010, 1700, 24, "#F084A4") + kit.dot(1000, 2690, 20, "#9EC582") + kit.dot(180, 2430, 18, "#C0B2E3")),
        glow=lambda: kit.glow(-200, 900, 2500, 1900, "rgba(240,132,164,.55)", .5),
    ),
    "iphone": dict(
        card=(70, 700, 1150, -2.2),
        pages=[("mug", "done", 44, 1330, 590, -6, "#F6A596", -4), ("rabbit", "done", 600, 1380, 610, 5.5, "#FFD71C", 3),
               ("waffle", "done", 300, 1870, 700, -2, "#B1D7F3", 2)],
        strokes=[("M -60 1300 C 400 1260, 900 1220, 1360 1150", 150, "#F084A4", 5), ("M -60 2480 C 300 2440, 600 2400, 900 2350", 130, "#FFB347", 8),
                 ("M 700 2780 C 950 2760, 1150 2700, 1340 2560", 140, "#C0B2E3", 11)],
        deco=lambda: (kit.sparkle(1180, 650, 80, "#fff", 8) + kit.sparkle(80, 660, 56, "#FFE5E4", -10, .95) + kit.sparkle(660, 1290, 56, "#FFE5E4", 0, .9)
                      + kit.sparkle(1210, 2090, 70, "#fff", 12) + kit.sparkle(70, 2560, 64, "#fff", 0, .9)
                      + kit.dot(40, 1290, 18, "#F59F84") + kit.dot(1250, 1290, 20, "#F084A4") + kit.dot(1180, 2640, 16, "#9EC582") + kit.dot(60, 2330, 16, "#C0B2E3")),
        glow=lambda: kit.glow(-100, 700, 1500, 1700, "rgba(240,132,164,.55)", .5),
    ),
}


def build(dev):
    c = kit.copy(6)
    cfg = CFG[dev]
    W, H = kit.DEV[dev]["W"], kit.DEV[dev]["H"]
    body = ""
    for d, wdt, col, seed in cfg["strokes"]:
        body += b6.paint(d, W, H, wdt, col, .93, seed)
    x, y, w, rot = cfg["card"]
    html, ch = section_card(x, y, w, rot)
    body += html
    for i, (art, kind, px, py, S, rot_, tape, trot) in enumerate(cfg["pages"]):
        body += b6.page_card(kind, art, px, py, S, rot_, 40 + i, tape, trot, uid=f"n{dev[:2]}{i}")
    body += cfg["deco"]()
    return kit.page(NAME, dev, b6.BG_INDIGO, cfg["glow"](), body, c["title"], c["sub"])


if __name__ == "__main__":
    for d in (sys.argv[1:] or ["ipad", "iphone"]):
        build(d)
