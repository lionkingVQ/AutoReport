#!/usr/bin/env python3
"""Doc lai cac trang TikTok discover (colora-app, colora, cozy-coloring-app, ohuhu-palette-generator) THEO THE (card): moi video -> caption + chi so + url + ngay suy tu id.
Loc caption co chu 'Colora' (app) va danh dau trong cua so 13-31/10/2026. Ghi verify/tiktok_discover_cards_0411.csv. Khong luu ten nguoi dung; URL la dinh vi bang chung."""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|#coloraapp|#getcolora", re.I)
SLUGS = ["colora-app", "colora", "cozy-coloring-app", "ohuhu-palette-generator"]
JS = """
() => {
  const out = []; const seen = new Set();
  document.querySelectorAll('a[href*="/video/"], a[href*="/photo/"]').forEach(a => {
    const m = a.href.match(/\/(?:video|photo)\/(\d{15,})/); if (!m || seen.has(m[1])) return; seen.add(m[1]);
    let el = a, txt = '';
    for (let i = 0; i < 7 && el; i++) { el = el.parentElement; if (el && el.innerText && el.innerText.length > 30) { txt = el.innerText; if (el.querySelectorAll('a[href*="/video/"], a[href*="/photo/"]').length <= 1) break; } }
    out.push({id: m[1], href: a.href, text: (txt || a.innerText || '').slice(0, 700)});
  });
  return out;
}
"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1300, "height": 2200})
        for slug in SLUGS:
            pg = ctx.new_page()
            try:
                pg.goto(f"https://www.tiktok.com/discover/{slug}", wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                print(slug, "EXC", type(e).__name__)
                pg.close()
                continue
            time.sleep(5)
            for _ in range(5):
                pg.mouse.wheel(0, 3000)
                time.sleep(1.2)
            try:
                cards = pg.evaluate(JS)
            except Exception as e:  # noqa: BLE001
                print(slug, "EVAL EXC", e)
                cards = []
            n_word = 0
            for c in cards:
                ts = int(c["id"]) >> 32
                d = dt.datetime.fromtimestamp(ts, dt.timezone.utc)
                inw = dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc) <= d < dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc)
                has = bool(WORD.search(c["text"]))
                n_word += has
                rows.append([slug, d.strftime("%Y-%m-%dT%H:%M:%SZ"), inw, has, c["href"], re.sub(r"\s+", " ", c["text"])[:420]])
            print(f"[{slug}] cards={len(cards)} with_colora_word={n_word}", flush=True)
            pg.close()
        b.close()
    rows.sort(key=lambda r: r[1], reverse=True)
    with (VERIFY / "tiktok_discover_cards_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["slug", "date_utc_from_id", "in_window", "caption_has_colora_word", "url", "card_text"])
        w.writerows(rows)
    for r in rows:
        if r[3]:
            print(r[1], "IN" if r[2] else "  ", r[0], "|", r[5][:200])


if __name__ == "__main__":
    main()
