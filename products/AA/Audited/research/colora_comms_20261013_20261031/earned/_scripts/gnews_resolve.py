#!/usr/bin/env python3
"""Giai ma lien ket Google News RSS (news.google.com/rss/articles/...) ve URL bai goc, khong dang nhap.

Cach lam: tai trang chuyen huong, lay data-n-a-id / data-n-a-ts / data-n-a-sg, goi batchexecute 'Fbv4je'.
Chay: python gnews_resolve.py "<link news.google.com/rss/articles/...>" [...]
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse

import requests

sys.stdout.reconfigure(encoding="utf-8")
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)


def resolve(link: str) -> str | None:
    s = requests.Session()
    s.headers["User-Agent"] = UA
    r = s.get(link, timeout=30)
    sg = re.search(r'data-n-a-sg="([^"]+)"', r.text)
    ts = re.search(r'data-n-a-ts="([^"]+)"', r.text)
    gid = re.search(r'data-n-a-id="([^"]+)"', r.text)
    if not (sg and ts and gid):
        return None
    payload = [
        "Fbv4je",
        json.dumps(
            ["garturlreq", [["X", "X", ["X", "X"], None, None, 1, 1, "US:en", None, 1, None, None, None, None, None, 0, 1], "X", "X", 1, [1, 1, 1], 1, 1, None, 0, 0, None, 0], gid.group(1), int(ts.group(1)), sg.group(1)]
        ),
        None,
        "generic",
    ]
    r2 = s.post(
        "https://news.google.com/_/DotsSplashUi/data/batchexecute",
        data="f.req=" + urllib.parse.quote(json.dumps([[payload]])),
        headers={"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"},
        timeout=30,
    )
    m = re.search(r'garturlres\\",\\"(https?://[^"\\]+)', r2.text)
    return m.group(1) if m else None


if __name__ == "__main__":
    for link in sys.argv[1:]:
        print(resolve(link), "<-", link[:80])
