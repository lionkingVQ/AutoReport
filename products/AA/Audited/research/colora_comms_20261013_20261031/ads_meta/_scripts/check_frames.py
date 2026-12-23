#!/usr/bin/env python3
"""Lấy khung hình tại đúng đoạn lời thoại khớp một mẫu (để xác minh chữ phụ đề trên màn hình), ghép thành một ảnh.
  python check_frames.py <out_name> <sha>=<regex> [<sha>=<regex> ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sheets as ms  # noqa: E402
import make_mini_sheets as mm  # noqa: E402

MEDIA, TW, TH = ms.MEDIA, 216, 384


def main():
    out_name = sys.argv[1]
    pairs = [a.split("=", 1) for a in sys.argv[2:]]
    tmp = MEDIA / "sheets" / "_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    cells = []
    for sha, rx in pairs:
        m = json.loads((MEDIA / "extract" / sha / "manifest.json").read_text(encoding="utf-8"))
        vp, dur, aid = mm.video_path(sha)
        for seg in m["transcript"]["segments"]:
            if re.search(rx, seg["text"], re.I):
                t = (seg["start"] + seg["end"]) / 2
                p = tmp / f"chk_{sha}_{t:.1f}.jpg"
                ms.grab(vp, p, ss=round(t, 2))
                cells.append((f"{sha[:6]} {t:.1f}s {seg['text'][:28]}", p))
                break
        else:
            print("không khớp:", sha, rx)
    f = ms.font(14)
    cols = min(len(cells), 6)
    rows = (len(cells) + cols - 1) // cols
    img = Image.new("RGB", (cols * TW, rows * (TH + 22)), (24, 24, 24))
    dr = ImageDraw.Draw(img)
    for i, (lab, p) in enumerate(cells):
        r, c = divmod(i, cols)
        x, y = c * TW, r * (TH + 22)
        try:
            im = Image.open(p).convert("RGB")
            im.thumbnail((TW, TH))
            img.paste(im, (x + (TW - im.width) // 2, y + 20))
        except Exception:
            pass
        dr.text((x + 3, y + 2), lab, fill=(255, 220, 0), font=f)
    dest = MEDIA / "sheets" / f"{out_name}.jpg"
    img.save(dest, quality=82)
    print("ok", dest)


if __name__ == "__main__":
    main()
