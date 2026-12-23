#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): OCR (Tesseract eng, phóng 2x) toàn bộ khung 2 fps của 26 video để quét từ khoá
(giá/ưu đãi, mùa lễ, tên Didi/Ohuhu, ...). Khung đã được find_home_screen.py trích sẵn ở media/ads_meta/verify/home/<sha16>/f_*.jpg.
Ghi verify/ocr_all.json (sha16 -> [[giây, văn bản]]) và verify/ocr_keyword_hits.csv.
OCR chỉ là lớp phụ để TÌM ứng viên; mọi phát hiện đều được mở xem lại bằng mắt.
"""
from __future__ import annotations

import csv
import json
import os
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
TESS = str(ROOT / "tools" / "bin" / "tesseract" / "tesseract.exe")
ENV = dict(os.environ, TESSDATA_PREFIX=str(ROOT / "tools" / "bin" / "tesseract" / "tessdata"))
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
HOME = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "home"
TMP = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "_ocrtmp"
FPS = 2

KEYS = [
    "didi", "ohuhu", "plums", "spooky", "halloween", "trick or treat", "pumpkin", "wreath", "autumn", "fall ", "christmas", "xmas", "holiday",
    "free", "trial", "premium", "subscri", "discount", "% off", "sale", "deal", "offer", "price", "limited", "$", "€", "£", "/month", "/year",
    "gratis", "gratuit", "kostenlos", "prueba", "ücretsiz",
]


def ocr_one(args):
    sha, f = args
    i = int(re.search(r"f_(\d+)", f.name).group(1)) - 1
    TMP.mkdir(exist_ok=True)
    tmp = TMP / f"{sha}_{f.stem}.png"
    try:
        im = Image.open(f).convert("L")
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
        im = ImageOps.autocontrast(im)
        im.save(tmp)
        r = subprocess.run([TESS, str(tmp), "stdout", "-l", "eng", "--psm", "11"], capture_output=True, text=True, env=ENV, encoding="utf-8", errors="replace")
        txt = " | ".join(l.strip() for l in r.stdout.splitlines() if l.strip())
    except Exception as e:  # noqa: BLE001
        txt = f"[lỗi {type(e).__name__}]"
    finally:
        try:
            tmp.unlink()
        except Exception:
            pass
    return sha, i / FPS, txt


def main():
    rows = list(csv.DictReader(open(CH / "creative_groups.csv", encoding="utf-8-sig")))
    jobs = []
    for r in rows:
        d = HOME / r["sha16"]
        for f in sorted(d.glob("f_*.jpg")):
            jobs.append((r["sha16"], f))
    print("khung:", len(jobs), flush=True)
    out: dict[str, list] = {}
    with Pool(4) as p:
        for k, (sha, t, txt) in enumerate(p.imap(ocr_one, jobs, chunksize=8)):
            out.setdefault(sha, []).append([t, txt])
            if k % 200 == 0:
                print(k, flush=True)
    (CH / "verify" / "ocr_all.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    names = {r["sha16"]: r["creative"] for r in rows}
    hits = []
    for sha, lst in out.items():
        for t, txt in sorted(lst):
            low = txt.lower()
            for k in KEYS:
                if k in low:
                    hits.append({"sha16": sha, "creative": names[sha], "t_s": t, "key": k, "text": txt[:300]})
    with open(CH / "verify" / "ocr_keyword_hits.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["sha16", "creative", "t_s", "key", "text"])
        w.writeheader()
        w.writerows(hits)
    print("hits:", len(hits), flush=True)


if __name__ == "__main__":
    main()
