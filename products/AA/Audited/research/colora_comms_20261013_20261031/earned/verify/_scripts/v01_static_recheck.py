#!/usr/bin/env python3
"""Kiem chung doc lap (earned): mo lai cac trang tinh bang requests (khong dang nhap), luu ban sao vao media/earned_verify/static,
in ra ngay xuat ban / ngay sua / so lieu va soat chu 'Colora' / 'Didi'."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
EARNED = VERIFY.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "static"
MEDIA.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})

URLS = {
    "verge": "https://vergemagazine.co.uk/ohuhu-launches-2026-christmas-advent-calendar-with-72-art-markers-and-festive-diy-projects/",
    "mwm": "https://mwm.ai/apps/colora-coloring-community/6755427681",
    "beehiiv_archive": "https://didiplums.beehiiv.com/archive",
    "beehiiv_sitemap": "https://didiplums.beehiiv.com/sitemap.xml",
    "beehiiv_oct": "https://didiplums.beehiiv.com/p/your-october-s-free-page-is-finally-here",
    "beehiiv_blend": "https://didiplums.beehiiv.com/p/it-s-blending-o-clock",
    "beehiiv_spooky": "https://didiplums.beehiiv.com/p/new-release-spooky-nights-by-didi-plums-bf07",
    "ohuhu_blog1": "https://ohuhu.com/blogs/news",
    "ohuhu_blog2": "https://ohuhu.com/blogs/news?page=2",
    "ohuhu_honolulu2s": "https://ohuhu.com/blogs/news/meet-ohuhu-honolulu-2s-the-chisel-tip-with-a-softer-touch",
    "ohuhu_spooky_doors": "https://ohuhu.com/blogs/news/ohuhu-spooky-doors-2026-create-unlock-win",
    "ohuhu_sitemap_blogs": "https://ohuhu.com/sitemap_blogs_1.xml",
    "apple_story": "https://apps.apple.com/us/story/id1681919189",
    "appstore_us": "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681",
    "didiplums_home": "https://didiplums.com/",
    "didiplums_ohuhu": "https://didiplums.com/ohuhu",
    "didiplums_sitemap": "https://didiplums.com/sitemap.xml",
}


def get(name, url):
    try:
        r = S.get(url, timeout=45, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        print(f"[{name}] EXC {type(e).__name__}: {e}")
        return None
    p = MEDIA / f"{name}.page"
    p.write_bytes(r.content)
    print(f"[{name}] HTTP {r.status_code} len={len(r.content)} final={r.url}")
    return r


def metas(page):
    out = {}
    for m in re.finditer(r'<meta[^>]+(?:property|name)="([^"]+)"[^>]+content="([^"]*)"', page):
        k, v = m.group(1), m.group(2)
        if any(t in k for t in ("time", "date", "modified", "published", "title", "description")):
            out.setdefault(k, v)
    for m in re.finditer(r'"(datePublished|dateModified|dateCreated)"\s*:\s*"([^"]+)"', page):
        out.setdefault("ld_" + m.group(1), m.group(2))
    return out


def strip(page):
    page = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", page)
    t = re.sub(r"(?s)<[^>]+>", " ", page)
    t = re.sub(r"&nbsp;|&#160;", " ", t)
    return re.sub(r"\s+", " ", t)


if __name__ == "__main__":
    for name, url in URLS.items():
        r = get(name, url)
        if r is None:
            continue
        body = r.text
        if r.status_code == 200 and "sitemap" not in name:
            m = metas(body)
            print("   metas:", json.dumps({k: v[:140] for k, v in m.items()}, ensure_ascii=False))
            t = strip(body)
            print(
                "   has Colora:", len(re.findall(r"(?<![A-Za-z])colora(?![A-Za-z])", t, re.I)),
                "| Didi:", len(re.findall(r"didi", t, re.I)),
                "| Ume Labs:", len(re.findall(r"ume labs", t, re.I)),
            )
