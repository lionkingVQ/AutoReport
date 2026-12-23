#!/usr/bin/env python3
"""Trích brand pack của Artasy từ TRANG STORE hiện tại (App Store, qua iTunes lookup công khai).

Dùng:
    python products/AA/product-info/brand-pack-extracted/extract_from_store.py
    python products/AA/product-info/brand-pack-extracted/extract_from_store.py --cache <thư mục tạm> --country us

Làm gì: tải icon + toàn bộ ảnh iPhone/iPad đang live → đo màu nền, màu chữ, bảng màu trong UI,
màu icon bằng số đo trên điểm ảnh (không phán bằng mắt) → ghi `brand-tokens.extracted.json` cạnh file này.
Chỉ dùng Python chuẩn + Pillow + numpy (đã có trong requirements.txt). Ảnh tải về KHÔNG commit (cache ngoài repo).

Mọi toạ độ lấy mẫu (SWATCH_ROWS, SLIDER_ROWS…) là TOẠ ĐỘ ĐO TRÊN ẢNH 1000×2164 của iPhone 01 / 06 ở ngày chạy;
store đổi ảnh thì phải đo lại — script in cảnh báo nếu kích thước ảnh khác.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

APP_ID = "6744361460"          # asc_app_id của AA trong config/projects.json
OUT = Path(__file__).resolve().parent / "brand-tokens.extracted.json"
UA = {"User-Agent": "Mozilla/5.0"}

IPHONE_SIZE = (1000, 2164)     # kích thước tải về (theo tỉ lệ ảnh gốc 1242×2688 ≈ 0.462)
# Dải 10 chấm màu trong thanh màu của UI (iPhone 01 = palette "Phoenix Dawn", iPhone 06 = "Basic")
SWATCH_ROWS = {
    "Phoenix Dawn": {"img": "iphone_01.png", "y": 1955, "xs": [114, 200, 285, 371, 456, 542, 627, 713, 799, 884], "selected": 4},
    "Basic":        {"img": "iphone_06.png", "y": 1984, "xs": [202, 268, 334, 400, 466, 532, 600, 665, 731, 798], "selected": 4},
}
# Thanh trượt sắc độ (trắng → màu gốc → đậm) của cùng hai ảnh
SLIDER_ROWS = {
    "Phoenix Dawn": {"img": "iphone_01.png", "y": 1849, "x0": 95, "x1": 915},
    "Basic":        {"img": "iphone_06.png", "y": 1903, "x0": 185, "x1": 820},
}


def hx(rgb) -> str:
    return "#{:02x}{:02x}{:02x}".format(*[int(round(c)) for c in rgb])


def patch(im: Image.Image, x: int, y: int, r: int = 6):
    a = np.asarray(im.convert("RGB"))[y - r:y + r + 1, x - r:x + r + 1].reshape(-1, 3)
    return tuple(np.median(a, axis=0))


def fetch(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        return
    dest.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read())


def resize_url(u: str, w: int, h: int) -> str:
    return re.sub(r"/\d+x\d+bb\.(jpg|png)$", f"/{w}x{h}bb.png", u)


def download(cache: Path, country: str) -> dict:
    cache.mkdir(parents=True, exist_ok=True)
    meta = json.load(urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={APP_ID}&country={country}", timeout=30))["results"][0]
    fetch(resize_url(meta["artworkUrl512"], 1024, 1024), cache / "icon_1024.png")
    for i, u in enumerate(meta["screenshotUrls"], 1):
        fetch(resize_url(u, *IPHONE_SIZE), cache / f"iphone_{i:02d}.png")
    for i, u in enumerate(meta["ipadScreenshotUrls"], 1):
        fetch(resize_url(u, 1200, 1600), cache / f"ipad_{i:02d}.png")
    return meta


def band_colors(im: Image.Image, fracs, xs=((0.005, 0.025), (0.975, 0.995))):
    """Màu NỀN theo chiều dọc: trung vị dải mép trái+phải (ngoài khung máy)."""
    a = np.asarray(im.convert("RGB"))
    h, w, _ = a.shape
    out = []
    for f in fracs:
        y = int(f * (h - 1))
        cols = []
        for x0, x1 in xs:
            cols.append(a[max(0, y - 8):y + 9, int(x0 * w):int(x1 * w)].reshape(-1, 3))
        out.append(hx(np.median(np.concatenate(cols), axis=0)))
    return out


def text_color(im: Image.Image, light_bg: bool):
    """Màu chữ tiêu đề: nhóm điểm ảnh tối nhất (nền sáng) / sáng nhất (nền đậm) trong khung tiêu đề."""
    a = np.asarray(im.convert("RGB")).astype(float)
    h, w, _ = a.shape
    box = a[int(.02 * h):int(.17 * h), int(.10 * w):int(.90 * w)].reshape(-1, 3)
    lum = box @ np.array([.299, .587, .114])
    k = max(50, int(len(box) * .02))
    idx = np.argsort(lum)[:k] if light_bg else np.argsort(lum)[-k:]
    return hx(np.median(box[idx], axis=0))


def icon_palette(icon: Image.Image, n: int = 6):
    small = icon.convert("RGB").resize((256, 256))
    q = small.quantize(colors=n, method=Image.MEDIANCUT)
    pal = q.getpalette()[:n * 3]
    counts = sorted(q.getcolors(), reverse=True)
    return [{"hex": hx(pal[i * 3:i * 3 + 3]), "share": round(c / (256 * 256), 3)} for c, i in counts]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cache", help="thư mục cache ảnh tải về (mặc định: thư mục tạm)")
    ap.add_argument("--country", default="us")
    args = ap.parse_args()
    cache = Path(args.cache) if args.cache else Path(tempfile.gettempdir()) / "artasy_store_pull"
    meta = download(cache, args.country)

    ip = {i: Image.open(cache / f"iphone_{i:02d}.png") for i in range(1, 9)}
    if ip[1].size != IPHONE_SIZE:
        print(f"CẢNH BÁO: ảnh iPhone 01 có kích thước {ip[1].size}, toạ độ lấy mẫu có thể lệch", file=sys.stderr)

    fr = [.03, .2, .4, .6, .8, .97]
    bg = {f"iphone_{i:02d}": {"y_fracs": fr, "bg": band_colors(im, fr)} for i, im in ip.items()}
    ink = {f"iphone_{i:02d}": text_color(ip[i], light_bg=i <= 4) for i in ip}

    palettes = {}
    for name, cfg in SWATCH_ROWS.items():
        im = Image.open(cache / cfg["img"])
        dots = []
        for k, x in enumerate(cfg["xs"]):
            # chấm đang chọn có lõi trắng → lấy mẫu phía trên lõi
            dots.append(hx(patch(im, x, cfg["y"] - (22 if k == cfg["selected"] else 0))))
        sl = SLIDER_ROWS[name]
        sim = Image.open(cache / sl["img"])
        track = [hx(patch(sim, int(sl["x0"] + (sl["x1"] - sl["x0"]) * t), sl["y"], 3)) for t in (0.02, .15, .3, .5, .7, .85, .98)]
        palettes[name] = {"swatches": dots, "selected_index": cfg["selected"], "slider_track_t": [0.02, .15, .3, .5, .7, .85, .98], "slider_track": track}

    # Màu trung tính của UI app (toạ độ đo trên iPhone 01 / 06, ảnh 1000×2164)
    i1, i6 = ip[1], ip[6]
    box = np.asarray(i1.convert("RGB"))[2035:2066, 435:633].reshape(-1, 3).astype(float)
    dark = box[np.argsort(box @ np.array([.299, .587, .114]))[:max(20, len(box) // 40)]]
    neutrals = {
        "card_white": hx(patch(i1, 500, 1790)),
        "canvas_offwhite": hx(patch(i6, 300, 1746)),
        "palette_pill_bg": hx(patch(i1, 500, 2018)),
        "palette_pill_text": hx(np.median(dark, axis=0)),
    }
    icon = Image.open(cache / "icon_1024.png")
    icon.convert("RGB").resize((256, 256), Image.LANCZOS).save(OUT.parent / "icon-256.jpg", quality=90)
    result = {
        "_doc": "Trích tự động từ trang store hiện tại bằng extract_from_store.py. ĐÂY LÀ SỐ ĐO TRÊN ẢNH STORE, chưa phải bộ nhận diện chính thức do team Design phát hành.",
        "source": {
            "app_store_lookup": f"https://itunes.apple.com/lookup?id={APP_ID}&country={args.country}",
            "track_name": meta.get("trackName"), "seller": meta.get("sellerName"),
            "version": meta.get("version"), "iphone_screenshots": len(meta["screenshotUrls"]), "ipad_screenshots": len(meta["ipadScreenshotUrls"]),
        },
        "icon_palette": icon_palette(icon),
        "background_by_screenshot": bg,
        "headline_color_by_screenshot": ink,
        "ui_palettes": palettes,
        "ui_neutrals": neutrals,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=1))
    print(f"\nđã ghi: {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
