from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path
from typing import Any

from PIL import Image, ImageChops, ImageDraw

from add_device_frame_manual import DEFAULT_LICENSE, inspect_manual_frame, parse_device_key
from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json
from fetch_device_frames import screen_mask_from_frame

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


DEFAULT_SRC = product_info_dir("device-frames", "figma-ios27-bezels")
DEFAULT_OUT_ROOT = product_info_dir("device-frames")
KEY_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
SKIP_SOURCE_FILES = {
    "iphone-16.png": "angled 3D render, not a flat front bezel; incompatible with rect screen compositing",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Import transparent-screen Figma bezel PNGs into device-frame folders."
    )
    parser.add_argument(
        "--src",
        type=Path,
        default=DEFAULT_SRC,
        help="Folder containing manifest.json and transparent-screen PNG bezels.",
    )
    parser.add_argument(
        "--out-root",
        type=Path,
        default=DEFAULT_OUT_ROOT,
        help="Output root for device-frames/<key>/ folders.",
    )
    parser.add_argument("--store", default="apple", help="Store prefix for generated keys.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing frame.png/meta.json.")
    parser.add_argument(
        "--masks-only",
        action="store_true",
        help="Regenerate screen_mask.png for every existing device-frame folder with frame.png.",
    )
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path).resolve()


def compact_slug(value: str) -> str:
    parts = re.findall(r"[a-z0-9]+", value.lower())
    return "".join(parts)


def parse_manifest_name(name: str) -> tuple[str, str | None]:
    base, sep, suffix = name.partition(" / ")
    color: str | None = None
    if sep:
        match = re.fullmatch(r"\s*Color\s*=\s*(.+?)\s*", suffix, flags=re.I)
        if match:
            color = match.group(1)
    return base.strip(), color.strip() if color else None


def device_slug(device_name: str) -> str:
    match = re.fullmatch(r"\s*iPad\s+Pro\s+M(\d+)\s+(\d+)\"?\s*", device_name, flags=re.I)
    if match:
        model, size = match.groups()
        return f"ipadpro{size}m{model}"
    return compact_slug(device_name)


def device_key(store: str, manifest_name: str) -> tuple[str, str, str]:
    base, color = parse_manifest_name(manifest_name)
    slug = device_slug(base)
    if color:
        slug = f"{slug}_{compact_slug(color)}"
    key = f"{store}_{slug}"
    if not KEY_RE.fullmatch(key) or "_" not in key:
        raise ValueError(f"generated invalid device key from {manifest_name!r}: {key!r}")
    return key, slug, human_device_name(base, color)


def human_device_name(base: str, color: str | None) -> str:
    return f"{base} {color}".strip() if color else base


