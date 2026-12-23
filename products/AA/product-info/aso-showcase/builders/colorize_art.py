"""One-off: tô màu tranh Artasy (bộ màu chấm tay có sẵn) ra RGBA 2048 để dùng làm tư liệu dựng ảnh store."""
import json, sys, re
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRODUCT = HERE.parents[1]                       # <repo>/products/<MÃ> (thư mục làm việc nằm ở <MÃ>/scratchpad/<tên>)
SRC = PRODUCT / "product-info" / "playable-ads" / "applovin" / "_src"
OUT = HERE / "art_build"                        # colorize_batch.py chép bản dùng được sang art/
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(SRC))
import author_colorway as ac  # noqa: E402

HI = 2048


def raster_hi(art):
    from playwright.sync_api import sync_playwright
    svg = (SRC / f"{art}.svg").read_text(encoding="utf-8")
    m = re.search(r'<g\s+transform="([^"]*)"\s+fill="([^"]*)"\s+stroke="none"\s*>(.*?)</g>', svg, re.S)
    g = f'<g transform="{m.group(1)}" fill="{m.group(2)}" stroke="none">{m.group(3)}</g>'
    html = OUT / f"hi_{art}.html"
    html.write_text(f'<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048" '
                    f'width="{HI}" height="{HI}"><rect width="2048" height="2048" fill="#fff"/>{g}</svg></body></html>', encoding="utf-8")
    png = OUT / f"hi_{art}.png"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": HI, "height": HI}, device_scale_factor=1)
        pg.goto("file:///" + html.as_posix())
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(png))
        b.close()
    html.unlink()
    return np.asarray(Image.open(png).convert("L")).astype(np.float32) / 255


import colorsys, pickle


def shift(c, dh=0.0, ds=1.0, dv=1.0):
    h, sat, v = colorsys.rgb_to_hsv(*(np.clip(c, 0, 255) / 255))
    h = (h + dh / 360.0) % 1.0
    r, g, b = colorsys.hsv_to_rgb(h, min(1, sat * ds), min(1, v * dv))
    return np.array([r, g, b]) * 255


def build(art, variants=None):
    mp = json.loads((SRC / "colorways" / f"{art}.map.json").read_text(encoding="utf-8"))
    cache = OUT / f"lab_{art}.pkl"
    if cache.exists():
        lab, regs = pickle.load(open(cache, "rb"))
    else:
        img, lab, regs = ac.regions(art)           # 1024 label
        pickle.dump((lab, regs), open(cache, "wb"))
    by_n = {r["n"]: r for r in regs}
    colors = {}
    for n, h in mp["regions"].items():
        r = by_n[int(n)]
        colors[r["id"]] = ac.hex2rgb(h)
    out_id = next((r["id"] for r in regs if r["outside"]), None)
    if mp.get("outside") and out_id is not None:
        colors[out_id] = ac.hex2rgb(mp["outside"])
    ink = np.array([62, 59, 71], float)
    for r in regs:                                           # vùng nhỏ thừa hưởng màu quanh nó (như playable)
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
    # tràn màu xuống dưới nét
    lab_b = lab.copy()
    for _ in range(6):
        z = lab_b == 0
        nb = np.zeros_like(lab_b)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(lab_b, (dy, dx), (0, 1))
            nb = np.where((nb == 0) & (sh > 0), sh, nb)
        lab_b = np.where(z, nb, lab_b)
    lum = raster_hi(art)
    outm = (lab == out_id).astype(np.uint8) * 255 if out_id is not None else np.zeros_like(lab, np.uint8)
    outm = np.asarray(Image.fromarray(outm).resize((HI, HI), Image.NEAREST)) > 127
    er = outm.copy()
    for _ in range(2):
        e = er.copy()
        e[1:] &= er[:-1]; e[:-1] &= er[1:]; e[:, 1:] &= er[:, :-1]; e[:, :-1] &= er[:, 1:]
        er = e
    alpha = np.where(er, 1 - lum, 1.0)
    # bản nét (giấy trắng trong khung)
    rgb_l = np.where(er[..., None], 0.0, np.repeat(lum[..., None], 3, 2))
    Image.fromarray(np.dstack([rgb_l * 255, alpha * 255]).astype(np.uint8), "RGBA").save(OUT / f"{art}_line.png", optimize=True)
    variants = variants or {"": None}
    for vname, fn in variants.items():
        lut = np.zeros((lab.max() + 1, 3), np.uint8) + 255
        for rid, c in colors.items():
            cc = fn(c) if fn else c
            lut[rid] = np.clip(cc, 0, 255).astype(np.uint8)
        if out_id is not None and out_id not in colors:
            lut[out_id] = (255, 255, 255)
        col = np.asarray(Image.fromarray(lut[lab_b]).resize((HI, HI), Image.BICUBIC)).astype(np.float32) / 255
        rgb = np.where(er[..., None], 0.0, col * lum[..., None])
        rgba = np.dstack([np.clip(rgb * 255, 0, 255), np.clip(alpha * 255, 0, 255)]).astype(np.uint8)
        name = f"{art}{('__' + vname) if vname else ''}"
        Image.fromarray(rgba, "RGBA").save(OUT / f"{name}.png", optimize=True)
        white = Image.new("RGBA", (HI, HI), (255, 255, 255, 255))
        white.alpha_composite(Image.fromarray(rgba, "RGBA"))
        white.convert("RGB").resize((512, 512), Image.LANCZOS).save(OUT / f"{name}_prev.png")
    print(art, mp["name"][:60])


VARS = {
    "1810340001": {"": None, "mint": lambda c: shift(c, -70, 1.0, 1.0), "r40": lambda c: shift(c, 40, 1.0, 1.0), "r150": lambda c: shift(c, 150, 1.0, 1.0), "r190": lambda c: shift(c, 190, 1.0, 1.0), "r-130": lambda c: shift(c, -130, 1.0, 1.0)},
    "1810310001": {"": None, "mint": lambda c: shift(c, 95, 0.9, 1.0), "peach": lambda c: shift(c, -70, 1.0, 1.0)},
    "2820160001": {"": None, "mint": lambda c: shift(c, 95, 0.9, 1.0), "peach": lambda c: shift(c, -70, 1.0, 1.0)},
    "1940440001": {"": None},
    "3190010001": {"": None},
    "1260100001": {"": None, "vivid": lambda c: shift(c, 0, 1.72, 0.97)},
    "3200360001": {"": None, "vivid": lambda c: shift(c, 0, 1.55, 0.97)},
}


if __name__ == "__main__":
    for a in sys.argv[1:]:
        build(a, VARS.get(a))
