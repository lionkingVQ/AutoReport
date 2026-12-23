"""Xuất bộ Giáng sinh ra Finalized/aso/xmas-2026/{apple,apple_ipad}/en-US/NN_slug.png (RGB, không alpha) + ghi nhật ký."""
import json
import shutil
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT = HERE.parents[1]
OUT = PRODUCT / "Finalized" / "aso" / "xmas-2026-v3"
MAP = {"1_hook": "01_hook", "2_palette": "02_palette", "3_color-peek": "03_color-peek", "4_brushes": "04_brushes", "5_cozy-pages": "05_cozy-pages", "6_closer": "06_closer"}
TARGET = {"ipad": "apple_ipad", "iphone": "apple"}
from PIL import Image  # noqa: E402

log = []
for dev, folder in TARGET.items():
    d = OUT / folder / "en-US"
    d.mkdir(parents=True, exist_ok=True)
    for src, dst in MAP.items():
        im = Image.open(HERE / "set6" / dev / f"{src}.png").convert("RGB")
        im.save(d / f"{dst}.png", optimize=True)
        log.append({"target": folder, "locale": "en-US", "file": f"{dst}.png", "px": list(im.size), "bytes": (d / f"{dst}.png").stat().st_size})
# bản builders (mã dựng) để dựng lại
(OUT / "_log.json").write_text(json.dumps({"set": "xmas-2026-v3", "mode": "creative-showcase", "built": time.strftime("%Y-%m-%d"), "requested_by": "User Acquisition - HuongLNQ", "files": log}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(log), "ảnh →", OUT)
