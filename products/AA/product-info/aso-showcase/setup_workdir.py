#!/usr/bin/env python3
"""Dựng lại THƯ MỤC LÀM VIỆC của bộ showcase từ bản snapshot trong repo (mã dựng + chữ + phông), và kiểm tài sản còn thiếu.

  python products/AA/product-info/aso-showcase/setup_workdir.py                       # tạo scratchpad/aso-showcase-work + báo tài sản thiếu
  python products/AA/product-info/aso-showcase/setup_workdir.py --assets-from <thư mục làm việc cũ>   # chép luôn ui*/art/ui_el từ nơi đang có
  python products/AA/product-info/aso-showcase/setup_workdir.py --work <thư mục>      # đặt tên khác (PHẢI nằm ở products/<MÃ>/scratchpad/<tên>)
  python products/AA/product-info/aso-showcase/setup_workdir.py --sync-back           # chép mã sửa trong thư mục làm việc NGƯỢC về snapshot

Vì sao thư mục làm việc phải ở `products/<MÃ>/scratchpad/<tên>`: kit.py suy gốc repo bằng `HERE.parents[3]`.
Tài sản KHÔNG nằm trong snapshot (nặng / lấy từ nguồn): ui*/ (xuất Figma), ui_el/ (thành phần lẻ + bìa), art/ (tranh tô từ SVG kho Drive),
callout_assets/ (tự sinh khi chạy). Cách lấy từng thứ: assets-map.md + ../design-sources.md.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent                 # <repo>/products/<MÃ>/product-info/aso-showcase
PRODUCT = HERE.parents[1]
REPO = HERE.parents[3]
BUILDERS = HERE / "builders"
ASSET_DIRS = ["ui", "ui_s2", "ui_el", "art", "art_src", "callout_assets"]


def copy_tree(src: Path, dst: Path, force: bool) -> int:
    n = 0
    for f in src.rglob("*"):
        if f.is_dir():
            continue
        t = dst / f.relative_to(src)
        t.parent.mkdir(parents=True, exist_ok=True)
        if force or not t.exists():
            shutil.copy2(f, t)
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", type=Path, default=PRODUCT / "scratchpad" / "aso-showcase-work")
    ap.add_argument("--assets-from", type=Path)
    ap.add_argument("--force", action="store_true", help="ghi đè mã dựng trong thư mục làm việc")
    ap.add_argument("--sync-back", action="store_true", help="chép .py/.json từ thư mục làm việc về snapshot (builders/)")
    a = ap.parse_args()
    work = a.work.resolve()

    if work.parent != (PRODUCT / "scratchpad").resolve():
        print(f"✗ thư mục làm việc phải nằm trực tiếp trong {PRODUCT / 'scratchpad'} (kit.py suy gốc repo bằng parents[3])")
        return 2

    if a.sync_back:
        n = 0
        for f in list(BUILDERS.glob("*.py")) + list(BUILDERS.glob("*.json")):
            src = work / f.name
            if src.exists() and src.read_bytes() != f.read_bytes():
                shutil.copy2(src, f)
                n += 1
                print("  ↩", f.name)
        print(f"sync-back: {n} file cập nhật vào snapshot (nhớ sửa showcase-manifest.json nếu đổi tranh/bảng màu)")
        return 0

    work.mkdir(parents=True, exist_ok=True)
    n = copy_tree(BUILDERS, work, a.force)
    print(f"mã dựng + chữ + phông: {n} file → {work}")
    src_dir = HERE / "sources"          # nguồn không tái lập được (ảnh panorama AI của Header + lời nhắc) → art_src/
    if src_dir.exists():
        m = 0
        for f in src_dir.iterdir():
            tgt = work / "art_src" / ("header_panorama_ai.png" if f.name.startswith("header_panorama_ai") else f.name)
            tgt.parent.mkdir(parents=True, exist_ok=True)
            if a.force or not tgt.exists():
                shutil.copy2(f, tgt)
                m += 1
        print(f"nguồn không tái lập (sources/): {m} file → art_src/")

    if a.assets_from:
        src = a.assets_from.resolve()
        for d in ASSET_DIRS:
            if (src / d).exists():
                print(f"  tài sản {d}/: {copy_tree(src / d, work / d, False)} file chép")

    print("\nKiểm tài sản:")
    ok = True
    for d, how in (("ui", "xuất từ Figma (node ở ../design-sources.md; map file ↔ node ở assets-map.md)"),
                   ("ui_s2", "xuất từ Figma — màn mobile + Color Peek (assets-map.md)"),
                   ("ui_el/cut", "thành phần lẻ tách nền (python prep_elements.py)"),
                   ("ui_el/covers", "bìa/avatar/chữ ký gốc (rawImages của download_assets)"),
                   ("art", "tranh tô: python colorize_batch.py (cần SVG trong playable-ads/applovin/_src); riêng Header/Search Result: python build_assets.py prep"),
                   ("art_src", "SVG nghệ sĩ tô sẵn của Header/Search Result (Drive — file id ở design-sources.md §2; python render_arts.py --fetch-only tự kéo)")):
        have = (work / d).exists() and any((work / d).iterdir())
        ok &= have
        print(f"  {'✓' if have else '✗'} {d:14s}{'' if have else '  ← ' + how}")
    frames = list((PRODUCT / "product-info" / "device-frames").glob("*/frame.png"))
    print(f"  {'✓' if frames else '✗'} bezel Apple      {'' if frames else '← python scripts/aso-screenshot/fetch_apple_bezels.py --product ' + PRODUCT.name + ' --add ipad-air-m4 ; --add iphone-17'}")
    ok &= bool(frames)
    print("\n" + ("Sẵn sàng. Dựng lớp nền: python render_bases.py ; dán chữ: python i18n_compose.py ; kiểm: python qa_sheets.py …"
                  if ok else "Còn thiếu tài sản (✗) — lấy theo gợi ý rồi chạy lại."))
    print(f"Chạy trong: {work}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
