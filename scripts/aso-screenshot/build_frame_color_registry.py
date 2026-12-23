from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json
from device_frame_select import (
    DEFAULT_REGISTRY_PATH,
    SCORING_VERSION,
    brand_fit_score,
    color_family_from_hs,
    color_temperature,
    load_brand_palette,
    rgb_array_to_hsl,
    rgb_to_hex,
    weighted_circular_hue,
)

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


DEFAULT_EXCLUDED_KEYS = {"apple_iphone16"}
ALPHA_OPAQUE_MIN = 180
MEASURE_MAX_SIDE = 900
BOUNDARY_DEPTH_PX = 4
BODY_CHROMA_MIN_S = 8.0
CHROMATIC_MIN_RATIO = 0.012
HIGHLIGHT_TRIM_PERCENTILE = 95.0


EXPECTED_FAMILY_BY_KEY = {
    "apple_iphone16": "neutral",
    "apple_iphone16plus": "neutral",
    "apple_iphone16pro": "neutral",
    "apple_iphone16promax": "neutral",
    "apple_iphone17_black": "neutral",
    "apple_iphone17_white": "neutral",
    "apple_iphone17pro_silver": "neutral",
    "apple_iphone17promax_silver": "neutral",
    "apple_iphoneair_cloudwhite": "neutral",
    "apple_iphoneair_spaceblack": "neutral",
    "apple_ipadpro11m4_silver": "neutral",
    "apple_ipadpro11m4_spacegray": "neutral",
    "apple_ipadpro13m4_silver": "neutral",
    "apple_ipadpro13m4_spacegray": "neutral",
    "apple_iphone69": "neutral",
    "apple_iphone17pro_deepblue": "blue",
    "apple_iphone17promax_deepblue": "blue",
    "apple_iphone17_mistblue": "blue",
    "apple_iphoneair_skyblue": "blue",
    "apple_iphone17_lavendar": "purple",
    "apple_iphone17_lavender": "purple",
    "apple_iphone17_sage": "green",
    "apple_iphone17pro_cosmicorange": "warm",
    "apple_iphone17promax_cosmicorange": "warm",
    "apple_iphoneair_lightgold": "warm",
    "apple_ipadmini": "warm",
}

COLOR_SUFFIXES = {
    "black",
    "cloudwhite",
    "cosmicorange",
    "deepblue",
    "lavendar",
    "lavender",
    "lightgold",
    "mistblue",
    "sage",
    "silver",
    "skyblue",
    "spaceblack",
    "spacegray",
    "white",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Measure ASO device frame body colors and write registry.")
    parser.add_argument(
        "--device-frames-root",
        type=Path,
        default=product_info_dir("device-frames"),
        help="Root containing device-frames/<key>/frame.png + meta.json.",
    )
    parser.add_argument(
        "--brand-pack",
        type=Path,
        default=product_info_dir(),
        help="Brand pack directory containing brand-guideline.md.",
    )
    parser.add_argument("--brand-json", type=Path, help="Resolved brand.json. If omitted, generated in tmp/.")
    parser.add_argument("--out", type=Path, default=DEFAULT_REGISTRY_PATH, help="Registry JSON output path.")
    parser.add_argument(
        "--exclude",
        nargs="*",
        default=sorted(DEFAULT_EXCLUDED_KEYS),
        help="Device frame keys to skip.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Measure and print without writing files.")
    parser.add_argument("--print-table", action="store_true", help="Print key | hex | family | temp | L | score | tier.")
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path).resolve()


def resolve_brand_json(brand_pack: Path) -> tuple[Path | None, str | None]:
    root = repo_root()
    out = root / "tmp" / "aso-frame-color-registry" / "brand.json"
    script = root / "scripts" / "aso-screenshot" / "resolve_brand_pack.py"
    if not script.is_file():
        return None, "resolve_brand_pack.py not found"
    cmd = [
        sys.executable,
        str(script),
        "--out",
        str(out),
        "--brand-pack",
        str(brand_pack),
    ]
    result = subprocess.run(cmd, cwd=root, text=True, capture_output=True)
    if result.returncode != 0:
        return None, result.stderr.strip() or result.stdout.strip()
    return out, None


