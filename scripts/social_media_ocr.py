#!/usr/bin/env python3
"""Đọc CHỮ NẰM TRONG ẢNH (và trong khung hình video) của bài social đã kéo về.

Nhiều bài đăng đặt thông điệp chính lên chính tấm ảnh, caption chỉ là câu đưa đẩy
— chỉ đọc caption sẽ hiểu sai bài nói gì. Script này chạy OCR trên toàn bộ
ảnh/khung hình trong `media_manifest.csv` do `meta_organic_harvest.py` sinh ra,
theo đúng ngôn ngữ khai cho từng kênh.

Ví dụ:
    python scripts/social_media_ocr.py
    python scripts/social_media_ocr.py --manifest "Raw Data/Social Data/Graph Harvest/media_manifest.csv"
    python scripts/social_media_ocr.py --channel "IG <tên kênh>" --workers 6
    python scripts/social_media_ocr.py --no-video          # bỏ qua bước trích khung hình
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

REPO = Path(__file__).resolve().parent.parent
TESSDATA = REPO / "tools" / "tesseract-langs" / "tessdata"
os.environ.setdefault("TESSDATA_PREFIX", str(TESSDATA))

DEFAULT_MANIFEST = raw_dir("Social Data", "Graph Harvest", "media_manifest.csv", code=PROJECT)
FRAME_POSITIONS = (0.08, 0.32, 0.58, 0.85)
CJK_LANGS = ("jpn", "chi_tra", "chi_sim", "kor")

_lock = threading.Lock()
_done = 0


def configure_console() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def resolve_binary(name: str, nested: bool = False) -> Path | None:
    suffix = ".exe" if sys.platform == "win32" else ""
    candidates = [REPO / "tools" / "bin" / f"{name}{suffix}"]
    if nested:
        candidates.insert(0, REPO / "tools" / "bin" / name / f"{name}{suffix}")
    for cand in candidates:
        if cand.is_file():
            return cand
    import shutil
    found = shutil.which(name)
    return Path(found) if found else None


def clean_text(text: str, lang: str) -> str:
    text = text.replace("​", " ")
    lines = [re.sub(r"[ \t]{2,}", " ", ln).strip() for ln in text.splitlines()]
    lines = [ln for ln in lines if ln]
    out = " / ".join(lines)
    if any(l in lang for l in CJK_LANGS):
        # tesseract chèn 1 dấu cách giữa mỗi ký tự CJK -> gộp lại
        out = re.sub(r"(?<=[぀-ヿ㐀-鿿])\s+(?=[぀-ヿ㐀-鿿])", "", out)
    return re.sub(r"\s{2,}", " ", out).strip()


def ocr_image(path: Path, lang: str) -> str:
    import pytesseract
    from PIL import Image, ImageOps

    try:
        with Image.open(path) as src:
            img = src.convert("RGB")
            if max(img.size) > 2000:
                ratio = 2000 / max(img.size)
                img = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.LANCZOS)
            elif max(img.size) < 1100:
                img = img.resize((img.width * 2, img.height * 2), Image.LANCZOS)
            prepped = ImageOps.autocontrast(ImageOps.grayscale(img))
        best = ""
        for psm in (3, 11):
            raw = pytesseract.image_to_string(prepped, lang=lang, config=f"--psm {psm}")
            cand = clean_text(raw, lang)
            if len(cand) > len(best):
                best = cand
            if len(best) > 40:
                break
        return best
    except Exception as exc:
        return f"[OCR_ERROR] {exc}"[:200]


def video_frames(video: Path, ffmpeg: Path, ffprobe: Path, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(out_dir.glob(f"{video.stem}_f*.jpg"))
    if existing:
        return existing
    try:
        probe = subprocess.run(
            [str(ffprobe), "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(video)],
            capture_output=True, text=True, timeout=120)
        duration = float((probe.stdout or "0").strip() or 0)
    except Exception:
        duration = 0.0
    if duration <= 0:
        duration = 10.0
    frames: list[Path] = []
    for i, pos in enumerate(FRAME_POSITIONS):
        dest = out_dir / f"{video.stem}_f{i}.jpg"
        try:
            subprocess.run(
                [str(ffmpeg), "-y", "-loglevel", "error", "-ss", f"{duration * pos:.2f}",
                 "-i", str(video), "-frames:v", "1", "-q:v", "3", str(dest)],
                capture_output=True, timeout=180)
            if dest.is_file() and dest.stat().st_size > 0:
                frames.append(dest)
        except Exception:
            continue
    return frames


def main() -> int:
    configure_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    ap.add_argument("--channel", default="", help="lọc theo tên kênh (khớp một phần)")
    ap.add_argument("--workers", type=int, default=max(2, (os.cpu_count() or 4) - 2))
    ap.add_argument("--no-video", action="store_true", help="bỏ qua trích khung hình video")
    ap.add_argument("--limit", type=int, default=0, help="chỉ xử lý N asset đầu (để thử)")
    args = ap.parse_args()

    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = REPO / manifest_path
    if not manifest_path.is_file():
        print(f"Không thấy manifest: {manifest_path}", file=sys.stderr)
        return 2

    ffmpeg = resolve_binary("ffmpeg")
    ffprobe = resolve_binary("ffprobe")
    tesseract = resolve_binary("tesseract", nested=True)
    if tesseract is None:
        print("Thiếu tesseract; chạy python setup.py", file=sys.stderr)
        return 2
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = str(tesseract)

    rows = list(csv.DictReader(manifest_path.open(encoding="utf-8-sig")))
    if args.channel:
        rows = [r for r in rows if args.channel.lower() in r["channel"].lower()]
    if args.limit:
        rows = rows[: args.limit]

    frames_root = manifest_path.parent.parent / "_media_cache" / "_frames"
    tasks: list[dict] = []
    videos: list[tuple[dict, Path]] = []
    for row in rows:
        path = REPO / row["path"] if not Path(row["path"]).is_absolute() else Path(row["path"])
        if not path.is_file():
            continue
        if row["kind"] == "image":
            tasks.append({**row, "file": path, "source_kind": "image", "frame_idx": ""})
        elif not args.no_video and ffmpeg and ffprobe:
            videos.append((row, path))

    if videos:
        sys.stderr.write(f"Trích khung hình {len(videos)} video…\n")

        def grab(item):
            row, path = item
            return row, video_frames(path, ffmpeg, ffprobe,
                                     frames_root / Path(row["path"]).parent.name)

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for row, frames in pool.map(grab, videos):
                for i, frame in enumerate(frames):
                    tasks.append({**row, "file": frame, "source_kind": "video_frame",
                                  "frame_idx": str(i)})

    total = len(tasks)
    results: list[dict] = []

    def work(task):
        global _done
        text = ocr_image(task["file"], task["ocr_lang"] or "eng")
        with _lock:
            _done += 1
            if _done % 250 == 0:
                sys.stderr.write(f"  OCR {_done}/{total}\n")
                sys.stderr.flush()
        return {
            "channel": task["channel"],
            "channel_id": task["channel_id"],
            "market": task["market"],
            "post_id": task["post_id"],
            "created_time": task["created_time"],
            "quarter": task["quarter"],
            "asset_kind": task["source_kind"],
            "frame_idx": task["frame_idx"],
            "asset_path": task["path"],
            "ocr_text": text,
        }

    sys.stderr.write(f"OCR {total} ảnh/khung hình, {args.workers} luồng…\n")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(work, tasks))

    out_dir = manifest_path.parent
    per_asset = out_dir / "ocr_per_asset.csv"
    with per_asset.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=[
            "channel", "channel_id", "market", "post_id", "created_time", "quarter",
            "asset_kind", "frame_idx", "asset_path", "ocr_text"])
        writer.writeheader()
        writer.writerows(results)

    per_post: dict[str, dict] = {}
    for r in results:
        acc = per_post.setdefault(r["post_id"], {
            "channel": r["channel"], "channel_id": r["channel_id"], "market": r["market"],
            "post_id": r["post_id"], "created_time": r["created_time"], "quarter": r["quarter"],
            "n_assets_ocr": 0, "_chunks": [],
        })
        acc["n_assets_ocr"] += 1
        txt = r["ocr_text"]
        if txt and not txt.startswith("[OCR_ERROR]") and txt not in acc["_chunks"]:
            acc["_chunks"].append(txt)

    post_rows = []
    for acc in per_post.values():
        chunks = acc.pop("_chunks")
        acc["ocr_text"] = " || ".join(chunks)
        post_rows.append(acc)
    post_rows.sort(key=lambda r: r["created_time"])

    per_post_csv = out_dir / "ocr_per_post.csv"
    with per_post_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=[
            "channel", "channel_id", "market", "post_id", "created_time",
            "quarter", "n_assets_ocr", "ocr_text"])
        writer.writeheader()
        writer.writerows(post_rows)

    empty = sum(1 for r in post_rows if not r["ocr_text"])
    errors = sum(1 for r in results if r["ocr_text"].startswith("[OCR_ERROR]"))
    sys.stderr.write(
        f"Xong: {len(results)} asset -> {len(post_rows)} bài | rỗng {empty} | lỗi {errors}\n"
        f"  {per_asset}\n  {per_post_csv}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
