from __future__ import annotations

import argparse
import math
import os
from pathlib import Path
from typing import Any

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


BACKGROUND = (233, 233, 236, 255)
DEFAULT_OUT_ROOT = product_info_dir("device-frames")
DEFAULT_OUT_DIR = product_info_dir("device-frames", "_composite_test")
DEFAULT_REAL_OUT_DIR = DEFAULT_OUT_DIR / "real"
DEFAULT_REAL_APP_DIR = product_info_dir("app-ui", "vi")
SKIPPED_FRAME_SOURCE_FILES = {"iphone-16.png"}
FLAGSHIP_HOME_PATTERNS = ("iphone17promax", "iphone17pro", "ipadpro13m4")
REAL_APP_SEQUENCE = [
    "trang-chu.jpg",
    "tra-tu-vung.jpg",
    "ngu-phap.jpg",
    "cong-dong.jpg",
    "thi-thu-jlpt.jpg",
    "flashcard-on-tap.jpg",
    "tra-han-tu.jpg",
    "thu-vien-jlpt.jpg",
    "dich-hoi-thoai.jpg",
    "quiz-noi-tu.jpg",
    "so-tay-cua-toi.jpg",
    "kham-pha-so-tay.jpg",
    "tra-tu-giong-noi.jpg",
    "mau-cau-vi-du.jpg",
    "tra-tu-vung-ai-chi-tiet.jpg",
    "tra-tu-vung-nhap.jpg",
    "tra-han-tu-viet-tay.jpg",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render pixel-accuracy composite tests for realistic ASO device frames."
    )
    parser.add_argument("device_key", nargs="?", help="Device frame key, e.g. apple_iphone17_white.")
    parser.add_argument("--all", action="store_true", help="Render every Figma-imported device frame.")
    parser.add_argument("--out-root", type=Path, default=DEFAULT_OUT_ROOT)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--cols", type=int, default=6, help="Contact sheet column count.")
    image_mode = parser.add_mutually_exclusive_group()
    image_mode.add_argument("--app-image", type=Path, help="Use this real app image instead of the synthetic pattern.")
    image_mode.add_argument("--real", action="store_true", help="Cycle through real Mazii app screenshots across devices.")
    parser.add_argument("--real-app-dir", type=Path, default=DEFAULT_REAL_APP_DIR)
    parser.add_argument(
        "--verify-bg-bleed",
        action="store_true",
        help="After rendering, print gap/overflow/island hard metrics for each composite.",
    )
    parser.add_argument("--real-compare-dir", type=Path, default=DEFAULT_REAL_OUT_DIR)
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path).resolve()


