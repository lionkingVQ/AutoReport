from __future__ import annotations

import argparse
import base64
import html
import io
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageChops, ImageOps, ImageStat

from aso_utils import (
    apply_store_screenshot_layout,
    configure_stdout,
    get_device_spec,
    print_json,
    read_json,
    recursive_merge,
    repo_root,
    screenshot_layout,
)
from device_frame_select import (
    detect_corner_content,
    infer_device_model_from_image,
    load_brand_palette,
    select_device_frame,
)

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


def _brand_tokens() -> dict:
    import json as _json
    from pathlib import Path as _Path

    root = _Path(__file__).resolve().parents[2]
    try:
        return _json.loads((product_info_dir("brand-tokens.json")).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


BRAND_TOKENS = _brand_tokens()

# Locale dùng bộ chữ CJK — đọc brand-tokens, không cố định trong engine.
CJK_LOCALES = set(BRAND_TOKENS.get("cjk_locales") or [])
# Locale CJK nào dùng phông riêng thay cho `headline_cjk` (vd zh-TW → Noto Sans TC).
# Khai ở brand-tokens, không cố định trong engine; không khai thì giữ `headline_cjk`.
CJK_HEADLINE_ROLE_BY_LOCALE = dict(BRAND_TOKENS.get("cjk_headline_role_by_locale") or {})
# Font cho chữ bản ngữ ngoài Latin/CJK. ĐƯỜNG DẪN GIẢI THEO SẢN PHẨM, không gõ cứng:
# bốn đường này từng gõ cứng `references/product-info/...`, thư mục đó đã dời xuống
# `products/<MÃ>/product-info/` nên khai báo @font-face trỏ vào hư không. Trình duyệt
# KHÔNG báo lỗi khi @font-face hỏng — nó lặng lẽ rơi về font hệ thống, và trên máy dựng
# sạch (không cài sẵn font bản ngữ) thì ra ô vuông. Render vẫn "thành công", ảnh vẫn
# được ghi. Đây đúng là lớp lỗi không crash mà repo này sợ nhất.
_NATIVE_SCRIPT_FONT_SPECS = [
    ("Noto Sans Thai", "noto-sans-thai", "NotoSansThai[wdth,wght].ttf"),
    ("Noto Sans Korean", "noto-sans-korean", "NotoSansKR[wght].ttf"),
    ("Noto Sans Myanmar", "noto-sans-myanmar", "NotoSansMyanmar[wdth,wght].ttf"),
    ("Noto Sans Devanagari", "noto-sans-devanagari", "NotoSansDevanagari[wdth,wght].ttf"),
]


def _native_script_fallback_fonts() -> list[dict[str, Any]]:
    """Giải lười (lúc gọi, không lúc nạp module) để `--help` chạy được khi chưa khai sản phẩm.

    Font THIẾU FILE thì KHÔNG khai @font-face cho nó — khai một @font-face trỏ file không
    tồn tại chỉ tạo cảm giác an toàn giả. Thiếu thì kêu ra stderr để người chạy thấy.
    """
    from pathlib import Path as _P
    root = repo_root()
    out: list[dict[str, Any]] = []
    for family, folder, fname in _NATIVE_SCRIPT_FONT_SPECS:
        try:
            path = _P(product_info_dir("brand-assets", "fonts", folder, fname))
        except Exception as exc:  # chưa khai sản phẩm → bỏ qua, đừng làm chết cả lệnh
            print(f"[frame_compose] bo qua font ban ngu {family}: {exc}", file=sys.stderr)
            continue
        if not path.is_file():
            print(f"[frame_compose] THIEU font ban ngu {family}: {path}", file=sys.stderr)
            continue
        out.append({
            "family": family,
            "file": path.resolve().relative_to(root).as_posix(),
            "format": "truetype-variations",
        })
    return out
TOP_ROLES = {"hook", "clarity", "differentiation", "trust", "depth", "transformation"}
BOTTOM_ROLES = {"action"}
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{6})$")
TEXT_THEMES = {"light", "dark"}
MODES = {"basic", "creative"}
TEXT_ALIGNS = {"left", "center", "right"}
CARD_RADIUS_DEFAULT = "calc(var(--frame-w) * 0.178)"
FALLBACK_BAND_H_BY_ROLE = {
    "hook": 0.26,
    "clarity": 0.24,
    "differentiation": 0.25,
    "depth": 0.24,
    "transformation": 0.25,
    "trust": 0.23,
    "action": 0.26,
    "default": 0.25,
}
PROFILE_METADATA_KEYS = {"_doc", "base", "languages", "deterministic"}


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compose one ASO screenshot HTML frame.")
    parser.add_argument("--brand-json", required=True, type=Path)
    parser.add_argument("--template-dir", required=True, type=Path)
    parser.add_argument("--store", required=True, choices=["apple", "play"])
    parser.add_argument("--device", required=True)
    parser.add_argument("--locale", required=True)
    parser.add_argument("--style", required=True)
    parser.add_argument("--mode", default="basic", help="Render mode: basic or creative. Invalid values fall back to basic.")
    parser.add_argument("--set-device-style", help="Set-wide device style used as the default/enforced value.")
    parser.add_argument("--set-layout", help="Set-wide layout used as the default/enforced value.")
    parser.add_argument("--set-band-pos", choices=["top", "bottom"], help="Set-wide caption band position.")
    parser.add_argument("--set-card-radius", type=float, help="Set-wide card radius in px at 1290px frame width.")
    parser.add_argument("--headline-size-px", type=positive_int, help="Set-wide fixed headline font size in px.")
    parser.add_argument("--sub-size-px", type=positive_int, help="Set-wide fixed subcaption font size in px.")
    parser.add_argument("--frame", required=True, help="Frame JSON file path or inline JSON")
    # default=None chu KHONG goi bo giai ngay tai day: argparse dung default luc build
    # parser, nen goi som lam `--help` chet khi chua khai san pham. Giai sau khi parse.
    parser.add_argument("--ui-dir", type=Path, default=None)
    parser.add_argument("--out-html", required=True, type=Path)
    parser.add_argument("--placeholder-ok", action="store_true")
    args = parser.parse_args()
    if args.ui_dir is None:
        args.ui_dir = product_info_dir("app-ui")
    return args


def normalize_mode(value: Any) -> tuple[str, list[str]]:
    raw = str(value)
    normalized = raw.strip().lower()
    if normalized in MODES:
        return normalized, []
    return "basic", [f"mode_value_invalid:{raw}"]


def normalize_optional_setting(value: Any) -> str | None:
    if value is None:
        return None
    normalized = str(value).strip().lower()
    return normalized or None


def normalize_band_pos(value: Any) -> str | None:
    normalized = normalize_optional_setting(value)
    if normalized in {"top", "bottom"}:
        return normalized
    return None


def inferred_device_style(device: str) -> str:
    return "tablet" if device.startswith("ipad") or device.startswith("tablet") else "phone"


def frame_has_value(frame: dict[str, Any], key: str) -> bool:
    if key not in frame or frame.get(key) is None:
        return False
    return bool(str(frame.get(key)).strip())


def numeric_override_differs(value: Any, expected: float) -> bool:
    try:
        return not math.isclose(float(value), expected, rel_tol=0.0, abs_tol=1e-9)
    except (TypeError, ValueError):
        return True


def finite_float(value: Any, default: float) -> float:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return default
    return parsed if math.isfinite(parsed) else default


def clamp_float(value: Any, minimum: float, maximum: float, default: float) -> float:
    parsed = finite_float(value, default)
    return min(max(parsed, minimum), maximum)


