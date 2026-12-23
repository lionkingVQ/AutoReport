from __future__ import annotations

"""Build a self-contained ASO background/style picker HTML fragment.

The output is intended for Artifact publishing: no document wrapper, no external
assets, and every available preview image is embedded as a JPEG data URI.
"""

import argparse
import base64
import html
import io
import json
import os
import re
import sys
from collections import OrderedDict
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402

def _brand_hex(role: str, fallback: str = "#4A5568") -> str:
    """Mã màu brand theo vai trò — đọc brand.json / brand-tokens, không viết cứng."""
    import json as _json
    from pathlib import Path as _Path

    # Đọc QUA BỘ GIẢI theo sản phẩm. Bản cũ dò đúng một đường `references/product-info/...`
    # (đã dời) rồi NUỐT exception và trả về mã xám gõ cứng ⇒ bảng chọn nền hiện màu xám
    # thay vì màu thương hiệu, không một dòng báo nào.
    for _src in (product_info_dir("brand-tokens.json"),):
        try:
            d = _json.loads(_Path(_src).read_text(encoding="utf-8-sig"))
        except Exception as _exc:
            print(f"[bg-picker] khong doc duoc brand-tokens ({_src}): {_exc}", file=_sys_pi.stderr)
            continue
        pal = d.get("background_palette") or {}
        alias = (d.get("color_aliases") or {}).get(role) or []
        for key in [role] + list(alias):
            if key in pal:
                return pal[key]
    return fallback




DEFAULT_STYLES_JSON = product_info_dir("aso-design-styles.json")
DEFAULT_BACKGROUNDS_ROOT = product_info_dir("aso-backgrounds")
JPEG_QUALITY = 80


def configure_stdout() -> None:
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except AttributeError:
            os.environ.setdefault("PYTHONIOENCODING", "utf-8")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build an Artifact-ready HTML fragment for choosing ASO backgrounds and design style."
    )
    parser.add_argument("--brand-json", required=True, type=Path, help="Resolved brand.json path")
    parser.add_argument(
        "--styles-json",
        type=Path,
        default=DEFAULT_STYLES_JSON,
        help="Design styles registry JSON path",
    )
    parser.add_argument("--out", required=True, type=Path, help="Output .html fragment path")
    parser.add_argument(
        "--backgrounds-root",
        type=Path,
        default=DEFAULT_BACKGROUNDS_ROOT,
        help="Base directory used to resolve relative background image paths",
    )
    parser.add_argument("--thumb-w", type=int, default=190, help="Background thumbnail target width")
    return parser.parse_args()


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def resolve_arg_path(path: Path, root: Path) -> Path:
    return path.resolve() if path.is_absolute() else (root / path).resolve()


def resolve_asset_path(value: Any, bases: list[Path]) -> Path | None:
    if value is None:
        return None
    raw = str(value).strip()
    if not raw:
        return None
    path = Path(raw)
    if path.is_absolute():
        return path.resolve()
    for base in bases:
        candidate = (base / path).resolve()
        if candidate.exists():
            return candidate
    return (bases[0] / path).resolve() if bases else path.resolve()


def image_data_uri(path: Path | None, target_w: int, quality: int = JPEG_QUALITY) -> str | None:
    if path is None or not path.is_file():
        return None
    try:
        with Image.open(path) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            width, height = image.size
            if width > target_w:
                target_h = max(1, round(height * target_w / width))
                image = image.resize((target_w, target_h), Image.Resampling.LANCZOS)
            buffer = io.BytesIO()
            image.save(buffer, format="JPEG", quality=quality, optimize=True)
    except (OSError, ValueError):
        return None
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def attr(value: Any) -> str:
    return esc(value).replace("\n", " ")


def title_value(value: Any) -> str:
    text = str(value or "").strip()
    return text[:1].upper() + text[1:] if text else "Unspecified"


def slug_class(value: Any, fallback: str = "other") -> str:
    text = re.sub(r"[^a-z0-9]+", "-", str(value or "").lower()).strip("-")
    return text or fallback


