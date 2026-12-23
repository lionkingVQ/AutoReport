#!/usr/bin/env python3
"""Tải ảnh creative (dạng <img src=tpc.googlesyndication.com/archive/simgad/...>) của các nhà quảng cáo trùng
tên gần giống 'Colora' và ghép thành một bảng ảnh để MỞ XEM (loại trừ nhầm lẫn).

Đọc ../_raw/gat_creatives_<nhãn>.json; ghi ảnh vào thư mục media (ngoài git) và bảng ảnh .png.
"""
import json
import re
import sys
from pathlib import Path

import requests
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw"
ROOT = HERE.parents[6]  # .../products/AA/Audited/research/colora_comms_20261013_20261031/ads_other/_scripts -> gốc repo
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "gat_candidates"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def main(labels):
    tiles = []
    for lab in labels:
        d = json.loads((RAW / f"gat_creatives_{lab}.json").read_text(encoding="utf-8"))
        for c in d["creatives"]:
            html = ((c.get("3") or {}).get("3") or {}).get("2") or ""
            m = re.search(r'src="([^"]+)"', html)
            if not m:
                tiles.append((lab, c["2"], None))
                continue
            url = m.group(1)
            fn = MEDIA / f"{lab}_{c['2']}.img"
            try:
                r = requests.get(url, headers={"User-Agent": UA}, timeout=60)
                fn.write_bytes(r.content)
                tiles.append((lab, c["2"], fn))
            except Exception as e:  # noqa: BLE001
                print("tải lỗi", url, e)
                tiles.append((lab, c["2"], None))
    imgs = []
    for lab, cid, fn in tiles:
        if fn is None:
            continue
        try:
            im = Image.open(fn).convert("RGB")
        except Exception as e:  # noqa: BLE001
            print("mở ảnh lỗi", fn, e)
            continue
        im.thumbnail((380, 380))
        imgs.append((f"{lab} {cid[-8:]}", im))
    if not imgs:
        print("không có ảnh")
        return
    W = 4 * 400
    rows = (len(imgs) + 3) // 4
    sheet = Image.new("RGB", (W, rows * 420), "white")
    dr = ImageDraw.Draw(sheet)
    for i, (cap, im) in enumerate(imgs):
        x, y = (i % 4) * 400 + 10, (i // 4) * 420 + 20
        sheet.paste(im, (x, y))
        dr.text((x, y - 14), cap, fill="black")
    out = MEDIA / "sheet_candidates.png"
    sheet.save(out)
    print("bảng ảnh:", out, len(imgs), "ảnh")


if __name__ == "__main__":
    main(sys.argv[1:] or ["cand_colora_limited_GB", "cand_colorasa_corp", "cand_colorack_llc"])
