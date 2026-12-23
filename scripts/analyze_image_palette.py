from __future__ import annotations

import argparse
import colorsys
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image


HEX_RE = re.compile(r"^#?[0-9a-fA-F]{6}$")
ANY_HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6})")


def configure_stdout() -> None:
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except AttributeError:
            os.environ.setdefault("PYTHONIOENCODING", "utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Quantify image palette quality from pixels."
    )
    parser.add_argument("--image", type=Path, help="PNG/JPG/WEBP image")
    parser.add_argument("--brand-json", type=Path, help="Optional brand JSON with hex palette")
    parser.add_argument(
        "--brand-hex",
        nargs="*",
        default=[],
        help="Optional brand hex colors when --brand-json is not provided",
    )
    parser.add_argument("--out", type=Path, help="Optional JSON output path")
    parser.add_argument("--k", type=int, default=6, help="K-means cluster count")
    parser.add_argument(
        "--max-side",
        type=int,
        default=200,
        help="Downsample long edge to this size before clustering",
    )
    parser.add_argument(
        "--context",
        choices=("creative", "plate"),
        default="creative",
        help="Evaluation unit: completed creative or raw art plate/background",
    )
    parser.add_argument(
        "--garish-max",
        type=float,
        default=90.0,
        help="Flag garish when high-saturation area exceeds this percent",
    )
    parser.add_argument(
        "--lightness-range-min",
        type=float,
        default=12.0,
        help="Flag flat tone when dominant-cluster L* max-min is below this value",
    )
    parser.add_argument(
        "--print-schema",
        action="store_true",
        help="Print output JSON schema/field meanings and exit",
    )
    return parser.parse_args()


def normalize_hex(value: str) -> str:
    raw = value.strip()
    if not HEX_RE.match(raw):
        raise ValueError(f"Invalid hex color: {value}")
    raw = raw.lstrip("#").upper()
    return f"#{raw}"


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    raw = normalize_hex(value).lstrip("#")
    return tuple(int(raw[index : index + 2], 16) for index in (0, 2, 4))


def rgb_to_hex(rgb: np.ndarray | tuple[int, int, int]) -> str:
    channels = [int(round(float(channel))) for channel in rgb]
    channels = [min(255, max(0, channel)) for channel in channels]
    return "#" + "".join(f"{channel:02X}" for channel in channels)


def rgb_to_hsv_dict(rgb: tuple[int, int, int] | np.ndarray) -> dict[str, float]:
    r, g, b = [float(channel) / 255.0 for channel in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return {"h": round(h * 360.0, 2), "s": round(s, 4), "v": round(v, 4)}


def srgb_channel_to_linear(value: float) -> float:
    value = value / 255.0
    if value <= 0.04045:
        return value / 12.92
    return ((value + 0.055) / 1.055) ** 2.4


def rgb_to_xyz(rgb: tuple[int, int, int] | np.ndarray) -> tuple[float, float, float]:
    r, g, b = [srgb_channel_to_linear(float(channel)) for channel in rgb]
    x = r * 0.4124564 + g * 0.3575761 + b * 0.1804375
    y = r * 0.2126729 + g * 0.7151522 + b * 0.0721750
    z = r * 0.0193339 + g * 0.1191920 + b * 0.9503041
    return x * 100.0, y * 100.0, z * 100.0


def xyz_to_lab(xyz: tuple[float, float, float]) -> tuple[float, float, float]:
    x, y, z = xyz
    xn, yn, zn = 95.047, 100.0, 108.883

    def pivot(value: float) -> float:
        if value > 0.008856:
            return value ** (1.0 / 3.0)
        return (7.787 * value) + (16.0 / 116.0)

    fx = pivot(x / xn)
    fy = pivot(y / yn)
    fz = pivot(z / zn)
    return (116.0 * fy) - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz)


def rgb_to_lab(rgb: tuple[int, int, int] | np.ndarray) -> tuple[float, float, float]:
    return xyz_to_lab(rgb_to_xyz(rgb))


