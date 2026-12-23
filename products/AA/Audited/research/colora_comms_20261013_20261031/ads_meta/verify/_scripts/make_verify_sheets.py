#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): tự trích khung hình từ các mp4 đã tải của agent thu thập
(không dùng bảng khung hình của họ) và ghép bảng có mốc giây để MỞ XEM.

Mỗi video duy nhất (theo creative_groups.csv) -> 1 bảng: khung ~0,3 s, các mốc theo tỉ lệ, khung cuối.
Chỉ ĐỌC mp4 của agent thu thập; ghi ra media/ads_meta/verify/ (ngoài git).
"""
from __future__ import annotations

import csv
import subprocess
import sys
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
FF = ROOT / "tools" / "bin" / "ffmpeg.exe"
FP = ROOT / "tools" / "bin" / "ffprobe.exe"
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
OUT = MEDIA / "verify"


def duration(path: Path) -> float:
    r = subprocess.run([str(FP), "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def grab(path: Path, t: float, out: Path):
    subprocess.run([str(FF), "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(path), "-frames:v", "1", "-vf", "scale=240:-2", str(out)],
                   check=True)


def font(sz=15):
    for f in ("arial.ttf", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/segoeui.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except Exception:
            pass
    return ImageFont.load_default()


def build(sha: str, label: str, ids: list[str], mp4: Path):
    d = duration(mp4)
    ts = [0.3, d * 0.06, d * 0.15, d * 0.30, d * 0.50, d * 0.70, d * 0.88, max(d - 0.4, 0.5)]
    ts = [min(t, d - 0.1) for t in ts]
    fr = []
    for i, t in enumerate(ts):
        o = OUT / "frames" / f"{sha}_{i}.jpg"
        grab(mp4, t, o)
        fr.append((t, Image.open(o).convert("RGB")))
    w, h = fr[0][1].size
    cols = 4
    rows = (len(fr) + cols - 1) // cols
    head = 44
    sheet = Image.new("RGB", (cols * w, head + rows * (h + 22)), (24, 24, 24))
    dr = ImageDraw.Draw(sheet)
    dr.text((6, 4), f"{sha}  {label}  dur={d:.1f}s", fill=(255, 255, 255), font=font(15))
    dr.text((6, 24), "ads=" + ",".join(ids)[:150], fill=(200, 200, 200), font=font(12))
    for i, (t, im) in enumerate(fr):
        x = (i % cols) * w
        y = head + (i // cols) * (h + 22)
        dr.text((x + 4, y + 2), f"{t:.1f}s" + (" (cuối)" if i == len(fr) - 1 else ""), fill=(255, 220, 0), font=font(14))
        sheet.paste(im, (x, y + 22))
    out = OUT / "sheets" / f"v_{sha}.jpg"
    sheet.save(out, quality=82)
    return out


def main():
    only = set(sys.argv[1:])
    rows = list(csv.DictReader(open(CH / "creative_groups.csv", encoding="utf-8-sig")))
    for r in rows:
        sha = r["sha16"]
        if only and sha not in only:
            continue
        ids = r["ad_ids"].split()
        cand = [MEDIA / "mp4" / f"{i}.mp4" for i in ids] + [MEDIA / "mp4" / f"{i}_card1.mp4" for i in ids]
        mp4 = next((c for c in cand if c.exists()), None)
        if not mp4:
            print("THIEU mp4", sha, ids)
            continue
        out = build(sha, r["creative"], ids, mp4)
        print(sha, r["creative"], "->", out.name)


if __name__ == "__main__":
    main()
