from __future__ import annotations

import argparse
import math
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from aso_utils import configure_stdout, print_json, repo_root, write_json
from build_bg_sets import build_all_sets

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


WIDTH = 1290
HEIGHT = 2796
def _brand_tokens() -> dict:
    """Token brand của sản phẩm đang xét — products/<MÃ>/product-info/brand-tokens.json.

    Bảng màu, chữ chìm và mô tả bộ nền nằm cứng trong file này nghĩa là mọi dự án
    dùng chung engine đều ra nền của sản phẩm hiện tại (chữ chìm nung thẳng vào PNG).
    """
    import json as _json
    from pathlib import Path as _Path

    root = _Path(__file__).resolve().parents[2]
    try:
        return _json.loads((product_info_dir("brand-tokens.json")).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


BRAND_TOKENS = _brand_tokens()

# Chữ chìm: KHÔNG khai trong brand-tokens → TẮT watermark, không mượn bộ của dự án khác.
WATERMARK_GLYPHS = BRAND_TOKENS.get("background_watermark_glyphs") or []
CJK_FONT_STACK = BRAND_TOKENS.get("background_cjk_font_stack") or "sans-serif"
PALETTE = BRAND_TOKENS.get("background_palette") or {}


RECIPES: list[dict[str, Any]] = [
    {
        "slug": "f1_blue_deep",
        "family": "f1",
        "color": "blue",
        "tone": "deep",
        "kind": "gradient",
        "top": PALETTE["blue"],
        "bottom": PALETTE["blue_bright"],
        "sparkle": PALETTE["paper"],
        "sparkle_opacity": 0.24,
    },
    {
        "slug": "f1_blue_pale",
        "family": "f1",
        "color": "blue",
        "tone": "pale",
        "kind": "gradient",
        "top": "#eaf2fe",
        "bottom": "#cfe0fb",
        "sparkle": PALETTE["blue_soft"],
        "sparkle_opacity": 0.22,
    },
    {
        "slug": "f1_green_deep",
        "family": "f1",
        "color": "green",
        "tone": "deep",
        "kind": "gradient",
        "top": "#2bbd5e",
        "bottom": PALETTE["green_bright"],
        "sparkle": PALETTE["paper"],
        "sparkle_opacity": 0.24,
    },
    {
        "slug": "f1_mint_pale",
        "family": "f1",
        "color": "mint",
        "tone": "pale",
        "kind": "gradient",
        "top": PALETTE["mint"],
        "bottom": "#cdeed9",
        "sparkle": PALETTE["green_mid"],
        "sparkle_opacity": 0.22,
    },
    {
        "slug": "f1_cream_pale",
        "family": "f1",
        "color": "cream",
        "tone": "pale",
        "kind": "gradient",
        "top": PALETTE["cream"],
        "bottom": "#ffe9bf",
        "sparkle": PALETTE["yellow_soft"],
        "sparkle_opacity": 0.24,
    },
    {
        "slug": "f1_lavender_pale",
        "family": "f1",
        "color": "lavender",
        "tone": "pale",
        "kind": "gradient",
        "top": PALETTE["lavender"],
        "bottom": "#e3d0f2",
        "sparkle": PALETTE["purple_soft"],
        "sparkle_opacity": 0.22,
    },
    {
        "slug": "f2_blue_sat",
        "family": "f2",
        "color": "blue",
        "tone": "sat",
        "kind": "checker",
        "field": PALETTE["blue"],
        "tile": "#247fe6",
        "star": PALETTE["yellow"],
        "sparkle": PALETTE["paper"],
        "triangle": PALETTE["yellow"],
    },
    {
        "slug": "f2_blue_pale",
        "family": "f2",
        "color": "blue",
        "tone": "pale",
        "kind": "checker",
        "field": PALETTE["blue_pale"],
        "tile": "#d8e9fb",
        "star": PALETTE["blue"],
        "sparkle": PALETTE["blue_soft"],
        "triangle": PALETTE["yellow"],
    },
    {
        "slug": "f2_green_sat",
        "family": "f2",
        "color": "green",
        "tone": "sat",
        "kind": "checker",
        "field": PALETTE["green"],
        "tile": "#45d373",
        "star": PALETTE["paper"],
        "sparkle": PALETTE["paper"],
        "triangle": PALETTE["yellow"],
    },
    {
        "slug": "f2_yellow_pale",
        "family": "f2",
        "color": "yellow",
        "tone": "pale",
        "kind": "checker",
        "field": PALETTE["yellow_mid"],
        "tile": "#ffc94d",
        "star": PALETTE["blue"],
        "sparkle": PALETTE["paper"],
        "triangle": "#ff8a1d",
    },
    {
        "slug": "f3_blue",
        "family": "f3",
        "color": "blue",
        "tone": "deep",
        "kind": "sunburst",
        "base": PALETTE["blue"],
        "ray": PALETTE["blue_bright"],
        "dot": PALETTE["navy"],
        "star": PALETTE["yellow"],
    },
    {
        "slug": "f3_navy",
        "family": "f3",
        "color": "navy",
        "tone": "deep",
        "kind": "sunburst",
        "base": PALETTE["navy"],
        "ray": PALETTE["blue_dark"],
        "dot": "#06356f",
        "star": PALETTE["yellow"],
    },
    {
        "slug": "f3_green",
        "family": "f3",
        "color": "green",
        "tone": "deep",
        "kind": "sunburst",
        "base": "#2bbd5e",
        "ray": PALETTE["green_bright"],
        "dot": PALETTE["green_deep"],
        "star": PALETTE["paper"],
    },
    {
        "slug": "f4_dot_blue_pale",
        "family": "f4",
        "color": "dot_blue",
        "tone": "pale",
        "kind": "dot",
        "field": "#eaf2fe",
        "dot": PALETTE["blue_soft"],
        "accent": PALETTE["blue"],
    },
    {
        "slug": "f4_dot_mint_pale",
        "family": "f4",
        "color": "dot_mint",
        "tone": "pale",
        "kind": "dot",
        "field": PALETTE["mint"],
        "dot": PALETTE["green_mid"],
        "accent": PALETTE["green"],
    },
    {
        "slug": "f4_confetti_cream",
        "family": "f4",
        "color": "confetti_cream",
        "tone": "pale",
        "kind": "confetti",
        "field": PALETTE["cream"],
        "colors": [PALETTE["yellow"], PALETTE["yellow_bright"], "#ff8a1d", PALETTE["paper"]],
    },
    {
        "slug": "f4_confetti_multi",
        "family": "f4",
        "color": "confetti_multi",
        "tone": "pale",
        "kind": "confetti",
        "field": "#f5f9ff",
        "colors": [
            PALETTE["blue"],
            PALETTE["green"],
            PALETTE["yellow"],
            PALETTE["pink"],
            PALETTE["paper"],
        ],
    },
]

EXTRA_RECIPE_TEMPLATES: dict[str, dict[str, Any]] = {
    "f1_pink_pale": {
        "slug": "f1_pink_pale",
        "family": "f1",
        "color": "pink",
        "tone": "pale",
        "kind": "gradient",
        "top": "#ffeef6",
        "bottom": "#ffd0e4",
        "sparkle": PALETTE["pink"],
        "sparkle_opacity": 0.18,
    },
    "f2_green_cool_sat": {
        "slug": "f2_green_cool_sat",
        "family": "f2",
        "color": "green",
        "tone": "sat",
        "kind": "checker",
        "field": "#2bbd5e",
        "tile": "#42c972",
        "star": PALETTE["yellow"],
        "sparkle": PALETTE["paper"],
        "triangle": PALETTE["yellow"],
    },
    "m_mono_blue": {
        "slug": "m_mono_blue",
        "family": "m_mono",
        "color": "blue",
        "tone": "deep",
        "kind": "m_mono",
        "top": "#1a6fe0",
        "bottom": "#0e4fb0",
        "highlight": "rgba(255,255,255,0.13)",
        "watermark_fill": PALETTE["paper"],
        "watermark_opacity": 0.05,
        "watermark_size": 600,
    },
    "m_mono_navy": {
        "slug": "m_mono_navy",
        "family": "m_mono",
        "color": "navy",
        "tone": "deep",
        "kind": "m_mono",
        "top": PALETTE["navy"],
        "bottom": "#08315f",
        "highlight": "rgba(255,255,255,0.08)",
        "watermark_fill": PALETTE["paper"],
        "watermark_opacity": 0.04,
        "watermark_size": 590,
    },
    "m_paper_warm": {
        "slug": "m_paper_warm",
        "family": "m_paper",
        "color": "warm",
        "tone": "paper",
        "kind": "m_paper",
        "field": "#FBFAF6",
        "field2": "#F3F0E8",
        "hairline": PALETTE["blue"],
        "dot": "#0c2340",
        "watermark_fill": "#0c2340",
        "watermark_opacity": 0.05,
        "watermark_size": 560,
    },
    "m_paper_cool": {
        "slug": "m_paper_cool",
        "family": "m_paper",
        "color": "cool",
        "tone": "paper",
        "kind": "m_paper",
        "field": "#F1F5FB",
        "field2": "#E8EEF7",
        "hairline": PALETTE["blue"],
        "dot": "#0c2340",
        "watermark_fill": "#0c2340",
        "watermark_opacity": 0.05,
        "watermark_size": 560,
    },
}

RECIPE_TEMPLATES: dict[str, dict[str, Any]] = {
    **{recipe["slug"]: recipe for recipe in RECIPES},
    **EXTRA_RECIPE_TEMPLATES,
}

SET_SPECS: dict[str, list[str]] = {
    "pastel": [
        "f1_blue_pale",
        "f1_mint_pale",
        "f1_lavender_pale",
        "f1_cream_pale",
        "f1_pink_pale",
        "f1_blue_pale",
        "f1_mint_pale",
        "f1_cream_pale",
    ],
    "grid": [
        "f2_blue_sat",
        "f2_green_cool_sat",
        "f2_blue_sat",
        "f2_green_cool_sat",
        "f2_blue_sat",
        "f2_green_cool_sat",
        "f2_blue_sat",
        "f2_green_cool_sat",
    ],
    "comic": [
        "f3_blue",
        "f3_green",
        "f3_navy",
        "f3_blue",
        "f3_green",
        "f3_navy",
        "f3_blue",
        "f3_green",
    ],
    "confetti": [
        "f4_dot_blue_pale",
        "f4_dot_mint_pale",
        "f4_confetti_cream",
        "f4_confetti_multi",
        "f4_dot_blue_pale",
        "f4_dot_mint_pale",
        "f4_confetti_cream",
        "f4_confetti_multi",
    ],
    "mono_blue": [
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
        "m_mono_blue",
    ],
    "mono_navy": [
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
        "m_mono_navy",
    ],
    "paper_pro": [
        "m_paper_warm",
        "m_paper_cool",
        "m_paper_warm",
        "m_paper_cool",
        "m_paper_warm",
        "m_paper_cool",
        "m_paper_warm",
        "m_paper_cool",
    ],
}

# Mô tả + phân nhóm audience của bộ nền: đọc brand-tokens. Trường `audience` là GIÁ TRỊ
# PHÂN LOẠI được các script hạ nguồn đọc — sửa mô tả thì giữ nguyên giá trị này.
OFFICIAL_SETS: dict[str, dict[str, str]] = BRAND_TOKENS.get("background_sets") or {}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate ASO screenshot background candidates."
    )
    parser.add_argument(
        "--out-dir",
        default="tmp/bg_v3",
        type=Path,
        help="Output directory for PNG files and html/ sources.",
    )
    parser.add_argument(
        "--only",
        default=None,
        help="Render one family only, for example F2 or f2.",
    )
    parser.add_argument(
        "--sets",
        action="store_true",
        help="Render all 8-frame background sets into <out-dir>/sets/.",
    )
    parser.add_argument(
        "--set",
        dest="set_name",
        default=None,
        help=(
            "Render one 8-frame background set: pastel, grid, comic, confetti, "
            "mono_blue, mono_navy, or paper_pro."
        ),
    )
    parser.add_argument(
        "--contact-sheet",
        action="store_true",
        help="Create _contact_sheet.png with thumbnails and labels.",
    )
    parser.add_argument(
        "--install",
        action="store_true",
        help=(
            "Render official background sets into products/<MA>/product-info/"
            "aso-backgrounds/sets/ and rebuild registry/index."
        ),
    )
    return parser.parse_args()