def ciede2000(
    lab1: tuple[float, float, float], lab2: tuple[float, float, float]
) -> float:
    l1, a1, b1 = lab1
    l2, a2, b2 = lab2
    k_l = k_c = k_h = 1.0

    c1 = math.hypot(a1, b1)
    c2 = math.hypot(a2, b2)
    c_bar = (c1 + c2) / 2.0
    c_bar7 = c_bar**7
    g = 0.5 * (1.0 - math.sqrt(c_bar7 / (c_bar7 + 25.0**7))) if c_bar else 0.0
    a1_prime = (1.0 + g) * a1
    a2_prime = (1.0 + g) * a2
    c1_prime = math.hypot(a1_prime, b1)
    c2_prime = math.hypot(a2_prime, b2)

    def hue_angle(a_prime: float, b_value: float) -> float:
        if a_prime == 0.0 and b_value == 0.0:
            return 0.0
        angle = math.degrees(math.atan2(b_value, a_prime))
        return angle + 360.0 if angle < 0.0 else angle

    h1_prime = hue_angle(a1_prime, b1)
    h2_prime = hue_angle(a2_prime, b2)
    delta_l_prime = l2 - l1
    delta_c_prime = c2_prime - c1_prime

    if c1_prime * c2_prime == 0.0:
        delta_h_prime = 0.0
    else:
        hue_diff = h2_prime - h1_prime
        if abs(hue_diff) <= 180.0:
            delta_h_prime = hue_diff
        elif hue_diff > 180.0:
            delta_h_prime = hue_diff - 360.0
        else:
            delta_h_prime = hue_diff + 360.0
    delta_h_term = 2.0 * math.sqrt(c1_prime * c2_prime) * math.sin(
        math.radians(delta_h_prime / 2.0)
    )

    l_bar_prime = (l1 + l2) / 2.0
    c_bar_prime = (c1_prime + c2_prime) / 2.0
    if c1_prime * c2_prime == 0.0:
        h_bar_prime = h1_prime + h2_prime
    else:
        hue_sum = h1_prime + h2_prime
        if abs(h1_prime - h2_prime) <= 180.0:
            h_bar_prime = hue_sum / 2.0
        elif hue_sum < 360.0:
            h_bar_prime = (hue_sum + 360.0) / 2.0
        else:
            h_bar_prime = (hue_sum - 360.0) / 2.0

    t = (
        1.0
        - 0.17 * math.cos(math.radians(h_bar_prime - 30.0))
        + 0.24 * math.cos(math.radians(2.0 * h_bar_prime))
        + 0.32 * math.cos(math.radians(3.0 * h_bar_prime + 6.0))
        - 0.20 * math.cos(math.radians(4.0 * h_bar_prime - 63.0))
    )
    delta_theta = 30.0 * math.exp(-(((h_bar_prime - 275.0) / 25.0) ** 2))
    r_c = 2.0 * math.sqrt((c_bar_prime**7) / (c_bar_prime**7 + 25.0**7))
    s_l = 1.0 + (0.015 * ((l_bar_prime - 50.0) ** 2)) / math.sqrt(
        20.0 + ((l_bar_prime - 50.0) ** 2)
    )
    s_c = 1.0 + 0.045 * c_bar_prime
    s_h = 1.0 + 0.015 * c_bar_prime * t
    r_t = -math.sin(math.radians(2.0 * delta_theta)) * r_c
    value = math.sqrt(
        (delta_l_prime / (k_l * s_l)) ** 2
        + (delta_c_prime / (k_c * s_c)) ** 2
        + (delta_h_term / (k_h * s_h)) ** 2
        + r_t
        * (delta_c_prime / (k_c * s_c))
        * (delta_h_term / (k_h * s_h))
    )
    return value


def load_pixels(image_path: Path, max_side: int) -> np.ndarray:
    with Image.open(image_path) as image:
        image = image.convert("RGBA")
        width, height = image.size
        scale = min(1.0, float(max_side) / float(max(width, height)))
        if scale < 1.0:
            image = image.resize(
                (max(1, round(width * scale)), max(1, round(height * scale))),
                Image.Resampling.LANCZOS,
            )
        data = np.asarray(image, dtype=np.uint8)
    alpha = data[:, :, 3]
    visible = alpha >= 8
    if not np.any(visible):
        raise ValueError("Image has no visible pixels")
    return data[:, :, :3][visible].astype(np.float64)


def load_rgba_array(image_path: Path, max_side: int) -> np.ndarray:
    with Image.open(image_path) as image:
        image = image.convert("RGBA")
        width, height = image.size
        scale = min(1.0, float(max_side) / float(max(width, height)))
        if scale < 1.0:
            image = image.resize(
                (max(1, round(width * scale)), max(1, round(height * scale))),
                Image.Resampling.LANCZOS,
            )
        return np.asarray(image, dtype=np.uint8)