def iter_frame_dirs(device_frames_root: Path, excluded_keys: set[str]) -> list[Path]:
    dirs: list[Path] = []
    for path in sorted(device_frames_root.iterdir(), key=lambda item: item.name.lower()):
        if not path.is_dir() or path.name.startswith("_") or path.name in excluded_keys:
            continue
        if (path / "frame.png").is_file() and (path / "meta.json").is_file():
            dirs.append(path)
    return dirs


def screen_exclusion_mask(
    *,
    image_size: tuple[int, int],
    meta: dict[str, Any],
    screen_mask_path: Path,
    scale_x: float,
    scale_y: float,
) -> np.ndarray:
    width, height = image_size
    excluded = np.zeros((height, width), dtype=bool)
    bbox_rect: tuple[int, int, int, int] | None = None
    bbox = meta.get("screen_bbox")
    if isinstance(bbox, list) and len(bbox) == 4:
        try:
            x, y, w, h = (float(value) for value in bbox)
            pad = 2
            left = max(0, math.floor((x * scale_x) - pad))
            top = max(0, math.floor((y * scale_y) - pad))
            right = min(width, math.ceil(((x + w) * scale_x) + pad))
            bottom = min(height, math.ceil(((y + h) * scale_y) + pad))
            if right > left and bottom > top:
                bbox_rect = (left, top, right, bottom)
        except (TypeError, ValueError):
            pass

    if screen_mask_path.is_file():
        with Image.open(screen_mask_path) as mask_image:
            mask = mask_image.convert("L")
            if mask.size == image_size:
                excluded |= np.asarray(mask, dtype=np.uint8) >= 128
            elif bbox_rect is not None:
                left, top, right, bottom = bbox_rect
                mask = mask.resize((right - left, bottom - top), Image.Resampling.NEAREST)
                excluded[top:bottom, left:right] |= np.asarray(mask, dtype=np.uint8) >= 128

    if bbox_rect is not None:
        left, top, right, bottom = bbox_rect
        excluded[top:bottom, left:right] = True
    return excluded


def boundary_body_pixels(data: np.ndarray, body_mask: np.ndarray, *, depth: int) -> np.ndarray:
    height, width = body_mask.shape
    chunks: list[np.ndarray] = []

    for y in range(height):
        xs = np.flatnonzero(body_mask[y])
        if xs.size:
            left = int(xs[0])
            right = int(xs[-1])
            chunks.append(data[y, left : min(width, left + depth), :3])
            chunks.append(data[y, max(0, right - depth + 1) : right + 1, :3])

    for x in range(width):
        ys = np.flatnonzero(body_mask[:, x])
        if ys.size:
            top = int(ys[0])
            bottom = int(ys[-1])
            chunks.append(data[top : min(height, top + depth), x, :3])
            chunks.append(data[max(0, bottom - depth + 1) : bottom + 1, x, :3])

    if not chunks:
        return data[:, :, :3][body_mask]
    pixels = np.vstack([chunk.reshape(-1, 3) for chunk in chunks if chunk.size])
    return pixels if pixels.size else data[:, :, :3][body_mask]


