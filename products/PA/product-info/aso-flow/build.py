#!/usr/bin/env python3
"""Panji — dựng bộ ảnh cửa hàng bản cơ bản từ một file chữ.

Đổi chữ: sửa `copy/<ngôn ngữ>.json`. Dựng lại:

    python products/PA/product-info/aso-flow/build.py --locale vi

Ra gì: `products/PA/Reports/ASO/_jobs/<lượt>/`
  out/…png     ảnh đúng kích thước gian hàng
  review.html  một trang xem cả bộ (mở file này để duyệt)
  scratch/     manifest + template đã chốt của lượt đó (để dựng lại y hệt)

Vì sao có bộ dựng riêng thay vì dùng bộ chung: bố cục của Panji canh lề, có vạch
vàng dưới tiêu đề và điện thoại tràn mép dưới — bố cục chung của engine canh giữa
và không có vạch. Engine cho phép trỏ `--template-dir` vào thư mục riêng, nên
không sửa gì trong `scripts/` hay `.claude/`.

Ba tham số đáng nhớ:
  --locale vi|en|ja|zh-TW   ngôn ngữ (phải có ảnh giao diện trong app-ui/<ngôn ngữ>/)
  --variant A|B|both        A = nền kem sáng, B = nền tối. Mặc định dựng cả hai
  --align left|right|center canh lề dải chữ. Mặc định lấy từ file chữ
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

if sys.platform == "win32":  # in được tiếng Việt có dấu trên Windows
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

FLOW = Path(__file__).resolve().parent
PRODUCT_INFO = FLOW.parent
PRODUCT_ROOT = PRODUCT_INFO.parent
REPO = PRODUCT_ROOT.parents[1]
CODE = PRODUCT_ROOT.name

ENGINE = REPO / "scripts" / "aso-screenshot"
SKILL_TEMPLATES = REPO / ".claude" / "skills" / "designer-aso" / "templates"

# Biến thể ↔ bộ nền. Tên thư mục bộ nền là khoá tra bảng đóng của
# config/aso_listing.json, không phải mô tả màu — xem meta.json của từng bộ.
VARIANTS = {
    "A": {"bg_set": "pastel", "text_theme": "dark", "label": "Biến thể A — nền kem",
          "blurb": "chữ Teal Deep trên kem · tương phản 7,35:1"},
    "B": {"bg_set": "mono_navy", "text_theme": "light", "label": "Biến thể B — nền tối",
          "blurb": "chữ Panji Cream trên nâu than · tương phản 14,92:1"},
}

# Trần ký tự CHỈ còn dùng cho chữ Latin và chỉ để cảnh báo sớm. Thước thật là bề
# rộng ĐO ĐƯỢC bằng chính phông sẽ dựng (measure_copy) — xem _vi_sao_do_px.
MAX_HEADLINE_CHARS = 20
MAX_SUB_CHARS = 38

# Vì sao đếm ký tự không đủ: trần 20/38 suy ra từ bề rộng ký tự trung bình của
# Mulish (~0,55 em). Một chữ Hán rộng 1,0 em, nên 11 chữ Hán đã là 1.148 px trên
# dải chữ chỉ rộng 1.073 px — cổng đếm ký tự cho qua, ảnh ra thì tiêu đề tự xuống
# dòng ở chỗ không ai chọn và vạch hổ phách lệch khỏi cả bộ.
_HEADLINE_WEIGHT = 800  # .headline { font-weight: 800 }
_SUB_WEIGHT = 600       # .subcaption { font-weight: 600 }


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    env = {**kw.pop("env", {}), "PROJECT_CODE": CODE, "PYTHONIOENCODING": "utf-8"}
    import os
    full_env = {**os.environ, **env}
    return subprocess.run([sys.executable, *cmd], cwd=REPO, env=full_env,
                          capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def die(msg: str) -> None:
    print(f"[panji-aso] DỪNG — {msg}")
    raise SystemExit(2)


def load_copy(locale: str, explicit: str | None = None) -> tuple[dict, Path]:
    """Mặc định `copy/<ngôn ngữ>.json`; `--copy` cho phép nhiều bộ chữ CÙNG một ngôn ngữ.

    Vì sao cần: một gian hàng zh-TW có thể cần hai bộ ảnh (bộ mặc định + bộ cho
    trang sản phẩm riêng), cùng ngôn ngữ nên cùng thư mục ảnh giao diện — khoá bộ
    chữ theo tên ngôn ngữ thì bộ thứ hai không có chỗ nào để tồn tại.
    """
    if explicit:
        path = Path(explicit)
        if not path.is_absolute():
            path = (REPO / path) if (REPO / path).is_file() else (FLOW / "copy" / path)
        if not path.is_file():
            die(f"không thấy file chữ '{explicit}'")
    else:
        path = FLOW / "copy" / f"{locale}.json"
        if not path.is_file():
            have = ", ".join(sorted(p.stem for p in (FLOW / "copy").glob("*.json"))) or "(chưa có file nào)"
            die(f"chưa có file chữ cho ngôn ngữ '{locale}'. Đang có: {have}")
    return json.loads(path.read_text(encoding="utf-8")), path


def _has_cjk(text: str) -> bool:
    return any("⺀" <= ch <= "鿿" or "぀" <= ch <= "ヿ" for ch in text)


def check_copy(deck: dict) -> list[str]:
    """Cổng cấu trúc + trần ký tự cho chữ Latin. Bề rộng thật do measure_copy đo.

    Dòng có chữ Hán/kana thì BỎ QUA trần ký tự: trần đó suy từ bề rộng ký tự
    Mulish, áp lên chữ Hán sẽ vừa cho qua cái tràn vừa báo động cái không tràn.
    """
    warn: list[str] = []
    # Bộ chữ khai cỡ riêng thì trần ký tự hết nghĩa: nó suy ra từ cỡ 0,038. Thước
    # duy nhất còn đúng lúc đó là bề rộng đo được (measure_copy).
    own_size = bool(deck.get("headline_size_ratio") or deck.get("sub_size_ratio"))
    for f in deck["frames"]:
        for i, line in enumerate(str(f["headline"]).split("\n"), 1):
            if not own_size and not _has_cjk(line) and len(line) > MAX_HEADLINE_CHARS:
                warn.append(f"khung {f['order']} tiêu đề dòng {i}: {len(line)} ký tự (>{MAX_HEADLINE_CHARS}) — “{line}”")
        sub = str(f.get("sub") or "")
        if sub and not own_size and not _has_cjk(sub) and len(sub) > MAX_SUB_CHARS:
            warn.append(f"khung {f['order']} phụ đề: {len(sub)} ký tự (>{MAX_SUB_CHARS})")
        if len(str(f["headline"]).split("\n")) > 2:
            warn.append(f"khung {f['order']} tiêu đề nhiều hơn 2 dòng")
        if "\n" in sub:
            warn.append(f"khung {f['order']} phụ đề có ngắt dòng — bố cục Panji giữ phụ đề 1 dòng")
    return warn


def frame_text(frame: dict, key: str, store: str) -> str:
    """Lấy `headline`/`sub`, ưu tiên bản riêng cho gian hàng: `headline_play`, `sub_play`.

    Vì sao cần: khung App Store 6.9" cao và hẹp (tỉ lệ 0,461), khung Play 1080×1920
    thấp và rộng (0,563). Cùng một chỗ ngắt dòng ra hai bố cục rất khác nhau — hai
    dòng trên khung Play để lại một mảng trống lớn bên phải dải chữ. Bộ chữ vì vậy
    được phép khai bản riêng cho từng gian hàng; không khai thì dùng bản chung.
    """
    return str(frame.get(f"{key}_{store}") or frame.get(key) or "")


def _css_number(css: str, pattern: str, fallback: float) -> float:
    """Lấy số từ chính frame.css để thước đo không trôi khỏi bố cục."""
    hit = re.search(pattern, css)
    return float(hit.group(1)) if hit else fallback


def _deck_ratio(deck: dict, key: str, store: str) -> float | None:
    """Đọc `headline_size_ratio`/`sub_size_ratio` của bộ chữ: một số, hoặc một số cho mỗi gian hàng.

    Cho khai theo gian hàng vì hai dải chữ rộng khác nhau: 1.073 px trên khung
    App Store 6.9", 899 px trên khung Play — nhưng khung Play THẤP hơn nhiều
    (1.920 so với 2.796) nên cùng một tỉ lệ ra chữ nhỏ hơn nhiều. Kết quả là câu
    dài có thể phải hạ cỡ ở App Store mà không cần hạ ở Play; buộc hai gian hàng
    cùng một tỉ lệ nghĩa là bên không cần cũng bị hạ theo.
    """
    val = deck.get(key)
    if isinstance(val, dict):
        val = val.get(store)
    return float(val) if val else None


def caption_sizes(deck: dict, brand_json: Path, frame_h: int, store: str) -> tuple[int, int]:
    """Cỡ tiêu đề + phụ đề tính bằng px, cho phép BỘ CHỮ khai riêng.

    Mặc định lấy tỉ lệ từ bộ nhận diện (0.038 / 0.020 — đo trên khung mẫu). Bộ chữ
    khai `headline_size_ratio` thì cỡ đó áp cho CẢ BỘ, không phải từng khung: quy
    chuẩn đòi một bộ đúng một cỡ. Chỗ cần: câu trong sheet dài tới mức không cắt
    hai dòng nào vừa dải chữ ở cỡ mặc định, mà chữ thì không được sửa.
    """
    layout = json.loads(brand_json.read_text(encoding="utf-8")).get("screenshot_layout") or {}
    h_ratio = _deck_ratio(deck, "headline_size_ratio", store) or float(layout.get("headline_size_ratio", 0.038))
    s_ratio = _deck_ratio(deck, "sub_size_ratio", store) or float(layout.get("sub_size_ratio", 0.020))
    return round(frame_h * h_ratio), round(frame_h * s_ratio)


def measure_copy(deck: dict, brand_json: Path, store: str, device: str) -> list[str]:
    """Đo bề rộng THẬT của từng dòng bằng đúng phông + đúng cỡ sẽ dựng.

    Trả về danh sách dòng vượt dải chữ. Bên gọi CHẶN dựng khi danh sách không
    rỗng (`--allow-overflow` để cố ý dựng thử). Cổng cũ chỉ cảnh báo và nó đã cho
    lọt bốn dòng tràn của sheet TW — cảnh báo trên stdout là thứ người chạy quen bỏ qua.
    """
    try:
        from PIL import ImageFont
    except ImportError:
        # KHÔNG lùi về cổng đếm ký tự: cổng đó đã bỏ qua dòng có chữ Hán, nên
        # lùi về nó nghĩa là chữ Hán không còn cổng nào.
        return ["không đo được bề rộng chữ vì thiếu Pillow — chạy `python setup.py` rồi dựng lại"]

    brand = json.loads(brand_json.read_text(encoding="utf-8"))
    spec = json.loads((SKILL_TEMPLATES / "store-spec.json").read_text(encoding="utf-8"))
    dev = spec[store]["devices"][device]
    frame_w, frame_h = int(dev["width"]), int(dev["height"])

    headline_px, sub_px = caption_sizes(deck, brand_json, frame_h, store)

    css = (FLOW / "template" / "frame.css").read_text(encoding="utf-8")
    margin_ratio = _css_number(css, r"--panji-margin:\s*calc\(var\(--frame-w\)\s*\*\s*([0-9.]+)\)", 0.084)
    tracking_em = _css_number(css, r"\.headline\s*\{[^}]*letter-spacing:\s*(-?[0-9.]+)em", -0.015)
    band_w = frame_w * (1 - 2 * margin_ratio)

    tokens = json.loads((PRODUCT_INFO / "brand-tokens.json").read_text(encoding="utf-8-sig"))
    locale = deck["locale"]
    is_cjk = locale in set(tokens.get("cjk_locales") or [])
    if is_cjk:
        role = (tokens.get("cjk_headline_role_by_locale") or {}).get(locale, "headline_cjk")
        headline_role = role if role in brand["fonts"] else "headline_cjk"
        sub_role = headline_role  # Mulish không có chữ Hán → phụ đề CJK cũng dùng phông này
    else:
        headline_role, sub_role = "headline", "body"

    def _font(role: str, size: int, weight: int):
        font = ImageFont.truetype(str(REPO / brand["fonts"][role]["file"]), size)
        try:
            font.set_variation_by_axes([weight])
        except Exception:
            pass  # phông không có trục nét → dùng nét mặc định, sai số nhỏ hơn 1 ký tự
        return font

    f_headline = _font(headline_role, headline_px, _HEADLINE_WEIGHT)
    f_sub = _font(sub_role, sub_px, _SUB_WEIGHT)

    over: list[str] = []
    for frame in deck["frames"]:
        for i, line in enumerate(frame_text(frame, "headline", store).splitlines(), 1):
            width = f_headline.getlength(line) + tracking_em * headline_px * len(line)
            if width > band_w:
                over.append(
                    f"khung {frame['order']} tiêu đề dòng {i}: rộng {width:.0f}px "
                    f"(dải chữ {band_w:.0f}px) — “{line}”"
                )
        sub = frame_text(frame, "sub", store)
        if sub and f_sub.getlength(sub) > band_w:
            over.append(
                f"khung {frame['order']} phụ đề: rộng {f_sub.getlength(sub):.0f}px "
                f"(dải chữ {band_w:.0f}px) — “{sub}”"
            )
    return over


def check_assets(deck: dict, locale: str) -> None:
    ui_dir = PRODUCT_INFO / "app-ui" / locale
    missing = [f["screen"] for f in deck["frames"] if not (ui_dir / f"{f['screen']}.png").is_file()]
    if missing:
        die("thiếu ảnh giao diện cho: " + ", ".join(missing)
            + f"\n  Đặt file vào {ui_dir.relative_to(REPO)}/<tên>.png — điều kiện chụp ở app-ui/README.md."
            + "\n  Dừng ở đây là cố ý: bốc ảnh khác thay thế đã từng đưa dữ liệu gõ bừa lên cửa hàng.")


def device_aspect(store: str, css: str) -> float:
    """Tỉ lệ RỘNG/CAO của cả cái điện thoại (kể cả viền), theo đúng thứ sẽ dựng."""
    if store == "apple":
        meta = PRODUCT_INFO / "device-frames" / "apple_iphone69" / "meta.json"
        if meta.is_file():
            size = json.loads(meta.read_text(encoding="utf-8")).get("frame_size")
            if size and len(size) == 2 and size[1]:
                return float(size[0]) / float(size[1])
    hit = re.search(r"\.device-frame\s*\{[^}]*aspect-ratio:\s*([0-9.]+)\s*/\s*([0-9.]+)", css)
    if hit:
        return float(hit.group(1)) / float(hit.group(2))
    return 1170 / 2532


def fit_geometry(store: str, device: str, css: str, headline_px: int, sub_px: int,
                 headline_lines: int = 2) -> tuple[float, float]:
    """Trả (band_h, device_w) theo tỉ lệ khung, sao cho CẢ cái máy nằm trong khung.

    Bố cục gốc để máy tràn khỏi mép dưới — đo từ 5 khung mẫu của chính Panji. Trên
    khung App Store 6.9" phần tràn là 202 px (9,4% chiều cao máy), nhưng trên khung
    Play 1080×1920 nó thành 571 px, tức **gần một phần ba** cái máy bị cắt: cùng một
    con số phần trăm gặp hai tỉ lệ khung khác nhau ra hai kết quả rất khác nhau.
    Hàm này giải ngược: giữ dải chữ đủ chỗ cho chữ, rồi cho máy to nhất còn vừa khung.
    """
    spec = json.loads((SKILL_TEMPLATES / "store-spec.json").read_text(encoding="utf-8"))
    dev = spec[store]["devices"][device]
    frame_w, frame_h = int(dev["width"]), int(dev["height"])
    aspect = device_aspect(store, css)

    top_pad = _css_number(css, r"--panji-band-top:\s*calc\(var\(--frame-h\)\s*\*\s*([0-9.]+)\)", 0.064) * frame_h
    rule_h = _css_number(css, r"--panji-rule-h:\s*calc\(var\(--frame-h\)\s*\*\s*([0-9.]+)\)", 0.005) * frame_h
    # chữ: `headline_lines` dòng tiêu đề (line-height 1.06) + vạch + phụ đề (1.32).
    # Bộ chữ một dòng thì dải chữ thấp hơn, và chỗ dôi ra dồn hết cho cái máy.
    band_min = top_pad + headline_lines * headline_px * 1.06 + frame_h * 0.006 + rule_h + frame_h * 0.010 + sub_px * 1.32
    band_min += frame_h * 0.02          # chừa thở dưới chữ
    bottom_gap = frame_h * 0.015        # chừa mép dưới, để máy không dính cạnh khung

    max_device_h = frame_h - band_min - bottom_gap
    device_w = min(_css_number(css, r"--panji-device-w:\s*([0-9.]+)%", 81.7) / 100 * frame_w,
                   max_device_h * aspect)
    device_h = device_w / aspect
    band_h = frame_h - device_h - bottom_gap
    return band_h / frame_h, device_w / frame_w


def materialize_template(job_dir: Path, align: str, fit: dict | None = None) -> Path:
    """Chép template của Panji vào lượt dựng, ghi cố định cách canh lề (và bố cục máy)."""
    out = job_dir / "scratch" / "template"
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FLOW / "template" / "frame.html.tmpl", out / "frame.html.tmpl")
    css = (FLOW / "template" / "frame.css").read_text(encoding="utf-8")
    if fit:
        # Ghim chiều cao hộp tiêu đề theo số dòng NHIỀU NHẤT của bộ chữ, để khung
        # 1 dòng và khung 2 dòng có vạch hổ phách + phụ đề ở cùng độ cao.
        lines_decl = "\n  --headline-lines: {};".format(fit.get("headline_lines", 2))
        css = css.replace(":root {", ":root {" + lines_decl, 1)
        for pat, val in ((r"--panji-band-h:\s*[0-9.]+%;", f"--panji-band-h: {fit['band_h'] * 100:.2f}%;"),
                         (r"--panji-device-w:\s*[0-9.]+%;", f"--panji-device-w: {fit['device_w'] * 100:.2f}%;")):
            css, n = re.subn(pat, val, css, count=1)
            if not n:
                die(f"không tìm thấy `{pat}` trong template/frame.css")
    # Ba biến phải đổi cùng nhau: canh chữ, canh hộp, và lề của vạch vàng.
    items, ml, mr = {"left": ("flex-start", "0", "auto"),
                     "right": ("flex-end", "auto", "0"),
                     "center": ("center", "auto", "auto")}[align]
    for pat, val in ((r"--band-align:\s*[a-z-]+;", f"--band-align: {align};"),
                     (r"--band-items:\s*[a-z-]+;", f"--band-items: {items};"),
                     (r"--rule-ml:\s*[a-z0-9-]+;", f"--rule-ml: {ml};"),
                     (r"--rule-mr:\s*[a-z0-9-]+;", f"--rule-mr: {mr};")):
        css, n = re.subn(pat, val, css, count=1)
        if not n:
            die(f"không tìm thấy `{pat}` trong template/frame.css")
    (out / "frame.css").write_text(css, encoding="utf-8")
    return out


def build_manifest(deck: dict, variant: str, store: str, device: str, deck_path: Path,
                   sizes: tuple[int, int] | None = None) -> dict:
    cfg = VARIANTS[variant]
    bg_dir = (PRODUCT_INFO / "aso-backgrounds" / "sets" / cfg["bg_set"]).relative_to(REPO).as_posix()
    frames = []
    for f in deck["frames"]:
        entry = {
            "order": f["order"],
            "role": f["role"],
            "headline": frame_text(f, "headline", store),
            "subcaption": frame_text(f, "sub", store),
            "app_image": f"{f['screen']}.png",
            "screen": f["screen"],
            "bg_ai": f"{bg_dir}/{f['order']:02d}.png",
            "text_theme": cfg["text_theme"],
        }
        if store == "apple":
            entry["device_frame"] = "apple_iphone69"
        frames.append(entry)
    manifest = {
        "mode": "basic",
        "store": store,
        "device": device,
        "locale": deck["locale"],
        "variant": variant,
        "device_style": "realistic" if store == "apple" else "phone",
        "brief_source": f"bộ khung Panji · {deck_path.resolve().relative_to(REPO).as_posix()}",
        "frames": frames,
    }
    if sizes:
        # Chỉ ghi khi bộ chữ khai cỡ riêng; không khai thì để engine tự tính theo
        # tỉ lệ của bộ nhận diện, y như trước.
        manifest["headline_size_px"], manifest["sub_size_px"] = sizes
    return manifest


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng bộ ảnh cửa hàng của Panji từ file chữ.")
    ap.add_argument("--locale", required=True)
    ap.add_argument("--copy", help="file chữ cụ thể (mặc định copy/<ngôn ngữ>.json) — dùng khi một ngôn ngữ có nhiều bộ")
    ap.add_argument("--variant", default="both", choices=["A", "B", "both"])
    ap.add_argument("--align", choices=["left", "right", "center"])
    ap.add_argument("--job", help="tên lượt dựng (mặc định: <năm-tháng>-<tên bộ chữ>)")
    ap.add_argument("--store", default="apple", choices=["apple", "play"])
    ap.add_argument("--device", default="iphone69", dest="device_key",
                    help="mã thiết bị trong store-spec.json (iphone69, phone…)")
    ap.add_argument("--no-gallery", action="store_true", help="không dựng trang duyệt")
    ap.add_argument("--allow-overflow", action="store_true",
                    help="dựng tiếp dù có dòng tràn dải chữ (chỉ để xem thử, không dùng cho bản chốt)")
    ap.add_argument("--layout", default="fit", choices=["fit", "bleed"],
                    help="fit = cả cái máy nằm trong khung (mặc định) · bleed = máy tràn mép dưới như 5 khung mẫu cũ")
    args = ap.parse_args()

    deck, deck_path = load_copy(args.locale, args.copy)
    align = args.align or deck.get("align") or "left"
    variants = ["A", "B"] if args.variant == "both" else [args.variant]

    for w in check_copy(deck):
        print(f"[panji-aso] CẢNH BÁO chữ — {w}")
    check_assets(deck, args.locale)

    job = args.job or f"{_dt.date.today():%Y-%m}-{deck_path.stem}"
    job_dir = PRODUCT_ROOT / "Reports" / "ASO" / "_jobs" / job
    (job_dir / "out").mkdir(parents=True, exist_ok=True)
    (job_dir / "scratch").mkdir(parents=True, exist_ok=True)

    # 1. bộ nhận diện
    brand_json = job_dir / "brand.json"
    r = run([str(ENGINE / "resolve_brand_pack.py"), "--out", str(brand_json)])
    if r.returncode != 0:
        die("không giải được bộ nhận diện:\n" + (r.stderr or r.stdout)[-1200:])
    print(f"[panji-aso] bộ nhận diện: {brand_json.relative_to(REPO)}")

    # 1b. đo bề rộng chữ bằng chính phông của bộ nhận diện — phải sau bước 1
    overflow = measure_copy(deck, brand_json, args.store, args.device_key)
    if overflow:
        for w in overflow:
            print(f"[panji-aso] chữ TRÀN dải — {w}")
        if not args.allow_overflow:
            die(
                f"{len(overflow)} dòng tràn dải chữ. Rút ngắn câu rồi chạy lại "
                "(engine KHÔNG co chữ — nó tự xuống dòng ở chỗ không ai chọn, làm lệch "
                "vạch vàng và phụ đề của khung đó so với cả bộ).\n"
                "  Cố ý dựng thử để xem chữ dài trông thế nào: thêm --allow-overflow."
            )
        print("[panji-aso] --allow-overflow: dựng tiếp dù tràn — KHÔNG dùng cho bản chốt")

    # 1c. cỡ chữ của lượt này — bộ chữ được phép khai riêng, mặc định theo bộ nhận diện
    spec_dev = json.loads((SKILL_TEMPLATES / "store-spec.json").read_text(encoding="utf-8"))[args.store]["devices"][args.device_key]
    frame_h = int(spec_dev["height"])
    headline_px, sub_px = caption_sizes(deck, brand_json, frame_h, args.store)
    deck_sizes = (headline_px, sub_px) if (
        _deck_ratio(deck, "headline_size_ratio", args.store)
        or _deck_ratio(deck, "sub_size_ratio", args.store)
    ) else None
    if deck_sizes:
        print(f"[panji-aso] cỡ chữ riêng của bộ: tiêu đề {headline_px}px · phụ đề {sub_px}px")

    # 2. template của lượt này (canh lề đã chốt)
    fit = None
    if args.layout == "fit":
        css_src = (FLOW / "template" / "frame.css").read_text(encoding="utf-8")
        deck_lines = max(len(frame_text(f, "headline", args.store).splitlines()) for f in deck["frames"])
        band_h, device_w = fit_geometry(
            args.store, args.device_key, css_src, headline_px, sub_px,
            headline_lines=deck_lines,
        )
        fit = {"band_h": band_h, "device_w": device_w, "headline_lines": deck_lines}
        print(f"[panji-aso] bố cục máy: FIT — tiêu đề {deck_lines} dòng · dải chữ {band_h * 100:.1f}% · bề rộng máy {device_w * 100:.1f}%")
    else:
        print("[panji-aso] bố cục máy: BLEED — máy tràn mép dưới, đúng 5 khung mẫu cũ")
    template_dir = materialize_template(job_dir, align, fit)
    print(f"[panji-aso] bố cục: canh lề {align} · vạch vàng dưới tiêu đề")

    # 3. dựng từng biến thể
    built: list[tuple[str, Path]] = []
    for v in variants:
        manifest = build_manifest(deck, v, args.store, args.device_key, deck_path, deck_sizes)
        mpath = job_dir / "scratch" / f"manifest_{deck_path.stem}_{v}.json"
        mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
        r = run([str(ENGINE / "render_batch.py"),
                 "--manifest", str(mpath), "--brand-json", str(brand_json),
                 "--template-dir", str(template_dir), "--out-dir", str(job_dir / "out"),
                 "--scratch", str(job_dir / "scratch" / f"html_{v}"), "--validate"])
        try:
            report = json.loads(r.stdout[r.stdout.index("{"):])
        except Exception:
            die(f"biến thể {v} dựng lỗi:\n" + (r.stderr or r.stdout)[-1500:])
        counts = report.get("counts", {})
        if counts.get("failed"):
            bad = [f for f in report.get("frames", []) if f.get("errors")]
            die(f"biến thể {v}: {counts['failed']} khung lỗi — " + json.dumps(bad[:2], ensure_ascii=False)[:800])
        print(f"[panji-aso] biến thể {v}: {counts.get('completed')} ảnh · nền {VARIANTS[v]['bg_set']}")
        built.append((v, mpath))

    # 4. trang duyệt
    if not args.no_gallery:
        review_set = {
            "title": f"Panji — bộ ảnh cửa hàng ({deck.get('set_name') or deck['locale']})",
            "subtitle": f"{deck['locale']} · {args.store}/{args.device_key} · {len(deck['frames'])} khung × {len(built)} biến thể · canh lề {align}",
            "lede": f"Bản để duyệt. Đổi chữ ở {deck_path.resolve().relative_to(REPO).as_posix()} rồi chạy lại build.py.",
            "locale": deck["locale"],
            "date": f"{_dt.date.today():%d/%m/%Y}",
            "requested_by": deck.get("requested_by", "Leader MKT - Lương Thân"),
            "variants": [
                {"label": VARIANTS[v]["label"], "blurb": VARIANTS[v]["blurb"], "swatches": [],
                 "groups": [{"manifest": str(m), "out_dir": str(job_dir / "out")}]}
                for v, m in built
            ],
        }
        spath = job_dir / "scratch" / "review-set.json"
        spath.write_text(json.dumps(review_set, ensure_ascii=False, indent=1), encoding="utf-8")
        r = run([str(ENGINE / "build_review_gallery.py"), "--set", str(spath),
                 "--brand-json", str(brand_json), "--template-dir", str(SKILL_TEMPLATES),
                 "--out", str(job_dir / "review.html")])
        if r.returncode != 0:
            die("không dựng được trang duyệt:\n" + (r.stderr or r.stdout)[-1000:])
        print(f"[panji-aso] trang duyệt: {(job_dir / 'review.html').relative_to(REPO)}")

    print(f"[panji-aso] XONG — {len(list((job_dir / 'out').glob('*.png')))} ảnh trong {(job_dir / 'out').relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