def resolve_path(root: Path, value: Path) -> Path:
    if value.is_absolute():
        return value.resolve()
    return (root / value).resolve()


def rel(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def jitter(rng: random.Random, value: float, amount: float) -> float:
    return value + rng.uniform(-amount, amount)


def decor_rng(recipe: dict[str, Any]) -> random.Random:
    return random.Random(recipe.get("decor_seed", recipe["slug"]))


def cjk_font_available() -> bool:
    if sys.platform != "win32":
        return True
    font_dir = Path(os.environ["WINDIR"]) / "Fonts" if "WINDIR" in os.environ else Path("C:/Windows/Fonts")
    candidates = [
        "meiryo.ttc",
        "meiryob.ttc",
        "YuGothR.ttc",
        "YuGothM.ttc",
        "YuGothB.ttc",
        "YuMin-Medium.otf",
        "msgothic.ttc",
    ]
    return any((font_dir / name).is_file() for name in candidates)


def star_points(cx: float, cy: float, outer: float, inner: float) -> str:
    points = []
    for index in range(10):
        radius = outer if index % 2 == 0 else inner
        angle = math.radians(-90 + index * 36)
        x = cx + math.cos(angle) * radius
        y = cy + math.sin(angle) * radius
        points.append(f"{x:.1f},{y:.1f}")
    return " ".join(points)


def star(
    cx: float,
    cy: float,
    outer: float,
    stroke: str,
    opacity: float = 1.0,
    width: float = 12.0,
) -> str:
    pad = outer + width / 2 + 10
    cx = clamp(cx, pad, WIDTH - pad)
    cy = clamp(cy, pad, HEIGHT - pad)
    inner = outer * 0.43
    return (
        f'<polygon points="{star_points(cx, cy, outer, inner)}" fill="none" '
        f'stroke="{stroke}" stroke-width="{width:.1f}" stroke-linejoin="round" '
        f'stroke-linecap="round" opacity="{opacity:.3f}" />'
    )


def sparkle(
    cx: float,
    cy: float,
    radius: float,
    fill: str,
    opacity: float = 0.28,
    rotate: float = 0.0,
) -> str:
    r = radius
    cx = clamp(cx, r + 10, WIDTH - r - 10)
    cy = clamp(cy, r + 10, HEIGHT - r - 10)
    d = (
        f"M {cx:.1f} {cy-r:.1f} "
        f"C {cx+r*0.18:.1f} {cy-r*0.36:.1f}, {cx+r*0.36:.1f} {cy-r*0.18:.1f}, {cx+r:.1f} {cy:.1f} "
        f"C {cx+r*0.36:.1f} {cy+r*0.18:.1f}, {cx+r*0.18:.1f} {cy+r*0.36:.1f}, {cx:.1f} {cy+r:.1f} "
        f"C {cx-r*0.18:.1f} {cy+r*0.36:.1f}, {cx-r*0.36:.1f} {cy+r*0.18:.1f}, {cx-r:.1f} {cy:.1f} "
        f"C {cx-r*0.36:.1f} {cy-r*0.18:.1f}, {cx-r*0.18:.1f} {cy-r*0.36:.1f}, {cx:.1f} {cy-r:.1f} Z"
    )
    return (
        f'<g transform="rotate({rotate:.1f} {cx:.1f} {cy:.1f})">'
        f'<path d="{d}" fill="{fill}" opacity="{opacity:.3f}" /></g>'
    )


def triangle(
    cx: float,
    cy: float,
    radius: float,
    fill: str,
    rotate: float = 0.0,
    opacity: float = 1.0,
) -> str:
    cx = clamp(cx, radius + 10, WIDTH - radius - 10)
    cy = clamp(cy, radius + 10, HEIGHT - radius - 10)
    points = []
    for index in range(3):
        angle = math.radians(-90 + rotate + index * 120)
        x = cx + math.cos(angle) * radius
        y = cy + math.sin(angle) * radius
        points.append(f"{x:.1f},{y:.1f}")
    return (
        f'<polygon points="{" ".join(points)}" fill="{fill}" '
        f'opacity="{opacity:.3f}" />'
    )


def common_edge_marks(recipe: dict[str, Any]) -> list[str]:
    rng = decor_rng(recipe)
    sparkle_color = recipe.get("sparkle", PALETTE["paper"])
    star_color = recipe.get("star", PALETTE["yellow"])
    triangle_color = recipe.get("triangle", PALETTE["yellow"])
    return [
        star(jitter(rng, 1138, 28), jitter(rng, 250, 34), 66, star_color, 0.95, 12),
        star(jitter(rng, 1188, 16), jitter(rng, 2315, 86), 72, star_color, 0.9, 12),
        sparkle(jitter(rng, 98, 18), jitter(rng, 585, 26), 30, sparkle_color, 0.92, 0),
        sparkle(jitter(rng, 1235, 16), jitter(rng, 790, 50), 21, sparkle_color, 0.82, 0),
        sparkle(jitter(rng, 1230, 16), jitter(rng, 1860, 95), 23, sparkle_color, 0.86, 0),
        sparkle(jitter(rng, 110, 20), jitter(rng, 2502, 80), 25, sparkle_color, 0.86, 0),
        triangle(jitter(rng, 86, 18), jitter(rng, 1185, 80), 42, triangle_color, jitter(rng, 18, 18), 0.95),
        triangle(jitter(rng, 92, 18), jitter(rng, 2048, 105), 39, triangle_color, jitter(rng, 12, 18), 0.88),
    ]


def f1_marks(recipe: dict[str, Any]) -> list[str]:
    rng = decor_rng(recipe)
    fill = recipe["sparkle"]
    opacity = float(recipe["sparkle_opacity"])
    return [
        sparkle(jitter(rng, 760, 55), jitter(rng, 120, 30), 72, fill, opacity, 0),
        sparkle(jitter(rng, 145, 18), jitter(rng, 610, 38), 118, fill, opacity * 0.82, 0),
        sparkle(jitter(rng, 1165, 28), jitter(rng, 780, 52), 96, fill, opacity * 0.92, 0),
        sparkle(jitter(rng, 178, 36), jitter(rng, 318, 32), 50, fill, opacity * 0.75, 0),
        sparkle(jitter(rng, 1210, 22), jitter(rng, 2018, 92), 42, fill, opacity * 0.65, 0),
    ]


def f2_marks(recipe: dict[str, Any]) -> list[str]:
    return common_edge_marks(recipe)


def f3_marks(recipe: dict[str, Any]) -> list[str]:
    local = dict(recipe)
    local["sparkle"] = PALETTE["paper"]
    local["triangle"] = PALETTE["yellow"]
    return common_edge_marks(local)


def dot_marks(recipe: dict[str, Any]) -> list[str]:
    rng = decor_rng(recipe)
    accent = recipe["accent"]
    dot = recipe["dot"]
    return [
        star(jitter(rng, 1145, 24), jitter(rng, 250, 34), 62, accent, 0.72, 11),
        sparkle(jitter(rng, 114, 20), jitter(rng, 585, 30), 29, PALETTE["paper"], 0.88, 0),
        sparkle(jitter(rng, 1236, 18), jitter(rng, 762, 55), 21, accent, 0.40, 0),
        sparkle(jitter(rng, 1232, 18), jitter(rng, 1895, 96), 21, accent, 0.34, 0),
        triangle(jitter(rng, 88, 18), jitter(rng, 1170, 80), 39, PALETTE["yellow"], jitter(rng, 18, 16), 0.82),
        triangle(jitter(rng, 98, 18), jitter(rng, 2050, 96), 37, dot, jitter(rng, 10, 16), 0.72),
    ]


def confetti_marks(recipe: dict[str, Any]) -> list[str]:
    rng = decor_rng(recipe)
    colors = recipe["colors"]
    pieces: list[str] = []
    zones = [
        (54, 1236, 52, 555, 34),
        (46, 165, 610, 2580, 17),
        (1125, 1238, 610, 2580, 17),
    ]
    for x0, x1, y0, y1, count in zones:
        for _ in range(count):
            x = rng.uniform(x0, x1)
            y = rng.uniform(y0, y1)
            color = rng.choice(colors)
            alpha = rng.uniform(0.55, 0.95)
            kind = rng.choice(["dot", "bar", "tri", "spark"])
            if kind == "dot":
                r = rng.uniform(7, 16)
                pieces.append(
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
                    f'fill="{color}" opacity="{alpha:.3f}" />'
                )
            elif kind == "bar":
                w = rng.uniform(10, 18)
                h = rng.uniform(34, 58)
                rot = rng.uniform(-34, 34)
                pieces.append(
                    f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" '
                    f'height="{h:.1f}" rx="{w*0.35:.1f}" fill="{color}" '
                    f'opacity="{alpha:.3f}" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" />'
                )
            elif kind == "tri":
                pieces.append(triangle(x, y, rng.uniform(17, 30), color, rng.uniform(-40, 40), alpha))
            else:
                pieces.append(sparkle(x, y, rng.uniform(14, 24), color, alpha * 0.8, 0))
    pieces.extend(
        [
            star(jitter(rng, 1120, 24), jitter(rng, 250, 30), 60, PALETTE["blue"], 0.70, 11),
            sparkle(jitter(rng, 105, 18), jitter(rng, 588, 28), 29, PALETTE["paper"], 0.9, 0),
        ]
    )
    return pieces


def mature_watermark(recipe: dict[str, Any]) -> str:
    if not recipe.get("watermark_enabled", True):
        return ""
    glyph = recipe.get("watermark_glyph", "")
    if not glyph:
        return ""
    rng = decor_rng(recipe)
    frame_index = int(recipe.get("frame_index", 1))
    side = -1 if frame_index % 2 else 1
    size = float(recipe.get("watermark_size", 580))
    x = jitter(rng, 250 if side < 0 else 1040, 58)
    y = jitter(rng, 2350 if recipe["family"] == "m_mono" else 2320, 105)
    rotate = jitter(rng, -12 if side < 0 else 12, 4)
    opacity = float(recipe.get("watermark_opacity", 0.05))
    fill = recipe.get("watermark_fill", PALETTE["paper"])
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" opacity="{opacity:.3f}" '
        f'font-family="{CJK_FONT_STACK}" font-size="{size:.1f}" font-weight="700" '
        f'text-anchor="middle" dominant-baseline="middle" '
        f'transform="rotate({rotate:.1f} {x:.1f} {y:.1f})">{glyph}</text>'
    )


