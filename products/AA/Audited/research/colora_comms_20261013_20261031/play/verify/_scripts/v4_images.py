"""V4 (kiểm chứng độc lập, kênh Google Play): tự tách URL ảnh listing từ trang đã tải ở V1 (en_us.page.txt), tải lại icon / feature graphic / 8 ảnh chụp
(đuôi =s0 = bản gốc), băm SHA-1 và so với manifest của agent thu thập (play_images_manifest.csv), đo kích thước, dựng bảng xem nhanh có nhãn,
và cắt vùng tiêu đề + vùng hồ sơ để đọc chữ bằng mắt (công cụ Read).
Ảnh nặng -> media/play/verify/shots/ ; kết quả so khớp -> verify/v4_images_compare.csv
usage: python -I -X utf8 v4_images.py
"""
import csv
import hashlib
import json
import pathlib
import re
import time

import requests
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
PLAY = VERIFY.parent
AA_ROOT = HERE.parents[5]
MEDIA = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify"
RAW, SHOTS = MEDIA / "raw", MEDIA / "shots"
PKG = "app.getcolora.android"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

text = (RAW / "en_us.page.txt").read_text(encoding="utf-8")
dec = json.JSONDecoder()
blocks = {}
for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '[^']*', data:", text):
    blocks[m.group(1)], _ = dec.raw_decode(text, m.end())
d = None
for k, b in blocks.items():
    try:
        if b[1][2][77][0] == PKG:
            d = b[1][2]
    except (IndexError, KeyError, TypeError):
        pass
assert d, "không tìm thấy khối app"
icon = d[95][0][3][2]
feat = d[96][0][3][2]
shots = [s[3][2] for s in d[78][0]]
promo = None
try:
    promo = d[100][0][0][3][2]
except (IndexError, KeyError, TypeError):
    promo = None

# manifest của agent thu thập
man = {}
with open(PLAY / "play_images_manifest.csv", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        man[r["name"]] = r

jobs = [("icon", icon), ("feature_graphic", feat)] + [(f"screenshot_{i+1:02d}", u) for i, u in enumerate(shots)]
rows = []
for name, url in jobs:
    r = requests.get(url + "=s0", headers={"User-Agent": UA}, timeout=60)
    data = r.content
    out = SHOTS / f"img_{name}.png"
    out.write_bytes(data)
    try:
        im = Image.open(out)
        wh = im.size
    except Exception as e:  # noqa: BLE001
        wh = (None, None)
    sha = hashlib.sha1(data).hexdigest()[:12]
    mrow = man.get(name, {})
    rows.append({"name": name, "url": url, "http": r.status_code, "bytes": len(data), "width": wh[0], "height": wh[1],
                 "sha1_12": sha, "collector_sha1_12": mrow.get("sha1_12", ""), "same_sha1_as_collector": sha == mrow.get("sha1_12"),
                 "collector_wh": f"{mrow.get('width','')}x{mrow.get('height','')}", "etag": r.headers.get("ETag"),
                 "last_modified": r.headers.get("Last-Modified"), "date_header": r.headers.get("Date")})
    time.sleep(0.6)
with open(VERIFY / "v4_images_compare.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r["name"], r["http"], r["width"], r["height"], r["sha1_12"], "==collector" if r["same_sha1_as_collector"] else "DIFF vs collector " + str(r["collector_sha1_12"]), r["etag"], r["last_modified"])
print("promo video url in ds:5:", promo)

# bảng xem nhanh 2 hàng x 4 có nhãn
TW, TH = 330, 587
sheet = Image.new("RGB", (TW * 4 + 50, (TH + 30) * 2 + 30), (245, 245, 245))
dr = ImageDraw.Draw(sheet)
for i in range(8):
    im = Image.open(SHOTS / f"img_screenshot_{i+1:02d}.png").convert("RGB").resize((TW, TH))
    x, y = 10 + (i % 4) * (TW + 10), 10 + (i // 4) * (TH + 30)
    sheet.paste(im, (x, y + 18))
    dr.text((x, y), f"#{i+1}", fill=(0, 0, 0))
sheet.save(SHOTS / "v_contact_sheet.png")

# vùng tiêu đề (đầu ảnh, 36% chiều cao) ghép dọc 4 ảnh mỗi tấm để đọc chữ
for part, idxs in (("A", [1, 2, 3, 4]), ("B", [5, 6, 7, 8])):
    crops = []
    for i in idxs:
        im = Image.open(SHOTS / f"img_screenshot_{i:02d}.png").convert("RGB")
        w, h = im.size
        crops.append(im.crop((0, 0, w, int(h * 0.30))).resize((w // 2, int(h * 0.30) // 2)))
    W = max(c.size[0] for c in crops)
    H = sum(c.size[1] for c in crops) + 8 * len(crops)
    tile = Image.new("RGB", (W, H), (255, 255, 255))
    y = 0
    for c in crops:
        tile.paste(c, (0, y))
        y += c.size[1] + 8
    tile.save(SHOTS / f"v_headers_{part}.png")
print("done")
