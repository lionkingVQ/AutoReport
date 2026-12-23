from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from PIL import Image

from aso_utils import configure_stdout, print_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Flatten Google Play screenshot alpha.")
    parser.add_argument("--in", dest="input", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--jpeg", action="store_true")
    parser.add_argument("--bg", default="#FFFFFF")
    return parser.parse_args()


def parse_hex_color(value: str) -> tuple[int, int, int]:
    raw = value.strip().lstrip("#")
    if len(raw) != 6:
        raise ValueError("--bg must be a 6-digit hex color")
    return tuple(int(raw[i : i + 2], 16) for i in (0, 2, 4))


def flatten_image(input_path: Path, out_path: Path, bg: str, jpeg: bool = False) -> dict[str, object]:
    input_path = input_path.resolve()
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bg_rgb = parse_hex_color(bg)
    with Image.open(input_path) as im:
        original_mode = im.mode
        had_alpha = im.mode in {"RGBA", "LA"} or ("transparency" in im.info)
        if had_alpha:
            rgba = im.convert("RGBA")
            base = Image.new("RGBA", rgba.size, bg_rgb + (255,))
            rgb = Image.alpha_composite(base, rgba).convert("RGB")
        else:
            rgb = im.convert("RGB")
        if jpeg:
            rgb.save(out_path, format="JPEG", quality=95, optimize=True)
        else:
            rgb.save(out_path, format="PNG", optimize=True)
    return {
        "input": str(input_path),
        "out": str(out_path),
        "original_mode": original_mode,
        "had_alpha": had_alpha,
        "format": "jpeg" if jpeg else "png",
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    result = flatten_image(args.input, args.out, args.bg, args.jpeg)
    print_json(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
