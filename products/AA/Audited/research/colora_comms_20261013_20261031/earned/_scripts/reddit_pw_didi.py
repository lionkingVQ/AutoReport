#!/usr/bin/env python3
"""Reddit (Playwright, khong dang nhap): binh luan + bai nhac 'Didi Plums' / 'didiplums' (cong cu Ohuhu Palette Generator cua
nguoi sang lap — tinh nang cung ten nam trong Colora). Muc dich: dem muc nhac DEN NGUOI SANG LAP trong cua so 13-31/10,
va xem co muc nao nhac 'palette generator'. Ngay lay tu kho Arctic Shift theo id. Khong luu ten nguoi dung.

Ghi: ../reddit_didi_mentions.csv ; ../reddit_didi_pw_log.txt
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
LOG = EARNED / "reddit_didi_pw_log.txt"
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
UA_A = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
DIDI = re.compile(r"didi\s*plums|didiplums", re.I)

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
    out.push({href, text: (box.innerText || '').slice(0, 1000)});
  });
  return out;
}
"""


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def redact(t: str) -> str:
    L = t.split("\n")
    out = []
    for k, ln in enumerate(L):
        if re.fullmatch(r"[A-Za-z0-9_\-]{3,24}", ln.strip() or "-") and k + 1 < len(L) and L[k + 1].strip() == "·" and k > 2:
            out.append("[user]")
        else:
            out.append(ln)
    return "\n".join(out)


def arctic_times(kind: str, ids: list[str]) -> dict:
    res = {}
    for i in range(0, len(ids), 20):
        chunk = ids[i : i + 20]
        for att in range(4):
            r = requests.get(f"https://arctic-shift.photon-reddit.com/api/{kind}/ids", params={"ids": ",".join(chunk)}, headers={"User-Agent": UA_A}, timeout=90)
            if r.status_code == 200:
                for x in r.json().get("data") or []:
                    res[x["id"]] = (x["created_utc"], x.get("subreddit"), (x.get("body") or x.get("title") or ""), x.get("score"))
                break
            time.sleep(8 * (att + 1))
        time.sleep(3)
    return res


def main() -> None:
    combos = []
    for q in ['"didi plums"', "didiplums", '"didi plums" palette generator', '"didi plums" app']:
        for typ in ("comments", "posts"):
            combos.append((q, typ, None))
    for sub in ("Ohuhu", "Coloring", "AlcoholMarkers", "AdultColoring", "ColoringCozy"):
        for typ in ("comments", "posts"):
            combos.append(('"didi plums"', typ, sub))
    found = {}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, viewport={"width": 1280, "height": 1800}, locale="en-US")
        for q, typ, sub in combos:
            base = f"https://www.reddit.com/r/{sub}/search/?" if sub else "https://www.reddit.com/search/?"
            params = {"q": q, "type": typ, "sort": "new", "t": "month"}
            if sub:
                params["restrict_sr"] = "1"
            pg = ctx.new_page()
            try:
                resp = pg.goto(base + urllib.parse.urlencode(params), wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(4500)
                for _ in range(3):
                    pg.mouse.wheel(0, 2500)
                    pg.wait_for_timeout(1200)
                items = pg.evaluate(JS)
                hit = [i for i in items if DIDI.search(i["text"])]
                log(f"[{resp.status if resp else '-'}] {sub or 'all'} q={q} type={typ} t=month: items={len(items)} didi-hits={len(hit)}")
                for i in hit:
                    found[i["href"]] = {"href": i["href"], "text": redact(i["text"]), "type": typ}
            except Exception as e:  # noqa: BLE001
                log(f"EXC {sub or 'all'} q={q} {typ}: {type(e).__name__}: {str(e)[:120]}")
            finally:
                pg.close()
        ctx.close()
        b.close()
    # ngay chinh xac theo id
    cids, pids = [], []
    for h in found:
        m = re.search(r"/comments/([a-z0-9]+)/[^/]*/([a-z0-9]+)/?$", h)
        if m:
            cids.append(m.group(2))
        else:
            m2 = re.search(r"/comments/([a-z0-9]+)/", h)
            if m2:
                pids.append(m2.group(1))
    ct = arctic_times("comments", sorted(set(cids))) if cids else {}
    pt = arctic_times("posts", sorted(set(pids))) if pids else {}
    rows = []
    for h, v in found.items():
        m = re.search(r"/comments/([a-z0-9]+)/[^/]*/([a-z0-9]+)/?$", h)
        if m:
            t = ct.get(m.group(2))
            kind = "comment"
        else:
            m2 = re.search(r"/comments/([a-z0-9]+)/", h)
            t = pt.get(m2.group(1)) if m2 else None
            kind = "post"
        when = dt.datetime.fromtimestamp(t[0], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if t else ""
        rows.append({"date_utc": when, "kind": kind, "subreddit": (t[1] if t else ""), "in_window": bool(when) and "2026-10-13" <= when[:10] <= "2026-10-31",
                     "mentions_palette_generator": bool(re.search(r"palette", (t[2] if t else "") + v["text"], re.I)),
                     "link": h, "text": (t[2] if t and t[2] else v["text"]).replace("\n", " ")[:600]})
    rows.sort(key=lambda r: r["date_utc"])
    with (EARNED / "reddit_didi_mentions.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["date_utc", "kind", "subreddit", "in_window", "mentions_palette_generator", "link", "text"])
        w.writeheader()
        w.writerows(rows)
    log(f"=== done: {len(rows)} muc nhac Didi Plums; trong cua so: {sum(1 for r in rows if r['in_window'])} ===")
    for r in rows:
        log(f"{r['date_utc']} {r['kind']} r/{r['subreddit']} win={r['in_window']} palette={r['mentions_palette_generator']} :: {r['text'][:130]!r}")


if __name__ == "__main__":
    main()
