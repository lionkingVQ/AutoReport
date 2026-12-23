"""Tải icon / feature graphic / ảnh chụp màn hình hiện tại của Colora trên Google Play (URL lấy từ play_image_urls.json do parse_play_pages.py ghi).
Lưu gốc + bản PNG để xem -> media/play/shots/ (ngoài git). Ghi bảng kích thước/hash -> play_images_manifest.csv
usage: python -I -X utf8 download_play_images.py
"""
import csv
import hashlib
import io
import json
import pathlib
import time

import requests
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

imgs = json.loads((PLAY_DIR / "play_image_urls.json").read_text(encoding="utf-8"))
jobs = [("icon", imgs["icon"], None), ("feature_graphic", imgs["feature_graphic"]["url"], imgs["feature_graphic"].get("size"))]
for i, s in enumerate(imgs["screenshots"], 1):
    jobs.append((f"screenshot_{i:02d}", s["url"], s.get("size")))

rows = []
for name, url, declared in jobs:
    if not url:
        continue
    try:
        r = requests.get(url + "=s0", headers={"User-Agent": UA}, timeout=60)
        raw = r.content
        im = Image.open(io.BytesIO(raw))
        ctype = r.headers.get("content-type", "")
        ext = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/gif": "gif"}.get(ctype, im.format.lower() if im.format else "bin")
        (SHOTS / f"{name}.{ext}").write_bytes(raw)
        png = SHOTS / f"{name}.png"
        im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB").save(png)
        rows.append([name, url, r.status_code, ctype, len(raw), im.width, im.height, declared, hashlib.sha1(raw).hexdigest()[:12], str(png.relative_to(AA_ROOT))])
        print(name, r.status_code, ctype, len(raw), f"{im.width}x{im.height}", "declared", declared)
    except Exception as e:  # noqa: BLE001
        rows.append([name, url, "", "", 0, "", "", declared, "", f"ERR {type(e).__name__}: {e}"])
        print(name, "ERR", e)
    time.sleep(0.8)

with open(PLAY_DIR / "play_images_manifest.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["name", "source_url", "http", "content_type", "bytes", "width", "height", "declared_size_in_page", "sha1_12", "saved_png"])
    w.writerows(rows)
