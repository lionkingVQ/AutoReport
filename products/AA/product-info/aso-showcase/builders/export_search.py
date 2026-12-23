"""Xuất ảnh Search Result (collage "a lovely mess") của 9 ngôn ngữ Apple vào Finalized/aso/creative-assets/search-result/<locale>/search-result_3840x2560.{png,jpg}.
  PYTHONIOENCODING=utf-8 python export_search.py [H5]        # tên bố cục (mặc định H5)
Ngôn ngữ → bộ chữ theo copy_deck_i18n.json `store_map` (en-AU/en-CA dùng en-GB; vi dùng en-US). Ảnh nguồn: set4/search/<bố cục>[__<bộ chữ>].png (do build_search_collage.py --decks all dựng).
PNG RGB không alpha (spec Apple); JPG q94 bản nhẹ để nộp. Ghi kèm _export_log.json (sha256 từng file) để đối chiếu."""
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = REPO / "products" / "AA" / "Finalized" / "aso" / "creative-assets" / "search-result"
name = sys.argv[1] if len(sys.argv) > 1 else "H5"
smap = json.load(open(HERE / "copy_deck_i18n.json", encoding="utf-8"))["store_map"]
log = {}
for loc, deck in smap.items():
    src = HERE / "set4" / "search" / (f"{name}.png" if deck == "en-US" else f"{name}__{deck}.png")
    assert src.exists(), src
    im = Image.open(src).convert("RGB")
    assert im.size == (3840, 2560), (src, im.size)
    d = OUT / loc
    d.mkdir(parents=True, exist_ok=True)
    png, jpg = d / "search-result_3840x2560.png", d / "search-result_3840x2560.jpg"
    im.save(png, optimize=True)
    im.save(jpg, quality=94, subsampling=0)
    log[loc] = {"deck": deck, "source": src.name, "png_mb": round(png.stat().st_size / 1e6, 2), "jpg_mb": round(jpg.stat().st_size / 1e6, 2),
                "sha256_png": hashlib.sha256(png.read_bytes()).hexdigest()}
    print(loc, "<-", src.name, log[loc]["png_mb"], "MB png /", log[loc]["jpg_mb"], "MB jpg")
(OUT / "_export_log.json").write_text(json.dumps({"layout": name, "files": log}, ensure_ascii=False, indent=1), encoding="utf-8")
print("→", OUT)