def load_font(size: int, *, bold: bool = False) -> ImageFont.ImageFont:
    names = ["arialbd.ttf" if bold else "arial.ttf", "segoeuib.ttf" if bold else "segoeui.ttf", "DejaVuSans.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size=size)
        except OSError:
            continue
    windir = os.environ.get("WINDIR")
    if windir:
        fonts_dir = Path(windir) / "Fonts"
        for filename in names:
            try:
                return ImageFont.truetype(str(fonts_dir / filename), size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont) -> tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def fit_font(draw: ImageDraw.ImageDraw, text: str, max_width: int, start_size: int, *, bold: bool = False) -> ImageFont.ImageFont:
    size = max(8, start_size)
    while size > 8:
        font = load_font(size, bold=bold)
        width, _height = text_size(draw, text, font)
        if width <= max_width:
            return font
        size -= 2
    return load_font(size, bold=bold)


def generate_test_screenshot(key: str, width: int, height: int) -> Image.Image:
    image = Image.new("RGBA", (width, height), (255, 255, 255, 255))
    pix = image.load()
    for y in range(height):
        t = y / max(1, height - 1)
        r = round(18 + 42 * t)
        g = round(132 + 66 * t)
        b = round(194 + 26 * (1 - t))
        for x in range(width):
            pix[x, y] = (r, g, b, 255)

    draw = ImageDraw.Draw(image, "RGBA")
    grid_step = max(24, round(min(width, height) * 0.07))
    for x in range(0, width, grid_step):
        draw.line((x, 0, x, height), fill=(255, 255, 255, 38), width=1)
    for y in range(0, height, grid_step):
        draw.line((0, y, width, y), fill=(255, 255, 255, 38), width=1)

    status_h = max(16, round(height * 0.038))
    draw.rectangle((0, 0, width, status_h), fill=(20, 220, 255, 255))
    draw.rectangle((0, status_h, width, status_h + 1), fill=(255, 255, 255, 170))
    draw.rectangle((1, 1, width - 2, height - 2), outline=(255, 0, 220, 255), width=2)

    small = load_font(max(11, round(min(width, height) * 0.035)), bold=True)
    margin = max(8, round(min(width, height) * 0.025))
    labels = [
        ("TL", (margin, margin + status_h)),
        ("TR", None),
        ("BL", (margin, height - margin - text_size(draw, "BL", small)[1])),
        ("BR", None),
    ]
    tr_w, tr_h = text_size(draw, "TR", small)
    br_w, br_h = text_size(draw, "BR", small)
    labels[1] = ("TR", (width - margin - tr_w, margin + status_h))
    labels[3] = ("BR", (width - margin - br_w, height - margin - br_h))
    for label, pos in labels:
        assert pos is not None
        x, y = pos
        draw.rectangle((x - 4, y - 3, x + text_size(draw, label, small)[0] + 4, y + text_size(draw, label, small)[1] + 4), fill=(0, 0, 0, 90))
        draw.text((x, y), label, font=small, fill=(255, 255, 255, 255))

    center_label = f"{key}\nSCREEN {width} x {height}"
    center_font = fit_font(draw, max(center_label.splitlines(), key=len), round(width * 0.88), max(14, round(min(width, height) * 0.055)), bold=True)
    line_gap = max(4, round(center_font.size * 0.25)) if hasattr(center_font, "size") else 4
    line_sizes = [text_size(draw, line, center_font) for line in center_label.splitlines()]
    total_h = sum(size[1] for size in line_sizes) + line_gap * (len(line_sizes) - 1)
    y = (height - total_h) // 2
    for line, (line_w, line_h) in zip(center_label.splitlines(), line_sizes):
        x = (width - line_w) // 2
        draw.rectangle((x - 10, y - 6, x + line_w + 10, y + line_h + 8), fill=(0, 0, 0, 82))
        draw.text((x, y), line, font=center_font, fill=(255, 255, 255, 255))
        y += line_h + line_gap

    image.putalpha(255)
    return image


def fit_cover_top_center(image: Image.Image, width: int, height: int) -> Image.Image:
    source = image.convert("RGBA")
    scale = max(width / source.width, height / source.height)
    resize_w = max(width, int(math.ceil(source.width * scale)))
    resize_h = max(height, int(math.ceil(source.height * scale)))
    resized = source.resize((resize_w, resize_h), Image.Resampling.LANCZOS)
    crop_x = max(0, (resize_w - width) // 2)
    return resized.crop((crop_x, 0, crop_x + width, height))


def load_real_app_image(path: Path) -> Image.Image:
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert("RGBA")


def resolve_app_image_path(path: Path) -> Path:
    resolved = path if path.is_absolute() else (repo_root() / path).resolve()
    if not resolved.is_file():
        raise FileNotFoundError(f"app image not found: {resolved}")
    return resolved


def real_app_image_for_key(key: str, index: int, real_app_dir: Path) -> Path:
    filename = "trang-chu.jpg" if any(pattern in key for pattern in FLAGSHIP_HOME_PATTERNS) else REAL_APP_SEQUENCE[index % len(REAL_APP_SEQUENCE)]
    path = real_app_dir / filename
    if not path.is_file():
        raise FileNotFoundError(f"real app screenshot not found: {path}")
    return path.resolve()


def make_screen_content(
    *,
    key: str,
    screen_w: int,
    screen_h: int,
    target_w: int,
    target_h: int,
    app_image_path: Path | None,
) -> Image.Image:
    if app_image_path is None:
        screenshot = generate_test_screenshot(key, screen_w, screen_h)
        return remove_background_colored_test_pixels(screenshot.resize((target_w, target_h), Image.Resampling.LANCZOS))
    app_image = load_real_app_image(app_image_path)
    return fit_cover_top_center(app_image, target_w, target_h)


def alpha_composite_clipped(base: Image.Image, overlay: Image.Image, dest: tuple[int, int]) -> None:
    dest_x, dest_y = dest
    paste_x = max(0, dest_x)
    paste_y = max(0, dest_y)
    crop_x = max(0, -dest_x)
    crop_y = max(0, -dest_y)
    crop_w = min(overlay.width - crop_x, base.width - paste_x)
    crop_h = min(overlay.height - crop_y, base.height - paste_y)
    if crop_w <= 0 or crop_h <= 0:
        return
    region = overlay.crop((crop_x, crop_y, crop_x + crop_w, crop_y + crop_h))
    base.alpha_composite(region, dest=(paste_x, paste_y))


def apply_screen_mask(image: Image.Image, screen_mask: Image.Image) -> Image.Image:
    if image.size != screen_mask.size:
        raise ValueError(f"screen content size {image.size} does not match mask size {screen_mask.size}")
    masked = image.convert("RGBA")
    alpha = ImageChops.multiply(masked.getchannel("A"), screen_mask.convert("L"))
    masked.putalpha(alpha)
    return masked


def island_point(screen_bbox: list[int]) -> tuple[int, int]:
    x, y, w, h = screen_bbox
    return x + (w // 2), y + round(h * 0.045)


def luminance(pixel: tuple[int, int, int, int]) -> float:
    r, g, b, _a = pixel
    return 0.299 * r + 0.587 * g + 0.114 * b


def color_distance(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(a[3] - b[3])


def verify_composite(
    *,
    key: str,
    frame: Image.Image,
    composite: Image.Image,
    meta: dict[str, Any],
    screen_mask: Image.Image,
    exterior_mask: Image.Image,
    strict_gap_check: bool,
) -> dict[str, Any]:
    frame_w, frame_h = meta["frame_size"]
    x, y, w, h = meta["screen_bbox"]
    gap_px = count_background_in_hole(composite, screen_mask) if strict_gap_check else None
    overflow_px = count_not_background_in_mask(composite, exterior_mask)

    island_detail: dict[str, Any] | None = None
    island_ok = True
    island = "n/a"
    if "iphone" in key:
        island_detail = island_on_top(frame, composite, meta)
        island_ok = bool(island_detail["pass"])
        island = "PASS" if island_ok else "FAIL"

    gap_ok = True if gap_px is None else gap_px == 0
    passed = gap_ok and overflow_px == 0 and island_ok

    return {
        "key": key,
        "frame_size": [frame_w, frame_h],
        "screen_bbox": [x, y, w, h],
        "screen_radius_css": meta.get("screen_radius_css"),
        "gap_px": gap_px,
        "overflow_px": overflow_px,
        "island": island,
        "island_detail": island_detail,
        "verdict": "PASS" if passed else "FAIL",
        "pass": passed,
    }


def load_device_meta(out_root: Path, key: str) -> tuple[Path, dict[str, Any]]:
    frame_dir = out_root / key
    meta_path = frame_dir / "meta.json"
    frame_path = frame_dir / "frame.png"
    if not meta_path.is_file():
        raise FileNotFoundError(f"missing meta.json: {meta_path}")
    if not frame_path.is_file():
        raise FileNotFoundError(f"missing frame.png: {frame_path}")
    return frame_path, read_json(meta_path)


def validate_meta_and_frame(frame_path: Path, meta: dict[str, Any]) -> tuple[Image.Image, list[str]]:
    required = ["frame_size", "screen_bbox", "screen_bbox_xyxy"]
    missing = [key for key in required if key not in meta]
    if missing:
        raise ValueError(f"missing meta fields: {', '.join(missing)}")
    frame_size = meta["frame_size"]
    screen_bbox = meta["screen_bbox"]
    if not isinstance(frame_size, list) or len(frame_size) != 2:
        raise ValueError("frame_size must be [w, h]")
    if not isinstance(screen_bbox, list) or len(screen_bbox) != 4:
        raise ValueError("screen_bbox must be [x, y, w, h]")
    frame_w, frame_h = (int(frame_size[0]), int(frame_size[1]))
    x, y, w, h = (int(value) for value in screen_bbox)
    if frame_w <= 0 or frame_h <= 0 or w <= 0 or h <= 0:
        raise ValueError("frame_size and screen_bbox dimensions must be positive")
    if x < 0 or y < 0 or x + w > frame_w or y + h > frame_h:
        raise ValueError("screen_bbox must be inside frame_size")
    try:
        image = Image.open(frame_path)
    except UnidentifiedImageError as exc:
        raise ValueError(f"frame.png is not a PNG: {frame_path}") from exc
    if image.format != "PNG":
        image.close()
        raise ValueError(f"frame.png is not a PNG: {frame_path}")
    frame = image.convert("RGBA")
    image.close()
    if frame.size != (frame_w, frame_h):
        raise ValueError(f"frame.png size {frame.size} does not match meta frame_size {(frame_w, frame_h)}")

    warnings: list[str] = []
    radius_x = int(meta.get("screen_radius_x_px") or 0)
    radius_y = int(meta.get("screen_radius_y_px") or 0)
    if radius_x <= 0 or radius_y <= 0:
        warnings.append("radius_near_zero")
    if radius_x > w * 0.35 or radius_y > h * 0.35:
        warnings.append(f"large_radius:{radius_x}x{radius_y}")
    if w < frame_w * 0.45 or h < frame_h * 0.45:
        warnings.append("screen_small_vs_frame")
    return frame, warnings


def compose_device(
    out_root: Path,
    out_dir: Path,
    key: str,
    *,
    app_image_path: Path | None = None,
) -> dict[str, Any]:
    frame_path, meta = load_device_meta(out_root, key)
    frame, warnings = validate_meta_and_frame(frame_path, meta)
    frame_w, frame_h = (int(value) for value in meta["frame_size"])
    x, y, screen_w, screen_h = (int(value) for value in meta["screen_bbox"])
    full_screen_mask, detected_bbox = screen_mask_from_frame(frame)
    screen_mask_crop = crop_screen_mask(full_screen_mask, meta["screen_bbox"])
    exterior_mask = exterior_mask_from_frame(frame)
    screen = make_screen_content(
        key=key,
        screen_w=screen_w,
        screen_h=screen_h,
        target_w=screen_w,
        target_h=screen_h,
        app_image_path=app_image_path,
    )
    masked_screen = apply_screen_mask(screen, screen_mask_crop)
    screen_dest = (x, y)

    composite = Image.new("RGBA", (frame_w, frame_h), BACKGROUND)
    alpha_composite_clipped(composite, masked_screen, screen_dest)
    composite.alpha_composite(frame, dest=(0, 0))

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{key}.png"
    composite.save(out_path)
    verified = verify_composite(
        key=key,
        frame=frame,
        composite=composite,
        meta=meta,
        screen_mask=full_screen_mask,
        exterior_mask=exterior_mask,
        strict_gap_check=app_image_path is None,
    )
    verified["output"] = str(out_path.resolve())
    verified["warnings"] = warnings
    verified["screen_dest"] = [screen_dest[0], screen_dest[1]]
    verified["screen_mask_bbox_xyxy"] = [detected_bbox[0], detected_bbox[1], detected_bbox[2], detected_bbox[3]]
    verified["screen_mask_crop_size"] = [screen_mask_crop.width, screen_mask_crop.height]
    verified["exterior_area_px"] = exterior_mask.histogram()[255]
    verified["app_image"] = str(app_image_path.resolve()) if app_image_path else None
    return verified


def all_figma_keys(out_root: Path) -> list[str]:
    keys: list[str] = []
    for meta_path in sorted(out_root.glob("*/meta.json")):
        try:
            meta = read_json(meta_path)
        except Exception:
            continue
        extraction = meta.get("extraction")
        if isinstance(extraction, dict) and extraction.get("method") == "figma_import":
            if str(extraction.get("source_png") or meta.get("selected_source_png") or "") in SKIPPED_FRAME_SOURCE_FILES:
                continue
            keys.append(meta_path.parent.name)
    return keys


def make_contact_sheet(results: list[dict[str, Any]], out_dir: Path, cols: int) -> Path | None:
    if not results:
        return None
    cols = max(1, cols)
    thumb_w = 240
    thumb_h = 300
    label_h = 34
    pad = 18
    rows = math.ceil(len(results) / cols)
    sheet = Image.new("RGBA", (cols * (thumb_w + pad) + pad, rows * (thumb_h + label_h + pad) + pad), (247, 247, 249, 255))
    draw = ImageDraw.Draw(sheet)
    font = load_font(13, bold=True)
    for index, result in enumerate(results):
        path = Path(result["output"])
        with Image.open(path) as image:
            thumb = image.convert("RGBA")
            thumb.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        col = index % cols
        row = index // cols
        cell_x = pad + col * (thumb_w + pad)
        cell_y = pad + row * (thumb_h + label_h + pad)
        x = cell_x + (thumb_w - thumb.width) // 2
        y = cell_y + (thumb_h - thumb.height) // 2
        sheet.alpha_composite(thumb, dest=(x, y))
        label = result["key"]
        max_label_w = thumb_w
        label_font = fit_font(draw, label, max_label_w, 13, bold=True)
        label_w, label_real_h = text_size(draw, label, label_font)
        draw.text((cell_x + (thumb_w - label_w) // 2, cell_y + thumb_h + 8), label, font=label_font, fill=(35, 35, 42, 255))
    out_path = out_dir / "_contact_sheet.png"
    sheet.save(out_path)
    return out_path


def screen_mask_from_frame(frame: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    alpha = frame.getchannel("A")
    transparent = alpha.point(lambda value: 255 if value < 8 else 0)

    outside_removed = transparent.copy()
    ImageDraw.floodfill(outside_removed, (0, 0), 128, thresh=0)
    screen_mask = outside_removed.point(lambda value: 255 if value == 255 else 0)
    bbox = screen_mask.getbbox()
    if bbox is None:
        raise RuntimeError("transparent screen hole not detected")
    return screen_mask, bbox


def exterior_mask_from_frame(frame: Image.Image) -> Image.Image:
    alpha = frame.getchannel("A")
    transparent = alpha.point(lambda value: 255 if value < 8 else 0)
    if transparent.getpixel((0, 0)) == 0:
        return Image.new("L", frame.size, 0)

    exterior = transparent.copy()
    ImageDraw.floodfill(exterior, (0, 0), 128, thresh=0)
    return exterior.point(lambda value: 255 if value == 128 else 0)


def crop_screen_mask(screen_mask: Image.Image, screen_bbox: list[int]) -> Image.Image:
    x, y, w, h = (int(value) for value in screen_bbox)
    return screen_mask.crop((x, y, x + w, y + h))


def near_channel_mask(channel: Image.Image, target: int, tolerance: int) -> Image.Image:
    return channel.point(lambda value: 255 if abs(value - target) <= tolerance else 0)


def background_match_mask(image: Image.Image, tolerance: int = 6) -> Image.Image:
    r, g, b, a = image.convert("RGBA").split()
    bg_mask = near_channel_mask(r, BACKGROUND[0], tolerance)
    bg_mask = ImageChops.multiply(bg_mask, near_channel_mask(g, BACKGROUND[1], tolerance))
    bg_mask = ImageChops.multiply(bg_mask, near_channel_mask(b, BACKGROUND[2], tolerance))
    bg_mask = ImageChops.multiply(bg_mask, near_channel_mask(a, BACKGROUND[3], tolerance))
    return bg_mask


def remove_background_colored_test_pixels(image: Image.Image) -> Image.Image:
    bg_like_mask = background_match_mask(image)
    if bg_like_mask.getbbox() is None:
        return image
    sanitized = image.copy()
    sanitized.paste(Image.new("RGBA", image.size, (18, 132, 194, 255)), mask=bg_like_mask)
    return sanitized


def count_background_in_hole(composite: Image.Image, screen_mask: Image.Image, tolerance: int = 6) -> int:
    bg_mask = background_match_mask(composite, tolerance)
    bg_in_hole = ImageChops.multiply(bg_mask, screen_mask)
    return bg_in_hole.histogram()[255]


def count_not_background_in_mask(composite: Image.Image, mask: Image.Image, tolerance: int = 6) -> int:
    bg_mask = background_match_mask(composite, tolerance)
    not_bg_mask = ImageChops.invert(bg_mask)
    not_bg_in_mask = ImageChops.multiply(not_bg_mask, mask)
    return not_bg_in_mask.histogram()[255]


def pixel_near_background(pixel: tuple[int, int, int, int], tolerance: int = 6) -> bool:
    return all(abs(int(pixel[index]) - BACKGROUND[index]) <= tolerance for index in range(4))


def island_on_top(frame: Image.Image, composite: Image.Image, meta: dict[str, Any]) -> dict[str, Any]:
    point = island_point(meta["screen_bbox"])
    frame_px = frame.getpixel(point)
    comp_px = composite.getpixel(point)
    passed = frame_px[3] > 200 and luminance(frame_px) < 110 and color_distance(comp_px, frame_px) <= 12
    return {
        "point": [point[0], point[1]],
        "frame_pixel": frame_px,
        "composite_pixel": comp_px,
        "pass": passed,
    }


def verify_bg_bleed(
    *,
    keys: list[str],
    out_root: Path,
    synth_dir: Path,
    tolerance: int = 6,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for key in keys:
        try:
            frame_path, meta = load_device_meta(out_root, key)
            with Image.open(frame_path) as frame_image:
                frame = frame_image.convert("RGBA")
            screen_mask, _bbox = screen_mask_from_frame(frame)
            exterior_mask = exterior_mask_from_frame(frame)
            frame_w, frame_h = (int(value) for value in meta["frame_size"])
            synth_path = synth_dir / f"{key}.png"
            if not synth_path.is_file():
                raise FileNotFoundError(f"missing synthetic composite: {synth_path}")
            with Image.open(synth_path) as synth_image:
                synth = synth_image.convert("RGBA")

            gap_px = count_background_in_hole(synth, screen_mask, tolerance=tolerance)
            overflow_px = count_not_background_in_mask(synth, exterior_mask, tolerance=tolerance)
            island_detail: dict[str, Any] | None = None
            island_ok = True
            if "iphone" in key:
                island_detail = island_on_top(frame, synth, meta)
                island_ok = bool(island_detail["pass"])
            passed = gap_px == 0 and overflow_px == 0 and island_ok
            rows.append(
                {
                    "key": key,
                    "frame_size": [frame_w, frame_h],
                    "gap_px": gap_px,
                    "overflow_px": overflow_px,
                    "island": "PASS" if ("iphone" in key and island_ok) else ("FAIL" if "iphone" in key else "n/a"),
                    "island_detail": island_detail,
                    "verdict": "PASS" if passed else "FAIL",
                    "pass": passed,
                }
            )
        except Exception as exc:
            errors.append({"device_key": key, "error": str(exc)})
    return {"rows": rows, "errors": errors}


def bg_bleed_table(rows: list[dict[str, Any]]) -> str:
    headers = ["key", "frame WxH", "gap_px", "overflow_px", "island", "verdict"]
    values: list[list[str]] = []
    for row in rows:
        values.append(
            [
                str(row["key"]),
                f"{row['frame_size'][0]}x{row['frame_size'][1]}",
                str(row["gap_px"]),
                str(row["overflow_px"]),
                str(row["island"]),
                str(row["verdict"]),
            ]
        )
    widths = [len(header) for header in headers]
    for row in values:
        widths = [max(width, len(value)) for width, value in zip(widths, row)]
    line = " | ".join(header.ljust(width) for header, width in zip(headers, widths))
    sep = "-+-".join("-" * width for width in widths)
    body = [" | ".join(value.ljust(width) for value, width in zip(row, widths)) for row in values]
    return "\n".join([line, sep, *body])


def app_image_table(results: list[dict[str, Any]]) -> str:
    rows = [[result["key"], Path(str(result["app_image"])).name if result.get("app_image") else "synthetic"] for result in results]
    headers = ["key", "app_image"]
    widths = [len(header) for header in headers]
    for row in rows:
        widths = [max(width, len(value)) for width, value in zip(widths, row)]
    line = " | ".join(header.ljust(width) for header, width in zip(headers, widths))
    sep = "-+-".join("-" * width for width in widths)
    body = [" | ".join(value.ljust(width) for value, width in zip(row, widths)) for row in rows]
    return "\n".join([line, sep, *body])


def format_check(value: bool | None) -> str:
    if value is None:
        return "n/a"
    return "pass" if value else "FAIL"


def verification_table(results: list[dict[str, Any]]) -> str:
    headers = ["key", "frame WxH", "gap_px", "overflow_px", "island", "verdict"]
    rows: list[list[str]] = []
    for result in results:
        rows.append(
            [
                result["key"],
                f"{result['frame_size'][0]}x{result['frame_size'][1]}",
                "n/a" if result["gap_px"] is None else str(result["gap_px"]),
                str(result["overflow_px"]),
                str(result["island"]),
                str(result["verdict"]),
            ]
        )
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
    if args.all == bool(args.device_key):
        raise SystemExit("Pass exactly one of --all or a device_key.")

    out_root = resolve_repo_path(args.out_root)
    if args.real and args.out_dir == DEFAULT_OUT_DIR:
        out_dir = resolve_repo_path(DEFAULT_REAL_OUT_DIR)
    else:
        out_dir = resolve_repo_path(args.out_dir)
    real_app_dir = resolve_repo_path(args.real_app_dir)
    explicit_app_image = resolve_app_image_path(args.app_image) if args.app_image else None
    keys = all_figma_keys(out_root) if args.all else [str(args.device_key)]
    if args.all and not keys:
        raise SystemExit(f"No Figma-imported device frames found under {out_root}")

    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for index, key in enumerate(keys):
        try:
            app_image_path = explicit_app_image
            if args.real and app_image_path is None:
                app_image_path = real_app_image_for_key(key, index, real_app_dir)
            results.append(compose_device(out_root, out_dir, key, app_image_path=app_image_path))
        except Exception as exc:
            errors.append({"device_key": key, "error": str(exc)})

    contact_sheet = make_contact_sheet(results, out_dir, args.cols) if args.all else None
    summary = {
        "results": results,
        "errors": errors,
        "contact_sheet": str(contact_sheet.resolve()) if contact_sheet else None,
    }
    write_json(out_dir / "_verification.json", summary)
    (out_dir / "_verification.txt").write_text(verification_table(results) + "\n", encoding="utf-8", newline="\n")
    if any(result.get("app_image") for result in results):
        (out_dir / "_app_image_map.txt").write_text(app_image_table(results) + "\n", encoding="utf-8", newline="\n")

    bleed_summary: dict[str, Any] | None = None
    if args.verify_bg_bleed:
        bleed_summary = verify_bg_bleed(keys=keys, out_root=out_root, synth_dir=out_dir)
        write_json(out_dir / "_bg_bleed_verification.json", bleed_summary)
        (out_dir / "_bg_bleed_verification.txt").write_text(
            bg_bleed_table(bleed_summary["rows"]) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    print_json(summary)
    print()
    print(verification_table(results))
    if contact_sheet:
        print()
        print(f"contact_sheet: {contact_sheet.resolve()}")
    if bleed_summary is not None:
        print()
        print(bg_bleed_table(bleed_summary["rows"]))
    return 1 if errors or any(not result["pass"] for result in results) or (
        bleed_summary is not None and (bleed_summary["errors"] or any(not row["pass"] for row in bleed_summary["rows"]))
    ) else 0


if __name__ == "__main__":
    raise SystemExit(main())
