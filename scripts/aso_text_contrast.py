#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Do tuong phan CHU tren anh cua hang — tim chu bang OCR roi do trong dung o chu.

Vi sao khong dung cach cu: phan cum mau tren ca dai anh se bat nham toc nhan vat, hoa van
hay nen chuyen sac. OCR khoanh dung o chu, nen phep do chi nhin vao pixel cua chu va nen
ngay duoi chu.

Cach lam:
  1. OCR phan tren 45% anh (Tesseract), giu tu co do tin cay >= 60.
  2. Dong TIEU DE = cac tu cao >= 60% chieu cao tu cao nhat. Dong PHU = 25%-60%.
  3. Trong tung o chu: phan hai cum mau; cum NHO hon la net chu, cum LON hon la nen.
  4. Tuong phan = cong thuc WCAG giua hai mau, trung binh co trong so theo dien tich o.
Anh khong doc ra chu nao thi tra ve None — khong bia ra mot con so.
"""
import csv
import json
import os
import sys
from pathlib import Path

import numpy as np
import pytesseract
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TESS = ROOT / "tools" / "bin" / "tesseract" / "tesseract.exe"
if TESS.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESS)
    os.environ.setdefault("TESSDATA_PREFIX", str(TESS.parent / "tessdata"))
TOP = 0.45
MIN_CONF = 60


def lin(c):
    c = np.asarray(c, dtype=np.float64) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def relL(rgb):
    r, g, b = lin(rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag(a, b):
    la, lb = relL(a), relL(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def two_means(px, iters=18):
    lum = px @ np.array([0.299, 0.587, 0.114])
    a = px[lum <= np.percentile(lum, 25)].mean(0)
    b = px[lum >= np.percentile(lum, 75)].mean(0)
    ma = None
    for _ in range(iters):
        da = ((px - a) ** 2).sum(1)
        db = ((px - b) ** 2).sum(1)
        ma = da < db
        if ma.sum() == 0 or (~ma).sum() == 0:
            break
        a, b = px[ma].mean(0), px[~ma].mean(0)
    fa = float(ma.mean())
    return (a, b, fa) if fa <= 0.5 else (b, a, 1 - fa)


def box_contrast(arr, box, pad=1):
    x, y, w, h = box
    H, W = arr.shape[:2]
    x0, y0 = max(0, x - pad), max(0, y - pad)
    x1, y1 = min(W, x + w + pad), min(H, y + h + pad)
    if x1 - x0 < 4 or y1 - y0 < 6:
        return None
    px = arr[y0:y1, x0:x1].reshape(-1, 3)
    ink, bg, frac = two_means(px)
    if frac < 0.02 or frac > 0.5:
        return None
    return wcag(ink, bg), ink, bg, frac, (x1 - x0) * (y1 - y0)


HEAD_Y0, HEAD_Y1, HEAD_X0, HEAD_X1 = 0.03, 0.22, 0.06, 0.94


def headline_geo(im):
    """Do o vung tieu de theo toa do co dinh — dung khi OCR khong doc noi chu.

    Vung nay o moi bo anh cua hang trong bao cao deu chi chua chu tren nen, khong chua tranh.
    """
    x0, x1 = int(im.width * HEAD_X0), int(im.width * HEAD_X1)
    y0, y1 = int(im.height * HEAD_Y0), int(im.height * HEAD_Y1)
    px = np.asarray(im.crop((x0, y0, x1, y1)), dtype=np.float64).reshape(-1, 3)
    ink, bg, frac = two_means(px)
    if frac < 0.01 or frac > 0.45:
        return None
    return round(float(wcag(ink, bg)), 2), ink, bg, round(frac * 100, 2)


def measure(path: Path):
    im = Image.open(path).convert("RGB")
    band = im.crop((0, 0, im.width, max(24, int(im.height * TOP))))
    try:
        d = pytesseract.image_to_data(band, output_type=pytesseract.Output.DICT)
    except Exception:  # noqa: BLE001
        return None
    words = []
    for i, t in enumerate(d["text"]):
        try:
            conf = float(d["conf"][i])
        except (TypeError, ValueError):
            continue
        if not t.strip() or conf < MIN_CONF:
            continue
        words.append((d["left"][i], d["top"][i], d["width"][i], d["height"][i], t.strip()))
    if not words:
        return None
    arr = np.asarray(band, dtype=np.float64)
    hmax = max(w[3] for w in words)
    title = [w for w in words if w[3] >= 0.6 * hmax]
    subs = [w for w in words if 0.25 * hmax <= w[3] < 0.6 * hmax]

    def agg(group):
        num = den = 0.0
        inks, bgs = [], []
        for x, y, w, h, _t in group:
            r = box_contrast(arr, (x, y, w, h))
            if not r:
                continue
            c, ink, bg, _f, area = r
            num += c * area
            den += area
            inks.append(ink)
            bgs.append(bg)
        if den == 0:
            return None
        return (num / den, np.mean(inks, axis=0), np.mean(bgs, axis=0), len(inks))

    # Tieu de that phai LON: cao it nhat 3% chieu cao anh va nam o phan tren.
    big = [w for w in title if w[3] >= 0.030 * im.height and w[1] <= 0.26 * im.height]
    ocr_read_title = len(big) >= 1
    t = agg(big) if ocr_read_title else None
    s = agg(subs)
    geo = headline_geo(im)
    if not t:
        if not geo:
            return None
        return {
            "phep_do": "toa_do_co_dinh",
            "ocr_doc_duoc_tieu_de": False,
            "tuong_phan_tieu_de": geo[0],
            "so_tu_tieu_de": 0,
            "chu_tieu_de": "",
            "mau_chu": "#%02x%02x%02x" % tuple(int(round(v)) for v in geo[1]),
            "mau_nen": "#%02x%02x%02x" % tuple(int(round(v)) for v in geo[2]),
            "ty_le_net_chu_pct": geo[3],
            "tuong_phan_dong_phu": None,
            "chu_dong_phu": "",
            "chieu_cao_chu_pct": None,
        }
    return {
        "phep_do": "o_chu_tu_OCR",
        "ocr_doc_duoc_tieu_de": True,
        "ty_le_net_chu_pct": None,
        "tuong_phan_tieu_de": round(float(t[0]), 2),
        "so_tu_tieu_de": t[3],
        "chu_tieu_de": " ".join(w[4] for w in title)[:70],
        "mau_chu": "#%02x%02x%02x" % tuple(int(round(v)) for v in t[1]),
        "mau_nen": "#%02x%02x%02x" % tuple(int(round(v)) for v in t[2]),
        "tuong_phan_dong_phu": round(float(s[0]), 2) if s else None,
        "chu_dong_phu": (" ".join(w[4] for w in subs)[:70] if subs else ""),
        "chieu_cao_chu_pct": round(100 * hmax / im.height, 2),
    }


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", required=True,
                    help="Thư mục gốc chứa ảnh, lồng theo <cửa hàng>/<thị trường>/<app>/*.png")
    ap.add_argument("--out", required=True, help="File CSV kết quả")
    args = ap.parse_args()
    root = Path(args.images)
    rows = []
    for p in sorted(root.rglob("*.png")):
        rel = p.relative_to(root)
        if len(rel.parts) < 3:
            continue
        rec = {"store": rel.parts[0], "market": rel.parts[1], "app": rel.parts[2], "file": rel.parts[-1]}
        try:
            m = measure(p)
        except Exception as e:  # noqa: BLE001
            print("LOI", p, e)
            m = None
        rec.update(m or {"phep_do": "khong_do_duoc", "ocr_doc_duoc_tieu_de": False,
                         "ty_le_net_chu_pct": None, "tuong_phan_tieu_de": None,
                         "so_tu_tieu_de": 0, "chu_tieu_de": "", "mau_chu": "", "mau_nen": "",
                         "tuong_phan_dong_phu": None, "chu_dong_phu": "", "chieu_cao_chu_pct": None})
        rows.append(rec)
        if len(rows) % 40 == 0:
            print(f"  {len(rows)} ảnh", flush=True)
    outp = Path(args.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    with outp.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("→", outp)
    ok = sum(1 for r in rows if r["ocr_doc_duoc_tieu_de"])
    meas = sum(1 for r in rows if r["tuong_phan_tieu_de"] is not None)
    print(f"DONE {len(rows)} ảnh · OCR đọc được tiêu đề ở {ok} · đo được tương phản ở {meas}")


if __name__ == "__main__":
    sys.exit(main())
