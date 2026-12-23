from __future__ import annotations

"""Build a self-contained HTML review gallery for a set of rendered ASO screenshots.

designer-aso USER REVIEW step: turn rendered PNG batches into ONE viewable/approvable
page (screenshots embedded as base64 data URIs → no external hosting, opens anywhere;
designer-aso then publishes it via the Artifact tool for a shareable link).

PRODUCT-AGNOSTIC: app name + accent colour come from brand.json; frame captions/roles come
from the manifests; store px come from templates/store-spec.json. No brand/product hardcode.

Input = a review-set JSON:
{
  "title": "...", "subtitle": "...", "requested_by": "[Vị trí] - [Tên]",
  "locale": "vi", "date": "16/07/2026",
  "variants": [
    {"label": "Bản A", "blurb": "...", "swatches": ["<hex màu chính>", "<hex màu phụ>"],
     "groups": [{"manifest": "<path to manifest.json>", "out_dir": "<dir with rendered PNGs>"}]}
  ]
}
CLI:
  python scripts/aso-screenshot/build_review_gallery.py --set <set.json> --brand-json <brand.json> --out <review.html>
"""

import argparse
import base64
import html
import io
import re
from pathlib import Path
from typing import Any

from PIL import Image

from aso_utils import configure_stdout, get_device_spec, read_json, repo_root

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402

def _brand_hex(role: str, fallback: str = "#4A5568") -> str:
    """Mã màu brand theo vai trò — đọc brand.json / brand-tokens, không viết cứng."""
    import json as _json
    from pathlib import Path as _Path

    import sys as _sys_pi

    root = _Path(__file__).resolve().parents[2]
    _sys_pi.path.insert(0, str(root / "scripts"))
    try:
        from product import product_info_dir as _pid  # noqa: E402
        _candidates = [_pid() / "brand-tokens.json"]
    except Exception:
        _candidates = [product_info_dir("brand-tokens.json")]
    for _path in _candidates:
        try:
            d = _json.loads(_path.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        pal = d.get("background_palette") or {}
        alias = (d.get("color_aliases") or {}).get(role) or []
        for key in [role] + list(alias):
            if key in pal:
                return pal[key]
    return fallback



STORE_META = {
    "apple": ("App Store", "apple"),
    "play": ("Google Play", "play"),
}
APPLE_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
             '<path d="M16.4 12.9c0-2.2 1.8-3.3 1.9-3.4-1-1.5-2.6-1.7-3.2-1.7-1.4-.1-2.7.8-3.3.8-.7 0-1.7-.8-2.8-.8-1.4 0-2.8.8-3.5 2.1-1.5 2.6-.4 6.5 1.1 8.6.7 1 1.5 2.2 2.6 2.1 1-.1 1.4-.7 2.7-.7 1.2 0 1.6.7 2.7.6 1.1 0 1.8-1 2.5-2.1.8-1.2 1.1-2.3 1.1-2.4-.1 0-2.1-.8-2.1-3zM14.3 6.4c.6-.7 1-1.7.9-2.7-.8 0-1.9.6-2.5 1.3-.5.6-1 1.6-.9 2.6.9.1 1.8-.5 2.5-1.2z"/></svg>')
PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true">'
            '<path fill="#fff" d="M4.2 3.1c-.3.2-.5.6-.5 1.1v15.6c0 .5.2.9.5 1.1l9-9.9-9-7.9z" opacity=".95"/>'
            '<path fill="#fff" d="M16.9 9.4 6.1 3.1l7.6 8.4 3.2-2.1zM13.7 12.5 6.1 20.9l10.8-6.3-3.2-2.1z" opacity=".8"/></svg>')

ROLE_LABEL = {
    "hook": "Hook · Giá trị lõi",
    "clarity": "Làm rõ",
    "differentiation": "Khác biệt",
    "depth": "Chiều sâu",
    "transformation": "Chuyển hoá",
    "trust": "Tin cậy",
    "action": "Hành động",
}