def mature_mono_marks(recipe: dict[str, Any]) -> list[str]:
    mark = mature_watermark(recipe)
    return [mark] if mark else []


def mature_paper_marks(recipe: dict[str, Any]) -> list[str]:
    marks = [
        (
            f'<line x1="110" y1="168" x2="1180" y2="168" '
            f'stroke="{recipe["hairline"]}" stroke-width="3" opacity="0.58" '
            f'stroke-linecap="round" />'
        ),
        (
            f'<line x1="110" y1="185" x2="860" y2="185" '
            f'stroke="{recipe["hairline"]}" stroke-width="1.2" opacity="0.22" '
            f'stroke-linecap="round" />'
        ),
    ]
    watermark = mature_watermark(recipe)
    if watermark:
        marks.append(watermark)
    return marks


def background_css(recipe: dict[str, Any]) -> str:
    kind = recipe["kind"]
    if kind == "gradient":
        return f"linear-gradient(180deg, {recipe['top']} 0%, {recipe['bottom']} 100%)"
    if kind == "m_mono":
        return (
            f"radial-gradient(circle at 50% 9%, {recipe['highlight']} 0%, "
            f"rgba(255,255,255,0.025) 23%, rgba(255,255,255,0) 48%), "
            f"linear-gradient(180deg, {recipe['top']} 0%, {recipe['bottom']} 100%)"
        )
    if kind == "m_paper":
        return f"linear-gradient(180deg, {recipe['field']} 0%, {recipe['field2']} 100%)"
    if kind == "checker":
        return (
            f"conic-gradient(from 45deg, {recipe['field']} 25%, {recipe['tile']} 0 50%, "
            f"{recipe['field']} 0 75%, {recipe['tile']} 0)"
        )
    if kind == "sunburst":
        return (
            f"radial-gradient(circle at 50% 14%, rgba(255,255,255,0.12) 0%, rgba(255,255,255,0) 22%), "
            f"repeating-conic-gradient(from -3deg at 50% 14%, "
            f"{recipe['ray']} 0deg 5.8deg, {recipe['base']} 5.8deg 11.6deg)"
        )
    return recipe["field"]


