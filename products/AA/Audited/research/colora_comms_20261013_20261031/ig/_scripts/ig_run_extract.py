#!/usr/bin/env python3
"""Chạy scripts/meta_ads_creative_extract.py tuần tự cho các video IG đã tải (khung hình 1 fps + OCR + lời thoại).

Thứ tự: bài trong cửa sổ trước, bài neo sau. Mỗi video ghi manifest.json vào chính thư mục bài.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
MEDIA_DIR = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig"
RESULTS = json.loads((MEDIA_DIR / "_raw" / "fetch_results.json").read_text(encoding="utf-8"))
SCRIPT = REPO / "scripts/meta_ads_creative_extract.py"

order = sorted(RESULTS, key=lambda r: (0 if r["role"] == "in_window" else 1, r["user"], r["date"]))
env = dict(os.environ, PYTHONIOENCODING="utf-8", PROJECT_CODE="AA")
for r in order:
    if not r.get("video_ok"):
        continue
    pdir = REPO / r["dir"]
    mp4 = pdir / f"{r['date']}_{r['code']}.mp4"
    if (pdir / "manifest.json").exists():
        print("đã có manifest:", r["code"])
        continue
    t0 = time.time()
    p = subprocess.run([sys.executable, str(SCRIPT), "--video", str(mp4), "--market", "US", "--out", str(pdir)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=1200)
    print(f"{r['user']} {r['date']} {r['code']} rc={p.returncode} {time.time()-t0:.0f}s", flush=True)
    if p.returncode != 0:
        print("   stderr:", (p.stderr or "")[-500:], flush=True)
