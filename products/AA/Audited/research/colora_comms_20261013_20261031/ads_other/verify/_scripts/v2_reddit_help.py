#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, 04/11/2026) — Reddit Help Center: liệt kê tiêu đề bài trợ giúp khớp 'ad library' / 'transparency' / 'advertisers' / 'Digital Services Act' / 'ad repository'."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
QUERIES = ["ad library", "ads library", "ad repository", "Digital Services Act advertising", "advertising transparency", "see ads from advertisers"]


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1300, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for q in QUERIES:
            url = "https://support.reddithelp.com/hc/en-us/search?query=" + q.replace(" ", "%20")
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(4000)
                links = pg.eval_on_selector_all("a[href*='/articles/']", "els => els.map(e => [e.innerText.trim().slice(0,140), e.href])")
                seen, rows = set(), []
                for t, h in links:
                    if h in seen or not t:
                        continue
                    seen.add(h)
                    rows.append((t, h))
                out[q] = rows[:25]
                print(f"== {q!r}: {len(rows)} bài", flush=True)
                for t, h in rows[:12]:
                    print("    ", t, "|", h, flush=True)
            except Exception as e:  # noqa: BLE001
                out[q] = f"LỖI {type(e).__name__}: {str(e)[:120]}"
                print("==", q, out[q], flush=True)
        br.close()
    (RAW / "reddit_help_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
