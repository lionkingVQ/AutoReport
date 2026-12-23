#!/usr/bin/env python3
"""Duong doc lap (kenh YouTube, khong dang nhap): tim video nhac Colora bang trang ket qua YouTube co loc 'This month' + sap theo ngay dang
(tham so sp), bang Playwright. Ghi verify/youtube_results.csv (title, channel, age-label, views, url, has_colora_word).
Khong luu ten nguoi binh luan; ten kenh la ten kenh dang video (thong tin cong khai cua nha sang tao)."""
from __future__ import annotations

import csv
import re
import sys
import time
import urllib.parse as up
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)
QUERIES = sys.argv[2:] or ["colora app", "colora coloring app", "colora app review", "colora digital coloring ipad", "didi plums colora", "colora app didi plums", "colora ohuhu palette", "colora app android coloring community"]
SP = sys.argv[1] if len(sys.argv) > 1 else "CAISBAgEEAE%253D"  # sap theo ngay dang + This month + Video

JS = """
() => Array.from(document.querySelectorAll('ytd-video-renderer, ytd-reel-item-renderer, ytm-shorts-lockup-view-model')).map(v => {
  const a = v.querySelector('a#video-title') || v.querySelector('a.shortsLockupViewModelHostEndpoint') || v.querySelector('a[href*="/watch"], a[href*="/shorts/"]');
  const ch = v.querySelector('ytd-channel-name a, #channel-name a, .shortsLockupViewModelHostMetadataSubhead');
  const meta = Array.from(v.querySelectorAll('#metadata-line span, .inline-metadata-item')).map(s => s.innerText).join(' | ');
  const desc = v.querySelector('.metadata-snippet-text, yt-formatted-string.metadata-snippet-text');
  return {href: a ? a.href : null, title: a ? (a.getAttribute('title') || a.innerText || '') : '', channel: ch ? ch.innerText : '', meta: meta, desc: desc ? desc.innerText : ''};
}).filter(x => x.href)
"""


def main() -> None:
    from playwright.sync_api import sync_playwright

    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1400, "height": 2000})
        for q in QUERIES:
            pg = ctx.new_page()
            url = f"https://www.youtube.com/results?search_query={up.quote_plus(q)}&sp={SP}&hl=en&gl=US"
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                print(f"[{q}] GOTO EXC {type(e).__name__}")
                pg.close()
                continue
            time.sleep(4)
            # consent dialog (EU) if any
            try:
                for sel in ('button:has-text("Reject all")', 'button:has-text("Accept all")'):
                    if pg.locator(sel).count():
                        pg.locator(sel).first.click(timeout=3000)
                        time.sleep(2)
                        break
            except Exception:  # noqa: BLE001
                pass
            for _ in range(4):
                pg.mouse.wheel(0, 2500)
                time.sleep(1.3)
            try:
                items = pg.evaluate(JS)
            except Exception as e:  # noqa: BLE001
                print(f"[{q}] EVAL EXC {e}")
                items = []
            seen = set()
            k = n = 0
            for it in items:
                u = it["href"].split("&")[0]
                if u in seen:
                    continue
                seen.add(u)
                k += 1
                hit = bool(WORD.search(f"{it['title']} {it['desc']} {it['channel']}"))
                n += hit
                rows.append([q, k, it["title"].strip(), it["channel"].strip(), it["meta"], u, it["desc"].replace("\n", " ")[:200], hit])
            print(f"[{q}] results={k} colora-word={n}", flush=True)
            pg.close()
            time.sleep(2)
        b.close()
    with (VERIFY / "youtube_results.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["query", "rank", "title", "channel", "meta", "url", "desc", "has_colora_word"])
        w.writerows(rows)
    for r in rows:
        if r[7]:
            print("HIT |", r[2][:80], "|", r[3], "|", r[4], "|", r[5])


if __name__ == "__main__":
    main()
