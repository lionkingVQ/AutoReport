from __future__ import annotations

import argparse
import difflib
import json
import math
import os
import shutil
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


REPO = repo_root()
TESSDATA = REPO / "tools" / "tesseract-langs" / "tessdata"
os.environ["TESSDATA_PREFIX"] = str(TESSDATA)

PSM_VALUES = (6, 11)
COMPONENT_PSM_VALUES = (13, 7)
MATCH_MIN_RATIO = 0.8
DEFAULT_SNAP_AREA_CAP = 6.0
HIGH_CONFIDENCE_MATCH = 0.86
DEFAULT_CROP_PAD_MIN_RATIO = 0.12
DEFAULT_CROP_PAD_MAX_RATIO = 0.45
DEFAULT_FIGMA_SIZE_TOLERANCE = 0.15
CROP_NEIGHBOR_GAP_PX = 4.0
DEFAULT_UI_METRICS = product_info_dir("figma-ui-metrics.json")

def _brand_tokens() -> dict:
    import json as _json
    from pathlib import Path as _Path

    root = _Path(__file__).resolve().parents[2]
    try:
        return _json.loads((product_info_dir("brand-tokens.json")).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


BRAND_TOKENS = _brand_tokens()

# Map locale → gói ngôn ngữ nhận dạng chữ. Đọc brand-tokens: thêm locale mới cho một
# dự án khác không được đòi sửa engine.
LANG_BY_LOCALE = BRAND_TOKENS.get("ocr_lang_by_locale") or {"en": "eng"}


@dataclass
class WordBox:
    text: str
    norm: str
    box: tuple[float, float, float, float]
    conf: float
    line_key: tuple[int, int, int]


@dataclass
class Match:
    ratio: float
    confidence: float
    box: tuple[float, float, float, float]
    words: list[WordBox]
    text: str
    psm: int
    variant: str
    source: str
    component_box: tuple[float, float, float, float] | None
    line_word_count: int


@dataclass
class UiComponentMetric:
    name: str
    family: str
    h_pt: float
    w_pt_median: float | None
    corner_radius_pt: float | None
    count: int


@dataclass
class UiMetrics:
    components: list[UiComponentMetric]
    spacing_scale_pt: list[float]
    radius_scale_pt: list[float]
    base_frame_width_pt: float
    source_path: Path


@dataclass
class FigmaCandidate:
    component: str
    family: str
    h_pt_expected: float
    deviation_pct: float
    corner_radius_pt: float | None
    score: float


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Detect a real UI callout region with OCR plus lightweight CV snap.")
    parser.add_argument("--app-image", required=True, type=Path, help="Original app UI PNG/JPG")
    parser.add_argument("--anchor-text", required=True, help="JSON object mapping locale to visible anchor text")
    parser.add_argument("--region-hint", help='Fallback/narrowing hint as "x,y,w,h", fractions 0-1')
    parser.add_argument("--locale", required=True, help="Locale key, e.g. vi, ja, en, zh-TW")
    parser.add_argument("--brand-json", type=Path, help="Optional brand.json with screenshot_layout.callout crop padding")
    parser.add_argument(
        "--ui-metrics",
        help='Optional Figma UI metrics JSON. Default: products/<MÃ>/product-info/figma-ui-metrics.json when present; use "none" to disable.',
    )
    parser.add_argument("--out-region", required=True, type=Path, help="Output JSON path")
    parser.add_argument("--debug-png", required=True, type=Path, help="Debug PNG path")
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path.resolve() if path.is_absolute() else (REPO / path).resolve()


def fail(message: str, code: int = 1) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return code


def parse_region_hint(value: str | None) -> tuple[float, float, float, float] | None:
    if value is None or not value.strip():
        return None
    parts = [part.strip() for part in value.split(",")]
    if len(parts) != 4:
        raise ValueError('--region-hint must contain exactly 4 comma-separated values: "x,y,w,h"')
    if any(part.endswith("%") for part in parts):
        raise ValueError("--region-hint uses 0-1 fractions, not percent strings")
    x, y, w, h = (float(part) for part in parts)
    if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > 1 or y + h > 1:
        raise ValueError("--region-hint values must be fractions in range 0-1 and stay inside the app image")
    return x, y, w, h


def parse_anchor_text(raw: str, locale: str) -> str:
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("--anchor-text must be a JSON object mapping locale to text")
    candidates = [
        locale,
        locale.replace("_", "-"),
        locale.split("-")[0],
        locale.split("_")[0],
        "default",
        "en",
    ]
    for key in candidates:
        value = data.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def resolve_tesseract() -> Path | None:
    candidates = (
        [REPO / "tools" / "bin" / "tesseract" / "tesseract.exe"]
        if sys.platform == "win32"
        else [REPO / "tools" / "bin" / "tesseract"]
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    for fallback in ("tesseract", "/usr/bin/tesseract"):
        found = shutil.which(fallback)
        if found:
            return Path(found)
        explicit = Path(fallback)
        if explicit.is_file():
            return explicit
    return None


def traineddata_available(lang: str) -> bool:
    parts = [part for part in lang.split("+") if part]
    return all((TESSDATA / f"{part}.traineddata").is_file() for part in parts)


def looks_latin_script(value: str) -> bool:
    letters = [char for char in value if char.isalpha()]
    if not letters:
        return True
    latin = 0
    for char in letters:
        try:
            name = unicodedata.name(char)
        except ValueError:
            name = ""
        if "LATIN" in name:
            latin += 1
    return latin / len(letters) >= 0.7


def resolve_lang(locale: str, anchor: str, flags: list[str]) -> str | None:
    normalized = locale.strip()
    lang = LANG_BY_LOCALE.get(normalized) or LANG_BY_LOCALE.get(normalized.replace("_", "-"))
    if lang is None:
        if looks_latin_script(anchor):
            flags.append(f"lang_fallback:eng:{locale}")
            lang = "eng"
        else:
            flags.append(f"tessdata_missing:{locale}")
            return None
    if not traineddata_available(lang):
        # Thiếu gói nhận dạng chữ → DỪNG kèm tên gói, KHÔNG lặng lẽ tụt về tiếng Anh
        # rồi đọc ra rác. Thêm locale mới mà quên gói là lỗi hay gặp nhất của bước này.
        missing = [part for part in lang.split("+") if part and not (TESSDATA / f"{part}.traineddata").is_file()]
        flags.append(f"tessdata_missing:{locale}:{'+'.join(missing)}")
        return None
    return lang


def normalize_text(value: str) -> str:
    normalized = unicodedata.normalize("NFC", value or "").casefold()
    normalized = "".join(" " if char.isspace() else char for char in normalized)
    normalized = " ".join(normalized.split())
    return normalized


def normalize_for_match(value: str, *, compact: bool = False) -> str:
    value = (value or "").casefold().replace("\u0111", "d").replace("\u0110", "d")
    value = unicodedata.normalize("NFD", value)
    out: list[str] = []
    for char in value:
        category = unicodedata.category(char)
        if category.startswith("M"):
            continue
        if char.isalnum():
            out.append(char)
        elif char.isspace() and not compact:
            out.append(" ")
        elif not compact:
            out.append(" ")
    normalized = "".join(out)
    if compact:
        return "".join(normalized.split())
    return " ".join(normalized.split())


def text_match_ratio(anchor: str, candidate: str, *, use_cjk_join: bool) -> float:
    anchor_norm = normalize_for_match(anchor)
    candidate_norm = normalize_for_match(candidate)
    anchor_compact = normalize_for_match(anchor, compact=True)
    candidate_compact = normalize_for_match(candidate, compact=True)
    if use_cjk_join:
        anchor_norm = anchor_norm.replace(" ", "")
        candidate_norm = candidate_norm.replace(" ", "")
    if not anchor_norm or not candidate_norm or not anchor_compact or not candidate_compact:
        return 0.0

    ratio = difflib.SequenceMatcher(None, anchor_norm, candidate_norm).ratio()
    compact_ratio = difflib.SequenceMatcher(None, anchor_compact, candidate_compact).ratio()
    ratio = max(ratio, compact_ratio)

    if anchor_compact in candidate_compact or candidate_compact in anchor_compact:
        coverage = min(len(anchor_compact), len(candidate_compact)) / max(
            1, max(len(anchor_compact), len(candidate_compact))
        )
        if coverage >= MATCH_MIN_RATIO:
            ratio = max(ratio, coverage)
    return ratio


def compact_anchor_len(anchor: str) -> int:
    return len(normalize_for_match(anchor, compact=True))


def cjk_mode(locale: str, anchor: str) -> bool:
    if locale.startswith("ja") or locale.startswith("zh"):
        return True
    for char in anchor:
        try:
            name = unicodedata.name(char)
        except ValueError:
            continue
        if any(script in name for script in ("CJK", "HIRAGANA", "KATAKANA", "HANGUL")):
            return True
    return False


def box_union(boxes: list[tuple[float, float, float, float]]) -> tuple[float, float, float, float]:
    return (
        min(box[0] for box in boxes),
        min(box[1] for box in boxes),
        max(box[2] for box in boxes),
        max(box[3] for box in boxes),
    )


def weighted_confidence(words: list[WordBox]) -> float:
    total_area = 0.0
    weighted = 0.0
    for word in words:
        x0, y0, x1, y1 = word.box
        area = max(1.0, (x1 - x0) * (y1 - y0))
        conf = min(100.0, max(0.0, word.conf))
        weighted += area * conf
        total_area += area
    if total_area <= 0.0:
        return 0.0
    return weighted / total_area / 100.0


def parse_ocr_words(
    data: dict[str, list[Any]],
    scale: float,
    offset: tuple[float, float] = (0.0, 0.0),
) -> list[WordBox]:
    words: list[WordBox] = []
    count = len(data.get("text", []))
    offset_x, offset_y = offset
    for index in range(count):
        text = str(data["text"][index] or "").strip()
        if not text:
            continue
        try:
            conf = float(data.get("conf", ["-1"])[index])
        except (TypeError, ValueError):
            conf = -1.0
        if conf < 0:
            continue
        try:
            x = float(data["left"][index]) / scale + offset_x
            y = float(data["top"][index]) / scale + offset_y
            w = float(data["width"][index]) / scale
            h = float(data["height"][index]) / scale
            block = int(data.get("block_num", [0])[index])
            par = int(data.get("par_num", [0])[index])
            line = int(data.get("line_num", [0])[index])
        except (TypeError, ValueError, KeyError, IndexError):
            continue
        if w <= 0 or h <= 0:
            continue
        words.append(
            WordBox(
                text=text,
                norm=normalize_text(text),
                box=(x, y, x + w, y + h),
                conf=conf,
                line_key=(block, par, line),
            )
        )
    return words


def sequence_text(words: list[WordBox], use_cjk_join: bool) -> tuple[str, str]:
    raw = "".join(word.text for word in words) if use_cjk_join else " ".join(word.text for word in words)
    norm = normalize_text(raw)
    if use_cjk_join:
        norm = norm.replace(" ", "")
    return raw, norm


def find_matches(
    words: list[WordBox],
    anchor: str,
    *,
    psm: int,
    use_cjk_join: bool,
    variant: str,
    source: str = "full",
    component_box: tuple[float, float, float, float] | None = None,
) -> list[Match]:
    if not normalize_for_match(anchor, compact=True):
        return []

    by_line: dict[tuple[int, int, int], list[WordBox]] = {}
    for word in words:
        by_line.setdefault(word.line_key, []).append(word)

    matches: list[Match] = []
    for line_words in by_line.values():
        ordered = sorted(line_words, key=lambda item: (item.box[0], item.box[1]))
        n = len(ordered)
        for start in range(n):
            for end in range(start + 1, n + 1):
                candidate_words = ordered[start:end]
                raw_text, candidate_norm = sequence_text(candidate_words, use_cjk_join)
                if not candidate_norm:
                    continue
                ratio = text_match_ratio(anchor, raw_text, use_cjk_join=use_cjk_join)
                if ratio < MATCH_MIN_RATIO:
                    continue
                if ratio >= MATCH_MIN_RATIO:
                    box_words = [
                        word for word in candidate_words if normalize_for_match(word.text, compact=True)
                    ] or candidate_words
                    conf = weighted_confidence(box_words)
                    combined = min(1.0, max(0.0, 0.35 * conf + 0.65 * ratio))
                    matches.append(
                        Match(
                            ratio=ratio,
                            confidence=combined,
                            box=box_union([word.box for word in box_words]),
                            words=box_words,
                            text=raw_text,
                            psm=psm,
                            variant=variant,
                            source=source,
                            component_box=component_box,
                            line_word_count=n,
                        )
                    )
    return matches


def hint_box_px(hint: tuple[float, float, float, float], size: tuple[int, int]) -> tuple[float, float, float, float]:
    w, h = size
    x, y, bw, bh = hint
    return x * w, y * h, (x + bw) * w, (y + bh) * h


def box_center(box: tuple[float, float, float, float]) -> tuple[float, float]:
    return (box[0] + box[2]) / 2.0, (box[1] + box[3]) / 2.0


def distance_to_hint(box: tuple[float, float, float, float], hint: tuple[float, float, float, float]) -> float:
    cx, cy = box_center(box)
    hx0, hy0, hx1, hy1 = hint
    if hx0 <= cx <= hx1 and hy0 <= cy <= hy1:
        return 0.0
    dx = max(hx0 - cx, 0.0, cx - hx1)
    dy = max(hy0 - cy, 0.0, cy - hy1)
    diag = math.hypot(max(1.0, hx1 - hx0), max(1.0, hy1 - hy0))
    return math.hypot(dx, dy) / diag


def add_flag(flags: list[str], flag: str) -> None:
    if flag not in flags:
        flags.append(flag)


def match_target_box(match: Match) -> tuple[float, float, float, float]:
    return match.component_box or match.box


def box_iou(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    x0 = max(a[0], b[0])
    y0 = max(a[1], b[1])
    x1 = min(a[2], b[2])
    y1 = min(a[3], b[3])
    inter = max(0.0, x1 - x0) * max(0.0, y1 - y0)
    if inter <= 0.0:
        return 0.0
    area_a = max(1.0, (a[2] - a[0]) * (a[3] - a[1]))
    area_b = max(1.0, (b[2] - b[0]) * (b[3] - b[1]))
    return inter / (area_a + area_b - inter)


def box_area(box: tuple[float, float, float, float]) -> float:
    return max(1.0, (box[2] - box[0]) * (box[3] - box[1]))


def box_width(box: tuple[float, float, float, float]) -> float:
    return max(1.0, box[2] - box[0])


def box_height(box: tuple[float, float, float, float]) -> float:
    return max(1.0, box[3] - box[1])


def box_intersection_area(
    a: tuple[float, float, float, float],
    b: tuple[float, float, float, float],
) -> float:
    x0 = max(a[0], b[0])
    y0 = max(a[1], b[1])
    x1 = min(a[2], b[2])
    y1 = min(a[3], b[3])
    return max(0.0, x1 - x0) * max(0.0, y1 - y0)


def box_contains(
    outer: tuple[float, float, float, float],
    inner: tuple[float, float, float, float],
    *,
    tolerance: float = 0.0,
) -> bool:
    return (
        outer[0] <= inner[0] + tolerance
        and outer[1] <= inner[1] + tolerance
        and outer[2] >= inner[2] - tolerance
        and outer[3] >= inner[3] - tolerance
    )


def box_edge_gap(
    a: tuple[float, float, float, float],
    b: tuple[float, float, float, float],
) -> float:
    dx = max(a[0] - b[2], b[0] - a[2], 0.0)
    dy = max(a[1] - b[3], b[1] - a[3], 0.0)
    return math.hypot(dx, dy)


def overlap_length_1d(a0: float, a1: float, b0: float, b1: float) -> float:
    return max(0.0, min(a1, b1) - max(a0, b0))


def overlap_ratio_1d(a0: float, a1: float, b0: float, b1: float) -> float:
    overlap = overlap_length_1d(a0, a1, b0, b1)
    return overlap / max(1.0, min(a1 - a0, b1 - b0))


def distinct_match_count(matches: list[Match]) -> int:
    clusters: list[tuple[float, float, float, float]] = []
    for match in sorted(matches, key=lambda item: -item.confidence):
        box = match_target_box(match)
        cx, cy = box_center(box)
        duplicate = False
        for existing in clusters:
            ex, ey = box_center(existing)
            if box_iou(box, existing) >= 0.45 or (abs(cx - ex) <= 12.0 and abs(cy - ey) <= 12.0):
                duplicate = True
                break
        if not duplicate:
            clusters.append(box)
    return len(clusters)


def choose_match(
    matches: list[Match],
    hint: tuple[float, float, float, float] | None,
    image_size: tuple[int, int],
    flags: list[str],
    *,
    prefer_large_exact: bool = False,
) -> Match | None:
    if not matches:
        return None
    if hint is not None:
        hint_px = hint_box_px(hint, image_size)
        return sorted(
            matches,
            key=lambda item: (
                distance_to_hint(match_target_box(item), hint_px),
                item.source != "component",
                -item.confidence,
                -item.ratio,
            ),
        )[0]

    distinct_count = distinct_match_count(matches)
    if distinct_count > 1:
        add_flag(flags, f"anchor_ambiguous:{distinct_count}")

    component_matches = [
        match
        for match in matches
        if match.source == "component" and match.confidence >= 0.58 and match.ratio >= MATCH_MIN_RATIO
    ]
    pool = component_matches or matches
    if prefer_large_exact:
        exact_pool = [match for match in pool if match.ratio >= 0.98]
        if exact_pool:
            pool = exact_pool
            chosen = sorted(
                pool,
                key=lambda item: (-box_area(match_target_box(item)), match_target_box(item)[1], -item.confidence),
            )[0]
        else:
            chosen = sorted(
                pool,
                key=lambda item: (-item.confidence, -item.ratio, match_target_box(item)[1], match_target_box(item)[0]),
            )[0]
    else:
        chosen = sorted(
            pool,
            key=lambda item: (-item.confidence, -item.ratio, match_target_box(item)[1], match_target_box(item)[0]),
        )[0]
    if distinct_count > 1:
        chosen.confidence = max(0.0, chosen.confidence - 0.1)
    return chosen


def edge_map(image: Image.Image) -> np.ndarray:
    arr = np.asarray(image.convert("RGB")).astype(np.float32)
    gray = arr.mean(2)
    gy = np.abs(np.diff(gray, axis=0, prepend=gray[:1]))
    gx = np.abs(np.diff(gray, axis=1, prepend=gray[:, :1]))
    chroma = arr.max(2) - arr.min(2)
    edge = gx + gy + 0.25 * chroma
    maximum = float(edge.max())
    return edge / maximum if maximum > 0 else edge


def runs(mask: np.ndarray, join: int = 8, min_len: int = 1) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    i = 0
    n = int(mask.shape[0])
    while i < n:
        if bool(mask[i]):
            j = i
            while j < n:
                if bool(mask[j]):
                    j += 1
                    continue
                lookahead = mask[j : min(n, j + join)]
                if lookahead.size and bool(lookahead.any()):
                    j += 1
                    continue
                break
            if j - i >= min_len:
                out.append((i, min(j, n)))
            i = j
        else:
            i += 1
    return out


def best_overlap_run(runs_: list[tuple[int, int]], start: float, end: float, center: float) -> tuple[int, int] | None:
    if not runs_:
        return None

    def score(run: tuple[int, int]) -> tuple[float, float]:
        r0, r1 = run
        overlap = max(0.0, min(float(r1), end) - max(float(r0), start))
        if r0 <= center <= r1:
            distance = 0.0
        else:
            distance = min(abs(center - r0), abs(center - r1))
        return (-overlap, distance)

    return sorted(runs_, key=score)[0]


def cluster_runs_around(
    runs_: list[tuple[int, int]],
    start: float,
    end: float,
    *,
    gap_limit: int,
) -> tuple[int, int] | None:
    overlapping = [index for index, run in enumerate(runs_) if max(run[0], start) <= min(run[1], end)]
    if not overlapping:
        center = (start + end) / 2.0
        picked = best_overlap_run(runs_, start, end, center)
        if picked is None:
            return None
        left = right = runs_.index(picked)
    else:
        left = min(overlapping)
        right = max(overlapping)

    while left > 0 and runs_[left][0] - runs_[left - 1][1] <= gap_limit:
        left -= 1
    while right + 1 < len(runs_) and runs_[right + 1][0] - runs_[right][1] <= gap_limit:
        right += 1
    return runs_[left][0], runs_[right][1]


def expand_to_inline_visual_component(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    ocr_box: tuple[float, float, float, float],
    *,
    snap_area_cap: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    img_w, img_h = image.size
    sx0, sy0, sx1, sy1 = subject_box
    ox0, oy0, ox1, oy1 = ocr_box
    subject_w = max(1.0, sx1 - sx0)
    subject_h = max(1.0, sy1 - sy0)
    ocr_w = max(1.0, ox1 - ox0)
    ocr_h = max(1.0, oy1 - oy0)
    short = max(1.0, min(subject_w, subject_h))
    margin_x = max(48.0, min(img_w * 0.18, ocr_w * 0.8))
    margin_y = max(28.0, min(img_h * 0.06, subject_h * 0.9))
    wx0 = max(0, int(math.floor(min(sx0, ox0) - margin_x)))
    wy0 = max(0, int(math.floor(min(sy0, oy0) - margin_y)))
    wx1 = min(img_w, int(math.ceil(max(sx1, ox1) + margin_x)))
    wy1 = min(img_h, int(math.ceil(max(sy1, oy1) + margin_y)))
    if wx1 <= wx0 or wy1 <= wy0:
        return subject_box

    edge = edge_map(image.crop((wx0, wy0, wx1, wy1)))
    local_sx0, local_sx1 = sx0 - wx0, sx1 - wx0
    local_sy0, local_sy1 = sy0 - wy0, sy1 - wy0
    local_ox0, local_ox1 = ox0 - wx0, ox1 - wx0
    local_oy0, local_oy1 = oy0 - wy0, oy1 - wy0
    band_pad = max(10, round(short * 0.45))
    band_y0 = max(0, int(math.floor(min(local_sy0, local_oy0) - band_pad)))
    band_y1 = min(edge.shape[0], int(math.ceil(max(local_sy1, local_oy1) + band_pad)))
    if band_y1 <= band_y0:
        return subject_box

    col_profile = edge[band_y0:band_y1, :].mean(axis=0)
    col_threshold = max(0.012, min(0.08, float(np.percentile(col_profile, 84)) * 0.72))
    col_runs = runs(col_profile > col_threshold, join=max(3, round(short * 0.04)), min_len=2)
    gap_limit = max(18, min(32, round(short * 0.42)))
    picked_cols = cluster_runs_around(
        col_runs,
        min(local_sx0, local_ox0),
        max(local_sx1, local_ox1),
        gap_limit=gap_limit,
    )
    if picked_cols is None:
        return subject_box
    cx0, cx1 = picked_cols

    row_profile = edge[:, max(0, cx0) : min(edge.shape[1], cx1)].mean(axis=1)
    row_threshold = max(0.012, min(0.08, float(np.percentile(row_profile, 84)) * 0.72))
    row_runs = runs(row_profile > row_threshold, join=max(3, round(short * 0.06)), min_len=2)
    picked_rows = cluster_runs_around(
        row_runs,
        min(local_sy0, local_oy0),
        max(local_sy1, local_oy1),
        gap_limit=max(10, round(short * 0.30)),
    )
    if picked_rows is None:
        return subject_box
    cy0, cy1 = picked_rows

    pad = max(2, round(min(img_w, img_h) * 0.0035))
    candidate = (
        max(0.0, min(sx0, ox0, float(wx0 + cx0 - pad))),
        max(0.0, min(sy0, oy0, float(wy0 + cy0 - pad))),
        min(float(img_w), max(sx1, ox1, float(wx0 + cx1 + pad))),
        min(float(img_h), max(sy1, oy1, float(wy0 + cy1 + pad))),
    )
    candidate = expand_box_pixels(candidate, image.size, pad=max(5.0, short * 0.20))
    if candidate[0] > ox0 or candidate[1] > oy0 or candidate[2] < ox1 or candidate[3] < oy1:
        return subject_box
    candidate_area = max(1.0, (candidate[2] - candidate[0]) * (candidate[3] - candidate[1]))
    ocr_area = max(1.0, ocr_w * ocr_h)
    if candidate_area > snap_area_cap * ocr_area:
        return subject_box
    current_area = max(1.0, subject_w * subject_h)
    if candidate_area > current_area * 1.08 or candidate[0] < sx0 or candidate[1] < sy0 or candidate[2] > sx1 or candidate[3] > sy1:
        add_flag(flags, "snap_inline_visual")
        return candidate
    return subject_box


def expand_to_wide_outline_component(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    ocr_box: tuple[float, float, float, float],
    *,
    snap_area_cap: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    img_w, img_h = image.size
    ox0, oy0, ox1, oy1 = ocr_box
    ocr_w = max(1.0, ox1 - ox0)
    ocr_h = max(1.0, oy1 - oy0)
    if ocr_w < img_w * 0.30:
        return subject_box

    margin_x = max(120.0, min(img_w * 0.45, ocr_w * 0.95))
    margin_y = max(48.0, min(img_h * 0.08, ocr_h * 1.8))
    wx0 = max(0, int(math.floor(ox0 - margin_x)))
    wy0 = max(0, int(math.floor(oy0 - margin_y)))
    wx1 = min(img_w, int(math.ceil(ox1 + margin_x)))
    wy1 = min(img_h, int(math.ceil(oy1 + margin_y)))
    if wx1 <= wx0 or wy1 <= wy0:
        return subject_box

    edge = edge_map(image.crop((wx0, wy0, wx1, wy1)))
    local_oy0, local_oy1 = oy0 - wy0, oy1 - wy0
    row_profile = edge.mean(axis=1)
    row_threshold = max(0.01, min(0.07, float(np.percentile(row_profile, 84)) * 0.70))
    row_indexes = np.where(row_profile > row_threshold)[0]
    if row_indexes.size == 0:
        return subject_box

    top_candidates = row_indexes[row_indexes < local_oy0]
    bottom_candidates = row_indexes[row_indexes > local_oy1]
    if top_candidates.size == 0 or bottom_candidates.size == 0:
        return subject_box
    top = int(top_candidates[-1])
    bottom = int(bottom_candidates[0])
    if bottom - top < ocr_h * 0.95 or bottom - top > max(160.0, ocr_h * 3.0):
        return subject_box

    top_band = edge[max(0, top - 2) : min(edge.shape[0], top + 3), :]
    bottom_band = edge[max(0, bottom - 2) : min(edge.shape[0], bottom + 3), :]
    if not top_band.size or not bottom_band.size:
        return subject_box
    col_profile = np.maximum(top_band.max(axis=0), bottom_band.max(axis=0))
    col_threshold = max(0.01, min(0.07, float(np.percentile(col_profile, 84)) * 0.70))
    col_runs = runs(col_profile > col_threshold, join=max(12, round(ocr_h * 0.55)), min_len=max(24, round(ocr_w * 0.30)))
    local_ox0, local_ox1 = ox0 - wx0, ox1 - wx0
    picked_cols = cluster_runs_around(
        col_runs,
        local_ox0,
        local_ox1,
        gap_limit=max(18, round(ocr_h * 0.45)),
    )
    if picked_cols is None:
        return subject_box

    pad = max(3, round(min(img_w, img_h) * 0.004))
    cx0, cx1 = picked_cols
    candidate = (
        max(0.0, float(wx0 + cx0 - pad)),
        max(0.0, min(subject_box[1], float(wy0 + top - pad))),
        min(float(img_w), float(wx0 + cx1 + pad)),
        min(float(img_h), max(subject_box[3], float(wy0 + bottom + pad))),
    )
    if candidate[0] > ox0 or candidate[1] > oy0 or candidate[2] < ox1 or candidate[3] < oy1:
        return subject_box
    candidate_area = max(1.0, (candidate[2] - candidate[0]) * (candidate[3] - candidate[1]))
    ocr_area = max(1.0, ocr_w * ocr_h)
    if candidate_area > snap_area_cap * ocr_area:
        return subject_box
    if box_iou(candidate, subject_box) < 0.98:
        add_flag(flags, "snap_outline_rect")
        return candidate
    return subject_box


def pad_box(
    box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    pad_ratio: float = 0.018,
) -> tuple[float, float, float, float]:
    w, h = image_size
    x0, y0, x1, y1 = box
    pad = max(4.0, min(w, h) * pad_ratio)
    return max(0.0, x0 - pad), max(0.0, y0 - pad), min(float(w), x1 + pad), min(float(h), y1 + pad)


def expand_box_pixels(
    box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    pad: float,
) -> tuple[float, float, float, float]:
    w, h = image_size
    x0, y0, x1, y1 = box
    return max(0.0, x0 - pad), max(0.0, y0 - pad), min(float(w), x1 + pad), min(float(h), y1 + pad)


def parse_crop_params(brand_json: Path | None) -> tuple[float, float, float]:
    if brand_json is None:
        return DEFAULT_CROP_PAD_MIN_RATIO, DEFAULT_CROP_PAD_MAX_RATIO, DEFAULT_FIGMA_SIZE_TOLERANCE
    data = read_json(resolve_path(brand_json))
    callout = (
        data.get("screenshot_layout", {}).get("callout", {})
        if isinstance(data, dict) and isinstance(data.get("screenshot_layout"), dict)
        else {}
    )
    if not isinstance(callout, dict):
        return DEFAULT_CROP_PAD_MIN_RATIO, DEFAULT_CROP_PAD_MAX_RATIO, DEFAULT_FIGMA_SIZE_TOLERANCE
    min_ratio = float(callout.get("crop_pad_min_ratio", DEFAULT_CROP_PAD_MIN_RATIO))
    max_ratio = float(callout.get("crop_pad_max_ratio", DEFAULT_CROP_PAD_MAX_RATIO))
    figma_size_tolerance = float(callout.get("figma_size_tolerance", DEFAULT_FIGMA_SIZE_TOLERANCE))
    if min_ratio < 0 or max_ratio < min_ratio:
        raise ValueError("brand.json callout crop padding must satisfy 0 <= crop_pad_min_ratio <= crop_pad_max_ratio")
    if not 0 < figma_size_tolerance < 1:
        raise ValueError("brand.json callout figma_size_tolerance must satisfy 0 < figma_size_tolerance < 1")
    return min_ratio, max_ratio, figma_size_tolerance


def warn(message: str) -> None:
    print(f"WARNING: {message}", file=sys.stderr)


def parse_positive_float(value: Any) -> float | None:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(parsed) or parsed <= 0:
        return None
    return parsed


def parse_nullable_float(value: Any) -> float | None:
    if value is None:
        return None
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def load_ui_metrics(raw_value: str | None) -> UiMetrics | None:
    if raw_value is not None and raw_value.strip().lower() in {"none", "off", "false", "0"}:
        return None
    path = resolve_path(Path(raw_value)) if raw_value else DEFAULT_UI_METRICS
    if not path.is_file():
        if raw_value:
            warn(f"UI metrics file does not exist; using legacy callout detection: {path}")
        return None
    try:
        data = read_json(path)
        if not isinstance(data, dict):
            raise ValueError("top-level JSON must be an object")
        raw_components = data.get("components")
        if not isinstance(raw_components, dict):
            raise ValueError("components must be an object")
        components: list[UiComponentMetric] = []
        for name, raw_component in raw_components.items():
            if not isinstance(raw_component, dict):
                continue
            family = raw_component.get("family")
            h_pt = parse_positive_float(raw_component.get("h_pt"))
            if not isinstance(name, str) or not isinstance(family, str) or h_pt is None:
                continue
            w_pt = parse_positive_float(raw_component.get("w_pt_median"))
            corner_radius_pt = parse_nullable_float(raw_component.get("corner_radius_pt"))
            if corner_radius_pt is not None and corner_radius_pt > 512:
                corner_radius_pt = h_pt / 2.0
            try:
                count = int(raw_component.get("count", 1))
            except (TypeError, ValueError):
                count = 1
            components.append(
                UiComponentMetric(
                    name=name,
                    family=family,
                    h_pt=h_pt,
                    w_pt_median=w_pt,
                    corner_radius_pt=corner_radius_pt,
                    count=max(1, count),
                )
            )

        family_summary = data.get("family_summary")
        if isinstance(family_summary, dict):
            existing = {(component.family, round(component.h_pt, 3)) for component in components}
            for family, summary in family_summary.items():
                if not isinstance(family, str) or not isinstance(summary, dict):
                    continue
                common = summary.get("h_pt_common")
                if not isinstance(common, list):
                    continue
                for item in common:
                    if not isinstance(item, list) or not item:
                        continue
                    h_pt = parse_positive_float(item[0])
                    if h_pt is None or (family, round(h_pt, 3)) in existing:
                        continue
                    try:
                        count = int(item[1]) if len(item) > 1 else 1
                    except (TypeError, ValueError):
                        count = 1
                    components.append(
                        UiComponentMetric(
                            name=f"{family}:h{h_pt:g}",
                            family=family,
                            h_pt=h_pt,
                            w_pt_median=None,
                            corner_radius_pt=None,
                            count=max(1, count),
                        )
                    )
                    existing.add((family, round(h_pt, 3)))
        if not components:
            raise ValueError("no usable component metrics")

        spacing_scale_pt = sorted(
            {
                parsed
                for value in data.get("spacing_scale_pt", [])
                if (parsed := parse_positive_float(value)) is not None
            }
        )
        radius_scale_pt = sorted(
            {
                parsed
                for value in data.get("radius_scale_pt", [])
                if (parsed := parse_nullable_float(value)) is not None and parsed >= 0
            }
        )
        meta = data.get("_meta") if isinstance(data.get("_meta"), dict) else {}
        base_frame_width_pt = parse_positive_float(meta.get("base_frame_width_pt")) or 390.0
        return UiMetrics(
            components=components,
            spacing_scale_pt=spacing_scale_pt,
            radius_scale_pt=radius_scale_pt,
            base_frame_width_pt=base_frame_width_pt,
            source_path=path,
        )
    except Exception as exc:
        warn(f"Could not parse UI metrics ({path}); using legacy callout detection: {exc}")
        return None


def screenshot_scale_px_per_pt(image_size: tuple[int, int]) -> float:
    width, _ = image_size
    return 3.0 if width >= 1000 else 2.0


def box_size_pt(box: tuple[float, float, float, float], scale_px_per_pt: float) -> tuple[float, float]:
    x0, y0, x1, y1 = box
    return max(1.0, x1 - x0) / scale_px_per_pt, max(1.0, y1 - y0) / scale_px_per_pt


def infer_candidate_families(
    subject_box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    scale_px_per_pt: float,
) -> list[str]:
    _, img_h = image_size
    sx0, sy0, sx1, sy1 = subject_box
    width_pt, height_pt = box_size_pt(subject_box, scale_px_per_pt)
    aspect = width_pt / max(1.0, height_pt)
    y0_fraction = sy0 / max(1.0, float(img_h))
    families: list[str] = []
    if y0_fraction >= 0.86 and height_pt < 34.0 and 1.2 <= aspect <= 4.8:
        # Đáy màn = bottom navigation: ưu tiên nav_item (icon+label) hơn tab_item trong content
        families.extend(["nav_item", "tab_item", "tab_bar"])
    elif aspect >= 5.6 and height_pt >= 30.0:
        families.extend(["input", "segmented", "top_nav", "button"])
    elif height_pt <= 26.0:
        families.extend(["badge", "chip", "button", "other_component"])
    else:
        families.extend(["button", "chip", "badge", "tab_item", "segmented", "input", "other_component"])
    for family in ("button", "input", "tab_item", "badge", "segmented", "other_component"):
        if family not in families:
            families.append(family)
    return families


def choose_figma_candidate(
    metrics: UiMetrics,
    subject_box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    *,
    scale_px_per_pt: float,
    family_filter: set[str] | None = None,
) -> FigmaCandidate | None:
    width_pt, height_pt = box_size_pt(subject_box, scale_px_per_pt)
    aspect = width_pt / max(1.0, height_pt)
    family_order = infer_candidate_families(subject_box, image_size, scale_px_per_pt)
    prefer_tab_only = family_order[0] in ("nav_item", "tab_item") and "tab_bar" in family_order[:3]
    # Đáy màn + metrics có nav_item → khoá cứng vào nav_item (icon+label), không cho tab content 40pt thắng vì gần chiều cao hơn
    bottom_nav_lock = (
        family_order[0] == "nav_item"
        and any(c.family == "nav_item" for c in metrics.components)
    )
    scored: list[FigmaCandidate] = []
    for component in metrics.components:
        if family_filter is not None and component.family not in family_filter:
            continue
        if prefer_tab_only and component.family not in {"nav_item", "tab_item", "tab_bar"}:
            continue
        if bottom_nav_lock and component.family != "nav_item":
            continue
        family_rank = family_order.index(component.family) if component.family in family_order else len(family_order)
        deviation = abs(height_pt - component.h_pt) / max(component.h_pt, 1e-6)
        if component.w_pt_median:
            expected_aspect = component.w_pt_median / max(component.h_pt, 1e-6)
            aspect_penalty = abs(math.log(max(aspect, 1e-6) / max(expected_aspect, 1e-6)))
        else:
            aspect_penalty = 0.18
        count_bonus = min(0.06, math.log(component.count + 1.0) * 0.01)
        score = deviation + aspect_penalty * 0.25 + family_rank * 0.035 - count_bonus
        scored.append(
            FigmaCandidate(
                component=component.name,
                family=component.family,
                h_pt_expected=component.h_pt,
                deviation_pct=deviation * 100.0,
                corner_radius_pt=component.corner_radius_pt,
                score=score,
            )
        )
    if not scored:
        return None
    return sorted(scored, key=lambda item: (item.score, item.deviation_pct, item.component))[0]


def edge_expansion_support(
    edge: np.ndarray,
    band: tuple[float, float, float, float],
    reference_box: tuple[float, float, float, float],
) -> float:
    height, width = edge.shape
    x0, y0, x1, y1 = band
    rx0, ry0, rx1, ry1 = reference_box
    ix0 = max(0, min(width, int(math.floor(x0))))
    iy0 = max(0, min(height, int(math.floor(y0))))
    ix1 = max(0, min(width, int(math.ceil(x1))))
    iy1 = max(0, min(height, int(math.ceil(y1))))
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    values = edge[iy0:iy1, ix0:ix1]
    if values.size == 0:
        return 0.0
    ref_x0 = max(0, min(width, int(math.floor(rx0))))
    ref_y0 = max(0, min(height, int(math.floor(ry0))))
    ref_x1 = max(0, min(width, int(math.ceil(rx1))))
    ref_y1 = max(0, min(height, int(math.ceil(ry1))))
    ref_values = edge[ref_y0:ref_y1, ref_x0:ref_x1]
    ref_mean = float(ref_values.mean()) if ref_values.size else 0.0
    row_profile = values.mean(axis=1)
    threshold = max(0.006, min(0.04, max(ref_mean * 0.25, float(np.percentile(row_profile, 84)) * 0.62)))
    active_rows = float(np.count_nonzero(row_profile > threshold)) / max(1.0, float(row_profile.shape[0]))
    return float(values.mean()) + active_rows * 0.04 + float(values.max()) * 0.02


def normalize_subject_with_figma_prior(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    candidate: FigmaCandidate | None,
    *,
    scale_px_per_pt: float,
    tolerance: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    if candidate is None or candidate.family not in ("tab_item", "nav_item"):
        return subject_box
    sx0, sy0, sx1, sy1 = subject_box
    current_h = max(1.0, sy1 - sy0)
    target_h = candidate.h_pt_expected * scale_px_per_pt
    if current_h >= target_h * (1.0 - tolerance) or target_h > current_h * 1.8:
        return subject_box
    _, img_h = image.size
    x_pad = max(8.0, (sx1 - sx0) * 0.10)
    edge = edge_map(image)
    options: list[tuple[float, tuple[float, float, float, float]]] = []
    up = (sx0, max(0.0, sy1 - target_h), sx1, sy1)
    up_band = (sx0 - x_pad, up[1], sx1 + x_pad, sy0)
    options.append((edge_expansion_support(edge, up_band, subject_box) + 0.012, up))
    down = (sx0, sy0, sx1, min(float(img_h), sy0 + target_h))
    down_band = (sx0 - x_pad, sy1, sx1 + x_pad, down[3])
    options.append((edge_expansion_support(edge, down_band, subject_box), down))
    best_score, best_box = sorted(options, key=lambda item: item[0], reverse=True)[0]
    if best_box[3] - best_box[1] < target_h * 0.92 or best_score < 0.018:
        return subject_box
    add_flag(flags, f"subject_normalized:{candidate.family}")
    img_w, img_h = image.size
    return (
        max(0.0, best_box[0]),
        max(0.0, best_box[1]),
        min(float(img_w), best_box[2]),
        min(float(img_h), best_box[3]),
    )


def figma_match_payload(candidate: FigmaCandidate) -> dict[str, Any]:
    return {
        "component": candidate.component,
        "family": candidate.family,
        "h_pt_expected": round(candidate.h_pt_expected, 1),
        "deviation_pct": round(candidate.deviation_pct, 1),
    }


def nearest_spacing_at_least(spacing_scale_pt: list[float], value_pt: float) -> float | None:
    if not spacing_scale_pt:
        return None
    for step in sorted(spacing_scale_pt):
        if step >= value_pt:
            return step
    return max(spacing_scale_pt)


def neighbor_gap_px(metrics: UiMetrics | None, scale_px_per_pt: float) -> float:
    if metrics is None or not metrics.spacing_scale_pt:
        return 4.0 * scale_px_per_pt
    gap_pt = 4.0 if any(abs(step - 4.0) < 1e-6 for step in metrics.spacing_scale_pt) else min(metrics.spacing_scale_pt)
    return gap_pt * scale_px_per_pt


def boxes_overlap_1d(a0: float, a1: float, b0: float, b1: float, tolerance: float = 0.0) -> bool:
    return max(a0, b0) <= min(a1, b1) + tolerance


def close_to_same_subject(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> bool:
    ax, ay = box_center(a)
    bx, by = box_center(b)
    return box_iou(a, b) > 0.35 or (abs(ax - bx) < 8.0 and abs(ay - by) < 8.0)


def word_compact_text(word: WordBox) -> str:
    return normalize_for_match(word.text, compact=True)


def word_matches_anchor(
    word: WordBox,
    anchor_box: tuple[float, float, float, float],
    match_words: list[WordBox],
) -> bool:
    word_box = word.box
    word_area = box_area(word_box)
    if box_intersection_area(word_box, anchor_box) / word_area >= 0.72:
        return True
    wx, wy = box_center(word_box)
    for anchor_word in match_words:
        ax, ay = box_center(anchor_word.box)
        if box_iou(word_box, anchor_word.box) >= 0.45:
            return True
        if abs(wx - ax) <= 8.0 and abs(wy - ay) <= 8.0:
            return True
    return False


def is_word_like_neighbor(word: WordBox) -> bool:
    compact = word_compact_text(word)
    if not compact:
        return False
    if len(compact) >= 2 and word.conf >= 35.0:
        return True
    return len(compact) >= 3


def same_text_row(
    anchor_box: tuple[float, float, float, float],
    word_box: tuple[float, float, float, float],
    *,
    tolerance: float,
) -> bool:
    anchor_h = box_height(anchor_box)
    word_h = box_height(word_box)
    if overlap_ratio_1d(anchor_box[1], anchor_box[3], word_box[1], word_box[3]) >= 0.32:
        return True
    _, anchor_y = box_center(anchor_box)
    _, word_y = box_center(word_box)
    return abs(anchor_y - word_y) <= max(tolerance, max(anchor_h, word_h) * 0.62)


def clamp_subject_to_anchor_word_neighbors(
    subject_box: tuple[float, float, float, float],
    anchor_box: tuple[float, float, float, float],
    match_words: list[WordBox],
    all_words: list[WordBox],
    *,
    ui_metrics: UiMetrics | None,
    scale_px_per_pt: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    if not all_words:
        return subject_box
    sx0, sy0, sx1, sy1 = subject_box
    ax0, ay0, ax1, ay1 = anchor_box
    stop_gap = neighbor_gap_px(ui_metrics, scale_px_per_pt)
    row_tolerance = max(stop_gap, box_height(anchor_box) * 0.55)
    new_x0 = sx0
    new_x1 = sx1

    for word in all_words:
        if word_matches_anchor(word, anchor_box, match_words) or not is_word_like_neighbor(word):
            continue
        wx0, wy0, wx1, wy1 = word.box
        if not same_text_row(anchor_box, word.box, tolerance=row_tolerance):
            continue
        if wx0 >= ax1 - stop_gap * 0.25 and wx0 < sx1 + stop_gap:
            new_x1 = min(new_x1, max(ax1, wx0 - stop_gap))
        elif wx1 <= ax0 + stop_gap * 0.25 and wx1 > sx0 - stop_gap:
            new_x0 = max(new_x0, min(ax0, wx1 + stop_gap))

    if new_x1 <= ax1:
        new_x1 = ax1
    if new_x0 >= ax0:
        new_x0 = ax0
    if new_x1 - new_x0 < max(8.0, box_width(anchor_box) * 0.92):
        return subject_box
    if abs(new_x0 - sx0) >= 1.0 or abs(new_x1 - sx1) >= 1.0:
        add_flag(flags, "subject_clamped_by_word_neighbor")
        return new_x0, sy0, new_x1, sy1
    return subject_box


def dilate_mask(mask: np.ndarray, size: int = 5) -> np.ndarray:
    if mask.size == 0:
        return mask
    mask_image = Image.fromarray((mask.astype(np.uint8) * 255), mode="L")
    return np.asarray(mask_image.filter(ImageFilter.MaxFilter(size))) > 0


def small_visual_component_boxes(
    image: Image.Image,
    search_box: tuple[float, float, float, float],
    *,
    max_h: float,
    max_side: float,
) -> list[tuple[float, float, float, float]]:
    img_w, img_h = image.size
    wx0 = max(0, int(math.floor(search_box[0])))
    wy0 = max(0, int(math.floor(search_box[1])))
    wx1 = min(img_w, int(math.ceil(search_box[2])))
    wy1 = min(img_h, int(math.ceil(search_box[3])))
    if wx1 <= wx0 or wy1 <= wy0:
        return []
    crop = image.crop((wx0, wy0, wx1, wy1))
    arr = np.asarray(crop.convert("RGB")).astype(np.float32)
    lum = arr.mean(axis=2)
    chroma = arr.max(axis=2) - arr.min(axis=2)
    edge = edge_map(crop)
    edge_threshold = max(0.10, min(0.25, float(np.percentile(edge, 92)) * 0.85))
    mask = ((chroma >= 35.0) & (lum >= 25.0) & (lum <= 248.0)) | (edge > edge_threshold)
    mask = dilate_mask(mask, size=5)
    boxes = connected_component_boxes(
        mask,
        min_area=12,
        min_w=3,
        min_h=3,
        max_h=max(4, int(math.ceil(max_h))),
        min_aspect=0.10,
        max_aspect=4.5,
        min_fill=0.04,
    )
    out: list[tuple[float, float, float, float]] = []
    for x0, y0, x1, y1 in boxes:
        candidate = (float(wx0 + x0), float(wy0 + y0), float(wx0 + x1), float(wy0 + y1))
        if max(box_width(candidate), box_height(candidate)) <= max_side:
            out.append(candidate)
    return dedupe_boxes(out)


def component_overlaps_word_like_neighbor(
    component: tuple[float, float, float, float],
    all_words: list[WordBox],
    anchor_box: tuple[float, float, float, float],
    match_words: list[WordBox],
) -> bool:
    component_area = box_area(component)
    for word in all_words:
        if word_matches_anchor(word, anchor_box, match_words) or not is_word_like_neighbor(word):
            continue
        intersection = box_intersection_area(component, word.box)
        if intersection / component_area >= 0.18 or intersection / box_area(word.box) >= 0.18:
            return True
    return False


def union_with_non_wordlike_ocr(
    component: tuple[float, float, float, float],
    all_words: list[WordBox],
    anchor_box: tuple[float, float, float, float],
    match_words: list[WordBox],
    *,
    subject_h: float,
) -> tuple[float, float, float, float]:
    boxes = [component]
    for word in all_words:
        if word_matches_anchor(word, anchor_box, match_words) or is_word_like_neighbor(word):
            continue
        if box_intersection_area(component, word.box) <= 0.0:
            continue
        if box_height(word.box) <= subject_h * 0.72 and max(box_width(word.box), box_height(word.box)) <= subject_h * 0.82:
            boxes.append(word.box)
    return box_union(boxes)


def merge_subject_satellites(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    anchor_box: tuple[float, float, float, float],
    match_words: list[WordBox],
    all_words: list[WordBox],
    *,
    scale_px_per_pt: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    subject_h = box_height(subject_box)
    satellite_gap = 8.0 * scale_px_per_pt
    search = (
        subject_box[0] - satellite_gap - 4.0,
        subject_box[1] - satellite_gap - 4.0,
        subject_box[2] + satellite_gap + 4.0,
        subject_box[3] + satellite_gap + 4.0,
    )
    current = subject_box
    merged: list[tuple[float, float, float, float]] = []
    for component in small_visual_component_boxes(
        image,
        search,
        max_h=subject_h * 0.72,
        max_side=subject_h * 0.86,
    ):
        if box_contains(current, component, tolerance=2.0):
            continue
        if component_overlaps_word_like_neighbor(component, all_words, anchor_box, match_words):
            continue
        candidate = union_with_non_wordlike_ocr(component, all_words, anchor_box, match_words, subject_h=subject_h)
        if box_height(candidate) > subject_h * 0.76 or max(box_width(candidate), box_height(candidate)) > subject_h * 0.92:
            continue
        if box_edge_gap(current, candidate) > satellite_gap + 2.0:
            continue
        if overlap_ratio_1d(current[1], current[3], candidate[1], candidate[3]) < 0.20 and box_edge_gap(current, candidate) > satellite_gap * 0.55:
            continue
        merged.append(candidate)
        current = box_union([current, candidate])

    if merged:
        add_flag(flags, f"satellite_merged:{len(merged)}")
    return current


def visual_activity(image: Image.Image) -> np.ndarray:
    arr = np.asarray(image.convert("RGB")).astype(np.float32)
    chroma = arr.max(axis=2) - arr.min(axis=2)
    return np.maximum(edge_map(image), (chroma / 255.0) * 0.75)


def color_fill_ratio(image: Image.Image, box: tuple[float, float, float, float]) -> float:
    x0 = max(0, int(math.floor(box[0])))
    y0 = max(0, int(math.floor(box[1])))
    x1 = min(image.width, int(math.ceil(box[2])))
    y1 = min(image.height, int(math.ceil(box[3])))
    if x1 <= x0 or y1 <= y0:
        return 0.0
    arr = np.asarray(image.crop((x0, y0, x1, y1)).convert("RGB")).astype(np.float32)
    lum = arr.mean(axis=2)
    chroma = arr.max(axis=2) - arr.min(axis=2)
    filled = (chroma >= 45.0) & (lum >= 30.0) & (lum <= 245.0)
    return float(np.count_nonzero(filled)) / max(1.0, float(filled.size))


def visual_extent_around_anchor(
    image: Image.Image,
    anchor_box: tuple[float, float, float, float],
    search_box: tuple[float, float, float, float],
    *,
    scale_px_per_pt: float,
) -> tuple[float, float, float, float] | None:
    img_w, img_h = image.size
    wx0 = max(0, int(math.floor(search_box[0])))
    wy0 = max(0, int(math.floor(search_box[1])))
    wx1 = min(img_w, int(math.ceil(search_box[2])))
    wy1 = min(img_h, int(math.ceil(search_box[3])))
    if wx1 <= wx0 or wy1 <= wy0:
        return None
    activity = visual_activity(image.crop((wx0, wy0, wx1, wy1)))
    col_profile = activity.max(axis=0)
    row_profile = activity.max(axis=1)
    col_threshold = max(0.05, min(0.18, float(np.percentile(col_profile, 80)) * 0.75))
    row_threshold = max(0.05, min(0.18, float(np.percentile(row_profile, 80)) * 0.75))
    join = max(4, round(scale_px_per_pt * 2.0))
    gap = max(7, round(scale_px_per_pt * 3.0))
    col_runs = runs(col_profile > col_threshold, join=join, min_len=max(3, round(scale_px_per_pt * 1.5)))
    row_runs = runs(row_profile > row_threshold, join=join, min_len=max(3, round(scale_px_per_pt * 1.5)))
    local_ax0, local_ay0 = anchor_box[0] - wx0, anchor_box[1] - wy0
    local_ax1, local_ay1 = anchor_box[2] - wx0, anchor_box[3] - wy0
    picked_cols = cluster_runs_around(col_runs, local_ax0, local_ax1, gap_limit=gap)
    picked_rows = cluster_runs_around(row_runs, local_ay0, local_ay1, gap_limit=max(gap, round(scale_px_per_pt * 12.0)))
    if picked_cols is None or picked_rows is None:
        return None
    return (
        float(wx0 + picked_cols[0]),
        float(wy0 + picked_rows[0]),
        float(wx0 + picked_cols[1]),
        float(wy0 + picked_rows[1]),
    )


def bottom_nav_like(
    box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    scale_px_per_pt: float,
) -> bool:
    family_order = infer_candidate_families(box, image_size, scale_px_per_pt)
    return bool(family_order and family_order[0] == "nav_item")


def normalize_bottom_nav_visual_subject(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    anchor_box: tuple[float, float, float, float],
    *,
    scale_px_per_pt: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    if not (bottom_nav_like(anchor_box, image.size, scale_px_per_pt) or bottom_nav_like(subject_box, image.size, scale_px_per_pt)):
        return subject_box
    if color_fill_ratio(image, subject_box) > 0.18 and box_width(subject_box) > box_width(anchor_box) * 1.12:
        return subject_box
    img_w, img_h = image.size
    margin_x = max(12.0 * scale_px_per_pt, box_width(anchor_box) * 0.22)
    up = max(30.0 * scale_px_per_pt, box_height(anchor_box) * 2.2)
    down = max(6.0 * scale_px_per_pt, box_height(anchor_box) * 0.35)
    search_box = (
        max(0.0, anchor_box[0] - margin_x),
        max(0.0, anchor_box[1] - up),
        min(float(img_w), anchor_box[2] + margin_x),
        min(float(img_h), anchor_box[3] + down),
    )
    visual = visual_extent_around_anchor(image, anchor_box, search_box, scale_px_per_pt=scale_px_per_pt)
    if visual is None:
        return subject_box
    vx0, vy0, vx1, vy1 = visual
    visual_h_pt = (vy1 - vy0) / max(1.0, scale_px_per_pt)
    if visual_h_pt < 28.0 or visual_h_pt > 64.0:
        return subject_box
    slop = max(1.0, scale_px_per_pt * 0.75)
    candidate = (
        max(0.0, vx0 - slop),
        max(0.0, vy0 - slop),
        min(float(img_w), vx1 + slop),
        min(float(img_h), vy1 + slop),
    )
    if box_iou(candidate, subject_box) < 0.98:
        add_flag(flags, "subject_normalized:nav_item")
        add_flag(flags, "subject_centered_visual")
    return candidate


def trim_outline_text_subject(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    anchor_box: tuple[float, float, float, float],
    *,
    scale_px_per_pt: float,
    flags: list[str],
) -> tuple[float, float, float, float]:
    if "snap_outline_rect" not in flags:
        return subject_box
    img_w, _ = image.size
    if box_width(subject_box) >= img_w * 0.65 or box_height(subject_box) <= box_height(anchor_box) * 2.0:
        return subject_box
    margin_x = max(2.0 * scale_px_per_pt, box_width(anchor_box) * 0.02)
    margin_top = max(4.0 * scale_px_per_pt, box_height(anchor_box) * 0.25)
    margin_bottom = max(8.0 * scale_px_per_pt, box_height(anchor_box) * 0.45)
    search_box = (
        anchor_box[0] - margin_x,
        anchor_box[1] - margin_top,
        anchor_box[2] + margin_x,
        anchor_box[3] + margin_bottom,
    )
    visual = visual_extent_around_anchor(image, anchor_box, search_box, scale_px_per_pt=scale_px_per_pt)
    if visual is None:
        return subject_box
    vx0, vy0, vx1, vy1 = visual
    if vx1 - vx0 < box_width(anchor_box) * 0.80 or vy1 - vy0 < box_height(anchor_box) * 0.70:
        return subject_box
    slop_x = max(1.0, scale_px_per_pt)
    slop_y = max(1.0, scale_px_per_pt * 0.75)
    candidate = (
        max(0.0, min(anchor_box[0], vx0) - slop_x),
        max(0.0, min(anchor_box[1], vy0) - slop_y),
        min(float(image.width), max(anchor_box[2], vx1) + slop_x),
        min(float(image.height), max(anchor_box[3], vy1) + slop_y),
    )
    if box_height(candidate) < box_height(subject_box) * 0.82:
        add_flag(flags, "subject_trimmed_to_anchor_visual")
        return candidate
    return subject_box


def crop_padding_box(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    *,
    neighbor_boxes: list[tuple[float, float, float, float]],
    min_ratio: float,
    max_ratio: float,
    ui_metrics: UiMetrics | None = None,
    scale_px_per_pt: float = 3.0,
    flags: list[str],
) -> tuple[tuple[float, float, float, float], float]:
    img_w, img_h = image.size
    x0, y0, x1, y1 = subject_box
    subject_short = max(1.0, min(x1 - x0, y1 - y0))
    if ui_metrics is not None and ui_metrics.spacing_scale_pt:
        target_min_pt = (subject_short / scale_px_per_pt) * min_ratio
        spacing_pt = nearest_spacing_at_least(ui_metrics.spacing_scale_pt, target_min_pt)
        min_pad = max(1.0, (spacing_pt or target_min_pt) * scale_px_per_pt)
    else:
        min_pad = max(8.0, subject_short * min_ratio)
    max_pad = max(min_pad, subject_short * max_ratio)
    stop_gap_px = neighbor_gap_px(ui_metrics, scale_px_per_pt)

    axis_tolerance = subject_short * 0.75
    side_caps = {
        "left": max(0.0, x0),
        "right": max(0.0, float(img_w) - x1),
        "top": max(0.0, y0),
        "bottom": max(0.0, float(img_h) - y1),
    }
    edge_clamped = any(value < max_pad for value in side_caps.values())
    neighbor_clamped = False
    for neighbor in neighbor_boxes:
        if close_to_same_subject(subject_box, neighbor):
            continue
        nx0, ny0, nx1, ny1 = neighbor
        if boxes_overlap_1d(y0, y1, ny0, ny1, axis_tolerance):
            if nx1 <= x0:
                side_caps["left"] = min(side_caps["left"], max(0.0, x0 - nx1 - stop_gap_px))
                neighbor_clamped = True
            elif nx0 >= x1:
                side_caps["right"] = min(side_caps["right"], max(0.0, nx0 - x1 - stop_gap_px))
                neighbor_clamped = True
        if boxes_overlap_1d(x0, x1, nx0, nx1, axis_tolerance):
            if ny1 <= y0:
                side_caps["top"] = min(side_caps["top"], max(0.0, y0 - ny1 - stop_gap_px))
                neighbor_clamped = True
            elif ny0 >= y1:
                side_caps["bottom"] = min(side_caps["bottom"], max(0.0, ny0 - y1 - stop_gap_px))
                neighbor_clamped = True

    visual_caps = visual_neighbor_side_caps(image, subject_box, max_pad=max_pad, stop_gap_px=stop_gap_px)
    for side, cap in visual_caps.items():
        if cap < side_caps[side]:
            side_caps[side] = cap
            neighbor_clamped = True

    pad_x = min(max_pad, side_caps["left"], side_caps["right"])
    pad_y = min(max_pad, side_caps["top"], side_caps["bottom"])
    if edge_clamped:
        add_flag(flags, "crop_pad_clamped_by_edge")
    if neighbor_clamped:
        add_flag(flags, "crop_pad_clamped_by_neighbor")
    if pad_x < max_pad or pad_y < max_pad:
        add_flag(flags, "crop_pad_symmetric_clamped")

    crop_box = (
        max(0.0, x0 - pad_x),
        max(0.0, y0 - pad_y),
        min(float(img_w), x1 + pad_x),
        min(float(img_h), y1 + pad_y),
    )
    return crop_box, min(pad_x, pad_y) / subject_short


def visual_neighbor_side_caps(
    image: Image.Image,
    subject_box: tuple[float, float, float, float],
    *,
    max_pad: float,
    stop_gap_px: float = CROP_NEIGHBOR_GAP_PX,
) -> dict[str, float]:
    edge = edge_map(image)
    height, width = edge.shape
    x0, y0, x1, y1 = subject_box
    short = max(1.0, min(x1 - x0, y1 - y0))
    tolerance = max(4, round(short * 0.16))
    search = max(1, round(max_pad + stop_gap_px + tolerance))
    caps = {
        "left": max_pad,
        "right": max_pad,
        "top": max_pad,
        "bottom": max_pad,
    }

    def threshold(values: np.ndarray) -> float:
        if values.size == 0:
            return 1.0
        return max(0.012, min(0.08, float(np.percentile(values, 88)) * 0.72))

    band_y0 = max(0, int(math.floor(y0 - tolerance)))
    band_y1 = min(height, int(math.ceil(y1 + tolerance)))
    band_x0 = max(0, int(math.floor(x0 - tolerance)))
    band_x1 = min(width, int(math.ceil(x1 + tolerance)))

    if band_y1 > band_y0:
        right_start = min(width, int(math.ceil(x1 + 3)))
        right_end = min(width, right_start + search)
        right_values = edge[band_y0:band_y1, right_start:right_end]
        if right_values.size:
            profile = right_values.mean(axis=0)
            edge_indexes = np.where(profile > threshold(profile))[0]
            if edge_indexes.size:
                caps["right"] = min(caps["right"], max(0.0, float(edge_indexes[0]) + 3.0 - stop_gap_px))

        left_end = max(0, int(math.floor(x0 - 3)))
        left_start = max(0, left_end - search)
        left_values = edge[band_y0:band_y1, left_start:left_end]
        if left_values.size:
            profile = left_values.mean(axis=0)[::-1]
            edge_indexes = np.where(profile > threshold(profile))[0]
            if edge_indexes.size:
                caps["left"] = min(caps["left"], max(0.0, float(edge_indexes[0]) + 3.0 - stop_gap_px))

    if band_x1 > band_x0:
        bottom_start = min(height, int(math.ceil(y1 + 3)))
        bottom_end = min(height, bottom_start + search)
        bottom_values = edge[bottom_start:bottom_end, band_x0:band_x1]
        if bottom_values.size:
            profile = bottom_values.mean(axis=1)
            edge_indexes = np.where(profile > threshold(profile))[0]
            if edge_indexes.size:
                caps["bottom"] = min(caps["bottom"], max(0.0, float(edge_indexes[0]) + 3.0 - stop_gap_px))

        top_end = max(0, int(math.floor(y0 - 3)))
        top_start = max(0, top_end - search)
        top_values = edge[top_start:top_end, band_x0:band_x1]
        if top_values.size:
            profile = top_values.mean(axis=1)[::-1]
            edge_indexes = np.where(profile > threshold(profile))[0]
            if edge_indexes.size:
                caps["top"] = min(caps["top"], max(0.0, float(edge_indexes[0]) + 3.0 - stop_gap_px))

    return caps


def fixed_binarize(image: Image.Image, threshold: int = 200) -> Image.Image:
    gray = ImageOps.grayscale(image)
    return gray.point(lambda pixel: 255 if pixel > threshold else 0).convert("RGB")


def adaptive_binarize(image: Image.Image, radius: int = 18, offset: int = 9) -> Image.Image:
    gray = ImageOps.grayscale(image)
    background = gray.filter(ImageFilter.BoxBlur(radius))
    gray_arr = np.asarray(gray).astype(np.int16)
    bg_arr = np.asarray(background).astype(np.int16)
    out = np.where(gray_arr > bg_arr - offset, 255, 0).astype(np.uint8)
    return Image.fromarray(out, mode="L").convert("RGB")


def full_ocr_variants(image: Image.Image) -> list[tuple[str, Image.Image]]:
    gray = ImageOps.grayscale(image)
    binary = fixed_binarize(gray, threshold=200)
    adaptive = adaptive_binarize(gray)
    return [
        ("autocontrast", ImageOps.autocontrast(gray).convert("RGB")),
        ("invert", ImageOps.invert(gray).convert("RGB")),
        ("binarize", binary),
        ("binarize_invert", ImageOps.invert(binary).convert("RGB")),
        ("adaptive_binarize", adaptive),
        ("adaptive_binarize_invert", ImageOps.invert(adaptive).convert("RGB")),
    ]


def image_to_words(
    pytesseract_module: Any,
    output_type: Any,
    image: Image.Image,
    *,
    lang: str,
    psm: int,
    scale: float,
    offset: tuple[float, float] = (0.0, 0.0),
) -> list[WordBox]:
    scaled = image.resize((round(image.width * scale), round(image.height * scale)), Image.Resampling.LANCZOS)
    data = pytesseract_module.image_to_data(
        scaled,
        lang=lang,
        config=f"--psm {psm}",
        output_type=output_type,
    )
    return parse_ocr_words(data, scale, offset=offset)


def collect_full_image_matches(
    pytesseract_module: Any,
    output_type: Any,
    image: Image.Image,
    *,
    anchor: str,
    lang: str,
    use_cjk_join: bool,
    variant: str,
    word_sink: list[WordBox] | None = None,
) -> list[Match]:
    matches: list[Match] = []
    for psm in PSM_VALUES:
        words = image_to_words(
            pytesseract_module,
            output_type,
            image,
            lang=lang,
            psm=psm,
            scale=2.0,
        )
        if word_sink is not None:
            word_sink.extend(words)
        matches.extend(
            find_matches(
                words,
                anchor,
                psm=psm,
                use_cjk_join=use_cjk_join,
                variant=variant,
            )
        )
    return matches


def best_unhinted_match(matches: list[Match]) -> Match | None:
    if not matches:
        return None
    return sorted(matches, key=lambda item: (-item.confidence, -item.ratio, match_target_box(item)[1], match_target_box(item)[0]))[0]


def should_run_component_ocr(matches: list[Match], anchor: str) -> bool:
    best = best_unhinted_match(matches)
    anchor_len = compact_anchor_len(anchor)
    if best is None:
        return anchor_len <= 12
    return best.confidence < 0.70 and anchor_len <= 12


def should_run_more_variants(matches: list[Match], anchor: str) -> bool:
    if any(match.source == "component" and match.ratio >= MATCH_MIN_RATIO for match in matches):
        return False
    best = best_unhinted_match(matches)
    if best is None:
        return True
    return best.confidence < 0.72


def connected_component_boxes(
    mask: np.ndarray,
    *,
    min_area: int,
    min_w: int,
    min_h: int,
    max_h: int,
    min_aspect: float,
    max_aspect: float,
    min_fill: float,
) -> list[tuple[float, float, float, float]]:
    height, width = mask.shape
    seen = np.zeros(mask.shape, dtype=bool)
    boxes: list[tuple[float, float, float, float]] = []

    for y in range(height):
        starts = np.where(mask[y] & ~seen[y])[0]
        for start_x_value in starts:
            start_x = int(start_x_value)
            if seen[y, start_x] or not mask[y, start_x]:
                continue
            stack = [(start_x, y)]
            seen[y, start_x] = True
            min_x = max_x = start_x
            min_y = max_y = y
            area = 0
            while stack:
                x, current_y = stack.pop()
                area += 1
                min_x = min(min_x, x)
                max_x = max(max_x, x)
                min_y = min(min_y, current_y)
                max_y = max(max_y, current_y)
                for next_y in (current_y - 1, current_y, current_y + 1):
                    if next_y < 0 or next_y >= height:
                        continue
                    for next_x in (x - 1, x, x + 1):
                        if next_x < 0 or next_x >= width or seen[next_y, next_x] or not mask[next_y, next_x]:
                            continue
                        seen[next_y, next_x] = True
                        stack.append((next_x, next_y))

            box_w = max_x - min_x + 1
            box_h = max_y - min_y + 1
            if area < min_area or box_w < min_w or box_h < min_h or box_h > max_h:
                continue
            aspect = box_w / max(1.0, box_h)
            fill = area / max(1.0, box_w * box_h)
            if aspect < min_aspect or aspect > max_aspect or fill < min_fill:
                continue
            boxes.append((float(min_x), float(min_y), float(max_x + 1), float(max_y + 1)))

    return boxes


def dedupe_boxes(boxes: list[tuple[float, float, float, float]]) -> list[tuple[float, float, float, float]]:
    deduped: list[tuple[float, float, float, float]] = []
    for box in sorted(boxes, key=lambda item: (-box_area(item), item[1], item[0])):
        if any(box_iou(box, existing) >= 0.68 for existing in deduped):
            continue
        deduped.append(box)
    return deduped


def component_containing_ocr(
    component_boxes: list[tuple[float, float, float, float]],
    ocr_box: tuple[float, float, float, float],
    *,
    snap_area_cap: float,
) -> tuple[float, float, float, float] | None:
    ox0, oy0, ox1, oy1 = ocr_box
    ocr_area = max(1.0, (ox1 - ox0) * (oy1 - oy0))
    candidates: list[tuple[float, tuple[float, float, float, float]]] = []
    for box in component_boxes:
        x0, y0, x1, y1 = box
        if x0 > ox0 + 3 or y0 > oy0 + 3 or x1 < ox1 - 3 or y1 < oy1 - 3:
            continue
        area = box_area(box)
        if area > snap_area_cap * ocr_area:
            continue
        candidates.append((area, box))
    if not candidates:
        return None
    return sorted(candidates, key=lambda item: item[0])[0][1]


def detect_filled_components(image: Image.Image) -> list[tuple[float, float, float, float]]:
    arr = np.asarray(image.convert("RGB")).astype(np.int16)
    lum = arr.mean(axis=2)
    chroma = arr.max(axis=2) - arr.min(axis=2)
    height, width = lum.shape

    color_mask = ((chroma >= 45) & (lum >= 30) & (lum <= 245)) | ((chroma < 45) & (lum >= 65) & (lum <= 205))
    light_mask = (lum >= 225) & (lum <= 252) & (chroma <= 18)
    boxes = connected_component_boxes(
        color_mask,
        min_area=max(500, int(width * height * 0.00016)),
        min_w=max(90, int(width * 0.075)),
        min_h=max(42, int(height * 0.016)),
        max_h=max(150, int(height * 0.09)),
        min_aspect=1.45,
        max_aspect=7.5,
        min_fill=0.52,
    )
    boxes.extend(
        connected_component_boxes(
            light_mask,
            min_area=max(1000, int(width * height * 0.00030)),
            min_w=max(120, int(width * 0.10)),
            min_h=max(40, int(height * 0.016)),
            max_h=max(170, int(height * 0.075)),
            min_aspect=1.30,
            max_aspect=12.0,
            min_fill=0.35,
        )
    )

    return dedupe_boxes(boxes)


def inset_box_pixels(
    box: tuple[float, float, float, float],
    image_size: tuple[int, int],
    inset: float,
) -> tuple[float, float, float, float]:
    img_w, img_h = image_size
    x0, y0, x1, y1 = box
    return (
        max(0.0, min(float(img_w), x0 + inset)),
        max(0.0, min(float(img_h), y0 + inset)),
        max(0.0, min(float(img_w), x1 - inset)),
        max(0.0, min(float(img_h), y1 - inset)),
    )


def component_ocr_variants(
    image: Image.Image,
    box: tuple[float, float, float, float],
) -> list[tuple[str, Image.Image, tuple[float, float]]]:
    variants: list[tuple[str, Image.Image, tuple[float, float]]] = []
    short = max(1.0, min(box[2] - box[0], box[3] - box[1]))
    for label, source_box in [
        ("inner", inset_box_pixels(box, image.size, min(5.0, short * 0.06))),
        ("tight", box),
    ]:
        left, top, right, bottom = (int(round(value)) for value in source_box)
        if right <= left or bottom <= top:
            continue
        crop = image.crop((left, top, right, bottom))
        gray = ImageOps.grayscale(crop)
        variants.append((label, gray.convert("RGB"), (float(left), float(top))))
        variants.append((f"{label}_invert", ImageOps.invert(gray).convert("RGB"), (float(left), float(top))))
    return variants


def collect_component_matches(
    pytesseract_module: Any,
    output_type: Any,
    image: Image.Image,
    *,
    anchor: str,
    lang: str,
    hint: tuple[float, float, float, float] | None,
    use_cjk_join: bool,
    component_boxes: list[tuple[float, float, float, float]] | None = None,
) -> list[Match]:
    boxes = component_boxes if component_boxes is not None else detect_filled_components(image)
    if not boxes:
        return []
    hint_px = hint_box_px(hint, image.size) if hint is not None else None
    if hint_px is not None:
        boxes = sorted(boxes, key=lambda box: distance_to_hint(box, hint_px))[:5]
    else:
        boxes = boxes[:8]

    ocr_lang = "eng" if looks_latin_script(anchor) and traineddata_available("eng") else lang
    matches: list[Match] = []
    for index, box in enumerate(boxes):
        component_box = box
        for crop_variant, crop_image, offset in component_ocr_variants(image, box):
            for psm in COMPONENT_PSM_VALUES:
                words = image_to_words(
                    pytesseract_module,
                    output_type,
                    crop_image,
                    lang=ocr_lang,
                    psm=psm,
                    scale=4.0,
                    offset=offset,
                )
                matches.extend(
                    find_matches(
                        words,
                        anchor,
                        psm=psm,
                        use_cjk_join=use_cjk_join,
                        variant=f"component_{crop_variant}:{index}",
                        source="component",
                        component_box=component_box,
                    )
                )
    return matches


def snap_to_component(
    image: Image.Image,
    ocr_box: tuple[float, float, float, float],
    *,
    hint_px: tuple[float, float, float, float] | None = None,
    snap_area_cap: float,
    flags: list[str],
) -> tuple[tuple[float, float, float, float], bool]:
    img_w, img_h = image.size
    x0, y0, x1, y1 = ocr_box
    box_w = max(1.0, x1 - x0)
    box_h = max(1.0, y1 - y0)
    margin_x = max(box_w * 2.8, img_w * 0.08)
    margin_y = max(box_h * 2.6, img_h * 0.035)
    wx0 = max(0, int(math.floor(x0 - margin_x)))
    wy0 = max(0, int(math.floor(y0 - margin_y)))
    wx1 = min(img_w, int(math.ceil(x1 + margin_x)))
    wy1 = min(img_h, int(math.ceil(y1 + margin_y)))
    if hint_px is not None:
        hx0, hy0, hx1, hy1 = hint_px
        hint_w = max(1.0, hx1 - hx0)
        hint_h = max(1.0, hy1 - hy0)
        expanded_hint = (
            max(0.0, hx0 - hint_w * 0.08),
            max(0.0, hy0 - hint_h * 0.35),
            min(float(img_w), hx1 + hint_w * 0.08),
            min(float(img_h), hy1 + hint_h * 0.35),
        )
        if expanded_hint[0] <= x0 <= expanded_hint[2] and expanded_hint[1] <= y0 <= expanded_hint[3]:
            wx0 = max(wx0, int(math.floor(expanded_hint[0])))
            wy0 = max(wy0, int(math.floor(expanded_hint[1])))
            wx1 = min(wx1, int(math.ceil(expanded_hint[2])))
            wy1 = min(wy1, int(math.ceil(expanded_hint[3])))
    if wx1 <= wx0 or wy1 <= wy0:
        add_flag(flags, "snap_failed:empty_window")
        return pad_box(ocr_box, image.size), False

    crop = image.crop((wx0, wy0, wx1, wy1))
    edge = edge_map(crop)
    row_profile = edge.sum(axis=1)
    row_profile = row_profile / (float(row_profile.max()) + 1e-6)
    row_threshold = max(0.045, min(0.18, float(np.percentile(row_profile, 78))))
    row_runs = runs(row_profile > row_threshold, join=max(8, round(box_h * 0.45)), min_len=max(5, round(box_h * 0.5)))
    local_y0 = y0 - wy0
    local_y1 = y1 - wy0
    local_cy = (local_y0 + local_y1) / 2.0
    picked_row = best_overlap_run(row_runs, local_y0, local_y1, local_cy)
    if picked_row is None:
        add_flag(flags, "snap_failed:no_row")
        fallback = pad_box(ocr_box, image.size)
        had_inline = "snap_inline_visual" in flags
        had_outline = "snap_outline_rect" in flags
        expanded = expand_to_inline_visual_component(
            image,
            fallback,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        expanded = expand_to_wide_outline_component(
            image,
            expanded,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        return expanded, ("snap_inline_visual" in flags and not had_inline) or (
            "snap_outline_rect" in flags and not had_outline
        )

    ry0, ry1 = picked_row
    band = edge[ry0:ry1, :]
    col_profile = band.sum(axis=0)
    col_profile = col_profile / (float(col_profile.max()) + 1e-6)
    col_threshold = max(0.04, min(0.16, float(np.percentile(col_profile, 76))))
    if box_w >= img_w * 0.42:
        col_join = max(8, round(box_w * 0.25))
    else:
        col_join = max(5, round(box_w * 0.045))
    col_runs = runs(col_profile > col_threshold, join=col_join, min_len=max(8, round(box_w * 0.35)))
    local_x0 = x0 - wx0
    local_x1 = x1 - wx0
    local_cx = (local_x0 + local_x1) / 2.0
    picked_col = best_overlap_run(col_runs, local_x0, local_x1, local_cx)
    if picked_col is None:
        add_flag(flags, "snap_failed:no_col")
        fallback = pad_box(ocr_box, image.size)
        had_inline = "snap_inline_visual" in flags
        had_outline = "snap_outline_rect" in flags
        expanded = expand_to_inline_visual_component(
            image,
            fallback,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        expanded = expand_to_wide_outline_component(
            image,
            expanded,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        return expanded, ("snap_inline_visual" in flags and not had_inline) or (
            "snap_outline_rect" in flags and not had_outline
        )

    cx0, cx1 = picked_col
    pad = max(4, round(min(img_w, img_h) * 0.006))
    snap = (
        max(0.0, float(wx0 + cx0 - pad)),
        max(0.0, float(wy0 + ry0 - pad)),
        min(float(img_w), float(wx0 + cx1 + pad)),
        min(float(img_h), float(wy0 + ry1 + pad)),
    )
    if hint_px is not None:
        hx0, hy0, hx1, hy1 = hint_px
        hint_w = max(1.0, hx1 - hx0)
        hint_h = max(1.0, hy1 - hy0)
        clipped = (
            max(snap[0], hx0 - hint_w * 0.03),
            max(snap[1], hy0 - hint_h * 0.25),
            min(snap[2], hx1 + hint_w * 0.03),
            min(snap[3], hy1 + hint_h * 0.25),
        )
        if clipped[0] <= x0 and clipped[1] <= y0 and clipped[2] >= x1 and clipped[3] >= y1:
            snap = clipped

    if snap[0] > x0 or snap[1] > y0 or snap[2] < x1 or snap[3] < y1:
        snap = (
            max(0.0, min(snap[0], x0) - pad),
            max(0.0, min(snap[1], y0) - pad),
            min(float(img_w), max(snap[2], x1) + pad),
            min(float(img_h), max(snap[3], y1) + pad),
        )
        add_flag(flags, "snap_expanded_to_ocr")

    snap = expand_to_inline_visual_component(
        image,
        snap,
        ocr_box,
        snap_area_cap=snap_area_cap,
        flags=flags,
    )
    snap = expand_to_wide_outline_component(
        image,
        snap,
        ocr_box,
        snap_area_cap=snap_area_cap,
        flags=flags,
    )

    snap_area = max(1.0, (snap[2] - snap[0]) * (snap[3] - snap[1]))
    ocr_area = max(1.0, box_w * box_h)
    if snap_area > snap_area_cap * ocr_area:
        add_flag(flags, f"snap_area_cap_exceeded:{round(snap_area / ocr_area, 2)}")
        fallback = pad_box(ocr_box, image.size)
        had_inline = "snap_inline_visual" in flags
        had_outline = "snap_outline_rect" in flags
        expanded = expand_to_inline_visual_component(
            image,
            fallback,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        expanded = expand_to_wide_outline_component(
            image,
            expanded,
            ocr_box,
            snap_area_cap=snap_area_cap,
            flags=flags,
        )
        return expanded, ("snap_inline_visual" in flags and not had_inline) or (
            "snap_outline_rect" in flags and not had_outline
        )

    return snap, True


def box_to_region(box: tuple[float, float, float, float], size: tuple[int, int]) -> list[float]:
    w, h = size
    x0, y0, x1, y1 = box
    values = [x0 / w, y0 / h, (x1 - x0) / w, (y1 - y0) / h]
    return [round(min(1.0, max(0.0, value)), 6) for value in values]


def draw_dashed_rectangle(
    draw: ImageDraw.ImageDraw,
    box: tuple[float, float, float, float],
    *,
    outline: tuple[int, int, int],
    width: int,
    dash: int,
) -> None:
    x0, y0, x1, y1 = (round(value) for value in box)
    for start in range(x0, x1, dash * 2):
        draw.line((start, y0, min(start + dash, x1), y0), fill=outline, width=width)
        draw.line((start, y1, min(start + dash, x1), y1), fill=outline, width=width)
    for start in range(y0, y1, dash * 2):
        draw.line((x0, start, x0, min(start + dash, y1)), fill=outline, width=width)
        draw.line((x1, start, x1, min(start + dash, y1)), fill=outline, width=width)


def draw_debug(
    image: Image.Image,
    output_path: Path,
    *,
    ocr_box: tuple[float, float, float, float] | None,
    subject_box: tuple[float, float, float, float] | None,
    crop_box: tuple[float, float, float, float] | None,
    confidence: float,
    method: str,
    anchor: str,
) -> None:
    debug = ImageOps.exif_transpose(image).convert("RGB")
    draw = ImageDraw.Draw(debug)
    font = ImageFont.load_default()
    if ocr_box is not None:
        draw.rectangle(tuple(round(v) for v in ocr_box), outline=(255, 60, 60), width=max(1, round(debug.width * 0.002)))
    if subject_box is not None:
        draw.rectangle(tuple(round(v) for v in subject_box), outline=(16, 126, 238), width=max(3, round(debug.width * 0.006)))
    if crop_box is not None:
        draw_dashed_rectangle(
            draw,
            crop_box,
            outline=(255, 79, 184),
            width=max(2, round(debug.width * 0.004)),
            dash=max(8, round(debug.width * 0.016)),
        )
    label = f"{method} conf={confidence:.2f} anchor={anchor[:42]}"
    tw = draw.textlength(label, font=font)
    pad = 8
    draw.rectangle((8, 8, 8 + tw + pad * 2, 36), fill=(0, 0, 0))
    draw.text((8 + pad, 15), label, fill=(255, 255, 255), font=font)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    debug.save(output_path)


def fallback_region_hint(
    image: Image.Image,
    hint: tuple[float, float, float, float],
    flags: list[str],
    *,
    anchor: str,
    lang: str | None,
    out_region: Path,
    debug_png: Path,
) -> dict[str, Any]:
    final_box = hint_box_px(hint, image.size)
    result = {
        "region": [round(value, 6) for value in hint],
        "subject": [round(value, 6) for value in hint],
        "pad_ratio_applied": 0.0,
        "confidence": 0.0,
        "method": "region_hint",
        "flags": flags,
        "anchor_matched": "",
        "lang": lang or "",
    }
    write_json(out_region, result)
    draw_debug(
        image,
        debug_png,
        ocr_box=None,
        subject_box=final_box,
        crop_box=final_box,
        confidence=0.0,
        method="region_hint",
        anchor=anchor,
    )
    return result


def main() -> int:
    configure_stdout()
    args = parse_args()
    flags: list[str] = []
    try:
        app_path = resolve_path(args.app_image)
        brand_json = resolve_path(args.brand_json) if args.brand_json is not None else None
        out_region = resolve_path(args.out_region)
        debug_png = resolve_path(args.debug_png)
        hint = parse_region_hint(args.region_hint)
        crop_pad_min_ratio, crop_pad_max_ratio, figma_size_tolerance = parse_crop_params(brand_json)
        ui_metrics = load_ui_metrics(args.ui_metrics)
        anchor = parse_anchor_text(args.anchor_text, args.locale)
        if not app_path.is_file():
            return fail(f"App image does not exist: {app_path}", 2)
        with Image.open(app_path) as image_file:
            image = ImageOps.exif_transpose(image_file).convert("RGB")
        scale_px_per_pt = screenshot_scale_px_per_pt(image.size)

        lang = resolve_lang(args.locale, anchor, flags)
        if not anchor:
            flags.append("anchor_text_missing")
            if hint is None:
                return fail("No usable anchor text and no --region-hint fallback", 1)
            result = fallback_region_hint(image, hint, flags, anchor=anchor, lang=lang, out_region=out_region, debug_png=debug_png)
            print_json(result)
            return 0
        if lang is None:
            if hint is None:
                return fail(f"Locale has no available tessdata and no --region-hint fallback: {args.locale}", 1)
            result = fallback_region_hint(image, hint, flags, anchor=anchor, lang=lang, out_region=out_region, debug_png=debug_png)
            print_json(result)
            return 0

        tesseract = resolve_tesseract()
        if tesseract is None:
            if hint is None:
                return fail("Missing tesseract binary; run python setup.py or provide --region-hint", 2)
            flags.append("tesseract_missing")
            result = fallback_region_hint(image, hint, flags, anchor=anchor, lang=lang, out_region=out_region, debug_png=debug_png)
            print_json(result)
            return 0

        try:
            import pytesseract
            from pytesseract import Output
        except ImportError as exc:
            return fail(f"Missing Python dependency {exc.name}; run python setup.py", 2)
        pytesseract.pytesseract.tesseract_cmd = str(tesseract)

        use_cjk_join = cjk_mode(args.locale, anchor)
        component_boxes = detect_filled_components(image)
        neighbor_words: list[WordBox] = []
        all_matches = collect_full_image_matches(
            pytesseract,
            Output.DICT,
            image,
            anchor=anchor,
            lang=lang,
            use_cjk_join=use_cjk_join,
            variant="original",
            word_sink=neighbor_words,
        )

        initial_best = best_unhinted_match(all_matches)
        initial_best_has_component = (
            initial_best is not None
            and component_containing_ocr(
                component_boxes,
                initial_best.box,
                snap_area_cap=DEFAULT_SNAP_AREA_CAP,
            )
            is not None
        )
        run_component_ocr = (not use_cjk_join) and (
            should_run_component_ocr(all_matches, anchor)
            or (
                compact_anchor_len(anchor) <= 10
                and len(component_boxes) >= 2
                and not initial_best_has_component
            )
        )
        if run_component_ocr:
            component_matches = collect_component_matches(
                pytesseract,
                Output.DICT,
                image,
                anchor=anchor,
                lang=lang,
                hint=hint,
                use_cjk_join=use_cjk_join,
                component_boxes=component_boxes,
            )
            all_matches.extend(component_matches)

        if should_run_more_variants(all_matches, anchor):
            for variant_name, variant_image in full_ocr_variants(image):
                variant_matches = collect_full_image_matches(
                    pytesseract,
                    Output.DICT,
                    variant_image,
                    anchor=anchor,
                    lang=lang,
                    use_cjk_join=use_cjk_join,
                    variant=variant_name,
                )
                all_matches.extend(variant_matches)
                best = best_unhinted_match(all_matches)
                if best is not None and best.confidence >= HIGH_CONFIDENCE_MATCH:
                    break

        match = choose_match(all_matches, hint, image.size, flags, prefer_large_exact=use_cjk_join)
        if match is None:
            add_flag(flags, "anchor_miss")
            if hint is None:
                return fail(f"Anchor not found and no --region-hint fallback: {anchor}", 1)
            result = fallback_region_hint(image, hint, flags, anchor=anchor, lang=lang, out_region=out_region, debug_png=debug_png)
            print_json(result)
            return 0

        if match.variant != "original":
            add_flag(flags, f"ocr_variant:{match.variant}")
        if use_cjk_join and match.source != "component":
            subject_box, snapped = match.box, True
            add_flag(flags, "snap_text_subject")
        elif match.source == "component" and match.component_box is not None:
            subject_box, snapped = match.component_box, True
            add_flag(flags, "snap_component")
        elif (
            containing_component := component_containing_ocr(
                component_boxes,
                match.box,
                snap_area_cap=DEFAULT_SNAP_AREA_CAP,
            )
        ) is not None:
            subject_box, snapped = containing_component, True
            add_flag(flags, "snap_component")
        else:
            subject_box, snapped = snap_to_component(
                image,
                match.box,
                hint_px=hint_box_px(hint, image.size) if hint is not None else None,
                snap_area_cap=DEFAULT_SNAP_AREA_CAP,
                flags=flags,
            )
        method = "anchor_ocr+snap" if snapped else "anchor_ocr"
        confidence = match.confidence
        if not snapped:
            confidence = max(0.0, confidence - 0.08)

        figma_candidate: FigmaCandidate | None = None
        figma_match: dict[str, Any] | None = None
        ring_radius_px: int | None = None
        if ui_metrics is not None:
            figma_candidate = choose_figma_candidate(
                ui_metrics,
                subject_box,
                image.size,
                scale_px_per_pt=scale_px_per_pt,
            )
            if figma_candidate is not None and figma_candidate.deviation_pct > figma_size_tolerance * 100.0:
                original_figma_family = figma_candidate.family
                normalized_subject = normalize_subject_with_figma_prior(
                    image,
                    subject_box,
                    figma_candidate,
                    scale_px_per_pt=scale_px_per_pt,
                    tolerance=figma_size_tolerance,
                    flags=flags,
                )
                if normalized_subject != subject_box:
                    subject_box = normalized_subject
                    figma_candidate = choose_figma_candidate(
                        ui_metrics,
                        subject_box,
                        image.size,
                        scale_px_per_pt=scale_px_per_pt,
                        family_filter={original_figma_family},
                    )

        bottom_nav_visual_allowed = (
            figma_candidate is not None and figma_candidate.family == "nav_item"
        ) or (ui_metrics is None and bottom_nav_like(match.box, image.size, scale_px_per_pt))
        if bottom_nav_visual_allowed:
            subject_box = normalize_bottom_nav_visual_subject(
                image,
                subject_box,
                match.box,
                scale_px_per_pt=scale_px_per_pt,
                flags=flags,
            )
        subject_box = trim_outline_text_subject(
            image,
            subject_box,
            match.box,
            scale_px_per_pt=scale_px_per_pt,
            flags=flags,
        )
        subject_box = clamp_subject_to_anchor_word_neighbors(
            subject_box,
            match.box,
            match.words,
            neighbor_words,
            ui_metrics=ui_metrics,
            scale_px_per_pt=scale_px_per_pt,
            flags=flags,
        )
        subject_box = merge_subject_satellites(
            image,
            subject_box,
            match.box,
            match.words,
            neighbor_words,
            scale_px_per_pt=scale_px_per_pt,
            flags=flags,
        )

        if ui_metrics is not None:
            figma_candidate = choose_figma_candidate(
                ui_metrics,
                subject_box,
                image.size,
                scale_px_per_pt=scale_px_per_pt,
            )
            if figma_candidate is not None:
                if figma_candidate.deviation_pct <= figma_size_tolerance * 100.0:
                    figma_match = figma_match_payload(figma_candidate)
                    if figma_candidate.corner_radius_pt is not None:
                        ring_radius_px = max(0, round(figma_candidate.corner_radius_pt * scale_px_per_pt))
                else:
                    add_flag(flags, f"figma_mismatch:{round(figma_candidate.deviation_pct, 1)}")

        neighbor_boxes = [*component_boxes, *(word.box for word in neighbor_words)]
        crop_box, pad_ratio_applied = crop_padding_box(
            image,
            subject_box,
            neighbor_boxes=neighbor_boxes,
            min_ratio=crop_pad_min_ratio,
            max_ratio=crop_pad_max_ratio,
            ui_metrics=ui_metrics,
            scale_px_per_pt=scale_px_per_pt,
            flags=flags,
        )
        result = {
            "region": box_to_region(crop_box, image.size),
            "subject": box_to_region(subject_box, image.size),
            "pad_ratio_applied": round(pad_ratio_applied, 4),
            "confidence": round(confidence, 4),
            "method": method,
            "flags": flags,
            "anchor_matched": match.text,
            "lang": lang,
        }
        if figma_match is not None:
            result["figma_match"] = figma_match
        if ring_radius_px is not None:
            result["ring_radius_px"] = ring_radius_px
        write_json(out_region, result)
        draw_debug(
            image,
            debug_png,
            ocr_box=match.box,
            subject_box=subject_box,
            crop_box=crop_box,
            confidence=confidence,
            method=method,
            anchor=anchor,
        )
        print_json(result)
        return 0
    except Exception as exc:
        return fail(str(exc), 1)


if __name__ == "__main__":
    raise SystemExit(main())
