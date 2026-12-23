#!/usr/bin/env python3
"""In lời thoại (whisper) + chữ OCR rút gọn của các video đã trích: python show_manifest.py <sha16> [<sha16> ...]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import RAW  # noqa: E402

EX = RAW.parent / "extract"

for sha in sys.argv[1:]:
    mp = EX / sha / "manifest.json"
    if not mp.exists():
        print("==", sha, "chưa có")
        continue
    m = json.loads(mp.read_text(encoding="utf-8"))
    t = m["transcript"]
    print(f"== {sha} dur={m['duration_sec']:.1f}s frames={m['n_frames']} fps={m['fps']} lang={t['language']} p={t['language_probability']:.2f}")
    print(" ".join(s["text"] for s in t["segments"]))
    ocr = []
    for f in m["frames"]:
        x = f["ocr_text"].strip()
        if len(x) >= 6:
            ocr.append(f"[{f['t_sec']:.0f}s] {x[:110]}")
    print("OCR:", " || ".join(ocr[:14]))
