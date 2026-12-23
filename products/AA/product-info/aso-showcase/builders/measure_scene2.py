"""Đo tương phản chữ THẬT cho cảnh kit.page(): ẩn chữ, lấy điểm nền SÁNG nhất dưới khung từng khối chữ (xấu nhất).
Chạy:  python measure_scene2.py <ipad|iphone> <tên-cảnh>     (đọc s4_<dev>_<tên>.html)
Đạt khi: tiêu đề trắng >= 4,5 · chữ phụ >= 4,5 · chữ nhấn (gradient hồng-đào-kem, tối thiểu #FFB0D6) >= 3,0 (chữ lớn).
"""
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
W = {"ipad": (2064, 2752), "iphone": (1290, 2796)}


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c[:3]
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


dev, name = sys.argv[1], sys.argv[2]
vw, vh = W[dev]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": vw, "height": vh})
    pg.goto((HERE / f"s4_{dev}_{name}.html").as_uri())
    pg.wait_for_timeout(1200)
    rects = pg.evaluate("""()=>({h1:document.querySelector('h1').getBoundingClientRect().toJSON(),
      em:[...document.querySelectorAll('h1 em')].map(e=>e.getBoundingClientRect().toJSON()),
      sub:document.querySelector('.sub').getBoundingClientRect().toJSON()})""")
    pg.add_style_tag(content="h1,.sub{visibility:hidden}")
    pg.wait_for_timeout(300)
    img = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
    b.close()


def worst(r, shrink=.2):
    box = (int(r["x"] + r["width"] * shrink), int(r["y"]), int(r["x"] + r["width"] * (1 - shrink)), int(r["y"] + r["height"]))
    return max(lum(px) for px in img.crop(box).resize((60, 20)).get_flattened_data())


h1 = round(1.05 / (worst(rects["h1"]) + .05), 2)
sub = round(1.05 / (worst(rects["sub"]) + .05), 2)
em = min([round((lum((0xFF, 0xB0, 0xD6)) + .05) / (worst(r, 0) + .05), 2) for r in rects["em"]] or [99])
ok = h1 >= 4.5 and sub >= 4.5 and em >= 3.0
print(f"{dev} {name} | tieu de {h1} | chu phu {sub} | chu nhan {em} |", "DAT" if ok else "CHUA DAT (tieu de/phu >= 4.5, chu nhan >= 3.0)")