def center_region_metrics(image_path: Path, max_side: int) -> dict[str, Any]:
    data = load_rgba_array(image_path, max_side=max_side)
    height, width = data.shape[:2]
    x0 = int(width * 0.30)
    x1 = int(width * 0.70)
    y0 = int(height * 0.30)
    y1 = int(height * 0.70)
    center = data[y0:y1, x0:x1, :]
    if center.size == 0:
        return {"region": [x0, y0, x1, y1], "flags": {"center_dark_cluster": False}}
    visible = center[:, :, 3] >= 8
    if not np.any(visible):
        return {"region": [x0, y0, x1, y1], "flags": {"center_dark_cluster": False}}
    pixels = center[:, :, :3][visible].astype(np.float64)
    palette = kmeans_palette(pixels, k=min(4, max(1, pixels.shape[0])))
    dark_clusters: list[dict[str, Any]] = []
    for color in palette:
        lightness = rgb_to_lab(tuple(color["rgb"]))[0]
        is_dark_decor = (
            color["area_pct"] >= 3.0
            and lightness < 45.0
            and color["hsv"]["s"] >= 0.45
        )
        row = {
            "hex": color["hex"],
            "area_pct": color["area_pct"],
            "L": round(float(lightness), 2),
            "saturation": color["hsv"]["s"],
        }
        if is_dark_decor:
            dark_clusters.append(row)
    return {
        "method": "central 40% box, dark saturated cluster proxy",
        "region": [x0, y0, x1, y1],
        "palette": palette,
        "dark_clusters": dark_clusters,
        "thresholds": {"min_area_pct": 3.0, "max_L": 45.0, "min_saturation": 0.45},
        "flags": {"center_dark_cluster": bool(dark_clusters)},
    }


def kmeans_palette(pixels: np.ndarray, k: int, max_iter: int = 40) -> list[dict[str, Any]]:
    if pixels.shape[0] == 0:
        raise ValueError("No pixels to cluster")
    k = max(1, min(k, pixels.shape[0]))
    rng = np.random.default_rng(42)
    centers = [pixels[rng.integers(0, pixels.shape[0])]]
    while len(centers) < k:
        current = np.vstack(centers)
        distances = np.min(((pixels[:, None, :] - current[None, :, :]) ** 2).sum(axis=2), axis=1)
        total = distances.sum()
        if total <= 0:
            centers.append(pixels[rng.integers(0, pixels.shape[0])])
            continue
        centers.append(pixels[np.searchsorted(np.cumsum(distances / total), rng.random())])
    centers_array = np.vstack(centers)

    labels = np.zeros(pixels.shape[0], dtype=np.int32)
    for _ in range(max_iter):
        distances = ((pixels[:, None, :] - centers_array[None, :, :]) ** 2).sum(axis=2)
        next_labels = np.argmin(distances, axis=1)
        next_centers = centers_array.copy()
        for index in range(k):
            members = pixels[next_labels == index]
            if len(members):
                next_centers[index] = members.mean(axis=0)
            else:
                next_centers[index] = pixels[rng.integers(0, pixels.shape[0])]
        if np.array_equal(labels, next_labels) and np.allclose(centers_array, next_centers):
            centers_array = next_centers
            labels = next_labels
            break
        centers_array = next_centers
        labels = next_labels

    colors: list[dict[str, Any]] = []
    total_pixels = float(pixels.shape[0])
    for index in range(k):
        members = pixels[labels == index]
        if not len(members):
            continue
        rgb_array = centers_array[index]
        rgb_tuple = tuple(int(round(float(channel))) for channel in rgb_array)
        colors.append(
            {
                "hex": rgb_to_hex(rgb_tuple),
                "rgb": list(rgb_tuple),
                "hsv": rgb_to_hsv_dict(rgb_tuple),
                "area_pct": round((len(members) / total_pixels) * 100.0, 2),
            }
        )
    colors.sort(key=lambda item: item["area_pct"], reverse=True)
    return colors


def merge_same_hue_palette(
    palette: list[dict[str, Any]], hue_tolerance: float = 15.0
) -> list[dict[str, Any]]:
    groups: list[dict[str, Any]] = []
    for color in palette:
        hsv = color["hsv"]
        target_index: int | None = None
        for index, group in enumerate(groups):
            group_hsv = group["hsv"]
            both_chromatic = hsv["s"] >= 0.15 and group_hsv["s"] >= 0.15
            both_neutral = hsv["s"] < 0.15 and group_hsv["s"] < 0.15
            if (both_chromatic and hue_distance(hsv["h"], group_hsv["h"]) <= hue_tolerance) or both_neutral:
                target_index = index
                break
        if target_index is None:
            groups.append(
                {
                    "members": [color],
                    "area_pct": color["area_pct"],
                    "hsv": color["hsv"],
                    "rgb_weighted": np.array(color["rgb"], dtype=np.float64)
                    * color["area_pct"],
                }
            )
        else:
            group = groups[target_index]
            group["members"].append(color)
            group["area_pct"] += color["area_pct"]
            group["rgb_weighted"] += np.array(color["rgb"], dtype=np.float64) * color["area_pct"]
            group_rgb = group["rgb_weighted"] / max(float(group["area_pct"]), 0.0001)
            group["hsv"] = rgb_to_hsv_dict(tuple(int(round(float(channel))) for channel in group_rgb))

    merged: list[dict[str, Any]] = []
    for group in groups:
        area = float(group["area_pct"])
        rgb = group["rgb_weighted"] / max(area, 0.0001)
        rgb_tuple = tuple(int(round(float(channel))) for channel in rgb)
        merged.append(
            {
                "hex": rgb_to_hex(rgb_tuple),
                "rgb": list(rgb_tuple),
                "hsv": rgb_to_hsv_dict(rgb_tuple),
                "area_pct": round(area, 2),
                "source_cluster_hexes": [member["hex"] for member in group["members"]],
            }
        )
    merged.sort(key=lambda item: item["area_pct"], reverse=True)
    return merged


