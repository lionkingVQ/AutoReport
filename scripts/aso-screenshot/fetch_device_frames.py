from __future__ import annotations

import argparse
import plistlib
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import urllib.request
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

from aso_utils import configure_stdout, print_json, repo_root, write_json

import sys as _sys_pi
from pathlib import Path as _Path_pi
_sys_pi.path.insert(0, str(_Path_pi(__file__).resolve().parents[1]))
from product import product_info_dir  # noqa: E402


PNG_SIG = b"\x89PNG\r\n\x1a\n"
APPLE_IPHONE_17_BEZEL_URL = "https://devimages-cdn.apple.com/design/resources/download/Bezel-iPhone-17.dmg"


@dataclass(frozen=True)
class DeviceFrameSource:
    key: str
    store: str
    device: str
    device_name: str
    source_url: str
    source_file: str
    target_frame_size: tuple[int, int]
    target_screen_size: tuple[int, int]
    preferred_raw_png_index: int | None = None


DEVICE_SOURCES: dict[str, DeviceFrameSource] = {
    "apple_iphone69": DeviceFrameSource(
        key="apple_iphone69",
        store="apple",
        device="iphone69",
        device_name="iPhone 17 Pro Max Portrait",
        source_url=APPLE_IPHONE_17_BEZEL_URL,
        source_file="Bezel-iPhone-17.dmg",
        target_frame_size=(1470, 3000),
        target_screen_size=(1320, 2868),
        preferred_raw_png_index=4,
    )
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch official device frame assets for designer-aso.")
    parser.add_argument(
        "--device",
        action="append",
        choices=[*sorted(DEVICE_SOURCES), "all"],
        default=None,
        help="Device key to fetch. Defaults to every declared device.",
    )
    parser.add_argument(
        "--out-root",
        type=Path,
        default=product_info_dir("device-frames"),
        help="Output root for device-frames/<key>/",
    )
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=Path("tmp/device-frame-fetch"),
        help="Local download/extract cache. This is safe to delete.",
    )
    parser.add_argument("--force", action="store_true", help="Re-download/re-extract and overwrite frame.png/meta.json.")
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (repo_root() / path).resolve()


def download_file(url: str, dest: Path, *, force: bool) -> None:
    if dest.is_file() and dest.stat().st_size > 0 and not force:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    tmp.unlink(missing_ok=True)
    with urllib.request.urlopen(url, timeout=90) as response:
        status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(f"download failed: HTTP {status} for {url}")
        tmp.write_bytes(response.read())
    if tmp.stat().st_size == 0:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"download failed: empty response for {url}")
    tmp.replace(dest)


def parse_hfs_chunks(dmg_bytes: bytes) -> list[tuple[int, int, int, int]]:
    start = dmg_bytes.find(b"<?xml")
    end = dmg_bytes.rfind(b"</plist>") + len(b"</plist>")
    if start < 0 or end < len(b"</plist>"):
        raise RuntimeError("DMG plist resource fork not found")

    plist = plistlib.loads(dmg_bytes[start:end])
    try:
        hfs = next(
            entry
            for entry in plist["resource-fork"]["blkx"]
            if "Apple_HFS" in entry.get("Name", "")
        )
    except (KeyError, StopIteration) as exc:
        raise RuntimeError("DMG Apple_HFS block map not found") from exc

    block_data = hfs["Data"]
    count = struct.unpack(">I", block_data[200:204])[0]
    chunks: list[tuple[int, int, int, int]] = []
    for index in range(count):
        offset = 204 + index * 40
        chunk_type, _comment, _sector, sector_count, compressed_offset, compressed_length = struct.unpack(
            ">IIQQQQ", block_data[offset : offset + 40]
        )
        chunks.append((chunk_type, int(sector_count), int(compressed_offset), int(compressed_length)))
    return chunks


def save_png_candidate(png_bytes: bytes, index: int, extract_dir: Path) -> Path | None:
    path = extract_dir / f"png_{index:03d}.png"
    path.write_bytes(png_bytes)
    try:
        with Image.open(path) as image:
            image.verify()
    except Exception:
        path.unlink(missing_ok=True)
        return None
    return path


