#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): tìm bài/hồ sơ Instagram liên quan Colora bằng MÁY TÌM CÔNG KHAI (DuckDuckGo HTML + Bing RSS),
một đường khác hẳn Graph/yt-dlp/Playwright của agent thu thập. Mục đích: (1) tìm bài của người khác nhắc/tag Colora trên IG,
(2) lấy các bản chụp snippet cũ của hồ sơ IG (số follower tại thời điểm máy tìm thu thập) để dựng mốc thời gian follower.
Không đăng nhập, không đổi User-Agent (requests mặc định), nghỉ 3 giây giữa các lệnh. Lỗi ghi nguyên văn.

Dùng:  python -X utf8 -I v_search_discovery.py
Ghi:   <ig>/verify/search_discovery_<UTC>.json
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
OUT = HERE.parent

QUERIES = [
    "colora_app instagram",
    "\"colora_app\" Followers Following Posts instagram",
    "instagram.com/colora_app",
    "\"@colora_app\"",
    "\"getcolora.com\"",
    "site:instagram.com colora coloring app",
    "site:instagram.com \"getcolora.com\"",
    "site:instagram.com didiplums colora",
    "\"Colora\" \"coloring app\" reel \"didiplums\"",
    "\"Colora: Adult Coloring Book\" instagram",
]


def ddg(q: str) -> dict:
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": q})
    rec = {"engine": "ddg_html", "q": q, "url": url}
    try:
        r = requests.get(url, timeout=40)
        rec["status"] = r.status_code
        body = r.text
        rec["bytes"] = len(body)
        res = []
        for m in re.finditer(r'<a rel="nofollow" class="result__a" href="([^"]+)">(.*?)</a>.*?(?:<a class="result__snippet"[^>]*>(.*?)</a>)?', body, re.S):
            href = html.unescape(m.group(1))
            mm = re.search(r"uddg=([^&]+)", href)
            if mm:
                href = urllib.parse.unquote(mm.group(1))
            title = re.sub(r"<.*?>", "", html.unescape(m.group(2) or "")).strip()
            snip = re.sub(r"<.*?>", "", html.unescape(m.group(3) or "")).strip()
            res.append({"url": href, "title": title, "snippet": snip})
        rec["results"] = res
        if not res:
            rec["body_head"] = re.sub(r"\s+", " ", re.sub(r"<.*?>", " ", body))[:300]
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:400]
    return rec


def bing(q: str) -> dict:
    url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": q, "format": "rss", "count": 30})
    rec = {"engine": "bing_rss", "q": q, "url": url}
    try:
        r = requests.get(url, timeout=40)
        rec["status"] = r.status_code
        body = r.text
        rec["bytes"] = len(body)
        res = []
        for it in re.finditer(r"<item>(.*?)</item>", body, re.S):
            blk = it.group(1)
            t = re.search(r"<title>(.*?)</title>", blk, re.S)
            l = re.search(r"<link>(.*?)</link>", blk, re.S)
            d = re.search(r"<description>(.*?)</description>", blk, re.S)
            p = re.search(r"<pubDate>(.*?)</pubDate>", blk, re.S)
            res.append({
                "url": html.unescape((l.group(1) if l else "").strip()),
                "title": re.sub(r"<.*?>", "", html.unescape(t.group(1) if t else "")).strip(),
                "snippet": re.sub(r"<.*?>", "", html.unescape(d.group(1) if d else "")).strip(),
                "pub": (p.group(1) if p else "").strip(),
            })
        rec["results"] = res
        if not res:
            rec["body_head"] = re.sub(r"\s+", " ", re.sub(r"<.*?>", " ", body))[:300]
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:400]
    return rec


def main() -> None:
    out = {"read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "runs": []}
    for q in QUERIES:
        for fn in (ddg, bing):
            r = fn(q)
            out["runs"].append(r)
            n = len(r.get("results") or [])
            ig = [x for x in (r.get("results") or []) if "instagram.com" in x["url"] or "linktr.ee" in x["url"]]
            print(r["engine"], "|", q, "| status", r.get("status"), "| n", n, "| ig/linktree", len(ig), "| err", r.get("error"), "|", (r.get("body_head") or "")[:120])
            time.sleep(3)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = OUT / f"search_discovery_{stamp}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
