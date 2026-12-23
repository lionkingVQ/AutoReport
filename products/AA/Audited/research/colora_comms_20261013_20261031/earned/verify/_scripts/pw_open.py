#!/usr/bin/env python3
"""Mo mot URL cong khai bang Playwright Chromium (khong dang nhap, mui gio UTC), luu anh chup + van ban + (tuy chon) HTML.

Dung:  python -X utf8 -I pw_open.py <url> <ten-ngan> [--wait 4] [--full] [--scroll N] [--tz UTC] [--dump]
Ket qua trong media/earned_verify/pw/<ten-ngan>.png|.txt|.dump
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EARNED = HERE.parents[1]
AA = EARNED.parents[3]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "pw"
OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("name")
    ap.add_argument("--wait", type=float, default=4.0)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--scroll", type=int, default=0)
    ap.add_argument("--tz", default="UTC")
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--w", type=int, default=1280)
    ap.add_argument("--h", type=int, default=1800)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id=a.tz, locale="en-US", viewport={"width": a.w, "height": a.h})
        pg = ctx.new_page()
        try:
            resp = pg.goto(a.url, wait_until="domcontentloaded", timeout=60000)
            print("HTTP", resp.status if resp else None, "final", pg.url)
        except Exception as e:  # noqa: BLE001
            print("GOTO EXC", type(e).__name__, str(e)[:200])
        time.sleep(a.wait)
        for _ in range(a.scroll):
            pg.mouse.wheel(0, 1500)
            time.sleep(1.2)
        try:
            pg.screenshot(path=str(OUT / f"{a.name}.png"), full_page=a.full)
        except Exception as e:  # noqa: BLE001
            print("SHOT EXC", e)
        try:
            txt = pg.inner_text("body")
        except Exception:  # noqa: BLE001
            txt = ""
        (OUT / f"{a.name}.txt").write_text(f"URL: {pg.url}\nTITLE: {pg.title()}\n\n{txt}", encoding="utf-8")
        if a.dump:
            (OUT / f"{a.name}.dump").write_text(pg.content(), encoding="utf-8")
        print("TEXT LEN", len(txt))
        print(txt[:1500])
        b.close()


if __name__ == "__main__":
    main()
