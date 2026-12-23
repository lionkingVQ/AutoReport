#!/usr/bin/env python3
"""Reddit search (giao dien web, KHONG dang nhap) bang Playwright: bai (posts) + binh luan (comments) cho 'colora'.

Giao dien tu sua 'colora app' thanh 'colors app' -> dung dau ngoac kep va nhieu bien the; moi ket qua lay thoi diem
chinh xac tu the faceplate-timeago (thuoc tinh ts). Chi giu subreddit, tieu de, doan van, ngay, link — khong luu ten nguoi dung.

Ghi: ../reddit_pw_hits.csv ; ../reddit_pw_log.txt ; media/earned/pw/reddit/*.png|txt
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pw" / "reddit"
MEDIA.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "reddit_pw_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|didiplums", re.I)
APP = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)

JS = r"""
() => {
  const out = [];
  const seen = new Set();
  document.querySelectorAll('a[href*="/comments/"]').forEach(a => {
    const href = a.href.split('?')[0];
    if (seen.has(href)) return;
    let box = a;
    for (let i = 0; i < 8 && box.parentElement; i++) {
      box = box.parentElement;
      if (box.tagName === 'SEARCH-TELEMETRY-TRACKER' || box.getAttribute('data-testid') === 'search-post-unit' || box.tagName === 'ARTICLE') break;
    }
    const t = box.querySelector('faceplate-timeago');
    const ts = t ? (t.getAttribute('ts') || t.getAttribute('datetime') || '') : '';
    seen.add(href);
    out.push({href, ts, text: (box.innerText || '').slice(0, 900)});
  });
  return out;
}
"""


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    combos = []
    for q in ['"colora"', '"colora" coloring', '"colora" app', 'colora ohuhu', '"getcolora"', '"colora" ipad']:
        for typ in ("posts", "comments"):
            combos.append((q, typ, "new", "month"))
    for q in ['"colora"', '"colora" coloring']:
        combos.append((q, "posts", "relevance", "year"))
    rows = {}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 1800}, locale="en-US")
        for q, typ, sort, t in combos:
            url = "https://www.reddit.com/search/?" + urllib.parse.urlencode({"q": q, "type": typ, "sort": sort, "t": t})
            pg = ctx.new_page()
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(5000)
                for _ in range(4):
                    pg.mouse.wheel(0, 2500)
                    pg.wait_for_timeout(1500)
                items = pg.evaluate(JS)
                txt = pg.inner_text("body")
                slug = re.sub(r"[^A-Za-z0-9]+", "_", f"{q}_{typ}_{sort}_{t}")[:60]
                (MEDIA / f"{slug}.txt").write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(MEDIA / f"{slug}.png"), full_page=False)
                corrected = re.search(r"Showing results for\s*(.+)", txt)
                corr = corrected.group(1)[:40] if corrected else None
                hit = [i for i in items if WORD.search(i["text"])]
                log(f"[{resp.status if resp else '-'}] q={q} type={typ} sort={sort} t={t}: items={len(items)} word-hits={len(hit)} corrected={corr!r}")
                for i in hit:
                    rows[i["href"]] = {**i, "q": f"{q}|{typ}|{sort}|{t}", "app_word": bool(APP.search(i["text"]))}
            except Exception as e:  # noqa: BLE001
                log(f"EXC q={q} type={typ}: {type(e).__name__}: {str(e)[:150]}")
            finally:
                pg.close()
        ctx.close()
        b.close()
    out = sorted(rows.values(), key=lambda r: r["ts"])
    with (EARNED / "reddit_pw_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["ts", "href", "app_word", "q", "text"])
        w.writeheader()
        for r in out:
            w.writerow({k: r[k] for k in ("ts", "href", "app_word", "q", "text")})
    log(f"=== done: {len(out)} unique word-hit results (app-word={sum(1 for r in out if r['app_word'])}) ===")
    for r in out:
        log(f"HIT {r['ts'][:19]} app={r['app_word']} {r['href']} :: {re.sub(chr(10)+'+', ' | ', r['text'])[:160]!r}")


if __name__ == "__main__":
    main()
