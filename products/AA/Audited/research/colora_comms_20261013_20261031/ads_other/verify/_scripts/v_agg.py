#!/usr/bin/env python3
"""VERIFY ads_other — đọc lại hai trang tổng hợp T3 (AppGoblin, mwm.ai) để so số, liệt kê liên kết có thể chứa dữ liệu quảng cáo/creative,
và so số đánh giá với iTunes Lookup công khai (nhiều nước). Đầu ra: ../_raw/agg/* + in tóm tắt."""
import datetime as dt
import json
import re
import sys
import time
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "agg"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
PAGES = {
    "appgoblin": "https://appgoblin.info/apps/6755427681",
    "mwm": "https://mwm.ai/apps/colora-coloring-community/6755427681",
}


def main():
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print("đọc lúc", now)
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1800}, locale="en-US", user_agent=UA)
        for name, url in PAGES.items():
            pg = ctx.new_page()
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                pg.wait_for_timeout(7000)
                txt = pg.inner_text("body")
                (RAW / f"{name}_text.txt").write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(MEDIA / f"{name}_page.png"), full_page=False)
                links = pg.eval_on_selector_all("a", "els => els.map(e => ({t: e.innerText.trim().slice(0,60), h: e.href}))")
                (RAW / f"{name}_links.json").write_text(json.dumps(links, ensure_ascii=False, indent=1), encoding="utf-8")
                print(f"== {name} {pg.url} len={len(txt)} liên kết={len(links)}")
                for pat in [r"\d[\d.,]*K? installs", r"\d[\d.,]*K? ratings", r"\d[\d.,]*K? monthly active users", r"\$[^\n]*monthly revenue est\.", r"IAP \d+%", r"Ad \d+%",
                            r"last scanned for SDKs on [\d-]+", r"AppGoblin Last Crawled:\s*[\d-]+", r"Store Last Updated:\s*[\d-]+", r"CURRENT RANK\s*\n+\s*[^\n]+", r"DOWNLOADS\s*\n+\s*[^\n]+",
                            r"USER RATING\s*\n+\s*[^\n]+", r"TOTAL RATINGS\s*\n+\s*[^\n]+", r"\d+ new ratings this week", r"Weekly\s*\n\s*[+\-][^\n]+", r"Monthly\s*\n\s*[+\-][^\n]+"]:
                    m = re.search(pat, txt)
                    print("   ", pat[:34], "->", (m.group(0).replace("\n", " ") if m else "—"))
                for l in links:
                    if re.search(r"creativ|advert|/ads|ad-|app-ads|sdk|compare|keyword", (l["h"] + " " + l["t"]).lower()):
                        print("   LINK:", l["t"][:40], "|", l["h"][:140])
            except Exception as e:  # noqa: BLE001
                print("lỗi", name, str(e)[:200])
            finally:
                pg.close()
        br.close()

    # iTunes Lookup công khai — số đánh giá theo từng nước
    rows = {}
    for cc in ["us", "gb", "ca", "au", "de", "fr", "it", "es", "nl", "br", "mx", "jp", "vn", "ph", "id", "in", "ie", "nz", "se", "dk", "no", "fi", "ch", "at", "be", "sg", "ru", "tr", "pl", "pt", "kr", "tw", "hk", "th", "my", "sa", "ae", "il", "za", "ng", "ar", "cl", "co", "pe", "eg"]:
        try:
            r = requests.get("https://itunes.apple.com/lookup", params={"id": 6755427681, "country": cc}, timeout=20, headers={"User-Agent": UA})
            j = r.json()
            res = j.get("results") or []
            if res:
                a = res[0]
                rows[cc] = {"userRatingCount": a.get("userRatingCount"), "averageUserRating": a.get("averageUserRating"), "version": a.get("version"),
                            "currentVersionReleaseDate": a.get("currentVersionReleaseDate"), "trackName": a.get("trackName"), "sellerName": a.get("sellerName"),
                            "artistName": a.get("artistName"), "primaryGenreName": a.get("primaryGenreName"), "price": a.get("price")}
            else:
                rows[cc] = None
        except Exception as e:  # noqa: BLE001
            rows[cc] = {"error": str(e)[:100]}
        time.sleep(0.4)
    (RAW / "itunes_lookup_by_country.json").write_text(json.dumps({"read_utc": now, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    tot = sum((v or {}).get("userRatingCount") or 0 for v in rows.values())
    print("iTunes Lookup — số nước có listing:", sum(1 for v in rows.values() if v and 'userRatingCount' in v), "; tổng userRatingCount:", tot)
    for cc, v in rows.items():
        if v and v.get("userRatingCount"):
            print("   ", cc, v["userRatingCount"], v["averageUserRating"], v["version"], v["currentVersionReleaseDate"], v["trackName"], "|", v["sellerName"])


if __name__ == "__main__":
    main()