def measure_frame_color(frame_path: Path, meta: dict[str, Any], screen_mask_path: Path) -> dict[str, Any]:
    with Image.open(frame_path) as image:
        image = image.convert("RGBA")
        original_size = image.size
        scale = min(1.0, float(MEASURE_MAX_SIDE) / float(max(image.size)))
        if scale < 1.0:
            image = image.resize(
                (max(1, round(image.width * scale)), max(1, round(image.height * scale))),
                Image.Resampling.LANCZOS,
            )
        data = np.asarray(image, dtype=np.uint8)
        opaque = data[:, :, 3] >= ALPHA_OPAQUE_MIN
        excluded = screen_exclusion_mask(
            image_size=image.size,
            meta=meta,
            screen_mask_path=screen_mask_path,
            scale_x=image.width / original_size[0],
            scale_y=image.height / original_size[1],
        )
        frame_mask = opaque & ~excluded
        if int(frame_mask.sum()) < 50:
            frame_mask = opaque
        pixels = boundary_body_pixels(data, frame_mask, depth=BOUNDARY_DEPTH_PX)

    if pixels.size == 0:
        raise ValueError(f"No opaque frame pixels found: {frame_path}")

    hues_all, saturations_all, hsl_lightness_all = rgb_array_to_hsl(pixels)
    highlight_cutoff = float(np.percentile(hsl_lightness_all, HIGHLIGHT_TRIM_PERCENTILE))
    body_mask = hsl_lightness_all <= highlight_cutoff
    if int(body_mask.sum()) < 50:
        body_mask = np.ones_like(hsl_lightness_all, dtype=bool)

    body_pixels = pixels[body_mask]
    hues, saturations, hsl_lightness = rgb_array_to_hsl(body_pixels)
    s_body_median = float(np.median(saturations))
    chroma = saturations >= BODY_CHROMA_MIN_S
    chroma_ratio = float(chroma.sum()) / float(max(1, saturations.size))
    if int(chroma.sum()) >= 50 and chroma_ratio >= CHROMATIC_MIN_RATIO and s_body_median >= BODY_CHROMA_MIN_S:
        hue = float(weighted_circular_hue(hues[chroma], saturations[chroma]))
        s_chroma_median = float(np.median(saturations[chroma]))
        s_for_classification = s_chroma_median
        chroma_lightness = float(np.median(hsl_lightness[chroma]))
    else:
        hue = 0.0
        s_chroma_median = s_body_median
        s_for_classification = s_body_median
        chroma_lightness = float(np.median(hsl_lightness))

    family = color_family_from_hs(hue, s_for_classification)
    temperature = color_temperature(hue, s_for_classification)
    body_lightness = float(np.median(hsl_lightness))

    core = np.abs(hsl_lightness - body_lightness) <= 10.0
    core_pixels = body_pixels[core] if np.any(core) else body_pixels
    swatch_rgb = np.median(core_pixels, axis=0)

    return {
        "hex": rgb_to_hex(swatch_rgb),
        "h": round(hue, 2),
        "s": round(s_for_classification, 2),
        "l": round(chroma_lightness, 2),
        "body_lightness": round(body_lightness, 2),
        "l_median": round(body_lightness, 2),
        "representative_lightness": round(body_lightness, 2),
        "color_family": family,
        "family": family,
        "temperature": temperature,
        "measurement": {
            "method": "Median RGB/HSL from opaque frame body/silhouette edge pixels after excluding transparent exterior and screen_mask/screen_bbox; brightest 5% body highlights trimmed for representative silhouette lightness",
            "alpha_opaque_min": ALPHA_OPAQUE_MIN,
            "max_side": MEASURE_MAX_SIDE,
            "boundary_depth_px_at_max_side": BOUNDARY_DEPTH_PX,
            "highlight_trim_percentile": HIGHLIGHT_TRIM_PERCENTILE,
            "original_size": [int(original_size[0]), int(original_size[1])],
            "frame_sample_pixels": int(pixels.shape[0]),
            "body_sample_pixels_after_highlight_trim": int(body_pixels.shape[0]),
            "s_body_median": round(s_body_median, 2),
            "s_chroma_median": round(s_chroma_median, 2),
            "chromatic_pixel_ratio": round(chroma_ratio, 4),
            "body_lightness_percentiles": [
                round(float(np.percentile(hsl_lightness, 5)), 2),
                round(float(np.percentile(hsl_lightness, 50)), 2),
                round(float(np.percentile(hsl_lightness, 95)), 2),
            ],
        },
    }


def split_device_model_color(key: str) -> tuple[str, str]:
    stem = key.removeprefix("apple_")
    for suffix in sorted(COLOR_SUFFIXES, key=len, reverse=True):
        marker = f"_{suffix}"
        if stem.endswith(marker):
            return stem[: -len(marker)], suffix
    return stem, "default"


