#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): ghép vùng 'thẻ cuối' (trang getcolora.com chụp màn hình) của mỗi video để xem có nút Google Play không.
Lấy khung ~0,25 s trước khi hết video (video stream), cắt vùng logo + nút store + ô email, ghép 26 ô.
"""
from __future__ import annotations

import csv
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
FF = str(ROOT / "tools" / "bin" / "ffmpeg.exe")
FP = str(ROOT / "tools" / "bin" / "ffprobe.exe")
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
OUT = MEDIA / "verify"


def vdur(mp4):
    r = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "default=nw=1:nk=1", str(mp4)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except Exception:
        return None


def main():
    rows = list(csv.DictReader(open(CH / "creative_groups.csv", encoding="utf-8-sig")))
    tiles = []
    for r in rows:
        ids = r["ad_ids"].split()
        cand = [MEDIA / "mp4" / f"{i}.mp4" for i in ids] + [MEDIA / "mp4" / f"{i}_card1.mp4" for i in ids]
        mp4 = next((c for c in cand if c.exists()), None)
        if not mp4:
            continue
        d = vdur(mp4) or 10
        o = OUT / "frames" / f"end_{r['sha16']}.png"
        for off in (0.3, 0.5, 0.8):
            subprocess.run([FF, "-y", "-v", "error", "-ss", f"{max(d - off, 0.1):.2f}", "-i", str(mp4), "-frames:v", "1", str(o)], capture_output=True)
            if o.exists() and o.stat().st_size > 0:
                break
        if not o.exists():
            continue
        im = Image.open(o).convert("RGB")
        W, H = im.size
        crop = im.crop((int(W * 0.10), int(H * 0.47), int(W * 0.90), int(H * 0.72)))
        crop = crop.resize((360, int(360 * crop.height / crop.width)))
        tiles.append((r["creative"][:34], crop))
    cols = 4
    w, h = tiles[0][1].size
    rows_n = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows_n * (h + 18)), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    for i, (lab, im) in enumerate(tiles):
        x, y = (i % cols) * w, (i // cols) * (h + 18)
        dr.text((x + 3, y + 2), lab, fill=(255, 220, 0))
        sheet.paste(im, (x, y + 18))
    sheet.save(OUT / "sheets" / "v_endcards_all.jpg", quality=88)
    print("ok", len(tiles))


if __name__ == "__main__":
    main()
