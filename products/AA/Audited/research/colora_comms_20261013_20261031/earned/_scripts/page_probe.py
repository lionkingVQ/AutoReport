#!/usr/bin/env python3
"""Tai danh sach URL (tham so dong lenh hoac --file), luu HTML ra media (ngoai git),
trich: tieu de, ngay (JSON-LD / meta / <time>), va ngu canh quanh tu 'colora' (dung nghia).

Chay: python page_probe.py --label best_lists URL [URL ...]
      python page_probe.py --label best_lists --file urls.txt
Ghi:  ../page_probe_<label>.csv ; media/earned/pages/<label>/<slug>.html
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import requests
from lxml import html as LH

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pages"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums", re.I)
DATE_PAT = re.compile(r"20\d\d-\d\d-\d\d(?:T\d\d:\d\d(?::\d\d)?(?:Z|[+-]\d\d:?\d\d)?)?")


def slug(url: str) -> str:
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    s = re.sub(r"[^A-Za-z0-9]+", "_", re.sub(r"^https?://", "", url))[:60]
    return f"{s}_{h}"


BLOCK = {"p", "div", "br", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section", "article", "blockquote", "header", "footer"}


def extract(url: str, body: bytes, status: int, dump_to: Path | None = None):
    try:
        doc = LH.fromstring(body)
    except Exception:  # noqa: BLE001
        return {"title": "", "dates": "", "colora_n": 0, "ctx": "", "textlen": 0}
    title = (doc.findtext(".//title") or "").strip()
    dates = set()
    for sel in (
        '//meta[@property="article:published_time"]/@content',
        '//meta[@property="article:modified_time"]/@content',
        '//meta[@name="date"]/@content',
        '//meta[@name="pubdate"]/@content',
        '//meta[@itemprop="datePublished"]/@content',
        "//time/@datetime",
    ):
        tag = sel.split("@")[-1] if "meta" not in sel else re.findall(r'"([^"]+)"', sel)[0]
        for v in doc.xpath(sel):
            dates.add(f"{tag}={v[:25]}")
    for s in doc.xpath('//script[@type="application/ld+json"]/text()'):
        try:
            j = json.loads(s)
        except Exception:  # noqa: BLE001
            continue
        stack = [j]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                for k in ("datePublished", "dateModified", "uploadDate"):
                    if k in o:
                        dates.add(f"ld:{k}={str(o[k])[:25]}")
                stack.extend(o.values())
            elif isinstance(o, list):
                stack.extend(o)
    for bad in doc.xpath("//script|//style|//noscript"):
        bad.drop_tree()
    for el in doc.iter():
        if isinstance(el.tag, str) and el.tag.lower() in BLOCK:
            el.tail = "\n" + (el.tail or "")
    raw_text = doc.text_content()
    if dump_to is not None:
        dump_to.write_text(re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", raw_text)), encoding="utf-8")
    text = re.sub(r"\s+", " ", raw_text)
    ctxs = []
    for m in WORD.finditer(text):
        a, b = max(0, m.start() - 160), min(len(text), m.end() + 220)
        ctxs.append(text[a:b])
        if len(ctxs) >= 4:
            break
    return {
        "title": title[:200],
        "dates": " | ".join(sorted(dates))[:400],
        "colora_n": len(WORD.findall(text)),
        "ctx": " ### ".join(ctxs),
        "textlen": len(text),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--file")
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--sleep", type=float, default=1.2)
    a = ap.parse_args()
    urls = list(a.urls)
    if a.file:
        urls += [u.strip() for u in Path(a.file).read_text(encoding="utf-8").splitlines() if u.strip() and not u.startswith("#")]
    outdir = MEDIA / a.label
    outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    for u in urls:
        try:
            r = requests.get(u, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=40, allow_redirects=True)
            body, st, final = r.content, r.status_code, r.url
        except Exception as e:  # noqa: BLE001
            body, st, final = b"", 0, f"EXC {type(e).__name__}: {e}"[:200]
        fn = outdir / (slug(u) + ".html")
        fn.write_bytes(body)
        info = extract(u, body, st, dump_to=fn.with_suffix(".txt"))
        row = {
            "url": u, "status": st, "final_url": final, "bytes": len(body), "file": str(fn.relative_to(AA)),
            **info,
        }
        rows.append(row)
        print(f"[{st}] {u} -> colora_n={info['colora_n']} title={info['title'][:70]!r} dates={info['dates'][:90]!r}")
        time.sleep(a.sleep)
    with (EARNED / f"page_probe_{a.label}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
