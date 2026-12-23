# -*- coding: utf-8 -*-
"""Kênh ads_meta: đo mức dùng lại cảnh quay của 9 video 30/10 so với 3 video EN cũ (EN-A, EN-B, EN-C).

Phương pháp: lấy khung 1 fps đã trích sẵn (extract/<sha16>/frames/f_*.jpg), thu nhỏ 72x128 xám, chuẩn hoá,
tương quan Pearson với mọi khung của 3 video cũ; khung "trùng" nếu tương quan cao nhất >= 0,90.
Chỉ đọc file có sẵn; không gọi mạng. Ghi kết quả vào check_footage_reuse_ads_meta_output.json.
"""
import glob
import json
import os

import cv2
import numpy as np

EXT = r"C:\QH\products\AA\scratchpad\colora-comms-20261103\media\ads_meta\extract"
OUT = r"C:\QH\products\AA\Audited\research\colora_comms_20261013_20261031\synthesis\_scripts\check_footage_reuse_ads_meta_output.json"
THRESH = 0.90
BASE = {"0dadff7e7c943a67": "EN-A", "5d471de60a97cf2f": "EN-B", "749866dd1440e99f": "EN-C"}
NEW = {"79da3b79a418cbb9": "EN-N1", "3d6533beb747ac67": "EN-N2", "f027d3a3aed722ff": "EN-N3",
       "cfa4ba1c5352990a": "EN-N4", "43c765f09564da95": "EN-N5", "b5e837c617302ef8": "EN-N6",
       "dd7a4e0ac6a377ca": "EN-N7", "4071e366858c8ab2": "EN-N8", "29cb2037248f24bb": "EN-N9"}


def load(sha):
    out = []
    for f in sorted(glob.glob(os.path.join(EXT, sha, "frames", "f_*.jpg"))):
        im = cv2.imread(f, cv2.IMREAD_GRAYSCALE)
        if im is None:
            continue
        im = cv2.resize(im, (72, 128), interpolation=cv2.INTER_AREA).astype(np.float32)
        im -= im.mean()
        n = np.linalg.norm(im)
        out.append(im / (n if n else 1.0))
    return out


base_frames = [v for s in BASE for v in load(s)]
res = {"threshold": THRESH, "base_frames": len(base_frames), "per_video": {}}
tot = hit = 0
for sha, name in NEW.items():
    fr = load(sha)
    h = sum(1 for v in fr if max(float((v * b).sum()) for b in base_frames) >= THRESH)
    res["per_video"][name] = {"frames": len(fr), "matched": h}
    tot += len(fr)
    hit += h
res["total_frames"] = tot
res["matched_frames"] = hit
res["matched_pct"] = round(hit / tot * 100, 1)
# so thêm với 2 video tháng 9 (EN-S1, EN-S2) để xem EN-N4 dùng lại cảnh nào
SEP = {"c907d2d7fa1daed5": "EN-S1", "e96cd2def8b8a654": "EN-S2"}
sep_frames = [v for s in SEP for v in load(s)]
res["sept_frames"] = len(sep_frames)
n4 = load("cfa4ba1c5352990a")
res["n4_vs_sept_matched"] = sum(1 for v in n4 if max(float((v * b).sum()) for b in sep_frames) >= THRESH)
res["n4_frames"] = len(n4)
allref = base_frames + sep_frames
tot2 = hit2 = 0
for sha in NEW:
    fr = load(sha)
    tot2 += len(fr)
    hit2 += sum(1 for v in fr if max(float((v * b).sum()) for b in allref) >= THRESH)
res["all_new_vs_base_plus_sept_matched"] = hit2
res["all_new_vs_base_plus_sept_pct"] = round(hit2 / tot2 * 100, 1)
res["note"] = ("Khớp tự động không phân biệt cảnh quay lại với cảnh khác rất giống; EN-N1 thấp vì khung chữ phủ lớn; "
               "EN-N4 dùng trang mèo trên chồng chăn nên gần như không khớp.")
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