def normalize_text_align(value: Any) -> str | None:
    normalized = normalize_optional_setting(value)
    if normalized in TEXT_ALIGNS:
        return normalized
    return None


def caption_align_items(text_align: str) -> str:
    return {"left": "flex-start", "center": "center", "right": "flex-end"}[text_align]


def card_radius_css(value: Any, frame_width: int) -> str:
    if value is None or str(value).strip() == "":
        return CARD_RADIUS_DEFAULT
    radius = finite_float(value, -1.0)
    if radius < 0:
        return CARD_RADIUS_DEFAULT
    return f"{radius * (frame_width / 1290):.3f}px"


def card_rotate_deg(value: Any) -> float:
    return clamp_float(value, -30.0, 30.0, 0.0)


def frame_has_cards(frame: dict[str, Any]) -> bool:
    return isinstance(frame.get("cards"), list) and len(frame.get("cards") or []) > 0


def css_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def lighten_hex(value: str, amount: float = 0.72) -> str:
    raw = value.strip().lstrip("#")
    channels = [int(raw[i : i + 2], 16) for i in (0, 2, 4)]
    mixed = [round(channel + (255 - channel) * amount) for channel in channels]
    return "#" + "".join(f"{channel:02X}" for channel in mixed)


def hex_luminance(value: str) -> float:
    """Perceived luminance (0-255) of a #RRGGBB colour (same weights as ASO guideline §4)."""
    raw = value.strip().lstrip("#")
    r, g, b = (int(raw[i : i + 2], 16) for i in (0, 2, 4))
    return (0.299 * r) + (0.587 * g) + (0.114 * b)


def resolve_key_color(value: str, brand: dict[str, Any]) -> str:
    raw = value.strip()
    if HEX_RE.match(raw):
        return raw.upper()
    key = raw.lower()
    lookup = brand.get("key_colors") or {}
    if key in lookup:
        return str(lookup[key]).upper()
    colors = brand.get("colors", {})
    fallback = {
        "yellow": colors.get("secondary"),
        "blue": colors.get("primary"),
        "primary": colors.get("primary"),
        "pink": colors.get("accent"),
        "magenta": colors.get("accent"),
        "green": colors.get("green"),
        "purple": colors.get("purple"),
        "red": colors.get("red"),
    }
    if key in fallback and fallback[key]:
        return str(fallback[key]).upper()
    raise ValueError(f"Unknown key_color: {value}")


def css_url(path_or_uri: str) -> str:
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", path_or_uri):
        return f"url({css_string(path_or_uri)})"
    path = Path(path_or_uri)
    if not path.is_absolute():
        path = repo_root() / path
    return f"url({css_string(path.resolve().as_uri())})"


def font_face(font: dict[str, Any], weight: str = "800") -> str:
    root = repo_root()
    file_path = Path(font["file"])
    if not file_path.is_absolute():
        file_path = root / file_path
    uri = file_path.resolve().as_uri()
    fmt = font.get("format", "truetype")
    if fmt == "truetype-variations":
        fmt = "truetype"
    return (
        f"@font-face {{ font-family: {css_string(font['family'])}; "
        f"src: url({css_string(uri)}) format({css_string(fmt)}); "
        f"font-weight: {weight}; font-style: normal; font-display: block; }}"
    )


def font_family_stack(primary_family: str, after_primary: list[str] | tuple[str, ...] = ()) -> str:
    """`after_primary` chèn NGAY SAU phông chính, trước các phông bản ngữ.

    Thứ tự này không phải thẩm mỹ: Noto Sans KR có chứa chữ Hán, nên nếu để nó
    đứng trước phông Trung/Nhật thì chữ Hán trong phụ đề bị bốc dáng chữ Hàn.
    """
    families = [primary_family]
    for family in after_primary:
        if family and family not in families:
            families.append(family)
    for font in _native_script_fallback_fonts():
        family = str(font["family"])
        if family not in families:
            families.append(family)
    return ", ".join([css_string(family) for family in families] + ["sans-serif"])


def load_frame(raw: str) -> dict[str, Any]:
    maybe_path = Path(raw)
    if maybe_path.exists():
        return read_json(maybe_path)
    return json.loads(raw)


def float_or_none(value: Any) -> float | None:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def band_h_from_layout(
    layout: dict[str, Any],
    role: str,
    fallback: float,
    *,
    role_specific: bool = False,
) -> float:
    direct = float_or_none(layout.get("band_h"))
    if direct is not None:
        return direct

    by_role = layout.get("band_h_by_role")
    if isinstance(by_role, dict):
        if role_specific:
            role_value = float_or_none(by_role.get(str(role or "").strip()))
            if role_value is not None:
                return role_value
        default_value = float_or_none(by_role.get("default"))
        if default_value is not None:
            return default_value
    return fallback


def default_band_h(role: str, brand: dict[str, Any] | None = None) -> float:
    # ĐỒNG ĐỀU CẢ BỘ: band_h mặc định KHÔNG theo role (dùng "default") → device size nhất quán
    # giữa các frame trong 1 set (như font đồng nhất, AC-10). Muốn band khác cho 1 frame →
    # set frame["band_h"] tường minh trong manifest (vẫn được tôn trọng).
    return band_h_from_layout(
        screenshot_layout(brand or {}),
        role,
        FALLBACK_BAND_H_BY_ROLE["default"],
        role_specific=False,
    )


def profile_language_entry(style_profile: dict[str, Any], locale: str) -> tuple[str, dict[str, Any]] | None:
    languages = style_profile.get("languages")
    if isinstance(languages, dict):
        entry = languages.get(locale)
        return (locale, entry) if isinstance(entry, dict) else None

    entry = style_profile.get(locale)
    if isinstance(entry, dict):
        return locale, entry
    return None


def without_keys(data: dict[str, Any], keys: set[str]) -> dict[str, Any]:
    return {key: value for key, value in data.items() if key not in keys}


def apply_profile_store_layout(profile_layout: dict[str, Any], store: str) -> dict[str, Any]:
    effective = without_keys(profile_layout, {"by_store"})
    by_store = profile_layout.get("by_store")
    if isinstance(by_store, dict) and isinstance(by_store.get(store), dict):
        effective = recursive_merge(effective, by_store[store])
    return effective


def resolve_layout_profile(
    brand: dict[str, Any],
    style_key: str,
    locale: str,
    store: str,
) -> dict[str, Any] | None:
    profiles = screenshot_layout(brand).get("profiles")
    if not isinstance(profiles, dict):
        return None
    style_profile = profiles.get(str(style_key or "").strip())
    if not isinstance(style_profile, dict):
        return None
    language = profile_language_entry(style_profile, locale)
    if language is None:
        return None

    matched_locale, language_override = language
    base = style_profile.get("base") if isinstance(style_profile.get("base"), dict) else {}
    profile_layout = recursive_merge(base, without_keys(language_override, PROFILE_METADATA_KEYS))
    effective_layout = apply_profile_store_layout(profile_layout, store)
    return {
        "style": str(style_key or "").strip(),
        "language": matched_locale,
        "store": store,
        "layout": effective_layout,
        "deterministic": style_profile.get("deterministic") if isinstance(style_profile.get("deterministic"), dict) else {},
    }


def rotation_hue(deterministic: dict[str, Any], order: Any) -> str | None:
    rotation = deterministic.get("color_rotation_by_order")
    if not isinstance(rotation, list) or not rotation:
        return None
    try:
        frame_order = int(order)
    except (TypeError, ValueError):
        frame_order = 1
    index = (max(1, frame_order) - 1) % len(rotation)
    hue = str(rotation[index]).strip().lower()
    return hue or None