def extra_css(recipe: dict[str, Any]) -> str:
    kind = recipe["kind"]
    if kind == "checker":
        return "background-size: 140px 140px;"
    if kind == "sunburst":
        return ""
    return ""


def texture_html(recipe: dict[str, Any]) -> str:
    kind = recipe["kind"]
    if kind == "m_paper":
        dot = recipe["dot"]
        return (
            '<div class="texture fine-grid" style="'
            f'background-image: radial-gradient({dot} 7%, transparent 8%);'
            'background-size: 34px 34px; opacity: 0.032;"></div>'
        )
    if kind == "sunburst":
        dot = recipe["dot"]
        return (
            '<div class="texture halftone" style="'
            f'background-image: radial-gradient({dot} 12%, transparent 13%);'
            'background-size: 32px 32px; opacity: 0.24;"></div>'
        )
    if kind == "dot":
        dot = recipe["dot"]
        style = (
            f"background-image: radial-gradient({dot} 15%, transparent 17%);"
            "background-size: 42px 42px;"
        )
        return (
            f'<div class="texture dots-top" style="{style} opacity: 0.30;"></div>'
            f'<div class="texture dots-left" style="{style} opacity: 0.22;"></div>'
            f'<div class="texture dots-right" style="{style} opacity: 0.22;"></div>'
        )
    return ""