def registry_row(key: str, meta: dict[str, Any], frame_color: dict[str, Any], brand_palette: dict[str, Any]) -> dict[str, Any]:
    score, tier, reasons = brand_fit_score(frame_color, brand_palette)
    device_model, color_name = split_device_model_color(key)
    screen_bbox = meta.get("screen_bbox")
    screen_area = 0.0
    if isinstance(screen_bbox, list) and len(screen_bbox) == 4:
        try:
            screen_area = float(screen_bbox[2]) * float(screen_bbox[3])
        except (TypeError, ValueError):
            screen_area = 0.0
    frame_color_public = {
        "hex": frame_color["hex"],
        "h": frame_color["h"],
        "s": frame_color["s"],
        "l": frame_color["l"],
        "body_lightness": frame_color["body_lightness"],
        "representative_lightness": frame_color["representative_lightness"],
        "temperature": frame_color["temperature"],
        "family": frame_color["family"],
        "color_family": frame_color["color_family"],
    }
    return {
        "key": key,
        "device_model": device_model,
        "color_name": color_name,
        "device_name": meta.get("device_name"),
        "frame_size": meta.get("frame_size"),
        "screen_bbox": screen_bbox,
        "screen_area": screen_area,
        "frame_color": frame_color_public,
        "hex": frame_color["hex"],
        "h": frame_color["h"],
        "s": frame_color["s"],
        "l": frame_color["l"],
        "body_lightness": frame_color["body_lightness"],
        "l_median": frame_color["body_lightness"],
        "representative_lightness": frame_color["representative_lightness"],
        "color_family": frame_color["color_family"],
        "family": frame_color["family"],
        "temperature": frame_color["temperature"],
        "brand_fit_score": score,
        "brand_fit_tier": tier,
        "tier": tier,
        "on_brand_bool": tier in {"T1", "T2"},
        "reasons": reasons,
        "reason": "; ".join(reasons),
    }


def expected_family_for_key(key: str) -> str | None:
    if key in EXPECTED_FAMILY_BY_KEY:
        return EXPECTED_FAMILY_BY_KEY[key]
    return None


def classification_warnings(rows: list[dict[str, Any]]) -> list[dict[str, str]]:
    warnings: list[dict[str, str]] = []
    for row in rows:
        expected = expected_family_for_key(str(row["key"]))
        if expected and expected != row["family"]:
            warnings.append(
                {
                    "key": str(row["key"]),
                    "expected_family": expected,
                    "actual_family": str(row["family"]),
                }
            )
    return warnings


