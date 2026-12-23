#!/usr/bin/env python3
"""Tim web cong khai bang Bing (RSS) va DuckDuckGo (HTML, loc ngay) cho cac truy van ve Colora.

Ghi: ../web_search_probe_log.txt, ../web_search_hits.csv (url, tieu de, doan trich, truy van, engine)
Khong dang nhap. Giu nhip >= 4s giua cac lan goi.
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import re
import sys
import time
import urllib.parse
from pathlib import Path
import xml.etree.ElementTree as ET

import requests
from lxml import html as LH

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "websearch"
MEDIA.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "web_search_probe_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)

QUERIES = [
    '"Colora" coloring app',
    '"Colora" "Didi Plums"',
    '"Colora" app Ohuhu palette',
    '"getcolora.com"',
    '"Colora: Adult Coloring Book"',
    '"Colora: Coloring Community"',
    '"Colora" coloring app review',
    '"Colora" coloring app reddit',
    '"Colora" "social app" coloring',
    '"Colora" app "real artists" coloring "never AI"',
    '"Colora" coloring alternative Recolor Lake Pigment',
    'best coloring apps 2026 "Colora"',
    'cozy coloring app "Colora" Didi',
    '"Ume Labs" app',
    '"Didi Plums" app Colora interview',
]


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def bing_rss(q: str, extra: str = ""):
    url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": q + extra, "format": "rss", "setlang": "en-US", "cc": "us"})
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
    except Exception as e:  # noqa: BLE001
        log(f"BING {q!r} EXC {e}")
        return []
    if r.status_code != 200:
        log(f"BING {q!r} HTTP {r.status_code} {r.text[:120]!r}")
        return []
    try:
        root = ET.fromstring(r.content)
    except Exception as e:  # noqa: BLE001
        log(f"BING {q!r} XML err {e} head={r.text[:120]!r}")
        return []
    out = []
    for it in root.iter("item"):
        out.append(
            {
                "engine": "bing_rss",
                "q": q + extra,
                "title": (it.findtext("title") or "").strip(),
                "url": (it.findtext("link") or "").strip(),
                "snippet": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", it.findtext("description") or ""))[:300],
                "pub": it.findtext("pubDate") or "",
            }
        )
    return out


def ddg_html(q: str, df: str = ""):
    params = {"q": q}
    if df:
        params["df"] = df
    try:
        r = requests.post("https://html.duckduckgo.com/html/", data=params, headers={"User-Agent": UA}, timeout=40)
    except Exception as e:  # noqa: BLE001
        log(f"DDG {q!r} EXC {e}")
        return []
    if r.status_code != 200:
        log(f"DDG {q!r} HTTP {r.status_code} {r.text[:160]!r}")
        return []
    doc = LH.fromstring(r.content)
    out = []
    for res in doc.xpath('//div[contains(@class,"result")]'):
        a = res.xpath('.//a[contains(@class,"result__a")]')
        if not a:
            continue
        href = a[0].get("href") or ""
        m = re.search(r"uddg=([^&]+)", href)
        if m:
            href = urllib.parse.unquote(m.group(1))
        sn = res.xpath('.//*[contains(@class,"result__snippet")]')
        out.append(
            {
                "engine": "ddg_html" + (f"[{df}]" if df else ""),
                "q": q,
                "title": re.sub(r"\s+", " ", a[0].text_content()).strip(),
                "url": href,
                "snippet": re.sub(r"\s+", " ", sn[0].text_content()).strip()[:300] if sn else "",
                "pub": "",
            }
        )
    if not out:
        log(f"DDG {q!r} df={df!r}: 0 parsed (len={len(r.text)} head={r.text[:140]!r})")
    return out


def main() -> None:
    log("=== web_search_probe start ===")
    rows = []
    for q in QUERIES:
        b = bing_rss(q)
        log(f"BING {q!r}: {len(b)}")
        rows += b
        time.sleep(4)
        d = ddg_html(q, df="2026-10-13..2026-10-31")
        log(f"DDG[window] {q!r}: {len(d)}")
        rows += d
        time.sleep(5)
        d2 = ddg_html(q)
        log(f"DDG[any] {q!r}: {len(d2)}")
        rows += d2
        time.sleep(5)
    uniq = {}
    for r in rows:
        key = (r["url"])
        if key not in uniq:
            uniq[key] = r
        else:
            uniq[key]["q"] += " || " + r["q"]
            uniq[key]["engine"] += "," + r["engine"]
    out = list(uniq.values())
    with (EARNED / "web_search_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["engine", "q", "title", "url", "snippet", "pub"])
        w.writeheader()
        w.writerows(out)
    log(f"=== done: {len(out)} unique urls ===")


if __name__ == "__main__":
    main()
