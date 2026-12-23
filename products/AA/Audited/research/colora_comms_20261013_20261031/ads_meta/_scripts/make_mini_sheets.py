#!/usr/bin/env python3
"""Bảng nhỏ cho các video bản địa hoá: mỗi video một hàng 7 ô (0,3s, 2s, 4s, 6s, 8s, 12s, khung cuối), ghép 3 video/ảnh.
  python make_mini_sheets.py <sha> <sha> ...   -> sheets/mini_<n>.jpg
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sheets as ms  # noqa: E402

MEDIA, ROOT, TW, TH = ms.MEDIA, ms.ROOT, 180, 320


def video_path(sha):
    dm = json.loads((MEDIA / "download_manifest_all_page.json").read_text(encoding="utf-8"))
    for row in dm:
        for f in row["files"]:
            if f.get("sha16") == sha:
                return ROOT / f["path"], f.get("duration_s"), row["ad_id"]
    raise KeyError(sha)


def main():
    shas = sys.argv[1:]
    out = MEDIA / "sheets"
    tmp = out / "_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    f = ms.font(15)
    chunks = [shas[i:i + 3] for i in range(0, len(shas), 3)]
    for n, chunk in enumerate(chunks):
        img = Image.new("RGB", (7 * TW, len(chunk) * (TH + 22)), (24, 24, 24))
        dr = ImageDraw.Draw(img)
        for r, sha in enumerate(chunk):
            vp, dur, aid = video_path(sha)
            times = [0.3, 2, 4, 6, 8, 12]
            cells = []
            for t in times:
                p = tmp / f"{sha}_{t}.jpg"
                ms.grab(vp, p, ss=t)
                cells.append((f"{t}s", p))
            p = tmp / f"{sha}_last.jpg"
            ms.grab(vp, p, sseof=-0.3)
            cells.append(("end", p))
            for c, (lab, p) in enumerate(cells):
                x, y = c * TW, r * (TH + 22)
                try:
                    im = Image.open(p).convert("RGB")
                    im.thumbnail((TW, TH))
                    img.paste(im, (x + (TW - im.width) // 2, y + 20))
                except Exception:
                    pass
                dr.text((x + 4, y + 2), f"{sha[:6]} {aid} {lab}" if c == 0 else lab, fill=(255, 220, 0), font=f)
        dest = out / f"mini_{n}.jpg"
        img.save(dest, quality=80)
        print("ok", dest.name, chunk)


if __name__ == "__main__":
    main()