def collect_hex_values(value: Any) -> list[str]:
    found: list[str] = []
    if isinstance(value, str):
        if HEX_RE.match(value):
            found.append(normalize_hex(value))
        else:
            found.extend(normalize_hex(match) for match in ANY_HEX_RE.findall(value))
    elif isinstance(value, dict):
        for nested in value.values():
            found.extend(collect_hex_values(nested))
    elif isinstance(value, list):
        for nested in value:
            found.extend(collect_hex_values(nested))
    return found


def load_brand_palette(brand_json: Path | None, brand_hex: list[str]) -> list[str]:
    colors: list[str] = []
    if brand_json:
        with brand_json.open("r", encoding="utf-8-sig") as handle:
            data = json.load(handle)
        for key in ("colors", "key_colors", "palette", "styles"):
            if key in data:
                colors.extend(collect_hex_values(data[key]))
    colors.extend(normalize_hex(value) for value in brand_hex)
    deduped: list[str] = []
    for color in colors:
        if color not in deduped:
            deduped.append(color)
    return deduped


def is_gradient_shade_of_brand(color: dict[str, Any], brand_palette: list[str]) -> bool:
    hsv = color["hsv"]
    if hsv["s"] <= 0.18:
        return True
    for brand in brand_palette:
        brand_hsv = rgb_to_hsv_dict(hex_to_rgb(brand))
        if brand_hsv["s"] <= 0.18:
            continue
        if hue_distance(float(hsv["h"]), float(brand_hsv["h"])) <= 20.0:
            return True
    return False


def palette_fidelity(
    dominant_palette: list[dict[str, Any]], brand_palette: list[str]
) -> dict[str, Any] | None:
    if not brand_palette:
        return None
    brand_labs = {color: rgb_to_lab(hex_to_rgb(color)) for color in brand_palette}
    matches: list[dict[str, Any]] = []
    off_palette: list[dict[str, Any]] = []
    off_palette_area = 0.0
    for color in dominant_palette:
        lab = rgb_to_lab(tuple(color["rgb"]))
        nearest, delta = min(
            ((brand, ciede2000(lab, brand_lab)) for brand, brand_lab in brand_labs.items()),
            key=lambda item: item[1],
        )
        gradient_tolerated = delta > 5.0 and is_gradient_shade_of_brand(color, brand_palette)
        row = {
            "color_hex": color["hex"],
            "area_pct": color["area_pct"],
            "nearest_brand": nearest,
            "deltaE": round(delta, 2),
            "gradient_shade_tolerated": gradient_tolerated,
            "off_palette": delta > 5.0 and not gradient_tolerated,
        }
        matches.append(row)
        if row["off_palette"]:
            off_palette.append(row)
            off_palette_area += float(color["area_pct"])
    flagged = off_palette_area >= 10.0
    return {
        "brand_palette": brand_palette,
        "method": "CIEDE2000",
        "threshold_deltaE": 5.0,
        "flag_threshold_total_off_palette_area_pct": 10.0,
        "total_off_palette_area_pct": round(off_palette_area, 2),
        "matches": matches,
        "flags": {"off_palette": flagged},
        "off_palette_colors": off_palette if flagged else [],
        "off_palette_candidates": off_palette,
    }


def proportion_metrics(palette: list[dict[str, Any]]) -> dict[str, Any]:
    top = [item["area_pct"] for item in palette]
    dominant = top[0] if len(top) >= 1 else 0.0
    secondary = top[1] if len(top) >= 2 else 0.0
    accent = top[2] if len(top) >= 3 else 0.0
    accent_large = [item for item in palette[2:] if item["area_pct"] > 15.0]
    return {
        "source": "hue-merged dominant_palette",
        "dominant_pct": dominant,
        "secondary_pct": secondary,
        "accent_pct": accent,
        "top_colors": [item["hex"] for item in palette[:3]],
        "flags": {
            "no_clear_dominant": dominant < 45.0,
            "accent_too_large": bool(accent_large),
        },
        "accent_too_large_colors": [
            {"hex": item["hex"], "area_pct": item["area_pct"]} for item in accent_large
        ],
    }