def mode_class(mode: Any) -> str:
    normalized = str(mode or "").strip().lower()
    if normalized in {"basic", "creative"}:
        return f"mode-{normalized}"
    return "mode-other"


def normalize_styles(raw: Any) -> list[dict[str, Any]]:
    if not isinstance(raw, dict):
        return []
    styles = raw.get("styles", [])
    return [style for style in styles if isinstance(style, dict) and style.get("id")]


def normalize_background_sets(raw: Any) -> list[dict[str, Any]]:
    sets = raw.get("background_sets", []) if isinstance(raw, dict) else []
    return [item for item in sets if isinstance(item, dict) and item.get("name")]


def normalize_legacy_bank(raw: Any) -> list[dict[str, Any]]:
    bank = raw.get("background_bank", []) if isinstance(raw, dict) else []
    normalized: list[dict[str, Any]] = []
    if not isinstance(bank, list):
        return normalized
    for item in bank:
        if isinstance(item, dict) and item.get("file"):
            normalized.append(item)
        elif isinstance(item, str) and item.strip():
            normalized.append({"file": item})
    return normalized


def preview_placeholder(label: str, description: str = "") -> str:
    detail = f"<small>{esc(description)}</small>" if description else "<small>Không có preview_image</small>"
    return f'<div class="preview-placeholder"><strong>{esc(label)}</strong>{detail}</div>'


def thumb_placeholder(label: str) -> str:
    return f'<div class="thumb thumb-missing"><span>{esc(label)}</span></div>'


def style_card(style: dict[str, Any], index: int, image_bases: list[Path], style_w: int) -> str:
    style_id = str(style.get("id", "")).strip()
    label = str(style.get("label") or style_id)
    description = str(style.get("description") or "")
    mode = str(style.get("mode") or "").strip() or "unspecified"
    preview_path = resolve_asset_path(style.get("preview_image"), image_bases)
    uri = image_data_uri(preview_path, style_w)
    media = (
        f'<img src="{uri}" alt="Preview style {esc(label)}" loading="lazy">'
        if uri
        else preview_placeholder(label, description)
    )
    picker_accent = _brand_hex("primary")
    picker_accent2 = _brand_hex("secondary", "#FFBF3D")
    return f"""
      <button type="button" class="style-card option-card" data-style-id="{attr(style_id)}" data-style-label="{attr(label)}" aria-pressed="false">
        <span class="style-media">{media}</span>
        <span class="card-body">
          <span class="card-title">{esc(label)}</span>
          <span class="mode-badge {mode_class(mode)}">{esc(mode)}</span>
          <span class="card-desc">{esc(description)}</span>
        </span>
      </button>"""


def frame_thumb(frame: dict[str, Any], index: int, image_bases: list[Path], thumb_w: int) -> str:
    file_value = frame.get("file")
    theme = str(frame.get("text_theme_recommended") or "").strip()
    resolved = resolve_asset_path(file_value, image_bases)
    uri = image_data_uri(resolved, thumb_w)
    label = f"{index:02d}"
    if not uri:
        return thumb_placeholder(label)
    theme_badge = f'<span class="theme-dot">{esc(theme)}</span>' if theme else ""
    return f"""
          <span class="thumb">
            <img src="{uri}" alt="Nền {label}" loading="lazy">
            <span class="thumb-num">{label}</span>{theme_badge}
          </span>"""


def background_set_card(item: dict[str, Any], image_bases: list[Path], thumb_w: int) -> str:
    name = str(item.get("name") or "").strip()
    label = str(item.get("label") or name)
    audience = str(item.get("audience") or "unspecified")
    energy = str(item.get("energy") or "unspecified")
    frames = item.get("frames", [])
    frames = frames if isinstance(frames, list) else []
    thumbs = "\n".join(
        frame_thumb(frame, index, image_bases, thumb_w)
        for index, frame in enumerate((f for f in frames if isinstance(f, dict)), start=1)
    )
    if not thumbs:
        thumbs = '<div class="empty-inline">Bộ này chưa có frame ảnh hợp lệ.</div>'
    return f"""
      <button type="button" class="set-card option-card" data-set-name="{attr(name)}" data-set-label="{attr(label)}" aria-pressed="false">
        <span class="set-head">
          <span class="set-title">{esc(label)}</span>
          <span class="set-chips"><span>{esc(audience)}</span><span>{esc(energy)}</span></span>
        </span>
        <span class="thumb-row">{thumbs}
        </span>
      </button>"""


