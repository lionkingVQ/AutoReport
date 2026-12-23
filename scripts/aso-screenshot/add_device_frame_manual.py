from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path
from typing import Any

from PIL import Image, UnidentifiedImageError

from aso_utils import configure_stdout, print_json, repo_root, write_json
from fetch_device_frames import estimate_screen_radius, screen_mask_from_frame

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


DEFAULT_LICENSE = (
    "UNVERIFIED — nguồn do user tự cung cấp (vd Figma community), xác nhận quyền sử dụng "
    "thương mại trước khi dùng cho marketing công khai"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Add a manually supplied device frame asset for designer-aso.")
    parser.add_argument(
        "--frame",
        type=Path,
        required=True,
        help="Path to a PNG bezel with a transparent hollow screen area.",
    )
    parser.add_argument(
        "--key",
        required=True,
        help="Device frame key in <store>_<device...> form, e.g. apple_iphone69_v2.",
    )
    parser.add_argument("--device-name", required=True, help="Human-readable device name.")
    parser.add_argument("--source-url", default="", help="Source URL for the supplied frame asset.")
    parser.add_argument("--license", default=None, help="License note for the supplied frame asset.")
    parser.add_argument(
        "--out-root",
        type=Path,
        default=product_info_dir("device-frames"),
        help="Output root for device-frames/<key>/",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite frame.png/meta.json if they already exist.")
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path).resolve()


def parse_device_key(key: str) -> tuple[str, str]:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", key):
        raise ValueError("--key must contain only letters, numbers, underscores, and hyphens")
    if "_" not in key:
        raise ValueError("--key must use <store>_<device...> form, e.g. apple_iphone69_v2")
    store, device = key.split("_", 1)
    if not store or not device:
        raise ValueError("--key must include both store and device parts")
    return store, device


def frame_has_alpha(image: Image.Image) -> bool:
    return "A" in image.getbands() or "transparency" in image.info


def inspect_manual_frame(frame_path: Path) -> dict[str, Any]:
    if not frame_path.is_file():
        raise FileNotFoundError(f"frame PNG not found: {frame_path}")

    try:
        with Image.open(frame_path) as image:
            if image.format != "PNG":
                raise ValueError("--frame must be a valid PNG file")
            if not frame_has_alpha(image):
                raise ValueError(
                    "--frame PNG must include an alpha channel; export the bezel as a transparent PNG"
                )

            frame = image.convert("RGBA")
    except UnidentifiedImageError as exc:
        raise ValueError("--frame must be a valid PNG file") from exc

    alpha_min, _alpha_max = frame.getchannel("A").getextrema()
    if alpha_min >= 8:
        raise ValueError(
            "transparent screen hole not detected; export a bezel PNG with transparent background "
            "and a hollow transparent screen area"
        )

    try:
        mask, bbox_xyxy = screen_mask_from_frame(frame)
    except RuntimeError as exc:
        raise ValueError(
            "transparent screen hole not detected; export a bezel PNG with transparent background "
            "and a hollow transparent screen area"
        ) from exc

    x0, y0, x1, y1 = bbox_xyxy
    radius = estimate_screen_radius(mask, bbox_xyxy)
    return {
        "frame_size": [frame.width, frame.height],
        "screen_bbox": [x0, y0, x1 - x0, y1 - y0],
        "screen_bbox_xyxy": [x0, y0, x1, y1],
        **radius,
    }


def write_manual_device_frame(
    frame_source: Path,
    key: str,
    device_name: str,
    source_url: str,
    license_note: str | None,
    out_root: Path,
    *,
    force: bool,
) -> dict[str, Any]:
    store, device = parse_device_key(key)
    frame_source = frame_source.resolve()
    out_dir = out_root / key
    frame_path = out_dir / "frame.png"
    meta_path = out_dir / "meta.json"

    if frame_path.is_file() and meta_path.is_file() and not force:
        return {
            "device_key": key,
            "status": "present",
            "frame_path": str(frame_path.resolve()),
            "meta_path": str(meta_path.resolve()),
        }
    if (frame_path.exists() or meta_path.exists()) and not force:
        raise FileExistsError(f"output already exists for {key}; rerun with --force to overwrite")

    selected = inspect_manual_frame(frame_source)

    out_dir.mkdir(parents=True, exist_ok=True)
    if frame_source != frame_path.resolve():
        shutil.copy2(frame_source, frame_path)

    meta = {
        "device_key": key,
        "store": store,
        "device": device,
        "device_name": device_name,
        "source_url": source_url,
        "license": license_note or DEFAULT_LICENSE,
        "frame_size": selected["frame_size"],
        "screen_bbox": selected["screen_bbox"],
        "screen_bbox_xyxy": selected["screen_bbox_xyxy"],
        "screen_radius_px": selected["screen_radius_px"],
        "screen_radius_x_px": selected["screen_radius_x_px"],
        "screen_radius_y_px": selected["screen_radius_y_px"],
        "screen_radius_pct": selected["screen_radius_pct"],
        "screen_radius_pct_y": selected["screen_radius_pct_y"],
        "screen_radius_css": selected["screen_radius_css"],
        "selected_source_png": frame_source.name,
        "extraction": {
            "method": "manual_drop",
            "source_file": str(frame_source),
        },
    }
    write_json(meta_path, meta)
    return {
        "device_key": key,
        "status": "fetched",
        "frame_path": str(frame_path.resolve()),
        "meta_path": str(meta_path.resolve()),
        "frame_size": meta["frame_size"],
        "screen_bbox": meta["screen_bbox"],
        "screen_radius_css": meta["screen_radius_css"],
        "selected_source_png": meta["selected_source_png"],
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    out_root = resolve_repo_path(args.out_root)
    frame_path = resolve_repo_path(args.frame)
    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    try:
        results.append(
            write_manual_device_frame(
                frame_path,
                args.key,
                args.device_name,
                args.source_url,
                args.license,
                out_root,
                force=args.force,
            )
        )
    except Exception as exc:
        errors.append({"device_key": args.key, "error": str(exc)})

    print_json({"results": results, "errors": errors})
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
