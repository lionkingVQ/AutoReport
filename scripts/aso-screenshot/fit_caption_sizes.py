from __future__ import annotations

import argparse
import math
import re
from pathlib import Path
from typing import Any

from PIL import ImageFont

from aso_utils import (
    apply_store_screenshot_layout,
    configure_stdout,
    get_device_spec,
    print_json,
    read_json,
    repo_root,
    screenshot_layout,
)


CJK_LOCALES = {"ja", "zh-TW"}
ACCENT_TOKEN_RE = re.compile(r"\[\[/?accent\]\]")


def min_scale_value(value: str) -> float:
    parsed = float(value)
    if not math.isfinite(parsed) or parsed <= 0 or parsed > 1:
        raise argparse.ArgumentTypeError("must be greater than zero and no greater than one")
    return parsed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compute set-wide ASO caption font sizes that fit one line.")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--brand-json", required=True, type=Path)
    parser.add_argument("--store", required=True, choices=["apple", "play"])
    parser.add_argument("--device", required=True)
    parser.add_argument("--template-dir", required=True, type=Path)
    parser.add_argument("--min-scale", type=min_scale_value, default=0.80)
    return parser.parse_args()


def resolve_cli_path(path: Path) -> Path:
    if path.is_absolute():
        return path.resolve()
    return (repo_root() / path).resolve()


def layout_float(brand: dict[str, Any], key: str, default: float) -> float:
    try:
        return float(screenshot_layout(brand).get(key, default))
    except (TypeError, ValueError):
        return default


def layout_int(brand: dict[str, Any], key: str, default: int) -> int:
    try:
        return int(screenshot_layout(brand).get(key, default))
    except (TypeError, ValueError):
        return default


def fixed_caption_sizes(brand: dict[str, Any], height: int) -> tuple[int, int]:
    headline_size = round(height * layout_float(brand, "headline_size_ratio", 0.042))
    sub_size = round(height * layout_float(brand, "sub_size_ratio", 0.028))
    return max(1, headline_size), max(1, sub_size)


def single_line_text(value: Any) -> str:
    plain = ACCENT_TOKEN_RE.sub("", str(value or ""))
    return re.sub(r"\s+", " ", plain).strip()


def caption_word_count(value: Any) -> int:
    return len(single_line_text(value).split())


def resolve_font_path(font: dict[str, Any]) -> Path:
    raw = Path(str(font["file"]))
    if raw.is_absolute():
        return raw.resolve()
    return (repo_root() / raw).resolve()


def fit_size(
    *,
    font_path: Path,
    base_px: int,
    floor_px: int,
    captions: list[tuple[int, str]],
    available_w: float,
) -> tuple[int, set[int]]:
    eligible = [(index, text) for index, text in captions if text]
    if not eligible:
        return base_px, set()

    for candidate_px in range(base_px, floor_px - 1, -1):
        font = ImageFont.truetype(str(font_path), size=candidate_px)
        if all(float(font.getlength(text)) <= available_w for _, text in eligible):
            return candidate_px, set()

    floor_font = ImageFont.truetype(str(font_path), size=floor_px)
    unfit = {
        index
        for index, text in eligible
        if float(floor_font.getlength(text)) > available_w
    }
    return floor_px, unfit


def frame_order(frame: dict[str, Any], fallback: int) -> int:
    try:
        return int(frame.get("order"))
    except (TypeError, ValueError):
        return fallback


def main() -> int:
    configure_stdout()
    args = parse_args()

    manifest = read_json(resolve_cli_path(args.manifest))
    brand = read_json(resolve_cli_path(args.brand_json))
    brand = apply_store_screenshot_layout(brand, args.store)
    template_dir = resolve_cli_path(args.template_dir)

    device_spec = get_device_spec(args.store, args.device, template_dir)
    width = int(device_spec["width"])
    height = int(device_spec["height"])
    safe = round(min(width, height) * 0.05)
    available_w = width - safe * 2.4

    base_headline_px, base_sub_px = fixed_caption_sizes(brand, height)
    floor_headline_px = max(1, round(base_headline_px * args.min_scale))
    floor_sub_px = max(1, round(base_sub_px * args.min_scale))

    locale = str(manifest.get("locale") or "").strip()
    fonts = brand["fonts"]
    headline_font = fonts["headline_cjk"] if locale in CJK_LOCALES else fonts["headline"]
    headline_font_path = resolve_font_path(headline_font)
    body_font_path = resolve_font_path(fonts["body"])

    headline_max_words = layout_int(brand, "headline_max_words", 4)
    subcaption_max_words = layout_int(brand, "subcaption_max_words", 6)
    frames = manifest.get("frames")
    if not isinstance(frames, list):
        raise ValueError("manifest.frames must be an array")

    per_caption: list[dict[str, Any]] = []
    headline_captions: list[tuple[int, str]] = []
    sub_captions: list[tuple[int, str]] = []

    for index, frame in enumerate(frames):
        if not isinstance(frame, dict):
            raise ValueError(f"manifest.frames[{index}] must be an object")
        headline = frame.get("headline", "")
        subcaption = frame.get("subcaption", "")
        headline_words = caption_word_count(headline)
        sub_words = caption_word_count(subcaption)
        over_cap = headline_words > headline_max_words or sub_words > subcaption_max_words
        per_caption.append(
            {
                "order": frame_order(frame, index + 1),
                "headline_words": headline_words,
                "sub_words": sub_words,
                "over_cap": over_cap,
                "headline_unfit": False,
                "sub_unfit": False,
            }
        )
        if over_cap:
            continue
        headline_captions.append((index, single_line_text(headline)))
        sub_captions.append((index, single_line_text(subcaption)))

    headline_px, headline_unfit = fit_size(
        font_path=headline_font_path,
        base_px=base_headline_px,
        floor_px=floor_headline_px,
        captions=headline_captions,
        available_w=available_w,
    )
    sub_px, sub_unfit = fit_size(
        font_path=body_font_path,
        base_px=base_sub_px,
        floor_px=floor_sub_px,
        captions=sub_captions,
        available_w=available_w,
    )

    for index in headline_unfit:
        per_caption[index]["headline_unfit"] = True
    for index in sub_unfit:
        per_caption[index]["sub_unfit"] = True

    needs_copywriter = any(
        item["over_cap"] or item["headline_unfit"] or item["sub_unfit"]
        for item in per_caption
    )
    print_json(
        {
            "store": args.store,
            "device": args.device,
            "headline_px": headline_px,
            "sub_px": sub_px,
            "base_headline_px": base_headline_px,
            "floor_headline_px": floor_headline_px,
            "base_sub_px": base_sub_px,
            "floor_sub_px": floor_sub_px,
            "status": "needs_copywriter" if needs_copywriter else "ok",
            "per_caption": per_caption,
        }
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
