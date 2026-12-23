#!/usr/bin/env python3
"""Do kha nang cac may tim kiem doc lap (khong dang nhap): Brave, Mojeek, Yahoo, Bing HTML, Startpage, Yandex, Qwant, Ecosia, DDG-lite.
In ra HTTP + so ket qua + 5 ket qua dau cho 1 truy van mau."""
from __future__ import annotations

import re
import sys
import urllib.parse as up
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "engines"
MEDIA.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
H = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9", "Accept": "text/html,application/xhtml+xml"}
Q = '"Colora" coloring app Didi Plums'

ENGINES = {
    "brave": "https://search.brave.com/search?q={q}&source=web&tf=2026-10-13to2026-10-31",
    "mojeek": "https://www.mojeek.com/search?q={q}",
    "yahoo": "https://search.yahoo.com/search?p={q}&btf=m",
    "bing_html": "https://www.bing.com/search?q={q}&setlang=en-US&cc=US",
    "startpage": "https://www.startpage.com/do/search?q={q}",
    "yandex": "https://yandex.com/search/?text={q}",
    "qwant": "https://www.qwant.com/?q={q}&t=web",
    "ecosia": "https://www.ecosia.org/search?q={q}",
    "ddg_lite": "https://lite.duckduckgo.com/lite/?q={q}",
    "google": "https://www.google.com/search?q={q}&hl=en&gl=us&num=20",
}

for name, tmpl in ENGINES.items():
    url = tmpl.format(q=up.quote_plus(Q))
    try:
        r = requests.get(url, headers=H, timeout=30, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        print(f"[{name}] EXC {type(e).__name__}: {str(e)[:120]}")
        continue
    body = r.text
    (MEDIA / f"{name}_probe.page").write_text(body, encoding="utf-8", errors="replace")
    n_colora = len(re.findall(r"(?<![A-Za-z])colora(?![A-Za-z])", body, re.I))
    flags = [k for k in ("captcha", "unusual traffic", "robot", "consent", "verify you are", "Access Denied", "Just a moment") if k.lower() in body.lower()]
    print(f"[{name}] HTTP {r.status_code} len={len(body)} colora_hits={n_colora} flags={flags} final={r.url[:100]}")