def detect_has_island(frame_path: Path, screen_bbox: list[int]) -> bool:
    with Image.open(frame_path) as image:
        frame = image.convert("RGBA")
        x, y, w, h = screen_bbox
        cx = x + (w // 2)
        cy = y + round(h * 0.045)
        half_window = max(2, round(min(w, h) * 0.006))
        for sample_y in range(max(y, cy - half_window), min(y + h, cy + half_window + 1)):
            for sample_x in range(max(x, cx - half_window), min(x + w, cx + half_window + 1)):
                if frame.getpixel((sample_x, sample_y))[3] > 200:
                    return True
    return False


def valid_screen_bbox(value: Any) -> tuple[int, int, int, int] | None:
    if not isinstance(value, list) or len(value) != 4:
        return None
    try:
        x, y, w, h = (int(item) for item in value)
    except (TypeError, ValueError):
        return None
    if w <= 0 or h <= 0 or x < 0 or y < 0:
        return None
    return x, y, w, h


def _fill_interior_holes(alpha: Image.Image) -> Image.Image:
    """Lấp lỗ NỘI BỘ (island/notch) trong mask alpha, giữ nguyên viền ngoài (góc squircle).
    Screen = alpha>128; lỗ island = vùng alpha<=128 nằm TRONG, không nối ra biên."""
    if alpha.getpixel((0, 0)) > 128:
        return alpha  # (hiếm) góc là screen → không seed từ (0,0) được, giữ nguyên
    not_screen = alpha.point(lambda v: 255 if v <= 128 else 0)
    flood = not_screen.copy()
    ImageDraw.floodfill(flood, (0, 0), 128, thresh=0)  # tô exterior not-screen thành 128
    interior_holes = flood.point(lambda v: 255 if v == 255 else 0)  # lỗ nội bộ (island) còn 255
    return ImageChops.lighter(alpha, interior_holes)


def write_screen_mask(frame_path: Path, screen_bbox: Any | None = None) -> dict[str, Any]:
    with Image.open(frame_path) as image:
        frame = image.convert("RGBA")
    full_mask, detected_bbox = screen_mask_from_frame(frame)
    requested_bbox = valid_screen_bbox(screen_bbox)
    if requested_bbox is None:
        x0, y0, x1, y1 = detected_bbox
        requested_bbox = (x0, y0, x1 - x0, y1 - y0)

    x, y, w, h = requested_bbox
    if x + w > frame.width or y + h > frame.height:
        raise ValueError(f"screen_bbox outside frame bounds for {frame_path}: {requested_bbox}")

    # LẤP lỗ island: mask chỉ định hình VIỀN NGOÀI màn hình (squircle), KHÔNG khoét notch —
    # app phủ kín cả sau island, bezel island (opaque, đè trên) che → tránh lỗ-khoét-island
    # lệch với island bezel khi mask scale theo --screen-bleed (gây hở nền quanh island).
    # Fill trên full-frame mask trước khi crop để các góc screen không bị xem nhầm là lỗ nội bộ.
    alpha = _fill_interior_holes(full_mask).crop((x, y, x + w, y + h))
    # Mask "CỨNG": shape nằm ở CẢ RGB (trắng=screen, đen=ngoài) LẪN alpha → clip đúng bất kể
    # Chromium dùng mask-mode luminance hay alpha (mỗi bản default khác nhau). Áp 1:1 là chuẩn.
    mask = Image.merge("RGBA", (alpha, alpha, alpha, alpha))
    mask_path = frame_path.with_name("screen_mask.png")
    mask.save(mask_path)
    return {
        "screen_mask_path": str(mask_path.resolve()),
        "screen_mask_size": [w, h],
        "detected_screen_bbox_xyxy": [detected_bbox[0], detected_bbox[1], detected_bbox[2], detected_bbox[3]],
    }


def meta_screen_bbox(frame_dir: Path) -> Any | None:
    meta_path = frame_dir / "meta.json"
    if not meta_path.is_file():
        return None
    try:
        meta = read_json(meta_path)
    except Exception:
        return None
    return meta.get("screen_bbox")


def write_all_screen_masks(out_root: Path) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for frame_path in sorted(out_root.glob("*/frame.png")):
        key = frame_path.parent.name
        try:
            mask_result = write_screen_mask(frame_path, meta_screen_bbox(frame_path.parent))
            results.append(
                {
                    "device_key": key,
                    "status": "written",
                    "frame_path": str(frame_path.resolve()),
                    **mask_result,
                }
            )
        except Exception as exc:
            errors.append({"device_key": key, "error": str(exc)})
    return results, errors


def load_manifest(src: Path) -> list[dict[str, Any]]:
    manifest_path = src / "manifest.json"
    manifest = read_json(manifest_path)
    entries = manifest.get("entries")
    if not isinstance(entries, list):
        raise ValueError(f"manifest entries must be a list: {manifest_path}")
    return entries


def write_figma_device_frame(
    *,
    entry: dict[str, Any],
    src: Path,
    out_root: Path,
    store: str,
    force: bool,
) -> dict[str, Any]:
    name = str(entry.get("name") or "").strip()
    source_file = str(entry.get("file") or "").strip()
    node_id = str(entry.get("node_id") or "").strip()
    figma_url = str(entry.get("figma_url") or "").strip()
    if not name or not source_file:
        raise ValueError("manifest entry must include name and file")

    key, device, device_name = device_key(store, name)
    parse_device_key(key)

    frame_source = (src / source_file).resolve()
    if not frame_source.is_file():
        raise FileNotFoundError(f"source PNG not found: {frame_source}")
    out_dir = out_root / key
    frame_path = out_dir / "frame.png"
    meta_path = out_dir / "meta.json"

    if frame_path.is_file() and meta_path.is_file() and not force:
        meta = read_json(meta_path)
        mask_result = write_screen_mask(frame_path, meta.get("screen_bbox"))
        return {
            "device_key": key,
            "status": "present",
            "frame_size": meta.get("frame_size"),
            "screen_bbox": meta.get("screen_bbox"),
            "screen_radius_css": meta.get("screen_radius_css"),
            "has_island": meta.get("has_island"),
            "frame_path": str(frame_path.resolve()),
            "meta_path": str(meta_path.resolve()),
            **mask_result,
        }
    if (frame_path.exists() or meta_path.exists()) and not force:
        raise FileExistsError(f"partial output already exists for {key}; rerun with --force to overwrite")

    inspected = inspect_manual_frame(frame_source)
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(frame_source, frame_path)
    has_island = detect_has_island(frame_path, inspected["screen_bbox"])

    meta = {
        "device_key": key,
        "store": store,
        "device": device,
        "device_name": device_name,
        "source_url": figma_url,
        "license": DEFAULT_LICENSE,
        "asset_gitignored": True,
        "has_island": has_island,
        "frame_size": inspected["frame_size"],
        "screen_bbox": inspected["screen_bbox"],
        "screen_bbox_xyxy": inspected["screen_bbox_xyxy"],
        "screen_radius_px": inspected["screen_radius_px"],
        "screen_radius_x_px": inspected["screen_radius_x_px"],
        "screen_radius_y_px": inspected["screen_radius_y_px"],
        "screen_radius_pct": inspected["screen_radius_pct"],
        "screen_radius_pct_y": inspected["screen_radius_pct_y"],
        "screen_radius_css": inspected["screen_radius_css"],
        "selected_source_png": source_file,
        "extraction": {
            "method": "figma_import",
            "source_png": source_file,
            "figma_node": node_id,
        },
    }
    write_json(meta_path, meta)
    mask_result = write_screen_mask(frame_path, meta["screen_bbox"])
    return {
        "device_key": key,
        "status": "created" if not force else "written",
        "frame_size": meta["frame_size"],
        "screen_bbox": meta["screen_bbox"],
        "screen_radius_css": meta["screen_radius_css"],
        "has_island": has_island,
        "frame_path": str(frame_path.resolve()),
        "meta_path": str(meta_path.resolve()),
        **mask_result,
    }


def table(results: list[dict[str, Any]], excluded: list[dict[str, str]], errors: list[dict[str, str]]) -> str:
    headers = ["status", "key", "frame/source", "screen_bbox", "radius_css/detail", "island"]
    rows: list[list[str]] = []
    for result in results:
        frame = result.get("frame_size") or ["?", "?"]
        rows.append(
            [
                str(result.get("status", "")),
                str(result.get("device_key", "")),
                f"{frame[0]}x{frame[1]}",
                str(result.get("screen_bbox", "")),
                str(result.get("screen_radius_css", "")),
                str(result.get("has_island", "")),
            ]
        )
    for item in excluded:
        rows.append(
            [
                "excluded",
                str(item.get("device_key", "")),
                str(item.get("source_file", "")),
                "",
                str(item.get("reason", "")),
                "",
            ]
        )
    for error in errors:
        rows.append(["error", str(error.get("device_key", "")), "", "", str(error.get("error", "")), ""])

    widths = [len(header) for header in headers]
    for row in rows:
        widths = [max(width, len(value)) for width, value in zip(widths, row)]
    line = " | ".join(header.ljust(width) for header, width in zip(headers, widths))
    sep = "-+-".join("-" * width for width in widths)
    body = [" | ".join(value.ljust(width) for value, width in zip(row, widths)) for row in rows]
    return "\n".join([line, sep, *body])


def main() -> int:
    configure_stdout()
    args = parse_args()
    src = resolve_repo_path(args.src)
    out_root = resolve_repo_path(args.out_root)
    if args.masks_only:
        mask_results, mask_errors = write_all_screen_masks(out_root)
        print_json({"results": mask_results, "errors": mask_errors})
        return 1 if mask_errors else 0

    entries = load_manifest(src)

    results: list[dict[str, Any]] = []
    excluded: list[dict[str, str]] = []
    errors: list[dict[str, str]] = []
    seen: set[str] = set()
    for entry in entries:
        try:
            key, _device, _device_name = device_key(args.store, str(entry.get("name") or ""))
            if key in seen:
                raise ValueError(f"duplicate generated key: {key}")
            seen.add(key)
            source_file = str(entry.get("file") or "").strip()
            if source_file in SKIP_SOURCE_FILES:
                excluded.append(
                    {
                        "device_key": key,
                        "source_file": source_file,
                        "reason": SKIP_SOURCE_FILES[source_file],
                    }
                )
                continue
            results.append(
                write_figma_device_frame(
                    entry=entry,
                    src=src,
                    out_root=out_root,
                    store=args.store,
                    force=args.force,
                )
            )
        except Exception as exc:
            errors.append(
                {
                    "device_key": str(entry.get("name") or entry.get("file") or "unknown"),
                    "error": str(exc),
                }
            )

    print_json({"results": results, "excluded": excluded, "errors": errors})
    print()
    print(table(results, excluded, errors))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