def marks_for_recipe(recipe: dict[str, Any]) -> list[str]:
    family = recipe["family"]
    if family == "m_mono":
        return mature_mono_marks(recipe)
    if family == "m_paper":
        return mature_paper_marks(recipe)
    if family == "f1":
        return f1_marks(recipe)
    if family == "f2":
        return f2_marks(recipe)
    if family == "f3":
        return f3_marks(recipe)
    if recipe["kind"] == "dot":
        return dot_marks(recipe)
    return confetti_marks(recipe)


def build_html(recipe: dict[str, Any]) -> str:
    marks = "\n      ".join(marks_for_recipe(recipe))
    texture = texture_html(recipe)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width={WIDTH}, initial-scale=1" />
  <title>{recipe['slug']}</title>
  <style>
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      width: {WIDTH}px;
      height: {HEIGHT}px;
      overflow: hidden;
      background: {recipe.get('field', recipe.get('top', '#ffffff'))};
    }}
    .canvas {{
      position: relative;
      width: {WIDTH}px;
      height: {HEIGHT}px;
      overflow: hidden;
      background: {background_css(recipe)};
      {extra_css(recipe)}
    }}
    .texture {{
      position: absolute;
      pointer-events: none;
      z-index: 1;
    }}
    .halftone {{
      inset: 0;
      mix-blend-mode: multiply;
    }}
    .fine-grid {{
      inset: 0;
      mix-blend-mode: multiply;
    }}
    .dots-top {{
      left: 0;
      top: 0;
      width: 100%;
      height: 22%;
    }}
    .dots-left {{
      left: 0;
      top: 22%;
      width: 170px;
      height: 78%;
    }}
    .dots-right {{
      right: 0;
      top: 22%;
      width: 170px;
      height: 78%;
    }}
    svg.marks {{
      position: absolute;
      inset: 0;
      z-index: 2;
      width: {WIDTH}px;
      height: {HEIGHT}px;
      display: block;
      pointer-events: none;
    }}
  </style>
