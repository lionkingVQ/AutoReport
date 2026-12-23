from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from PIL import Image

from aso_utils import configure_stdout, image_has_alpha, load_store_spec, print_json, write_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate ASO screenshot image against store spec.")
    parser.add_argument("--in", dest="input", required=True, type=Path)
    parser.add_argument("--store", required=True, choices=["apple", "play"])
    parser.add_argument("--device", required=True)
    parser.add_argument("--report", type=Path)
    return parser.parse_args()


def validate_image(input_path: Path, store: str, device: str) -> dict[str, Any]:
    # MODE-AGNOSTIC by design: store hard-spec (px/format/alpha/ratio) áp CẢ HAI mode basic+creative; TUYỆT ĐỐI không thread mode vào đây.
    spec = load_store_spec()
    flags: list[str] = []
    checks: dict[str, Any] = {}
    input_path = input_path.resolve()

    with Image.open(input_path) as im:
        width, height = im.size
        fmt = (im.format or "").lower()
        mode = im.mode
        has_alpha = image_has_alpha(mode) and ("transparency" in im.info or mode in {"LA", "RGBA", "PA"})  # agnostic-ok: "PA" ở đây là chế độ ảnh của Pillow (palette + alpha), không phải mã sản phẩm

    store_spec = spec[store]
    device_spec = store_spec["devices"][device]
    accepted = device_spec.get("accepted")

    checks["exists"] = input_path.is_file()
    checks["format_png"] = fmt == "png"
    if not checks["format_png"]:
        flags.append(f"format_not_png:{fmt}")

    if store == "apple":
        accepted_pairs = [tuple(pair) for pair in accepted]
        checks["dimensions"] = (width, height) in accepted_pairs
        checks["alpha_allowed"] = True
        if not checks["dimensions"]:
            flags.append(f"bad_dimensions:{width}x{height}")
    else:
        short_side = min(width, height)
        long_side = max(width, height)
        ratio = long_side / short_side if short_side else 999
        checks["side_min"] = short_side >= int(store_spec["side_min"])
        checks["side_max"] = long_side <= int(store_spec["side_max"])
        checks["ratio"] = ratio <= float(store_spec["ratio_max"])
        checks["alpha_absent"] = not has_alpha
        checks["dimensions"] = width == int(device_spec["width"]) and height == int(device_spec["height"])
        if not checks["side_min"]:
            flags.append(f"side_too_small:{short_side}")
        if not checks["side_max"]:
            flags.append(f"side_too_large:{long_side}")
        if not checks["ratio"]:
            flags.append(f"ratio_too_large:{ratio:.3f}")
        if not checks["alpha_absent"]:
            flags.append("alpha_present")
        if not checks["dimensions"]:
            flags.append(f"non_recommended_dimensions:{width}x{height}")

    ok = all(bool(value) for value in checks.values())
    return {
        "ok": ok,
        "image_path": str(input_path),
        "store": store,
        "device": device,
        "px": [width, height],
        "mode": mode,
        "format": fmt,
        "checks": checks,
        "flags": flags,
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    verdict = validate_image(args.input, args.store, args.device)
    if args.report:
        write_json(args.report.resolve(), verdict)
    print_json(verdict)
    return 0 if verdict["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