def extract_pngs_from_udif(dmg_path: Path, extract_dir: Path) -> list[Path]:
    extract_dir.mkdir(parents=True, exist_ok=True)
    dmg_bytes = dmg_path.read_bytes()
    chunks = parse_hfs_chunks(dmg_bytes)
    buffer = bytearray()
    active = False
    png_index = 1
    paths: list[Path] = []

    for chunk_type, sector_count, compressed_offset, compressed_length in chunks:
        if chunk_type == 0x80000005:
            payload = zlib.decompress(dmg_bytes[compressed_offset : compressed_offset + compressed_length])
        elif chunk_type == 0x00000001:
            payload = dmg_bytes[compressed_offset : compressed_offset + compressed_length]
        elif chunk_type in (0x00000000, 0x00000002):
            payload = b"\x00" * (sector_count * 512)
        elif chunk_type == 0xFFFFFFFF:
            break
        else:
            raise RuntimeError(f"Unsupported DMG chunk type: {chunk_type:#x}")

        buffer.extend(payload)
        while True:
            if not active:
                sig_index = buffer.find(PNG_SIG)
                if sig_index < 0:
                    if len(buffer) > len(PNG_SIG) - 1:
                        del buffer[: -len(PNG_SIG) + 1]
                    break
                if sig_index:
                    del buffer[:sig_index]
                active = True

            pos = len(PNG_SIG)
            invalid = False
            while True:
                if len(buffer) < pos + 8:
                    break
                length = struct.unpack(">I", buffer[pos : pos + 4])[0]
                chunk_name = bytes(buffer[pos + 4 : pos + 8])
                end = pos + 12 + length
                if length > 200_000_000 or end < pos:
                    invalid = True
                    break
                if len(buffer) < end:
                    break
                pos = end
                if chunk_name == b"IEND":
                    saved = save_png_candidate(bytes(buffer[:pos]), png_index, extract_dir)
                    if saved is not None:
                        paths.append(saved)
                        png_index += 1
                    del buffer[:pos]
                    active = False
                    break

            if invalid:
                del buffer[:1]
                active = False
                continue
            if active:
                break

    if not paths:
        raise RuntimeError("no PNG candidates extracted from DMG")
    return paths


def extract_pngs_with_7zip(dmg_path: Path, extract_dir: Path) -> list[Path]:
    exe = shutil.which("7z") or shutil.which("7zz")
    if exe is None:
        raise RuntimeError("7z/7zz not available")
    extract_dir.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [exe, "x", "-y", f"-o{extract_dir}", str(dmg_path)],
        text=True,
        capture_output=True,
        timeout=180,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"7z extraction failed: {detail}")
    paths = sorted(extract_dir.rglob("*.png"))
    if not paths:
        raise RuntimeError("7z extraction produced no PNG files")
    return paths


def extract_pngs_with_hdiutil(dmg_path: Path, extract_dir: Path) -> list[Path]:
    if sys.platform != "darwin" or shutil.which("hdiutil") is None:
        raise RuntimeError("hdiutil not available")
    extract_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="device-frame-dmg-") as tmp:
        mount = Path(tmp) / "mount"
        mount.mkdir()
        attach = subprocess.run(
            ["hdiutil", "attach", "-nobrowse", "-readonly", "-mountpoint", str(mount), str(dmg_path)],
            text=True,
            capture_output=True,
            timeout=90,
        )
        if attach.returncode != 0:
            raise RuntimeError(f"hdiutil attach failed: {(attach.stderr or attach.stdout).strip()}")
        try:
            copied: list[Path] = []
            for index, src in enumerate(sorted(mount.rglob("*.png")), start=1):
                dest = extract_dir / f"hdiutil_{index:03d}_{src.name}"
                shutil.copy2(src, dest)
                copied.append(dest)
            if not copied:
                raise RuntimeError("hdiutil mount contained no PNG files")
            return copied
        finally:
            subprocess.run(["hdiutil", "detach", str(mount)], text=True, capture_output=True, timeout=30)


def extract_pngs(dmg_path: Path, extract_dir: Path, *, force: bool) -> list[Path]:
    if force and extract_dir.exists():
        shutil.rmtree(extract_dir)
    existing = sorted(extract_dir.glob("*.png"))
    if existing and not force:
        return existing

    errors: list[str] = []
    for extractor in (extract_pngs_from_udif, extract_pngs_with_7zip, extract_pngs_with_hdiutil):
        if extract_dir.exists():
            shutil.rmtree(extract_dir)
        try:
            return extractor(dmg_path, extract_dir)
        except Exception as exc:
            errors.append(f"{extractor.__name__}: {exc}")
    raise RuntimeError("; ".join(errors))


