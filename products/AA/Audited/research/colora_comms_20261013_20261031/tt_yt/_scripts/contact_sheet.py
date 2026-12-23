#!/usr/bin/env python3
"""Ghép bảng khung hình có mốc giây từ một video để XEM (Read).

Dùng: python -I -X utf8 contact_sheet.py --video <mp4> --out <thư mục> [--step 3] [--cols 4] [--width 360] [--max 16]
Luôn gồm: khung ~0,3 giây (hook), các khung cách nhau --step giây, và khung cuối (thời lượng - 0,25 giây).
Ghi: <out>/sheet_<tên>_<n>.jpg (mỗi tờ tối đa --max khung) + <out>/frames_<tên>/t_<giây>.jpg.
Không gọi mạng; dùng ffmpeg/ffprobe trong tools/bin của repo.
"""
from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[7]
FFMPEG = REPO / "tools" / "bin" / "ffmpeg.exe"
FFPROBE = REPO / "tools" / "bin" / "ffprobe.exe"


def duration(video: Path) -> float:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def grab(video: Path, t: float, dst: Path) -> bool:
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [str(FFMPEG), "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", "-q:v", "3", str(dst)],
        capture_output=True, text=True,
    )
    return dst.is_file() and dst.stat().st_size > 0


def font(size: int):
    for p in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except Exception:  # noqa: BLE001
            continue
    return ImageFont.load_default()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--step", type=float, default=3.0)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--width", type=int, default=360)
    ap.add_argument("--max", type=int, default=16)
    a = ap.parse_args()
    name = a.video.stem
    dur = duration(a.video)
    times = [0.3]
    t = a.step
    while t < dur - 0.6:
        times.append(round(t, 2))
        t += a.step
    times.append(round(max(dur - 0.25, 0.4), 2))
    frames_dir = a.out / f"frames_{name}"
    items = []
    for t in times:
        dst = frames_dir / f"t_{t:06.2f}.jpg"
        if grab(a.video, t, dst):
            items.append((t, dst))
    if not items:
        print("không trích được khung nào", file=sys.stderr)
        return 1
    # kích thước ô theo khung đầu
    with Image.open(items[0][1]) as im0:
        w0, h0 = im0.size
    cw = a.width
    ch = int(h0 * cw / w0)
    f = font(max(14, cw // 18))
    sheets = []
    for si in range(0, len(items), a.max):
        chunk = items[si: si + a.max]
        cols = min(a.cols, len(chunk))
        rows = math.ceil(len(chunk) / cols)
        sheet = Image.new("RGB", (cols * cw, rows * ch), (255, 255, 255))
        d = ImageDraw.Draw(sheet)
        for i, (t, p) in enumerate(chunk):
            with Image.open(p) as im:
                im = im.convert("RGB").resize((cw, ch))
            x, y = (i % cols) * cw, (i // cols) * ch
            sheet.paste(im, (x, y))
            label = f"{t:.1f}s"
            d.rectangle([x, y, x + len(label) * (cw // 18) + 10, y + cw // 14 + 4], fill=(0, 0, 0))
            d.text((x + 4, y + 2), label, fill=(255, 255, 0), font=f)
        out = a.out / f"sheet_{name}_{si // a.max + 1}.jpg"
        sheet.save(out, quality=85)
        sheets.append(out)
        print(out)
    print(f"duration={dur:.2f}s frames={len(items)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