def format_table(rows: list[dict[str, Any]]) -> str:
    headers = ["key", "hex", "family", "temperature", "repr_L", "brand_fit_score", "tier"]
    values = [
        [
            str(row["key"]),
            str(row["hex"]),
            str(row["family"]),
            str(row["temperature"]),
            f"{float(row['representative_lightness']):.2f}",
            f"{float(row['brand_fit_score']):.2f}",
            str(row["brand_fit_tier"]),
        ]
        for row in rows
    ]
    widths = [len(header) for header in headers]
    for value_row in values:
        widths = [max(width, len(value)) for width, value in zip(widths, value_row)]
    header_line = " | ".join(header.ljust(width) for header, width in zip(headers, widths))
    sep = "-+-".join("-" * width for width in widths)
    body = [" | ".join(value.ljust(width) for value, width in zip(value_row, widths)) for value_row in values]
    return "\n".join([header_line, sep, *body])


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()
    device_frames_root = resolve_path(args.device_frames_root)
    brand_pack = resolve_path(args.brand_pack)
    brand_json = resolve_path(args.brand_json) if args.brand_json else None
    resolve_warning = None
    if brand_json is None:
        brand_json, resolve_warning = resolve_brand_json(brand_pack)

    brand_palette = load_brand_palette(brand_pack=brand_pack, brand_json=brand_json)
    excluded = set(args.exclude or [])
    frame_dirs = iter_frame_dirs(device_frames_root, excluded)
    rows: list[dict[str, Any]] = []
    meta_updates: list[str] = []

    for frame_dir in frame_dirs:
        meta_path = frame_dir / "meta.json"
        meta = read_json(meta_path)
        frame_color = measure_frame_color(frame_dir / "frame.png", meta, frame_dir / "screen_mask.png")
        score, tier, reasons = brand_fit_score(frame_color, brand_palette)
        meta["frame_color"] = {
            **frame_color,
            "brand_fit_score": score,
            "brand_fit_tier": tier,
            "tier": tier,
            "on_brand_bool": tier in {"T1", "T2"},
            "reasons": reasons,
            "reason": "; ".join(reasons),
        }
        row = registry_row(frame_dir.name, meta, frame_color, brand_palette)
        rows.append(row)
        if not args.dry_run:
            write_json(meta_path, meta)
            meta_updates.append(str(meta_path.resolve().relative_to(root)))

    rows.sort(key=lambda item: item["key"])
    warnings = classification_warnings(rows)
    if resolve_warning:
        warnings.append({"key": "_brand_json", "expected_family": "resolved brand.json", "actual_family": resolve_warning})

    brand_entries = brand_palette.get("palette_entries", [])
    registry = {
        "_meta": {
            "script": "scripts/aso-screenshot/build_frame_color_registry.py",
            "device_frames_root": str(device_frames_root.relative_to(root) if device_frames_root.is_relative_to(root) else device_frames_root),
            "frame_count": len(rows),
            "excluded_keys": sorted(excluded),
            "measurement_method": "Median RGB/HSL from opaque frame body/silhouette edge pixels after excluding transparent exterior and screen_mask/screen_bbox; brightest 5% body highlights trimmed for representative silhouette lightness",
            "scoring_version": SCORING_VERSION,
            "brand_pack": str(brand_pack.relative_to(root) if brand_pack.is_relative_to(root) else brand_pack),
            "brand_json": str(brand_json.relative_to(root) if brand_json and brand_json.is_relative_to(root) else brand_json),
            "brand_palette_used": brand_palette.get("hexes", []),
            "brand_hues_used": [
                {
                    "name": entry.get("name"),
                    "role": entry.get("role"),
                    "hex": entry.get("hex"),
                    "h": entry.get("h"),
                    "s": entry.get("s"),
                    "temperature": entry.get("temperature"),
                }
                for entry in brand_entries
            ],
            "primary_brand": brand_palette.get("primary"),
        },
        "generated_from": {
            "script": "scripts/aso-screenshot/build_frame_color_registry.py",
            "device_frames_root": str(device_frames_root.relative_to(root) if device_frames_root.is_relative_to(root) else device_frames_root),
            "frame_count": len(rows),
            "excluded_keys": sorted(excluded),
            "measurement_method": "Median RGB/HSL from opaque frame body/silhouette edge pixels after excluding transparent exterior and screen_mask/screen_bbox; brightest 5% body highlights trimmed for representative silhouette lightness",
            "scoring_version": SCORING_VERSION,
            "brand_pack": str(brand_pack.relative_to(root) if brand_pack.is_relative_to(root) else brand_pack),
            "brand_json": str(brand_json.relative_to(root) if brand_json and brand_json.is_relative_to(root) else brand_json),
        },
        "brand_hexes_used": brand_palette.get("hexes", []),
        "frames": rows,
        "classification_warnings": warnings,
    }
    out_path = resolve_path(args.out)
    if not args.dry_run:
        write_json(out_path, registry)

    summary = {
        "registry": str(out_path.resolve()),
        "frame_count": len(rows),
        "meta_updates": meta_updates,
        "brand_hexes_used": brand_palette.get("hexes", []),
        "classification_warnings": warnings,
        "dry_run": bool(args.dry_run),
    }
    print_json(summary)
    if args.print_table:
        print()
        print(format_table(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
