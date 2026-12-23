from __future__ import annotations

import argparse
import colorsys
import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from aso_utils import configure_stdout, print_json, read_json, repo_root

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


HEX_RE = re.compile(r"^#?(?:[0-9a-fA-F]{6})$")
ANY_HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6})")

# Tunable policy constants. Scores are 0..100.
SCORING_VERSION = "frame-brand-fit-v1"
NEUTRAL_S_MAX = 12.0
BRAND_CHROMA_S_MIN = 12.0
STRONG_HUE_DEG = 25.0
MODERATE_HUE_DEG = 55.0
TIER_T1_MIN = 85.0
TIER_T2_MIN = 70.0
TIER_T3_MIN = 50.0

CONTRAST_FAIL_DELTA = 12.0
CONTRAST_WARN_DELTA = 22.0
WEIGHT_BRAND = 0.42
WEIGHT_CONTRAST = 0.58
PREFER_BOOST = 8.0

TIER_ORDER = {"T1": 1, "T2": 2, "T3": 3, "T4": 4}
def default_registry_path() -> Path:
    """Bảng màu khung máy — GIẢI THEO SẢN PHẨM, và giải lười.

    Trước đây gõ cứng `references/product-info/device-frames/...` (đường đã dời) và tính
    ngay lúc nạp module. Hai lỗi trong một: bước chọn màu khung chết khi chạy, và `--help`
    cũng chết vì repo có nhiều sản phẩm nên không có mặc định.
    """
    return Path(product_info_dir("device-frames", "frame-color-registry.json"))
DEFAULT_SELECTOR_EXCLUDED_KEYS = {"apple_iphone16"}
MODEL_INFER_ASPECT_TOLERANCE = 0.04
MODEL_INFER_RESOLUTION_TOLERANCE = 0.55
CORNER_CONTENT_MAX_SCREEN_SIDE = 900.0
CORNER_CONTENT_COLOR_DISTANCE_MIN = 20.0
CORNER_CONTENT_LOCAL_CONTRAST_MIN = 8.0
CORNER_CONTENT_INK_FRACTION_MIN = 0.018
CORNER_CONTENT_COMPONENT_FRACTION_MIN = 0.010
CORNER_CONTENT_TOP_STATUS_FRACTION = 0.08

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


def normalize_hex(value: str) -> str:
    raw = value.strip()
    if not HEX_RE.match(raw):
        raise ValueError(f"Invalid hex color: {value}")
    return "#" + raw.lstrip("#").upper()


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    raw = normalize_hex(value).lstrip("#")
    return tuple(int(raw[index : index + 2], 16) for index in (0, 2, 4))


def rgb_to_hex(rgb: tuple[int, int, int] | list[int] | np.ndarray) -> str:
    channels = [int(round(float(channel))) for channel in rgb]
    channels = [min(255, max(0, channel)) for channel in channels]
    return "#" + "".join(f"{channel:02X}" for channel in channels)


