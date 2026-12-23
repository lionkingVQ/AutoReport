#!/usr/bin/env python3
"""Duong doc lap: liet ke cac tab Reels/Videos/Posts cong khai cua Facebook Page (khong dang nhap, mui gio UTC) bang Playwright,
roi mo tung /reel/<id> de lay publish_time (epoch do Facebook tra), caption, play_count -> verify/fb_reels_<page>.csv.
Dung: python -X utf8 -I v09_fb_tabs.py <page-slug-hoac-profile> <ten>"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)


def iso(ts):
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> None:
    base, name = sys.argv[1], sys.argv[2]
    from playwright.sync_api import sync_playwright

    ids = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1300, "height": 1800})
        for tab in ("reels/", "videos/", "posts/", ""):
            pg = ctx.new_page()
            url = f"{base.rstrip('/')}/{tab}"
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                print(f"[{tab or 'root'}] EXC {type(e).__name__}")
                pg.close()
                continue
            time.sleep(5)
            try:
                if pg.locator('div[aria-label="Close"]').count():
                    pg.locator('div[aria-label="Close"]').first.click(timeout=2000)
                    time.sleep(1)
            except Exception:  # noqa: BLE001
                pass
            for _ in range(10):
                pg.mouse.wheel(0, 2600)
                time.sleep(1.4)
            html = pg.content()
            found = sorted(set(re.findall(r"/reel/(\d{10,})", html)) | set(re.findall(r"/videos/(\d{10,})", html)))
            times = sorted(set(re.findall(r'"(?:publish_time|creation_time)":(\d{10})', html)))
            print(f"[{tab or 'root'}] final={pg.url[:90]} reels/videos ids={len(found)} time-epochs={len(times)} {[iso(t) for t in times[:6]]}")
            ids += [i for i in found if i not in ids]
            pg.close()
        rows = []
        for vid in ids:
            pg = ctx.new_page()
            try:
                pg.goto(f"https://www.facebook.com/reel/{vid}/", wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                print(vid, "EXC", type(e).__name__)
                pg.close()
                continue
            time.sleep(4)
            html = pg.content()
            pt = re.findall(r'"publish_time":(\d{10})', html)
            ct = re.findall(r'"creation_time":(\d{10})', html)
            plays = re.findall(r'"play_count":(\d+)', html)
            msgs = re.findall(r'"message":\{[^{}]{0,80}?"text":"((?:[^"\\]|\\.){5,1500})"', html)
            msg = ""
            if msgs:
                try:
                    msg = json.loads('"' + msgs[0] + '"')
                except Exception:  # noqa: BLE001
                    msg = msgs[0]
            og = re.search(r'property="og:description" content="([^"]*)"', html)
            vids_in_page = re.findall(r'"video_id":"(\d+)"', html)
            rows.append([vid, iso(pt[0]) if pt else "", iso(ct[0]) if ct else "", plays[0] if plays else "", msg.replace("\n", " ")[:400] or (og.group(1)[:300] if og else ""), bool(WORD.search(msg or (og.group(1) if og else ""))), pg.url[:100]])
            print(vid, rows[-1][1:5])
            pg.close()
            time.sleep(1.5)
        b.close()
    rows.sort(key=lambda r: r[1], reverse=True)
    with (VERIFY / f"fb_reels_{name}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["reel_id", "publish_time_utc", "creation_time_utc", "play_count", "caption", "caption_has_colora_word", "final_url"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
