#!/usr/bin/env python3
"""Kiem chung doc lap: (1) liet ke tab Reels/Videos/Posts cong khai cua Facebook Page 'Colora' (khong dang nhap, mui gio UTC) roi mo tung /reel/<id> lay publish_time (epoch),
caption day du, play_count -> verify/fb_reels_colora.csv; (2) lay CAPTION DAY DU cua 3 reel Didi Plums trong cua so (14/10, 21/10, 31/10) -> verify/fb_didi_window_captions.json;
(3) so follower hien tai cua hai Page (doc 2026-11-04). Khong luu ten/ten tai khoan nguoi dung thuong."""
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
AA = VERIFY.parents[4]
PW = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "pw2"
PW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)
DIDI_IDS = {"1756362522084210": "didi-2026-10-14", "2634175240387375": "didi-2026-10-21", "1454396256243395": "didi-2026-10-31"}
COLORA_BASES = ["https://www.facebook.com/people/Colora/61594066603318/", "https://www.facebook.com/profile.php?id=1292076903990306"]


def iso(ts):
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def reel_info(ctx, vid):
    pg = ctx.new_page()
    try:
        pg.goto(f"https://www.facebook.com/reel/{vid}/", wait_until="domcontentloaded", timeout=60000)
    except Exception as e:  # noqa: BLE001
        pg.close()
        return {"id": vid, "error": type(e).__name__}
    time.sleep(4)
    html = pg.content()
    pt = re.findall(r'"publish_time":(\d{10})', html)
    ct = re.findall(r'"creation_time":(\d{10})', html)
    plays = re.findall(r'"play_count":(\d+)', html)
    msgs = re.findall(r'"message":\{[^{}]{0,80}?"text":"((?:[^"\\]|\\.){5,4000})"', html)
    msg = ""
    if msgs:
        try:
            msg = json.loads('"' + msgs[0] + '"')
        except Exception:  # noqa: BLE001
            msg = msgs[0]
    og = re.search(r'property="og:description" content="([^"]*)"', html)
    dur = re.findall(r'"playable_duration_in_ms":(\d+)', html)
    pg.close()
    return {"id": vid, "publish_time_utc": iso(pt[0]) if pt else "", "creation_time_utc": iso(ct[0]) if ct else "", "play_count": plays[0] if plays else "",
            "duration_ms": dur[0] if dur else "", "caption_full": msg, "og": (og.group(1)[:600] if og else "")}


def main() -> None:
    from playwright.sync_api import sync_playwright

    out_rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1300, "height": 1800})
        ids = []
        for base in COLORA_BASES:
            for suffix in ("", "?sk=reels_tab", "&sk=reels_tab", "?sk=videos", "&sk=videos"):
                if suffix.startswith("?") and "?" in base:
                    continue
                if suffix.startswith("&") and "?" not in base:
                    continue
                url = base + suffix
                pg = ctx.new_page()
                try:
                    pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                except Exception as e:  # noqa: BLE001
                    print(f"[{url[-60:]}] EXC {type(e).__name__}")
                    pg.close()
                    continue
                time.sleep(5)
                try:
                    if pg.locator('div[aria-label="Close"]').count():
                        pg.locator('div[aria-label="Close"]').first.click(timeout=2000)
                        time.sleep(1)
                except Exception:  # noqa: BLE001
                    pass
                # click Reels tab if present
                try:
                    for sel in ('a[href*="/reels"]', 'a:has-text("Reels")'):
                        loc = pg.locator(sel)
                        if loc.count():
                            loc.first.click(timeout=3000)
                            time.sleep(4)
                            break
                except Exception:  # noqa: BLE001
                    pass
                for _ in range(8):
                    pg.mouse.wheel(0, 2600)
                    time.sleep(1.3)
                html = pg.content()
                txt = ""
                try:
                    txt = pg.inner_text("body")
                except Exception:  # noqa: BLE001
                    pass
                found = sorted(set(re.findall(r"/reel/(\d{10,})", html)) | set(re.findall(r"/videos/(\d{10,})", html)))
                fol = re.findall(r"([\d.,]+[KkMm]?)\s+followers", txt)
                print(f"[{url[-70:]}] final={pg.url[:90]} ids={len(found)} followers={fol[:1]}")
                if pg.url.endswith("/") or True:
                    try:
                        pg.screenshot(path=str(PW / f"fb_colora_{len(ids)}_{abs(hash(url)) % 9999}.png"))
                    except Exception:  # noqa: BLE001
                        pass
                ids += [i for i in found if i not in ids]
                pg.close()
        print("colora candidate ids:", ids)
        for vid in ids:
            info = reel_info(ctx, vid)
            info["caption_has_colora_word"] = bool(WORD.search(info.get("caption_full") or info.get("og") or ""))
            out_rows.append(info)
            print(vid, info.get("publish_time_utc"), info.get("play_count"), "|", (info.get("caption_full") or info.get("og") or "")[:120].replace("\n", " "))
            time.sleep(1.2)
        # Didi window reels - full captions
        didi = {}
        for vid, label in DIDI_IDS.items():
            info = reel_info(ctx, vid)
            didi[label] = info
            print(label, info.get("publish_time_utc"), info.get("play_count"), info.get("duration_ms"), "|", (info.get("caption_full") or info.get("og") or "")[:300].replace("\n", " "))
            time.sleep(1.2)
        # followers today
        fol_now = {}
        for label, url in (("didi_page", "https://www.facebook.com/didiplums/"), ("colora_page", COLORA_BASES[0])):
            pg = ctx.new_page()
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                time.sleep(5)
                txt = pg.inner_text("body")
                fol_now[label] = re.findall(r"([\d.,]+[KkMm]?)\s+followers", txt)[:1]
                pg.screenshot(path=str(PW / f"{label}_0411.png"))
            except Exception as e:  # noqa: BLE001
                fol_now[label] = f"EXC {type(e).__name__}"
            pg.close()
        print("followers 2026-11-04:", fol_now)
        b.close()
    with (VERIFY / "fb_reels_colora.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["reel_id", "publish_time_utc", "creation_time_utc", "play_count", "duration_ms", "caption", "caption_has_colora_word"])
        for r in sorted(out_rows, key=lambda r: r.get("publish_time_utc", ""), reverse=True):
            w.writerow([r["id"], r.get("publish_time_utc", ""), r.get("creation_time_utc", ""), r.get("play_count", ""), r.get("duration_ms", ""), (r.get("caption_full") or r.get("og") or "").replace("\n", " ")[:600], r.get("caption_has_colora_word")])
    (VERIFY / "fb_didi_window_captions.json").write_text(json.dumps({"read_date": "2026-11-04", "reels": didi, "followers": fol_now}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