def apply_kanji_profile_defaults(frame: dict[str, Any], profile: dict[str, Any], flags: list[str]) -> dict[str, Any]:
    if profile.get("style") != "kanji":
        return frame

    deterministic = profile.get("deterministic")
    if not isinstance(deterministic, dict):
        return frame

    hue = rotation_hue(deterministic, frame.get("order"))
    pastel_by_hue = deterministic.get("bg_pastel_by_hue")
    if not hue or not isinstance(pastel_by_hue, dict):
        return frame

    updated = frame
    if not frame_has_value(updated, "highlight_color"):
        updated = dict(updated)
        updated["highlight_color"] = hue
        flags.append(f"kanji_profile_highlight_color:{hue}")

    bg_hue = str(updated.get("highlight_color") or hue).strip().lower()
    if bg_hue not in pastel_by_hue:
        bg_hue = hue
    pastel = str(pastel_by_hue.get(bg_hue) or "").strip()
    if pastel and not frame_has_value(updated, "bg"):
        if updated is frame:
            updated = dict(updated)
        updated["bg"] = pastel
        flags.append(f"kanji_profile_bg:{bg_hue}")
    return updated


def default_band_pos(role: str) -> str:
    if role in BOTTOM_ROLES:
        return "bottom"
    if role in TOP_ROLES:
        return "top"
    return "top"


def text_lines(value: str) -> list[str]:
    plain = re.sub(r"\[\[/?accent\]\]", "", value or "")
    lines = plain.splitlines() or [plain]
    return [line.strip() for line in lines if line.strip()] or [""]


def strip_accent_tokens(value: str) -> str:
    return re.sub(r"\[\[/?accent\]\]", "", value or "")


def caption_word_count(value: str) -> int:
    return len(strip_accent_tokens(value).split())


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


def estimated_text_box(value: str, size: int, line_height: float) -> tuple[float, float, int]:
    lines = text_lines(value)
    max_chars = max((len(line) for line in lines), default=0)
    est_w = max_chars * size * 0.52
    est_h = len(lines) * size * line_height
    return est_w, est_h, len(lines)


def estimate_caption_overflow(
    headline: str,
    subcaption: str,
    width: int,
    height: int,
    band_h: float,
    safe: int,
    headline_size: int,
    sub_size: int,
) -> bool:
    band_px = height * band_h
    available_w = width - safe * 2.4
    available_h = band_px - safe * 1.6
    headline_w, headline_h, headline_lines = estimated_text_box(headline, headline_size, 1.08)
    sub_w, sub_h, sub_lines = estimated_text_box(subcaption, sub_size, 1.3) if subcaption else (0.0, 0.0, 0)
    gap = height * 0.012 if subcaption else 0.0
    return (
        headline_w > available_w
        or sub_w > available_w
        or headline_h + sub_h + gap > available_h
        or headline_lines > 3
        or sub_lines > 3
    )


def word_count_status(headline: str, subcaption: str, brand: dict[str, Any]) -> dict[str, Any]:
    headline_count = caption_word_count(headline)
    subcaption_count = caption_word_count(subcaption)
    headline_max = layout_int(brand, "headline_max_words", 4)
    subcaption_max = layout_int(brand, "subcaption_max_words", 6)
    exceeded = headline_count > headline_max or subcaption_count > subcaption_max
    return {
        "headline": headline_count,
        "headline_max": headline_max,
        "subcaption": subcaption_count,
        "subcaption_max": subcaption_max,
        "exceeded": exceeded,
    }


def estimate_headline_size(
    headline: str,
    subcaption: str,
    width: int,
    height: int,
    band_h: float,
    safe: int,
    brand: dict[str, Any],
    mode: str = "basic",
    font_scale: float = 1.0,
    headline_size_px: int | None = None,
    sub_size_px: int | None = None,
    lock_size_px: bool = False,
) -> tuple[int, int, bool, list[str], dict[str, Any]]:
    fixed_headline_size, fixed_sub_size = fixed_caption_sizes(brand, height)
    headline_size = max(1, int(headline_size_px)) if headline_size_px is not None else fixed_headline_size
    sub_size = max(1, int(sub_size_px)) if sub_size_px is not None else fixed_sub_size
    if mode == "creative" and not lock_size_px:
        try:
            scale = float(font_scale)
        except (TypeError, ValueError):
            scale = 1.0
        if not math.isfinite(scale) or scale <= 0:
            scale = 1.0
        headline_size = max(1, round(headline_size * scale))
        sub_size = max(1, round(sub_size * scale))
    overflow = estimate_caption_overflow(headline, subcaption, width, height, band_h, safe, headline_size, sub_size)
    word_count = word_count_status(headline, subcaption, brand)
    flags: list[str] = []
    if word_count["exceeded"]:
        flags.append("word_count_exceeded")
        return headline_size, sub_size, overflow, flags, word_count
    if not overflow:
        return headline_size, sub_size, False, flags, word_count
    if mode != "creative" or lock_size_px:
        return headline_size, sub_size, True, flags, word_count

    min_headline_size = max(1, math.floor(headline_size * 0.9))
    min_sub_size = max(1, math.floor(sub_size * 0.9))
    for scale_percent in range(99, 89, -1):
        candidate_headline = max(min_headline_size, round(headline_size * scale_percent / 100))
        candidate_sub = max(min_sub_size, round(sub_size * scale_percent / 100))
        if not estimate_caption_overflow(
            headline,
            subcaption,
            width,
            height,
            band_h,
            safe,
            candidate_headline,
            candidate_sub,
        ):
            return candidate_headline, candidate_sub, True, flags, word_count

    flags.append("caption_overflow_hard_fail")
    return min_headline_size, min_sub_size, True, flags, word_count


def resolve_local_image_path(value: str) -> Path | None:
    if re.match(r"^https?://", value, re.I):
        return None
    if value.startswith("file://"):
        return Path(value.removeprefix("file://"))
    path = Path(value)
    if not path.is_absolute():
        path = repo_root() / path
    return path.resolve()


def top_band_luminance(image_path: Path, band_h: float) -> float:
    with Image.open(image_path) as image:
        rgb = image.convert("RGB")
        width, height = rgb.size
        crop_h = max(1, round(height * band_h))
        stat = ImageStat.Stat(rgb.crop((0, 0, width, crop_h)))
    red, green, blue = stat.mean[:3]
    return (0.299 * red) + (0.587 * green) + (0.114 * blue)


def background_bank_files(brand: dict[str, Any]) -> list[str]:
    bank = brand.get("background_bank")
    if not isinstance(bank, list):
        return []
    files: list[str] = []
    for item in bank:
        if isinstance(item, dict) and item.get("file"):
            files.append(str(item["file"]))
        elif isinstance(item, str) and item.strip():
            files.append(item.strip())
    return files


def auto_background_for_frame(frame: dict[str, Any], brand: dict[str, Any]) -> str | None:
    files = background_bank_files(brand)
    if not files:
        return None
    try:
        order = int(frame.get("order") or 1)
    except (TypeError, ValueError):
        order = 1
    return files[(max(1, order) - 1) % len(files)]


def render_inline_text(value: str) -> str:
    value = value or ""
    parts: list[str] = []
    pos = 0
    token = re.compile(r"\[\[accent\]\](.*?)\[\[/accent\]\]", re.S)
    for match in token.finditer(value):
        parts.append(html.escape(value[pos : match.start()]).replace("\n", "<br>"))
        parts.append(f'<span class="hl-accent">{html.escape(match.group(1)).replace(chr(10), "<br>")}</span>')
        pos = match.end()
    parts.append(html.escape(value[pos:]).replace("\n", "<br>"))
    return "".join(parts)


