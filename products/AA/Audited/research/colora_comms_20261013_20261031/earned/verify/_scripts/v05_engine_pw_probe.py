#!/usr/bin/env python3
"""Thu cac may tim kiem bang trinh duyet that (Playwright Chromium, khong dang nhap): Google (khoang ngay), Brave, Startpage, Qwant, Mojeek, Yahoo, DuckDuckGo.
Chi in so ket qua, tieu de + URL (khong luu ten nguoi dung)."""
from __future__ import annotations

import re
import sys
import time
import urllib.parse as up
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "engines"
OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
Q = '"Colora" coloring app'

ENGINES = {
    "google_cdr": "https://www.google.com/search?q={q}&hl=en&gl=us&num=30&tbs=cdr:1,cd_min:10/13/2026,cd_max:10/31/2026",
    "brave_range": "https://search.brave.com/search?q={q}&source=web&tf=2026-10-13to2026-10-31",
    "startpage": "https://www.startpage.com/sp/search?query={q}&cat=web&language=english",
    "qwant": "https://www.qwant.com/?q={q}&t=web",
    "mojeek": "https://www.mojeek.com/search?q={q}",
    "yahoo": "https://search.yahoo.com/search?p={q}&btf=m&ei=UTF-8",
    "ddg": "https://duckduckgo.com/?q={q}&ia=web&df=2026-10-13..2026-10-31",
}


def main() -> None:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        for name, tmpl in ENGINES.items():
            ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1280, "height": 1800})
            pg = ctx.new_page()
            url = tmpl.format(q=up.quote_plus(Q))
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                st = f"EXC {type(e).__name__}"
            time.sleep(4)
            try:
                txt = pg.inner_text("body")
            except Exception:  # noqa: BLE001
                txt = ""
            (OUT / f"{name}_pw.txt").write_text(txt, encoding="utf-8")
            try:
                pg.screenshot(path=str(OUT / f"{name}_pw.png"))
            except Exception:  # noqa: BLE001
                pass
            n = len(re.findall(r"(?<![A-Za-z])colora(?![A-Za-z])", txt, re.I))
            flags = [k for k in ("captcha", "unusual traffic", "not a robot", "verify you are", "Just a moment", "consent", "enable javascript") if k.lower() in txt.lower()]
            print(f"[{name}] status={st} len={len(txt)} colora_words={n} flags={flags} url={pg.url[:110]}")
            print("    ", txt[:260].replace("\n", " | "))
            ctx.close()
        b.close()


if __name__ == "__main__":
    main()