def saturation_metrics(pixels: np.ndarray) -> dict[str, Any]:
    rgb = pixels / 255.0
    maxc = rgb.max(axis=1)
    minc = rgb.min(axis=1)
    saturation = np.zeros_like(maxc)
    np.divide(maxc - minc, maxc, out=saturation, where=maxc != 0.0)
    pct_high = float((saturation > 0.6).mean() * 100.0)
    return {
        "mean_s": round(float(saturation.mean()), 4),
        "pct_area_high_sat": round(pct_high, 2),
        "garish_index": round(pct_high, 2),
        "threshold_high_sat": 0.6,
    }


def lightness_metrics(palette: list[dict[str, Any]]) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    values: list[float] = []
    for color in palette:
        lab = rgb_to_lab(tuple(color["rgb"]))
        lightness = float(lab[0])
        values.append(lightness)
        rows.append(
            {
                "hex": color["hex"],
                "area_pct": color["area_pct"],
                "L": round(lightness, 2),
            }
        )
    lightness_range = (max(values) - min(values)) if values else 0.0
    return {
        "source": "dominant_palette CIE L*",
        "lightness_range": round(lightness_range, 2),
        "clusters": rows,
    }


def hue_distance(h1: float, h2: float) -> float:
    delta = abs(h1 - h2) % 360.0
    return min(delta, 360.0 - delta)


def accent_field_clashes(
    palette: list[dict[str, Any]],
    min_area_pct: float = 0.3,
    min_saturation: float = 0.7,
) -> dict[str, Any]:
    if not palette:
        return {
            "method": "Small-accent Itten simultaneous contrast against field color",
            "thresholds": {},
            "field_hex": None,
            "accent_clashes": [],
            "flags": {"accent_field_clash": False},
        }
    field = palette[0]
    field_hue = float(field["hsv"]["h"])
    clashes: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []
    for color in palette[1:]:
        distance = hue_distance(float(color["hsv"]["h"]), field_hue)
        row = {
            "accent_hex": color["hex"],
            "area_pct": color["area_pct"],
            "saturation": color["hsv"]["s"],
            "hue_distance_to_field": round(distance, 2),
            "field_hex": field["hex"],
        }
        if color["area_pct"] >= min_area_pct:
            candidates.append(row)
        if (
            color["area_pct"] >= min_area_pct
            and color["hsv"]["s"] > min_saturation
            and 150.0 <= distance <= 180.0
        ):
            clashes.append(row)
    return {
        "method": "Small-accent Itten simultaneous contrast against field color",
        "thresholds": {
            "min_area_pct": min_area_pct,
            "min_accent_saturation": min_saturation,
            "near_complement_hue_distance": [150, 210],
            "reported_distance_is_shortest_arc": True,
        },
        "field_hex": field["hex"],
        "field_area_pct": field["area_pct"],
        "accent_candidates": candidates,
        "accent_clashes": clashes,
        "flags": {"accent_field_clash": bool(clashes)},
    }


def dominant_pairs(palette: list[dict[str, Any]], min_area: float = 10.0) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    candidates = [item for item in palette if item["area_pct"] >= min_area]
    pairs: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for i, first in enumerate(candidates):
        for second in candidates[i + 1 :]:
            pairs.append((first, second))
    return pairs


def simultaneous_contrast(palette: list[dict[str, Any]]) -> dict[str, Any]:
    risks: list[dict[str, Any]] = []
    pairs_report: list[dict[str, Any]] = []
    for first, second in dominant_pairs(palette):
        distance = hue_distance(first["hsv"]["h"], second["hsv"]["h"])
        area_ratio = first["area_pct"] / second["area_pct"] if second["area_pct"] else 0.0
        balanced_area = 0.5 <= area_ratio <= 2.0
        both_high_sat = first["hsv"]["s"] > 0.6 and second["hsv"]["s"] > 0.6
        near_complement = 150.0 <= distance <= 180.0
        row = {
            "colors": [first["hex"], second["hex"]],
            "area_pct": [first["area_pct"], second["area_pct"]],
            "hue_distance": round(distance, 2),
            "area_ratio": round(area_ratio, 3),
            "both_high_sat": both_high_sat,
            "vibration_risk": near_complement and both_high_sat and balanced_area,
        }
        pairs_report.append(row)
        if row["vibration_risk"]:
            risks.append(row)
    return {
        "method": "Itten simultaneous contrast on dominant pairs area_pct>=10",
        "thresholds": {
            "near_complement_hue_distance": [150, 180],
            "high_saturation": 0.6,
            "balanced_area_ratio": [0.5, 2.0],
        },
        "pairs": pairs_report,
        "violations": risks,
        "flags": {"vibration_risk": bool(risks)},
    }