MODE_META = {
    "basic": {
        "label": "BASIC · đồng đều, store-safe",
        "qc": "AC-8/AC-10 enforced",
        "style": "background:#EAF3FF;border-color:#B9D7FF;color:#174A7C;",
    },
    "creative": {
        "label": "CREATIVE · biến thiên có chủ ý",
        "qc": "AC-8/AC-10 advisory",
        "style": "background:#FFF0D8;border-color:#FFB96A;color:#8A3D00;",
    },
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build a self-contained ASO screenshot review gallery.")
    p.add_argument("--set", required=True, type=Path, help="Review-set JSON path")
    p.add_argument("--brand-json", required=True, type=Path)
    p.add_argument("--template-dir", type=Path, default=Path(".claude/skills/designer-aso/templates"))
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--width", type=int, default=640, help="Embedded thumbnail width px")
    p.add_argument("--quality", type=int, default=86, help="Embedded JPEG quality")
    return p.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path)


def data_uri(path: Path, target_w: int, q: int) -> str | None:
    if not path.is_file():
        return None
    with Image.open(path) as im:
        im = im.convert("RGB")
        w, h = im.size
        if w > target_w:
            im = im.resize((target_w, round(h * target_w / w)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def safe_read_json(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        data = read_json(path)
    except Exception:
        return None
    return data if isinstance(data, dict) else None


def slug_part(value: str) -> str:
    value = str(value).strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "frame"


def prettify_screen(app_image: str | None) -> str:
    if not app_image:
        return "—"
    stem = Path(app_image).stem
    return stem.replace("-", " ").replace("_", " ").strip()


def rendered_png(out_dir: Path, app_slug: str, store: str, device: str, order: int,
                 role: str, locale: str, variant: str) -> Path:
    stem = f"{app_slug}_{store}_{device}_{order:02d}-{slug_part(role)}_{locale}_{variant}"
    return out_dir / f"{stem}.png"


def callout_sidecars(png: Path) -> tuple[Path, Path]:
    return png.with_name(f"{png.stem}.callout_detect.png"), png.with_name(f"{png.stem}.callout.json")


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def callout_debug_html(png: Path, width: int, quality: int) -> str:
    debug_png, report_json = callout_sidecars(png)
    if not debug_png.is_file() or not report_json.is_file():
        return ""
    report = safe_read_json(report_json)
    if report is None:
        return ""
    debug_uri = data_uri(debug_png, max(220, round(width * 0.72)), quality)
    if not debug_uri:
        return ""
    detect = report.get("detect") if isinstance(report.get("detect"), dict) else report
    confidence = detect.get("confidence") if isinstance(detect, dict) else None
    method = detect.get("method") if isinstance(detect, dict) else None
    try:
        confidence_text = f"{float(confidence):.2f}"
    except (TypeError, ValueError):
        confidence_text = "n/a"
    method_text = str(method or "unknown")
    checks = report.get("checks") if isinstance(report.get("checks"), dict) else {}
    failed = [str(key) for key, value in checks.items() if value is False]
    fail_html = ""
    if failed:
        fail_html = '<p class="callout-fail">Fail: ' + esc(", ".join(failed)) + "</p>"
    return (
        '<div class="callout-extra">'
        f'<span class="callout-badge">DETECT conf {esc(confidence_text)} · {esc(method_text)}</span>'
        f'<img class="callout-debug" src="{debug_uri}" alt="Callout detect debug for {esc(png.name)}" loading="lazy">'
        f'{fail_html}'
        '</div>'
    )


def normalize_mode(value: Any) -> str:
    mode = str(value or "").strip().lower()
    return mode if mode in MODE_META else "basic"


def variant_mode(cfg_mode: str | None, group_modes: list[str]) -> str:
    if cfg_mode is not None:
        return cfg_mode
    modes = set(group_modes)
    if len(modes) == 1:
        return next(iter(modes))
    return "creative" if "creative" in modes else "basic"


def mode_badge(mode: str) -> str:
    mode = normalize_mode(mode)
    meta = MODE_META[mode]
    return (f'<span class="mode-badge" style="{meta["style"]}">'
            f'{esc(meta["label"])}</span>')


def qc_text(modes: set[str]) -> str:
    ordered = [mode for mode in ("basic", "creative") if mode in modes]
    if len(ordered) == 1:
        return MODE_META[ordered[0]]["qc"]
    return "BASIC: AC-8/AC-10 enforced · CREATIVE: AC-8/AC-10 advisory"


def build_cards(group: dict[str, Any], brand: dict[str, Any], template_dir: Path,
                width: int, quality: int) -> tuple[str, str, str, str, str, str, str]:
    manifest = read_json(resolve(Path(group["manifest"])))
    out_dir = resolve(Path(group["out_dir"]))
    store = manifest["store"]
    device = manifest["device"]
    locale = manifest["locale"]
    variant = manifest.get("variant", "A")
    mode = normalize_mode(manifest.get("mode", "basic"))
    app_slug = brand["app"]["slug"]
    spec = get_device_spec(store, device, template_dir)
    px = f"{int(spec['width'])} × {int(spec['height'])}"
    store_label, glyph = STORE_META.get(store, (store.title(), "apple"))
    icon = APPLE_SVG if glyph == "apple" else PLAY_SVG

    cards = []
    for frame in manifest["frames"]:
        order = int(frame["order"])
        role = frame.get("role", "")
        head = frame.get("headline", "")
        png = rendered_png(out_dir, app_slug, store, device, order, role, locale, variant)
        uri = data_uri(png, width, quality)
        role_label = ROLE_LABEL.get(role, role or "—")
        screen = prettify_screen(frame.get("app_image"))
        if uri:
            media = (f'<button class="frame" data-full="{uri}" aria-label="Phóng to frame {order}: {esc(head)}">'
                     f'<img src="{uri}" width="{width}" alt="Screenshot {order} — {esc(head)}" loading="lazy"></button>')
        else:
            media = ('<div class="frame missing" role="img" aria-label="Thiếu ảnh render">'
                     f'Chưa có ảnh render<br><small>{esc(png.name)}</small></div>')
        callout_html = callout_debug_html(png, width, quality)
        cards.append(f"""
        <figure class="shot" role="listitem">
          {media}
          {callout_html}
          <figcaption class="meta">
            <span class="ord">{order:02d}</span>
            <span class="role">{esc(role_label)}</span>
            <span class="screen">Màn: {esc(screen)}</span>
          </figcaption>
        </figure>""")
    return store_label, icon, glyph, px, "\n".join(cards), mode, device


def build_html(cfg: dict[str, Any], brand: dict[str, Any], template_dir: Path,
               width: int, quality: int) -> str:
    accent = brand.get("colors", {}).get("accent", _brand_hex("accent"))
    brand_primary = brand.get("colors", {}).get("primary", _brand_hex("primary"))
    brand_deep = brand.get("colors", {}).get("primary_dark", _brand_hex("navy", brand_primary))
    title = cfg.get("title", f"{brand['app']['name']} — Screenshot ASO")
    subtitle = cfg.get("subtitle", "")
    cfg_mode = normalize_mode(cfg["mode"]) if "mode" in cfg else None
    variant_rows: list[dict[str, Any]] = []
    for v in cfg.get("variants", []):
        sw = "".join(f'<span class="sw" style="background:{esc(c)}"></span>' for c in v.get("swatches", []))
        blocks = []
        group_modes: list[str] = []
        for group in v.get("groups", []):
            store_label, icon, glyph, px, cards, group_mode, dev_label = build_cards(
                group, brand, template_dir, width, quality
            )
            group_modes.append(group_mode)
            blocks.append(f"""
      <section class="store">
        <header class="store-hd">
          <div class="store-id"><span class="badge {glyph}">{icon}</span><h3>{esc(store_label)}</h3></div>
          <p class="spec"><span>{esc(dev_label)}</span><b>·</b><span class="num">{esc(px)}</span><b>·</b><span>PNG</span></p>
        </header>
        <div class="strip" role="list">{cards}
        </div>
      </section>""")
        variant_rows.append({
            "variant": v,
            "swatches": sw,
            "blocks": "".join(blocks),
            "mode": variant_mode(cfg_mode, group_modes),
        })

    variant_modes = {row["mode"] for row in variant_rows} or {cfg_mode or "basic"}
    mixed_modes = len(variant_modes) > 1
    top_mode_html = "" if mixed_modes else mode_badge(next(iter(variant_modes)))

    variants_html: list[str] = []
    for row in variant_rows:
        v = row["variant"]
        per_variant_mode = mode_badge(row["mode"]) if mixed_modes else ""
        variants_html.append(f"""
    <div class="variant">
      <div class="v-hd">
        <div class="v-title"><span class="v-tag">{esc(v.get('label',''))}</span>{per_variant_mode}<span class="swatches">{row['swatches']}</span></div>
        <p class="v-blurb">{esc(v.get('blurb',''))}</p>
      </div>
      {row['blocks']}
    </div>""")

    chips = []
    n_var = len(cfg.get("variants", []))
    n_frame = 0
    if cfg.get("variants") and cfg["variants"][0].get("groups"):
        m0 = read_json(resolve(Path(cfg["variants"][0]["groups"][0]["manifest"])))
        n_frame = len(m0.get("frames", []))
    chips.append(f'<span class="chip brandy">{n_var} bản × {n_frame} frame</span>')
    if cfg.get("locale"):
        chips.append(f'<span class="chip"><span class="k">Locale</span> {esc(cfg["locale"])}</span>')
    if cfg.get("date"):
        chips.append(f'<span class="chip"><span class="k">Ngày</span> <span class="num">{esc(cfg["date"])}</span></span>')
    if cfg.get("requested_by"):
        chips.append(f'<span class="chip"><span class="k">Yêu cầu</span> {esc(cfg["requested_by"])}</span>')
    chips.append(f'<span class="chip"><span class="k">QC</span> {esc(qc_text(variant_modes))}</span>')

    return f"""<title>{esc(title)}</title>
<style>
  :root {{
    --ground:#F4F7FC; --surface:#FFFFFF; --ink:#12233B; --muted:#56677E;
    --brand:{brand_primary}; --brand-deep:{brand_deep}; --accent:{accent}; --line:#E3EAF4;
    --shadow:0 18px 44px -20px rgba(15,54,110,.42); --r:20px;
  }}
  @media (prefers-color-scheme:dark) {{
    :root {{ --ground:#0B1622; --surface:#14273B; --ink:#EAF1FB; --muted:#91A4BC;
      --brand:#59A0F2; --brand-deep:#2E7BDC; --line:#223A54; --shadow:0 20px 46px -22px rgba(0,0,0,.65); }}
  }}
  :root[data-theme="light"] {{ --ground:#F4F7FC; --surface:#FFFFFF; --ink:#12233B; --muted:#56677E;
    --brand:{brand_primary}; --brand-deep:{brand_deep}; --line:#E3EAF4; --shadow:0 18px 44px -20px rgba(15,54,110,.42); }}
  :root[data-theme="dark"] {{ --ground:#0B1622; --surface:#14273B; --ink:#EAF1FB; --muted:#91A4BC;
    --brand:#59A0F2; --brand-deep:#2E7BDC; --line:#223A54; --shadow:0 20px 46px -22px rgba(0,0,0,.65); }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--ground); color:var(--ink);
    font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; line-height:1.5; -webkit-font-smoothing:antialiased; }}
  .wrap {{ max-width:1160px; margin:0 auto; padding:clamp(28px,5vw,64px) clamp(18px,4vw,40px) 96px; }}
  .hero-kicker {{ display:flex; align-items:center; flex-wrap:wrap; gap:10px; margin:0 0 14px; }}
  .eyebrow {{ font-size:12px; font-weight:700; letter-spacing:.16em; text-transform:uppercase; color:var(--brand); margin:0; }}
  .mode-badge {{ display:inline-flex; align-items:center; padding:6px 11px; border:1px solid; border-radius:999px; font-size:11.5px; font-weight:800; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap; }}
  h1 {{ font-size:clamp(30px,5vw,46px); line-height:1.06; font-weight:800; letter-spacing:-.02em; margin:0 0 18px; text-wrap:balance; }}
  h1 .thin {{ color:var(--muted); font-weight:700; }}
  .lede {{ max-width:62ch; color:var(--muted); font-size:clamp(15px,1.6vw,17px); margin:0 0 26px; }}
  .chips {{ display:flex; flex-wrap:wrap; gap:9px; margin:0; }}
  .chip {{ display:inline-flex; align-items:center; gap:7px; padding:7px 13px; border-radius:999px; background:var(--surface); border:1px solid var(--line); color:var(--ink); font-size:12.5px; font-weight:600; }}
  .chip .num {{ font-variant-numeric:tabular-nums; color:var(--muted); }}
  .chip .k {{ color:var(--muted); font-weight:600; }}
  .chip.brandy {{ background:color-mix(in srgb, var(--brand) 12%, var(--surface)); border-color:color-mix(in srgb,var(--brand) 28%,var(--line)); }}
  .variant {{ margin-top:52px; }}
  .v-hd {{ border-top:2px solid var(--line); padding-top:22px; margin-bottom:6px; }}
  .v-title {{ display:flex; align-items:center; gap:14px; }}
  .v-tag {{ font-size:clamp(19px,2.4vw,24px); font-weight:800; letter-spacing:-.01em; }}
  .swatches {{ display:inline-flex; gap:6px; }}
  .sw {{ width:20px; height:20px; border-radius:6px; box-shadow:inset 0 0 0 1px rgba(0,0,0,.08); }}
  .v-blurb {{ margin:8px 0 0; color:var(--muted); font-size:14px; max-width:70ch; }}
  .store {{ margin-top:26px; }}
  .store-hd {{ display:flex; align-items:flex-end; justify-content:space-between; gap:16px; flex-wrap:wrap; margin-bottom:16px; }}
  .store-id {{ display:flex; align-items:center; gap:11px; }}
  .store-id h3 {{ font-size:clamp(16px,2vw,19px); font-weight:700; letter-spacing:-.01em; margin:0; }}
  .badge {{ width:34px; height:34px; border-radius:10px; display:grid; place-items:center; background:var(--brand); color:#fff; box-shadow:var(--shadow); }}
  .badge.play {{ background:linear-gradient(135deg,#00D2B8,#1371E2); }}
  .badge svg {{ width:19px; height:19px; }}
  .spec {{ display:flex; align-items:center; gap:9px; margin:0; color:var(--muted); font-size:12.5px; font-weight:600; }}
  .spec b {{ color:var(--line); }} .spec .num {{ font-variant-numeric:tabular-nums; }}
  .strip {{ display:flex; gap:clamp(14px,2vw,24px); overflow-x:auto; padding:6px 2px 20px; scroll-snap-type:x proximity; -webkit-overflow-scrolling:touch; }}
  .strip::-webkit-scrollbar {{ height:9px; }} .strip::-webkit-scrollbar-thumb {{ background:var(--line); border-radius:99px; }}
  .shot {{ margin:0; flex:0 0 auto; width:clamp(176px,20vw,206px); scroll-snap-align:start; }}
  .frame {{ display:block; width:100%; padding:0; border:0; cursor:zoom-in; background:transparent; border-radius:var(--r); overflow:hidden; box-shadow:var(--shadow); transition:transform .22s ease; }}
  .frame img {{ display:block; width:100%; height:auto; border-radius:var(--r); }}
  .frame:hover {{ transform:translateY(-4px); }}
  .frame:focus-visible {{ outline:3px solid var(--accent); outline-offset:3px; }}
  .frame.missing {{ display:flex; align-items:center; justify-content:center; aspect-ratio:9/19.5; text-align:center; color:var(--muted); font-size:12px; background:var(--surface); border:1px dashed var(--line); cursor:default; padding:10px; }}
  .callout-extra {{ margin-top:9px; display:grid; gap:7px; }}
  .callout-badge {{ display:inline-flex; width:max-content; max-width:100%; padding:4px 8px; border-radius:7px; background:color-mix(in srgb,var(--accent) 14%,var(--surface)); border:1px solid color-mix(in srgb,var(--accent) 28%,var(--line)); color:var(--ink); font-size:11px; font-weight:800; }}
  .callout-debug {{ display:block; width:72%; min-width:118px; height:auto; border-radius:10px; border:1px solid var(--line); box-shadow:0 12px 30px -24px rgba(15,54,110,.5); }}
  .callout-fail {{ margin:0; color:#B42318; font-size:11px; font-weight:700; line-height:1.35; }}
  .meta {{ display:flex; align-items:center; flex-wrap:wrap; gap:8px; margin-top:13px; }}
  .ord {{ font-variant-numeric:tabular-nums; font-weight:800; font-size:12px; color:#fff; background:var(--brand); border-radius:7px; padding:3px 7px; }}
  .role {{ font-size:12px; font-weight:700; color:var(--brand-deep); }}
  :root[data-theme="dark"] .role {{ color:var(--brand); }}
  @media (prefers-color-scheme:dark) {{ :root:not([data-theme="light"]) .role {{ color:var(--brand); }} }}
  .screen {{ font-size:12px; color:var(--muted); width:100%; }}
  .note {{ margin-top:56px; padding:22px 24px; border-radius:16px; background:var(--surface); border:1px solid var(--line); border-left:4px solid var(--accent); color:var(--muted); font-size:14.5px; max-width:74ch; }}
  .note b {{ color:var(--ink); }}
  .note code {{ background:color-mix(in srgb,var(--brand) 14%,var(--surface)); color:var(--brand-deep); padding:2px 7px; border-radius:6px; font-weight:700; font-size:13px; }}
  :root[data-theme="dark"] .note code {{ color:var(--brand); }}
  .lb {{ position:fixed; inset:0; background:rgba(6,16,28,.86); display:none; align-items:center; justify-content:center; padding:26px; z-index:50; cursor:zoom-out; backdrop-filter:blur(3px); }}
  .lb.on {{ display:flex; }}
  .lb img {{ max-width:min(94vw,540px); max-height:92vh; border-radius:22px; box-shadow:0 30px 80px -20px rgba(0,0,0,.7); }}
  @media (prefers-reduced-motion:reduce) {{ .frame {{ transition:none; }} }}
</style>

<div class="wrap">
  <div class="hero-kicker"><p class="eyebrow">ASO · App Store Optimization</p>{top_mode_html}</div>
  <h1>{esc(title)}{f' <span class="thin">— {esc(subtitle)}</span>' if subtitle else ''}</h1>
  <p class="lede">{esc(cfg.get('lede',''))}</p>
  <div class="chips">{''.join(chips)}</div>
  {''.join(variants_html)}
  <div class="note">
    Đây là <b>bản nháp chờ duyệt</b> — chưa xuất Finalized. Nhắn <code>duyệt</code> (rõ bản/store nếu nhiều) để xuất sang <b>Finalized/aso/</b> + ghi log; hoặc nói rõ frame nào cần <b>đổi caption / màn hình / màu</b> để sửa đúng frame rồi render lại.
  </div>
</div>

<div class="lb" id="lb" aria-hidden="true"><img id="lbimg" src="" alt="Xem lớn screenshot"></div>
<script>
  (function(){{
    var lb=document.getElementById('lb'), img=document.getElementById('lbimg');
    document.querySelectorAll('.frame[data-full]').forEach(function(b){{
      b.addEventListener('click',function(){{ img.src=b.getAttribute('data-full'); lb.classList.add('on'); lb.setAttribute('aria-hidden','false'); }});
    }});
    function close(){{ lb.classList.remove('on'); lb.setAttribute('aria-hidden','true'); img.src=''; }}
    lb.addEventListener('click',close);
    document.addEventListener('keydown',function(e){{ if(e.key==='Escape') close(); }});
  }})();
</script>"""


def main() -> int:
    configure_stdout()
    args = parse_args()
    cfg = read_json(resolve(args.set))
    brand = read_json(resolve(args.brand_json))
    template_dir = resolve(args.template_dir)
    out = resolve(args.out)
    html_str = build_html(cfg, brand, template_dir, args.width, args.quality)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_str, encoding="utf-8", newline="\n")
    print(f"wrote {out} ({round(len(html_str)/1024)} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