def legacy_background_card(bank: list[dict[str, Any]], image_bases: list[Path], thumb_w: int) -> str:
    frames = [
        {
            "file": item.get("file"),
            "text_theme_recommended": item.get("text_theme_recommended"),
        }
        for item in bank
    ]
    item = {
        "name": "background_bank",
        "label": "Legacy (bank đơn)",
        "audience": "legacy",
        "energy": f"{len(bank)} ảnh",
        "frames": frames,
    }
    return background_set_card(item, image_bases, thumb_w)


def grouped_background_html(
    background_sets: list[dict[str, Any]],
    legacy_bank: list[dict[str, Any]],
    image_bases: list[Path],
    thumb_w: int,
) -> str:
    groups: "OrderedDict[str, list[dict[str, Any]]]" = OrderedDict()
    for item in background_sets:
        key = str(item.get("audience") or "unspecified")
        groups.setdefault(key, []).append(item)

    parts: list[str] = []
    for audience, items in groups.items():
        cards = "\n".join(background_set_card(item, image_bases, thumb_w) for item in items)
        parts.append(f"""
    <section class="audience-group">
      <h3>{esc(title_value(audience))}</h3>
      <div class="set-list">{cards}
      </div>
    </section>""")

    if legacy_bank:
        parts.append(f"""
    <section class="audience-group">
      <h3>Legacy (bank đơn)</h3>
      <div class="set-list">{legacy_background_card(legacy_bank, image_bases, thumb_w)}
      </div>
    </section>""")

    if not background_sets and not legacy_bank:
        parts.append('<p class="empty-note">Chưa có background_sets hoặc background_bank trong brand JSON.</p>')
    elif not background_sets:
        parts.insert(0, '<p class="empty-note">background_sets đang rỗng; đang hiển thị bank legacy nếu có.</p>')
    return "\n".join(parts)