HUE_LIGHT_VALUES = {
    "red": {"hue": 0.0, "light_value": 6},
    "orange": {"hue": 30.0, "light_value": 8},
    "yellow": {"hue": 60.0, "light_value": 9},
    "green": {"hue": 120.0, "light_value": 6},
    "blue": {"hue": 240.0, "light_value": 4},
    "violet": {"hue": 280.0, "light_value": 3},
}


def nearest_hue_group(hue: float) -> dict[str, Any]:
    name, data = min(
        HUE_LIGHT_VALUES.items(),
        key=lambda item: hue_distance(hue, float(item[1]["hue"])),
    )
    return {"name": name, "light_value": data["light_value"], "hue_anchor": data["hue"]}


def contrast_of_extension(palette: list[dict[str, Any]]) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    violations: list[dict[str, Any]] = []
    for first, second in dominant_pairs(palette):
        distance = hue_distance(first["hsv"]["h"], second["hsv"]["h"])
        if distance < 150.0:
            continue
        first_group = nearest_hue_group(first["hsv"]["h"])
        second_group = nearest_hue_group(second["hsv"]["h"])
        if first_group["light_value"] == second_group["light_value"]:
            continue
        high, low = (first, second)
        high_group, low_group = (first_group, second_group)
        if second_group["light_value"] > first_group["light_value"]:
            high, low = (second, first)
            high_group, low_group = (second_group, first_group)
        actual_high_low = high["area_pct"] / max(low["area_pct"], 0.0001)
        ideal_high_low = low_group["light_value"] / high_group["light_value"]
        excess = actual_high_low / ideal_high_low if ideal_high_low else 0.0
        violation = excess > 1.25 and high["area_pct"] >= 15.0
        row = {
            "colors": [first["hex"], second["hex"]],
            "hue_distance": round(distance, 2),
            "groups": [first_group, second_group],
            "actual_area_ratio_first_to_second": round(
                first["area_pct"] / max(second["area_pct"], 0.0001), 3
            ),
            "ideal_area_ratio_first_to_second": round(
                second_group["light_value"] / first_group["light_value"], 3
            ),
            "high_light_color": high["hex"],
            "high_light_area_pct": high["area_pct"],
            "high_to_low_excess_ratio": round(excess, 3),
            "extension_violation": violation,
        }
        rows.append(row)
        if violation:
            violations.append(row)
    return {
        "method": "Goethe/Itten light values, ideal area is inverse light value",
        "light_values": {
            name: data["light_value"] for name, data in HUE_LIGHT_VALUES.items()
        },
        "pairs": rows,
        "violations": violations,
        "flags": {"extension_violation": bool(violations)},
    }


def circular_spread(hues: list[float]) -> float:
    if not hues:
        return 0.0
    if len(hues) == 1:
        return 0.0
    ordered = sorted(hue % 360.0 for hue in hues)
    gaps = [
        (ordered[(index + 1) % len(ordered)] - ordered[index]) % 360.0
        for index in range(len(ordered))
    ]
    return 360.0 - max(gaps)


def angle_near(value: float, target: float, tolerance: float) -> bool:
    return abs(hue_distance(value, target)) <= tolerance


def harmony_scheme(palette: list[dict[str, Any]]) -> dict[str, Any]:
    hues = [item["hsv"]["h"] for item in palette if item["area_pct"] >= 5.0 and item["hsv"]["s"] >= 0.15]
    hues = hues[:6]
    spread = circular_spread(hues)
    pair_distances = [
        hue_distance(hues[i], hues[j])
        for i in range(len(hues))
        for j in range(i + 1, len(hues))
    ]
    scheme = "clash"
    confidence = "low"
    if len(hues) <= 1 or spread <= 15.0:
        scheme, confidence = "monochromatic", "high"
    elif spread <= 45.0:
        scheme, confidence = "analogous", "high"
    elif any(angle_near(distance, 180.0, 20.0) for distance in pair_distances):
        non_comp = [distance for distance in pair_distances if not angle_near(distance, 180.0, 25.0)]
        if any(angle_near(distance, 30.0, 15.0) or angle_near(distance, 60.0, 15.0) for distance in non_comp):
            scheme, confidence = "split_complementary", "medium"
        elif len(hues) >= 4 and sum(angle_near(distance, 180.0, 20.0) for distance in pair_distances) >= 2:
            scheme, confidence = "tetradic", "medium"
        else:
            scheme, confidence = "complementary", "high"
    elif len(hues) >= 3 and sum(angle_near(distance, 120.0, 20.0) for distance in pair_distances) >= 2:
        scheme, confidence = "triadic", "medium"
    elif len(hues) >= 4 and sum(angle_near(distance, 90.0, 20.0) for distance in pair_distances) >= 3:
        scheme, confidence = "tetradic", "medium"
    return {
        "scheme": scheme,
        "confidence": confidence,
        "dominant_hues": [round(hue, 2) for hue in hues],
        "circular_spread": round(spread, 2),
        "pair_hue_distances": [round(distance, 2) for distance in pair_distances],
    }


