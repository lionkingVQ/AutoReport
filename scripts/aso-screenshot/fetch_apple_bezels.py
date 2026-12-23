#!/usr/bin/env python3
"""Tải bezel CHÍNH THỨC của Apple khi máy chưa có — ảnh không vào git, chỉ meta.json (công thức) vào git.

Nguồn: https://developer.apple.com/design/resources/ → mục "Product Bezels" (mỗi thiết bị 1 file .dmg,
bên trong là Photoshop + PNG nền trong suốt). File gốc ~2,3 GB cho cả 17 bộ nên KHÔNG tải sẵn: chỉ
tải bộ nào được cần, lần đầu, rồi cache ở `tmp/device-frame-fetch/apple-bezels/` (gitignored, xoá được).

Ba cách dùng (luôn phải nói rõ sản phẩm: --product <MÃ> hoặc PROJECT_CODE=<MÃ>):

  # 1. Khai khung của một thiết bị cho sản phẩm (tải dmg, tách PNG, ghi meta.json + frame.png + screen_mask.png
  #    cho MỌI biến thể hướng × cỡ × màu). Chạy một lần khi muốn dùng thiết bị đó.
  python scripts/aso-screenshot/fetch_apple_bezels.py --product AA --add ipad-pro-m5
  python scripts/aso-screenshot/fetch_apple_bezels.py --product AA --family ipad

  # 2. Tải lại ảnh khung bị thiếu theo meta.json đã commit (idempotent). setup.py và frame_compose
  #    tự gọi bước này — máy mới pull về không phải làm gì.
  python scripts/aso-screenshot/fetch_apple_bezels.py --product AA --restore

  # 3. Xem danh mục / kiểm link còn sống không.
  python scripts/aso-screenshot/fetch_apple_bezels.py --product AA --list
  python scripts/aso-screenshot/fetch_apple_bezels.py --discover

Tên khoá: apple_<thiết_bị>_[<cỡ>_]<hướng>_<họ-màu>-<hex6>, vd apple_ipad_pro_m5_13_portrait_gray-808182.
"Họ màu" chỉ là nhãn MÔ TẢ suy từ màu viền đo được, KHÔNG phải tên marketing của Apple.
"""
from __future__ import annotations

import argparse
import colorsys
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

BASE_URL = "https://devimages-cdn.apple.com/design/resources/download/"
PAGE_URL = "https://developer.apple.com/design/resources/"
LICENSE_URL = "https://developer.apple.com/app-store/marketing/guidelines/"
LICENSE_NOTE = (
    "Apple Product Bezels; use for App Store marketing materials per Apple's Marketing Resources and "
    "Identity Guidelines. Asset is downloaded locally and must not be committed."
)
METHOD = "apple_dmg_png"
UA = {"User-Agent": "Mozilla/5.0"}

# Link kiểm trên trang Apple ngày 15/10/2026. Apple đổi link khi ra thế hệ mới → `--discover` để so lại.
CATALOG: dict[str, str] = {
    "ipad-a16": "Bezel-iPad-(A16).dmg",
    "ipad-air-m4": "Bezel-iPad-Air-(M4).dmg",
    "ipad-pro-m5": "Bezel-iPad-Pro-(M5).dmg",
    "ipad-mini-a17-pro": "Bezel-iPad-mini-(A17-Pro).dmg",
    "iphone-18": "Bezel-iPhone-18.dmg",
    "iphone-17": "Bezel-iPhone-17.dmg",
    "iphone-16": "Bezel-iPhone-16.dmg",
    "iphone-duo": "Bezel-iPhone-Duo.dmg",
    "apple-tv": "Bezel-Apple-TV.dmg",
    "apple-watch-series-11-2025": "Bezel-Apple-Watch-Series-11-2025.dmg",
    "apple-watch-ultra-2-2024": "Bezel-Apple-Watch-Ultra-2-2024.dmg",
    "apple-watch-ultra-3-2025": "Bezel-Apple-Watch-Ultra-3-2025.dmg",
    "macbook-air-m5": "Bezel-MacBook-Air-M5.dmg",
    "macbook-neo": "Bezel-MacBook-Neo.dmg",
    "macbook-pro-m5": "Bezel-MacBook-Pro-M5.dmg",
    "studio-displays": "Bezel-Studio-Displays.dmg",
    "imac-m4": "Bezel-iMac-M4.dmg",
}
FAMILIES: dict[str, list[str]] = {
    "ipad": ["ipad-a16", "ipad-air-m4", "ipad-pro-m5", "ipad-mini-a17-pro"],
    "iphone": ["iphone-18", "iphone-17", "iphone-16", "iphone-duo"],
    "watch": ["apple-watch-series-11-2025", "apple-watch-ultra-2-2024", "apple-watch-ultra-3-2025"],
    "mac": ["macbook-air-m5", "macbook-neo", "macbook-pro-m5", "studio-displays", "imac-m4"],
    "tv": ["apple-tv"],
}
# Cạnh dài (px) của PNG → cỡ inch, chỉ cho thiết bị có đúng hai cỡ trong cùng một bộ.
SIZE_LABELS: dict[str, dict[int, str]] = {
    "ipad-pro-m5": {2640: "11", 3000: "13"},
    "ipad-air-m4": {2620: "11", 2980: "13"},
}
MIN_RECT_FILL = 0.88  # ô màn hình phải gần chữ nhật bo góc; thấp hơn = ảnh nghiêng/3D, loại.


