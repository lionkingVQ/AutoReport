#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): tìm trong 26 video khung có MÀN HÌNH CHỦ của app Colora (thư viện 'Free pages / Most colored this week / Books')
bằng so khớp mẫu (OpenCV) với khung mẫu lấy từ video EN-B ở ~47,7 s, rồi cắt + phóng to vùng màn hình để ĐỌC chữ trên màn hình.

Chỉ ĐỌC mp4 của agent thu thập. Ghi ra media/ads_meta/verify/home/ (ngoài git) và verify/home_screen_hits.csv.
"""
from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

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
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
OUT = MEDIA / "verify" / "home"
OUT.mkdir(parents=True, exist_ok=True)
FPS = 2


def frames(mp4: Path, sha: str):
    d = OUT / sha
    d.mkdir(exist_ok=True)
    if not list(d.glob("f_*.jpg")):
        subprocess.run([FF, "-y", "-v", "error", "-i", str(mp4), "-vf", f"fps={FPS}", "-q:v", "3", str(d / "f_%04d.jpg")], check=True)
    return sorted(d.glob("f_*.jpg"))


def main():
    tmpl_src = MEDIA / "verify" / "frames" / "enb_47_6_full.png"
    t = cv2.imread(str(tmpl_src), cv2.IMREAD_GRAYSCALE)
    h, w = t.shape
    # vùng thân màn hình app (bỏ phụ đề ở dưới và viền trên)
    y0, y1, x0, x1 = int(h * 0.22), int(h * 0.52), int(w * 0.12), int(w * 0.88)
    tm = t[y0:y1, x0:x1].astype(np.float32)
    rows = list(csv.DictReader(open(CH / "creative_groups.csv", encoding="utf-8-sig")))
    res = []
    for r in rows:
        sha = r["sha16"]
        ids = r["ad_ids"].split()
        cand = [MEDIA / "mp4" / f"{i}.mp4" for i in ids] + [MEDIA / "mp4" / f"{i}_card1.mp4" for i in ids]
        mp4 = next((c for c in cand if c.exists()), None)
        if not mp4:
            continue
        fs = frames(mp4, sha)
        best = (-1.0, None)
        hits = []
        for i, f in enumerate(fs):
            g = cv2.imread(str(f), cv2.IMREAD_GRAYSCALE)
            if g is None or g.shape != t.shape:
                continue
            gm = g[y0:y1, x0:x1].astype(np.float32)
            c = float(cv2.matchTemplate(gm, tm, cv2.TM_CCOEFF_NORMED)[0][0])
            if c > best[0]:
                best = (c, i)
            if c > 0.75:
                hits.append((round((i) / FPS, 1), round(c, 3)))
        res.append({"sha16": sha, "creative": r["creative"], "best_corr": round(best[0], 3), "best_t_s": (best[1] / FPS if best[1] is not None else None),
                    "hits_t_corr": ";".join(f"{a}:{b}" for a, b in hits[:12])})
        print(sha, r["creative"], "best", round(best[0], 3), "t=", (best[1] / FPS if best[1] is not None else None), "hits", hits[:8], flush=True)
        if best[1] is not None and best[0] > 0.6:
            im = Image.open(fs[best[1]]).convert("RGB")
            W, H = im.size
            crop = im.crop((int(W * 0.08), int(H * 0.18), int(W * 0.92), int(H * 0.56)))
            crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS)
            crop.save(OUT / f"home_{sha}.jpg", quality=90)
    with open(CH / "verify" / "home_screen_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
        w_ = csv.DictWriter(f, fieldnames=list(res[0].keys()))
        w_.writeheader()
        w_.writerows(res)


if __name__ == "__main__":
    main()