def rgb_to_hsv_dict(rgb: tuple[int, int, int] | list[int] | np.ndarray) -> dict[str, float]:
    r, g, b = [float(channel) / 255.0 for channel in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return {"h": h * 360.0, "s": s * 100.0, "v": v * 100.0}


def rgb_to_hsl_dict(rgb: tuple[int, int, int] | list[int] | np.ndarray) -> dict[str, float]:
    r, g, b = [float(channel) / 255.0 for channel in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return {"h": h * 360.0, "s": s * 100.0, "l": l * 100.0}


def srgb_to_linear_channel(value: float) -> float:
    value = value / 255.0
    if value <= 0.04045:
        return value / 12.92
    return ((value + 0.055) / 1.055) ** 2.4


def rgb_to_lstar(rgb: tuple[int, int, int] | list[int] | np.ndarray) -> float:
    r, g, b = [srgb_to_linear_channel(float(channel)) for channel in rgb]
    y = (0.2126729 * r) + (0.7151522 * g) + (0.0721750 * b)
    if y > 0.008856:
        return (116.0 * (y ** (1.0 / 3.0))) - 16.0
    return 903.3 * y


def rgb_array_to_lstar(rgb: np.ndarray) -> np.ndarray:
    arr = rgb.astype(np.float64) / 255.0
    linear = np.where(arr <= 0.04045, arr / 12.92, ((arr + 0.055) / 1.055) ** 2.4)
    y = (0.2126729 * linear[:, 0]) + (0.7151522 * linear[:, 1]) + (0.0721750 * linear[:, 2])
    return np.where(y > 0.008856, (116.0 * np.cbrt(y)) - 16.0, 903.3 * y)


def rgb_array_to_hsv(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    arr = rgb.astype(np.float64) / 255.0
    maxc = arr.max(axis=1)
    minc = arr.min(axis=1)
    delta = maxc - minc

    saturation = np.zeros_like(maxc)
    np.divide(delta, maxc, out=saturation, where=maxc != 0.0)

    hue = np.zeros_like(maxc)
    chromatic = delta != 0.0
    red, green, blue = arr[:, 0], arr[:, 1], arr[:, 2]

    mask = (maxc == red) & chromatic
    hue[mask] = ((green[mask] - blue[mask]) / delta[mask]) % 6.0
    mask = (maxc == green) & chromatic
    hue[mask] = ((blue[mask] - red[mask]) / delta[mask]) + 2.0
    mask = (maxc == blue) & chromatic
    hue[mask] = ((red[mask] - green[mask]) / delta[mask]) + 4.0
    hue *= 60.0

    return hue, saturation * 100.0, maxc * 100.0


def rgb_array_to_hsl(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    arr = rgb.astype(np.float64) / 255.0
    maxc = arr.max(axis=1)
    minc = arr.min(axis=1)
    delta = maxc - minc

    lightness = (maxc + minc) / 2.0
    saturation = np.zeros_like(maxc)
    denom = 1.0 - np.abs((2.0 * lightness) - 1.0)
    np.divide(delta, denom, out=saturation, where=denom != 0.0)

    hue = np.zeros_like(maxc)
    chromatic = delta != 0.0
    red, green, blue = arr[:, 0], arr[:, 1], arr[:, 2]

    mask = (maxc == red) & chromatic
    hue[mask] = ((green[mask] - blue[mask]) / delta[mask]) % 6.0
    mask = (maxc == green) & chromatic
    hue[mask] = ((blue[mask] - red[mask]) / delta[mask]) + 2.0
    mask = (maxc == blue) & chromatic
    hue[mask] = ((red[mask] - green[mask]) / delta[mask]) + 4.0
    hue *= 60.0

    return hue, saturation * 100.0, lightness * 100.0


def hue_distance(h1: float, h2: float) -> float:
    delta = abs(h1 - h2) % 360.0
    return min(delta, 360.0 - delta)


def weighted_circular_hue(hues: np.ndarray, weights: np.ndarray) -> float:
    if hues.size == 0:
        return 0.0
    angles = np.deg2rad(hues)
    sin_sum = float((np.sin(angles) * weights).sum())
    cos_sum = float((np.cos(angles) * weights).sum())
    if sin_sum == 0.0 and cos_sum == 0.0:
        return 0.0
    return math.degrees(math.atan2(sin_sum, cos_sum)) % 360.0


def color_family_from_hs(hue: float, saturation: float) -> str:
    if saturation < NEUTRAL_S_MAX:
        return "neutral"
    hue = hue % 360.0
    if hue < 12.0 or hue >= 350.0:
        return "red"
    if 12.0 <= hue < 75.0:
        return "warm"
    if 75.0 <= hue < 170.0:
        return "green"
    if 170.0 <= hue < 255.0:
        return "blue"
    if 255.0 <= hue < 305.0:
        return "purple"
    if 305.0 <= hue < 350.0:
        return "pink"
    return "red"


def temperature_from_family(family: str) -> str:
    if family == "neutral":
        return "neutral"
    if family in {"warm", "yellow", "orange", "red", "pink", "warm-gold-orange", "warm/orange-gold"}:
        return "warm"
    return "cool"


def color_temperature(hue: float, saturation: float) -> str:
    if saturation < NEUTRAL_S_MAX:
        return "neutral"
    hue = hue % 360.0
    return "warm" if hue < 75.0 or hue >= 330.0 else "cool"


def table_cells(line: str) -> list[str]:
    return [cell.strip(" `*") for cell in line.strip().strip("|").split("|")]


def guideline_color_section(text: str) -> str:
    match = re.search(r"^##\s*4\b.*$", text, re.M)
    if not match:
        return text
    next_heading = re.search(r"^##\s*5\b.*$", text[match.end() :], re.M)
    if not next_heading:
        return text[match.end() :]
    return text[match.end() : match.end() + next_heading.start()]


def parse_guideline_palette(guideline_path: Path) -> list[dict[str, str]]:
    if not guideline_path.is_file():
        return []
    text = guideline_path.read_text(encoding="utf-8-sig")
    section = guideline_color_section(text)
    entries: list[dict[str, str]] = []
    for line in section.splitlines():
        if "|" not in line or "---" in line:
            continue
        hexes = [normalize_hex(value) for value in ANY_HEX_RE.findall(line)]
        if len(hexes) != 1:
            continue
        cells = table_cells(line)
        if len(cells) < 2:
            continue
        label = cells[0].strip()
        if not label or label.lower() in {"ten", "tên", "name", "nhom", "nhóm"}:
            continue
        entries.append({"name": label, "hex": hexes[0], "role": "guideline"})
    return entries


def entries_from_brand_json(data: dict[str, Any]) -> list[dict[str, str]]:
    colors = data.get("colors")
    if not isinstance(colors, dict):
        colors = data.get("key_colors") if isinstance(data.get("key_colors"), dict) else {}
    entries: list[dict[str, str]] = []
    for role, value in colors.items():
        if isinstance(value, str) and HEX_RE.match(value.strip()):
            entries.append({"name": str(role), "hex": normalize_hex(value), "role": str(role)})
    return entries


def normalize_brand_palette(brand_palette: Any) -> dict[str, Any]:
    if isinstance(brand_palette, dict) and isinstance(brand_palette.get("palette_entries"), list):
        return brand_palette

    raw_entries: list[dict[str, str]] = []
    if isinstance(brand_palette, dict):
        raw_entries.extend(entries_from_brand_json(brand_palette))
        for item in brand_palette.get("guideline_entries", []) if isinstance(brand_palette.get("guideline_entries"), list) else []:
            if isinstance(item, dict) and item.get("hex"):
                raw_entries.append(
                    {
                        "name": str(item.get("name") or item.get("role") or "guideline"),
                        "hex": normalize_hex(str(item["hex"])),
                        "role": str(item.get("role") or "guideline"),
                    }
                )
    elif isinstance(brand_palette, list):
        for index, value in enumerate(brand_palette):
            if isinstance(value, str) and HEX_RE.match(value.strip()):
                raw_entries.append(
                    {
                        "name": "primary" if index == 0 else f"brand_{index + 1}",
                        "hex": normalize_hex(value),
                        "role": "primary" if index == 0 else "support",
                    }
                )

    deduped: dict[str, dict[str, Any]] = {}
    for index, entry in enumerate(raw_entries):
        hex_value = normalize_hex(entry["hex"])
        name = str(entry.get("name") or "")
        role = str(entry.get("role") or "")
        existing = deduped.get(hex_value)
        if existing is None:
            rgb = hex_to_rgb(hex_value)
            hsl = rgb_to_hsl_dict(rgb)
            deduped[hex_value] = {
                "name": name,
                "role": role,
                "hex": hex_value,
                "h": round(hsl["h"], 2),
                "s": round(hsl["s"], 2),
                "l": round(hsl["l"], 2),
                "body_lightness": round(rgb_to_lstar(rgb), 2),
                "temperature": color_temperature(hsl["h"], hsl["s"]),
                "source_index": index,
            }
        else:
            roles = {str(existing.get("role") or "")}
            roles.add(role)
            existing["role"] = ",".join(sorted(r for r in roles if r))
            if role == "primary":
                existing["name"] = name or existing["name"]

    entries = list(deduped.values())
    primary = next((entry for entry in entries if "primary" in str(entry.get("role", "")).lower()), None)
    if primary is None:
        primary = next((entry for entry in entries if float(entry["s"]) >= BRAND_CHROMA_S_MIN), None)
    if primary is None and entries:
        primary = entries[0]

    return {
        "palette_entries": entries,
        "primary": primary,
        "hexes": [entry["hex"] for entry in entries],
    }


def load_brand_palette(
    *,
    brand_pack: Path | None = None,
    brand_json: Path | None = None,
) -> dict[str, Any]:
    root = repo_root()
    pack_dir = brand_pack or product_info_dir()
    pack_dir = pack_dir if pack_dir.is_absolute() else (root / pack_dir).resolve()
    guideline_entries = parse_guideline_palette(pack_dir / "brand-guideline.md")
    if brand_json:
        brand_path = brand_json if brand_json.is_absolute() else (root / brand_json).resolve()
        if brand_path.is_file():
            brand = read_json(brand_path)
            if isinstance(brand, dict):
                if guideline_entries:
                    brand = {**brand, "guideline_entries": guideline_entries}
                return normalize_brand_palette(brand)

    if guideline_entries:
        return normalize_brand_palette({"guideline_entries": guideline_entries})

    return normalize_brand_palette({"guideline_entries": []})


def hue_proximity_score(distance: float) -> float:
    if distance <= STRONG_HUE_DEG:
        return 100.0 - (distance / STRONG_HUE_DEG) * 10.0
    if distance <= MODERATE_HUE_DEG:
        return 90.0 - ((distance - STRONG_HUE_DEG) / (MODERATE_HUE_DEG - STRONG_HUE_DEG)) * 35.0
    if distance <= 120.0:
        return 55.0 - ((distance - MODERATE_HUE_DEG) / 65.0) * 40.0
    if distance <= 180.0:
        return 15.0 - ((distance - 120.0) / 60.0) * 15.0
    return 0.0


def tier_from_score(score: float, family: str) -> str:
    if family == "neutral" and score >= TIER_T1_MIN:
        return "T1"
    if score >= TIER_T2_MIN:
        return "T2"
    if score >= TIER_T3_MIN:
        return "T3"
    return "T4"


def normalize_frame_color(frame_color: dict[str, Any]) -> dict[str, Any]:
    hex_value = normalize_hex(str(frame_color.get("hex") or "#000000"))
    hsl = rgb_to_hsl_dict(hex_to_rgb(hex_value))
    hue = float(frame_color.get("h", hsl["h"]))
    saturation = float(frame_color.get("s", hsl["s"]))
    lightness = float(frame_color.get("l", hsl["l"]))
    body_lightness = float(
        frame_color.get(
            "representative_lightness",
            frame_color.get("body_lightness", frame_color.get("l_median", rgb_to_lstar(hex_to_rgb(hex_value)))),
        )
    )
    family = str(frame_color.get("color_family") or frame_color.get("family") or color_family_from_hs(hue, saturation))
    if family in {"warm-gold-orange", "warm/orange-gold", "orange", "yellow"}:
        family = "warm"
    if family == "cyan":
        family = "blue"
    if family not in {"neutral", "blue", "green", "warm", "purple", "pink", "red"}:
        family = color_family_from_hs(hue, saturation)
    temperature = str(frame_color.get("temperature") or color_temperature(hue, saturation))
    return {
        **frame_color,
        "hex": hex_value,
        "h": hue,
        "s": saturation,
        "l": lightness,
        "body_lightness": body_lightness,
        "l_median": body_lightness,
        "representative_lightness": body_lightness,
        "color_family": family,
        "family": family,
        "temperature": temperature,
    }


def brand_fit_score(frame_color: dict[str, Any], brand_palette: Any) -> tuple[float, str, list[str]]:
    """Score static brand harmony for one frame color.

    Neutral frames are house-safe. Colored frames must earn their score by being close
    to the brand primary hue first; secondary/communication colors help, but cannot
    override an opposite-temperature mismatch with the primary.
    """
    frame = normalize_frame_color(frame_color)
    family = str(frame["family"])
    saturation = float(frame["s"])
    hue = float(frame["h"]) % 360.0
    palette = normalize_brand_palette(brand_palette)
    primary = palette.get("primary")

    if family == "neutral" or saturation < NEUTRAL_S_MAX:
        lightness = float(frame["body_lightness"])
        edge_bonus = 4.0 if lightness <= 28.0 or lightness >= 58.0 else 0.0
        score = min(100.0, 92.0 + edge_bonus)
        return round(score, 2), "T1", ["neutral house frame; brand-safe default"]

    chromatic_entries = [
        entry for entry in palette.get("palette_entries", []) if float(entry.get("s", 0.0)) >= BRAND_CHROMA_S_MIN
    ]
    if not chromatic_entries:
        score = 42.0
        return score, tier_from_score(score, family), ["no chromatic brand palette available; color frame is situational"]

    primary_distance = 180.0
    primary_score = 0.0
    primary_temp = "neutral"
    primary_hex = None
    if primary and float(primary.get("s", 0.0)) >= BRAND_CHROMA_S_MIN:
        primary_distance = hue_distance(hue, float(primary["h"]))
        primary_score = hue_proximity_score(primary_distance)
        primary_temp = str(primary.get("temperature") or "neutral")
        primary_hex = str(primary.get("hex"))

    other_best_score = 0.0
    other_best_distance = 180.0
    other_best_hex = None
    for entry in chromatic_entries:
        distance = hue_distance(hue, float(entry["h"]))
        proximity = hue_proximity_score(distance)
        role = str(entry.get("role", "")).lower()
        role_weight = 0.72 if "primary" in role else 0.48
        weighted = proximity * role_weight
        if weighted > other_best_score:
            other_best_score = weighted
            other_best_distance = distance
            other_best_hex = str(entry.get("hex"))

    frame_temp = str(frame["temperature"])
    score = 25.0 + (0.62 * primary_score) + (0.28 * other_best_score)
    temp_note = ""
    if primary_temp in {"cool", "warm"} and frame_temp in {"cool", "warm"}:
        if primary_temp == frame_temp:
            score += 8.0
            temp_note = f"{frame_temp} temperature matches primary"
        else:
            score -= 24.0
            temp_note = f"{frame_temp} frame opposes {primary_temp} primary"
    if primary_temp == "cool" and frame_temp == "warm":
        score -= 18.0
    if saturation >= 45.0 and min(primary_distance, other_best_distance) > MODERATE_HUE_DEG:
        score -= min(18.0, ((saturation - 45.0) * 0.25) + ((min(primary_distance, other_best_distance) - 55.0) * 0.1))

    score = max(0.0, min(84.0, score))
    tier = tier_from_score(score, family)
    reasons: list[str] = []
    if primary_distance <= STRONG_HUE_DEG:
        reasons.append(f"color accent; hue {primary_distance:.0f}deg from primary {primary_hex}")
    elif other_best_distance <= STRONG_HUE_DEG:
        reasons.append(f"situational accent; near support color {other_best_hex}, primary distance {primary_distance:.0f}deg")
    else:
        reasons.append(f"weak brand fit; nearest brand hue distance {min(primary_distance, other_best_distance):.0f}deg")
    if temp_note:
        reasons.append(temp_note)
    if saturation >= 45.0 and min(primary_distance, other_best_distance) > MODERATE_HUE_DEG:
        reasons.append("high-saturation off-brand hue penalty")
    return round(score, 2), tier, reasons


def resolve_bg_value(bg: str | Path) -> str | Path:
    if isinstance(bg, Path):
        return bg
    value = str(bg).strip()
    if HEX_RE.match(value):
        return normalize_hex(value)
    if value.startswith("file://"):
        return Path(value.removeprefix("file://"))
    return Path(value)


def background_profile(bg: str | Path, *, max_side: int = 420) -> dict[str, Any]:
    resolved = resolve_bg_value(bg)
    if isinstance(resolved, str):
        rgb = hex_to_rgb(resolved)
        hsl = rgb_to_hsl_dict(rgb)
        lightness = hsl["l"]
        return {
            "source": "hex",
            "value": resolved,
            "mean_L": round(lightness, 2),
            "edge_L": round(lightness, 2),
            "full_mean_L": round(lightness, 2),
            "dominant_hue": round(hsl["h"], 2),
            "is_light": lightness >= 60.0,
        }

    path = resolved
    if not path.is_absolute():
        path = (repo_root() / path).resolve()
    with Image.open(path) as image:
        image = image.convert("RGBA")
        scale = min(1.0, float(max_side) / float(max(image.size)))
        if scale < 1.0:
            image = image.resize(
                (max(1, round(image.width * scale)), max(1, round(image.height * scale))),
                Image.Resampling.LANCZOS,
            )
        full_data = np.asarray(image, dtype=np.uint8)
        full_visible = full_data[:, :, 3] >= 8
        if not np.any(full_visible):
            raise ValueError(f"Background has no visible pixels: {path}")
        full_rgb = full_data[:, :, :3][full_visible]
        _, _, full_l_values = rgb_array_to_hsl(full_rgb)
        full_mean_l = float(full_l_values.mean())

        crop_w = max(1, round(image.width * 0.58))
        crop_h = max(1, round(image.height * 0.64))
        left = max(0, (image.width - crop_w) // 2)
        top = max(0, (image.height - crop_h) // 2)
        image = image.crop((left, top, left + crop_w, top + crop_h))
        data = np.asarray(image, dtype=np.uint8)
    visible = data[:, :, 3] >= 8
    if not np.any(visible):
        raise ValueError(f"Background has no visible pixels: {path}")
    rgb = data[:, :, :3][visible]
    hues, saturations, lightness_values = rgb_array_to_hsl(rgb)
    chroma = saturations >= 10.0
    dominant_hue = weighted_circular_hue(hues[chroma], saturations[chroma]) if np.any(chroma) else 0.0
    mean_l = float(lightness_values.mean())
    h, w = visible.shape
    edge_depth_x = max(1, round(w * 0.18))
    edge_depth_y = max(1, round(h * 0.14))
    edge_region = np.zeros_like(visible, dtype=bool)
    edge_region[:, :edge_depth_x] = True
    edge_region[:, max(0, w - edge_depth_x) :] = True
    edge_region[:edge_depth_y, :] = True
    edge_region[max(0, h - edge_depth_y) :, :] = True
    edge_visible = visible & edge_region
    if np.any(edge_visible):
        _, _, edge_l_values = rgb_array_to_hsl(data[:, :, :3][edge_visible])
        edge_l = float(edge_l_values.mean())
    else:
        edge_l = mean_l
    return {
        "source": "image",
        "value": str(path.resolve()),
        "mean_L": round(edge_l, 2),
        "edge_L": round(edge_l, 2),
        "center_mean_L": round(mean_l, 2),
        "full_mean_L": round(full_mean_l, 2),
        "dominant_hue": round(dominant_hue, 2),
        "is_light": edge_l >= 60.0,
    }


def silhouette_contrast(
    frame_body_lightness: float | dict[str, Any],
    background: str | Path | dict[str, Any],
    *,
    pass_delta: float = CONTRAST_WARN_DELTA,
) -> dict[str, Any]:
    if isinstance(frame_body_lightness, dict):
        frame_l = float(normalize_frame_color(frame_body_lightness)["body_lightness"])
    else:
        frame_l = float(frame_body_lightness)
    bg_profile = background if isinstance(background, dict) else background_profile(background)
    bg_l = float(bg_profile["mean_L"])
    delta = abs(frame_l - bg_l)
    value = round(min(100.0, delta), 2)
    if value < CONTRAST_FAIL_DELTA:
        verdict = "FAIL"
    elif value < CONTRAST_WARN_DELTA:
        verdict = "WARN"
    else:
        verdict = "PASS"
    return {
        "value": value,
        "ok": value >= pass_delta,
        "verdict": verdict,
        "hint": "bg sáng -> cần khung tối" if bg_l >= frame_l else "bg tối -> cần khung sáng",
        "fail_below": CONTRAST_FAIL_DELTA,
        "warn_below": CONTRAST_WARN_DELTA,
        "l_delta": round(delta, 2),
        "frame_body_lightness": round(frame_l, 2),
        "background_lightness": round(bg_l, 2),
    }


def frame_bg_contrast(
    frame_key: str,
    background: str | Path,
    *,
    registry: str | Path | dict[str, Any] | list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    rows = load_frame_registry(registry)
    target = frame_key.strip().lower()
    row = next((item for item in rows if str(item.get("key", "")).lower() == target), None)
    if row is None:
        raise KeyError(f"Frame key not found in registry: {frame_key}")
    frame = normalize_frame_color(row_frame_color(row))
    bg_prof = background_profile(background)
    contrast = silhouette_contrast(frame, bg_prof)
    return {
        "frame_key": str(row.get("key")),
        "background": bg_prof,
        "silhouette_contrast": contrast["value"],
        "contrast_verdict": contrast["verdict"],
        "ok": contrast["ok"],
        "hint": contrast["hint"],
        "frame_body_lightness": contrast["frame_body_lightness"],
        "representative_lightness": contrast["frame_body_lightness"],
        "background_lightness": contrast["background_lightness"],
        "fail_below": contrast["fail_below"],
        "warn_below": contrast["warn_below"],
    }


def load_frame_registry(registry: str | Path | dict[str, Any] | list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    if registry is None:
        registry = default_registry_path()
    if isinstance(registry, list):
        return [row for row in registry if str(row.get("key", "")) not in DEFAULT_SELECTOR_EXCLUDED_KEYS]
    if isinstance(registry, dict):
        items = registry.get("frames") or registry.get("items") or registry.get("registry")
        if isinstance(items, list):
            return [row for row in items if str(row.get("key", "")) not in DEFAULT_SELECTOR_EXCLUDED_KEYS]
        raise ValueError("Registry dict must contain frames/items/registry list")

    path = Path(registry)
    if not path.is_absolute():
        path = (repo_root() / path).resolve()
    if path.is_file():
        data = read_json(path)
        if isinstance(data, list):
            return [row for row in data if str(row.get("key", "")) not in DEFAULT_SELECTOR_EXCLUDED_KEYS]
        if isinstance(data, dict):
            items = data.get("frames") or data.get("items") or data.get("registry")
            if isinstance(items, list):
                return [row for row in items if str(row.get("key", "")) not in DEFAULT_SELECTOR_EXCLUDED_KEYS]
        raise ValueError(f"Unsupported frame registry structure: {path}")
    return load_registry_from_meta(path.parent if path.name.endswith(".json") else path)


def load_registry_from_meta(device_frames_root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    root = device_frames_root if device_frames_root.is_absolute() else (repo_root() / device_frames_root).resolve()
    for meta_path in sorted(root.glob("*/meta.json")):
        if meta_path.parent.name in DEFAULT_SELECTOR_EXCLUDED_KEYS:
            continue
        try:
            meta = read_json(meta_path)
        except Exception:
            continue
        frame_color = meta.get("frame_color")
        if isinstance(frame_color, dict):
            screen_bbox = meta.get("screen_bbox")
            screen_area = 0.0
            if isinstance(screen_bbox, list) and len(screen_bbox) == 4:
                try:
                    screen_area = float(screen_bbox[2]) * float(screen_bbox[3])
                except (TypeError, ValueError):
                    screen_area = 0.0
            device_model, color_name = split_device_model_color(meta_path.parent.name)
            rows.append(
                {
                    "key": meta_path.parent.name,
                    "device_model": device_model,
                    "color_name": color_name,
                    "device_name": meta.get("device_name"),
                    "frame_size": meta.get("frame_size"),
                    "screen_bbox": screen_bbox,
                    "screen_area": screen_area,
                    "frame_color": frame_color,
                    **frame_color,
                }
            )
    if not rows:
        raise FileNotFoundError(f"No frame registry or meta frame_color blocks found under: {root}")
    return rows


def tier_allowed(tier: str, allow_tier_max: str) -> bool:
    return TIER_ORDER.get(tier, 99) <= TIER_ORDER.get(allow_tier_max, 2)


def prefer_matches(row: dict[str, Any], prefer: str | None) -> bool:
    if not prefer:
        return False
    value = prefer.strip().lower()
    if not value:
        return False
    if value == str(row.get("key", "")).lower():
        return True
    if HEX_RE.match(value):
        return normalize_hex(value) == normalize_hex(str(row.get("hex", "#000000")))
    haystack = " ".join(
        str(row.get(key, ""))
        for key in ("key", "device_model", "color_name", "family", "color_family", "temperature", "tier")
    ).lower()
    return value in haystack


def split_device_model_color(key: str) -> tuple[str, str]:
    stem = key.removeprefix("apple_")
    for suffix in sorted(COLOR_SUFFIXES, key=len, reverse=True):
        marker = f"_{suffix}"
        if stem.endswith(marker):
            return stem[: -len(marker)], suffix
    return stem, "default"


def row_frame_color(row: dict[str, Any]) -> dict[str, Any]:
    frame_color = row.get("frame_color")
    return frame_color if isinstance(frame_color, dict) else row


def row_device_model(row: dict[str, Any]) -> str:
    value = row.get("device_model")
    if value:
        return str(value)
    return split_device_model_color(str(row.get("key", "")))[0]


def row_color_name(row: dict[str, Any]) -> str:
    value = row.get("color_name")
    if value:
        return str(value)
    return split_device_model_color(str(row.get("key", "")))[1]


def _screen_resolution_from_row(row: dict[str, Any]) -> tuple[float, float] | None:
    screen_bbox = row.get("screen_bbox")
    if not isinstance(screen_bbox, list) or len(screen_bbox) != 4:
        return None
    try:
        width = float(screen_bbox[2])
        height = float(screen_bbox[3])
    except (TypeError, ValueError):
        return None
    if width <= 0.0 or height <= 0.0:
        return None
    return width, height


def _orientation(width: float, height: float) -> str:
    if width > height:
        return "landscape"
    if height > width:
        return "portrait"
    return "square"


def _model_variant_rank(device_model: str) -> int:
    model = normalized_model_value(device_model)
    if "promax" in model or model in {"iphone69", "iphone6x9"}:
        return 50
    if "pro" in model:
        return 40
    if "plus" in model:
        return 30
    if "air" in model:
        return 20
    if "mini" in model:
        return 5
    return 10


def _model_generation_rank(device_model: str) -> int:
    model = normalized_model_value(device_model)
    numbers = [int(value) for value in re.findall(r"\d+", model)]
    plausible_generations = [value for value in numbers if 1 <= value <= 30]
    return max(plausible_generations, default=0)


def _deduped_model_screens(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, dict[tuple[int, int], dict[str, Any]]] = {}
    for index, row in enumerate(rows):
        device_model = row_device_model(row).strip()
        if not device_model:
            continue
        resolution = _screen_resolution_from_row(row)
        if resolution is None:
            continue
        screen_w, screen_h = resolution
        key = (round(screen_w), round(screen_h))
        by_resolution = grouped.setdefault(device_model, {})
        item = by_resolution.setdefault(
            key,
            {
                "device_model": device_model,
                "screen_w": screen_w,
                "screen_h": screen_h,
                "count": 0,
                "first_index": index,
                "representative_key": str(row.get("key") or ""),
            },
        )
        item["count"] += 1

    screens: list[dict[str, Any]] = []
    for device_model, by_resolution in grouped.items():
        chosen = sorted(
            by_resolution.values(),
            key=lambda item: (
                -int(item["count"]),
                -(float(item["screen_w"]) * float(item["screen_h"])),
                int(item["first_index"]),
            ),
        )[0]
        screens.append(chosen)
    return screens


def infer_device_model_from_image(
    image_path: str | Path | None,
    registry: str | Path | dict[str, Any] | list[dict[str, Any]] | None = None,
) -> str | None:
    """Infer the closest registry device_model from an app screenshot's native pixels."""
    if image_path is None:
        return None
    path = Path(image_path)
    if not path.is_absolute():
        path = (repo_root() / path).resolve()
    if not path.is_file():
        return None

    try:
        with Image.open(path) as image:
            image_w, image_h = image.size
    except Exception:
        return None
    if image_w <= 0 or image_h <= 0:
        return None

    image_orientation = _orientation(float(image_w), float(image_h))
    rows = load_frame_registry(registry)
    candidates: list[dict[str, Any]] = []
    image_ratio = float(image_w) / float(image_h)
    for screen in _deduped_model_screens(rows):
        screen_w = float(screen["screen_w"])
        screen_h = float(screen["screen_h"])
        if _orientation(screen_w, screen_h) != image_orientation:
            continue
        screen_ratio = screen_w / screen_h
        aspect_delta = abs(math.log(image_ratio / screen_ratio))
        if aspect_delta > MODEL_INFER_ASPECT_TOLERANCE:
            continue
        resolution_delta = math.hypot(math.log(float(image_w) / screen_w), math.log(float(image_h) / screen_h))
        if resolution_delta > MODEL_INFER_RESOLUTION_TOLERANCE:
            continue
        device_model = str(screen["device_model"])
        candidates.append(
            {
                **screen,
                "aspect_delta": aspect_delta,
                "resolution_delta": resolution_delta,
                "variant_rank": _model_variant_rank(device_model),
                "generation_rank": _model_generation_rank(device_model),
            }
        )

    if not candidates:
        return None

    candidates.sort(
        key=lambda item: (
            float(item["resolution_delta"]),
            float(item["aspect_delta"]),
            -int(item["variant_rank"]),
            -int(item["generation_rank"]),
            str(item["device_model"]),
        )
    )
    return str(candidates[0]["device_model"])


def _largest_connected_component(mask: np.ndarray) -> int:
    if mask.size == 0 or not bool(np.any(mask)):
        return 0
    height, width = mask.shape
    visited = np.zeros(mask.shape, dtype=bool)
    best = 0
    for start_y in range(height):
        for start_x in range(width):
            if not bool(mask[start_y, start_x]) or bool(visited[start_y, start_x]):
                continue
            stack = [(start_y, start_x)]
            visited[start_y, start_x] = True
            size = 0
            while stack:
                y, x = stack.pop()
                size += 1
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny = y + dy
                    nx = x + dx
                    if (
                        0 <= ny < height
                        and 0 <= nx < width
                        and bool(mask[ny, nx])
                        and not bool(visited[ny, nx])
                    ):
                        visited[ny, nx] = True
                        stack.append((ny, nx))
            best = max(best, size)
    return best


def _corner_grid(
    corner: str,
    screen_w: float,
    screen_h: float,
    radius_x: float,
    radius_y: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if corner == "tl":
        x0, x1, y0, y1, cx, cy = 0.0, radius_x, 0.0, radius_y, radius_x, radius_y
    elif corner == "tr":
        x0, x1, y0, y1, cx, cy = screen_w - radius_x, screen_w, 0.0, radius_y, screen_w - radius_x, radius_y
    elif corner == "bl":
        x0, x1, y0, y1, cx, cy = 0.0, radius_x, screen_h - radius_y, screen_h, radius_x, screen_h - radius_y
    elif corner == "br":
        x0, x1, y0, y1, cx, cy = (
            screen_w - radius_x,
            screen_w,
            screen_h - radius_y,
            screen_h,
            screen_w - radius_x,
            screen_h - radius_y,
        )
    else:
        raise ValueError(f"Unknown corner: {corner}")

    xi0 = max(0, int(math.floor(x0)))
    yi0 = max(0, int(math.floor(y0)))
    xi1 = min(int(math.ceil(screen_w)), int(math.ceil(x1)))
    yi1 = min(int(math.ceil(screen_h)), int(math.ceil(y1)))
    xs = np.arange(xi0, xi1, dtype=np.float32) + 0.5
    ys = np.arange(yi0, yi1, dtype=np.float32) + 0.5
    xx, yy = np.meshgrid(xs, ys)
    clipped = ((xx - float(cx)) / radius_x) ** 2 + ((yy - float(cy)) / radius_y) ** 2 > 1.0
    return xx, yy, clipped


def detect_corner_content(
    app_image_path: str | Path,
    screen_bbox: list[Any] | tuple[Any, Any, Any, Any],
    screen_radius_x_px: float,
    screen_radius_y_px: float,
) -> list[str]:
    """Return rounded-screen corners where object-fit mapped app pixels would be clipped."""
    if not isinstance(screen_bbox, (list, tuple)) or len(screen_bbox) != 4:
        raise ValueError("screen_bbox must be [x, y, w, h]")
    try:
        screen_w = float(screen_bbox[2])
        screen_h = float(screen_bbox[3])
        radius_x = float(screen_radius_x_px)
        radius_y = float(screen_radius_y_px)
    except (TypeError, ValueError) as exc:
        raise ValueError("screen_bbox and radii must be numeric") from exc
    if screen_w <= 0.0 or screen_h <= 0.0 or radius_x <= 0.0 or radius_y <= 0.0:
        return []

    path = Path(app_image_path)
    if not path.is_absolute():
        path = (repo_root() / path).resolve()
    with Image.open(path) as image:
        rgb_image = np.asarray(image.convert("RGB"), dtype=np.float32)
    image_h, image_w = rgb_image.shape[:2]
    if image_w <= 0 or image_h <= 0:
        return []

    screen_scale = min(1.0, CORNER_CONTENT_MAX_SCREEN_SIDE / max(screen_w, screen_h))
    screen_w *= screen_scale
    screen_h *= screen_scale
    radius_x = min(radius_x * screen_scale, screen_w / 2.0)
    radius_y = min(radius_y * screen_scale, screen_h / 2.0)
    if radius_x < 1.0 or radius_y < 1.0:
        return []

    object_scale = max(screen_w / float(image_w), screen_h / float(image_h))
    rendered_w = float(image_w) * object_scale
    offset_x = (screen_w - rendered_w) / 2.0

    flagged: list[str] = []
    for corner in ("tl", "tr", "bl", "br"):
        xx, yy, clipped = _corner_grid(corner, screen_w, screen_h, radius_x, radius_y)
        if clipped.size == 0:
            continue
        source_x = (xx - offset_x) / object_scale
        source_y = yy / object_scale
        valid = (source_x >= 0.0) & (source_x < image_w) & (source_y >= 0.0) & (source_y < image_h)
        zone = valid & clipped
        zone_count = int(np.count_nonzero(zone))
        if zone_count == 0:
            continue

        ix = np.clip(np.floor(source_x).astype(np.int32), 0, image_w - 1)
        iy = np.clip(np.floor(source_y).astype(np.int32), 0, image_h - 1)
        sampled = rgb_image[iy, ix]
        rect_pixels = sampled[valid]
        if rect_pixels.size == 0:
            continue
        background = np.median(rect_pixels, axis=0)
        color_distance = np.linalg.norm(sampled - background, axis=2)
        luma = (0.299 * sampled[:, :, 0]) + (0.587 * sampled[:, :, 1]) + (0.114 * sampled[:, :, 2])
        padded_luma = np.pad(luma, 1, mode="edge")
        local_contrast = np.maximum.reduce(
            [
                np.abs(luma - padded_luma[1:-1, :-2]),
                np.abs(luma - padded_luma[1:-1, 2:]),
                np.abs(luma - padded_luma[:-2, 1:-1]),
                np.abs(luma - padded_luma[2:, 1:-1]),
            ]
        )
        ink = (
            zone
            & (color_distance > CORNER_CONTENT_COLOR_DISTANCE_MIN)
            & (local_contrast > CORNER_CONTENT_LOCAL_CONTRAST_MIN)
        )

        # iOS/Android status indicators often sit in the top physical corner but are not app UI/content.
        if corner in {"tl", "tr"} and bool(np.any(ink)):
            if float(np.max(source_y[ink])) <= float(image_h) * CORNER_CONTENT_TOP_STATUS_FRACTION:
                ink = np.zeros(ink.shape, dtype=bool)

        ink_count = int(np.count_nonzero(ink))
        if ink_count == 0:
            continue
        ink_fraction = ink_count / float(zone_count)
        component_fraction = _largest_connected_component(ink) / float(zone_count)
        if (
            ink_fraction >= CORNER_CONTENT_INK_FRACTION_MIN
            and component_fraction >= CORNER_CONTENT_COMPONENT_FRACTION_MIN
        ):
            flagged.append(corner)

    return flagged


def normalized_model_value(value: str) -> str:
    return value.lower().replace("-", "").replace("_", "").replace(".", "")


def model_matches_filter(key: str, row: dict[str, Any], device_model: str | None) -> bool:
    if not device_model:
        return True
    compact_key = normalized_model_value(key)
    compact_row_model = normalized_model_value(row_device_model(row))
    model = normalized_model_value(device_model)
    if model == compact_key or model == compact_row_model:
        return True
    if model in {"phone", "iphone"}:
        return "iphone" in compact_key
    if model in {"promax", "iphonepromax", "iphone69", "iphone60", "iphone6x9"}:
        return "promax" in compact_key or "iphone69" in compact_key
    if model in {"ipad13", "tablet10", "ipadpro13"}:
        return "ipadpro13" in compact_key
    if model in {"ipad11", "tablet7", "ipadpro11"}:
        return "ipadpro11" in compact_key
    if model in {"ipad", "tablet"}:
        return "ipad" in compact_key
    return False


def device_model_fit(key: str, device_model: str | None) -> int:
    if not device_model:
        return 0
    key_l = key.lower()
    model = device_model.lower().replace("-", "").replace("_", "")
    compact_key = key_l.replace("-", "").replace("_", "")
    score = 0
    if model and model in compact_key:
        score += 40
    if model in {"iphone69", "iphone6.9", "iphonepromax", "promax", "phone"}:
        if "promax" in compact_key or "iphone69" in compact_key:
            score += 35
        elif "iphone17pro" in compact_key:
            score += 22
        elif "iphone17" in compact_key or "iphoneair" in compact_key:
            score += 12
    if model in {"ipad13", "tablet10", "ipadpro13"}:
        if "ipadpro13" in compact_key:
            score += 35
        elif "ipadpro" in compact_key:
            score += 18
    if model in {"ipad11", "tablet7", "ipadpro11"}:
        if "ipadpro11" in compact_key:
            score += 35
        elif "ipad" in compact_key:
            score += 12
    return score


def screen_area_rank(row: dict[str, Any]) -> float:
    try:
        return float(row.get("screen_area") or 0.0)
    except (TypeError, ValueError):
        pass
    screen_bbox = row.get("screen_bbox")
    if isinstance(screen_bbox, list) and len(screen_bbox) == 4:
        try:
            return float(screen_bbox[2]) * float(screen_bbox[3])
        except (TypeError, ValueError):
            return 0.0
    frame_size = row.get("frame_size")
    if isinstance(frame_size, list) and len(frame_size) == 2:
        try:
            return float(frame_size[0]) * float(frame_size[1])
        except (TypeError, ValueError):
            return 0.0
    return 0.0


def newness_rank(key: str) -> int:
    key_l = key.lower()
    if "iphone69" in key_l:
        return 33
    if "17" in key_l:
        return 32
    if "air" in key_l:
        return 30
    if "16" in key_l:
        return 25
    if "m4" in key_l:
        return 24
    return 0


def allow_color_to_tier(allow_color: str | None, allow_tier_max: str | None = None) -> str:
    if allow_tier_max:
        tier = allow_tier_max.upper()
        if tier not in TIER_ORDER:
            raise ValueError(f"allow_tier_max must be one of {', '.join(TIER_ORDER)}")
        return tier
    policy = (allow_color or "onbrand").strip().lower()
    if policy == "onbrand":
        return "T2"
    if policy == "any":
        return "T4"
    if policy == "neutral":
        return "T1"
    raise ValueError("allow_color must be one of: onbrand, any, neutral")


def preference_wants_color(prefer: str | None) -> bool:
    if not prefer:
        return False
    value = prefer.strip().lower()
    if not value:
        return False
    return value not in {"neutral", "black", "white", "silver", "spacegray", "space_gray"}


def bg_direction_preference(frame_lightness: float, background_lightness: float) -> int:
    if background_lightness >= 60.0:
        return 1 if frame_lightness <= 42.0 else 0
    if background_lightness <= 40.0:
        return 1 if frame_lightness >= 55.0 else 0
    return 1 if abs(frame_lightness - background_lightness) >= CONTRAST_WARN_DELTA else 0


def human_frame_label(row: dict[str, Any]) -> str:
    color = str(row.get("color_name") or "").strip()
    if color and color != "default":
        words = re.sub(r"([a-z])([A-Z])", r"\1 \2", color)
        words = words.replace("_", " ").replace("-", " ")
        words = re.sub(r"(?i)spaceblack", "Space Black", words)
        words = re.sub(r"(?i)spacegray", "Space Gray", words)
        words = re.sub(r"(?i)cloudwhite", "Cloud White", words)
        words = re.sub(r"(?i)lightgold", "Light Gold", words)
        words = re.sub(r"(?i)deepblue", "Deep Blue", words)
        words = re.sub(r"(?i)mistblue", "Mist Blue", words)
        words = re.sub(r"(?i)skyblue", "Sky Blue", words)
        words = re.sub(r"(?i)cosmicorange", "Cosmic Orange", words)
        return " ".join(part.capitalize() if part.islower() else part for part in words.split())
    name = str(row.get("device_name") or row.get("key") or "").strip()
    return name or str(row.get("key"))


def vietnamese_selection_reason(chosen: dict[str, Any], bg_prof: dict[str, Any], *, preferred: bool = False) -> str:
    bg_l = float(bg_prof["mean_L"])
    frame_l = float(chosen["body_lightness"])
    bg_word = "sáng" if bg_l >= 60.0 else ("tối" if bg_l <= 40.0 else "trung tính")
    frame_word = "khung tối" if frame_l < bg_l else "khung sáng"
    family = str(chosen["family"])
    if family == "neutral":
        brand_text = "on-brand neutral"
    elif chosen["brand_fit_tier"] == "T2":
        brand_text = f"accent {family} on-brand"
    else:
        brand_text = f"{chosen['brand_fit_tier']} situational"
    prefix = "ưu tiên override" if preferred else "chọn"
    return (
        f"nền {bg_word} L={bg_l:.1f} -> {prefix} {human_frame_label(chosen)} "
        f"({frame_word}, {brand_text}, tương phản {chosen['contrast_verdict']})"
    )


def select_device_frame(
    background: str | Path,
    brand: Any,
    *,
    device_model: str | None = None,
    allow_tier: str = "T2",
    allow_warm: bool = False,
    prefer: str | None = None,
    registry: str | Path | dict[str, Any] | list[dict[str, Any]] | None = None,
    allow_color: str | None = None,
    allow_tier_max: str | None = None,
) -> dict[str, Any]:
    if allow_tier_max is not None or allow_color is not None:
        tier_limit = allow_color_to_tier(allow_color or "onbrand", allow_tier_max)
    else:
        tier_limit = (allow_tier or "T2").upper()
        if tier_limit not in TIER_ORDER:
            raise ValueError(f"allow_tier must be one of {', '.join(TIER_ORDER)}")
    if allow_warm and TIER_ORDER[tier_limit] < TIER_ORDER["T4"]:
        tier_limit = "T4"

    palette = normalize_brand_palette(brand)
    bg_prof = background_profile(background)
    all_rows = load_frame_registry(registry)
    rows = all_rows
    if device_model:
        matching_rows = [row for row in all_rows if model_matches_filter(str(row.get("key", "")), row, device_model)]
        if matching_rows:
            rows = matching_rows
    if not rows:
        raise ValueError("No device frames available in registry")

    preferred_available = bool(prefer) and any(
        prefer_matches({**row, **normalize_frame_color(row_frame_color(row))}, prefer) for row in rows
    )
    ranked: list[dict[str, Any]] = []

    for row in rows:
        frame = normalize_frame_color(row_frame_color(row))
        brand_score, tier, brand_reasons = brand_fit_score(frame, palette)
        contrast_info = silhouette_contrast(frame, bg_prof)
        contrast = float(contrast_info["value"])
        enriched = {
            **row,
            **frame,
            "tier": tier,
            "brand_fit_tier": tier,
            "device_model": row_device_model(row),
            "color_name": row_color_name(row),
        }
        preferred = prefer_matches(enriched, prefer)
        tier_ok = tier_allowed(tier, tier_limit)
        contrast_ok = bool(contrast_info["ok"])
        override_eligible = bool(preferred_available and preferred and contrast_ok)
        eligible = (tier_ok and contrast_ok) or override_eligible
        combined = (brand_score * WEIGHT_BRAND) + (contrast * WEIGHT_CONTRAST)
        if preferred:
            combined += PREFER_BOOST
        if preference_wants_color(prefer) and preferred and frame["family"] != "neutral":
            combined += PREFER_BOOST
        combined = min(100.0, combined)
        neutral_preference = 1 if frame["family"] == "neutral" and not preference_wants_color(prefer) else 0
        direction_preference = bg_direction_preference(float(frame["body_lightness"]), float(bg_prof["mean_L"]))
        if eligible:
            dropped_reason = None
        elif not tier_ok:
            dropped_reason = f"tier {tier} exceeds allow_tier {tier_limit}"
        else:
            dropped_reason = f"contrast {contrast:.1f} is {contrast_info['verdict']} (< {CONTRAST_WARN_DELTA:.0f} PASS floor)"

        ranked.append(
            {
                "key": str(row.get("key")),
                "device_model": row_device_model(row),
                "color_name": row_color_name(row),
                "score": round(combined, 2),
                "brand_fit_score": round(float(brand_score), 2),
                "brand_fit": round(float(brand_score), 2),
                "brand_fit_tier": tier,
                "tier": tier,
                "on_brand_bool": tier in {"T1", "T2"},
                "silhouette_contrast": contrast,
                "contrast": contrast,
                "contrast_verdict": str(contrast_info["verdict"]),
                "contrast_ok": contrast_ok,
                "l_delta": contrast_info["l_delta"],
                "hex": frame["hex"],
                "family": frame["family"],
                "color_family": frame["color_family"],
                "temperature": frame["temperature"],
                "h": round(float(frame["h"]), 2),
                "s": round(float(frame["s"]), 2),
                "l": round(float(frame["l"]), 2),
                "body_lightness": round(float(frame["body_lightness"]), 2),
                "l_median": round(float(frame["body_lightness"]), 2),
                "representative_lightness": round(float(frame["body_lightness"]), 2),
                "background_lightness": bg_prof["mean_L"],
                "device_model_fit": device_model_fit(str(row.get("key")), device_model),
                "neutral_preference": neutral_preference,
                "direction_preference": direction_preference,
                "preferred": preferred,
                "newness_rank": newness_rank(str(row.get("key"))),
                "screen_area": screen_area_rank(row),
                "tier_ok": tier_ok,
                "eligible": eligible,
                "dropped_reason": dropped_reason,
                "reasons": brand_reasons,
                "reason": "; ".join(brand_reasons),
            }
        )

    ranked.sort(
        key=lambda item: (
            -int(bool(item["eligible"])),
            -int(bool(item["preferred"] and preferred_available)),
            -int(bool(item["contrast_ok"])),
            -float(item["brand_fit_score"]),
            -int(item["neutral_preference"]),
            -int(item["direction_preference"]),
            -int(item["device_model_fit"]),
            -int(item["newness_rank"]),
            -float(item["silhouette_contrast"]),
            -float(item["screen_area"]),
            str(item["key"]),
        )
    )

    warnings: list[str] = []
    if preferred_available:
        preferred_rows = [row for row in ranked if row["preferred"]]
        passing_preferred = [row for row in preferred_rows if row["contrast_ok"]]
        chosen = passing_preferred[0] if passing_preferred else ranked[0]
        reasons = [vietnamese_selection_reason(chosen, bg_prof, preferred=chosen["preferred"]), *chosen["reasons"]]
        needs_rim_shadow = not bool(chosen["contrast_ok"])
        if chosen["preferred"] and chosen["brand_fit_tier"] in {"T3", "T4"}:
            warnings.append(
                f"preferred frame is {chosen['brand_fit_tier']}; designer override respected but not an auto-default"
            )
        if preferred_rows and not passing_preferred:
            warnings.append("preferred frame did not pass silhouette contrast; selector used the best passing/default candidate")
    else:
        eligible_rows = [row for row in ranked if row["eligible"] and row["tier_ok"] and row["contrast_ok"]]
        if eligible_rows:
            chosen = eligible_rows[0]
            reasons = [
                vietnamese_selection_reason(chosen, bg_prof),
                *chosen["reasons"],
            ]
            needs_rim_shadow = False
        else:
            relaxed = sorted(
                ranked,
                key=lambda item: (
                    -int(item["family"] == "neutral"),
                    -float(item["silhouette_contrast"]),
                    -float(item["brand_fit_score"]),
                    -int(item["device_model_fit"]),
                    -int(item["newness_rank"]),
                    str(item["key"]),
                ),
            )
            chosen = relaxed[0]
            reasons = [
                vietnamese_selection_reason(chosen, bg_prof),
                "needs rim/shadow because no allowed candidate passed the silhouette threshold",
            ]
            needs_rim_shadow = True

    ranked_alternatives = [
        {
            "key": row["key"],
            "device_model": row["device_model"],
            "color_name": row["color_name"],
            "brand_fit_score": row["brand_fit_score"],
            "tier": row["brand_fit_tier"],
            "contrast": row["silhouette_contrast"],
            "contrast_verdict": row["contrast_verdict"],
            "family": row["family"],
            "temperature": row["temperature"],
            "eligible": row["eligible"],
            "dropped_reason": row["dropped_reason"],
        }
        for row in ranked
        if row["key"] != chosen["key"]
    ][:3]
    contrast_payload = {
        "silhouette_contrast": chosen["silhouette_contrast"],
        "verdict": chosen["contrast_verdict"],
        "hint": silhouette_contrast(chosen, bg_prof)["hint"],
        "frame_body_lightness": chosen["body_lightness"],
        "representative_lightness": chosen["body_lightness"],
        "background_lightness": chosen["background_lightness"],
        "fail_below": CONTRAST_FAIL_DELTA,
        "warn_below": CONTRAST_WARN_DELTA,
    }
    scores = {
        "combined": chosen["score"],
        "brand_fit": chosen["brand_fit_score"],
        "silhouette_contrast": chosen["silhouette_contrast"],
        "contrast_ok": chosen["contrast_ok"],
        "tier": chosen["brand_fit_tier"],
        "representative_lightness": chosen["body_lightness"],
        "body_lightness": chosen["body_lightness"],
        "background_lightness": bg_prof["mean_L"],
    }

    return {
        "chosen_key": chosen["key"],
        "key": chosen["key"],
        "device_model": chosen["device_model"],
        "color_name": chosen["color_name"],
        "brand_fit_score": chosen["brand_fit_score"],
        "brand_fit_tier": chosen["brand_fit_tier"],
        "tier": chosen["brand_fit_tier"],
        "on_brand_bool": chosen["on_brand_bool"],
        "contrast": contrast_payload,
        "contrast_verdict": chosen["contrast_verdict"],
        "needs_rim_shadow": needs_rim_shadow,
        "reason": "; ".join(reasons),
        "reasons": reasons,
        "warnings": warnings,
        "ranked_alternatives": ranked_alternatives,
        "scores": scores,
        "alternatives": ranked_alternatives,
        "background_profile": bg_prof,
        "allow_tier": tier_limit,
        "allow_tier_max": tier_limit,
        "device_model_preference": device_model,
        "ranked": ranked,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Select an ASO device frame color from brand + background.")
    parser.add_argument("--bg", required=True, help="Background image path or #RRGGBB hex.")
    parser.add_argument(
        "--device-model",
        "--model",
        dest="device_model",
        help="Prefer physical model variants, e.g. iphone17promax, iphone69, ipadpro13m4.",
    )
    parser.add_argument(
        "--allow-tier",
        default="T2",
        choices=sorted(TIER_ORDER),
        help="Max tier allowed automatically. Default T2 = neutral + on-brand chromatic.",
    )
    parser.add_argument(
        "--allow-color",
        choices=["neutral", "onbrand", "any"],
        help="Backward-compatible policy alias: neutral=T1, onbrand=T2, any=T4.",
    )
    parser.add_argument(
        "--allow-warm",
        action="store_true",
        help="Allow T3/T4 situational and warm frames in automatic selection.",
    )
    parser.add_argument("--prefer", help="Manual preference: frame key, family, temperature, or #hex.")
    # default=None chứ KHÔNG gọi bộ giải ngay tại đây: argparse dựng default lúc build parser,
    # nên gọi sớm sẽ làm `--help` chết khi chưa khai sản phẩm. load_frame_registry() tự giải.
    parser.add_argument("--registry", type=Path, default=None)
    parser.add_argument("--brand-json", type=Path, help="Resolved brand.json path.")
    parser.add_argument(
        "--brand-pack",
        type=Path,
        default=product_info_dir(),
        help="Brand pack directory containing brand-guideline.md.",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON output. Kept for CLI clarity; JSON is default.")
    return parser.parse_args()


def main() -> int:
    configure_stdout()
    args = parse_args()
    palette = load_brand_palette(brand_pack=args.brand_pack, brand_json=args.brand_json)
    result = select_device_frame(
        args.bg,
        palette,
        device_model=args.device_model,
        allow_tier=args.allow_tier,
        allow_warm=args.allow_warm,
        allow_color=args.allow_color,
        prefer=args.prefer,
        registry=args.registry,
    )
    print_json(
        {
            "chosen_key": result["chosen_key"],
            "device_model": result["device_model"],
            "color_name": result["color_name"],
            "brand_fit_score": result["brand_fit_score"],
            "tier": result["tier"],
            "on_brand_bool": result["on_brand_bool"],
            "contrast": result["contrast"],
            "contrast_verdict": result["contrast_verdict"],
            "needs_rim_shadow": result["needs_rim_shadow"],
            "reason": result["reason"],
            "warnings": result["warnings"],
            "ranked_alternatives": result["ranked_alternatives"],
            "background_profile": result["background_profile"],
            "allow_tier": result["allow_tier"],
        }
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
