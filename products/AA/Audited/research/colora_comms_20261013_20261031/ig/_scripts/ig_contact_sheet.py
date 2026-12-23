#!/usr/bin/env python3
"""Ghép bảng khung hình có mốc giây từ video IG để MỞ XEM (Read) — gồm khung đầu (~0,3 s) và khung cuối.

Dùng:  python ig_contact_sheet.py <thư_mục_bài> [--step 2] [--cols 4] [--tile 270]
Ghi:   sheet_1.jpg, sheet_2.jpg ... và first_last.jpg trong thư mục bài.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
FFMPEG = REPO / "tools/bin/ffmpeg.exe"
FFPROBE = REPO / "tools/bin/ffprobe.exe"


def duration(mp4: Path) -> float:
    r = subprocess.run([str(FFPROBE), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def grab(mp4: Path, t: float, out: Path, width: int) -> bool:
    r = subprocess.run([str(FFMPEG), "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                        "-vf", f"scale={width}:-2", "-q:v", "3", str(out)], capture_output=True, text=True)
    return out.exists() and out.stat().st_size > 0


def font(size: int):
    for name in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            continue
    return ImageFont.load_default()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("post_dir")
    ap.add_argument("--step", type=float, default=2.0)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=3)
    ap.add_argument("--tile", type=int, default=270)
    args = ap.parse_args()
    pdir = Path(args.post_dir).resolve()
    mp4 = next(pdir.glob("*.mp4"))
    dur = duration(mp4)
    times = [0.3]
    t = args.step
    while t < dur - 0.4:
        times.append(round(t, 2))
        t += args.step
    times.append(round(max(dur - 0.15, 0.3), 2))
    tmp = pdir / "_tiles"
    tmp.mkdir(exist_ok=True)
    tiles = []
    for i, t in enumerate(times):
        f = tmp / f"t_{i:03d}.jpg"
        if grab(mp4, t, f, args.tile):
            tiles.append((t, Image.open(f).convert("RGB")))
    per = args.cols * args.rows
    fnt = font(20)
    for si in range(0, len(tiles), per):
        chunk = tiles[si:si + per]
        w, h = chunk[0][1].size
        rows = (len(chunk) + args.cols - 1) // args.cols
        sheet = Image.new("RGB", (args.cols * w, rows * (h + 26)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for k, (t, im) in enumerate(chunk):
            x, y = (k % args.cols) * w, (k // args.cols) * (h + 26)
            sheet.paste(im, (x, y + 26))
            d.text((x + 6, y + 2), f"t={t:.1f}s", fill=(255, 255, 0), font=fnt)
        out = pdir / f"sheet_{si // per + 1}.jpg"
        sheet.save(out, quality=88)
        print(out)
    # khung đầu + cuối lớn hơn
    big0, big1 = tmp / "first.jpg", tmp / "last.jpg"
    if grab(mp4, 0.3, big0, 540) and grab(mp4, max(dur - 0.15, 0.3), big1, 540):
        a, b = Image.open(big0).convert("RGB"), Image.open(big1).convert("RGB")
        fl = Image.new("RGB", (a.width + b.width + 10, max(a.height, b.height) + 28), (20, 20, 20))
        dd = ImageDraw.Draw(fl)
        dd.text((6, 2), "FIRST t=0.3s", fill=(255, 255, 0), font=fnt)
        dd.text((a.width + 16, 2), f"LAST t={max(dur - 0.15, 0.3):.1f}s", fill=(255, 255, 0), font=fnt)
        fl.paste(a, (0, 28))
        fl.paste(b, (a.width + 10, 28))
        out = pdir / "first_last.jpg"
        fl.save(out, quality=90)
        print(out)
    print(f"duration={dur:.2f}s tiles={len(tiles)}")


if __name__ == "__main__":
    main()