# ---------------------------------------------------------------- helpers (nạp muộn: cần PROJECT_CODE)

def _mods() -> Any:
    """Nạp các module dùng chung của engine SAU khi đã có PROJECT_CODE (chúng đọc phạm vi sản phẩm)."""
    import add_device_frame_manual as afm  # noqa: E402
    import fetch_device_frames as fdf  # noqa: E402
    import import_figma_bezels as ifb  # noqa: E402
    import product  # noqa: E402
    from aso_utils import configure_stdout, print_json, read_json, write_json  # noqa: E402

    class _NS:
        pass

    ns = _NS()
    ns.afm, ns.fdf, ns.ifb, ns.product = afm, fdf, ifb, product
    ns.configure_stdout, ns.print_json, ns.read_json, ns.write_json = configure_stdout, print_json, read_json, write_json
    return ns


def cache_root() -> Path:
    return REPO / "tmp" / "device-frame-fetch" / "apple-bezels"


def dmg_url(file_name: str) -> str:
    return BASE_URL + urllib.parse.quote(file_name, safe="-")


def slug_us(slug: str) -> str:
    return slug.replace("-", "_")


def _remote_size(url: str) -> int | None:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, method="HEAD", headers=UA)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return int(resp.headers.get("Content-Length") or 0) or None
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 404, 410):
                raise RuntimeError(
                    f"Apple đã đổi/gỡ link ({exc.code}): {url} — chạy `--discover` để lấy link mới rồi sửa CATALOG"
                ) from exc
        except Exception:
            pass
        time.sleep(2 * (attempt + 1))
    return None


