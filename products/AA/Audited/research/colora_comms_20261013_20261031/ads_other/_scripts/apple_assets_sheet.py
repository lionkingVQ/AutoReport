#!/usr/bin/env python3
"""Tải ảnh tài sản (icon + 3 ảnh chụp màn hình) của 3 quảng cáo Colora trong Apple Ad Repository (URL mzstatic công khai
lấy từ ../_raw/apple_repo/colora_app_LAST_YEAR.json), lưu vào thư mục media (ngoài git) và ghép bảng ảnh để MỞ XEM.
"""
import hashlib
import json
from pathlib import Path

import requests
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "apple_repo"
ROOT = HERE.parents[6]
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "apple_repo"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def dl(url, tag):
    fn = MEDIA / f"{tag}_{hashlib.md5(url.encode()).hexdigest()[:8]}.png"
    if not fn.exists():
        r = requests.get(url, headers={"User-Agent": UA}, timeout=60)
        r.raise_for_status()
        fn.write_bytes(r.content)
    return fn


def main():
    d = json.loads((RAW / "colora_app_LAST_YEAR.json").read_text(encoding="utf-8"))
    files = []
    seen = set()
    for a in d["ads"]:
        ban = a["adBanner"]
        if ban["iconPictureUrl"] not in seen:
            seen.add(ban["iconPictureUrl"])
            files.append((f"icon ad {a['adId'][:6]}", dl(ban["iconPictureUrl"], f"icon_{a['adId'][:6]}")))
        for s in a["adAssets"]:
            if s["pictureUrl"] and s["pictureUrl"] not in seen:
                seen.add(s["pictureUrl"])
                files.append((f"shot {s['order']} {s['width']}x{s['height']}", dl(s["pictureUrl"], f"shot{s['order']}")))
    print("tải", len(files), "ảnh")
    ims = []
    for cap, fn in files:
        im = Image.open(fn).convert("RGB")
        print(cap, im.size)
        im.thumbnail((420, 900))
        ims.append((cap, im))
    W = sum(i.size[0] + 20 for _, i in ims) + 20
    H = max(i.size[1] for _, i in ims) + 50
    sheet = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(sheet)
    x = 20
    for cap, im in ims:
        sheet.paste(im, (x, 30))
        dr.text((x, 10), cap, fill="black")
        x += im.size[0] + 20
    out = MEDIA / "sheet_colora_apple_ad_assets.png"
    sheet.save(out)
    print("bảng ảnh:", out)


if __name__ == "__main__":
    main()
