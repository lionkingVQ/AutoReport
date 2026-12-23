#!/usr/bin/env python3
"""Duong kham pha doc lap (earned verify): tim bang BA may tim kiem khac duong cua agent thu thap (Bing HTML co toan tu site: + loc ngay,
Brave Search co khoang ngay 13-31/10, Yahoo 'past month'), khong dang nhap, khong dung Google News RSS / WebSearch / DuckDuckGo.

Dung: python -X utf8 -I v06_multi_engine_search.py <ten_lo> <engines: bing,brave,yahoo> <query1> <query2> ...
Ghi them vao verify/engine_results.csv (engine, lo, query, rank, title, url, snippet, has_colora_word)."""
from __future__ import annotations

import base64
import csv
import datetime as dt
import re
import sys
import time
import urllib.parse as up
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
CSV_PATH = VERIFY / "engine_results.csv"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)


def days(y, m, d):
    return (dt.date(y, m, d) - dt.date(1970, 1, 1)).days


def write_rows(rows):
    new = not CSV_PATH.exists()
    with CSV_PATH.open("a", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["engine", "batch", "query", "rank", "title", "url", "snippet", "has_colora_word"])
        w.writerows(rows)


def bing_decode(href):
    if "bing.com/ck/a" in href:
        q = up.parse_qs(up.urlparse(href).query)
        u = (q.get("u") or [""])[0]
        if u.startswith("a1"):
            b = u[2:]
            b += "=" * (-len(b) % 4)
            try:
                return base64.urlsafe_b64decode(b).decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                return href
    return href


def bing(query, dated):
    flt = f'&filters=ex1%3a%22ez5_{days(2026,10,13)}_{days(2026,10,31)}%22' if dated else ""
    out = []
    for first in (1, 11):
        url = f"https://www.bing.com/search?q={up.quote_plus(query)}&setlang=en-US&cc=US&first={first}{flt}"
        try:
            r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=30)
        except Exception as e:  # noqa: BLE001
            print("  bing EXC", e)
            break
        if r.status_code != 200:
            print("  bing HTTP", r.status_code)
            break
        for m in re.finditer(r'<li class="b_algo".*?</li>', r.text, re.S):
            blk = m.group(0)
            a = re.search(r'<h2[^>]*>\s*<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', blk, re.S)
            if not a:
                continue
            href = bing_decode(re.sub(r"&amp;", "&", a.group(1)))
            title = re.sub(r"<[^>]+>", "", a.group(2))
            sn = re.search(r'<p[^>]*>(.*?)</p>', blk, re.S) or re.search(r'class="b_caption".*?<div[^>]*>(.*?)</div>', blk, re.S)
            snip = re.sub(r"<[^>]+>", "", sn.group(1)) if sn else ""
            out.append((title.strip(), href, re.sub(r"\s+", " ", snip).strip()))
        time.sleep(2.5)
    return out


JS_BRAVE = """
() => Array.from(document.querySelectorAll('div.snippet[data-type="web"], div#results div.snippet')).map(s => {
  const a = s.querySelector('a[href^="http"]');
  const t = s.querySelector('.title, .search-snippet-title');
  const d = s.querySelector('.snippet-description, .generic-snippet, .content');
  return {href: a ? a.href : null, title: t ? t.innerText : (a ? a.innerText : ''), snip: (d ? d.innerText : s.innerText).slice(0, 400)};
}).filter(x => x.href && !x.href.includes('search.brave.com'))
"""

JS_YAHOO = """
() => Array.from(document.querySelectorAll('div#web ol li div.algo, div.algo-sr, #web li')).map(s => {
  const a = s.querySelector('h3 a, a');
  const d = s.querySelector('.compText, p');
  return {href: a ? a.href : null, title: (s.querySelector('h3') || a || {innerText: ''}).innerText, snip: d ? d.innerText.slice(0, 400) : ''};
}).filter(x => x.href)
"""


def yahoo_decode(href):
    m = re.search(r"/RU=([^/]+)/", href)
    if m:
        return up.unquote(m.group(1))
    return href


def main() -> None:
    batch, engines, queries = sys.argv[1], sys.argv[2].split(","), sys.argv[3:]
    from playwright.sync_api import sync_playwright

    pw = brave_ctx = None
    if "brave" in engines or "yahoo" in engines:
        pw = sync_playwright().start()
        br = pw.chromium.launch(headless=True)
    rows = []
    for q in queries:
        print(f"== {q}")
        if "bing" in engines:
            for dated in (True, False):
                res = bing(q, dated)
                tag = "bing_dated" if dated else "bing_all"
                n = 0
                for i, (t, u, s) in enumerate(res, 1):
                    hit = bool(WORD.search(f"{t} {u} {s}"))
                    n += hit
                    rows.append([tag, batch, q, i, t, u, s, hit])
                print(f"   {tag}: {len(res)} results, colora-word {n}")
        if "brave" in engines:
            ctx = br.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1280, "height": 1800})
            pg = ctx.new_page()
            allr = []
            for page_no in (0, 1):
                url = f"https://search.brave.com/search?q={up.quote_plus(q)}&source=web&tf=2026-10-13to2026-10-31&spellcheck=0&offset={page_no}"
                try:
                    pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                    time.sleep(3.5)
                    allr += pg.evaluate(JS_BRAVE)
                except Exception as e:  # noqa: BLE001
                    print("   brave EXC", type(e).__name__)
                    break
            seen = set()
            n = 0
            k = 0
            for r_ in allr:
                if r_["href"] in seen:
                    continue
                seen.add(r_["href"])
                k += 1
                hit = bool(WORD.search(f"{r_['title']} {r_['href']} {r_['snip']}"))
                n += hit
                rows.append(["brave_range", batch, q, k, r_["title"], r_["href"], r_["snip"].replace("\n", " "), hit])
            print(f"   brave_range: {k} results, colora-word {n}")
            ctx.close()
        if "yahoo" in engines:
            ctx = br.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1280, "height": 1800})
            pg = ctx.new_page()
            allr = []
            for b_ in (1, 11):
                url = f"https://search.yahoo.com/search?p={up.quote_plus(q)}&btf=m&ei=UTF-8&b={b_}"
                try:
                    pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                    time.sleep(3)
                    allr += pg.evaluate(JS_YAHOO)
                except Exception as e:  # noqa: BLE001
                    print("   yahoo EXC", type(e).__name__)
                    break
            seen = set()
            n = 0
            k = 0
            for r_ in allr:
                u = yahoo_decode(r_["href"])
                if u in seen:
                    continue
                seen.add(u)
                k += 1
                hit = bool(WORD.search(f"{r_['title']} {u} {r_['snip']}"))
                n += hit
                rows.append(["yahoo_pastmonth", batch, q, k, r_["title"], u, r_["snip"].replace("\n", " "), hit])
            print(f"   yahoo_pastmonth: {k} results, colora-word {n}")
            ctx.close()
        write_rows(rows)
        rows = []
    if pw:
        pw.stop()


if __name__ == "__main__":
    main()