def relative_luminance(rgb: tuple[int, int, int] | list[int]) -> float:
    r, g, b = [srgb_channel_to_linear(float(channel)) for channel in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag_ratio(rgb1: tuple[int, int, int] | list[int], rgb2: tuple[int, int, int] | list[int]) -> float:
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    light, dark = max(l1, l2), min(l1, l2)
    return (light + 0.05) / (dark + 0.05)


def wcag_contrast(palette: list[dict[str, Any]]) -> dict[str, Any]:
    if not palette:
        return {}
    background = palette[0]
    sorted_by_lum = sorted(palette, key=lambda item: relative_luminance(item["rgb"]))
    darkest = sorted_by_lum[0]
    lightest = sorted_by_lum[-1]
    targets = [
        ("darkest", darkest),
        ("lightest", lightest),
    ]
    comparisons = []
    for label, target in targets:
        ratio = wcag_ratio(background["rgb"], target["rgb"])
        comparisons.append(
            {
                "target": label,
                "background_hex": background["hex"],
                "target_hex": target["hex"],
                "ratio": round(ratio, 2),
                "passes_4_5": ratio >= 4.5,
                "passes_3_0": ratio >= 3.0,
            }
        )
    return {
        "background_assumption": "largest color cluster",
        "comparisons": comparisons,
    }


def gather_flags(
    result: dict[str, Any],
    context: str,
    garish_max: float,
    lightness_range_min: float,
) -> dict[str, Any]:
    flag_names: list[str] = []
    details: dict[str, Any] = {}

    def add(name: str, value: Any) -> None:
        details[name] = value
        if bool(value):
            flag_names.append(name)

    if context == "creative":
        add("no_clear_dominant", result["proportion"]["flags"]["no_clear_dominant"])
        add("accent_too_large", result["proportion"]["flags"]["accent_too_large"])
    fidelity = result.get("palette_fidelity")
    if fidelity:
        add("off_palette", fidelity["flags"]["off_palette"])
    add("garish", result["saturation"]["garish_index"] > garish_max)
    add("low_lightness_range", result["lightness"]["lightness_range"] < lightness_range_min)
    add("accent_field_clash", result["accent_contrast"]["flags"]["accent_field_clash"])
    if context == "plate":
        add("center_dark_cluster", result["center_region"]["flags"]["center_dark_cluster"])
    else:
        add("vibration_risk", result["simultaneous_contrast"]["flags"]["vibration_risk"])
        add("extension_violation", result["contrast_of_extension"]["flags"]["extension_violation"])
        add("monochromatic", result["harmony_scheme"]["scheme"] == "monochromatic")
        add(
            "missing_color_scheme",
            result["harmony_scheme"]["scheme"] == "monochromatic"
            and result["proportion"]["dominant_pct"] > 85.0,
        )
    notes = []
    if "garish" in flag_names:
        notes.append("High-saturation pixel area exceeds calibrated creative baseline.")
    if "low_lightness_range" in flag_names:
        notes.append("Dominant clusters have limited L* spread, suggesting flat tone.")
    if "accent_field_clash" in flag_names:
        notes.append("Small saturated accent is near-complementary to the field color.")
    if "center_dark_cluster" in flag_names:
        notes.append("Central overlay zone contains a dark saturated cluster.")
    if "vibration_risk" in flag_names:
        notes.append("Near-complement saturated colors occupy balanced large areas.")
    if "extension_violation" in flag_names:
        notes.append("High light-value color occupies more area than Goethe/Itten balance.")
    if "off_palette" in flag_names:
        notes.append("At least 10% of clustered area is perceptually far from the brand palette.")
    if "no_clear_dominant" in flag_names:
        notes.append("No single field color exceeds 45% of visible pixels.")
    if "missing_color_scheme" in flag_names:
        notes.append("Completed creative is effectively monochromatic and lacks a color scheme.")
    if not notes:
        notes.append("No major palette quality risk triggered by configured thresholds.")
    return {
        "context": context,
        "flag_names": flag_names,
        "details": details,
        "overall_notes": notes,
    }


def output_schema() -> dict[str, Any]:
    return {
        "image": "Input image path.",
        "settings": {
            "k": "K-means cluster count.",
            "max_side": "Long-edge downsample size before clustering.",
            "context": "creative = completed output; plate = raw art background.",
            "garish_max": "Flag garish when high-saturation area percent exceeds this value.",
            "lightness_range_min": "Flag low_lightness_range when dominant-cluster L* range is below this value.",
        },
        "dominant_palette": "Raw k-means color clusters with hex/rgb/hsv/area_pct.",
        "merged_palette": "Hue-merged palette used by legacy proportion/harmony metrics.",
        "proportion": "Legacy dominant/secondary/accent proportions and legacy proportion flags.",
        "palette_fidelity": {
            "brand_palette": "Brand colors loaded from --brand-json/--brand-hex.",
            "matches": "Each cluster nearest brand color and CIEDE2000 deltaE.",
            "total_off_palette_area_pct": "Sum of cluster area where deltaE > 5.",
            "flags.off_palette": "True only when total_off_palette_area_pct >= 10.",
            "off_palette_candidates": "All clusters with deltaE > 5, including unflagged gradient shades.",
        },
        "saturation": {
            "mean_s": "Mean HSV saturation across visible pixels.",
            "garish_index": "Percent of visible pixels with saturation > 0.6.",
        },
        "lightness": {
            "lightness_range": "max(L*) - min(L*) across dominant_palette clusters.",
            "clusters": "Dominant clusters with CIE L* values.",
        },
        "accent_contrast": {
            "field_hex": "Largest raw cluster, treated as field color.",
            "accent_clashes": "Small saturated near-complement accents: accent_hex, area_pct, hue_distance_to_field, field_hex.",
            "flags.accent_field_clash": "True when any accent area >= 0.3%, saturation > 0.7, hue distance near complement.",
        },
        "center_region": "Central 40% box metrics; center_dark_cluster is a proxy for decor intruding into overlay zone.",
        "simultaneous_contrast": "Legacy Itten check on dominant pairs area_pct >= 10.",
        "contrast_of_extension": "Legacy Goethe/Itten light-value area balance check.",
        "harmony_scheme": "Legacy color harmony classification from hue-merged palette.",
        "wcag_contrast": "Legacy contrast estimates against largest color cluster.",
        "flags": {
            "context": "creative or plate.",
            "flag_names": "Active flag names after context filtering.",
            "details": "All evaluated flag booleans after context filtering.",
            "overall_notes": "Human-readable notes for active flags.",
        },
    }


def analyze(
    image_path: Path,
    brand_palette: list[str],
    k: int,
    max_side: int,
    context: str,
    garish_max: float,
    lightness_range_min: float,
) -> dict[str, Any]:
    pixels = load_pixels(image_path, max_side=max_side)
    palette = kmeans_palette(pixels, k=k)
    merged_palette = merge_same_hue_palette(palette)
    result: dict[str, Any] = {
        "image": str(image_path),
        "settings": {
            "k": k,
            "max_side": max_side,
            "context": context,
            "garish_max": garish_max,
            "lightness_range_min": lightness_range_min,
        },
        "dominant_palette": palette,
        "merged_palette": merged_palette,
        "proportion": proportion_metrics(merged_palette),
        "palette_fidelity": palette_fidelity(palette, brand_palette),
        "saturation": saturation_metrics(pixels),
        "lightness": lightness_metrics(palette),
        "accent_contrast": accent_field_clashes(palette),
        "center_region": center_region_metrics(image_path, max_side=max_side),
        "simultaneous_contrast": simultaneous_contrast(merged_palette),
        "contrast_of_extension": contrast_of_extension(merged_palette),
        "harmony_scheme": harmony_scheme(merged_palette),
        "wcag_contrast": wcag_contrast(merged_palette),
    }
    if result["palette_fidelity"] is None:
        result.pop("palette_fidelity")
    result["flags"] = gather_flags(
        result,
        context=context,
        garish_max=garish_max,
        lightness_range_min=lightness_range_min,
    )
    return result


def main() -> int:
    configure_stdout()
    args = parse_args()
    if args.print_schema:
        print(json.dumps(output_schema(), ensure_ascii=False, indent=2))
        return 0
    if args.image is None:
        raise ValueError("--image is required unless --print-schema is used")
    if args.k < 1:
        raise ValueError("--k must be >= 1")
    if args.max_side < 16:
        raise ValueError("--max-side must be >= 16")
    brand_palette = load_brand_palette(args.brand_json, args.brand_hex)
    result = analyze(
        args.image,
        brand_palette,
        k=args.k,
        max_side=args.max_side,
        context=args.context,
        garish_max=args.garish_max,
        lightness_range_min=args.lightness_range_min,
    )
    text = json.dumps(result, ensure_ascii=False, indent=2)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
