#!/usr/bin/env python3
"""X Ads Repository (https://ads.x.com/ads-repository, DSA): đọc liên kết 'Commercial Communications CSV' (bộ dữ liệu đầy đủ),
kiểm kích thước/ngày bằng HEAD, và ghi các tuỳ chọn tìm kiếm (quốc gia, khoảng ngày)."""
import re
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "x_repo"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(7000)
        pg.screenshot(path=str(OUT / "repo_page.png"))
        links = pg.eval_on_selector_all("a", "els => els.map(e => ({t: e.innerText.trim(), h: e.href}))")
        for ln in links:
            if ln["t"] or "csv" in ln["h"].lower():
                print("LINK:", ln["t"][:60], "->", ln["h"][:200])
        dom = pg.content()
        (OUT / "repo_dom.txt").write_text(dom, encoding="utf-8")
        found = re.findall(r"https?://[^\"' ]+\.(?:csv|zip|gz)[^\"' ]*", dom)
        print("csv/zip links in DOM:", found[:5])
        br.close()
    for ln in links:
        if "csv" in ln["h"].lower() or "commercial" in ln["t"].lower():
            try:
                r = requests.head(ln["h"], headers={"User-Agent": UA}, allow_redirects=True, timeout=60)
                print("HEAD", ln["h"][:120], r.status_code,
                      {k: v for k, v in r.headers.items() if k.lower() in ("content-length", "content-type", "last-modified")})
            except Exception as e:  # noqa: BLE001
                print("HEAD lỗi", e)


if __name__ == "__main__":
    main()