</head>
<body>
  <main class="canvas" aria-label="{recipe['slug']} ASO background">
    {texture}
    <svg class="marks" viewBox="0 0 {WIDTH} {HEIGHT}" xmlns="http://www.w3.org/2000/svg">
      {marks}
    </svg>
  </main>
</body>
</html>
"""


def write_html_sources(recipes: list[dict[str, Any]], html_dir: Path) -> list[Path]:
    html_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for recipe in recipes:
        path = html_dir / f"{recipe.get('output_stem', recipe['slug'])}.html"
        path.write_text(build_html(recipe), encoding="utf-8", newline="\n")
        paths.append(path)
    return paths


def render_png(root: Path, html_path: Path, png_path: Path) -> tuple[bool, str]:
    command = [
        sys.executable,
        str(root / "scripts" / "render_html.py"),
        "--html",
        str(html_path),
        "--out",
        str(png_path),
        "--width",
        str(WIDTH),
        "--height",
        str(HEIGHT),
    ]
    result = subprocess.run(
        command,
        cwd=root,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    if result.returncode == 0:
        return True, result.stdout.strip()
    details = "\n".join(part for part in [result.stdout.strip(), result.stderr.strip()] if part)
    return False, details


def render_recipe_files(
    root: Path,
    recipes: list[dict[str, Any]],
    html_dir: Path,
    png_dir: Path,
) -> tuple[list[Path], list[dict[str, str]]]:
    html_paths = write_html_sources(recipes, html_dir)
    rendered: list[Path] = []
    render_errors: list[dict[str, str]] = []

    for recipe, html_path in zip(recipes, html_paths, strict=True):
        stem = recipe.get("output_stem", recipe["slug"])
        png_path = png_dir / f"{stem}.png"
        ok, detail = render_png(root, html_path, png_path)
        if ok:
            rendered.append(png_path)
        else:
            render_errors.append(
                {
                    "recipe": recipe["slug"],
                    "html": rel(root, html_path),
                    "out": rel(root, png_path),
                    "error": detail,
                }
            )
    return rendered, render_errors


def verify_png(path: Path) -> dict[str, Any]:
    from PIL import Image, ImageStat

    with Image.open(path) as image:
        rgba = image.convert("RGBA")
        stat = ImageStat.Stat(rgba.resize((64, 139)))
        stddev = round(sum(stat.stddev[:3]), 3)
        size = [image.width, image.height]
    return {
        "file": path.name,
        "size": size,
        "bytes": path.stat().st_size,
        "nonblank": stddev > 0.5,
        "stddev_sum": stddev,
    }


def create_contact_sheet(root: Path, image_paths: list[Path], out_path: Path) -> dict[str, Any]:
    from PIL import Image, ImageDraw, ImageFont

    columns = 5
    thumb_w = 210
    thumb_h = 455
    label_h = 34
    gutter = 22
    margin = 26
    rows = math.ceil(len(image_paths) / columns)
    sheet_w = margin * 2 + columns * thumb_w + (columns - 1) * gutter
    sheet_h = margin * 2 + rows * (thumb_h + label_h) + (rows - 1) * gutter
    sheet = Image.new("RGB", (sheet_w, sheet_h), "#ffffff")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for index, path in enumerate(image_paths):
        row, col = divmod(index, columns)
        x = margin + col * (thumb_w + gutter)
        y = margin + row * (thumb_h + label_h + gutter)
        with Image.open(path) as image:
            thumb = image.convert("RGB")
            thumb.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
            paste_x = x + (thumb_w - thumb.width) // 2
            paste_y = y + (thumb_h - thumb.height) // 2
            sheet.paste(thumb, (paste_x, paste_y))
        draw.rectangle([x, y, x + thumb_w - 1, y + thumb_h - 1], outline="#d6dde8", width=1)
        label = path.name
        bbox = draw.textbbox((0, 0), label, font=font)
        text_w = bbox[2] - bbox[0]
        draw.text(
            (x + max(0, (thumb_w - text_w) // 2), y + thumb_h + 10),
            label,
            fill="#1B1B1A",
            font=font,
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)
    return {
        "file": rel(root, out_path),
        "size": [sheet.width, sheet.height],
        "bytes": out_path.stat().st_size,
    }


def create_set_strip(root: Path, image_paths: list[Path], out_path: Path) -> dict[str, Any]:
    from PIL import Image, ImageDraw, ImageFont

    thumb_w = 142
    thumb_h = 308
    label_h = 32
    gutter = 18
    margin = 20
    sheet_w = margin * 2 + 8 * thumb_w + 7 * gutter
    sheet_h = margin * 2 + thumb_h + label_h
    sheet = Image.new("RGB", (sheet_w, sheet_h), "#ffffff")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for index, path in enumerate(image_paths):
        x = margin + index * (thumb_w + gutter)
        y = margin
        with Image.open(path) as image:
            thumb = image.convert("RGB")
            thumb.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
            paste_x = x + (thumb_w - thumb.width) // 2
            paste_y = y + (thumb_h - thumb.height) // 2
            sheet.paste(thumb, (paste_x, paste_y))
        draw.rectangle([x, y, x + thumb_w - 1, y + thumb_h - 1], outline="#d6dde8", width=1)
        label = f"{index + 1:02d}"
        bbox = draw.textbbox((0, 0), label, font=font)
        text_w = bbox[2] - bbox[0]
        draw.text(
            (x + (thumb_w - text_w) // 2, y + thumb_h + 10),
            label,
            fill="#1B1B1A",
            font=font,
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)
    return {
        "file": rel(root, out_path),
        "size": [sheet.width, sheet.height],
        "bytes": out_path.stat().st_size,
    }


def install_official_sets(root: Path) -> dict[str, Any]:
    sets_dir = product_info_dir("aso-backgrounds", "sets")
    sets_dir.mkdir(parents=True, exist_ok=True)

    expected_png_names = {f"{index:02d}.png" for index in range(1, 9)}
    set_reports: list[dict[str, Any]] = []
    render_errors: list[dict[str, str]] = []
    verify_errors: list[dict[str, str]] = []

    with tempfile.TemporaryDirectory(prefix="aso-bg-install-") as tmp:
        tmp_root = Path(tmp)
        for set_name, meta in OFFICIAL_SETS.items():
            set_dir = sets_dir / set_name
            set_dir.mkdir(parents=True, exist_ok=True)

            removed_stale_pngs = []
            for existing_png in sorted(set_dir.glob("*.png"), key=lambda path: path.name.lower()):
                if existing_png.name not in expected_png_names:
                    existing_png.unlink()
                    removed_stale_pngs.append(rel(root, existing_png))

            recipes = build_set_recipes(set_name)
            html_dir = tmp_root / set_name / "html"
            rendered, set_render_errors = render_recipe_files(root, recipes, html_dir, set_dir)
            verified, set_verify_errors = verify_pngs(root, rendered)
            write_json(set_dir / "meta.json", meta)

            render_errors.extend(set_render_errors)
            verify_errors.extend(set_verify_errors)
            set_reports.append(
                {
                    "set": set_name,
                    "dir": rel(root, set_dir),
                    "requested": 8,
                    "rendered": len(rendered),
                    "meta": meta,
                    "removed_stale_pngs": removed_stale_pngs,
                    "files": verified,
                    "render_errors": set_render_errors,
                    "verify_errors": set_verify_errors,
                }
            )

    index_result = build_all_sets(sets_dir)
    official_index_entries = [
        item for item in index_result["sets"] if item["name"] in OFFICIAL_SETS
    ]
    official_frame_counts = {
        item["name"]: item["frame_count"] for item in official_index_entries
    }
    complete = (
        not render_errors
        and not verify_errors
        and len(official_index_entries) == len(OFFICIAL_SETS)
        and all(official_frame_counts.get(name) == 8 for name in OFFICIAL_SETS)
    )

    return {
        "status": "completed" if complete else "partial",
        "mode": "install",
        "sets_dir": rel(root, sets_dir),
        "official_sets": list(OFFICIAL_SETS),
        "official_set_count": len(OFFICIAL_SETS),
        "official_frame_counts": official_frame_counts,
        "sets_index": index_result,
        "sets": set_reports,
        "render_errors": render_errors,
        "verify_errors": verify_errors,
    }


def verify_pngs(root: Path, image_paths: list[Path]) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    verified: list[dict[str, Any]] = []
    verify_errors: list[dict[str, str]] = []
    for png_path in image_paths:
        try:
            report = verify_png(png_path)
            report["path"] = rel(root, png_path)
            if report["size"] != [WIDTH, HEIGHT]:
                verify_errors.append(
                    {
                        "file": rel(root, png_path),
                        "error": f"wrong size {report['size']}, expected {[WIDTH, HEIGHT]}",
                    }
                )
            elif not report["nonblank"]:
                verify_errors.append(
                    {
                        "file": rel(root, png_path),
                        "error": f"image appears blank, stddev_sum={report['stddev_sum']}",
                    }
                )
            verified.append(report)
        except Exception as exc:  # noqa: BLE001
            verify_errors.append({"file": rel(root, png_path), "error": str(exc)})
    return verified, verify_errors


def template_recipe(template_key: str) -> dict[str, Any]:
    try:
        return dict(RECIPE_TEMPLATES[template_key])
    except KeyError as exc:
        raise ValueError(f"Unknown recipe template: {template_key}") from exc


def build_set_recipes(set_name: str) -> list[dict[str, Any]]:
    try:
        template_keys = SET_SPECS[set_name]
    except KeyError as exc:
        valid = ", ".join(SET_SPECS)
        raise ValueError(f"Unknown set {set_name!r}. Valid values: {valid}.") from exc

    recipes: list[dict[str, Any]] = []
    watermark_font_available = cjk_font_available()
    for index, template_key in enumerate(template_keys, start=1):
        recipe = template_recipe(template_key)
        recipe["source_slug"] = template_key
        recipe["slug"] = f"{set_name}_{index:02d}_{recipe['color']}"
        recipe["set_name"] = set_name
        recipe["frame_index"] = index
        recipe["output_stem"] = f"{index:02d}"
        recipe["decor_seed"] = f"{set_name}:{index:02d}:{template_key}"
        if recipe["family"] in {"m_mono", "m_paper"}:
            # Không khai chữ chìm trong brand-tokens → bỏ qua, KHÔNG mượn bộ của dự án khác
            if WATERMARK_GLYPHS:
                recipe["watermark_glyph"] = WATERMARK_GLYPHS[(index - 1) % len(WATERMARK_GLYPHS)]
            recipe["watermark_enabled"] = watermark_font_available
        recipes.append(recipe)
    return recipes


def selected_sets(set_name: str | None, render_all: bool) -> list[str]:
    if render_all:
        return list(SET_SPECS)
    if set_name is None:
        return []
    normalized = set_name.strip().lower()
    if normalized not in SET_SPECS:
        valid = ", ".join(SET_SPECS)
        raise ValueError(f"Unknown set {set_name!r}. Valid values: {valid}.")
    return [normalized]


def selected_recipes(only: str | None) -> list[dict[str, Any]]:
    if only is None:
        return RECIPES
    family = only.strip().lower()
    if not family.startswith("f"):
        family = f"f{family}"
    chosen = [recipe for recipe in RECIPES if recipe["family"] == family]
    if not chosen:
        valid = ", ".join(sorted({recipe["family"].upper() for recipe in RECIPES}))
        raise ValueError(f"Unknown family {only!r}. Valid values: {valid}.")
    return chosen


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()

    if args.install:
        if args.sets or args.set_name or args.only or args.contact_sheet:
            print(
                "ERROR: --install cannot be combined with --sets, --set, --only, or --contact-sheet.",
                file=sys.stderr,
            )
            return 2
        install_result = install_official_sets(root)
        print_json(install_result)
        return 0 if install_result["status"] == "completed" else 1

    out_dir = resolve_path(root, args.out_dir)

    if args.sets and args.set_name:
        print("ERROR: Use either --sets or --set, not both.", file=sys.stderr)
        return 2
    if (args.sets or args.set_name) and args.only:
        print("ERROR: --only is for candidate mode and cannot be combined with --sets/--set.", file=sys.stderr)
        return 2

    try:
        set_names = selected_sets(args.set_name, args.sets)
        recipes = [] if set_names else selected_recipes(args.only)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if set_names:
        sets_dir = out_dir / "sets"
        sets_dir.mkdir(parents=True, exist_ok=True)
        set_reports: list[dict[str, Any]] = []
        all_rendered: list[Path] = []
        render_errors: list[dict[str, str]] = []
        verify_errors: list[dict[str, str]] = []
        strip_errors: list[dict[str, str]] = []
        strips: list[dict[str, Any]] = []

        for set_name in set_names:
            set_dir = sets_dir / set_name
            html_dir = set_dir / "html"
            set_dir.mkdir(parents=True, exist_ok=True)
            set_recipes = build_set_recipes(set_name)
            rendered, set_render_errors = render_recipe_files(root, set_recipes, html_dir, set_dir)
            verified, set_verify_errors = verify_pngs(root, rendered)
            strip = None
            if len(rendered) == 8 and not set_render_errors:
                try:
                    strip = create_set_strip(root, rendered, sets_dir / f"_strip_{set_name}.png")
                    strips.append(strip)
                except Exception as exc:  # noqa: BLE001
                    strip_errors.append(
                        {"file": rel(root, sets_dir / f"_strip_{set_name}.png"), "error": str(exc)}
                    )

            all_rendered.extend(rendered)
            render_errors.extend(set_render_errors)
            verify_errors.extend(set_verify_errors)
            set_reports.append(
                {
                    "set": set_name,
                    "requested": 8,
                    "rendered": len(rendered),
                    "dir": rel(root, set_dir),
                    "html_dir": rel(root, html_dir),
                    "strip": strip,
                    "files": verified,
                    "render_errors": set_render_errors,
                    "verify_errors": set_verify_errors,
                }
            )

        print_json(
            {
                "status": "completed"
                if not render_errors and not verify_errors and not strip_errors
                else "partial",
                "mode": "sets",
                "sets_requested": len(set_names),
                "frames_requested": len(set_names) * 8,
                "frames_rendered": len(all_rendered),
                "sets_dir": rel(root, sets_dir),
                "cjk_font_available": cjk_font_available(),
                "strips": strips,
                "sets": set_reports,
                "render_errors": render_errors,
                "verify_errors": verify_errors,
                "strip_errors": strip_errors,
            }
        )
        return 0 if not render_errors and not verify_errors and not strip_errors else 1

    out_dir.mkdir(parents=True, exist_ok=True)
    html_dir = out_dir / "html"
    rendered, render_errors = render_recipe_files(root, recipes, html_dir, out_dir)
    verified, verify_errors = verify_pngs(root, rendered)

    contact_sheet = None
    if args.contact_sheet and rendered:
        try:
            contact_sheet = create_contact_sheet(root, rendered, out_dir / "_contact_sheet.png")
        except Exception as exc:  # noqa: BLE001
            verify_errors.append({"file": rel(root, out_dir / "_contact_sheet.png"), "error": str(exc)})

    print_json(
        {
            "status": "completed" if not render_errors and not verify_errors else "partial",
            "mode": "candidates",
            "requested": len(recipes),
            "rendered": len(rendered),
            "out_dir": rel(root, out_dir),
            "html_dir": rel(root, html_dir),
            "contact_sheet": contact_sheet,
            "files": verified,
            "render_errors": render_errors,
            "verify_errors": verify_errors,
        }
    )
    return 0 if not render_errors and not verify_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
