"""Dán CHỮ theo từng ngôn ngữ lên LỚP NỀN không chữ (render_bases.py) -> bộ ảnh store theo locale.

  python i18n_compose.py [--locales en-US,de-DE,...] [--frames 1,2,...] [--targets apple_iphone,apple_ipad,play_phone,play_tablet]
                         [--out i18n_out]

Với mỗi (biến thể, khung): mở HTML của lớp nền, ẩn mọi thứ trừ <h1>/.sub, nền trong suốt, gán chữ của locale, TỰ CO CỠ cho vừa bề ngang
(chừa lề), chụp lớp chữ RGBA, dán lên PNG nền, rồi (Android) cắt đỉnh + thu về 1080x1920. Ghi RGB PNG (không alpha).

Đích:
  apple_iphone : base/iphone  -> out/apple_iphone/<locale>/NN_slug.png (1290x2796)
  apple_ipad   : base/ipad    -> out/apple_ipad/<locale>/NN_slug.png   (2064x2752)
  play_phone   : base/android -> out/play_phone/<locale>/NN_slug.png   (1080x1920)
  play_tablet  : bản sao apple_ipad (2064x2752, dùng cho cả 7" và 10")
Ngôn ngữ lấy từ copy_deck_i18n.json (store_map: locale store -> bộ chữ).
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_bases import ANDROID_WIDEN, FRAMES  # noqa: E402

SLUGS = {1: "hello-artist", 2: "palette", 3: "color-pick", 4: "brushes", 5: "artists", 6: "five-minutes", 7: "your-pace", 8: "color-your-calm"}
# biến thể: (tag lớp nền, dev kit, kích thước trang lớp nền, lề an toàn của chữ trên trang, kích thước đích)
VARIANTS = {
    "apple_iphone": dict(tag="iphone", dev="iphone", page=(1290, 2796), margin=92, final=(1290, 2796), crop_top=0),
    "apple_ipad": dict(tag="ipad", dev="ipad", page=(2064, 2752), margin=150, final=(2064, 2752), crop_top=0),
    "play_phone": dict(tag="android", dev="iphone", page=(1290 + 2 * ANDROID_WIDEN, 2796), margin=92 + ANDROID_WIDEN, final=(1080, 1920), crop_top=53),
}
TEXT_CSS = """
html,body{background:transparent!important}
body>*:not(h1):not(.sub):not(style):not(script){display:none!important}
h1,.sub{visibility:visible!important;white-space:nowrap!important}
"""
FIT_JS = """
([title, sub, maxW, minScale]) => {
  const h1 = document.querySelector('h1'), sb = document.querySelector('.sub');
  h1.innerHTML = title; sb.innerHTML = sub;
  h1.style.fontSize = ''; sb.style.fontSize = '';
  const out = {};
  for (const [k, el] of [['h1', h1], ['sub', sb]]) {
    const base = parseFloat(getComputedStyle(el).fontSize);
    let fs = base;
    const rng = document.createRange(); rng.selectNodeContents(el);
    let w = rng.getBoundingClientRect().width;
    while (w > maxW && fs > base * minScale) { fs -= 2; el.style.fontSize = fs + 'px'; w = rng.getBoundingClientRect().width; }
    out[k] = {base, fs, w, fit: w <= maxW + 0.5};
  }
  const r1 = h1.getBoundingClientRect(), r2 = sb.getBoundingClientRect();
  out.bottom = Math.max(r1.bottom, r2.bottom);
  out.rects = {h1: r1.toJSON(), sub: r2.toJSON(), em: [...document.querySelectorAll('h1 em')].map(e => e.getBoundingClientRect().toJSON())};
  return out;
}
"""


def _lin(c):
    import numpy as np
    c = c / 255.0
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


CONTRAST_SHRINK = 0.04   # co khung chữ 4% mỗi cạnh (trước là 15%: trang trí ở ĐUÔI dòng phụ đề dài nằm ngoài vùng đo → lọt cổng)


def worst_contrast(base_rgb, rect, text_lum, shrink=CONTRAST_SHRINK):
    """Tương phản xấu nhất của chữ (độ chói text_lum) với NỀN dưới khung chữ: lấy p99 độ chói nền trong khung (co 4%) — bắt cả
    ngôi sao/vệt sáng/thẻ trắng lọt dưới chữ. Cùng tinh thần measure_scene2.py nhưng chạy trên MỌI ngôn ngữ."""
    import numpy as np
    x0, y0, x1, y1 = rect["x"], rect["y"], rect["x"] + rect["width"], rect["y"] + rect["height"]
    dx, dy = (x1 - x0) * shrink, (y1 - y0) * shrink
    box = base_rgb[int(max(0, y0 + dy)):int(y1 - dy), int(max(0, x0 + dx)):int(x1 - dx)]
    if box.size == 0:
        return None
    lum = 0.2126 * _lin(box[..., 0]) + 0.7152 * _lin(box[..., 1]) + 0.0722 * _lin(box[..., 2])
    return round(float((text_lum + 0.05) / (np.percentile(lum, 99) + 0.05)), 2)


ACCENT_LUM = 0.5716      # chữ nhấn gradient: đầu tối nhất #FFB0D6
TITLE_LUM = 1.0          # chữ trắng
SUB_LUM = 0.93           # phụ đề trắng ~96% đục


def load_deck():
    d = json.load(open(HERE / "copy_deck_i18n.json", encoding="utf-8"))
    return d["store_map"], d["decks"]


def base_html(variant, n):
    v = VARIANTS[variant]
    return HERE / f"s4_{v['dev']}_{FRAMES[n][1]}__{v['tag']}.html"


def base_png(variant, n):
    v = VARIANTS[variant]
    return HERE / "base" / v["tag"] / v["dev"] / f"{FRAMES[n][1]}.png"


def compose(variants, locales, frames, out_root, min_scale=0.74):
    store_map, decks = load_deck()
    report = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for variant in variants:
            v = VARIANTS[variant]
            W, H = v["page"]
            for n in frames:
                html, png = base_html(variant, n), base_png(variant, n)
                if not html.exists() or not png.exists():
                    report.append(dict(variant=variant, frame=n, error="thiếu lớp nền"))
                    continue
                base = Image.open(png).convert("RGB")
                assert base.size == (W, H), (variant, n, base.size, (W, H))
                page = browser.new_page(viewport={"width": W, "height": H})
                page.goto(html.as_uri())
                page.add_style_tag(content=TEXT_CSS)
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(500)
                for loc in locales:
                    deck = decks[store_map[loc]]
                    s = next(x for x in deck if x["n"] == n)
                    fit = page.evaluate(FIT_JS, [s["title"], s["sub"], W - 2 * v["margin"], min_scale])
                    page.wait_for_timeout(60)
                    clip_h = int(min(H, fit["bottom"] + 120))
                    shot = page.screenshot(clip={"x": 0, "y": 0, "width": W, "height": clip_h}, omit_background=True)
                    import io
                    layer = Image.open(io.BytesIO(shot)).convert("RGBA")
                    comp = base.copy().convert("RGBA")
                    comp.alpha_composite(layer, (0, 0))
                    comp = comp.convert("RGB")
                    if v["final"] != (W, H):
                        comp = comp.crop((0, v["crop_top"], W, H)).resize(v["final"], Image.LANCZOS)
                    import numpy as _np
                    base_np = _np.asarray(base)
                    rects = fit["rects"]
                    contrast = {
                        "title": worst_contrast(base_np, rects["h1"], TITLE_LUM),
                        "sub": worst_contrast(base_np, rects["sub"], SUB_LUM),
                        "accent": min([c for c in (worst_contrast(base_np, r, ACCENT_LUM) for r in rects["em"]) if c is not None] or [None]) if rects["em"] else None,
                    }
                    d = out_root / variant / loc
                    d.mkdir(parents=True, exist_ok=True)
                    f = d / f"{n:02d}_{SLUGS[n]}.png"
                    comp.save(f, optimize=False)
                    layer.save(out_root / "_text_layers" / variant / loc / f"{n:02d}.png") if (out_root / "_text_layers").exists() else None
                    report.append(dict(variant=variant, locale=loc, frame=n, file=str(f.relative_to(out_root)), h1=fit["h1"], sub=fit["sub"], contrast=contrast))
                page.close()
        browser.close()
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--locales", default="en-US,en-GB,en-AU,en-CA,de-DE,fr-FR,fr-CA,es-ES,vi")
    ap.add_argument("--frames", default="1,2,3,4,5,6,7,8")
    ap.add_argument("--targets", default="apple_iphone,apple_ipad,play_phone,play_tablet")
    ap.add_argument("--out", default="i18n_out")
    ap.add_argument("--debug-layers", action="store_true")
    a = ap.parse_args()
    out_root = (HERE / a.out)
    out_root.mkdir(exist_ok=True)
    if a.debug_layers:
        (out_root / "_text_layers").mkdir(exist_ok=True)
        for var in VARIANTS:
            for loc in a.locales.split(","):
                (out_root / "_text_layers" / var / loc).mkdir(parents=True, exist_ok=True)
    targets = a.targets.split(",")
    variants = [t for t in targets if t in VARIANTS]
    locales = a.locales.split(",")
    frames = [int(x) for x in a.frames.split(",")]
    rep = compose(variants, locales, frames, out_root)
    if "play_tablet" in targets:
        # Play máy tính bảng 7"/10": cạnh 320–3840, tỉ lệ <= 2:1, TỐI ĐA 8 MB/ảnh -> thu 0,75 (1548x2064); nặng quá thì thu thêm tới khi < 7,6 MB.
        from PIL import Image as _I
        src = out_root / "apple_ipad"
        for loc in locales:
            dst = out_root / "play_tablet" / loc
            dst.mkdir(parents=True, exist_ok=True)
            for f in sorted((src / loc).glob("*.png")):
                im = _I.open(f).convert("RGB")
                scale = 0.75
                while True:
                    out = im.resize((round(im.width * scale / 4) * 4, round(im.height * scale / 4) * 4), _I.LANCZOS)
                    out.save(dst / f.name, optimize=True)
                    if (dst / f.name).stat().st_size <= 7_600_000 or scale < 0.5:
                        break
                    scale -= 0.05
    bad = [r for r in rep if "error" in r or not r["h1"]["fit"] or not r["sub"]["fit"]]
    shrunk = [r for r in rep if "error" not in r and (r["h1"]["fs"] < r["h1"]["base"] or r["sub"]["fs"] < r["sub"]["base"])]
    low = [r for r in rep if "error" not in r and ((r["contrast"]["title"] or 99) < 4.5 or (r["contrast"]["sub"] or 99) < 4.5 or (r["contrast"]["accent"] or 99) < 3.0)]
    json.dump(rep, open(out_root / "compose_report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"tương phản chữ/nền không đạt (tiêu đề/phụ >= 4,5; nhấn >= 3,0): {len(low)}")
    for r in low[:40]:
        print("  THAP:", r["variant"], r["locale"], f"#{r['frame']}", r["contrast"])
    print(f"{len(rep)} ảnh; không vừa: {len(bad)}; co chữ: {len(shrunk)}")
    for r in bad:
        print("KHONG VUA:", r)
    for r in shrunk[:60]:
        print(f"  co: {r['variant']} {r['locale']} #{r['frame']} h1 {r['h1']['base']:.0f}->{r['h1']['fs']:.0f} sub {r['sub']['base']:.0f}->{r['sub']['fs']:.0f}")