def screen_mask_from_frame(frame: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    alpha = frame.getchannel("A")
    transparent = alpha.point(lambda value: 255 if value < 8 else 0)

    outside_removed = transparent.copy()
    ImageDraw.floodfill(outside_removed, (0, 0), 128, thresh=0)
    screen_mask = outside_removed.point(lambda value: 255 if value == 255 else 0)
    bbox = screen_mask.getbbox()
    if bbox is None:
        raise RuntimeError("transparent screen hole not detected")
    return screen_mask, bbox


def estimate_screen_radius(mask: Image.Image, bbox: tuple[int, int, int, int]) -> dict[str, Any]:
    x0, y0, x1, y1 = bbox
    width = x1 - x0
    height = y1 - y0
    pix = mask.load()
    scan_h = min(height, max(1, width // 2))
    left_offsets: list[int] = []
    right_offsets: list[int] = []

    for dy in range(scan_h):
        y = y0 + dy
        left = None
        right = None
        for x in range(x0, x1):
            if pix[x, y] > 0:
                left = x
                break
        for x in range(x1 - 1, x0 - 1, -1):
            if pix[x, y] > 0:
                right = x
                break
        if left is None or right is None:
            continue
        left_offset = left - x0
        right_offset = x1 - 1 - right
        left_offsets.append(left_offset)
        right_offsets.append(right_offset)
        if left_offset == 0 and right_offset == 0:
            radius_y = dy
            break
    else:
        radius_y = max(max(left_offsets or [0]), max(right_offsets or [0]))

    radius_x = max([*(left_offsets[:8] or left_offsets or [0]), *(right_offsets[:8] or right_offsets or [0])])
    if radius_x <= 0 or radius_y <= 0:
        radius_x = round(width * 0.12)
        radius_y = radius_x

    return {
        "screen_radius_px": int(max(radius_x, radius_y)),
        "screen_radius_x_px": int(radius_x),
        "screen_radius_y_px": int(radius_y),
        "screen_radius_pct": round(radius_x / width * 100, 3),
        "screen_radius_pct_y": round(radius_y / height * 100, 3),
        "screen_radius_css": f"{radius_x / width * 100:.3f}% / {radius_y / height * 100:.3f}%",
    }


def candidate_raw_index(path: Path) -> int | None:
    match = re.search(r"png_(\d+)\.png$", path.name)
    return int(match.group(1)) if match else None


def inspect_candidate(path: Path) -> dict[str, Any]:
    with Image.open(path) as image:
        frame = image.convert("RGBA")
        mask, bbox_xyxy = screen_mask_from_frame(frame)
        x0, y0, x1, y1 = bbox_xyxy
        radius = estimate_screen_radius(mask, bbox_xyxy)
        return {
            "path": path,
            "raw_index": candidate_raw_index(path),
            "frame_size": [frame.width, frame.height],
            "screen_bbox": [x0, y0, x1 - x0, y1 - y0],
            "screen_bbox_xyxy": [x0, y0, x1, y1],
            **radius,
        }


def score_candidate(candidate: dict[str, Any], source: DeviceFrameSource) -> tuple[int, int, int, int]:
    frame_w, frame_h = candidate["frame_size"]
    _screen_x, _screen_y, screen_w, screen_h = candidate["screen_bbox"]
    target_frame_w, target_frame_h = source.target_frame_size
    target_screen_w, target_screen_h = source.target_screen_size
    screen_delta = abs(screen_w - target_screen_w) + abs(screen_h - target_screen_h)
    frame_delta = abs(frame_w - target_frame_w) + abs(frame_h - target_frame_h)
    orientation_penalty = 0 if frame_h >= frame_w else 1_000_000
    raw_index = candidate.get("raw_index")
    preferred_penalty = 0 if raw_index == source.preferred_raw_png_index else abs((raw_index or 999) - (source.preferred_raw_png_index or 0))
    return (orientation_penalty + screen_delta, frame_delta, preferred_penalty, raw_index or 999)


def select_frame(png_paths: list[Path], source: DeviceFrameSource) -> dict[str, Any]:
    inspected: list[dict[str, Any]] = []
    errors: list[str] = []
    for path in png_paths:
        try:
            inspected.append(inspect_candidate(path))
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")
    if not inspected:
        raise RuntimeError("no usable PNG frame candidates; " + "; ".join(errors))

    selected = min(inspected, key=lambda item: score_candidate(item, source))
    _screen_x, _screen_y, screen_w, screen_h = selected["screen_bbox"]
    if (screen_w, screen_h) != source.target_screen_size:
        observed = [
            {
                "name": item["path"].name,
                "frame_size": item["frame_size"],
                "screen_bbox": item["screen_bbox"],
            }
            for item in inspected[:20]
        ]
        raise RuntimeError(
            f"no candidate matched target screen {source.target_screen_size}; observed={observed}"
        )
    return selected


def write_device_frame(source: DeviceFrameSource, out_root: Path, cache_dir: Path, *, force: bool) -> dict[str, Any]:
    out_dir = out_root / source.key
    frame_path = out_dir / "frame.png"
    meta_path = out_dir / "meta.json"

    if frame_path.is_file() and meta_path.is_file() and not force:
        return {
            "device_key": source.key,
            "status": "present",
            "frame_path": str(frame_path.resolve()),
            "meta_path": str(meta_path.resolve()),
        }

    dmg_path = cache_dir / source.source_file
    extract_dir = cache_dir / source.key / "extract"
    download_file(source.source_url, dmg_path, force=force)
    png_paths = extract_pngs(dmg_path, extract_dir, force=force)
    selected = select_frame(png_paths, source)

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(selected["path"], frame_path)

    # MẶT NẠ MÀN HÌNH — suy thẳng từ kênh alpha của chính ảnh bezel, không tải thêm gì.
    # Thiếu file này thì frame_compose không ghép được ảnh app vào ô màn hình: nó rải ảnh
    # phẳng dưới bezel, và nội dung TRÀN QUA GÓC BO (cờ `content_in_corner`) — nhìn ra ngay
    # là ảnh ghép ẩu. Mặt nạ vốn đã được tính lúc chấm ứng viên, chỉ là chưa ai ghi ra đĩa.
    mask_path = out_dir / "screen_mask.png"
    try:
        with Image.open(frame_path) as _img:
            _mask, _ = screen_mask_from_frame(_img.convert("RGBA"))
        # PHẢI ghi hình dạng vào KÊNH ALPHA, không ghi ảnh xám chế độ "L".
        # Bên tiêu thụ (frame_compose._mask_alpha_for_bbox) đọc kênh alpha; ảnh "L" đổi
        # sang RGBA thì alpha bằng 255 khắp nơi → mặt nạ mất sạch, ảnh app phủ kín ô chữ
        # nhật và TRÀN RA NGOÀI góc bo của bezel. Đúng lỗi vừa mắc ngày 23/08.
        _rgba = Image.new("RGBA", _mask.size, (255, 255, 255, 0))
        _rgba.putalpha(_mask.convert("L"))
        _rgba.save(mask_path)
    except Exception as exc:  # pragma: no cover — hỏng mặt nạ không được làm chết cả lượt tải
        print(f"[device-frames] khong dung duoc screen_mask cho {source.key}: {exc}",
              file=sys.stderr)

    meta = {
        "device_key": source.key,
        "store": source.store,
        "device": source.device,
        "device_name": source.device_name,
        "source_url": source.source_url,
        "license": "Apple Product Bezels; use for App Store marketing materials per Apple's Marketing Resources and Identity Guidelines. Asset is downloaded locally and must not be committed.",
        "license_url": "https://developer.apple.com/app-store/marketing/guidelines/",
        "asset_gitignored": True,
        "has_screen_mask": (out_dir / "screen_mask.png").is_file(),
        "frame_size": selected["frame_size"],
        "screen_bbox": selected["screen_bbox"],
        "screen_bbox_xyxy": selected["screen_bbox_xyxy"],
        "screen_radius_px": selected["screen_radius_px"],
        "screen_radius_x_px": selected["screen_radius_x_px"],
        "screen_radius_y_px": selected["screen_radius_y_px"],
        "screen_radius_pct": selected["screen_radius_pct"],
        "screen_radius_pct_y": selected["screen_radius_pct_y"],
        "screen_radius_css": selected["screen_radius_css"],
        "selected_source_png": selected["path"].name,
        "extraction": {
            "source_file": str(dmg_path.resolve()),
            "candidate_count": len(png_paths),
            "method": "dmg_png_scan",
        },
    }
    write_json(meta_path, meta)
    return {
        "device_key": source.key,
        "status": "fetched",
        "frame_path": str(frame_path.resolve()),
        "meta_path": str(meta_path.resolve()),
        "frame_size": meta["frame_size"],
        "screen_bbox": meta["screen_bbox"],
        "screen_radius_css": meta["screen_radius_css"],
        "selected_source_png": meta["selected_source_png"],
    }


def requested_devices(values: list[str] | None) -> list[str]:
    if not values or "all" in values:
        return sorted(DEVICE_SOURCES)
    return sorted(set(values))


def main() -> int:
    configure_stdout()
    args = parse_args()
    out_root = resolve_repo_path(args.out_root)
    cache_dir = resolve_repo_path(args.cache_dir)
    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    for key in requested_devices(args.device):
        try:
            results.append(write_device_frame(DEVICE_SOURCES[key], out_root, cache_dir, force=args.force))
        except Exception as exc:
            errors.append({"device_key": key, "error": str(exc)})

    print_json({"results": results, "errors": errors})
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