def fetch_dmg(slug: str, *, force: bool = False) -> Path:
    """Tải .dmg về cache nếu chưa có (kiểm đủ dung lượng). Không có mạng mà cache còn → dùng cache."""
    if slug not in CATALOG:
        raise KeyError(f"không có trong danh mục: {slug} (xem --list)")
    name = CATALOG[slug]
    url = dmg_url(name)
    dest = cache_root() / slug / name
    want = _remote_size(url)
    if dest.is_file() and dest.stat().st_size > 0 and not force:
        if want is None or dest.stat().st_size == want:
            return dest
    if want is None and not dest.is_file():
        raise RuntimeError(f"không kết nối được tới Apple để tải {name}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_suffix(dest.suffix + ".part")
    last: Exception | None = None
    for attempt in range(3):
        try:
            part.unlink(missing_ok=True)
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as resp, part.open("wb") as out:
                shutil.copyfileobj(resp, out, length=1 << 20)
            if want and part.stat().st_size != want:
                raise RuntimeError(f"tải thiếu: {part.stat().st_size} / {want} byte")
            part.replace(dest)
            return dest
        except Exception as exc:  # noqa: BLE001 — thử lại, báo lỗi cuối
            last = exc
            time.sleep(3 * (attempt + 1))
    part.unlink(missing_ok=True)
    raise RuntimeError(f"tải {name} thất bại sau 3 lần: {last}")


def extract_pngs(slug: str, dmg: Path) -> list[Path]:
    ns = _mods()
    return ns.fdf.extract_pngs(dmg, cache_root() / slug / "png", force=False)


def _raw_index(path: Path) -> int | None:
    m = re.search(r"png_(\d+)\.png$", path.name)
    return int(m.group(1)) if m else None


def _body_color(frame: Any) -> tuple[int, int, int]:
    """Màu viền nhôm: lấy trung vị các điểm đặc ngay sát mép ngoài, vùng giữa cạnh trái/phải."""
    alpha = frame.getchannel("A").point(lambda v: 255 if v > 200 else 0)
    box = alpha.getbbox()
    if box is None:
        return (128, 128, 128)
    x0, y0, x1, y1 = box
    h = y1 - y0
    pts: list[tuple[int, int, int]] = []
    for k in range(2, 9):
        for fy in (0.40, 0.45, 0.50, 0.55, 0.60):
            y = int(y0 + h * fy)
            for x in (x0 + k, x1 - 1 - k):
                px = frame.getpixel((x, y))
                if px[3] >= 250:
                    pts.append((px[0], px[1], px[2]))
    if not pts:
        return (128, 128, 128)
    return tuple(sorted(p[i] for p in pts)[len(pts) // 2] for i in range(3))  # type: ignore[return-value]


def _family(r: int, g: int, b: int) -> tuple[str, dict[str, float]]:
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    hd, sp, lp = round(h * 360, 2), round(s * 100, 2), round(l * 100, 2)
    if lp < 20:
        name = "black"
    elif sp < 12:
        name = "white" if lp > 88 else "gray"
    elif lp > 75 and sp < 35 and 20 <= hd < 65:
        name = "cream"
    elif hd < 15 or hd >= 345:
        name = "red"
    elif hd < 45:
        name = "orange"
    elif hd < 70:
        name = "yellow"
    elif hd < 165:
        name = "green"
    elif hd < 200:
        name = "teal"
    elif hd < 255:
        name = "blue"
    elif hd < 290:
        name = "purple"
    else:
        name = "pink"
    return name, {"h": hd, "s": sp, "l": lp}


def classify(png: Path, slug: str) -> tuple[dict[str, Any] | None, str]:
    """Đọc 1 PNG: trả (thông tin biến thể, '') hoặc (None, lý do loại)."""
    from PIL import Image

    ns = _mods()
    try:
        info = ns.afm.inspect_manual_frame(png)
    except Exception as exc:  # noqa: BLE001
        return None, f"không có ô màn hình trong suốt ({str(exc)[:60]})"
    with Image.open(png) as im:
        frame = im.convert("RGBA")
    mask, bbox = ns.fdf.screen_mask_from_frame(frame)
    bw, bh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    fill = mask.histogram()[255] / max(1, bw * bh)
    if fill < MIN_RECT_FILL:
        return None, f"ô màn hình không phải hình chữ nhật bo góc (fill {fill:.2f}) — ảnh nghiêng/3D"
    w, h = info["frame_size"]
    orient = "portrait" if h > w else ("landscape" if w > h else "square")
    long_edge = max(w, h)
    label = SIZE_LABELS.get(slug, {}).get(long_edge, "")
    r, g, b = _body_color(frame)
    fam, hsl = _family(r, g, b)
    hexv = f"{r:02x}{g:02x}{b:02x}"
    return {
        "raw_index": _raw_index(png),
        "png": png,
        "orientation": orient,
        "size_label": label,
        "family": fam,
        "hex": hexv,
        "hsl": hsl,
        "inspected": info,
    }, ""


def variant_key(slug: str, v: dict[str, Any], used: set[str]) -> str:
    parts = ["apple", slug_us(slug)]
    if v["size_label"]:
        parts.append(v["size_label"])
    parts += [v["orientation"], f"{v['family']}-{v['hex']}"]
    key = "_".join(parts)
    if key in used:
        key = f"{key}-i{v['raw_index']:03d}"
    used.add(key)
    return key


def _device_name(slug: str, v: dict[str, Any]) -> str:
    pretty = CATALOG[slug][len("Bezel-"):-len(".dmg")].replace("-", " ")
    size = f' {v["size_label"]}"' if v["size_label"] else ""
    return f"{pretty}{size} {v['orientation']} ({v['family']} #{v['hex']})"


def _write_variant(slug: str, v: dict[str, Any], key: str, out_root: Path, *, force: bool) -> dict[str, Any]:
    ns = _mods()
    out_dir = out_root / key
    frame_path, meta_path = out_dir / "frame.png", out_dir / "meta.json"
    if frame_path.is_file() and meta_path.is_file() and not force:
        return {"device_key": key, "status": "present"}
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(v["png"], frame_path)
    info = v["inspected"]
    meta = {
        "device_key": key,
        "store": "apple",
        "device": key.split("_", 1)[1],
        "device_name": _device_name(slug, v),
        "source_url": dmg_url(CATALOG[slug]),
        "license": LICENSE_NOTE,
        "license_url": LICENSE_URL,
        "asset_gitignored": True,
        "has_island": ns.ifb.detect_has_island(frame_path, info["screen_bbox"]),
        "frame_size": info["frame_size"],
        "screen_bbox": info["screen_bbox"],
        "screen_bbox_xyxy": info["screen_bbox_xyxy"],
        "screen_radius_px": info["screen_radius_px"],
        "screen_radius_x_px": info["screen_radius_x_px"],
        "screen_radius_y_px": info["screen_radius_y_px"],
        "screen_radius_pct": info["screen_radius_pct"],
        "screen_radius_pct_y": info["screen_radius_pct_y"],
        "screen_radius_css": info["screen_radius_css"],
        "frame_color": {"hex": f"#{v['hex'].upper()}", **v["hsl"], "family": v["family"], "family_is_approximate": True},
        "selected_source_png": v["png"].name,
        "extraction": {
            "method": METHOD,
            "slug": slug,
            "dmg": CATALOG[slug],
            "raw_png_index": v["raw_index"],
            "orientation": v["orientation"],
        },
    }
    ns.write_json(meta_path, meta)
    ns.ifb.write_screen_mask(frame_path, meta["screen_bbox"])
    return {"device_key": key, "status": "created", "frame_size": meta["frame_size"], "screen_bbox": meta["screen_bbox"]}


def add_device(slug: str, out_root: Path, *, force: bool) -> dict[str, Any]:
    dmg = fetch_dmg(slug, force=force)
    pngs = extract_pngs(slug, dmg)
    used: set[str] = set()
    created: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []
    for png in pngs:
        v, why = classify(png, slug)
        if v is None:
            skipped.append({"png": png.name, "reason": why})
            continue
        key = variant_key(slug, v, used)
        created.append(_write_variant(slug, v, key, out_root, force=force))
    return {"slug": slug, "dmg_mb": round(dmg.stat().st_size / 1e6, 1), "variants": created, "skipped": skipped}


def restore_dir(frame_dir: Path, *, force: bool = False) -> bool:
    """Tải lại frame.png + screen_mask.png của MỘT khoá theo công thức trong meta.json. True = đã có ảnh."""
    ns = _mods()
    meta_path = frame_dir / "meta.json"
    if not meta_path.is_file():
        return False
    meta = ns.read_json(meta_path)
    ext = meta.get("extraction") or {}
    if ext.get("method") != METHOD:
        return False  # khoá nguồn khác (Figma/tự thả) — không phải việc của script này
    frame_path = frame_dir / "frame.png"
    if frame_path.is_file() and (frame_dir / "screen_mask.png").is_file() and not force:
        return True
    slug, idx = ext.get("slug"), ext.get("raw_png_index")
    if slug not in CATALOG or not isinstance(idx, int):
        raise RuntimeError(f"meta.json thiếu công thức tải (slug/raw_png_index): {meta_path}")
    pngs = {(_raw_index(p) or -1): p for p in extract_pngs(slug, fetch_dmg(slug))}
    src = pngs.get(idx)
    if src is None:
        raise RuntimeError(f"bộ {CATALOG[slug]} không còn ảnh số {idx} — Apple đã đổi file, chạy lại --add {slug} --force")
    from PIL import Image

    with Image.open(src) as im:
        if list(im.size) != list(meta.get("frame_size") or []):
            raise RuntimeError(
                f"kích thước ảnh {im.size} khác meta {meta.get('frame_size')} — Apple đã đổi file, chạy lại --add {slug} --force"
            )
    shutil.copy2(src, frame_path)
    ns.ifb.write_screen_mask(frame_path, meta.get("screen_bbox"))
    return True


def restore_all(out_root: Path, only_key: str | None = None) -> dict[str, Any]:
    restored: list[str] = []
    errors: list[dict[str, str]] = []
    for meta in sorted(out_root.glob("*/meta.json")):
        d = meta.parent
        if only_key and d.name != only_key:
            continue
        had = (d / "frame.png").is_file() and (d / "screen_mask.png").is_file()
        try:
            ok = restore_dir(d)
            if ok and not had:
                restored.append(d.name)
        except Exception as exc:  # noqa: BLE001
            errors.append({"device_key": d.name, "error": str(exc)})
    return {"restored": restored, "errors": errors}


def discover() -> list[str]:
    html = urllib.request.urlopen(urllib.request.Request(PAGE_URL, headers=UA), timeout=40).read().decode("utf-8", "replace")
    return sorted(set(re.findall(r"https?://[^\s\"'<>]*Bezel[^\s\"'<>]*\.dmg", html)))


# ---------------------------------------------------------------- CLI

def _parse() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Tải bezel chính thức của Apple khi cần (ảnh gitignored, meta.json commit).")
    p.add_argument("--product", help="mã sản phẩm (hoặc đặt PROJECT_CODE)")
    p.add_argument("--add", action="append", default=[], metavar="SLUG", help="khai khung cho thiết bị (xem --list)")
    p.add_argument("--family", action="append", default=[], choices=sorted(FAMILIES), help="khai cả họ thiết bị")
    p.add_argument("--restore", action="store_true", help="tải lại ảnh khung thiếu theo meta.json đã có")
    p.add_argument("--key", help="chỉ restore khoá này")
    p.add_argument("--list", action="store_true", help="liệt kê danh mục + trạng thái cache")
    p.add_argument("--discover", action="store_true", help="đọc trang Apple, in link .dmg đang có để so với CATALOG")
    p.add_argument("--force", action="store_true")
    return p.parse_args()


def main() -> int:
    args = _parse()
    if args.discover:
        links = discover()
        known = {dmg_url(n).lower() for n in CATALOG.values()}
        live = {urllib.parse.quote(l, safe=":/-").lower() for l in links}
        for l in links:
            print(l)
        missing = [n for n in CATALOG.values() if dmg_url(n).lower() not in {urllib.parse.quote(x, safe=":/-").lower() for x in links}]
        print(f"\n{len(links)} link trên trang Apple; trong CATALOG nhưng không còn trên trang: {missing or 'không'}")
        _ = (known, live)
        return 0
    code = args.product or os.environ.get("PROJECT_CODE")
    if not code:
        print("Thiếu sản phẩm: truyền --product <MÃ> hoặc PROJECT_CODE=<MÃ> (đang bật strict_product_scope).", file=sys.stderr)
        return 2
    os.environ["PROJECT_CODE"] = code
    ns = _mods()
    ns.configure_stdout()
    out_root = ns.product.product_info_dir(code=code) / "device-frames"
    if args.list:
        for slug, name in CATALOG.items():
            dmg = cache_root() / slug / name
            declared = sum(
                1
                for m in out_root.glob("*/meta.json")
                if (ns.read_json(m).get("extraction") or {}).get("slug") == slug
            )
            print(f"{slug:28s} dmg={'có' if dmg.is_file() else 'chưa':4s} khoá đã khai cho {code}: {declared}")
        return 0
    slugs = list(dict.fromkeys([*args.add, *[s for f in args.family for s in FAMILIES[f]]]))
    bad = [s for s in slugs if s not in CATALOG]
    if bad:
        print(f"Không có trong danh mục: {bad}. Dùng --list.", file=sys.stderr)
        return 2
    rc = 0
    if slugs:
        results, errors = [], []
        for slug in slugs:
            try:
                results.append(add_device(slug, out_root, force=args.force))
            except Exception as exc:  # noqa: BLE001
                errors.append({"slug": slug, "error": str(exc)})
        ns.print_json({"product": code, "results": results, "errors": errors})
        rc = 1 if errors else 0
    if args.restore or args.key:
        res = restore_all(out_root, args.key)
        ns.print_json({"product": code, **res})
        rc = rc or (1 if res["errors"] else 0)
    if not (slugs or args.restore or args.key):
        print("Không có việc gì: dùng --add/--family/--restore/--list/--discover.", file=sys.stderr)
        return 2
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
