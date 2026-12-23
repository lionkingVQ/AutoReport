"""Bảng màu của email báo cáo — đọc từ brand guideline CỦA SẢN PHẨM lúc chạy, không gõ hex vào code.

Nguồn (theo phép đổi gốc `products/<MÃ>/product-info/`):
  - `brand-tokens.json`  → `color_aliases` (TỪ KHOÁ tìm trong guideline) + `font_lookup.body.family`
  - `brand-guideline.md` → bảng màu (cột 1 = tên, cột 2 = mã hex); dòng có ≥5 hex = một dải sắc độ nhạt → đậm

Cơ chế tìm màu giống bộ giải brand của engine ảnh store (từ khoá khớp theo TÊN dòng, dòng đầu tiên thắng),
nên đổi màu ở guideline là mail đổi theo — không có chỗ thứ hai để sửa.

Màu dẫn xuất (tiêu đề bảng, viền, dòng so le…) tính từ màu chính bằng phép trộn với trắng/đen, không khai thêm.
Thiếu guideline / thiếu màu chính → báo lỗi rõ, KHÔNG lùi về màu của sản phẩm khác.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from product import product_info_dir  # noqa: E402
import registry  # noqa: E402

HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}\b")
WHITE = "#FFFFFF"
BLACK = "#000000"
ACCENT_MIN_CONTRAST = 2.9


class PaletteError(RuntimeError):
    """Thiếu khai báo màu của sản phẩm — dừng, không mượn màu sản phẩm khác."""


# ── số học màu ────────────────────────────────────────────────────────────────
def _rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def _hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def mix(base: str, other: str, share: float) -> str:
    """Trộn `base` với `other`; `share` = phần của `other` (0..1)."""
    a, b = _rgb(base), _rgb(other)
    return _hex(tuple(a[i] * (1 - share) + b[i] * share for i in range(3)))


def luminance(value: str) -> float:
    def lin(c: int) -> float:
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = _rgb(value)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def _darken_until(value: str, background: str, minimum: float) -> str:
    """Đậm dần `value` (trộn đen) tới khi đủ tương phản trên `background`."""
    out = value
    for step in range(1, 21):
        if contrast(out, background) >= minimum:
            return out
        out = mix(value, BLACK, step * 0.05)
    return out


# ── đọc guideline ─────────────────────────────────────────────────────────────
def _norm_name(cell: str) -> str:
    return re.sub(r"[*`]", "", cell).strip().lower()


def parse_guideline(text: str) -> tuple[list[tuple[str, str]], list[tuple[str, list[str]]]]:
    """→ (named, ramps). named = [(tên chuẩn hoá, hex)], ramps = [(tên nhóm, [hex nhạt → đậm])]."""
    named: list[tuple[str, str]] = []
    ramps: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        hexes = HEX_RE.findall(cells[1])
        if len(hexes) >= 5:
            ramps.append((_norm_name(cells[0]), [h.upper() for h in hexes]))
        elif hexes:
            named.append((_norm_name(cells[0]), hexes[0].upper()))
    return named, ramps


def _find(named: list[tuple[str, str]], keywords: list[str]) -> tuple[str, str] | None:
    for keyword in keywords:
        key = keyword.lower()
        for name, value in named:
            if key in name:
                return name, value
    return None


@dataclass
class Palette:
    code: str
    brand: str
    main: str
    banner: str  # nền banner + chữ ký: màu chính đã làm ĐẬM tới khi chữ trắng đạt tương phản ≥ 6:1 (màu chính nguyên bản quá chói)
    main_dark: str
    head_bg: str
    border: str
    zebra: str
    bg_outer: str
    accent: str
    accent_tint: str
    accent_ink: str
    ink: str
    muted: str
    font_stack: str
    notes: list[str] = field(default_factory=list)
    sources: dict[str, str] = field(default_factory=dict)


def load_palette(code: str) -> Palette:
    info = product_info_dir(code=code)
    tokens_path, guide_path = info / "brand-tokens.json", info / "brand-guideline.md"
    if not tokens_path.is_file() or not guide_path.is_file():
        raise PaletteError(
            f"{code}: thiếu {tokens_path.name if not tokens_path.is_file() else guide_path.name} "
            f"trong {info} — khai brand guideline của sản phẩm trước, không mượn màu sản phẩm khác."
        )
    tokens = json.loads(tokens_path.read_text(encoding="utf-8-sig"))
    named, ramps = parse_guideline(guide_path.read_text(encoding="utf-8"))
    aliases = tokens.get("color_aliases") or {}
    notes: list[str] = []
    sources: dict[str, str] = {}

    def pick(role: str, required: bool = False) -> str | None:
        found = _find(named, aliases.get(role) or [])
        if found:
            sources[role] = f"{found[0]} {found[1]}"
            return found[1]
        if required:
            raise PaletteError(
                f"{code}: không tìm thấy màu `{role}` trong brand-guideline.md "
                f"(từ khoá khai ở brand-tokens.json: {aliases.get(role)})."
            )
        return None

    main = pick("primary", required=True)
    accent = pick("accent") or pick("secondary") or main
    ink = pick("ink") or "#222222"
    paper = pick("paper") or WHITE

    # Màu nhấn chỉ dùng cho vạch/nhãn (không phải chữ). Quá nhạt để thấy được trên nền trắng
    # → lấy bậc đậm hơn cùng dải trong guideline (ngưỡng ~3:1 của đồ hoạ, làm tròn xuống 2,9).
    if contrast(accent, WHITE) < ACCENT_MIN_CONTRAST:
        for ramp_name, ramp in ramps:
            accent_name = sources.get("accent", "")
            if accent in ramp or ramp_name in accent_name:
                darker = [h for h in ramp[ramp.index(accent):] if contrast(h, WHITE) >= ACCENT_MIN_CONTRAST] if accent in ramp else []
                if darker:
                    notes.append(f"màu nhấn {accent} quá nhạt → lấy bậc đậm hơn cùng dải `{ramp_name}`: {darker[0]}")
                    accent = darker[0]
                break

    head_bg = mix(main, WHITE, 0.88)
    main_dark = _darken_until(mix(main, BLACK, 0.30), head_bg, 7.0)
    banner = _darken_until(main, WHITE, 6.0)
    bg_outer = paper if paper.upper() != WHITE else mix(main, WHITE, 0.97)
    body_font = ((tokens.get("font_lookup") or {}).get("body") or {}).get("family")
    font_stack = (f"{body_font}," if body_font else "") + "'Segoe UI',Arial,Helvetica,sans-serif"

    return Palette(
        code=code,
        brand=registry.project(code).get("name", code),
        main=main,
        banner=banner,
        main_dark=main_dark,
        head_bg=head_bg,
        border=mix(main, WHITE, 0.72),
        zebra=mix(main, WHITE, 0.96),
        bg_outer=bg_outer,
        accent=accent,
        accent_tint=mix(accent, WHITE, 0.88),
        accent_ink=_darken_until(mix(accent, BLACK, 0.55), mix(accent, WHITE, 0.88), 7.0),
        ink=ink,
        muted=_darken_until(mix(ink, WHITE, 0.30), WHITE, 5.5),
        font_stack=font_stack,
        notes=notes,
        sources=sources,
    )


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not sys.argv[1:]:
        raise SystemExit("Cách dùng: python scripts/email_report/palette.py <MÃ> [<MÃ> ...]")
    for product_code in sys.argv[1:]:
        p = load_palette(product_code)
        print(product_code, p.brand, {k: v for k, v in p.__dict__.items() if k not in ("code", "brand")})
