#!/usr/bin/env python3
"""LinkedIn Ad Library (https://www.linkedin.com/ad-library/, công khai, không đăng nhập): thử nhiều truy vấn theo
'Company or advertiser' (accountOwner) / 'Keyword' / 'Payer'; ghi dòng '<N> ads match your search criteria' và tên nhà quảng cáo
xuất hiện; kèm đối chứng (Duolingo).

Chạy:  python linkedin_adlib.py
"""
import json
import re
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "linkedin_adlib"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
JOBS = [("accountOwner", "Colora"), ("accountOwner", "Colora app"), ("accountOwner", "Ume Labs"), ("accountOwner", "AF10"),
        ("accountOwner", "AF10 S.r.l."), ("keyword", "Colora"), ("keyword", "getcolora"), ("keyword", "Colora: Adult Coloring Book"),
        ("payer", "AF10"), ("payer", "Ume Labs"), ("accountOwner", "Duolingo")]


def main():
    res = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for key, val in JOBS:
            url = f"https://www.linkedin.com/ad-library/search?{key}={urllib.parse.quote(val)}"
            err = None
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                err = str(e)[:200]
            pg.wait_for_timeout(7000)
            try:
                txt = pg.inner_text("body")
            except Exception as e:  # noqa: BLE001
                txt = f"<<{e}>>"
            m = re.search(r"([\d,]+|No) ads? match(?:es)? your search criteria", txt)
            names = re.findall(r"\n([^\n]{2,80})\n\nPromoted\n", txt)
            uniq = []
            for n in names:
                if n not in uniq:
                    uniq.append(n)
            hit = [n for n in uniq if re.search(r"colora(?!d)|ume labs|af10|didi", n, re.I)]
            row = {"param": key, "value": val, "url": url, "final_url": pg.url, "match_line": m.group(0) if m else None,
                   "advertisers_first_page": uniq[:12], "name_hits": hit, "error": err,
                   "login_wall": bool(re.search(r"Sign in|Join now", txt[:400]))}
            res.append(row)
            safe = re.sub(r"[^A-Za-z0-9]+", "_", f"{key}_{val}")
            pg.screenshot(path=str(OUT / f"{safe}.png"))
            print(f"[{key}={val!r}] {row['match_line']} | first-page advertisers={uniq[:5]} | name_hits={hit} | err={err}")
        (OUT / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