def resolve_ui_image(ui_dir: Path, locale: str, name: str | None) -> Path | None:
    if not name:
        return None
    raw = Path(name)
    candidates: list[Path]
    if raw.is_absolute():
        candidates = [raw]
    else:
        candidates = [ui_dir / locale / raw, ui_dir / "shared" / raw]
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def pct(value: float, total: float) -> str:
    return f"{(value / total) * 100:.3f}%"


def resolve_screen_radius(meta: dict[str, Any]) -> str:
    css_value = str(meta.get("screen_radius_css") or "").strip()
    if css_value:
        return css_value
    try:
        radius_x = float(meta["screen_radius_pct"])
        radius_y = meta.get("screen_radius_pct_y")
        if radius_y is not None:
            return f"{radius_x:.3f}% / {float(radius_y):.3f}%"
        return f"{radius_x:.3f}%"
    except (KeyError, TypeError, ValueError):
        pass
    try:
        return f"{int(meta['screen_radius_px'])}px"
    except (KeyError, TypeError, ValueError):
        return "12%"


def resolve_screen_radius_px_pair(meta: dict[str, Any], screen_w: float, screen_h: float) -> tuple[float, float] | None:
    try:
        radius_x = float(meta.get("screen_radius_x_px"))
        radius_y = float(meta.get("screen_radius_y_px"))
        if radius_x > 0.0 and radius_y > 0.0:
            return radius_x, radius_y
    except (TypeError, ValueError):
        pass
    try:
        radius = float(meta.get("screen_radius_px"))
        if radius > 0.0:
            return radius, radius
    except (TypeError, ValueError):
        pass
    try:
        radius_x_pct = float(meta["screen_radius_pct"])
        radius_y_pct = float(meta.get("screen_radius_pct_y", radius_x_pct))
    except (KeyError, TypeError, ValueError):
        return None
    radius_x = screen_w * radius_x_pct / 100.0
    radius_y = screen_h * radius_y_pct / 100.0
    if radius_x <= 0.0 or radius_y <= 0.0:
        return None
    return radius_x, radius_y


