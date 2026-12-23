from __future__ import annotations

import argparse
import copy
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from aso_utils import configure_stdout, print_json, read_json, repo_root, write_json
from build_bg_sets import scan_set_dir


def _product_info_dir():
    """Thư mục brand/asset của sản phẩm đang xét — qua bộ giải phạm vi sản phẩm."""
    import sys as _sys
    from pathlib import Path as _Path

    _sys.path.insert(0, str(_Path(__file__).resolve().parents[2] / "scripts"))
    from product import product_info_dir as _pid  # noqa: E402

    return _pid()


def _brand_tokens() -> dict:
    """Token brand của dự án — `<gốc sản phẩm>/product-info/brand-tokens.json`.

    Resolver này KHÔNG được biết tên typeface hay alias màu của bất kỳ sản phẩm nào:
    tên font brand nằm cứng ở đây thì dự án khác sẽ không tìm thấy font của mình mà
    lặng lẽ rơi về font mặc định. Cũng vì vậy đường dẫn phải đi qua bộ giải — trỏ cứng
    vào thư mục brand của một sản phẩm là mọi creative của sản phẩm khác mang brand sai.
    """
    import json as _json

    path = _product_info_dir() / "brand-tokens.json"
    try:
        return _json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


BRAND_TOKENS = _brand_tokens()

COLOR_KEYS = BRAND_TOKENS.get("color_aliases") or {
    "primary": ["primary"],
    "secondary": ["secondary"],
    "accent": ["accent"],
    "ink": ["black", "text"],
    "paper": ["white", "paper"],
}

# Thị trường + locale: registry là nguồn chính, brand-tokens chỉ ghi đè khi cần.
try:
    import sys as _sys
    from pathlib import Path as _P

    _sys.path.insert(0, str(_P(__file__).resolve().parents[2] / "scripts"))
    from registry import market_codes as _mc, locale_map as _lm

    MARKETS = BRAND_TOKENS.get("markets") or _mc(view="brand_pack")
    LOCALES = BRAND_TOKENS.get("locales") or _lm()
except Exception:
    MARKETS = BRAND_TOKENS.get("markets") or []
    LOCALES = BRAND_TOKENS.get("locales") or {}
HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6})")
DIRECT_HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{6})$")
SCREENSHOT_ROLES = {"hook", "clarity", "differentiation", "depth", "transformation", "trust", "action"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Resolve ASO screenshot brand pack.")
    parser.add_argument("--out", required=True, type=Path, help="Output brand.json path")
    parser.add_argument(
        "--brand-pack",
        type=Path,
        default=None,
        help="Brand pack directory (bỏ trống = thư mục product-info của sản phẩm đang xét)",
    )
    parser.add_argument(
        "--kb",
        type=Path,
        default=None,
        help="Thư mục brand trong knowledge-base (bỏ trống = KB của sản phẩm đang xét)",
    )
    args = parser.parse_args()
    # Mặc định giải lúc chạy, không gõ cứng: brand pack và KB brand đi theo sản phẩm.
    if args.brand_pack is None:
        args.brand_pack = _product_info_dir()
    if args.kb is None:
        import sys as _sys
        from pathlib import Path as _Path

        _sys.path.insert(0, str(_Path(__file__).resolve().parents[2] / "scripts"))
        from product import kb_dir as _kb  # noqa: E402

        args.kb = _kb("brand")
    return args


def read_text(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8")


def ascii_lower(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    return normalized.encode("ascii", "ignore").decode("ascii").lower()


def section_between(text: str, start: str, end: str) -> str:
    start_match = re.search(re.escape(start), text)
    if not start_match:
        return ""
    end_match = re.search(re.escape(end), text[start_match.end() :])
    if not end_match:
        return text[start_match.end() :]
    return text[start_match.end() : start_match.end() + end_match.start()]


def parse_band_h_by_role(text: str) -> dict[str, float]:
    section = section_between(text, "§1", "§2") or text
    band_h_by_role: dict[str, float] = {}
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or "---" in stripped:
            continue
        cells = [cell.strip(" `*") for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        role_cell, value_cell = cells[0], cells[1]
        if role_cell.lower() == "role":
            continue
        value_match = re.search(r"([0-9]+(?:\.[0-9]+)?)", value_cell)
        if not value_match:
            continue

        role_key = next((role for role in SCREENSHOT_ROLES if re.search(rf"\b{role}\b", role_cell, re.I)), None)
        if role_key is None:
            normalized_role = ascii_lower(role_cell)
            if "default" in normalized_role or "mac" in normalized_role:
                role_key = "default"
        if role_key:
            band_h_by_role[role_key] = float(value_match.group(1))
    return band_h_by_role


def parse_float_setting(text: str, key: str) -> float | None:
    match = re.search(rf"`?{re.escape(key)}`?\s*=\s*([0-9]+(?:\.[0-9]+)?)", text)
    return float(match.group(1)) if match else None


def parse_int_setting(text: str, key: str) -> int | None:
    match = re.search(rf"`?{re.escape(key)}`?\s*=\s*([0-9]+)", text)
    return int(match.group(1)) if match else None


def parse_string_setting(text: str, key: str) -> str | None:
    match = re.search(rf"`?{re.escape(key)}`?\s*=\s*([A-Za-z0-9_-]+)", text)
    return match.group(1).strip() if match else None


def parse_word_limit(text: str, label: str) -> int | None:
    match = re.search(rf"{re.escape(label)}[^\n\r]*(?:≤|<=)\s*([0-9]+)\s*(?:từ|tu|words?)", text, re.I)
    return int(match.group(1)) if match else None


def parse_callout_layout(text: str) -> dict[str, Any] | None:
    section = section_between(text, "§6", "§7")
    if not section:
        return None

    required_float = [
        "max_width_ratio",
        "zoom_default",
        "ring_padding_ratio",
        "crop_pad_min_ratio",
        "crop_pad_max_ratio",
        "figma_size_tolerance",
        "dim_opacity",
        "min_breakout_ratio",
        "confidence_min",
        "zoom_min_effective",
    ]
    required_int = [
        "vignette",
        "connector_width_px",
        "max_per_frame_basic",
        "snap_area_cap",
    ]
    required_string = ["slot_default", "y_snap"]
    all_keys = required_float + required_int + required_string
    if not any(re.search(rf"`?{re.escape(key)}`?\s*=", section) for key in all_keys):
        return None

    parsed: dict[str, Any] = {}
    missing: list[str] = []
    for key in required_float:
        value = parse_float_setting(section, key)
        if value is None:
            missing.append(f"callout.{key}")
        else:
            parsed[key] = value
    for key in required_int:
        value = parse_int_setting(section, key)
        if value is None:
            missing.append(f"callout.{key}")
        else:
            parsed[key] = value
    for key in required_string:
        value = parse_string_setting(section, key)
        if value is None:
            missing.append(f"callout.{key}")
        else:
            parsed[key] = value
    if missing:
        raise ValueError(f"Could not parse screenshot guideline fields: {', '.join(missing)}")
    return parsed


def parse_screenshot_layout(text: str) -> dict[str, Any]:
    band_h_by_role = parse_band_h_by_role(text)
    headline_size_ratio = parse_float_setting(text, "headline_size_ratio")
    sub_size_ratio = parse_float_setting(text, "sub_size_ratio")
    headline_max_words = parse_word_limit(text, "Headline")
    subcaption_max_words = parse_word_limit(text, "Subcaption")
    contrast_luminance_threshold = parse_int_setting(text, "contrast_luminance_threshold")
    callout = parse_callout_layout(text)

    missing: list[str] = []
    for role in [*sorted(SCREENSHOT_ROLES), "default"]:
        if role not in band_h_by_role:
            missing.append(f"band_h_by_role.{role}")
    for key, value in {
        "headline_size_ratio": headline_size_ratio,
        "sub_size_ratio": sub_size_ratio,
        "headline_max_words": headline_max_words,
        "subcaption_max_words": subcaption_max_words,
        "contrast_luminance_threshold": contrast_luminance_threshold,
    }.items():
        if value is None:
            missing.append(key)
    if missing:
        raise ValueError(f"Could not parse screenshot guideline fields: {', '.join(missing)}")

    layout: dict[str, Any] = {
        "band_h_by_role": band_h_by_role,
        "headline_size_ratio": headline_size_ratio,
        "sub_size_ratio": sub_size_ratio,
        "headline_max_words": headline_max_words,
        "subcaption_max_words": subcaption_max_words,
        "contrast_luminance_threshold": contrast_luminance_threshold,
    }
    if callout is not None:
        layout["callout"] = callout
    return layout


def load_background_bank(registry_path: Path, root: Path) -> list[dict[str, str]]:
    registry = read_json(registry_path)
    if not isinstance(registry, list):
        raise ValueError(f"Background registry must be a JSON array: {registry_path}")

    bank: list[dict[str, str]] = []
    for item in registry:
        if not isinstance(item, dict) or not item.get("file") or not item.get("text_theme_recommended"):
            continue
        file_path = Path(str(item["file"]))
        if file_path.is_absolute():
            resolved = file_path.resolve()
        else:
            resolved = (registry_path.parent / file_path).resolve()
            if not resolved.exists():
                repo_candidate = (root / file_path).resolve()
                if repo_candidate.exists():
                    resolved = repo_candidate
        try:
            rel_file = resolved.relative_to(root).as_posix()
        except ValueError:
            rel_file = resolved.as_posix()
        bank.append(
            {
                "file": rel_file,
                "text_theme_recommended": str(item["text_theme_recommended"]),
            }
        )
    return bank


def repo_rel_file(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def load_background_sets(sets_dir: Path, root: Path) -> list[dict[str, Any]]:
    if not sets_dir.is_dir():
        return []

    background_sets: list[dict[str, Any]] = []
    for set_dir in sorted(
        (path for path in sets_dir.iterdir() if path.is_dir()),
        key=lambda path: path.name.lower(),
    ):
        if not list(set_dir.glob("*.png")):
            continue

        scan_set_dir(set_dir)
        registry_path = set_dir / "registry.json"
        meta_path = set_dir / "meta.json"
        registry = read_json(registry_path) if registry_path.is_file() else []
        meta = read_json(meta_path) if meta_path.is_file() else {}
        if not isinstance(registry, list):
            registry = []
        if not isinstance(meta, dict):
            meta = {}

        frames: list[dict[str, str]] = []
        for item in registry:
            if not isinstance(item, dict) or not item.get("file") or not item.get("text_theme_recommended"):
                continue
            file_path = Path(str(item["file"]))
            resolved = file_path.resolve() if file_path.is_absolute() else (set_dir / file_path).resolve()
            frames.append(
                {
                    "file": repo_rel_file(resolved, root),
                    "text_theme_recommended": str(item["text_theme_recommended"]),
                }
            )

        if not frames:
            continue

        background_sets.append(
            {
                "name": set_dir.name,
                "label": str(meta.get("label") or set_dir.name.replace("_", " ").title()),
                "audience": str(meta.get("audience") or "unspecified"),
                "energy": str(meta.get("energy") or "unspecified"),
                "default_text_theme": str(
                    meta.get("default_text_theme") or frames[0]["text_theme_recommended"]
                ),
                "note": str(meta.get("note") or ""),
                "frames": frames,
            }
        )
    return background_sets


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_value).strip("-").lower()
    return slug or "app"


def parse_app_name(text: str) -> str:
    product_match = re.search(r"\*\*S[^:*]*n ph[^:*]*m:\*\*\s*([^-–\n\r]+)", text, re.I)
    if product_match:
        return product_match.group(1).strip()
    heading = re.search(r"^#\s+([^\n\r—-]+)", text, re.M)
    if heading:
        return heading.group(1).strip()
    return "App"


def collect_named_hexes(*texts: str) -> dict[str, list[str]]:
    entries: dict[str, list[str]] = {}
    for text in texts:
        for line in text.splitlines():
            hexes = HEX_RE.findall(line)
            if not hexes:
                continue
            low = line.lower()
            for name in re.findall(r"\*\*([^*]+)\*\*|^\|\s*([^|`]+)", line):
                label = (name[0] or name[1]).strip().lower()
                if label:
                    entries.setdefault(label, []).extend(h.upper() for h in hexes)
            entries.setdefault(low, []).extend(h.upper() for h in hexes)
    return entries


def collect_color_groups(text: str) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for line in text.splitlines():
        if "|" not in line:
            continue
        cells = [cell.strip(" *`").lower() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        hexes = [h.upper() for h in HEX_RE.findall(line)]
        if hexes:
            groups[cells[0]] = hexes
    return groups


def group_color(groups: dict[str, list[str]], group_name: str, index_from_bright: int = 0) -> str | None:
    ordered = []
    if group_name in groups:
        ordered.append((group_name, groups[group_name]))
    ordered.extend((label, hexes) for label, hexes in groups.items() if label != group_name and label.startswith(group_name))
    ordered.extend((label, hexes) for label, hexes in groups.items() if label != group_name and group_name in label and not label.startswith(group_name))
    for label, hexes in ordered:
        if group_name in label and hexes:
            bright = hexes[:]
            if index_from_bright < 0:
                index = max(0, len(bright) + index_from_bright)
            else:
                index = min(index_from_bright, len(bright) - 1)
            return bright[index]
    return None


def pick_color(named: dict[str, list[str]], key: str) -> str:
    needles = COLOR_KEYS[key]
    for label, hexes in named.items():
        if any(needle in label for needle in needles):
            return hexes[0]
    if key == "paper":
        return "#FFFFFF"
    raise ValueError(f"Could not resolve color key: {key}")


def palette_lookup(colors: dict[str, str]) -> dict[str, str]:
    return {
        "yellow": colors["secondary"],
        "blue": colors["primary"],
        "primary": colors["primary"],
        "pink": colors["accent"],
        "magenta": colors["accent"],
        "green": colors["green"],
        "purple": colors["purple"],
        "red": colors["red"],
    }


def resolve_key_color(value: str, colors: dict[str, str]) -> str:
    raw = value.strip()
    if DIRECT_HEX_RE.match(raw):
        return raw.upper()
    key = raw.lower()
    lookup = palette_lookup(colors)
    if key in lookup:
        return lookup[key].upper()
    raise ValueError(f"Unknown key_color: {value}")


def lighten_hex(value: str, amount: float = 0.72) -> str:
    raw = resolve_key_color(value, {"primary": value, "secondary": value, "accent": value, "red": value, "green": value, "purple": value, "ink": value, "paper": "#FFFFFF"}).lstrip("#")
    channels = [int(raw[i : i + 2], 16) for i in (0, 2, 4)]
    mixed = [round(channel + (255 - channel) * amount) for channel in channels]
    return "#" + "".join(f"{channel:02X}" for channel in mixed)


def derived_styles(colors: dict[str, str], color_groups: dict[str, list[str]]) -> dict[str, dict[str, str]]:
    style_a = {
        "label": "warm-preset",
        "bg": colors["secondary"],
        "bg2": group_color(color_groups, "yellow", 2) or lighten_hex(colors["secondary"]),
        "accent": colors["accent"],
    }
    style_b = {
        "label": "blue-preset",
        "bg": colors["primary"],
        "bg2": group_color(color_groups, "blue", 3) or lighten_hex(colors["primary"]),
        "accent": colors["accent"],
    }
    evergreen = {
        "label": "evergreen-store",
        "bg": colors["primary"],
        "bg2": group_color(color_groups, "blue", 3) or lighten_hex(colors["primary"]),
        "accent": colors["accent"],
    }
    return {"evergreen": evergreen, "A": style_a, "B": style_b}


def pick_style_hex(text: str, style_label: str, fallback_bg: str, fallback_bg2: str, fallback_accent: str) -> dict[str, str]:
    section = ""
    match = re.search(rf"(H[^\n]*\b{re.escape(style_label)}\b.*?)(?=\n###|\n##|\Z)", text, re.I | re.S)
    if match:
        section = match.group(1)
    hexes = [h.upper() for h in HEX_RE.findall(section)]
    return {
        "bg": hexes[0] if len(hexes) >= 1 else fallback_bg,
        "bg2": hexes[1] if len(hexes) >= 2 else fallback_bg2,
        "accent": hexes[-1] if len(hexes) >= 1 else fallback_accent,
    }


def find_font(fonts_dir: Path, stem_pattern: str, suffixes: tuple[str, ...]) -> Path | None:
    if not fonts_dir.is_dir():
        return None
    candidates = [p for p in fonts_dir.rglob("*") if p.is_file() and p.suffix.lower() in suffixes]
    scored: list[tuple[int, Path]] = []
    pattern = re.compile(stem_pattern, re.I)
    for path in candidates:
        rel = path.as_posix().lower()
        if not pattern.search(rel):
            continue
        score = 0
        if "extrabold" in rel or "extra-bold" in rel:
            score -= 20
        if "black" in rel:
            score -= 10
        if "[wght]" in path.name:
            score -= 20
        # Biến thể NGHIÊNG bị đẩy xuống cuối. Không có luật này thì Montserrat[wght].ttf và
        # Montserrat-Italic[wght].ttf hoà điểm, phá hoà bằng thứ tự chuỗi nên '-' (0x2D) thắng
        # '[' (0x5B) ⇒ chọn bản nghiêng. Hệ quả: MỌI dòng phụ trên ảnh store in nghiêng, sai
        # nhận diện, mà brand.json vẫn khai family đúng tên nên nhìn file không thấy gì.
        if re.search(r"italic|oblique", rel):
            score += 100
        scored.append((score, path))
    if not scored:
        return None
    return sorted(scored, key=lambda item: (item[0], str(item[1])))[0][1]


def rel(path: Path | None, root: Path, expected: str) -> str:
    if path is None:
        return expected
    return path.resolve().relative_to(root).as_posix()


def recursive_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = recursive_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()
    brand_dir = (root / args.brand_pack).resolve() if not args.brand_pack.is_absolute() else args.brand_pack.resolve()

    guideline = read_text(brand_dir / "brand-guideline.md")
    image_spec = read_text(brand_dir / "ai-image-gen-reference-spec.md")
    named_hexes = collect_named_hexes(guideline, image_spec)
    color_groups = collect_color_groups(guideline)

    colors = {key: pick_color(named_hexes, key) for key in COLOR_KEYS}
    colors["accent"] = group_color(color_groups, "pink", -3) or colors["accent"]
    app_name = parse_app_name(guideline)
    fonts_dir = brand_dir / "brand-assets" / "fonts"
    # Mẫu tìm font + tên họ font đọc từ brand-tokens.json (không nằm trong mã)
    _fl = BRAND_TOKENS.get("font_lookup") or {}
    _found = {
        role: find_font(fonts_dir, spec.get("pattern", ""), tuple(spec.get("extensions") or (".otf", ".ttf")))
        for role, spec in _fl.items()
    }
    neulis = _found.get("headline")
    cjk = _found.get("headline_cjk")
    body = _found.get("body")

    styles = derived_styles(colors, color_groups)

    expected_fonts = {role: spec.get("expected", "") for role, spec in _fl.items()}
    brand: dict[str, Any] = {
        "app": {"name": app_name, "slug": slugify(app_name)},
        "markets": MARKETS,
        "locales": LOCALES,
        "colors": colors,
        # A/B are neutral palette presets kept for backward compatibility.
        # Real campaign color is resolved from the campaign key visual.
        "styles": styles,
        "key_colors": palette_lookup(colors),
        "fonts": {
            role: {
                "family": font_family(_found.get(role), spec.get("family", "")),
                "file": rel(_found.get(role), root, spec.get("expected", "")),
                "format": spec.get("format", "truetype"),
            }
            for role, spec in _fl.items()
        },
        "mascot_dir": (brand_dir / "brand-assets" / "mascot").resolve().relative_to(root).as_posix(),
        "ratio": "6:3:1",
    }

    warnings: list[str] = []
    for key, expected in expected_fonts.items():
        font_file = root / brand["fonts"][key]["file"]
        if not font_file.is_file():
            warnings.append(f"missing_font:{key}:{brand['fonts'][key]['file']}")

    override_path = brand_dir / "brand-tokens.json"
    if override_path.is_file():
        with override_path.open("r", encoding="utf-8-sig") as handle:
            override = json.load(handle)
            # Cơ chế trộn bỏ qua LẶNG LẼ khoá gõ sai → tưởng đã tách brand mà thật ra chưa.
            _known = set(brand) | {
                "color_aliases", "font_lookup", "cjk_locales", "cjk_headline_role_by_locale",
                "ocr_lang_by_locale",
                "background_watermark_glyphs", "background_sets",
                # Hai khoá dưới ĐANG ĐƯỢC ĐỌC THẬT (make_backgrounds.py, build_bg_picker.py,
                # build_review_gallery.py). Thiếu chúng ở đây thì mỗi lượt chạy phát 2 cảnh
                # báo SAI — và người vận hành quen bỏ qua đúng cái kênh cần tin nhất.
                "background_palette", "background_cjk_font_stack",
            }
            for key in override:
                if key.startswith("_"):
                    continue
                if key not in _known:
                    warnings.append(f"unknown_brand_token_key:{key}")
            brand = recursive_merge(brand, override)
        if "name" in brand.get("app", {}) and "slug" not in brand.get("app", {}):
            brand["app"]["slug"] = slugify(brand["app"]["name"])
        brand["key_colors"] = palette_lookup(brand["colors"])
        derived = derived_styles(brand["colors"], {})
        existing_styles = brand.get("styles", {})
        explicit_styles = override.get("styles", {})
        brand["styles"] = {
            key: recursive_merge(derived_style, explicit_styles.get(key, {}))
            for key, derived_style in derived.items()
        } | {key: value for key, value in existing_styles.items() if key not in derived}

    screenshot_guideline = read_text(brand_dir / "aso-screenshot-guideline.md")
    if screenshot_guideline:
        brand["screenshot_layout"] = parse_screenshot_layout(screenshot_guideline)
    by_store_layout_path = brand_dir / "aso-screenshot-layout-by-store.json"
    if by_store_layout_path.is_file():
        try:
            by_store_layout = read_json(by_store_layout_path)
        except Exception:
            by_store_layout = None
        if isinstance(by_store_layout, dict) and (
            isinstance(by_store_layout.get("by_store"), dict) or isinstance(by_store_layout.get("profiles"), dict)
        ):
            screenshot_layout = brand.setdefault("screenshot_layout", {})
            if isinstance(screenshot_layout, dict):
                if isinstance(by_store_layout.get("by_store"), dict):
                    screenshot_layout["by_store"] = by_store_layout["by_store"]
                if isinstance(by_store_layout.get("profiles"), dict):
                    screenshot_layout["profiles"] = by_store_layout["profiles"]

    background_registry = brand_dir / "aso-backgrounds" / "01" / "registry.json"
    if background_registry.is_file():
        brand["background_bank"] = load_background_bank(background_registry, root)

    background_sets_dir = brand_dir / "aso-backgrounds" / "sets"
    if background_sets_dir.is_dir():
        brand["background_sets"] = load_background_sets(background_sets_dir, root)

    out_path = (root / args.out).resolve() if not args.out.is_absolute() else args.out.resolve()
    # Cảnh báo phải ĐI THEO FILE, không chỉ in ra màn hình: script hạ nguồn đọc brand.json
    # chứ không đọc stdout của lệnh này. Thiếu bước này thì "thiếu font" đi qua lặng lẽ.
    brand["warnings"] = list(warnings)
    write_json(out_path, brand)
    # background_sets có HAI hình dạng hợp lệ: danh sách dict khi quét được thư mục
    # aso-backgrounds/sets/ trên đĩa, hoặc dict mô tả khi chỉ có khai báo trong
    # brand-tokens.json (bộ nhận diện tạm, sản phẩm chưa có ảnh nền). Bản cũ chỉ xử lý
    # dạng danh sách nên brand pack không có thư mục nền là vỡ bằng TypeError khó hiểu.
    _bsets = brand.get("background_sets") or []
    if isinstance(_bsets, dict):
        background_set_names = sorted(_bsets)
    else:
        background_set_names = [
            item.get("name", "?") if isinstance(item, dict) else str(item) for item in _bsets
        ]
    print_json(
        {
            "brand_json": str(out_path),
            "app": brand["app"],
            "colors": brand["colors"],
            "styles": brand["styles"],
            "screenshot_layout": brand.get("screenshot_layout"),
            "background_bank_count": len(brand.get("background_bank", [])),
            "background_sets_count": len(background_set_names),
            "background_sets": background_set_names,
            "warnings": warnings,
        }
    )
    # Thiếu file font là lỗi ẢNH HƯỞNG NHẬN DIỆN — phải thoát khác 0 để cổng/CI bắt được.
    # Cảnh báo loại khác (khoá lạ trong brand-tokens) vẫn cho qua.
    if any(w.startswith("missing_font:") for w in warnings):
        return 2
    return 0


def font_family(path: Path | None, fallback: str) -> str:
    if path is None:
        return fallback
    name = path.stem
    name = re.sub(r"[-_ ]?(ExtraBold|Black|Bold|SemiBold|Medium|Regular|Italic|\[wght\])", "", name, flags=re.I)
    name = name.replace("MPLUSRounded1c", "MPLUS Rounded 1c")
    name = name.replace("NeulisCursive", "Neulis Cursive")
    return name.strip() or fallback


if __name__ == "__main__":
    raise SystemExit(main())
