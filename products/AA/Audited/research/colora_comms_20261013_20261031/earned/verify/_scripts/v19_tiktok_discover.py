#!/usr/bin/env python3
"""Duong doc lap cho video creator TikTok (khong dang nhap, khong vuot captcha): mo cac trang 'discover' cong khai cua TikTok
(tiktok.com/discover/<slug>) bang Playwright, doc caption + link video, doi id bai (id >> 32) ra ngay UTC, loc chu 'Colora'.
Ghi verify/tiktok_discover_0411.csv (slug, ngay_suy_tu_id, in_window, caption_co_chu_Colora, url, caption_ngan). Khong luu ten nguoi dung thuong (URL la dinh vi bang chung)."""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "pw2"
OUT.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|#coloraapp|#getcolora", re.I)
SLUGS = ["colora-app", "colora", "coloraapp", "colora-coloring-app", "colora-digital-coloring", "colora-app-review", "didi-plums", "didiplums", "colora-app-didi-plums",
         "cozy-coloring-app", "digital-coloring-app-ipad", "best-coloring-app-for-ipad", "ohuhu-palette-generator"]


def main() -> None:
    from playwright.sync_api import sync_playwright

    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1300, "height": 2200})
        for slug in SLUGS:
            pg = ctx.new_page()
            url = f"https://www.tiktok.com/discover/{slug}"
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                print(f"[{slug}] EXC {type(e).__name__}")
                pg.close()
                continue
            time.sleep(5)
            try:
                for _ in range(3):
                    pg.mouse.wheel(0, 2500)
                    time.sleep(1.0)
            except Exception:  # noqa: BLE001
                pass
            html = pg.content()
            try:
                txt = pg.inner_text("body")
            except Exception:  # noqa: BLE001
                txt = ""
            links = sorted(set(re.findall(r'/@[\w.\-]+/(?:video|photo)/(\d{15,})', html)))
            full = {m.group(1): m.group(0) for m in re.finditer(r'/@[\w.\-]+/(?:video|photo)/(\d{15,})', html)}
            captcha = bool(re.search(r"Drag the slider|verify|captcha", txt, re.I)) and len(links) == 0
            n_word_txt = len(WORD.findall(txt))
            print(f"[{slug}] HTTP {st} title={pg.title()[:70]!r} text_len={len(txt)} video_links={len(links)} colora_word_in_text={n_word_txt} captcha_like={captcha}", flush=True)
            # caption chunks containing the word
            chunks = [c.strip() for c in re.split(r"\n\s*\n", txt) if WORD.search(c)]
            for vid in links:
                ts = int(vid) >> 32
                d = dt.datetime.fromtimestamp(ts, dt.timezone.utc)
                iso = d.strftime("%Y-%m-%dT%H:%M:%SZ")
                inw = dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc) <= d < dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc)
                rows.append([slug, iso if 2020 < d.year < 2030 else "", inw, "", "https://www.tiktok.com" + full[vid], ""])
            for c in chunks:
                rows.append([slug, "", "", True, "", re.sub(r"\s+", " ", c)[:260]])
            try:
                pg.screenshot(path=str(OUT / f"tt_discover_{slug}.png"))
            except Exception:  # noqa: BLE001
                pass
            pg.close()
            time.sleep(1.5)
        b.close()
    with (VERIFY / "tiktok_discover_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["slug", "date_utc_from_id", "in_window", "caption_has_colora_word", "url", "caption_short"])
        w.writerows(rows)
    print("rows", len(rows), "| colora-caption rows", sum(1 for r in rows if r[3] is True))


if __name__ == "__main__":
    main()
