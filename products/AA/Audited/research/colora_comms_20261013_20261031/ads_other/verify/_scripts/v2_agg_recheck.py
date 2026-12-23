#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — đọc lại hai trang tổng hợp bên thứ ba (mục ads-06 AppGoblin, ads-07 mwm.ai)
và so với bản đã lưu 03/11 của agent thu thập. Playwright Chromium, không đăng nhập.
Đầu ra: ../_raw/v2/agg_20261104/*.txt + so khớp in ra màn hình."""
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2" / "agg_20261104"
RAW.mkdir(parents=True, exist_ok=True)
OLD = HERE.parents[1] / "_raw"
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
PAGES = {
    "appgoblin_overview": ("https://appgoblin.info/apps/6755427681", OLD / "probe_appgoblin_colora" / "text.txt"),
    "appgoblin_ad_creatives": ("https://appgoblin.info/apps/6755427681/ad-creatives", None),
    "appgoblin_app_ads_txt": ("https://appgoblin.info/apps/6755427681/app-ads-txt", None),
    "mwm": ("https://mwm.ai/apps/colora-coloring-community/6755427681", OLD / "probe_mwm_colora" / "text.txt"),
}
KEYS = [r"\d[\d\.,]*K? installs", r"\d+ ratings", r"[\d\.,]+K monthly active users", r"\$<?[\d\.,]+K? monthly revenue", r"IAP \d+%", r"Ad \d+%", r"Weekly\s+\+?[\d\.,]+K", r"Monthly\s+\+?[\d\.,]+K",
        r"last scanned for SDKs on [\d-]+", r"Store last updated [A-Za-z]+ \d+, \d{4}", r"CURRENT RANK\s+[\s\S]{0,60}", r"DOWNLOADS\s+\S+", r"USER RATING\s+\S+", r"TOTAL RATINGS\s+\d+",
        r"No ad creatives found[^\n]*", r"google\.com\s+pub-\d+\s+[\d-]+", r"facebook\.com\s+\d+\s+[\d-]+"]


def digest(txt):
    out = {}
    for k in KEYS:
        m = re.search(k, txt)
        out[k] = re.sub(r"\s+", " ", m.group(0)) if m else None
    return out


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1400, "height": 1800}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for name, (url, old) in PAGES.items():
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                pg.wait_for_timeout(6000)
                txt = pg.inner_text("body")
                (RAW / f"{name}.txt").write_text(f"# GET {url} -> HTTP {resp.status if resp else '?'} (đọc 2026-11-04)\n" + txt, encoding="utf-8")
                pg.screenshot(path=str(RAW / f"{name}.png"), full_page=False)
                new = digest(txt)
                print(f"== {name}: HTTP {resp.status if resp else '?'} len={len(txt)}", flush=True)
                if old and old.exists():
                    old_d = digest(old.read_text(encoding="utf-8", errors="ignore"))
                    for k in KEYS:
                        if new[k] or old_d[k]:
                            flag = "=" if new[k] == old_d[k] else "KHÁC"
                            print(f"   [{flag}] {k[:40]!r}: 03/11={old_d[k]!r} | 04/11={new[k]!r}", flush=True)
                else:
                    for k, v in new.items():
                        if v:
                            print(f"   {k[:40]!r}: {v!r}", flush=True)
            except Exception as e:  # noqa: BLE001
                print(f"== {name}: LỖI {type(e).__name__}: {str(e)[:200]}", flush=True)
        br.close()


if __name__ == "__main__":
    main()
