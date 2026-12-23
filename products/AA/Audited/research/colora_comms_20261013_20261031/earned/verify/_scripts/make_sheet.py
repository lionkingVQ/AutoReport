#!/usr/bin/env python3
"""Ghep bang khung hinh co moc giay tu thu muc frames (f_001.jpg ...) de Read.
Dung: python -X utf8 -I make_sheet.py <frames_dir> <out_png> [--cols 5] [--w 220] [--step 1] [--fps 1.0]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("frames_dir")
    ap.add_argument("out_png")
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--w", type=int, default=220)
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--fps", type=float, default=1.0)
    a = ap.parse_args()
    files = sorted(Path(a.frames_dir).glob("f_*.jpg"))[:: a.step]
    if not files:
        print("no frames")
        return
    ims = []
    for f in files:
        im = Image.open(f).convert("RGB")
        h = int(im.height * a.w / im.width)
        ims.append((f, im.resize((a.w, h))))
    cell_h = max(i.height for _, i in ims) + 16
    rows = (len(ims) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * (a.w + 4), rows * cell_h), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for n, (f, im) in enumerate(ims):
        r, c = divmod(n, a.cols)
        x, y = c * (a.w + 4), r * cell_h
        sheet.paste(im, (x, y + 14))
        idx = int(f.stem.split("_")[1])
        t = (idx - 1) / a.fps
        d.text((x + 2, y + 1), f"{t:.1f}s", fill=(200, 0, 0))
    sheet.save(a.out_png)
    print("saved", a.out_png, sheet.size, len(ims), "frames")


if __name__ == "__main__":
    main()