def cover_fit_top_center(image: Image.Image, width: int, height: int) -> Image.Image:
    source = image.convert("RGBA")
    scale = max(width / source.width, height / source.height)
    resize_w = max(width, int(math.ceil(source.width * scale)))
    resize_h = max(height, int(math.ceil(source.height * scale)))
    resized = source.resize((resize_w, resize_h), Image.Resampling.LANCZOS)
    crop_x = max(0, (resize_w - width) // 2)
    return resized.crop((crop_x, 0, crop_x + width, height))


def _mask_alpha_for_bbox(mask: Image.Image, frame_size: tuple[int, int], screen_bbox: tuple[int, int, int, int]) -> Image.Image:
    x, y, w, h = screen_bbox
    alpha = mask.getchannel("A") if "A" in mask.getbands() else mask.convert("L")
    if mask.size == (w, h):
        return alpha
    if mask.size == frame_size:
        return alpha.crop((x, y, x + w, y + h))
    raise ValueError(f"screen mask size {mask.size} does not match screen bbox {(w, h)} or frame size {frame_size}")


def realistic_device_composite_data_uri(
    frame_path: Path,
    screen_mask_path: Path,
    app_image_path: Path,
    screen_bbox: list[float | int],
) -> str:
    """Return a frame-native PNG data URI: clipped app content with bezel composited on top."""
    if len(screen_bbox) != 4:
        raise ValueError("screen_bbox must be [x, y, w, h]")
    x, y, w, h = (int(round(float(value))) for value in screen_bbox)
    if w <= 0 or h <= 0:
        raise ValueError("screen_bbox dimensions must be positive")

    with Image.open(frame_path) as frame_image:
        frame_rgba = frame_image.convert("RGBA")
    frame_w, frame_h = frame_rgba.size
    if x < 0 or y < 0 or x + w > frame_w or y + h > frame_h:
        raise ValueError(f"screen_bbox {(x, y, w, h)} is outside frame size {(frame_w, frame_h)}")

    with Image.open(screen_mask_path) as mask_image:
        screen_alpha = _mask_alpha_for_bbox(mask_image.convert("RGBA"), (frame_w, frame_h), (x, y, w, h))
    with Image.open(app_image_path) as app_image:
        app_rgba = ImageOps.exif_transpose(app_image).convert("RGBA")

    app_screen = cover_fit_top_center(app_rgba, w, h)
    clipped_alpha = ImageChops.multiply(app_screen.getchannel("A"), screen_alpha)
    app_screen.putalpha(clipped_alpha)

    composed = Image.new("RGBA", (frame_w, frame_h), (0, 0, 0, 0))
    composed.alpha_composite(app_screen, dest=(x, y))
    composed.alpha_composite(frame_rgba, dest=(0, 0))

    buffer = io.BytesIO()
    composed.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def resolve_realistic_frame(root: Path, store: str, device: str, frame: dict[str, Any]) -> dict[str, Any]:
    key = str(frame.get("device_frame") or f"{store}_{device}")
    frame_dir = product_info_dir("device-frames") / key
    frame_path = frame_dir / "frame.png"
    meta_path = frame_dir / "meta.json"
    if not meta_path.is_file():
        return {"ok": False, "key": key, "reason": "missing_meta"}
    if not frame_path.is_file():
        # Ảnh khung Apple không nằm trong git: máy chưa có thì tự tải lại theo công thức trong meta.json.
        try:
            from fetch_apple_bezels import restore_dir

            restore_dir(frame_dir)
        except Exception as exc:  # noqa: BLE001 — tải hỏng thì rơi về khung CSS như trước, nhưng nói rõ lý do
            print(f"[device-frames] không tự tải lại được khung {key}: {exc}", file=sys.stderr)
    if not frame_path.is_file():
        return {"ok": False, "key": key, "reason": "missing_frame"}

    meta = read_json(meta_path)
    frame_size = meta.get("frame_size")
    screen_bbox = meta.get("screen_bbox")
    if (
        not isinstance(frame_size, list)
        or len(frame_size) != 2
        or not isinstance(screen_bbox, list)
        or len(screen_bbox) != 4
    ):
        return {"ok": False, "key": key, "reason": "invalid_meta"}

    try:
        frame_w, frame_h = (float(frame_size[0]), float(frame_size[1]))
        screen_x, screen_y, screen_w, screen_h = (float(value) for value in screen_bbox)
    except (TypeError, ValueError):
        return {"ok": False, "key": key, "reason": "invalid_meta_values"}

    if frame_w <= 0 or frame_h <= 0 or screen_w <= 0 or screen_h <= 0:
        return {"ok": False, "key": key, "reason": "invalid_meta_dimensions"}

    radius_pair = resolve_screen_radius_px_pair(meta, screen_w, screen_h)
    mask_path = frame_dir / "screen_mask.png"
    has_mask = mask_path.is_file()
    root_vars = {
        # Ghim tỉ lệ container = tỉ lệ khung bezel THẬT (không "auto") → container khít bezel,
        # nên --screen-x/y/w/h (% theo khung) khớp đúng bezel kể cả khi device_frame auto khác
        # output device. Trước đây aspect:auto làm container rộng hơn bezel → app-image lệch/tràn.
        "--frame-aspect": f"{frame_w:.3f} / {frame_h:.3f}",
        "--screen-x": pct(screen_x, frame_w),
        "--screen-y": pct(screen_y, frame_h),
        "--screen-w": pct(screen_w, frame_w),
        "--screen-h": pct(screen_h, frame_h),
        "--screen-radius": resolve_screen_radius(meta),
        "--screen-bleed": "0.6%",
    }

    return {
        "ok": True,
        "key": key,
        "frame_path": frame_path.resolve(),
        "screen_mask_path": mask_path.resolve() if has_mask else None,
        "screen_bbox": [screen_x, screen_y, screen_w, screen_h],
        "screen_radius_x_px": radius_pair[0] if radius_pair is not None else None,
        "screen_radius_y_px": radius_pair[1] if radius_pair is not None else None,
        "root_vars": root_vars,
    }


def auto_device_frame_requested(frame: dict[str, Any]) -> bool:
    raw = frame.get("device_frame")
    if raw is None:
        return True
    value = str(raw).strip().lower()
    return value == "" or value == "auto"


def preferred_physical_model(store: str, device: str) -> str:
    raw = f"{store}_{device}".lower()
    if "ipad13" in raw or "tablet10" in raw or "ipadpro13" in raw:
        return "ipad13"
    if "ipad" in raw or "tablet" in raw:
        return "ipad11"
    return "promax"


def fallback_device_frame_key(store: str, device: str) -> str:
    raw = f"{store}_{device}".lower()
    if "ipad13" in raw or "tablet10" in raw or "ipadpro13" in raw:
        return "apple_ipadpro13m4_silver"
    if "ipad" in raw or "tablet" in raw:
        return "apple_ipadpro11m4_silver"
    return "apple_iphone69"


def resolve_auto_device_frame(
    *,
    store: str,
    device: str,
    frame: dict[str, Any],
    brand: dict[str, Any],
    brand_json: Path,
    effective_bg: str,
    device_model_preference: str | None = None,
) -> dict[str, Any]:
    root = repo_root()
    brand_palette = load_brand_palette(brand_pack=product_info_dir(), brand_json=brand_json)
    allow_color_raw = frame.get("device_frame_allow_color") or frame.get("allow_color")
    allow_warm = bool(frame.get("device_frame_allow_warm") or frame.get("allow_warm"))
    allow_tier = frame.get("device_frame_allow_tier") or frame.get("allow_device_frame_tier") or frame.get("allow_tier_max")
    prefer = frame.get("device_frame_prefer") or frame.get("device_frame_prefer_color")
    device_model = (
        frame.get("device_model")
        or frame.get("device_frame_model")
        or device_model_preference
        or preferred_physical_model(store, device)
    )
    return select_device_frame(
        effective_bg,
        brand_palette,
        device_model=str(device_model),
        allow_tier=str(allow_tier) if allow_tier is not None else "T2",
        allow_warm=allow_warm,
        allow_color=str(allow_color_raw) if allow_color_raw is not None else None,
        prefer=str(prefer) if prefer is not None else None,
    )


def ui_status(image_path: Path | None, app_zone_w: int, app_zone_h: int) -> tuple[str, list[str]]:
    if image_path is None:
        return "placeholder", ["placeholder_ui"]
    try:
        with Image.open(image_path) as im:
            w, h = im.size
    except Exception:
        return "placeholder", ["placeholder_ui"]
    if w < app_zone_w or h < app_zone_h:
        return "low_res", ["low_res_ui"]
    return "real", []


def decor_html(items: list[dict[str, Any]] | None) -> str:
    if not items:
        return ""
    pos_map = {
        "tl": "left: var(--safe); top: var(--safe);",
        "tr": "right: var(--safe); top: var(--safe);",
        "bl": "left: var(--safe); bottom: var(--safe);",
        "br": "right: var(--safe); bottom: var(--safe);",
    }
    chunks: list[str] = []
    for item in items:
        if item.get("type") == "callout":
            chunks.append(f'<div class="decor callout">{html.escape(str(item.get("text", "")))}</div>')
            continue
        klass = "badge-rating" if item.get("type") == "badge-rating" else "badge-rating"
        style = pos_map.get(item.get("pos", "tr"), pos_map["tr"])
        chunks.append(f'<div class="decor {klass}" style="{style}">{html.escape(str(item.get("text", "")))}</div>')
    return "\n    ".join(chunks)


def card_html(
    *,
    image_path: Path | None,
    placeholder_text: str,
    style: str,
) -> str:
    if image_path is not None:
        image_html = f'<img class="app-image" src="{html.escape(image_path.as_uri(), quote=True)}" alt="">'
    else:
        image_html = f'<div class="app-image placeholder">{html.escape(placeholder_text)}</div>'
    return f'<div class="app-card" style="{html.escape(style, quote=True)}">{image_html}</div>'


def collage_cards_html(
    *,
    cards: list[dict[str, Any]],
    ui_dir: Path,
    locale: str,
    frame_width: int,
    default_radius: str,
    flags: list[str],
) -> str:
    chunks: list[str] = []
    for index, card in enumerate(cards, start=1):
        if not isinstance(card, dict):
            flags.append(f"collage_card_invalid:{index}")
            continue
        image_path = resolve_ui_image(ui_dir, locale, str(card.get("app_image") or ""))
        if image_path is None:
            flags.append("placeholder_ui")
            flags.append(f"placeholder_ui:card{index}")
        else:
            try:
                with Image.open(image_path) as image:
                    source_w, source_h = image.size
                card_w = frame_width * 0.46 * clamp_float(card.get("scale", 1.0), 0.0, 1.5, 1.0)
                card_h = card_w * 2532 / 1170
                if source_w < card_w or source_h < card_h:
                    flags.append("low_res_ui")
                    flags.append(f"low_res_ui:card{index}")
            except Exception:
                flags.append("placeholder_ui")
                flags.append(f"placeholder_ui:card{index}")
                image_path = None
        scale = clamp_float(card.get("scale", 1.0), 0.0, 1.5, 1.0)
        style_parts = [
            f"--card-x: {finite_float(card.get('x'), 50.0):.3f}%",
            f"--card-y: {finite_float(card.get('y'), 50.0):.3f}%",
            f"--card-w: {frame_width * 0.46 * scale:.3f}px",
            f"--card-rotate: {card_rotate_deg(card.get('rotate')):.3f}deg",
            f"--card-z: {int(finite_float(card.get('z'), 0.0))}",
        ]
        radius = card_radius_css(card.get("radius"), frame_width) if card.get("radius") is not None else default_radius
        style_parts.append(f"--card-radius-local: {radius}")
        chunks.append(
            card_html(
                image_path=image_path,
                placeholder_text=f"APP UI - card {index}",
                style="; ".join(style_parts) + ";",
            )
        )
    return '<div class="app-collage">\n        ' + "\n        ".join(chunks) + "\n      </div>"


def compose_html(
    *,
    brand_json: Path,
    template_dir: Path,
    store: str,
    device: str,
    locale: str,
    style_key: str,
    frame: dict[str, Any],
    ui_dir: Path,
    out_html: Path,
    placeholder_ok: bool,
    mode: str = "basic",
    set_device_style: str | None = None,
    set_layout: str | None = None,
    set_band_pos: str | None = None,
    set_card_radius: float | None = None,
    headline_size_px: int | None = None,
    sub_size_px: int | None = None,
) -> dict[str, Any]:
    """Create one frame HTML and return render metadata.

    Return fields include caption sizing, word_count gate details, and flags such as
    auto_text_theme:<light|dark>, word_count_exceeded, caption_overflow, and
    caption_overflow_hard_fail.
    """
    root = repo_root()
    brand = read_json(brand_json)
    brand = apply_store_screenshot_layout(brand, store)
    device_spec = get_device_spec(store, device, template_dir)
    width = int(device_spec["width"])
    height = int(device_spec["height"])
    safe = round(min(width, height) * 0.05)
    flags: list[str] = []
    mode, mode_flags = normalize_mode(mode)
    flags.extend(mode_flags)
    creative_mode = mode == "creative"
    effective_set_device_style = normalize_optional_setting(set_device_style) or inferred_device_style(device)
    effective_set_layout = normalize_optional_setting(set_layout) or "band"
    effective_set_band_pos = normalize_band_pos(set_band_pos)

    styles = brand["styles"]
    if not creative_mode and frame_has_value(frame, "style_override"):
        flags.append("basic_ignored_override:style_override")
    resolved_style = (frame.get("style_override") or style_key) if creative_mode else style_key
    layout_profile = resolve_layout_profile(brand, resolved_style, locale, store)
    profile_layout: dict[str, Any] = {}
    profile_caption_lock = False
    profile_headline_size_px: int | None = None
    profile_sub_size_px: int | None = None
    if layout_profile is not None:
        profile_layout = layout_profile["layout"] if isinstance(layout_profile.get("layout"), dict) else {}
        profile_has_layout = any(
            key in profile_layout
            for key in ("band_h", "band_h_by_role", "headline_size_ratio", "sub_size_ratio")
        )
        if profile_has_layout:
            flags.append(f"layout_profile:{layout_profile['style']}:{layout_profile['language']}:{store}")
            brand = dict(brand)
            brand["screenshot_layout"] = recursive_merge(screenshot_layout(brand), profile_layout)
            profile_headline_size_px, profile_sub_size_px = fixed_caption_sizes(brand, height)
            profile_caption_lock = True
            flags.append("layout_profile_caption_size_locked")
        if creative_mode:
            frame = apply_kanji_profile_defaults(frame, layout_profile, flags)
    style = styles.get("evergreen") or styles[resolved_style]
    colors = brand["colors"]
    # Kanji-style (optional): two-tier headline + highlighter block on pastel bg.
    # Triggered by frame.highlight_color; absent → engine behaves exactly as before.
    if not creative_mode and frame_has_value(frame, "highlight_color"):
        flags.append("basic_ignored_override:highlight_color")
    if not creative_mode and frame_has_value(frame, "accent"):
        flags.append("basic_ignored_override:accent")
    highlight_raw = str(frame.get("highlight_color") or "").strip() if creative_mode else ""
    accent_raw = str(frame.get("accent") or "").strip() if creative_mode else ""
    kanji_style = bool(highlight_raw)
    has_key_color = bool(str(frame.get("key_color") or "").strip())
    if kanji_style:
        pastel = str(frame.get("bg") or "").strip()
        if not HEX_RE.match(pastel):
            pastel = lighten_hex(colors["primary"], 0.84)  # default pale-blue tint
        bg = pastel
        bg2 = lighten_hex(pastel, 0.4)
        accent = resolve_key_color(highlight_raw, brand)  # highlighter block colour
    elif has_key_color:
        key_color = resolve_key_color(str(frame["key_color"]), brand)
        bg = key_color
        bg2 = lighten_hex(key_color)
        accent = key_color
    else:
        bg = frame.get("bg") or style.get("bg")
        bg2 = style.get("bg2", bg)
        accent = style.get("accent", colors.get("accent"))
    if accent_raw:
        accent = resolve_key_color(accent_raw, brand)

    basic_band_h = default_band_h(frame.get("role", ""), brand)
    if profile_caption_lock:
        if "band_h" in frame and frame.get("band_h") is not None:
            profile_band_h = band_h_from_layout(profile_layout, frame.get("role", ""), basic_band_h, role_specific=True)
            if numeric_override_differs(frame.get("band_h"), profile_band_h):
                flags.append("layout_profile_ignored_override:band_h")
        band_h = band_h_from_layout(profile_layout, frame.get("role", ""), basic_band_h, role_specific=True)
    elif not creative_mode:
        if "band_h" in frame and frame.get("band_h") is not None and numeric_override_differs(frame.get("band_h"), basic_band_h):
            flags.append("basic_ignored_override:band_h")
        band_h = basic_band_h
    elif kanji_style and not frame.get("band_h"):
        band_h = 0.30  # two-tier headline + subcaption needs a taller band
    else:
        band_h = float(frame.get("band_h") or basic_band_h)
    app_zone_ratio = max(0.1, 1.0 - band_h - (safe / height))
    if not creative_mode:
        frame_device_style = normalize_optional_setting(frame.get("device_style"))
        frame_layout = normalize_optional_setting(frame.get("layout"))
        if frame_device_style is not None and frame_device_style != effective_set_device_style:
            flags.append("basic_ignored_override:device_style")
        if frame_layout is not None and frame_layout != effective_set_layout:
            flags.append("basic_ignored_override:layout")
        frame_band_pos = normalize_optional_setting(frame.get("band_pos"))
        basic_band_pos = effective_set_band_pos or "top"
        if frame_band_pos is not None and frame_band_pos != basic_band_pos:
            flags.append("basic_ignored_override:band_pos")
        if "font_scale" in frame and frame.get("font_scale") is not None and numeric_override_differs(frame.get("font_scale"), 1.0):
            flags.append("basic_ignored_override:font_scale")
        if "card_rotate" in frame and frame.get("card_rotate") is not None and numeric_override_differs(frame.get("card_rotate"), 0.0):
            flags.append("basic_ignored_override:card_rotate")
        frame_text_align = normalize_text_align(frame.get("text_align"))
        if frame_text_align is not None and frame_text_align != "center":
            flags.append("basic_ignored_override:text_align")
        if frame_has_cards(frame):
            flags.append("basic_ignored_override:cards")
    effective_device_style = (
        normalize_optional_setting(frame.get("device_style")) if creative_mode else None
    ) or effective_set_device_style
    effective_layout = (normalize_optional_setting(frame.get("layout")) if creative_mode else None) or effective_set_layout
    font_scale = float(frame.get("font_scale") or 1.0) if creative_mode else 1.0
    text_align = normalize_text_align(frame.get("text_align")) if creative_mode else None
    text_align = text_align or "center"
    card_radius_value = frame.get("card_radius")
    if card_radius_value is None:
        card_radius_value = set_card_radius
    effective_card_radius = card_radius_css(card_radius_value, width)
    effective_card_rotate = card_rotate_deg(frame.get("card_rotate")) if creative_mode else 0.0
    effective_headline_size_px = headline_size_px
    effective_sub_size_px = sub_size_px
    if profile_caption_lock:
        if "font_scale" in frame and frame.get("font_scale") is not None and numeric_override_differs(frame.get("font_scale"), 1.0):
            flags.append("layout_profile_ignored_override:font_scale")
        if headline_size_px is not None and int(headline_size_px) != profile_headline_size_px:
            flags.append("layout_profile_ignored_override:headline_size_px")
        if sub_size_px is not None and int(sub_size_px) != profile_sub_size_px:
            flags.append("layout_profile_ignored_override:sub_size_px")
        effective_headline_size_px = profile_headline_size_px
        effective_sub_size_px = profile_sub_size_px
    caption_flags: list[str]
    word_count: dict[str, Any]
    headline_size, sub_size, caption_overflow, caption_flags, word_count = estimate_headline_size(
        frame.get("headline", ""),
        frame.get("subcaption", ""),
        width,
        height,
        band_h,
        safe,
        brand,
        mode=mode,
        font_scale=font_scale,
        headline_size_px=effective_headline_size_px,
        sub_size_px=effective_sub_size_px,
        lock_size_px=profile_caption_lock,
    )
    flags.extend(caption_flags)

    bg_ai = frame.get("bg_ai")
    has_explicit_bg = bool(str(frame.get("bg") or "").strip())
    if not bg_ai and not has_key_color and not kanji_style and not has_explicit_bg:
        bg_ai = auto_background_for_frame(frame, brand)
        if bg_ai:
            flags.append(f"auto_bg_ai:{Path(str(bg_ai)).name}")
    has_background = bool(bg_ai) or has_key_color or kanji_style or has_explicit_bg
    if not kanji_style and not has_background:
        order = frame.get("order", "?")
        role = str(frame.get("role") or "?").strip() or "?"
        raise ValueError(
            f"Frame {order} ({role}): thiếu nền — flow không tự vẽ nền. "
            "Hãy cung cấp một trong: bg_ai (file nền), bg (hex), key_color, "
            "hoặc bật background_bank/set trong brand pack."
        )
    explicit_text_theme = "text_theme" in frame and frame.get("text_theme") is not None and str(frame.get("text_theme")).strip()
    raw_text_theme = str(frame.get("text_theme") or "light").strip().lower()
    text_theme = raw_text_theme if raw_text_theme in TEXT_THEMES else "light"
    if bg_ai and not explicit_text_theme:
        bg_path = resolve_local_image_path(str(bg_ai))
        if bg_path and bg_path.is_file():
            threshold = layout_float(brand, "contrast_luminance_threshold", 160)
            luminance = top_band_luminance(bg_path, band_h)
            text_theme = "dark" if luminance >= threshold else "light"
            flags.append(f"auto_text_theme:{text_theme}")
        else:
            flags.append("auto_text_theme_unavailable")
    if kanji_style:
        text_color = colors["ink"]
        text_shadow_color = "rgba(0,0,0,0.10)"
        hl_block_bg = accent
        hl_word_color = colors["paper"] if hex_luminance(hl_block_bg) < 160 else colors["ink"]
        pre_size = max(1, round(headline_size * 0.74))
        headline_inner = f'<span class="hl-block">{render_inline_text(frame.get("headline", ""))}</span>'
        headline_pre_html = render_inline_text(frame.get("headline_pre", ""))
    else:
        text_color = colors["primary"] if text_theme == "dark" else colors["paper"]
        text_shadow_color = "rgba(0,0,0,0.12)" if text_theme == "dark" else "rgba(0,0,0,0.30)"
        headline_inner = render_inline_text(frame.get("headline", ""))
        headline_pre_html = ""

    # `cjk_declared` là CỔNG: chỉ locale được khai tường minh trong
    # brand-tokens.cjk_headline_role_by_locale mới nhận hành vi mới (phông CJK đỡ
    # phụ đề + khai đủ dải nét). Locale CJK KHÔNG khai giữ nguyên hành vi cũ từng
    # ký tự — nếu không, mọi sản phẩm khác có cjk_locales (vd MA khai ja/zh-TW/zh-Hant)
    # sẽ dựng ra ảnh khác bản đã chốt mà không ai yêu cầu.
    cjk_declared = False
    if locale in CJK_LOCALES:
        cjk_role = CJK_HEADLINE_ROLE_BY_LOCALE.get(locale)
        headline_font = brand["fonts"].get(cjk_role) if cjk_role else None
        cjk_declared = headline_font is not None
        if headline_font is None:
            headline_font = brand["fonts"]["headline_cjk"]
    else:
        headline_font = brand["fonts"]["headline"]
    body_font = brand["fonts"]["body"]
    # Locale CJK ĐÃ KHAI: phông tiêu đề cũng đỡ luôn phụ đề (Mulish không có chữ
    # Hán), nên phải khai đủ dải nét — khai một nét thì phụ đề nét 600 lấy sai
    # instance. Locale chưa khai giữ nguyên "800" như trước.
    font_block = "\n".join(
        [font_face(headline_font, "100 900" if cjk_declared else "800"),
         font_face(body_font, "100 900")]
        + [font_face(font, "100 900") for font in _native_script_fallback_fonts()]
    )

    bg_texture = str(frame.get("bg_texture") or "").strip().lower()
    bg_class = "ai" if bg_ai else (bg_texture if bg_texture in {"flat", "solid"} else ("flat" if kanji_style else "solid"))
    band_pos = (frame.get("band_pos") or default_band_pos(frame.get("role", ""))) if creative_mode else (effective_set_band_pos or "top")
    frame_classes = [f"band-{band_pos}"]
    if kanji_style:
        frame_classes.append("style-kanji")
    if effective_layout == "overlay":
        frame_classes.append("layout-overlay")
    device_style = effective_device_style
    device_class = "" if device_style == "phone" else device_style
    collage_cards = frame.get("cards") if creative_mode and frame_has_cards(frame) else []
    ui_path = None if collage_cards else resolve_ui_image(ui_dir, locale, frame.get("app_image"))
    realistic_frame: dict[str, Any] | None = None
    device_needs_rim_shadow = False
    if device_style == "realistic" and not collage_cards:
        if auto_device_frame_requested(frame):
            effective_bg = str(bg_ai or bg)
            frame = dict(frame)
            explicit_device_model = bool(
                str(frame.get("device_model") or frame.get("device_frame_model") or "").strip()
            )
            inferred_device_model: str | None = None
            if not explicit_device_model and ui_path is not None:
                try:
                    inferred_device_model = infer_device_model_from_image(ui_path, None)
                    if inferred_device_model:
                        flags.append(f"auto_device_model:{inferred_device_model}")
                        flags.append("auto_device_model_source:screenshot")
                except Exception as exc:
                    flags.append(f"auto_device_model_failed:{type(exc).__name__}")
            try:
                selected_frame = resolve_auto_device_frame(
                    store=store,
                    device=device,
                    frame=frame,
                    brand=brand,
                    brand_json=brand_json,
                    effective_bg=effective_bg,
                    device_model_preference=inferred_device_model,
                )
                selected_key = str(selected_frame.get("chosen_key") or selected_frame["key"])
                frame["device_frame"] = selected_key
                flags.append(f"auto_device_frame:{selected_key}")
                contrast_verdict = selected_frame.get("contrast_verdict")
                if contrast_verdict:
                    flags.append(f"device_frame_contrast:{contrast_verdict}")
                auto_reason = str(selected_frame.get("reason") or "").strip()
                if auto_reason:
                    auto_reason = re.sub(r"\s+", " ", auto_reason)[:220]
                    flags.append(f"auto_device_frame_reason:{auto_reason}")
                for warning in selected_frame.get("warnings") or []:
                    warning_text = re.sub(r"\s+", " ", str(warning))[:180]
                    flags.append(f"auto_device_frame_warning:{warning_text}")
                if selected_frame.get("needs_rim_shadow"):
                    device_needs_rim_shadow = True
                    flags.append("auto_device_frame_needs_rim_shadow")
            except Exception as exc:
                fallback_key = fallback_device_frame_key(store, device)
                frame["device_frame"] = fallback_key
                flags.append(f"auto_device_frame_failed:{type(exc).__name__}")
                flags.append(f"auto_device_frame_fallback:{fallback_key}")
        resolved_realistic = resolve_realistic_frame(root, store, device, frame)
        if resolved_realistic.get("ok"):
            realistic_frame = resolved_realistic
            device_class = "realistic rim-shadow" if device_needs_rim_shadow else "realistic"
            flags.append(f"realistic_frame:{resolved_realistic['key']}")
            if ui_path is not None:
                try:
                    screen_bbox = realistic_frame.get("screen_bbox")
                    radius_x = realistic_frame.get("screen_radius_x_px")
                    radius_y = realistic_frame.get("screen_radius_y_px")
                    if screen_bbox is not None and radius_x is not None and radius_y is not None:
                        clipped_corners = detect_corner_content(ui_path, screen_bbox, radius_x, radius_y)
                        if clipped_corners:
                            flags.append(f"content_in_corner:{','.join(clipped_corners)}")
                except Exception as exc:
                    error_text = re.sub(r"\s+", "_", str(exc))[:120]
                    flags.append(f"content_in_corner_check_failed:{type(exc).__name__}:{error_text}")
        else:
            device_class = ""
            flags.append("realistic_frame_fallback_css")
            flags.append(f"realistic_frame_missing:{resolved_realistic['key']}:{resolved_realistic['reason']}")

    app_zone_w = max(1, width - round(safe * 3))
    app_zone_h = max(1, round(height * app_zone_ratio) - safe)
    if collage_cards:
        status = "collage"
        app_zone_class = "has-collage"
        app_zone_html = collage_cards_html(
            cards=collage_cards,
            ui_dir=ui_dir,
            locale=locale,
            frame_width=width,
            default_radius=effective_card_radius,
            flags=flags,
        )
    else:
        app_zone_class = ""
        status, ui_flags = ui_status(ui_path, app_zone_w, app_zone_h)
        flags.extend(ui_flags)
        if status == "placeholder" and not placeholder_ok:
            flags.append("placeholder_requires_review")
        composed_realistic = (
            ui_path is not None
            and status != "placeholder"
            and realistic_frame is not None
            and realistic_frame.get("screen_mask_path") is not None
        )
        if composed_realistic:
            composed_uri = realistic_device_composite_data_uri(
                realistic_frame["frame_path"],
                realistic_frame["screen_mask_path"],
                ui_path,
                realistic_frame["screen_bbox"],
            )
            app_image_html = f'<img class="device-composed" src="{html.escape(composed_uri, quote=True)}" alt="">'
            flags.append("realistic_frame_precomposed")
        elif ui_path:
            app_image_html = f'<img class="app-image" src="{html.escape(ui_path.as_uri(), quote=True)}" alt="">'
            if realistic_frame is not None:
                flags.append("realistic_frame_fallback_app_image")
        else:
            app_image_html = '<div class="app-image placeholder">APP UI - waiting for real image</div>'
            if realistic_frame is not None:
                flags.append("realistic_frame_fallback_placeholder")
        if realistic_frame is not None and not composed_realistic:
            bezel_uri = realistic_frame["frame_path"].as_uri()
            app_image_html += f'\n          <img class="device-bezel" src="{html.escape(bezel_uri, quote=True)}" alt="">'
        app_zone_html = (
            f'<div class="device-frame {html.escape(device_class, quote=True)}">\n'
            '        <span class="device-btn btn-mute"></span>\n'
            '        <span class="device-btn btn-vol-up"></span>\n'
            '        <span class="device-btn btn-vol-down"></span>\n'
            '        <span class="device-btn btn-power"></span>\n'
            f'        {app_image_html}\n'
            '      </div>'
        )

    root_vars = {
        "--frame-w": f"{width}px",
        "--frame-h": f"{height}px",
        "--safe": f"{safe}px",
        "--bg": bg,
        "--bg2": bg2,
        "--accent": accent,
        "--ink": colors["ink"],
        "--paper": colors["paper"],
        "--text-color": text_color,
        "--text-shadow-color": text_shadow_color,
        "--band-h": f"{band_h * 100:.3f}%",
        "--app-zone-h": f"{app_zone_ratio * 100:.3f}%",
        "--headline-size": f"{headline_size}px",
        "--sub-size": f"{sub_size}px",
        "--headline-font": font_family_stack(str(headline_font["family"])),
        "--sub-font": font_family_stack(
            str(body_font["family"]),
            [str(headline_font["family"])] if cjk_declared else (),
        ),
        "--card-radius": effective_card_radius,
        "--card-rotate": f"{effective_card_rotate:.3f}deg",
        "--text-align": text_align,
        "--caption-align": caption_align_items(text_align),
    }
    if bg_ai:
        root_vars["--ai-bg"] = css_url(bg_ai)
    if kanji_style:
        root_vars["--hl-block-bg"] = hl_block_bg
        root_vars["--hl-word-color"] = hl_word_color
        root_vars["--pre-size"] = f"{pre_size}px"
        root_vars["--pre-color"] = colors["ink"]
    if realistic_frame is not None:
        root_vars.update(realistic_frame["root_vars"])
    root_vars_css = " ".join(f"{key}: {value};" for key, value in root_vars.items())

    template = (template_dir / "frame.html.tmpl").read_text(encoding="utf-8")
    frame_css = (template_dir / "frame.css").read_text(encoding="utf-8")
    frame_css = frame_css.replace("{{", "{ {").replace("}}", "} }")
    replacements = {
        "{{FONT_FACE_BLOCK}}": font_block,
        "{{ROOT_VARS}}": root_vars_css,
        "{{FRAME_CSS}}": frame_css,
        "{{FRAME_CLASS}}": " ".join(frame_classes),
        "{{BG_CLASS}}": bg_class,
        "{{APP_ZONE_CLASS}}": app_zone_class,
        "{{APP_ZONE_HTML}}": app_zone_html,
        "{{HEADLINE_PRE_HTML}}": headline_pre_html,
        "{{HEADLINE_HTML}}": headline_inner,
        "{{SUBCAPTION_HTML}}": render_inline_text(frame.get("subcaption", "")),
        "{{SCRIM_HTML}}": '<div class="scrim"></div>' if effective_layout == "overlay" else "",
        "{{DECOR_HTML}}": decor_html(frame.get("decor")),
        "{{LANG}}": html.escape(locale),
    }
    output = template
    for _ in range(3):
        before = output
        for placeholder, value in replacements.items():
            output = output.replace(placeholder, value)
        if output == before:
            break
    output = output.replace("{{PLACEHOLDER}}", "placeholder")
    unreplaced = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", output)))
    if unreplaced:
        raise ValueError(f"Unreplaced placeholders: {', '.join(unreplaced)}")

    out_path = out_html if out_html.is_absolute() else root / out_html
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output, encoding="utf-8", newline="\n")
    if caption_overflow:
        flags.append("caption_overflow")
    return {
        "html_path": str(out_path.resolve()),
        "mode": mode,
        "width": width,
        "height": height,
        "band_h": band_h,
        "band_pos": band_pos,
        "text_theme": text_theme,
        "headline_size": headline_size,
        "headline_size_px": headline_size,
        "sub_size": sub_size,
        "sub_size_px": sub_size,
        "caption_overflow": caption_overflow,
        "word_count": word_count,
        "app_status": status,
        "font_headline": headline_font["family"],
        "layout_profile": (
            {
                "style": layout_profile["style"],
                "language": layout_profile["language"],
                "store": layout_profile["store"],
            }
            if profile_caption_lock and layout_profile is not None
            else None
        ),
        "flags": flags,
    }


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()
    result = compose_html(
        brand_json=(root / args.brand_json).resolve() if not args.brand_json.is_absolute() else args.brand_json.resolve(),
        template_dir=(root / args.template_dir).resolve() if not args.template_dir.is_absolute() else args.template_dir.resolve(),
        store=args.store,
        device=args.device,
        locale=args.locale,
        style_key=args.style,
        frame=load_frame(args.frame),
        ui_dir=(root / args.ui_dir).resolve() if not args.ui_dir.is_absolute() else args.ui_dir.resolve(),
        out_html=(root / args.out_html).resolve() if not args.out_html.is_absolute() else args.out_html.resolve(),
        placeholder_ok=args.placeholder_ok,
        mode=args.mode,
        set_device_style=args.set_device_style,
        set_layout=args.set_layout,
        set_band_pos=args.set_band_pos,
        set_card_radius=args.set_card_radius,
        headline_size_px=args.headline_size_px,
        sub_size_px=args.sub_size_px,
    )
    print_json(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
