#!/usr/bin/env python3
"""Ghép bảng khung hình có mốc giây cho từng video duy nhất (để MỞ XEM bằng công cụ Read).

Với mỗi sha: khung ~0,3 s (ffmpeg), khung 1..N giây (từ bước trích 1 fps), khung cuối (ffmpeg -sseof).
  <sha>_hook.jpg : khung 0,3 s + giây 1..11 (mở đầu, 12 ô)
  <sha>_full.jpg : mỗi ~3 giây tới hết video + khung cuối
Ghi vào products/AA/scratchpad/colora-comms-20261103/media/ads_meta/sheets/ (ngoài git).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(12):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
FFMPEG = str(ROOT / "tools" / "bin" / ("ffmpeg.exe" if sys.platform == "win32" else "ffmpeg"))
TW, TH = 216, 384


def font(sz=18):
    for f in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except Exception:
            pass
    return ImageFont.load_default()


def grab(video: Path, dest: Path, ss: float | None = None, sseof: float | None = None):
    cmd = [FFMPEG, "-y", "-loglevel", "error"]
    if ss is not None:
        cmd += ["-ss", f"{ss}"]
    if sseof is not None:
        cmd += ["-sseof", f"{sseof}"]
    cmd += ["-i", str(video), "-frames:v", "1", "-q:v", "3", str(dest)]
    subprocess.run(cmd, capture_output=True)
    return dest.exists()


def sheet(items, dest: Path, cols=6, title=""):
    rows = (len(items) + cols - 1) // cols
    W, H = cols * TW, rows * (TH + 24) + (26 if title else 0)
    img = Image.new("RGB", (W, H), (24, 24, 24))
    dr = ImageDraw.Draw(img)
    f = font(17)
    y0 = 0
    if title:
        dr.text((6, 4), title, fill=(255, 255, 255), font=f)
        y0 = 26
    for i, (label, path) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = c * TW, y0 + r * (TH + 24)
        try:
            im = Image.open(path).convert("RGB")
            im.thumbnail((TW, TH))
            img.paste(im, (x + (TW - im.width) // 2, y + 22))
        except Exception:
            pass
        dr.text((x + 6, y + 2), label, fill=(255, 220, 0), font=f)
    img.save(dest, quality=82)


def main():
    only = set(sys.argv[1:])
    manifest = json.loads((MEDIA / "download_manifest_all_page.json").read_text(encoding="utf-8"))
    uniq: dict[str, dict] = {}
    for row in manifest:
        for f in row["files"]:
            if f.get("kind") in ("video", "card_video") and "sha16" in f:
                u = uniq.setdefault(f["sha16"], {"path": f["path"], "dur": f.get("duration_s"), "ads": []})
                u["ads"].append(row["ad_id"])
    out = MEDIA / "sheets"
    out.mkdir(parents=True, exist_ok=True)
    tmp = MEDIA / "sheets" / "_tmp"
    tmp.mkdir(exist_ok=True)
    for sha, u in uniq.items():
        if only and sha not in only:
            continue
        ex_dir = MEDIA / "extract" / sha
        mf_path = ex_dir / "manifest.json"
        if not mf_path.exists():
            print("chưa có khung hình:", sha)
            continue
        mf = json.loads(mf_path.read_text(encoding="utf-8"))
        frs = mf["frames"]
        fps = float(mf.get("fps") or 1)

        def at(t):
            b = min(frs, key=lambda f: abs(f["t_sec"] - t))
            return ex_dir / b["file"], b["t_sec"]

        video = ROOT / u["path"]
        dur = float(u["dur"] or mf.get("duration_sec") or len(frs))
        first = tmp / f"{sha}_first.jpg"
        last = tmp / f"{sha}_last.jpg"
        grab(video, first, ss=0.3)
        grab(video, last, sseof=-0.3)
        step_hook = 1 if fps >= 1 else 2
        hook = [("0.3s", first)]
        for t in range(step_hook, 12, step_hook):
            pth, tt = at(t)
            hook.append((f"{tt:.0f}s", pth))
        title = f"{sha} dur={dur:.1f}s ads={','.join(u['ads'][:3])}{'...' if len(u['ads']) > 3 else ''}"
        sheet(hook, out / f"{sha}_hook.jpg", cols=6, title=title)
        step_full = 3 if fps >= 1 else 4
        full = []
        t = 0
        while t < dur - 1:
            pth, tt = at(t)
            full.append((f"{tt:.0f}s", pth))
            t += step_full
        full.append((f"end {dur:.0f}s", last))
        sheet(full, out / f"{sha}_full.jpg", cols=6, title=title)
        print("ok", sha, len(frs), "khung")


if __name__ == "__main__":
    main()
