#!/usr/bin/env python3
"""Reddit web search (Playwright, khong dang nhap) gioi han theo subreddit: bai + binh luan chua chu 'Colora'.

Loc: chu 'Colora' dung nghia + (ten subreddit thuoc nhom to mau/but marker/iPad HOAC doan van co tu khoa app/palette/coloring/
marker/ohuhu/ipad/didi). Ten nguoi dung KHONG duoc luu (xoa khoi van ban truoc khi ghi).
Ghi: ../reddit_pw_subs_hits.csv ; ../reddit_pw_subs_log.txt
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
LOG = EARNED / "reddit_pw_subs_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)
CTX = re.compile(r"\bapp\b|palette|coloring|colouring|marker|ohuhu|ipad|didi|digital|premium|buddy|community", re.I)
SUBS = ["Coloring", "AdultColoring", "ColoringCozy", "ColoringBooks", "AlcoholMarkers", "Ohuhu", "ColorByNumber",
        "ipad", "iPadPro", "procreate", "iosapps", "apple", "AppHookup", "cozygames", "ADHD", "SideProject", "iphone",
        "drawing", "art", "CozyPlaces", "selfcare"]

JS = r"""
() => {
  const out = []; const seen = new Set();
  document.querySelectorAll('a[href*="/comments/"]').forEach(a => {
    const href = a.href.split('?')[0];
    if (seen.has(href)) return;
    let box = a;
    for (let i = 0; i < 8 && box.parentElement; i++) {
      box = box.parentElement;
      if (box.tagName === 'SEARCH-TELEMETRY-TRACKER' || box.getAttribute('data-testid') === 'search-post-unit' || box.tagName === 'ARTICLE') break;
    }
    seen.add(href);
    out.push({href, text: (box.innerText || '').slice(0, 1200)});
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
    rows = {}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 1800}, locale="en-US")
        for sub in SUBS:
            for typ in ("comments", "posts"):
                url = f"https://www.reddit.com/r/{sub}/search/?" + urllib.parse.urlencode(
                    {"q": "colora", "restrict_sr": "1", "type": typ, "sort": "new", "t": "year"}
                )
                pg = ctx.new_page()
                try:
                    resp = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                    pg.wait_for_timeout(4500)
                    for _ in range(3):
                        pg.mouse.wheel(0, 2500)
                        pg.wait_for_timeout(1200)
                    items = pg.evaluate(JS)
                    hits = []
                    for i in items:
                        t = i["text"]
                        if WORD.search(t) and (CTX.search(t) or sub in ("Coloring", "AdultColoring", "ColoringCozy", "ColoringBooks", "AlcoholMarkers", "Ohuhu", "ColorByNumber")):
                            # bo dong ten nguoi dung: dong ngay truoc dau '·' thu hai
                            lines = [ln for ln in t.split("\n")]
                            clean = []
                            for k, ln in enumerate(lines):
                                if re.fullmatch(r"[A-Za-z0-9_\-]{3,24}", ln.strip() or "-") and k + 1 < len(lines) and lines[k + 1].strip() == "·" and k > 2:
                                    clean.append("[user]")
                                else:
                                    clean.append(ln)
                            hits.append({"href": i["href"], "text": "\n".join(clean)})
                    log(f"[{resp.status if resp else '-'}] r/{sub} type={typ}: items={len(items)} context-word-hits={len(hits)}")
                    for h in hits:
                        rows[h["href"]] = {**h, "sub": sub, "type": typ}
                except Exception as e:  # noqa: BLE001
                    log(f"EXC r/{sub} {typ}: {type(e).__name__}: {str(e)[:140]}")
                finally:
                    pg.close()
        ctx.close()
        b.close()
    out = list(rows.values())
    with (EARNED / "reddit_pw_subs_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["sub", "type", "href", "text"])
        w.writeheader()
        w.writerows(out)
    log(f"=== done: {len(out)} unique ===")
    for r in out:
        log(f"HIT r/{r['sub']} {r['type']} {r['href']} :: {re.sub(chr(10)+'+', ' | ', r['text'])[:200]!r}")


if __name__ == "__main__":
    main()