def build_html(
    brand: dict[str, Any],
    styles: list[dict[str, Any]],
    background_sets: list[dict[str, Any]],
    legacy_bank: list[dict[str, Any]],
    style_bases: list[Path],
    background_bases: list[Path],
    thumb_w: int,
) -> str:
    style_w = max(280, round(thumb_w * 1.58))
    style_cards = "\n".join(
        style_card(style, index, style_bases, style_w)
        for index, style in enumerate(styles, start=1)
    )
    if not style_cards:
        style_cards = '<p class="empty-note">Chưa có entry style hợp lệ trong styles JSON.</p>'

    background_count = len(background_sets) + (1 if legacy_bank else 0)
    background_html = grouped_background_html(background_sets, legacy_bank, background_bases, thumb_w)
    header_count = f"{len(styles)} phong cách · {background_count} bộ nền"

    return f"""<style>
  :root {{
    --picker-bg:#f5f7fb;
    --picker-surface:#ffffff;
    --picker-surface-2:#eef3f9;
    --picker-ink:#142033;
    --picker-muted:#5a687b;
    --picker-line:#dfe7f1;
    --picker-accent:{picker_accent};
    --picker-accent-2:{picker_accent2};
    --picker-basic:#d9ecff;
    --picker-basic-ink:#124d85;
    --picker-creative:#fff0d8;
    --picker-creative-ink:#8a3d00;
    --picker-shadow:0 18px 44px -28px rgba(20,32,51,.42);
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --picker-bg:#0c141f;
      --picker-surface:#152233;
      --picker-surface-2:#1d2c40;
      --picker-ink:#edf4ff;
      --picker-muted:#9aacc2;
      --picker-line:#2a3c52;
      --picker-accent:#63a8ff;
      --picker-accent-2:#ffd166;
      --picker-basic:#173652;
      --picker-basic-ink:#b9dcff;
      --picker-creative:#4b3218;
      --picker-creative-ink:#ffd18b;
      --picker-shadow:0 18px 44px -28px rgba(0,0,0,.7);
    }}
  }}
  :root[data-theme="light"] {{
    --picker-bg:#f5f7fb;
    --picker-surface:#ffffff;
    --picker-surface-2:#eef3f9;
    --picker-ink:#142033;
    --picker-muted:#5a687b;
    --picker-line:#dfe7f1;
    --picker-accent:{picker_accent};
    --picker-accent-2:{picker_accent2};
    --picker-basic:#d9ecff;
    --picker-basic-ink:#124d85;
    --picker-creative:#fff0d8;
    --picker-creative-ink:#8a3d00;
    --picker-shadow:0 18px 44px -28px rgba(20,32,51,.42);
  }}
  :root[data-theme="dark"] {{
    --picker-bg:#0c141f;
    --picker-surface:#152233;
    --picker-surface-2:#1d2c40;
    --picker-ink:#edf4ff;
    --picker-muted:#9aacc2;
    --picker-line:#2a3c52;
    --picker-accent:#63a8ff;
    --picker-accent-2:#ffd166;
    --picker-basic:#173652;
    --picker-basic-ink:#b9dcff;
    --picker-creative:#4b3218;
    --picker-creative-ink:#ffd18b;
    --picker-shadow:0 18px 44px -28px rgba(0,0,0,.7);
  }}
  .picker, .picker * {{ box-sizing:border-box; }}
  .picker {{
    color:var(--picker-ink);
    background:var(--picker-bg);
    font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
    line-height:1.5;
    margin:0;
    min-width:0;
    overflow-x:hidden;
    padding:clamp(22px,4vw,44px) clamp(14px,4vw,34px) 0;
  }}
  .picker-inner {{ max-width:1180px; margin:0 auto; }}
  .picker-header {{ margin-bottom:30px; }}
  .picker-kicker {{
    color:var(--picker-accent);
    font-size:12px;
    font-weight:800;
    letter-spacing:.14em;
    margin:0 0 8px;
    text-transform:uppercase;
  }}
  .picker h1 {{
    font-size:clamp(27px,4vw,42px);
    font-weight:820;
    letter-spacing:0;
    line-height:1.1;
    margin:0 0 10px;
  }}
  .picker-subtitle {{
    color:var(--picker-muted);
    font-size:15px;
    margin:0 0 14px;
    max-width:70ch;
  }}
  .count-pill {{
    background:var(--picker-surface);
    border:1px solid var(--picker-line);
    border-radius:999px;
    color:var(--picker-muted);
    display:inline-flex;
    font-size:13px;
    font-weight:750;
    padding:7px 12px;
  }}
  .picker-section {{ margin:34px 0; }}
  .section-head {{
    align-items:baseline;
    border-top:1px solid var(--picker-line);
    display:flex;
    gap:14px;
    justify-content:space-between;
    margin-bottom:16px;
    padding-top:18px;
  }}
  .section-head h2 {{
    font-size:13px;
    font-weight:850;
    letter-spacing:.12em;
    margin:0;
    text-transform:uppercase;
  }}
  .section-hint {{ color:var(--picker-muted); font-size:13px; margin:0; }}
  .style-grid {{
    display:grid;
    gap:16px;
    grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));
  }}
  .option-card {{
    appearance:none;
    background:var(--picker-surface);
    border:2px solid var(--picker-line);
    border-radius:8px;
    box-shadow:var(--picker-shadow);
    color:inherit;
    cursor:pointer;
    font:inherit;
    min-width:0;
    padding:0;
    text-align:left;
    transition:border-color .18s ease, box-shadow .18s ease, transform .18s ease;
  }}
  .option-card:hover {{ border-color:color-mix(in srgb,var(--picker-accent) 42%,var(--picker-line)); transform:translateY(-2px); }}
  .option-card.is-selected {{
    border-color:var(--picker-accent);
    box-shadow:0 0 0 3px color-mix(in srgb,var(--picker-accent) 22%,transparent), var(--picker-shadow);
  }}
  .option-card:focus-visible {{
    outline:3px solid var(--picker-accent-2);
    outline-offset:3px;
  }}
  .style-card {{ display:flex; flex-direction:column; overflow:hidden; }}
  .style-media {{
    align-items:center;
    background:var(--picker-surface-2);
    border-bottom:1px solid var(--picker-line);
    display:flex;
    justify-content:center;
    min-height:170px;
  }}
  .style-media img {{ display:block; height:auto; max-width:100%; width:100%; }}
  .preview-placeholder {{
    align-items:center;
    aspect-ratio:16/10;
    color:var(--picker-muted);
    display:flex;
    flex-direction:column;
    gap:8px;
    justify-content:center;
    min-height:170px;
    padding:18px;
    text-align:center;
    width:100%;
  }}
  .preview-placeholder strong {{ color:var(--picker-ink); font-size:17px; }}
  .preview-placeholder small {{ font-size:12px; max-width:32ch; }}
  .card-body {{
    display:grid;
    gap:9px;
    grid-template-columns:1fr auto;
    padding:15px;
  }}
  .card-title {{ font-size:17px; font-weight:820; min-width:0; overflow-wrap:anywhere; }}
  .mode-badge {{
    align-self:start;
    border-radius:999px;
    font-size:11px;
    font-weight:850;
    line-height:1;
    padding:6px 8px;
    text-transform:uppercase;
    white-space:nowrap;
  }}
  .mode-basic {{ background:var(--picker-basic); color:var(--picker-basic-ink); }}
  .mode-creative {{ background:var(--picker-creative); color:var(--picker-creative-ink); }}
  .mode-other {{ background:var(--picker-surface-2); color:var(--picker-muted); }}
  .card-desc {{
    color:var(--picker-muted);
    display:block;
    font-size:13px;
    grid-column:1 / -1;
    min-height:3.8em;
  }}
  .audience-group {{ margin-top:22px; }}
  .audience-group h3 {{
    color:var(--picker-muted);
    font-size:14px;
    font-weight:850;
    letter-spacing:.08em;
    margin:0 0 10px;
    text-transform:uppercase;
  }}
  .set-list {{ display:grid; gap:14px; }}
  .set-card {{
    display:block;
    overflow:hidden;
    padding:15px;
    width:100%;
  }}
  .set-head {{
    align-items:center;
    display:flex;
    gap:12px;
    justify-content:space-between;
    margin-bottom:13px;
    min-width:0;
  }}
  .set-title {{
    font-size:18px;
    font-weight:850;
    min-width:0;
    overflow-wrap:anywhere;
  }}
  .set-chips {{ display:flex; flex-wrap:wrap; gap:7px; justify-content:flex-end; }}
  .set-chips span {{
    background:var(--picker-surface-2);
    border:1px solid var(--picker-line);
    border-radius:999px;
    color:var(--picker-muted);
    font-size:12px;
    font-weight:760;
    padding:4px 9px;
    white-space:nowrap;
  }}
  .thumb-row {{
    display:grid;
    gap:10px;
    grid-auto-columns:minmax(92px, {max(92, thumb_w)}px);
    grid-auto-flow:column;
    overflow-x:auto;
    padding:2px 2px 10px;
    scrollbar-width:thin;
  }}
  .thumb {{
    aspect-ratio:9/16;
    background:var(--picker-surface-2);
    border:1px solid var(--picker-line);
    border-radius:8px;
    display:block;
    min-width:0;
    overflow:hidden;
    position:relative;
  }}
  .thumb img {{ display:block; height:100%; object-fit:cover; width:100%; }}
  .thumb-num, .theme-dot {{
    background:rgba(10,18,28,.72);
    border-radius:999px;
    color:#fff;
    font-size:10.5px;
    font-weight:800;
    line-height:1;
    padding:5px 6px;
    position:absolute;
    top:6px;
  }}
  .thumb-num {{ left:6px; }}
  .theme-dot {{ right:6px; text-transform:uppercase; }}
  .thumb-missing {{
    align-items:center;
    color:var(--picker-muted);
    display:flex;
    font-size:12px;
    font-weight:800;
    justify-content:center;
  }}
  .empty-note, .empty-inline {{
    background:var(--picker-surface);
    border:1px dashed var(--picker-line);
    border-radius:8px;
    color:var(--picker-muted);
    margin:0;
    padding:14px;
  }}
  .empty-inline {{ width:100%; }}
  .selection-bar {{
    align-items:center;
    background:color-mix(in srgb,var(--picker-surface) 92%,transparent);
    border:1px solid var(--picker-line);
    border-radius:8px 8px 0 0;
    bottom:0;
    box-shadow:0 -14px 34px -28px rgba(0,0,0,.5);
    display:flex;
    gap:12px;
    justify-content:space-between;
    margin-top:38px;
    padding:12px;
    position:sticky;
    z-index:5;
  }}
  .selection-text {{
    color:var(--picker-muted);
    font-size:14px;
    font-weight:720;
    min-width:0;
    overflow-wrap:anywhere;
  }}
  .selection-text strong {{ color:var(--picker-ink); font-weight:850; }}
  .actions {{ display:flex; flex:0 0 auto; gap:9px; }}
  .copy-btn {{
    background:var(--picker-accent);
    border:1px solid var(--picker-accent);
    border-radius:8px;
    color:#fff;
    cursor:pointer;
    font:inherit;
    font-size:13px;
    font-weight:840;
    padding:9px 12px;
    white-space:nowrap;
  }}
  .copy-btn.secondary {{
    background:var(--picker-surface);
    color:var(--picker-accent);
  }}
  .copy-btn:disabled {{ cursor:not-allowed; opacity:.48; }}
  .copy-btn:focus-visible {{ outline:3px solid var(--picker-accent-2); outline-offset:2px; }}
  .toast {{
    background:var(--picker-ink);
    border-radius:999px;
    bottom:76px;
    color:var(--picker-bg);
    font-size:13px;
    font-weight:820;
    left:50%;
    opacity:0;
    padding:9px 14px;
    pointer-events:none;
    position:fixed;
    transform:translate(-50%, 8px);
    transition:opacity .18s ease, transform .18s ease;
    z-index:10;
  }}
  .toast.is-on {{ opacity:1; transform:translate(-50%, 0); }}
  @media (max-width:720px) {{
    .section-head, .set-head, .selection-bar {{ align-items:stretch; flex-direction:column; }}
    .actions {{ width:100%; }}
    .copy-btn {{ flex:1 1 0; min-width:0; white-space:normal; }}
    .set-chips {{ justify-content:flex-start; }}
  }}
  @media (prefers-reduced-motion: reduce) {{
    .option-card, .toast {{ transition:none; }}
    .option-card:hover {{ transform:none; }}
  }}
</style>
<div class="picker">
  <div class="picker-inner">
    <div class="picker-header">
      <p class="picker-kicker">Designer-ASO</p>
      <h1>Designer-ASO — Chọn nền &amp; phong cách</h1>
      <p class="picker-subtitle">Chọn 1 phong cách thiết kế và 1 bộ nền trước khi render screenshot ASO.</p>
      <span class="count-pill">{esc(header_count)}</span>
    </div>

    <section class="picker-section" aria-labelledby="style-title">
      <div class="section-head">
        <h2 id="style-title">PHONG CÁCH</h2>
        <p class="section-hint">Chọn 1 style từ registry JSON.</p>
      </div>
      <div class="style-grid">{style_cards}
      </div>
    </section>

    <section class="picker-section" aria-labelledby="background-title">
      <div class="section-head">
        <h2 id="background-title">BỘ NỀN</h2>
        <p class="section-hint">Nhóm theo audience; mỗi khối là 1 lựa chọn.</p>
      </div>
{background_html}
    </section>

    <div class="selection-bar" aria-live="polite">
      <div class="selection-text">Phong cách: <strong id="picked-style">—</strong> · Bộ nền: <strong id="picked-set">—</strong></div>
      <div class="actions">
        <button type="button" class="copy-btn" id="copy-json" disabled>Copy lựa chọn</button>
        <button type="button" class="copy-btn secondary" id="copy-claude" disabled>Copy câu cho Claude</button>
      </div>
    </div>
  </div>
  <div class="toast" id="copy-toast" role="status" aria-live="polite">Đã copy</div>
</div>
<script>
  (function () {{
    var state = {{ style: null, styleLabel: null, set: null, setLabel: null }};
    var styleText = document.getElementById('picked-style');
    var setText = document.getElementById('picked-set');
    var copyJson = document.getElementById('copy-json');
    var copyClaude = document.getElementById('copy-claude');
    var toast = document.getElementById('copy-toast');
    var toastTimer = null;

    function setSelected(selector, current) {{
      document.querySelectorAll(selector).forEach(function (node) {{
        var selected = node === current;
        node.classList.toggle('is-selected', selected);
        node.setAttribute('aria-pressed', selected ? 'true' : 'false');
      }});
    }}

    function updateBar() {{
      styleText.textContent = state.styleLabel || '—';
      setText.textContent = state.setLabel || '—';
      var ready = Boolean(state.style && state.set);
      copyJson.disabled = !ready;
      copyClaude.disabled = !ready;
    }}

    function showToast(message) {{
      toast.textContent = message || 'Đã copy';
      toast.classList.add('is-on');
      if (toastTimer) window.clearTimeout(toastTimer);
      toastTimer = window.setTimeout(function () {{
        toast.classList.remove('is-on');
      }}, 1600);
    }}

    function fallbackCopy(text) {{
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      try {{
        document.execCommand('copy');
        showToast('Đã copy');
      }} catch (err) {{
        showToast('Không copy được');
      }}
      document.body.removeChild(area);
    }}

    function writeClipboard(text) {{
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(text).then(function () {{
          showToast('Đã copy');
        }}, function () {{
          fallbackCopy(text);
        }});
      }} else {{
        fallbackCopy(text);
      }}
    }}

    document.querySelectorAll('.style-card').forEach(function (card) {{
      card.addEventListener('click', function () {{
        state.style = card.getAttribute('data-style-id');
        state.styleLabel = card.getAttribute('data-style-label');
        setSelected('.style-card', card);
        updateBar();
      }});
    }});

    document.querySelectorAll('.set-card').forEach(function (card) {{
      card.addEventListener('click', function () {{
        state.set = card.getAttribute('data-set-name');
        state.setLabel = card.getAttribute('data-set-label');
        setSelected('.set-card', card);
        updateBar();
      }});
    }});

    copyJson.addEventListener('click', function () {{
      if (!state.style || !state.set) return;
      writeClipboard(JSON.stringify({{ style: state.style, background_set: state.set }}));
    }});

    copyClaude.addEventListener('click', function () {{
      if (!state.style || !state.set) return;
      writeClipboard('Dùng style=' + state.style + ', bộ nền=' + state.set);
    }});

    updateBar();
  }})();
</script>"""


def main() -> int:
    configure_stdout()
    args = parse_args()
    root = repo_root()
    brand_json = resolve_arg_path(args.brand_json, root)
    styles_json = resolve_arg_path(args.styles_json, root)
    backgrounds_root = resolve_arg_path(args.backgrounds_root, root)
    out_path = resolve_arg_path(args.out, root)

    brand = read_json(brand_json)
    styles_raw = read_json(styles_json)
    styles = normalize_styles(styles_raw)
    background_sets = normalize_background_sets(brand)
    legacy_bank = normalize_legacy_bank(brand)

    style_bases = [root, styles_json.parent]
    background_bases = [root, backgrounds_root, brand_json.parent]

    html_fragment = build_html(
        brand=brand,
        styles=styles,
        background_sets=background_sets,
        legacy_bank=legacy_bank,
        style_bases=style_bases,
        background_bases=background_bases,
        thumb_w=max(80, args.thumb_w),
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html_fragment, encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "out": str(out_path),
                "size_kb": round(out_path.stat().st_size / 1024, 1),
                "styles": len(styles),
                "background_sets": len(background_sets),
                "legacy_bank_images": len(legacy_bank),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
