from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from PIL import Image, ImageStat

from aso_utils import configure_stdout, print_json, repo_root, write_json

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


DEFAULT_BG_DIR = product_info_dir("aso-backgrounds", "01")
DEFAULT_OUT = DEFAULT_BG_DIR / "registry.json"
CONTRAST_LUMINANCE_THRESHOLD = 160


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build ASO background registry from PNGs. text_theme_recommended is the "
            "caption text theme: dark = brand-primary text for bright backgrounds, "
            "light = white text for dark backgrounds."
        )
    )
    parser.add_argument("--bg-dir", type=Path, default=DEFAULT_BG_DIR, help="Background PNG directory")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output registry JSON path")
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path.resolve() if path.is_absolute() else (repo_root() / path).resolve()


def top_luminance(path: Path, ratio: float = 0.25) -> float:
    with Image.open(path) as image:
        rgb = image.convert("RGB")
        width, height = rgb.size
        crop_h = max(1, round(height * ratio))
        stat = ImageStat.Stat(rgb.crop((0, 0, width, crop_h)))
    red, green, blue = stat.mean[:3]
    return (0.299 * red) + (0.587 * green) + (0.114 * blue)


def build_registry(bg_dir: Path, threshold: int = CONTRAST_LUMINANCE_THRESHOLD) -> list[dict[str, Any]]:
    if not bg_dir.is_dir():
        raise FileNotFoundError(f"Background directory does not exist: {bg_dir}")

    entries: list[dict[str, Any]] = []
    for image_path in sorted(bg_dir.glob("*.png"), key=lambda path: path.name.lower()):
        luminance = top_luminance(image_path)
        entries.append(
            {
                "file": image_path.name,
                "top25_luminance": round(luminance, 2),
                "text_theme_recommended": "dark" if luminance >= threshold else "light",
            }
        )
    return entries


def main() -> int:
    configure_stdout()
    args = parse_args()
    bg_dir = resolve_path(args.bg_dir)
    out = resolve_path(args.out)
    registry = build_registry(bg_dir)
    write_json(out, registry)
    print_json({"registry": str(out), "count": len(registry), "entries": registry})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
