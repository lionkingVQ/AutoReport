#!/usr/bin/env python3
"""Kiem chung doc lap: tai anh trong cac bai Reddit (gallery/anh) cua items earned-01/05/06/10/13 de XEM thuc (khong dang nhap), ghep bang anh nho (contact sheet)
vao media/earned_verify/reddit_img/ (ngoai git). Anh tai ve CHI de xem; xem xong phai xoa (khong luu anh/noi dung cua nguoi dung thuong).
Nguon danh sach URL anh: verify/reddit_threads_recheck.json (thuoc tinh post.imgs cua trang thread)."""
from __future__ import annotations

import json
import re
import sys
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "reddit_img"
OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WANT = ["earned-01", "earned-05", "earned-06", "earned-10", "earned-13"]


def main() -> None:
    data = json.loads((VERIFY / "reddit_threads_recheck.json").read_text(encoding="utf-8"))
    for label in WANT:
        imgs = (data.get(label, {}).get("post") or {}).get("imgs") or []
        full = []
        for u in imgs:
            if "i.redd.it" in u and u not in full:
                full.append(u)
        if not full:
            # fall back to preview urls (strip query) unique
            for u in imgs:
                base = u.split("?")[0]
                if base not in full:
                    full.append(base)
        ims = []
        for u in full[:8]:
            try:
                r = requests.get(u, headers={"User-Agent": UA, "Referer": "https://www.reddit.com/"}, timeout=40)
                if r.status_code != 200:
                    print(label, "HTTP", r.status_code, u[:80])
                    continue
                im = Image.open(BytesIO(r.content)).convert("RGB")
                ims.append((u, im))
                print(label, "OK", im.size, u[:80])
            except Exception as e:  # noqa: BLE001
                print(label, "EXC", type(e).__name__, u[:80])
        if not ims:
            continue
        w = 330
        thumbs = []
        for u, im in ims:
            h = int(im.height * w / im.width)
            thumbs.append(im.resize((w, min(h, 520))))
        cols = min(3, len(thumbs))
        rows = (len(thumbs) + cols - 1) // cols
        ch = max(t.height for t in thumbs) + 4
        sheet = Image.new("RGB", (cols * (w + 4), rows * ch), (255, 255, 255))
        for i, t in enumerate(thumbs):
            r_, c_ = divmod(i, cols)
            sheet.paste(t, (c_ * (w + 4), r_ * ch))
        p = OUT / f"sheet_{label}.jpg"
        sheet.save(p, quality=82)
        print("saved", p, sheet.size, len(thumbs), "images")


if __name__ == "__main__":
    main()
