#!/usr/bin/env python3
"""Mo mot URL cong khai bang Playwright Chromium (khong dang nhap), chup anh + luu van ban hien thi.

Chay: python pw_snap.py --label <nhan> [--wait 6] [--full] URL [URL ...]
Ghi:  media/earned/pw/<label>/<slug>.png|.txt  (ngoai git) ; in ra tieu de + 600 ky tu dau cua van ban
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pw"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)


def slug(url: str) -> str:
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    return re.sub(r"[^A-Za-z0-9]+", "_", re.sub(r"^https?://", "", url))[:50] + "_" + h


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--wait", type=float, default=6)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=1600)
    ap.add_argument("urls", nargs="+")
    a = ap.parse_args()
    out = MEDIA / a.label
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, viewport={"width": a.width, "height": a.height}, locale="en-US")
        for u in a.urls:
            pg = ctx.new_page()
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(int(a.wait * 1000))
                st = resp.status if resp else None
                title = pg.title()
                txt = pg.inner_text("body") if pg.query_selector("body") else ""
                (out / (slug(u) + ".txt")).write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(out / (slug(u) + ".png")), full_page=a.full)
                print(f"[{st}] {u}\n  title={title!r}\n  text[:600]={re.sub(chr(10)+'+', ' | ', txt)[:600]!r}\n  png={out / (slug(u) + '.png')}")
            except Exception as e:  # noqa: BLE001
                print(f"[EXC] {u} {type(e).__name__}: {e}")
            finally:
                pg.close()
        ctx.close()
        b.close()


if __name__ == "__main__":
    main()
