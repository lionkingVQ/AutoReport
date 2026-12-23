"""Tải toàn bộ ảnh chụp màn hình trên trang App Store US của Colora (iPhone + iPad) ở độ phân giải gốc,
ghi bảng ios_screenshots_20261103.csv (tên tệp gốc của nhà phát triển, kích thước, sha256, URL).
Nguồn danh sách: serialized-server-data của trang đã lưu (media/ios/web/id6755427681_us.page.txt).
usage: python -I -X utf8 fetch_screenshots.py
"""
import csv
import hashlib
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
IOS_DIR = HERE.parent
AA = HERE.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
SS = MEDIA / "screenshots"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")


def main():
    SS.mkdir(parents=True, exist_ok=True)
    t = (MEDIA / "web" / "id6755427681_us.page.txt").read_text(encoding="utf-8")
    m = re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', t, re.S)
    sm = json.loads(m.group(1))["data"][0]["data"]["shelfMapping"]
    rows = []
    for dev, key in (("iphone", "product_media_phone_"), ("ipad", "product_media_pad_")):
        for i, it in enumerate(sm[key]["items"], 1):
            s = it["screenshot"]
            w, h = s["width"], s["height"]
            tpl = s["template"]
            orig = tpl.split("/")[-2]                      # ví dụ 01-creative-break-1320x2868.png
            url = tpl.replace("{w}", str(w)).replace("{h}", str(h)).replace("{c}", "bb").replace("{f}", "png")
            slug = re.sub(r"-\d+x\d+\.png$", "", orig)
            fn = SS / f"{dev}_{i:02d}_{slug[3:]}.png"
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=60) as r:
                    b = r.read()
                fn.write_bytes(b)
                sha = hashlib.sha256(b).hexdigest()
                st = "ok"
            except Exception as e:  # noqa: BLE001
                b, sha, st = b"", "", f"ERR {e!r}"[:120]
            rows.append({
                "device": dev, "index": i, "original_name": orig, "asset_uuid": tpl.split("/")[-3],
                "width": w, "height": h, "bytes": len(b), "sha256": sha, "status": st,
                "local_file": str(fn.relative_to(AA)).replace("\\", "/"), "url": url,
            })
            print(dev, i, orig, len(b), st, flush=True)
            time.sleep(0.6)
    out = IOS_DIR / "ios_screenshots_20261103.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote", out)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
